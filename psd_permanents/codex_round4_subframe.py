"""Uniform six-atom lower bound found by affine spherical tests."""
from fractions import Fraction as Q
from math import factorial,log
from codex_rank3_certificate import log_bounds
from codex_round2_purity import harmonic
from codex_round3_spectrum import BASE,LOGB,mean_log_upper,purity,split
from codex_round4_band import ROOT

N=6
COEF={}
for r in (1,2,3):
    for k in range(11):
        scale=Q(factorial(9)*factorial(r+k-1),factorial(3+k)*factorial(r-1))
        base=log_bounds(scale)[0]-(N-k)*harmonic(3+k)-k*harmonic(r+k-1)
        slope=N*(harmonic(r+k-1)-harmonic(r-1))
        COEF[r,k]=(base,slope)


def plane(vs):
    values=[float(sum(col)/4) for col in zip(*vs)]
    best=None
    for (r,k),(base,slope) in COEF.items():
        groups=[]
        for j,x in enumerate(values):
            groups.append((1+N*x,(1+(k/r if j<r else 0))/(4+k),1))
            while len(groups)>1 and groups[-2][0]*groups[-1][1]<groups[-1][0]*groups[-2][1]:
                v,w,m=groups.pop(); vv,ww,mm=groups.pop()
                groups.append((v+vv,w+ww,m+mm))
        levels=[log(v/w) for v,w,m in groups for _ in range(m)]
        ns=tuple(round((z-levels[-1])/log(float(BASE))) for z in levels)
        t=[float(BASE)**n for n in ns]
        score=(float(base)+float(slope)*sum(values[:r])+float(LOGB)*sum(
            (1+N*x)*n for x,n in zip(values,ns))-(N+4)*log((sum(t)+k/r*sum(t[:r]))/(4+k)))
        if best is None or score>best[0]:best=(score,r,k,ns)
    _,r,k,ns=best
    base,slope=COEF[r,k]
    assert ns[-1]==0 and all(i>=j for i,j in zip(ns,ns[1:]))
    c=base-(N+4)*mean_log_upper(r,k,ns)
    return [c+slope*sum(x[:r])+LOGB*sum((1+N*y)*n for y,n in zip(x,ns)) for x in vs]


def gain(v):
    return 8*v+5*v*v


def run():
    stack=[(ROOT,0)]; count=0
    while stack:
        vs,k=stack.pop()
        # The graph bound only needs v <= 3/8. Larger purities can use the
        # same constant by capping the target there.
        vals=plane(vs)
        # The capped function need not be convex across its cap. Use either
        # the original convex target at vertices or its constant ceiling.
        if (all(l>gain(purity(x)-Q(1,4)) for l,x in zip(vals,vs))
                or min(vals)>gain(Q(3,8))):
            count+=1
            continue
        assert k<36,(vs,k)
        stack.extend((v,k+1) for v in split(vs))
    print('six-atom spectral leaves',count)


if __name__=='__main__':
    run()
