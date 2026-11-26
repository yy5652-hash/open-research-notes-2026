"""Restricted involution search when exactly eight triangles cover all 24 rays."""
import argparse
from itertools import combinations, permutations, product
import os
from pathlib import Path
import subprocess
import tempfile
import time

from codex_sym_batch import CADICAL, DRAT_TRIM, ROOT, guarded, line_present


def action(a,b,c):
    perm=list(range(24))
    for t in range(a,a+b):
        i=3*t
        perm[i],perm[i+1]=i+1,i
    for t in range(a+b,8,2):
        for i in range(3*t,3*t+3):
            perm[i],perm[i+3]=i+3,i
    return perm


def instance(a,b,c):
    p=action(a,b,c)
    var={}
    for u,v in combinations(range(24),2):
        if u//3==v//3 or (u,v) in var:
            continue
        idx=max(var.values(),default=0)+1
        var[u,v]=var[tuple(sorted((p[u],p[v])))]=idx
    clauses=set()
    for t,s in combinations(range(8),2):
        choices=[(3*t+i,3*s+j) for i,j in product(range(3),repeat=2)]
        for x,y in combinations(choices,2):
            clauses.add(tuple(sorted({-var[x],-var[y]})))
    for sel in product(range(3),repeat=8):
        ones=[3*i+v for i,v in enumerate(sel)]
        clauses.add(tuple(sorted({var[x] for x in combinations(ones,2)})))
    # Strengthen with every four-cycle, including those that use basis edges.
    # Edges with endpoints in the same basis are constant true.
    for a0,x,y,z in combinations(range(24),4):
        for cycle in ((a0,x,y,z),(a0,x,z,y),(a0,y,x,z)):
            edges=[tuple(sorted((v,cycle[i-1]))) for i,v in enumerate(cycle)]
            clauses.add(tuple(sorted({-var[e] for e in edges if e in var})))
    for v in range(24):
        clauses.add(tuple(sorted({idx for edge,idx in var.items() if v in edge})))
    # Order only under relabellings preserving the partition and commuting with p.
    reps={value:edge for edge,value in var.items()}
    nv=len(reps)
    groups=[[(t,) for t in range(a)],[(t,) for t in range(a,a+b)],
            [(t,t+1) for t in range(a+b,8,2)]]
    elements=set()
    for group in groups:
        for t in group:
            for perm in permutations(range(3)):
                h=list(range(24))
                for basis in t:
                    for i,j in enumerate(perm):
                        h[3*basis+i]=3*basis+j
                if all(h[p[v]]==p[h[v]] for v in range(24)):
                    elements.add(tuple(h))
            if len(t)==2:
                h=list(range(24))
                for i in range(3):
                    u,v=3*t[0]+i,3*t[1]+i
                    h[u],h[v]=v,u
                elements.add(tuple(h))
        for s,t in combinations(group,2):
            h=list(range(24))
            for left,right in zip(s,t):
                for i in range(3):
                    u,v=3*left+i,3*right+i
                    h[u],h[v]=v,u
            elements.add(tuple(h))
    for h in sorted(elements):
        assert sorted(h)==list(range(24)) and all(h[p[i]]==p[h[i]] for i in range(24))
        assert all(len({h[3*t+i]//3 for i in range(3)})==1 for t in range(8))
        guard=()
        for x in sorted(reps):
            u,v=reps[x]
            y=var[tuple(sorted((h[u],h[v])))]
            if x==y: continue
            clauses.add(guard+(-x,y))
            nv+=1
            clauses.add(guard+(x,y,nv))
            clauses.add(guard+(-x,-y,nv))
            guard=(-nv,)
    return nv, sorted(clauses)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('k',type=int,choices=range(3,13))
    ap.add_argument('--seconds',type=int,default=3)
    ap.add_argument('--work',type=Path,required=True)
    args=ap.parse_args()
    out=args.work.resolve()
    if not out.is_relative_to(ROOT) or args.seconds<=0:
        raise ValueError('Local work directory and positive timeout required')
    for c in range(5):
        b=args.k-3*c
        a=8-b-2*c
        if min(a,b)<0: continue
        path=out/f'bases-{a}-{b}-{c}'
        path.mkdir(parents=True,exist_ok=True)
        nv,cls=instance(a,b,c)
        cnf,proof=path/'instance.cnf',path/'instance.drat'
        with cnf.open('w') as f:
            print('p cnf',nv,len(cls),file=f)
            for cl in cls: print(*cl,0,file=f)
        status=guarded([CADICAL,'-q',cnf,proof],path/'solve',args.seconds,light=True)
        if status==20 and line_present(path/'solve','s UNSATISFIABLE'):
            check=guarded([DRAT_TRIM,cnf,proof],path/'check',args.seconds,light=True)
            status='VERIFIED' if check==0 and line_present(path/'check','s VERIFIED') else f'CHECK {check}'
        print((a,b,c),nv,len(cls),status,flush=True)


if __name__=='__main__':
    main()
