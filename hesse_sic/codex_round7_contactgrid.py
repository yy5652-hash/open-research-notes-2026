"""Exact contact deletion with sorted trace intervals and certified primal input bounds."""
from fractions import Fraction as F
from math import isqrt
from codex_round7_weights import c,b,qe,q0,qs
from codex_round7_exchange import ROWS
from codex_round5_repair import add,mul,bernstein

def root_lo(q):
    s=1<<40
    return F(isqrt(int(q*s*s)),s)

def factor(delta):
    if delta>=1:return F(0)
    s=root_lo(1-delta)
    return 1-3*((1-s)/(1+s))**2

def floor_bound(n):
    return {3:F(1),4:F(21,25),5:F(37,50),6:F(68665,100000),7:F(68147,100000),8:F(67838,100000),9:F(67600,100000)}[n]

def cert_min(n,w,r):
    from codex_round7_cliques import lower_hull
    import numpy as np
    z=w/3
    if n*w>3:return True
    hi=min(F(1,3),1-(n-1)*z)
    cc=c-b*z
    lam=1-cc/r
    ap=[3*z*(q0+qs/3),-3*z*(q0+qs),qe]
    dc=add([1-cc],[-x for x in ap])
    df=add(ap,[-lam])
    p=np.linspace(float(z),float(hi),64)
    vals=sum(float(v)*p**k for k,v in enumerate(df))
    den=sum(float(v)*p**k for k,v in enumerate(dc))
    h=p*(vals+3*float(cc)*np.minimum(0,vals)/den)
    _,m=lower_hull(p,h,1/n)
    slope=F(round(m*10**6),10**6)
    h=[slope/n]+add(df,[-slope])
    short=add(mul(h,dc),[0]+[3*cc*v for v in df])
    return all(min(min(bernstein(poly,z+(hi-z)*j/8,z+(hi-z)*(j+1)/8)) for j in range(8))>=0 for poly in (h,short)) and min(bernstein(dc,z,hi))>0

def cuts_search():
    # Integer hundredths for deletion cutoffs; rational verification is separate.
    from bisect import bisect_right
    from functools import lru_cache
    @lru_cache(None)
    def lower(n,j):
        w=F(j,100)
        lo,hi=int(100000*floor_bound(n)),84000
        while hi-lo>1:
            k=(hi+lo)//2
            if cert_min(n,w,F(k,100000)):lo=k
            else:hi=k
        return F(lo,100000)
    fac=[factor(F(j,100)) for j in range(100)]
    base=F(37,50)
    r5,a=max((min(base*fac[j],lower(6,j)),j) for j in range(20,43))
    print('five',float(r5),a,float(lower(6,a)),flush=True)
    # Pure six original contacts admit the same test as all five original labels.
    # Six arbitrary labels with a rank-two effect require the additional alternatives below.
    best=(F(0),0,0,0)
    for a in range(18,34):
        for b0 in range(31,46):
            for d0 in range(1,31):
                m=min(a,(b0+d0)//2)
                t=min(r5*fac[a],base*fac[b0],lower(6,min(a,b0))*fac[d0],lower(7,m),r5)
                best=max(best,(t,a,b0,d0))
    r,a,b0,d0=best
    print('six',float(r),a,b0,d0,'primal floor',float(lower(7,min(a,(b0+d0)//2))),flush=True)
    for n in (7,8,9):
        r,a=max((min(r*fac[j],lower(n,j)),j) for j in range(12,32))
        print('induction',n,float(r),a,float(lower(n,a)),flush=True)

if __name__=='__main__' and '--search' in __import__('sys').argv:
    cuts_search()
