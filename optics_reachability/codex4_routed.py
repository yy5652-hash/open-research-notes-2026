"""Projective routed-root tests, including interval transport over base squares."""
import argparse
from collections import Counter, deque
from itertools import product
from math import comb
from time import monotonic

import numpy as np
from flint import acb, acb_poly, arb, ctx

from codex2_tangent_boxes import cross, det, herm, polar, tri, weierstrass
from codex2_tangent_cover import X, covariants, make_model, translated

ctx.prec = 192


def cbar(poly):
    return acb_poly([z.conjugate() for z in poly.coeffs()])


def homogeneous(poly, num, den, degree):
    return sum(poly[i] * num**i * den**(degree-i) for i in range(degree+1))


def equations(data, full=True):
    md, a, b, c, d, ad, db, aa, ab = data
    v = acb_poly([0, 1])
    pn, pd = acb_poly([-c*b, md, -c]), 2*v
    num, den = -d*pd-ad*pn, db*pd+ab*pn
    # Fixed points of Rbar R, in the physical v coordinate (degree at most 5).
    fixed = homogeneous(cbar(num),num,den,2)-v*homogeneous(cbar(den),num,den,2)
    if not full:
        return fixed
    # Imaginary parts of h12 and h13, with their denominators cleared.
    h = pn**2-a*pd**2
    hbar_at_r = homogeneous(cbar(h),num,den,4)
    u = ad.conjugate()*pd+aa*pn
    k = ad.conjugate()+ab.conjugate()*v
    s12 = h*homogeneous(cbar(u),num,den,2)**2-hbar_at_r*u**2
    s13 = (c.conjugate()*h*num*(num**2-b.conjugate()*den**2)*(ad*den+ab*num)
           -c*v*hbar_at_r*(v**2-b)*k)
    return fixed, s12, s13, num, den


def from_raw(raw):
    D, A, B = [raw[i:i+3] for i in (0, 3, 6)]
    md, ma, mb, ca, cb = raw[9:]
    if any(z.contains(0) for z in (ca, cb, ma, mb, det([D, A, B]))):
        return None
    return (md/ca, ma/ca, mb/cb, cb/ca, herm(D,D).real,
            herm(A,D), herm(D,B), herm(A,A).real, herm(A,B))


def raw_from_lines(D, A, B, trilinear=tri):
    r, u, v = cross(A,B), cross(B,D), cross(D,A)
    return D+A+B+[6*trilinear(r,u,v), 3*trilinear(u,u,v), 3*trilinear(u,v,v),
                  3*trilinear(v,r,r), 3*trilinear(u,r,r)]


def root_disks(f):
    """Prove five disjoint Rouché disks in C, or indicate failure."""
    if f[5].contains(0):
        return None
    coeffs = f.coeffs()
    roots = np.roots([complex(z.mid()) for z in reversed(coeffs)])
    disks = []
    for k, root in enumerate(roots):
        if not np.isfinite(root):
            return None
        z = acb(complex(root))
        v = [sum((comb(j,i)*coeffs[j]*z**(j-i) for j in range(i,6)), acb(0))
             for i in range(6)]
        derivative = v[1].abs_lower()
        if derivative <= 0:
            return None
        limit = min(abs(root-w) for j,w in enumerate(roots) if j != k)/4
        r = max(2.**-45*max(1,abs(root)),float(v[0].abs_upper()/derivative)*1.5)
        for _ in range(4):
            if r >= limit:
                return None
            if v[0].abs_upper()+sum(v[i].abs_upper()*arb(r)**i for i in range(2,6)) < derivative*r:
                if any(not (abs(z-w)>arb(r)+arb(s)) for w,s in disks):
                    return None
                disks.append((z,r))
                break
            r *= 2
        else:
            return None
    return [z+acb(arb(0,r),arb(0,r)) for z,r in disks]


def test_root(data, z):
    md, a, b, c, d, ad, db, aa, ab = data
    if z.contains(0):
        return False
    p = (md-c*(z+b/z))/2
    w = z.conjugate()
    av = ad+ab*w
    if not (d+db*w+p*av).contains(0):
        return True
    h = p**2-a
    phase12 = h*(ad+aa*p.conjugate())**2
    if not phase12.imag.contains(0) or phase12.real < 0:
        return True
    # Divide h12 and h13 by the same strictly positive factor 4|H|^2/|c|^2.
    h13 = (h/abs(h))*c.conjugate()*((z-b/z)/2).conjugate()*av
    if not h13.is_finite():
        return False
    if not h13.imag.contains(0) or h13.real > 0:
        return True
    real12 = abs(h)*aa-(d+2*(p*ad).real+abs(p)**2*aa)
    return real12 > 0 or not (real12-h13.real).contains(0)


def solves(raw):
    data = from_raw(raw)
    if data is None:
        return False
    disks = root_disks(equations(data,full=False))
    return disks is not None and all(test_root(data,z) for z in disks)


def charts(cols, roots, t):
    offsets = [item-roots[t] for j,item in enumerate(roots) if j!=t]
    g = X*(X-offsets[0])*(X-offsets[1])
    inner = [covariants(cols,roots,t,False,alt,slopes=True) for alt in (False,True)]
    yield "x", 4., [(f.a,f.b) for f in inner[0]], g, [acb(0),*offsets]
    for i, e in enumerate([acb(0),*offsets]):
        z=e+X**2
        factors=[z-r for j,r in enumerate([acb(0),*offsets]) if i!=j]
        yield "root"+str(i), .125, translated(inner[int(i!=0)],z,X), factors[0]*factors[1], []
    outer = covariants(cols,roots,t,True,False,slopes=True)
    a, b = -sum(offsets), offsets[0]*offsets[1]
    yield "infty", .5, translated(outer,X**2,X), 1+a*X**2+b*X**4, []


def evaluate(model, z):
    return [p(z)+err for p,err in model]


def witnesses(cols, roots):
    for t in range(3):
        _,_,forms,g,_=next(charts(cols,roots,t))
        loc=acb(arb(5)/16,arb(7)/32)
        result=[]
        for y in (g(loc).sqrt(),-g(loc).sqrt()):
            data=from_raw([a(loc)+y*b(loc) for a,b in forms])
            assert data is not None
            a,b,c,*_=equations(data)
            assert (a.degree(), b.degree(), c.degree()) == (5,12,12)
            boxes=root_disks(a)
            assert boxes is not None
            bounds=[]
            for poly in (b,c):
                floor=a[5].abs_lower()**12
                for z in boxes:
                    floor*=poly(z).abs_lower()
                assert floor>0
                bounds.append(floor.lower().str(8))
            result.append(tuple(bounds))
        print('nonzero resultants',t,result,flush=True)


def sample_patches(cols,roots):
    half=arb(2)**-24
    local=acb(arb(0,arb(1)/2),arb(0,arb(1)/2))
    for t in range(3):
        _,_,forms,g,_=next(charts(cols,roots,t))
        counts=Counter()
        for i,j in product(range(-2,3),repeat=2):
            center=acb(arb(3*i+1)/4,arb(3*j+1)/4)
            model=make_model(forms,g,center,half)
            excluded=sum(solves(evaluate(sheet,local)) for sheet in model) if model is not None else 0
            counts[excluded]+=1
        print('sample base squares, excluded sheets per square',t,dict(sorted(counts.items())))


def cover(forms,g,shifts,radius,depth_cap,end):
    work=deque([(0j,radius,0,None)])
    counts=Counter()
    while work and monotonic() < end:
        center, half, depth, env=work.popleft()
        box=acb(arb(center.real,half),arb(center.imag,half))
        if any(abs(box-r)<arb(1)/64 for r in shifts):
            counts['delegated to root chart']+=1
            continue
        if env is None and half<=.126:
            model=make_model(forms,g,acb(center),half)
            if model is not None:
                env=model,center,half,depth
        if env is not None:
            model,c,h,start=env
            local=(box-acb(c))/(2*h)
            if all(solves(evaluate(sheet,local)) for sheet in model):
                counts['excluded']+=1
                counts['area units']+=4**(depth_cap-depth)
                continue
            if depth-start>=4:
                env=None
        if depth == depth_cap:
            counts['unresolved']+=1
            continue
        quarter=half/2
        work.extend((center+quarter*complex(i,j),quarter,depth+1,env)
                    for i,j in product((-1,1),repeat=2))
    counts['pending']+=len(work)
    return dict(counts)


def controls():
    # Exact orthogonal real survivors, plus a genuinely complex fourth row.
    m=[[acb(i) for i in row] for row in ((1,1,1),(1,-1,-1),(-1,1,-1),(1+2j,2-3j,3+1j))]
    def cubic(x,y,z):
        from codex2_tangent_boxes import dot
        return sum(dot(m[i],x)*dot(m[j],y)*dot(m[k],z)/6
                   for i,j,k in product(range(4),repeat=3) if len({i,j,k})==3)
    P,Q=cross(m[0],m[1]),cross(m[2],m[3])
    E=[[acb(int(i==j)) for i in range(3)] for j in range(3)]
    D=cross(P,Q)
    A,B=([cubic(e,Z,Z) for e in E] for Z in (P,Q))
    from codex2_tangent_boxes import dot
    dual=[cross(A,B),cross(B,D),cross(D,A)]
    v=dot(m[2],dual[2])/dot(m[2],dual[0])
    raw=raw_from_lines(D,A,B,cubic)
    data=from_raw(raw)
    assert data is not None
    f,s12,s13,n,d=equations(data)
    assert all(poly(v).contains(0) for poly in (f,s12,s13))
    assert (n(v)/d(v)-v.conjugate()).contains(0) and not test_root(data,v)
    print('exact routed control survived',flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--cover',action='store_true')
    parser.add_argument('--patches',action='store_true')
    parser.add_argument('--seconds',type=int,default=120)
    parser.add_argument('--depth',type=int,default=8)
    parser.add_argument('--torsion',type=int,choices=range(3))
    parser.add_argument('--chart',choices=('x','root0','root1','root2','infty'))
    args=parser.parse_args()
    controls()
    cols,roots=weierstrass()
    witnesses(cols,roots)
    if args.patches:
        sample_patches(cols,roots)
    if args.cover:
        tasks=[(t,name,r,f,g,sh) for t in range(3) if args.torsion in (None,t)
               for name,r,f,g,sh in charts(cols,roots,t) if args.chart in (None,name)]
        for t,name,r,f,g,sh in tasks:
            print('cover',t,name,args.depth,cover(f,g,sh,r,args.depth,
                  monotonic()+args.seconds/len(tasks)),flush=True)


if __name__=='__main__':
    main()
