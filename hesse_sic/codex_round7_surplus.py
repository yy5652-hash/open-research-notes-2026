"""Extra scalar available on each unmatched repeated label of the optimized kernel."""
from fractions import Fraction as F
from codex_round7_weights import c,b,qe,q0,qs,d,e,f,g
from codex_round7_contactgrid import cert_min
from codex_round5_repair import add,mul,bernstein
from codex_round7_exchange import scale
import numpy as np

sigma,tau=F(33,1000),F(16,100)

def prove_line():
    A=2*(d+f)/3;B=2*(e-d)/3;K=-(e+g)/3
    q=[q0,qs]; s=scale(add(q,[-A-B,-2*K]),F(1,3))
    v=add(add(q,scale(s,-1)),[-sigma,-tau])
    first=add(v,[-A,-B-2*K]);second=add(v,[-B,B])
    det=add(mul(first,second),[0,-(B+K)**2,(B+K)**2])
    for poly in (first,second,v,det):
        assert min(min(bernstein(poly,F(i,32),F(i+1,32))) for i in range(32))>0

def test(n,w,t,exact=True):
    from codex_round7_cliques import lower_hull
    z=w/3;cc=c-b*z;lam=1-cc/t;hi=min(F(1,3),1-(n-1)*z)
    a=add([3*z*(q0+qs/3),-3*z*(q0+qs),qe],scale(mul([-z,1],[sigma+tau/3,-sigma-tau]),3))
    den=add([1-cc],scale(a,-1));diff=add(a,[-lam])
    x=np.linspace(float(z),float(hi),81)
    v=sum(float(k)*x**j for j,k in enumerate(diff))
    dv=sum(float(k)*x**j for j,k in enumerate(den))
    h=x*(v+3*float(cc)*np.minimum(v,0)/dv)
    gap,m=lower_hull(x,h,1/n)
    if not exact:return gap
    m=F(round(m*10**6),10**6)
    pol=[m/n]+add(diff,[-m])
    bad=add(mul(pol,den),[0]+scale(diff,3*cc))
    for poly in (den,pol,bad):
        assert min(min(bernstein(poly,z+(hi-z)*i/64,z+(hi-z)*(i+1)/64)) for i in range(64))>0
    print('EXACT surplus',n,w,t,'slope',m,flush=True)

if __name__=='__main__':
    prove_line()
    import sys
    if '--search' in sys.argv:
        for n,t in [(5,F('.7932')),(5,F('.745')),(6,F('.71')),(6,F('.72'))]:
            print(n,t,next(j for j in range(100,601) if test(n,F(j,1000),t,False)>1e-6))
    else:
        for n,w,t in [(5,'.555','.7932'),(5,'.405','.747'),(6,'.263','.71'),(6,'.308','.72')]:
            test(n,F(w),F(t))
