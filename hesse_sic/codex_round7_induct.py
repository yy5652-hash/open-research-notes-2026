"""Ranked repair on a trace floor and exact small-effect induction for arbitrary ranks."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize_scalar
from functools import lru_cache
from codex_round7_exchange import C,BASE,B0,Q0,Q1,B1,LINES,scale,float_gap

# Squared-error identity x*(x-3/4)^2 permits a uniformly shifted exchange.
B0=B0+B1/4
Q0=Q0+B1/4
C1=Q0+Q1
from codex_round5_repair import add,mul,bernstein
from codex_round7_contactgrid import factor,cert_min

def rank_data(n,k,z):
    lo=max(z,(1-F(n-k,3))/k)
    hi=min(F(1,3),(1-(k-1)*z)/(n-k+1))
    for low,l,h in ((True,lo,min(hi,2*z)),(False,max(lo,2*z),hi)):
        if l>h:continue
        loss=scale([-z*z,z] if low else [0,0,F(1,4)],k-1)
        weighted=add([0,1,-1],scale(loss,-1))
        opts=[]
        for a,b in LINES:
            base=[3*z*((Q0-BASE-a)-(Q0-C1-b)/3),3*BASE-b+3*z*(BASE+a-C1-b),F(1,4)-3*BASE+3*b]
            opts.append(add(base,scale(weighted,3*a)))
        yield l,h,opts

@lru_cache(None)
def suggest(n,j):
    z=F(j,300)
    cc=float(C-B0*z)
    pp=[];aa=[]
    for k in range(1,n+1):
        ps=[];vals=[]
        for l,h,opts in rank_data(n,k,z):
            x=np.linspace(float(l),float(h),100)
            y=np.maximum.reduce([sum(float(v)*x**i for i,v in enumerate(opt)) for opt in opts])
            ps.append(x);vals.append(y)
        pp.append(np.concatenate(ps));aa.append(np.concatenate(vals))
    lo,hi=.66,.82
    for _ in range(19):
        t=(lo+hi)/2; lam=1-cc/t
        hh=[p*(a-lam-3*cc*np.maximum(0,lam-a)/(1-cc-a)) for p,a in zip(pp,aa)]
        opt=minimize_scalar(lambda m:-float_gap(list(zip(pp,hh)),m),bounds=(-.25,.25),method='bounded')
        if opt.fun<0:lo=t
        else:hi=t
    return F(int(lo*10000)-1,10000), F(round(opt.x*10**6),10**6)

def check_rank(n,j,t,m):
    z=F(j,300); cc=C-B0*z; lam=1-cc/t
    for bins in (16,64,256):
        total=m
        for k in range(1,n+1):
            bounds=[]
            for l,h,opts in rank_data(n,k,z):
                for i in range(bins):
                    L=l+(h-l)*i/bins; R=l+(h-l)*(i+1)/bins; mid=(L+R)/2
                    a=max(opts,key=lambda o:sum(v*mid**j for j,v in enumerate(o)))
                    den=add([1-cc],scale(a,-1))
                    diff=add(a,[-lam])
                    first=[0]+add(diff,[-m])
                    second=add(mul(first,den),[0]+scale(diff,3*cc))
                    dc=bernstein(den,L,R); assert min(dc)>0
                    v=min(bernstein(second,L,R))
                    bounds.append(min(min(bernstein(first,L,R)),v/(max(dc) if v>=0 else min(dc))))
            total+=min(bounds)
        if total>0:break
    assert total>0,(n,j,t,m,total)
    print('EXACT rank floor',n,j,t,m,'bins',bins,'margin in billionths',int(total*10**9),flush=True)

def search():
    base=F(37,50)
    fac=[factor(F(j,100)) for j in range(100)]
    r5,a=max((min(base*fac[j],suggest(6,j)[0]),j) for j in range(22,39))
    print('five',float(r5),a,suggest(6,a),flush=True)
    best=(F(0),0,0,0)
    for a in range(21,34):
        for b in range(32,44):
            for d in range(1,30):
                m=min(a,(b+d)//2)
                t=min(r5*fac[a],base*fac[b],suggest(6,min(a,b))[0]*fac[d],suggest(7,m)[0],r5)
                best=max(best,(t,a,b,d))
    r,a,b,d=best
    print('six',float(r),a,b,d,suggest(6,min(a,b)),suggest(7,min(a,(b+d)//2)),flush=True)
    for n in (7,8,9):
        r,a=max((min(r*fac[j],suggest(n,j)[0]),j) for j in range(10,31))
        print('induction',n,float(r),a,suggest(n,a),flush=True)

if __name__=='__main__' and '--search' in __import__('sys').argv:search()

def fine_search():
    base=F(747,1000)
    grid=[F(j,2) for j in range(26,87)]
    fac={j:factor(j/100) for j in grid}
    r5,a=max((min(base*fac[j],suggest(6,j)[0]),j) for j in grid if 27<=j<=35)
    print('five fine',float(r5),a,suggest(6,a),flush=True)
    best=(F(0),0,0,0)
    for a in (j for j in grid if 23<=j<=30):
        for b in (j for j in grid if 34<=j<=42):
            for d in (j for j in grid if 13<=j<=21):
                m=min(a,(b+d)/2)
                t=min(r5*fac[a],base*fac[b],suggest(6,min(a,b))[0]*fac[d],suggest(7,m)[0],r5)
                best=max(best,(t,a,b,d))
    r,a,b,d=best
    print('six fine',float(r),a,b,d,suggest(6,min(a,b)),suggest(7,min(a,(b+d)/2)),flush=True)
    for n in (7,8,9):
        r,a=max((min(r*fac[j],suggest(n,j)[0]),j) for j in grid if j<27)
        print('induction fine',n,float(r),a,suggest(n,a),flush=True)
if __name__=='__main__' and '--fine' in __import__('sys').argv:fine_search()

def verify_induction():
    rows=[
        (6,'33','0.7243','0.049792'),
        (6,'27','0.7137','0.058438'),
        (7,'26.75','0.7110','0.045533'),
        (7,'22','0.7032','0.050199'),
        (8,'19','0.6967','0.042561'),
        (9,'17','0.6924','0.037842'),
    ]
    for n,j,t,m in rows: check_rank(n,F(j),F(t),F(m))
    base=F(747,1000)
    r5=F('.7243'); r6=F('.71084')
    assert base*factor(F('.33'))>=r5
    assert min(r5*factor(F('.27')),base*factor(F('.40')),F('.7137')*factor(F('.135')),F('.7110'))>=r6
    assert (F('.40')+F('.135'))/2==F('.2675')
    last=r6
    for n,cut,floor,step in [(7,'.22','.7032','.70263'),(8,'.19','.6967','.6967'),(9,'.17','.6924','.69217')]:
        assert min(last*factor(F(cut)),F(floor))>=F(step)
        last=F(step)
    print('EXACT unrestricted by label count',r5,r6,'all finite',last,flush=True)
if __name__=='__main__' and len(__import__('sys').argv)==1:verify_induction()
