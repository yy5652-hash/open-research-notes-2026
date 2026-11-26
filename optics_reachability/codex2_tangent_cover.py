"""Compact interval cover with local Taylor models of the tangent covariants."""
import argparse
import itertools
import time
from collections import Counter
from flint import acb, arb, acb_poly, acb_series, ctx
import codex2_tangent_boxes as geom

ctx.cap=26
POLY=acb_poly
X=POLY([0,1])
PONE=POLY([1])
ZERO=acb(0)
ONE=acb(1)
BOUND=arb(3)/4  # sup |normalized local parameter| <= sqrt(1/2)
ORDER=16


class Element:
    """P(x)+y Q(x) in a quadratic function field, y^2=g."""
    def __init__(self,a,b=0):
        self.a,self.b=POLY(a),POLY(b)
    def __add__(self,b):
        if isinstance(b,Element):
            return Element(self.a+b.a,self.b+b.b)
        return Element(self.a+b,self.b)
    __radd__=__add__
    def __sub__(self,b):
        return self+(-b)
    def __neg__(self):
        return Element(-self.a,-self.b)
    def __mul__(self,b):
        if isinstance(b,Element):
            return Element(self.a*b.a+self.b*b.b*self.g,self.a*b.b+self.b*b.a)
        return Element(self.a*b,self.b*b)
    __rmul__=__mul__


def dot(a,b):
    return sum((v*w for v,w in zip(a,b)),Element(0))

def covariants(cols,roots,ti,outer,alternate,slopes=False):
    e=roots[ti]
    f,g=[r-e for i,r in enumerate(roots) if i!=ti]
    a,b=-f-g,f*g
    # Physical point = C (x,y,1)^T, with x measured relative to the torsion root.
    v,w,c=cols
    C=[v,w,[z+e*u for z,u in zip(c,v)]]
    adj=[geom.cross(C[(i+1)%3],C[(i+2)%3]) for i in range(3)]
    def physical(line):
        return [dot(line,col) for col in zip(*adj)]
    if outer:
        # x=1/u, s=y/x^2, s^2=u(1+au+bu^2).
        H=1+a*X+b*X**2
        Element.g=X*H
        A=[Element(3*X+2*a*X**2+b*X**3),Element(0,-2*X),Element(-1+b*X**2)]
        B=[Element(1+2*a*X+3*b*X**2),Element(0,2),Element(b*X-b**2*X**3)]
        D=[Element((1+b*X**2)*H),Element(0,b*X**2-1),Element(-2*b*X*H)]
    else:
        H=X**2+a*X+b
        Element.g=X*H
        A=[Element(3*X**2+2*a*X+b),Element(0,-2),Element(-X**3+b*X)]
        B=[Element(3*b*X+2*a*X**2+X**3),Element(0,2*X),Element(b*X**2-b**2)]
        if alternate:
            D=[Element(0,X**2+b),Element(X*(b-X**2)),Element(0,-2*b*X)]
        else:
            D=[Element((X**2+b)*H),Element(0,b-X**2),Element(-2*b*X*H)]
    D,A,B=map(physical,(D,A,B))
    r,qa,pb=geom.cross(A,B),geom.cross(B,D),geom.cross(D,A)
    def pol(p,q):
        return [dot(p,[dot(q,row) for row in plane]) for plane in geom.T]
    both=pol(qa,pb)
    m0,m1,m2=6*dot(r,both),3*dot(qa,both),3*dot(pb,both)
    M=[m0*d+m1*u+m2*v for d,u,v in zip(D,A,B)]
    rr=pol(r,r)
    coefficients=[m0,m1,m2] if slopes else M
    return D+A+B+coefficients+[3*dot(pb,rr),3*dot(qa,rr)]


def abs_tail(poly,n):
    return sum((abs(c).upper()*BOUND**i for i,c in enumerate(poly.coeffs()) if i>=n),arb(0))

def translated(forms,loc,yscale):
    return [(v.a(loc),v.b(loc)*yscale) for v in forms]

def make_model(forms,g,center,half):
    arg=POLY([center,2*half])
    gp=g(arg)
    if gp[0].contains(0):
        return
    unit=max((1,-1,1j,-1j),key=lambda u:float((u*gp[0]).real.mid()))
    y=POLY(acb_series((gp*unit).coeffs(),prec=ORDER).sqrt().coeffs())*(1/acb(unit).sqrt())
    low=abs(y[0]).lower()-abs_tail(y,1)
    rem=abs_tail(gp-y*y,0)
    if not (low>0 and rem<low**2/2):
        return
    yerr=(rem/low).upper()
    output=[[],[]]
    for a,b in forms:
        p,q=a(arg),b(arg)
        err0=yerr*abs_tail(q,0)
        pq=y*q
        for data,sgn in zip(output,(1,-1)):
            full=p+sgn*pq
            err=(err0+abs_tail(full,ORDER)).upper()
            data.append((full.truncate(ORDER),acb(arb(0,err),arb(0,err))))
    return output

def assess(data,z):
    def value(i):
        p,e=data[i]
        return p(z)+e
    D,A,B=([value(i+j) for i in range(3)] for j in (0,3,6))
    h=geom.herm
    x,y,k=h(D,A),h(D,B),h(A,B)
    cyc=x*k*y.conjugate()
    if not cyc.imag.contains(0) or cyc.real>0:
        return True
    M=[value(i) for i in range(9,12)]
    ca,cb=value(12),value(13)
    HA,HB,HD=h(A,M),h(B,M),h(D,M)
    norm=h(D,D).real
    if y.contains(0) and (abs(HB)-2*norm*abs(cb)).contains(0):
        return False
    if x.contains(0) and (abs(HA)-2*norm*abs(ca)).contains(0):
        return False
    if k.contains(0) and (ca*y.conjugate()-cb*x.conjugate()).contains(0):
        return False
    tk=-x.conjugate()*y
    u=ca*y.conjugate()-cb*x.conjugate()
    Jk=2*(norm*k+tk)*u
    K=HA*y.conjugate()-HB*x.conjugate()
    if not (abs(Jk)-abs(k*K)).contains(0):
        return True
    if x.contains(0) or k.contains(0):
        return False
    t=(tk/k).real
    if t<0:
        return True
    R=norm+t
    L=HD+t*HA/x.conjugate()+(2*t*R*ca/x.conjugate()).conjugate()
    return not ((2*R*u)*L-K*L.conjugate()).contains(0)

def selfcheck(forms,g,coords,ti,cols,roots):
    # Point comparison to independent secant / gradient construction in original coordinates.
    z=acb(.41,.23)
    y=g(z).sqrt()
    a,b=coords
    xx=a(z)
    outer=(b=='outer')
    x0=(1/xx if outer else xx)+roots[ti]
    pts=geom.points(cols,roots,0,x0,ti)
    W,A,B=([u(z)+y*v(z) for u,v in forms[i:i+3]] for i in (0,3,6))
    def match(p,q):
        return all(v.contains(0) for v in (geom.dot(W,p),geom.dot(W,q),
                                            geom.dot(A,p),geom.dot(B,q)))
    assert any(match(p,q) for p,q in pts)

def charts(cols,roots,ti):
    e=roots[ti]
    shifts=[ZERO]+[r-e for i,r in enumerate(roots) if i!=ti]
    assert min(abs(x-y) for j,x in enumerate(shifts) for y in shifts[j+1:])>arb(1)/8
    reg=[covariants(cols,roots,ti,False,alt) for alt in (False,True)]
    ordinary_g=X*(X-shifts[1])*(X-shifts[2])
    for idx,forms in enumerate(reg):
        selfcheck(translated(forms,X,PONE),ordinary_g,(X,'inner'),ti,cols,roots)
    yield 'x',4.,[(f.a,f.b) for f in reg[0]],ordinary_g,shifts,[(f.a,f.b) for f in reg[1]]
    for i,r in enumerate(shifts):
        arg=r+X**2
        other=[arg-s for j,s in enumerate(shifts) if j!=i]
        yield 'root'+str(i),.125,translated(reg[int(i!=0)],arg,X),other[0]*other[1],[],None
    oo=covariants(cols,roots,ti,True,False)
    a,b=-(shifts[1]+shifts[2]),shifts[1]*shifts[2]
    arg=X**2
    forms=translated(oo,arg,X)
    g=1+a*arg+b*arg**2
    selfcheck(forms,g,(arg,'outer'),ti,cols,roots)
    yield 'infty',.5,forms,g,[],None

def cover(cols,roots,ti,name,radius,forms,g,shifts,other,end,cap):
    stack=[(0j,radius,0,None)]
    solved=Counter()
    todo=Counter()
    while stack and time.monotonic()<end:
        center,half,depth,env=stack.pop()
        zbox=acb(arb(center.real,half),arb(center.imag,half))
        if shifts and any(abs(zbox-r)<arb(1)/64 for r in shifts):
            solved['root chart']+=1
            continue
        if env is None:
            chosen=other if shifts and abs(center)>.08 else forms
            # Avoid repeated translations above the local injectivity scale.
            model=make_model(chosen,g,acb(center),half) if half<=.126 else None
            if model is not None:
                env=(model,center,half,depth)
        if env is not None:
            model,c,h,base=env
            local=(zbox-acb(c))/(2*h)
            if all(assess(m,local) for m in model):
                solved['excluded']+=1
                continue
            if depth-base>=5:
                env=None
        if depth>=cap:
            todo[depth]+=1
        else:
            stack.extend((center+half*.5*complex(i,j),half*.5,depth+1,env)
                         for i,j in itertools.product((-1,1),repeat=2))
    todo.update(s[2] for s in stack)
    print('torsion',ti,name,dict(solved),'pending',dict(sorted(todo.items())),flush=True)
    return not todo

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--torsion',type=int,choices=range(3))
    p.add_argument('--chart')
    p.add_argument('--seconds',type=int,default=1800)
    p.add_argument('--depth',type=int,default=24)
    args=p.parse_args()
    end=time.monotonic()+args.seconds
    cols,roots=geom.weierstrass()
    done=[]
    for ti in range(3):
        if args.torsion is not None and ti!=args.torsion:
            continue
        for name,rad,forms,g,shifts,more in charts(cols,roots,ti):
            if args.chart and name!=args.chart:
                continue
            done.append(cover(cols,roots,ti,name,rad,forms,g,shifts,more,end,args.depth))
    print('covered charts',sum(done),'of',len(done),'global tangent complete',len(done)==15 and all(done))

if __name__=='__main__':
    main()
