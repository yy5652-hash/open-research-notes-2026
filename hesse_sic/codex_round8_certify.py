"""Exact radial inclusion. HiGHS only proposes masses for rational PSD tests."""
from fractions import Fraction as F
from math import isqrt
from codex_round8_span import columns, functionals
from scipy.optimize import linprog
import numpy as np

def rat(x):
    return x if isinstance(x,F) else F(str(x))

def atom(y,z,r):
    a=(1-r)/3
    return (r,r*y,a,a*z,a,(a+r)*z)

def lower_root(q):
    unit=10**9
    return F(isqrt(q.numerator*unit**2//q.denominator),unit)

def choices(refs):
    from codex_round8_span import route
    unique={}
    for ref in refs:
        w,r=map(rat,ref[:2])
        z=1-w
        y=rat(ref[2]) if len(ref)==3 else lower_root(z)
        for sign in (1,-1):
            for name in ('tail','axial','planar'):
                row=route(atom(sign*y,z,r),name)
                unique[row]=(w,r,sign,name)
    for desc,row in columns([]):
        unique[tuple(map(rat,row))]=desc
    return list(unique)

def quadratic_nonnegative(a,b,c,hi):
    # Minimum of a + b*x + c*x*x on [0,hi].
    if min(a,a+hi*(b+hi*c))<0:return False
    return c<=0 or b>=0 or b+2*c*hi<=0 or 4*c*a>=b*b

def exact(residual,base,xmax):
    u,k,a,b,c,d,m=residual
    if m<0:return False
    # Subtract (1-base)*trace/3 from each diagonal.
    z0=(1-base)*(u+2*a+c)/3
    z1=(1-base)*(2*b+d)/3
    orth=(a-z0,b-z1)
    plane=(u+a-z0,b-z1)
    axis=(c-z0,d-z1)
    for l,r in (orth,plane,axis):
        if min(l,(1-xmax)*l+xmax*r)<0:return False
    l,r=plane; h,j=axis
    B=l*(j-h)+h*(r-l)-k*k
    C=(r-l)*(j-h)+k*k
    if not quadratic_nonnegative(l*h,B,C,xmax):return False
    tq=m-u-2*a-b; tp=m-2*c-d
    return 3*min(tq,tp)>=(1-base)*(2*tq+tp)

def find_certificate(target,atoms,base,xmax):
    for grid in (8,18,36):
        rows=np.asarray(functionals(float(xmax),float(base),grid))
        matrix=np.asarray([tuple(map(float,a))+(1.,) for a in atoms])
        rhs=rows@np.asarray(tuple(map(float,target))+(1.,))
        constraints=(rows@matrix.T).tolist()+[[1.]*len(atoms)]
        # Strictness requested on PSD inequalities, not on residual mass.
        A=[v+[1.] for v in constraints[:-1]]+[constraints[-1]+[0.]]
        fit=linprog([0.]*len(atoms)+[-1.],A_ub=A,b_ub=list(rhs)+[1.],
                    bounds=[(0,1)]*len(atoms)+[(None,None)])
        if not fit.success or fit.x[-1]<=0:continue
        weights=[F(max(0,round(x*10**9)),10**9) for x in fit.x[:-1]]
        residual=[v-sum(a[i]*w for a,w in zip(atoms,weights) if w)
                  for i,v in enumerate(target)]+[1-sum(weights)]
        if residual[-1]>0 and exact(residual,base,xmax):return residual[-1]
    return False

def cover(name,low,high,t,refs,base,xmax=1):
    # low, high are rational axial amplitudes; w = 1-y^2.
    t,base,xmax=map(rat,(t,base,xmax))
    from codex_round8_routing import enrich
    atoms=enrich(choices(refs),xmax)
    seen=set(); cells=0; minimum_mass=F(1)
    def visit(left,right,depth):
        nonlocal cells,minimum_mass
        for a,b in [(left,left),(left,right),(right,right)]:
            key=(a,b)
            if key in seen:continue
            mass=find_certificate(atom((a+b)/2,a*b,t),atoms,base,xmax)
            if not mass:
                if depth==12:raise ValueError((name,float(left),float(right),float(a),float(b)))
                mid=(left+right)/2
                visit(left,mid,depth+1);visit(mid,right,depth+1)
                return
            minimum_mass=min(minimum_mass,mass)
            seen.add(key)
        cells+=1
    visit(rat(low),rat(high),0)
    print('EXACT radial',name,'t',t,'closed cells',cells,'controls',len(seen),'min residual mass',minimum_mass,flush=True)

def pure_run():
    from codex_round7_surplus import test
    floor=F('.435')
    t=F('.754')
    test(5,floor,t)
    refs=[('.23','.7932'),('.51','.747'),('.64','.747'),('0','.846')]
    cover('unrestricted five-ray middle to floor','.751','.878',t,refs,'.7243')
    assert F('.751')**2<=1-floor and F('.878')**2>=1-F('.23')

if __name__=='__main__':
    pure_run()
