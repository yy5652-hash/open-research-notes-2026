"""Deterministic refutation probes and independent exact spot checks."""
from fractions import Fraction as Q
from itertools import permutations,combinations
from random import Random
from math import factorial,prod
from codex_round4_transfer import T,slope
from codex_round2_grams import MOD,gram,values,largest_deletion_ratio
from codex_round3_fiber import product_norm,packet_coeff,PAIRS


def inspect(v):
    a=gram(v)
    fine,coarse=values(a)
    s=sum(Q(a[i][j]*a[j][i]%MOD,a[i][i]*a[j][j]) for i in range(10) for j in range(10))
    c2=max(Q(a[i][i+1]*a[i+1][i]%MOD,a[i][i]*a[i+1][i+1]) for i in range(0,10,2))
    return s,c2,largest_deletion_ratio(a),Q(fine,coarse)


def insertion_audit():
    rng=Random(1004)
    count=0
    for b in (Q(0),Q(1,7),Q(1,3)):
        h=b*b/(1+b*b)
        t=1+h*slope(h)
        for n in range(9):
            for _ in range(5):
                re=[rng.randrange(-5,6) for _ in range(n+1)]
                im=[rng.randrange(-5,6) for _ in range(n+1)]
                weighted=sum((x*x+y*y)*factorial(i)*factorial(n-i)*T**i*t**(n-i)
                             for i,(x,y) in enumerate(zip(re,im)))
                # Ordinary polynomial convolution with x^2+b*y^2.
                fine=Q(0)
                for i in range(n+3):
                    x=(re[i-2] if i>=2 else 0)+(b*re[i] if i<=n else 0)
                    y=(im[i-2] if i>=2 else 0)+(b*im[i] if i<=n else 0)
                    fine+=(x*x+y*y)*factorial(i)*factorial(n+2-i)
                assert fine>=2*(1+b*b)*weighted
                count+=1
    print('direct complex polynomial insertion checks',count)


def run():
    insertion_audit()
    rng=Random(4335)
    points=[]
    best=None
    for n in range(80):
        k=(3,6,12,24)[n%4]
        v=[[(k*(i//2%4==j)+rng.randint(-2,2),rng.randint(-2,2))
            for j in range(4)] for i in range(10)]
        s,c2,delete,r=inspect(v)
        assert r>=1
        if 25<s<37 and delete<5:
            a=gram(v)
            terms=[(sign,p) for p in permutations(range(4))
                   for sign in [(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))]]
            assert any(sum(sign*prod(a[ix[i]][ix[p[i]]] for i in range(4))
                           for sign,p in terms)%MOD for ix in combinations(range(10),4))
            points.append(r)
            if r==min(points):best=v
    assert len(points)==32 and min(points)==Q(399416763648636695225198857368,125553249340431641010153155683)
    p=[packet_coeff(best[i],best[i+1]) for i in range(0,10,2)]
    assert Q(product_norm(best,[1]*4),
             product_norm(p,[2 if i==j else 1 for i,j in PAIRS]))==min(points)
    print('targeted filtered probes',len(points),'minimum',min(points))
    # The two tight simplices are in the four-dimensional zero-sum subspace.
    simplex=[[5*int(i==j)-1 for j in range(5)] for i in range(5)]
    count=failed=0
    for perm in permutations(range(5)):
        if any(i==j for i,j in enumerate(perm)):continue
        for bump in (0,1):
            v=[]
            for i,j in enumerate(perm):
                v.extend([[(8*x,0) for x in simplex[i]],[(8*x,bump*y) for x,y in zip(simplex[j],simplex[(i+2)%5])]])
            s,c2,delete,r=inspect(v)
            assert 25<=s<27 and c2<Q(1,4) and r>1
            if bump==0:assert s==25
            count+=1;failed+=delete<5
    print('two-simplex low-angle probes',count,'all five deletions below 5',failed)


if __name__=='__main__':
    run()
