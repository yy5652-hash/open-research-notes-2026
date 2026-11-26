"""Rational certificate for subtracting a signed two-label contribution from the qutrit kernel."""
from fractions import Fraction as F
from codex_round6_overlap import LINES, BASE, coefficients, verify_lines
from codex_round6_reserve import C, pair_polynomials
from codex_round5_repair import add, mul, bernstein

(Q0,Q1),(B0,B1)=pair_polynomials()
C1=Q0+Q1-abs(B1)
assert Q0>0 and B0>0 and C1>0 and B1<0

def scale(poly,scalar):
    return [scalar*v for v in poly]

def reserve_polynomial(k, a, b, z, light):
    base=coefficients(k,a,b)
    gain=[2*Q0-3*(BASE+a)+(C1+b),3*(BASE+a-C1-b)]
    # Off-diagonal shadow cost bound for z above the actually available mass.
    excess=([z,-1-z,1+F(k-1,4)] if light else [(k-1)*z*z/4])
    cap=Q0+B0-BASE-a
    assert Q0-C1>=b
    return add(add(base,scale(gain,z)),scale(excess,-3*cap))

def float_supports(n,z,t,bins=160):
    import numpy as np
    cc=float(C-B0*z)
    lam=1-cc/t
    rows=[]
    for k in range(1,n+1):
        low,high=max(0,(1-(n-k)/3)/k),min(1/3,1/(n-k+1))
        p=np.linspace(low,high,bins)
        def evaluate(a,b,light):
            c=reserve_polynomial(k,a,b,z,light)
            return sum(float(v)*p**j for j,v in enumerate(c))
        aa=np.max([np.where(p<float(z),evaluate(a,b,True),evaluate(a,b,False)) for a,b in LINES],axis=0)
        h=p*(aa-lam-3*cc*np.maximum(lam-aa,0)/(1-cc-aa))
        rows.append((p,h))
    return rows

def float_gap(rows,slope):
    return slope+sum(float((h-slope*p).min()) for p,h in rows)

def propose(n,z):
    from scipy.optimize import minimize_scalar
    lo,hi=.659,.76
    for _ in range(17):
        t=(lo+hi)/2
        rows=float_supports(n,z,t)
        opt=minimize_scalar(lambda m:-float_gap(rows,m),bounds=(0,.9),method='bounded')
        if opt.fun<0:lo=t
        else:hi=t
    return lo,opt.x

if __name__=='__main__':
    import sys
    if '--explore' in sys.argv:
        for n in (5,6,7,8,9):
            print(n,max((propose(n,F(j,1000)),j) for j in range(0,110,5)),flush=True)

ROWS = [(5,40,69398,97600),(6,35,68665,75600),(7,25,68147,62200),
        (8,25,67838,53300),(9,20,67600,45000)]

def check_row(n,z,t,slope,bins):
    cc=C-B0*z
    lam=1-cc/t
    total=slope
    for k in range(1,n+1):
        low=max(F(0),(1-F(n-k,3))/k)
        high=min(F(1,3),F(1,n-k+1))
        pieces=[]
        for light,lo,hi in ((True,low,min(high,z)),(False,max(low,z),high)):
            if lo>hi:continue
            options=[]
            for a,b in LINES:
                reserve=reserve_polynomial(k,a,b,z,light)
                den=add([1-cc],scale(reserve,-1))
                diff=add(reserve,[-lam])
                h=[0]+add(diff,[-slope])
                bad=add(mul(h,den),[0]+scale(diff,3*cc))
                options.append((reserve,den,h,bad))
            for i in range(bins):
                left=lo+(hi-lo)*i/bins
                right=lo+(hi-lo)*(i+1)/bins
                mid=(left+right)/2
                _,den,h,bad=max(options,key=lambda o:sum(c*mid**j for j,c in enumerate(o[0])))
                dc=bernstein(den,left,right)
                assert min(dc)>0
                v=min(bernstein(bad,left,right))
                pieces.append(min(min(bernstein(h,left,right)),v/(max(dc) if v>=0 else min(dc))))
        total+=min(pieces)
    return total

def verify_exchange():
    verify_lines()
    for n,j,v,m in ROWS:
        for bins in (16,64,192,512):
            gap=check_row(n,F(j,1000),F(v,100000),F(m,10**6),bins)
            if gap>0:break
        assert gap>0,(n,float(gap))
        print('EXACT exchange',n,v,'bins',bins,'budget margin in billionths',int(gap*10**9),flush=True)

if __name__=='__main__' and '--explore' not in __import__('sys').argv:
    verify_exchange()
