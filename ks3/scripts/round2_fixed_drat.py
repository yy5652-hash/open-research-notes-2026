"""Independent DIMACS reduction and checked proofs for all fixed-side skeletons in a slice."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile
import time

from codex_obstructions import Host, Pattern, load
from codex_sym_batch import CADICAL, DRAT_TRIM, ROOT
from round2_fixed import decode, skeletons
from round2_lists import six_triangles


def build(g, mode):
    adj = decode(g)
    n = len(adj)
    pairs = list(combinations(range(n),2))
    edges = {p for p in pairs if adj[p[0]] >> p[1] & 1}
    # Absent edges that would already complete a triangle or a square can be
    # discarded. Check paths directly rather than using distances from the generator.
    opt = {}
    for u,v in pairs:
        if (u,v) in edges or adj[u]&adj[v]:
            continue
        if any(adj[u] >> a & 1 and adj[a]&adj[v] for a in range(n)):
            continue
        opt[u,v] = len(opt)+1
    clauses = []
    def forbid(cycle):
        q = []
        for i,a in enumerate(cycle):
            p = tuple(sorted((a,cycle[i-1])))
            if p not in edges:
                if p not in opt:
                    return
                q.append(-opt[p])
        if q:
            clauses.append(q)
        elif len(cycle)==4:
            raise ValueError('Non-squarefree skeleton')
    triangles = []
    for t in combinations(range(n),3):
        if set(combinations(t,2)) <= edges:
            triangles.append(t)
        else:
            forbid(t)
    for a,b,c,d in combinations(range(n),4):
        for tail in ((b,c,d),(c,b,d),(b,d,c)):
            forbid((a,*tail))
    states = {(0,0)}
    for t in triangles:
        group=sum(1 << v for v in t)
        states={(ones | (1<<v), zeros | (group ^ (1<<v))) for ones,zeros in states for v in t
                if not (zeros & (1<<v) or ones & (group ^ (1<<v)))}
    if any((ones|zeros) != (1<<n)-1 for ones,zeros in states):
        raise ValueError('Uncovered skeleton vertex')
    first = len(opt)+1
    z = [first+i for i in range(n)]
    nv = first+n-1
    if mode == 0:
        clauses.extend([[-a,-b,-c] for a,b,c in combinations(z,3)])
    elif mode == 1:
        clauses.append(z.copy())
    else:
        clauses.extend([z[:i]+z[i+1:] for i in range(n)])
    for ones,_ in sorted(states):
        kills = [idx for (a,b),idx in opt.items() if ones >> a & ones >> b & 1]
        if mode==0:
            clauses.append(kills+[z[i] for i in range(n) if ones >> i & 1])
        else:
            nv += 1
            clauses.append([-nv,*kills])
            clauses.extend([[-z[i],nv] for i in range(n) if not (ones >> i & 1)])
    return nv, clauses, edges, opt


def solve(g, mode, graphs, patterns, tmp, seconds, deadline):
    n = g[0]-63
    if mode==2 and six_triangles(decode(g)):
        return b'list induction 2,3,3,3,3,3', b'', []
    nv, clauses, edges, opt=build(g,mode)
    cnf, proof=tmp/'leaf.cnf',tmp/'leaf.drat'
    maps=[]
    while True:
        with cnf.open('w') as f:
            f.write(f'p cnf {nv} {len(clauses)}\n')
            for c in clauses:
                f.write(' '.join(map(str,c))+' 0\n')
        def command(args):
            left=min(seconds,deadline-time.monotonic())
            if left<=0:
                raise TimeoutError
            return subprocess.run(args, capture_output=True,timeout=left)
        res=command([CADICAL,'-q',cnf,proof])
        if res.returncode==20 and b's UNSATISFIABLE' in res.stdout.splitlines():
            check=command([DRAT_TRIM,cnf,proof])
            lines = check.stdout.replace(b'\r',b'\n').splitlines()
            # Upstream drat-trim returns 1 on an empty axiom, even on VERIFIED.
            trivial = check.returncode == 1 and [] in clauses and b'c trivial UNSAT' in lines
            if (check.returncode != 0 and not trivial) or b's VERIFIED' not in lines:
                raise RuntimeError(f'DRAT verification failed for {g!r}')
            return cnf.read_bytes(),proof.read_bytes(),maps
        if res.returncode!=10 or b's SATISFIABLE' not in res.stdout.splitlines():
            raise RuntimeError('Unexpected solver result')
        pos={int(s) for line in res.stdout.splitlines() if line.startswith(b'v ') for s in line[2:].split()}
        current=edges|{p for p,idx in opt.items() if idx in pos}
        host=Host(n,current)
        for j,pat in enumerate(patterns):
            if len(pat.degree)>n:
                break
            image=host.find(pat)
            if image is None:
                continue
            mapped={tuple(sorted((image[a],image[b]))) for a,b in graphs[j].edges}
            if len(set(image))!=len(pat.degree) or not mapped<=current:
                raise ValueError('Bad obstruction map')
            clauses.append(sorted(-opt[p] for p in mapped-edges))
            maps.append((j,image))
            break
        else:
            raise RuntimeError(f'Unresolved SAT graph skeleton={g!r}, edges={sorted(current)}, model={res.stdout!r}')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['one','two','zero-pair'])
    ap.add_argument('--work',type=Path,required=True)
    ap.add_argument('--seconds',type=int,default=15)
    ap.add_argument('--budget',type=int,default=300)
    args=ap.parse_args()
    limit,mode={'one':(16,1),'two':(18,2),'zero-pair':(14,0)}[args.mode]
    out=args.work.resolve()
    if not out.is_relative_to(ROOT) or min(args.seconds,args.budget)<=0:
        raise ValueError('Use a local directory and positive limits')
    out.mkdir(parents=True,exist_ok=True)
    deadline=time.monotonic()+args.budget
    graphs=load(replay=True)
    patterns=[Pattern(g) for g in graphs]
    cases=sorted(g for g in skeletons(limit) if g!=b'?')
    casehash=sha256(b'\n'.join(cases)+b'\n').hexdigest()
    # Records contain each checked proof and enough data (the obstruction maps)
    # to reconstruct the CNF. A human can rerun into a fresh directory.
    import json
    import zlib
    with sqlite3.connect(out/(args.mode+'.sqlite')) as db, tempfile.TemporaryDirectory(dir=out) as stage:
        db.execute('CREATE TABLE IF NOT EXISTS leaves(g BLOB PRIMARY KEY, cnf TEXT, proof BLOB, witnesses TEXT)')
        db.execute('CREATE TABLE IF NOT EXISTS binding(id TEXT PRIMARY KEY)')
        key=str((mode,casehash,sha256(Path(__file__).read_bytes()).hexdigest()))
        db.execute('INSERT INTO binding SELECT ? WHERE NOT EXISTS (SELECT 1 FROM binding)',(key,))
        if list(db.execute('SELECT id FROM binding'))!=[(key,)]:
            raise ValueError('Checkpoint version differs')
        db.commit()
        previous={r[0] for r in db.execute('SELECT g FROM leaves')}
        for g in cases:
            if g in previous:
                continue
            try:
                cnf,proof,maps=solve(g,mode,graphs,patterns,Path(stage),args.seconds,deadline)
            except (TimeoutError,subprocess.TimeoutExpired):
                print('OPEN TIME LIMIT at',g,flush=True)
                break
            db.execute('INSERT INTO leaves VALUES(?,?,?,?)',(g,sha256(cnf).hexdigest(),zlib.compress(proof),json.dumps(maps)))
            db.commit()
        evidence=sha256()
        total=0
        mapped=0
        list_leaves=0
        for g,cnf,proof,wits in db.execute('SELECT * FROM leaves ORDER BY g'):
            total+=1
            mapped+=len(json.loads(wits))
            list_leaves+=int(mode==2 and six_triangles(decode(g)))
            evidence.update(g+b' '+cnf.encode()+b' '+sha256(zlib.decompress(proof)).hexdigest().encode()+b'\n')
        print(args.mode, 'checked',total,'of',len(cases),'DRAT',total-list_leaves,'list_induction',list_leaves,'maps',mapped,'skeletons_sha256',casehash,
              'proof_index_sha256',evidence.hexdigest(),flush=True)
        if total!=len(cases):
            raise SystemExit(2)


if __name__=='__main__':
    main()
