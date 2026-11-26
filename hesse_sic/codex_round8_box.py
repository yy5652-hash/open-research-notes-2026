"""Exact tensor-Bernstein extrapolated four-label branch certificate."""
from math import comb
from functools import lru_cache
from flint import fmpq_mat as Mat
from codex_round8_anchor import Q,rhs,Cone

def controls(Y,Z,r,t,evaluator=None):
    n=8
    B=Mat([[comb(n,j)*Q(i,n)**j*(1-Q(i,n))**(n-j) for j in range(n+1)]
           for i in range(n+1)]).inv()
    samples=[[None]*9 for _ in range(9)]
    for i in range(9):
        for j in range(9):
            x,y=Q(i,16),Q(j,16)
            den=(1+x*x+y*y)**4
            out=evaluator(x,y) if evaluator else rhs(x,y,Y,Z,r,t)
            samples[i][j]=[v*den for v in out]
    mats=[B*Mat([[samples[i][j][k] for j in range(9)] for i in range(9)])*B.transpose()
          for k in range(19)]
    return [[tuple(m[i,j] for m in mats) for j in range(9)] for i in range(9)]

def halves(rows):
    left=[];right=[]
    for seq in rows:
        head=[];tail=[]
        while seq:
            head.append(seq[0]);tail.append(seq[-1])
            seq=[tuple((u+v)/2 for u,v in zip(a,b)) for a,b in zip(seq,seq[1:])]
        left.append(head);right.append(tail[::-1])
    return left,right

def verify(Y,Z,r=Q(423,500),t=Q(1983,2500),evaluator=None):
    cone=Cone();leaves=0
    @lru_cache(maxsize=16000)
    def passed(v):return cone.certify(v)
    def visit(box,depth):
        nonlocal leaves
        if all(passed(v) for row in box for v in row):
            leaves+=1
            return
        if depth==14:raise ValueError(('unresolved',Y,Z,depth,leaves))
        for child in halves(list(zip(*box))):visit(child,depth+1)
    visit(controls(Y,Z,r,t,evaluator),0)
    print('EXACT anchor',Y,Z,r,t,'leaves',leaves,'cone calls',cone.solved,flush=True)

if __name__=='__main__':
    import sys
    verify(*map(Q,sys.argv[1:]))
