"""Exact two-scalar atlas for the (p,p,p,q,q) profile, with two free phases."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from time import monotonic
from codex_round10_interval import I, Jet, UNIT, ZERO, ONE, const
from codex_round9_cone import Cone, EYE, add, sub, scale

T = F(1983,2500)
R = F(2,3)  # any three-dimensional POVM has this inherited visibility
INDEX = ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))
ONE_J, TWO, HALF = map(const,(1,2,F(1,2)))
P = F(9,20)
Q = F(33,40)


def trig(x):
    xx=x*x
    den=(ONE_J+xx).inv()
    return ((ONE_J-xx)*den, TWO*x*den)


def fields(x,y,p=None):
    """Six independent scalar entries of a real symmetric matrix or skew upper part."""
    p=const(P) if p is None else p
    cs,sn=trig(x)
    rad=(const(3)*p-ONE_J).sqrt()
    a,b=rad*sn,rad*cs
    c,s=trig(y)
    ac,bs=a*c,b*s
    D=ac*ac + bs*bs
    inv=(ONE_J-D).inv()
    r=((ONE_J-p)*inv).sqrt()
    z=((p-D)*inv).sqrt()
    U=[r*ac,r*bs,z]
    V=[-a*s,b*c,const(0)]
    W=[-z*ac,-z*bs,r]
    av=a*a
    bv=b*b
    heavy=[(ONE_J-av)*HALF,(ONE_J-bv)*HALF,const(0)]
    g=((ONE_J-av)*(ONE_J-bv)).sqrt()*HALF
    e=TWO*sum((v*w for v,w in zip(V,W)),const(0))
    d=sum((w*w-v*v for w,v in zip(W,V)),const(0))
    norm=(d*d+e*e).sqrt()
    f,h=d/norm,e/norm
    single=[]; center=[]; real=[]; imag=[]; heav=[]; cross=[]
    for i,j in INDEX:
        A=U[i]*U[j]
        H=heavy[i] if i==j else const(0)
        K=(const(int(i==j))-TWO*H-A)*HALF
        B=(f*(V[i]*W[j]+W[i]*V[j])+h*(V[i]*V[j]-W[i]*W[j]))*HALF
        C=(V[i]*W[j]-W[i]*V[j])*HALF
        single.append(A);center.append(K);real.append(B);imag.append(C)
        heav.append(H);cross.append(g if (i,j)==(0,1) else const(0))
    return single,center,real,imag,heav,cross


def polygon():
    # Rays through rational points of the unit circle in real and sqrt(3) units.
    vertices=set()
    for sign in (1,-1):
        x,y=F(1),sign*F(31,200)
        for _ in range(6):
            vertices.add((x,y))
            x,y=(x-3*y)/2,(x+y)/2
    assert len(vertices)==12
    # Negation swaps the pair labels. Conjugation acts on both pairs together.
    half=sorted((a,b) for a,b in vertices if a>0)
    assert len(half)==6
    return [(l,h) for l,h in product(half,repeat=2) if l[1]>0]


def enforce_trace(v,tr):
    return (v[0],v[1],tr-v[0]-v[1],*v[3:])


def pack(v):
    return (v[0],v[1],v[2],v[3],0,v[4],0,v[5],0)


def pair_split(real,imag,point):
    a,b=point
    return (a*real[0],a*real[1],a*real[2],
            a*real[3],b*imag[3],a*real[4],b*imag[4],a*real[5],b*imag[5])


def node_values(x,y,p=None):
    p=P if p is None else p
    q=3*(1-p)/2
    vals=fields(const(x),const(y),const(p))
    groups=[]
    for group in vals:
        assert all(v.v.hi-v.v.lo <= UNIT//10**8 for v in group)
        groups.append([v.v.mid() for v in group])
    single,_,real,imag,heav,cross=groups
    A=enforce_trace(pack(single),p)
    H=enforce_trace(pack(heav),q)
    K=scale(F(1,2),sub(sub(EYE,A),scale(2,H)))
    real[2]=-real[0]-real[1]
    return A,K,real,imag,H,cross


def target(node,lp,hp,strong,p=None):
    p=P if p is None else p
    q=3*(1-p)/2
    A,K,real,imag,H,cross=node
    B=pair_split(real,imag,lp)
    C=pair_split(cross,cross,hp)
    effects=[A,add(K,B),sub(K,B),add(H,C),sub(H,C)]
    return [add(scale(strong,v),scale((1-strong)*w/3,EYE))
            for v,w in zip(effects,(p,p,p,q,q))]


def row_bound(group):
    # Hermitian operator norm is at most the largest absolute row sum.
    a,b,c,x,y,z=group
    return max(a+x+y,b+x+z,c+y+z)


def curvature(bounds,axis):
    x0,x1,y0,y1=bounds
    x=Jet(I.hull(x0,x1),ONE if axis==0 else ZERO)
    y=Jet(I.hull(y0,y1),ONE if axis==1 else ZERO)
    A,K,B,C,H,G=[[v.e.bound() for v in group] for group in fields(x,y)]
    # The second derivative divided by two; the actual phases stay on their circles.
    light=row_bound([k+b+c for k,b,c in zip(K,B,C)])
    heavy=row_bound([h+g for h,g in zip(H,G)])
    return max(F(row_bound(A),UNIT)/P,F(light,UNIT)/P,F(heavy,UNIT)/Q)


def run(args):
    global P,Q
    P=args.p
    Q=3*(1-P)/2
    assert F(1,3)<P<F(1,2)
    phase=polygon()
    strong=args.strong
    budget=(1-T/strong)*R/(3*T)-F(1,10**6)
    assert budget>0
    start=monotonic()
    cone=None if args.mesh else Cone()
    decisions,leaves,nodes,tests=0,0,0,0
    seen=set()
    def node(x,y):
        nonlocal nodes,tests
        key=(x,y)
        if key in seen:
            return
        if cone:
            values=node_values(x,y)
            for lp,hp in phase:
                if not cone.certify(target(values,lp,hp,strong)):
                    raise RuntimeError(f'uncertified x={x} y={y} light={lp} heavy={hp} s={strong}')
                tests+=1
        seen.add(key);nodes+=1
    def visit(rect,depth):
        nonlocal decisions,leaves
        decisions+=1
        xl,xr,yl,yr=rect
        dx,dy=xr-xl,yr-yl
        try:
            # Bound curvature on subboxes without enlarging the interpolation grid.
            m=args.pieces
            bx=by=F(0)
            for i,j in product(range(m),repeat=2):
                box=(xl+dx*i/m,xl+dx*(i+1)/m,yl+dy*j/m,yl+dy*(j+1)/m)
                bx=max(bx,curvature(box,0))
                by=max(by,curvature(box,1))
            ex,ey=bx*dx*dx/4,by*dy*dy/4
            close=ex+ey <= budget
            splitx=ex>=ey
        except ArithmeticError:
            close=False
            splitx=2*dx>=dy
        if close:
            for x,y in product((xl,xr),(yl,yr)):
                node(x,y)
            leaves+=1
            if leaves%100==0:
                print('progress',leaves,nodes,tests,'sec',int(monotonic()-start),flush=True)
            return
        assert depth<20,rect
        xm,ym=(xl+xr)/2,(yl+yr)/2
        if splitx:
            visit((xl,xm,yl,yr),depth+1)
            visit((xm,xr,yl,yr),depth+1)
        else:
            visit((xl,xr,yl,ym),depth+1)
            visit((xl,xr,ym,yr),depth+1)
    visit((args.xlo,args.xhi,args.ylo,args.yhi),0)
    print('complete',decisions,leaves,nodes,tests,'solves',cone.nsolve if cone else 0,
          's',strong,'p',P,'sec',round(monotonic()-start,1),flush=True)


if __name__=='__main__':
    parser=ArgumentParser()
    for key,val in [('xlo','0'),('xhi','5/12'),('ylo','0'),('yhi','1'),
                    ('strong','33/40'),('p','9/20')]:
        parser.add_argument('--'+key,type=F,default=F(val))
    parser.add_argument('--pieces',type=int,default=1)
    parser.add_argument('--mesh',action='store_true')
    run(parser.parse_args())
