"""Exact two-angle atlas for a five-outcome qutrit measurement. Run with -B."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
import argparse

from codex_round9_cone import Cone, EYE, add, scale, sub

# Powers of omega in coordinates re + sqrt(-3)*im.
ROOTS = ((1,0),(F(-1,2),F(1,2)),(F(-1,2),F(-1,2)))


@lru_cache(None)
def controls(l,r):
    """Degree-four polar forms of d^2, n*d, n^2 and m*d; d=1+x^2,n=2x,m=1-x^2."""
    result = []
    for k in range(5):
        moments = []
        for s in range(5):
            moments.append(sum(comb(k,j)*comb(4-k,s-j)*r**j*l**(s-j)
                               for j in range(max(0,s-4+k),min(s,k)+1))/comb(4,s))
        m0,m1,m2,m3,m4 = moments
        d = m0+2*m2+m4
        assert d>0
        result.append(((2*m1+2*m3)/d,4*m2/d,(m0-m4)/d))
    return result


def target(u,v,bloch,t):
    a,aa,b = u
    c,cc,d = v
    z,x,y = bloch
    out = []
    for i in range(3):
        h = [aa,cc,1]
        for amplitude, power in ((a*c,-i),(a,-2*i),(c,-i)):
            re, im = ROOTS[power%3]
            h.extend((amplitude*re,amplitude*im))
        out.append(scale(F(1,3),h))
    for sign in (1,-1):
        out.append(scale(F(1,2),((1-aa)*(1+sign*z),(1-cc)*(1-sign*z),0,
                                  sign*b*d*x,sign*b*d*y,0,0,0,0)))
    return [add(scale(t,h),scale((1-t)*sum(h[:3])/3,EYE)) for h in out]


def rings(count):
    # Outer tangent intersection for consecutive rational unit-circle normals.
    normals = []
    for j in range(count+1):
        p=F(j,count)
        normals.append((2*p/(1+p*p),(1-p*p)/(1+p*p)))
    yield F(0),F(1)
    for (a,b),(c,d) in zip(normals,normals[1:]):
        det=a*d-b*c
        yield (d-b)/det,(a-c)/det


def directions(count,equator):
    eta=F(31,200)
    assert 3*(1+eta)**2>=4
    for z,rho in ([(F(0),F(1))] if equator else rings(count)):
        for sign in ((1,) if z==0 else (1,-1)):
            yield (z,sign*rho,sign*rho*eta)


def run(args):
    cone = Cone()
    vertices = list(directions(args.rings,args.equator))
    seen = set()
    leaves = nodes = inherited = 0
    limit = args.limit
    def visit(l,r,b,h,depth):
        nonlocal leaves,nodes,inherited
        nodes+=1
        if args.outer:
            # Physical heavy mean. Either a smaller heavy ray suffices, or in
            # the equal-heavy theorem all five rays meet the upper floor.
            amp=lambda q: 2*q/(1+q*q)
            low=amp(l)**2+amp(b)**2
            high=amp(r)**2+amp(h)**2
            small=1-low/2<=F(10759,40000)
            equal_heavy=args.equator or args.diagonal
            balanced=(1-high/2>=F(1109,2000) and (1+low)/3>=F(1109,2000))
            if small or (equal_heavy and balanced):
                inherited+=1
                leaves+=1
                return
        # Each labelled angle may vary independently in the closed rectangle.
        for u,v in product(controls(l,r),controls(b,h)):
            for w in vertices:
                key=(u,v,w)
                if key in seen:
                    continue
                if not cone.certify(target(u,v,w,args.visibility)):
                    if depth>=limit:
                        raise RuntimeError(f'unclosed rectangle {(l,r,b,h)} at {w}')
                    if args.diagonal:
                        assert l==b and r==h
                        m=(l+r)/2
                        visit(l,m,l,m,depth+1)
                        visit(m,r,m,r,depth+1)
                    elif r-l >= h-b:
                        m=(l+r)/2
                        visit(l,m,b,h,depth+1)
                        visit(m,r,b,h,depth+1)
                    else:
                        m=(b+h)/2
                        visit(l,r,b,m,depth+1)
                        visit(l,r,m,h,depth+1)
                    return
                seen.add(key)
        leaves+=1
    visit(args.lo,args.hi,args.lo,args.hi,0)
    assert nodes==2*leaves-1
    print('pair atlas',args.visibility,(args.lo,args.hi),'equator',args.equator,
          'diagonal',args.diagonal,'inherited',inherited,'vertices',len(vertices),'nodes',nodes,'leaves',leaves,'exact controls',len(seen),
          'solver calls',cone.nsolve,'reuse',cone.hits,flush=True)


def angular_atlas(args):
    """Subdivide the physical polar angle before enclosing its circle arc."""
    t=args.visibility
    assert t<=F(1983,2500) and 0<=args.lo<=args.hi<=1
    cone=Cone()
    seen=set()
    nodes=leaves=inherited=0
    def circle(p):
        return 2*p/(1+p*p),(1-p*p)/(1+p*p)
    def amp2(p):
        return circle(p)[0]**2
    def smallest(A,C,z):
        return (2-A-C-abs(A-C)*z)/2
    def visit(iv,depth):
        nonlocal nodes,leaves,inherited
        nodes+=1
        (a,b),(c,d),(l,r)=iv
        z0,x0=circle(l)
        z1,x1=circle(r)
        A,C=amp2(a),amp2(c)
        if (smallest(A,C,z0)<=F(10759,40000) or
            ((1+A+C)/3>=F(1109,2000) and smallest(amp2(b),amp2(d),z1)>=F(1109,2000))):
            leaves+=1
            inherited+=1
            return
        det=z0*x1-x0*z1
        tip=((x1-x0)/det,(z0-z1)/det)
        for u,v in product(controls(a,b),controls(c,d)):
            for z,rho in ((z0,x0),(z1,x1),tip):
                for sign in ((1,-1) if rho and z else (1,)):
                    w=(z,sign*rho,sign*rho*F(31,200))
                    key=(u,v,w)
                    if key in seen:
                        continue
                    if not cone.certify(target(u,v,w,t)):
                        if depth>=args.limit:
                            raise RuntimeError(f'unclosed physical box {iv} vertex {w}')
                        axis=max(range(3),key=lambda i:(2,2,1)[i]*(iv[i][1]-iv[i][0]))
                        lo,hi=iv[axis]
                        for child in ((lo,(lo+hi)/2),((lo+hi)/2,hi)):
                            bounds=list(iv)
                            bounds[axis]=child
                            visit(bounds,depth+1)
                        return
                    seen.add(key)
        leaves+=1
    visit([(args.lo,args.hi),(args.lo,args.hi),(F(0),F(1))],0)
    assert nodes==2*leaves-1
    print('full Fourier angular chart',args.lo,args.hi,t,'nodes',nodes,'leaves',leaves,
          'inherited',inherited,'exact controls',len(seen),'solves',cone.nsolve,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--lo',type=F,default=F(0))
    p.add_argument('--hi',type=F,default=F(1,3))
    p.add_argument('--visibility',type=F,default=F(1983,2500))
    p.add_argument('--rings',type=int,default=4)
    p.add_argument('--limit',type=int,default=9)
    p.add_argument('--equator',action='store_true')
    p.add_argument('--outer',action='store_true')
    p.add_argument('--diagonal',action='store_true')
    p.add_argument('--angular',action='store_true')
    args=p.parse_args()
    assert 0<=args.lo<=args.hi<=1 and (not args.outer or args.visibility<=F(1983,2500))
    angular_atlas(args) if args.angular else run(args)
