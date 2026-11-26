"""Bounded, serial proof cubing of the two frozen order-24 UNSAT candidates."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import os
from pathlib import Path
import resource
import shutil
import signal
import sqlite3
import subprocess
import tempfile
import time

from codex_sym_batch import CADICAL, DRAT_TRIM, PY, ROOT, RSS_KILL, resident_bytes

# Bind the proof tree to the exact bytes of a witness-checked parent formula.
BASE = {
    7: ('p2k7-20261126-105446', '0657ad3f8a335893050a4f207ddd5f9158a9e32f9bc5f183471a1bca05b7cfd9'),
    8: ('p2k8-20261126-105959', '6e64d79e1d7dcf42892e66a3287480ba5be8f8a7590be7affcba5bdcaa0e981c'),
}
PREFIX = 55100
FILE_LIMIT = 160 * 1024**2
FREE_FLOOR = 2 * 1024**3


def digest(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def variable_order(k):
    # Match the lexicographic numbering of the input. Coverage needs only distinct
    # positive variables; the geometric meanings influence the search order alone.
    numbers = {}
    swap = lambda v: v ^ 1 if v < 2*k else v
    for a, b in itertools.combinations(range(24), 2):
        if (a, b) not in numbers:
            idx = max(numbers.values(), default=0) + 1
            numbers[a, b] = numbers[tuple(sorted((swap(a), swap(b))))] = idx
    rungs = [numbers[2*i, 2*i+1] for i in range(k)]
    return rungs + sorted(set(numbers.values()) - set(rungs))


def formula(base, dest, count, units):
    with base.open('rb') as src, dest.open('wb') as dst:
        tag, kind, nv, nc = src.readline().split()
        if (tag, kind) != (b'p', b'cnf') or count > int(nc):
            raise ValueError('Bad clause count')
        dst.write(b'p cnf %s %d\n' % (nv, count + len(units)))
        for lit in units:
            dst.write(b'%d 0\n' % lit)
        if count == int(nc):
            shutil.copyfileobj(src, dst, length=1024**2)
        else:
            dst.writelines(itertools.islice(src, count))


class EndSlice(Exception):
    pass


def cap_output():
    resource.setrlimit(resource.RLIMIT_FSIZE, (FILE_LIMIT, FILE_LIMIT))


def run(args, out, seconds, deadline):
    start = time.monotonic()
    with out.open('wb') as log:
        child = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT,
                                 preexec_fn=cap_output, cwd=ROOT)
        unavailable_since = None
        try:
            while child.poll() is None:
                if time.monotonic() >= deadline:
                    raise EndSlice
                rss = resident_bytes(child.pid)
                if rss is None:
                    if unavailable_since is None:
                        unavailable_since = time.monotonic()
                    if time.monotonic()-unavailable_since > .12 and child.poll() is None:
                        raise RuntimeError('Process RSS unavailable')
                else:
                    unavailable_since = None
                if (rss or 0) >= RSS_KILL or time.monotonic() - start >= seconds:
                    return 'limit'
                time.sleep(.025)
        finally:
            if child.poll() is None:
                child.kill()
            child.wait()
    if child.returncode == -signal.SIGXFSZ:
        return 'limit'
    return child.returncode


def marker(log, value):
    return value.encode() in log.read_bytes().replace(b'\r', b'\n').splitlines()


def coverage(nodes):
    done = Fraction()
    queue = ['']
    reached = set()
    while queue:
        p = queue.pop()
        if p not in nodes:
            continue
        reached.add(p)
        if nodes[p][0] == 'branch':
            queue.extend((p+'0', p+'1'))
        elif nodes[p][0] == 'ok':
            done += Fraction(1, 2**len(p))
        else:
            raise ValueError('Invalid tree record')
    if reached != nodes.keys():
        raise ValueError('Unreachable checkpoint record')
    return done


def work(a):
    base_dir, expected = BASE[a.k]
    base = ROOT / 'runs/codex' / base_dir / 'instance.cnf'
    if digest(base) != expected:
        raise ValueError('Parent hash mismatch')
    with base.open('rb') as f:
        full = int(f.readline().split()[3])
    order = variable_order(a.k)
    out = a.work.resolve() / f'k{a.k}'
    if not out.is_relative_to(ROOT):
        raise ValueError('Work directory must be inside the target')
    out.mkdir(exist_ok=True, parents=True)
    import fcntl
    with (out / 'lock').open('a') as lock, sqlite3.connect(out / 'tree.sqlite') as db:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        db.execute('CREATE TABLE IF NOT EXISTS binding (identity TEXT PRIMARY KEY)')
        binding = str((expected, order, PREFIX))
        db.execute('INSERT INTO binding SELECT ? WHERE NOT EXISTS(SELECT 1 FROM binding)', (binding,))
        if list(db.execute('SELECT identity FROM binding')) != [(binding,)]:
            raise ValueError('Checkpoint belongs to a different problem')
        db.execute('CREATE TABLE IF NOT EXISTS tree (path TEXT PRIMARY KEY, state TEXT, n INTEGER, sha TEXT)')
        db.commit()
        nodes = {p: (s,n,h) for p,s,n,h in db.execute('SELECT * FROM tree')}
        before = coverage(nodes)
        for p,(s,n,h) in nodes.items():
            if len(p) > len(order) or (s == 'ok' and (n not in (PREFIX, full) or
                    not (out / (p+'.drat')).is_file())):
                raise ValueError('Invalid or missing checkpoint evidence')
        deadline = time.monotonic() + a.budget
        attempts = 0
        # Breadth first; a positive child is visited first at each split.
        from collections import deque
        queue = deque([''])
        with tempfile.TemporaryDirectory(prefix='.stage-', dir=out) as temp:
            cnf, proof, log = (Path(temp) / s for s in ('cube.cnf','proof','log'))
            try:
                if a.audit:
                    result = run([PY, '-B', ROOT/'scripts/codex_verify_sym.py',
                                  base.with_suffix(''), '--expect-type', ','.join(['2']*a.k)],
                                 log, a.budget, deadline)
                    if result != 0 or b'VERIFY_CODEX_OK' not in log.read_bytes():
                        raise RuntimeError('Parent clause audit failed')
                while queue:
                    if time.monotonic() >= deadline:
                        raise EndSlice
                    p = queue.popleft()
                    row = nodes.get(p)
                    units = [v if b == '1' else -v for b,v in zip(p, order)]
                    if row and row[0] == 'branch':
                        queue.extend((p+'1', p+'0'))
                        continue
                    if row:
                        if a.audit:
                            target = out / (p+'.drat')
                            if digest(target) != row[2]:
                                raise ValueError('Leaf hash mismatch')
                            formula(base, cnf, row[1], units)
                            code = run([DRAT_TRIM, cnf, target], log, a.seconds, deadline)
                            if code != 0 or not marker(log, 's VERIFIED'):
                                raise RuntimeError('Leaf replay failed or exceeded its limit')
                        continue
                    if a.audit:
                        continue
                    if a.seed_pilot:
                        if p in ('', '0', '00', '01', '011'):
                            row=('branch',0,'')
                            db.execute('INSERT INTO tree VALUES (?,?,?,?)',(p,*row))
                            db.commit()
                            nodes[p]=row
                            queue.extend((p+'1',p+'0'))
                            continue
                        if p not in ('1','010'):
                            continue
                    if attempts >= a.jobs:
                        break
                    if shutil.disk_usage(out).free < FREE_FLOOR + base.stat().st_size + 2*FILE_LIMIT:
                        raise EndSlice('disk reserve')
                    attempts += 1
                    row = None
                    # Start with a weaker prefix. A shorter contradictory clause set
                    # implies UNSAT of the full cube and yields smaller replay proofs.
                    for n, seconds in [(PREFIX, min(.5,a.seconds)), (full, a.seconds)]:
                        formula(base, cnf, n, units)
                        proof.unlink(missing_ok=True)
                        code = run([CADICAL, '-q', cnf, proof], log, seconds, deadline)
                        if code not in (10, 20, 'limit'):
                            raise RuntimeError(f'Solver failure {code}')
                        if code == 10 and n == full:
                            raise RuntimeError('SAT for a cube of the full formula; investigate')
                        if code != 20:
                            continue
                        if not marker(log, 's UNSATISFIABLE'):
                            raise RuntimeError('Missing UNSAT marker')
                        code = run([DRAT_TRIM, cnf, proof], log, a.seconds, deadline)
                        if code == 'limit':
                            continue
                        if code != 0 or not marker(log, 's VERIFIED'):
                            raise RuntimeError('Invalid proof; tree unchanged')
                        row = ('ok', n, digest(proof))
                        os.replace(proof, out / (p+'.drat'))
                        break
                    if row is None:
                        if a.seed_pilot:
                            raise RuntimeError('Pilot leaf replay exceeded its limit')
                        if len(p) == len(order):
                            raise RuntimeError('Edge assignment exhausted; leaf open')
                        row = ('branch', 0, '')
                        queue.extend((p+'1', p+'0'))
                    db.execute('INSERT INTO tree VALUES (?,?,?,?)', (p,*row))
                    db.commit()
                    nodes[p] = row
                    print(p or 'root', row[0], row[1], flush=True)
            except EndSlice as why:
                if a.audit:
                    raise SystemExit('Incomplete audit')
                print('slice ended', str(why), flush=True)
        done = coverage(nodes)
        print('before', before, 'after', done, 'counts', dict(Counter(r[0] for r in nodes.values())))
        if a.audit:
            print('AUDITED COMPLETE' if done == 1 else 'AUDITED PARTIAL')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('k', type=int, choices=BASE)
    cli.add_argument('--work', type=Path, default=ROOT/'runs/round2-cubes')
    cli.add_argument('--seconds', type=float, default=15)
    cli.add_argument('--budget', type=float, default=600)
    cli.add_argument('--jobs', type=int, default=100)
    cli.add_argument('--audit', action='store_true')
    cli.add_argument('--seed-pilot', action='store_true',help='Rebuild the round-2 checkpoint and verify its proofs')
    args = cli.parse_args()
    if min(args.seconds, args.budget, args.jobs) <= 0:
        cli.error('positive limits required')
    work(args)
