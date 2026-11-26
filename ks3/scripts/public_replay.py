"""Rebuild and check a frozen order-24 witness stream without running graph search."""

import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import time
from types import SimpleNamespace

from codex_obstructions import load
from codex_sym_batch import CADICAL, DRAT_TRIM, ROOT, guarded, line_present
import round2_cubes
from sym2_search import Enc2
from sym_search import Enc


PRIME_ORDERS = (5, 7, 11, 13, 17, 19, 23)
ROUND_WITNESSES = {
    (2, 1): 'p2k1-20261126-083501',
    (2, 2): 'p2k2-20261126-083503',
    (3, 1): 'p3k1-20261126-083501',
    (3, 2): 'p3k2-20261126-083503',
    (3, 3): 'p3k3-20261126-083653',
    (3, 4): 'p3k4-20261126-083509',
    (3, 5): 'p3k5-20261126-083528',
    (3, 6): 'p3k6-20261126-083524',
    (3, 7): 'p3k7-20261126-085440',
    (3, 8): 'p3k8-20261126-085440',
}


def rebuild(source, dest, cycle_type, *, legacy):
    body = dest.with_suffix('.body')
    with source.open() as witnesses, body.open('w') as clauses:
        header = json.loads(next(witnesses))
        if header['n'] != 24 or header['type'] != cycle_type:
            raise ValueError('Witness header has the wrong order or cycle type')
        if legacy:
            encoder = Enc(24, header['sigma'])
            encoder.structural()
            if len(encoder.clauses) != header['nstruct']:
                raise ValueError('Structural clause count differs from the witness header')
            for row in witnesses:
                witness = json.loads(row)
                if witness.keys() != {'C'}:
                    raise ValueError('The prime-order replay expects only colouring witnesses')
                bits = witness['C']
                if len(bits) != 24 or any(type(bit) is not int or bit not in (0, 1) for bit in bits):
                    raise ValueError('A colouring witness must assign one bit per vertex')
                encoder.add(encoder.colour_clause(bits), 'C')
            for clause in encoder.clauses:
                clauses.write(' '.join(map(str, clause)) + ' 0\n')
            variables = encoder.np + len(encoder.treps)
            count = len(encoder.clauses)
        else:
            encoder = Enc2(24, header['sigma'], clauses)
            encoder.structural(None)
            graphs = load()
            for row in witnesses:
                witness = json.loads(row)
                if witness.keys() == {'L', 'base', 'K'}:
                    if encoder.lex(witness['L'], witness['K'], None) != witness['base']:
                        raise ValueError('Wrong auxiliary variable base')
                elif witness.keys() == {'C'}:
                    encoder.add(encoder.colour_clause(witness['C']))
                elif witness.keys() == {'B', 'map'}:
                    graph = graphs[witness['B']]
                    image = witness['map']
                    encoder.add([-encoder.e(image[a], image[b]) for a, b in graph.edges])
                else:
                    raise ValueError('Unexpected witness format')
            variables, count = encoder.nv, encoder.ncl

    with dest.with_suffix('.cnf').open('wb') as cnf, body.open('rb') as clauses:
        cnf.write(f'p cnf {variables} {count}\n'.encode())
        shutil.copyfileobj(clauses, cnf, length=1024**2)
    body.unlink()
    shutil.copyfile(source, dest.with_suffix('.wit'))


def check_stage(command, log, deadline, status, marker):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise RuntimeError('Replay time limit expired')
    result = guarded(command, log, remaining, light=True)
    if result != status or not line_present(log, marker):
        with log.open() as output:
            detail = ''.join(deque(output, maxlen=5)).strip()
        raise RuntimeError(f'{Path(command[0]).name}: {result}\n{detail}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('p', type=int)
    parser.add_argument('k', type=int)
    parser.add_argument('--seconds', type=int, default=900, metavar='LIMIT')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run with Python assertions enabled')
    if not 1 <= args.seconds <= 1440 or not 1 <= args.k <= 12:
        parser.error('Expected 1–1,440 seconds and 1–12 nontrivial cycles')
    kind = (args.p, args.k)
    cycles = [args.p] * args.k
    cycle_text = ','.join(map(str, cycles))
    legacy = args.p in PRIME_ORDERS and 1 <= args.k <= 24 // args.p
    pilot = args.p == 2 and args.k in round2_cubes.BASE
    if legacy:
        source = ROOT / 'runs/sym' / ('t' + cycle_text.replace(',', '_') + '.wit')
    elif pilot or kind in ROUND_WITNESSES:
        folder = round2_cubes.BASE[args.k][0] if pilot else ROUND_WITNESSES[kind]
        source = ROOT / 'runs/codex' / folder / 'instance.wit'
    else:
        parser.error('No completed exclusion or reviewed pilot for that cycle type')

    deadline = time.monotonic() + args.seconds
    with tempfile.TemporaryDirectory(prefix='public-replay-', dir=ROOT) as work:
        directory = Path(work)
        dest = directory / 'instance'
        log = directory / 'replay.txt'
        rebuild(source, dest, cycles, legacy=legacy)
        if pilot:
            _, expected = round2_cubes.BASE[args.k]
            round2_cubes.BASE[args.k] = (directory, expected)
            round2_cubes.PY = sys.executable
            for seed in (True, False):
                round2_cubes.work(SimpleNamespace(
                    k=args.k, work=directory/'pilot', seconds=15,
                    budget=max(0, deadline-time.monotonic()), jobs=2,
                    seed_pilot=seed, audit=not seed,
                ))
            with sqlite3.connect(directory/'pilot'/f'k{args.k}'/'tree.sqlite') as db:
                nodes = {p: (s, n, h) for p, s, n, h in db.execute('SELECT * FROM tree')}
            if round2_cubes.coverage(nodes) != Fraction(5, 8):
                raise RuntimeError('Expected exactly the reviewed 5/8 pilot coverage')
            return

        checker = 'verify_sym.py' if legacy else 'codex_verify_sym.py'
        options = [] if legacy else ['--expect-type', cycle_text]
        marker = r'VERIFY_OK .*' if legacy else r'VERIFY_CODEX_OK .*'
        check_stage([sys.executable, '-B', ROOT/'scripts'/checker, dest, *options],
                    log, deadline, 0, marker)
        cnf, proof = dest.with_suffix('.cnf'), dest.with_suffix('.drat')
        check_stage([CADICAL, '-q', '--no-binary', cnf, proof], log, deadline,
                    20, 's UNSATISFIABLE')
        check_stage([DRAT_TRIM, cnf, proof], log, deadline, 0, 's VERIFIED')
        print(f'{args.p}^{args.k}: witnesses checked, s VERIFIED')


if __name__ == '__main__':
    main()
