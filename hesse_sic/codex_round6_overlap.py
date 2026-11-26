"""Rank-ordered scalar envelope for the exact overlap-dependent binary reserve."""
from fractions import Fraction as F
from codex_round5_repair import add, mul, bernstein
from codex_round6_reserve import C, BASE, pair_polynomials, prove

# Lower lines BASE+A-B*x for the minimum eigenvalue of a matched pair.
LINES=[(F(a,100000),F(b,100)) for a,b in
       ((953,0),(2967,4),(3780,6),(4416,8),(4818,10))]
ROWS=[(5,68205,105847),(6,67729,80433),(7,67416,65057),
      (8,67193,54029),(9,67027,46805)]


def scale(p,s):
    return [v*s for v in p]


def verify_lines():
    q,b=pair_polynomials()
    for a,s in LINES:
        shifted=add(q,[-BASE-a,s])
        assert prove(shifted,F(1))
        assert prove(add(mul(shifted,shifted),mul([-1,1],mul(b,b))),F(1))


def coefficients(k,a,b):
    # a(p) including the additional overlap-dependent reserve.
    return [0,3*(BASE+a)-b,
            F(1,4)-3*BASE-3*a*(1+F(k-1,4))+3*b]


def support(n,k,t,m,bins):
    low=max(F(0),(1-F(n-k,3))/k)
    high=min(F(1,3),F(1,n-k+1))
    lam=1-C/t
    options=[]
    for a,b in LINES:
        poly=coefficients(k,a,b)
        den=add([1-C],scale(poly,-1))
        diff=add(poly,[-lam])
        first=add([0]+diff,[0,-m])
        second=add(mul(first,den),[0]+scale(diff,3*C))
        options.append((poly,den,first,second))
    bounds=[]
    for v in range(bins):
        l=low+(high-low)*v/bins
        h=low+(high-low)*(v+1)/bins
        x=float((l+h)/2)
        poly,den,first,second=max(options,key=lambda opt:float(opt[0][1])+x*float(opt[0][2]))
        dc=bernstein(den,l,h)
        assert min(dc)>0
        f=min(bernstein(first,l,h))
        q=min(bernstein(second,l,h))
        bounds.append(min(f,q/(max(dc) if q>=0 else min(dc))))
    return min(bounds)


def verify():
    verify_lines()
    for n,v,sl in ROWS:
        t,m=F(v,100000),F(sl,10**6)
        # Coarse limits first. Every passing margin uses rational arithmetic.
        for bins in (64,256,1024,4096):
            gap=m+sum(support(n,k,t,m,bins) for k in range(1,n+1))
            if gap>0:
                break
        assert gap>0,(n,float(gap))
        print('EXACT overlap and rank',n,t,'bins per rank',bins,
              'margin >',int(gap*10**9),'* 10^-9',flush=True)


if __name__=='__main__':
    verify()
