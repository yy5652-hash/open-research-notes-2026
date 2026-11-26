"""Trace-band support test for the shifted signed-exchange budget."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize_scalar
from codex_round5_repair import add,mul,bernstein
from codex_round7_exchange import scale,float_gap,C,BASE,LINES
from codex_round7_induct import B0,Q0,C1
from codex_round7_contactgrid import factor

def ranges(lows,highs):
    n=len(lows)
    lo=list(lows);hi=list(highs)
    for _ in range(2):
        for k in range(n):
            for j in range(k+1):
                lo[k]=max(lo[k],(1-sum(hi[:j])-sum(hi[k+1:]))/(k+1-j))
            for j in range(k,n):
                hi[k]=min(hi[k],(1-sum(lo[:k])-sum(lo[j+1:]))/(j-k+1))
    return lo,hi

def pieces(k,lo,hi,z):
    cuts=sorted({lo[k],hi[k]}|{2*x for x in lo[:k]+hi[:k] if lo[k]<2*x<hi[k]})
    if len(cuts)==1:cuts*=2
    for l,h in zip(cuts,cuts[1:]):
        mid=(l+h)/2
        loss=[0]
        for a,b in zip(lo[:k],hi[:k]):
            if mid/2<a: term=[-a*a,a]
            elif mid/2>b:term=[-b*b,b]
            else:term=[0,0,F(1,4)]
            loss=add(loss,term)
        weighted=add([0,1,-1],scale(loss,-1))
        opts=[]
        for a,b in LINES:
            base=[3*z*((Q0-BASE-a)-(Q0-C1-b)/3),3*BASE-b+3*z*(BASE+a-C1-b),F(1,4)-3*BASE+3*b]
            opts.append(add(base,scale(weighted,3*a)))
        yield l,h,opts

def test(n,t,floors,ceilings,exact=False):
    lo,hi=ranges(floors,ceilings)
    if any(a>b for a,b in zip(lo,hi)) or sum(lo)>1 or sum(hi)<1:return True
    z=min(lo)
    cc=C-B0*z
    lam=1-cc/t
    segments=[list(pieces(k,lo,hi,z)) for k in range(n)]
    rows=[]
    for row in segments:
        ps=[];ys=[]
        for l,h,opts in row:
            x=np.linspace(float(l),float(h),48)
            a=np.maximum.reduce([sum(float(v)*x**i for i,v in enumerate(opt)) for opt in opts])
            val=x*(a-float(lam)-3*float(cc)*np.maximum(0,float(lam)-a)/(1-float(cc)-a))
            ps.append(x);ys.append(val)
        rows.append((np.concatenate(ps),np.concatenate(ys)))
    opt=minimize_scalar(lambda m:-float_gap(rows,m),bounds=(-.4,.5),method='bounded')
    if -opt.fun<1e-8:return False
    if not exact:return True
    m=F(round(opt.x*10**6),10**6)
    for bins in (4,16,64,256):
        total=m
        for row in segments:
            vals=[]
            for l,h,opts in row:
                for i in range(bins):
                    L=l+(h-l)*i/bins;R=l+(h-l)*(i+1)/bins;mid=(L+R)/2
                    a=max(opts,key=lambda o:sum(v*mid**j for j,v in enumerate(o)))
                    den=add([1-cc],scale(a,-1))
                    diff=add(a,[-lam]);first=[0]+add(diff,[-m])
                    second=add(mul(first,den),[0]+scale(diff,3*cc))
                    dc=bernstein(den,L,R);assert min(dc)>0
                    v=min(bernstein(second,L,R))
                    vals.append(min(min(bernstein(first,L,R)),v/(max(dc) if v>=0 else min(dc))))
            total+=min(vals)
        if total>0:return True
    return False

def band(n,t,previous,exact=False):
    ncase=0;second=0
    for j in range((300+n-1)//n):
        L=F(j,300);H=min(F(j+1,300),F(1,n))
        if previous*factor(3*H)>=t:continue
        if test(n,t,[L]*n,[H]+[F(1,3)]*(n-1),exact):ncase+=1;continue
        for k in range(j,100,2):
            l2=F(k,300);h2=F(k+2,300)
            if L+(n-1)*l2>1:break
            if not test(n,t,[L]+[l2]*(n-1),[H,h2]+[F(1,3)]*(n-2),exact):
                return False,(j,k)
            second+=1
    return True,(ncase,second)

if __name__=='__main__':
    prev=F('.70263')
    for n,t in [(8,F('.69679')),(9,F('.69225'))]:
        ok,counts=band(n,t,prev,True)
        assert ok,(n,t,counts)
        print('EXACT arbitrary label-count profile refinement',n,t,counts,flush=True)
        prev=t
