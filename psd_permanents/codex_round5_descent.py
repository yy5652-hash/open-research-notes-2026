"""Deterministic exact local search in the residual rank-five spectral region."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, prod
from random import Random

from codex_round2_grams import MOD, gram, values, largest_deletion_ratio
from codex_round5_audit import cyclic, inspect


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0],-a[1]


def check_independently(v):
    # Gaussian integer convolution of the ten linear factors.
    f={(0,)*5:(1,0)}
    for row in v:
        out={}
        for p,coef in f.items():
            for j,x in enumerate(row):
                if x==(0,0):continue
                q=list(p);q[j]+=1;q=tuple(q)
                out[q]=add(out.get(q,(0,0)),mul(x,coef))
        f=out
    fine=sum((x*x+y*y)*prod(map(factorial,p)) for p,(x,y) in f.items())
    a=[]
    for u in v:
        row=[]
        for w in v:
            z=(0,0)
            for x,y in zip(u,w):z=add(z,mul(conj(x),y))
            row.append(z)
        a.append(row)
    p=[[add(mul(a[i][j],a[i+1][j+1]),mul(a[i][j+1],a[i+1][j]))
        for j in range(0,10,2)] for i in range(0,10,2)]
    outer=(0,0)
    for order in permutations(range(5)):
        z=(1,0)
        for i,j in enumerate(order):z=mul(z,p[i][j])
        outer=add(outer,z)
    assert outer[1]==0
    # Choose one atom from each packet and certify their independence.
    det=(0,0)
    for order in permutations(range(5)):
        z=((-1)**sum(i>j for k,i in enumerate(order) for j in order[k+1:]),0)
        for i,j in enumerate(order):z=mul(z,v[2*i][j])
        det=add(det,z)
    assert det!=(0,0)
    return Q(fine,outer[0])


def stats(v,a):
    s=sum(Q(a[i][j]*a[j][i]%MOD,a[i][i]*a[j][j]) for i in range(10) for j in range(10))
    c2=max(Q(a[i][i+1]*a[i+1][i]%MOD,a[i][i]*a[i+1][i+1]) for i in range(0,10,2))
    axis=max(sum(Q(sum(y*y for y in u[j]),a[i][i]) for i,u in enumerate(v)) for j in range(5))
    return s,c2,axis


def run():
    rng=Random(202611265)
    best=None;attempts=filtered=improved=0
    for links in [[1,2,3,4,1],[1,0,3,2,1],[1,2,3,4,0]]:
        v=cyclic(links)
        local=None
        for _ in range(700):
            candidate=[x[:] for x in v]
            i,j,component=rng.randrange(10),rng.randrange(5),rng.randrange(2)
            z=list(candidate[i][j]);z[component]+=rng.choice((-1,1));candidate[i][j]=tuple(z)
            a=gram(candidate);attempts+=1
            if not all(a[i][i] for i in range(10)):continue
            s,c2,axis=stats(candidate,a)
            if not (s<30 and c2<Q(12,25)**2 and axis>Q(129,64)):continue
            filtered+=1
            ratio=Q(*values(a))
            if local is None or ratio<local:
                local=ratio;v=candidate;improved+=1
                if best is None or ratio<best[0]:best=(ratio,v)
    ratio,v=best
    assert ratio==inspect(v)==check_independently(v)
    a=gram(v)
    print('attempts, passing the spectral and angle filters, accepted improvements',attempts,filtered,improved)
    print('ratio',ratio,'s, max c^2, frame diagonal lower bound on L',stats(v,a))
    print('largest deletion ratio',largest_deletion_ratio(a))
    print('Gaussian-integer atoms',v)
    return ratio


if __name__=='__main__':
    run()
