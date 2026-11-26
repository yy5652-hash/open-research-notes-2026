"""Exact repair of the overlap-slope term by a stochastic postprocessing."""
from fractions import Fraction as F
from codex_round7_exchange import C,B1,scale,float_gap
from codex_round7_induct import B0 as OLD_B
from codex_round7_profile import pieces
from codex_round5_repair import add,mul,bernstein
from codex_round7_contactgrid import factor
from scipy.optimize import minimize_scalar
import numpy as np

SOURCE=F(2769,4000)
B=OLD_B+B1/12

def ranges(lows, highs):
    # Unit numerator must be rational even when both partial sums are empty.
    one = F(1)
    lo, hi = list(lows), list(highs)
    n = len(lo)
    for _ in range(2):
        for k in range(n):
            for j in range(k+1):
                lo[k] = max(lo[k], (one-sum(hi[:j])-sum(hi[k+1:]))/(k+1-j))
            for j in range(k,n):
                hi[k] = min(hi[k], (one-sum(lo[:k])-sum(lo[j+1:]))/(j-k+1))
    assert all(isinstance(x,F) for x in lo+hi)
    return lo,hi

def correction(z,s):
    # Undo the round-7 uniform scalar loss and buy back the stochastic marginal.
    return [-3*z*B1/4+z*B1/(3*s),3*z*B1/4]

def test(n,t,lo,hi,exact=True,source=SOURCE):
    lo,hi=ranges(lo,hi)
    if any(a>b for a,b in zip(lo,hi)) or sum(lo)>1 or sum(hi)<1:return True
    z=min(lo); cc=C-B*z; lam=1-cc/t
    rows=[]; segments=[]
    for k in range(n):
        row=[(l,h,[add(poly,correction(z,source)) for poly in opts])
             for l,h,opts in pieces(k,lo,hi,z)]
        segments.append(row)
        points=[];values=[]
        for l,h,opts in row:
            x=np.linspace(float(l),float(h),36)
            a=np.maximum.reduce([sum(float(c)*x**i for i,c in enumerate(poly)) for poly in opts])
            diff=a-float(lam)
            points.extend(x);values.extend(x*(diff+3*float(cc)*np.minimum(0,diff)/(1-float(cc)-a)))
        rows.append((np.array(points),np.array(values)))
    fit=minimize_scalar(lambda m:-float_gap(rows,m),bounds=(-.5,.5),method='bounded')
    if -fit.fun<1e-8:return False
    if not exact:return True
    m=F(round(fit.x*10**6),10**6)
    for bins in (4,16,64):
        total=m
        for row in segments:
            bounds=[]
            for l,h,opts in row:
                for i in range(bins):
                    a=l+(h-l)*i/bins;b=l+(h-l)*(i+1)/bins;middle=(a+b)/2
                    poly=max(opts,key=lambda op:sum(v*middle**j for j,v in enumerate(op)))
                    den=add([1-cc],scale(poly,-1)); diff=add(poly,[-lam])
                    first=[0]+add(diff,[-m]); second=add(mul(first,den),[0]+scale(diff,3*cc))
                    dc=bernstein(den,a,b); assert min(dc)>0
                    v=min(bernstein(second,a,b))
                    bounds.append(min(min(bernstein(first,a,b)),v/(max(dc) if v>=0 else min(dc))))
            total+=min(bounds)
        if total>=0:return True
    return False

def bands(n,t,previous,exact=True,sub=300):
    t,previous=map(F,(t,previous))
    counts=[0,0,0]
    for j in range((sub+n-1)//n):
        L=F(j,sub);H=min(F(j+1,sub),F(1,n))
        if previous*factor(3*H)>=t:counts[0]+=1;continue
        if test(n,t,[L]*n,[H]+[F(1,3)]*(n-1),exact):counts[1]+=1;continue
        for k in range(j,(sub+2)//3,2):
            l2=F(k,sub);h2=min(F(1,3),F(k+2,sub))
            if L+(n-1)*l2>1:break
            if not test(n,t,[L]+[l2]*(n-1),[H,h2]+[F(1,3)]*(n-2),exact):return False,(j,k)
            counts[2]+=1
    return True,counts

if __name__=='__main__':
    import sys
    prev=F('.737')
    for n in (7,8,9):
        if '--search' in sys.argv:
            lo,hi=F('.690'),F('.729')
            for _ in range(10):
                mid=(lo+hi)/2
                if bands(n,mid,prev,False)[0]:lo=mid
                else:hi=mid
            t=F(int(lo*100000)-3,100000)
        else:t=F({7:'.719',8:'.707',9:'.699'}[n])
        print(n,t,bands(n,t,prev,'--search' not in sys.argv),flush=True)
        prev=t
