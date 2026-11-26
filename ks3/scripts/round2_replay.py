"""Reproduce the native fixed-side checks and the complete six-pair interface join."""
import argparse
from collections import Counter
import os
from pathlib import Path
import subprocess
import tempfile

from codex_obstructions import Pattern, load
from round2_fixed import ROOT, encode, skeletons
from round2_interfaces import enumerate_type


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('case',choices=('six','one','zero-pair','two'))
    cli.add_argument('--cross-check',action='store_true')
    a=cli.parse_args()
    graphs=load(replay=True)
    lines=[encode([sum(1<<v for v in graph[u]) for u in range(len(graph))]) for graph in graphs]
    lines.append(b'--')
    if a.case=='six':
        residuals=set()
        counts=enumerate_type(6,True,[Pattern(g) for g in graphs],residuals,a.cross_check)
        print(dict(counts),flush=True)
        if len(residuals)!=2 or counts['survives']-counts['separated from uniform thirds']!=2:
            raise ValueError('Unexpected set of residuals')
        for r,bad,adj in sorted(residuals):
            if r!=5 or len(adj)!=17:
                raise ValueError('Unexpected boundary')
            lines.append(encode(adj)+b' '+str(sum(1<<x for x in bad)).encode())
        lines.append(b'--')
        fixed=subprocess.check_output([ROOT/'ext/MathCheck/nauty2_8_8/geng','-qf','12']).splitlines()
        if len(fixed)!=152045 or len(set(fixed))!=len(fixed):
            raise ValueError('Unexpected squarefree census')
        lines.extend(fixed)
        mode=6
    else:
        n,mode={'one':(16,1),'two':(18,2),'zero-pair':(14,0)}[a.case]
        lines.extend(g for g in skeletons(n) if g!=b'?')
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        binary=Path(temp)/'force'
        subprocess.run(['clang++','-std=c++17','-O3',ROOT/'scripts/round2_force.cpp','-o',binary],
                       env={**os.environ,'TMPDIR':temp},check=True)
        out=subprocess.check_output([binary,str(mode)],input=b'\n'.join(lines)+b'\n').decode()
        print(out,end='')
        if not out.endswith(('unobstructed_graphs 0\n','incompatible 0 squarefree 0 open 0\n')):
            raise ValueError('An open fixed-side case remains')


if __name__=='__main__':
    main()
