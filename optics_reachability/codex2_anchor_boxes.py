"""Interval verification of the full three-branch inverse over anchor boxes."""
from itertools import combinations, product
from pathlib import Path
from flint import acb, acb_poly, arb
from codex2_tangent_boxes import E, ONE, ZERO, herm, tri


def excluded(rows):
    h=[[herm(r,s) for s in rows] for r in rows]
    for i,j,k in combinations(range(4),3):
        a,b,c=h[i][j],h[i][k],h[j][k]
        if all(v.contains(0) for v in (a-b,a-c,a.imag)) and not a.real>0:
            return False
    forms=[]
    for i,j in combinations(range(4),2):
        k,l=[k for k in range(4) if k not in (i,j)]
        forms.append((h[i][k]*h[j][l]-h[i][l]*h[j][k],h[i][k]+h[j][l]-h[i][l]-h[j][k]))
    if any(not (a*d-b*c).contains(0) for (a,b),(c,d) in combinations(forms,2)):
        return True
    for a,b in forms:
        if b.contains(0):
            continue
        s=-a/b
        if not s.imag.contains(0) or s.real<0:
            return True
        for i,j,k in ((0,1,2),(1,2,3),(2,3,0),(3,0,1)):
            if (h[j][k]+s).contains(0):
                continue
            u=-(h[j][i]+s)*(h[i][k]+s)/(h[j][k]+s)
            if not u.imag.contains(0) or u.real<0:
                return True
    return False


def cubic_roots(poly):
    for tol in (1e-23,1e-15,1e-9,1e-5,None):
        try:
            return poly.roots(tol=tol,maxprec=192)
        except ValueError:
            continue
    raise ValueError('unresolved cubic cluster')


def check(anchor):
    a,b=anchor
    e,f,z=[ONE,ZERO,-a],[ZERO,ONE,-b],E[2]
    normal=tri(f,f,f)
    if normal.contains(0):
        return False
    def F(u,v,w):
        return tri(u,v,w)/normal
    roots=cubic_roots(acb_poly([F(e,e,e),3*F(e,e,f),3*F(e,f,f),1]))
    if len(roots)!=3:
        return False
    k=[]
    for i,r in enumerate(roots):
        j,l=(i+1)%3,(i+2)%3
        u=[v+r*w for v,w in zip(e,f)]
        k.append(3*F(u,u,z)/((r-roots[j])*(r-roots[l])))
    kp=[k[(i+1)%3]*k[(i+2)%3] for i in range(3)]
    rx=-sum(r*p for r,p in zip(roots,kp))-3*F(e,z,z)
    ry=sum(kp)-3*F(f,z,z)
    rz=k[0]*k[1]*k[2]-F(z,z,z)
    k0,k1,k2=roots
    p0=(-rx-k1*ry)/(k0-k1)
    v0=(k1-k2)/(k0-k1)
    ps=[acb_poly([p0,v0]),acb_poly([ry-p0,-1-v0]),acb_poly([0,1])]
    h=(sum(p*v for p,v in zip(ps,k))-rz)*.5
    poly=ps[0]*ps[1]*ps[2]-h*h
    if poly.degree()!=3 or poly[3].contains(0):
        return False
    opts=cubic_roots(poly)
    if len(opts)!=3:
        return False
    for t in opts:
        pairs=[p(t) for p in ps]
        if any(p.contains(0) for p in pairs):
            return False
        cs=[h(t)/p for p in pairs]
        if any(c.contains(0) for c in cs):
            return False
        m=[[(u+(ki-c)*w)/c for u,w in zip((-r,ONE,ZERO),(a,b,ONE))]
           for r,ki,c in zip(roots,k,cs)]
        if not excluded(m+[[a,b,ONE]]):
            return False
    return True


def signed_anchor():
    text=Path(__file__).with_name('CODEX_ROUND.md').read_text().split('<!-- dyadic signed -->')[1]
    vals=iter([arb(int(i))/2**240 for i in text.split(chr(96)*3)[1].split()[1:]])
    rows=[[None]*4 for _ in range(4)]
    for col in range(4):
        for i in range(4):
            if i<3 and col==(1,1,0)[i]:
                rows[i][col]=ONE
            else:
                rows[i][col]=acb(next(vals),0 if (i,col)==(0,3) else next(vals))
    return [u/rows[3][2] for u in rows[3][:2]]


def radius(anchor):
    for e in range(4,65,2):
        r=arb(0,2.**-e)
        try:
            if check([x+acb(r,r) for x in anchor]):
                return e
        except (ValueError,ZeroDivisionError):
            pass
    raise ArithmeticError('anchor box did not certify')


def main():
    # A rational Householder unitary supplies an independent physical sign control.
    v=(1,2,3,4,5)
    unit=[[acb(int(i==j))-acb(2*v[i]*v[j])/55 for j in range(5)] for i in range(5)]
    rows=[[u/unit[i][3] for u in unit[i][:3]] for i in range(4)]
    vacuum=[r[4]/r[3] for r in unit[:4]]
    assert all((herm(rows[i],rows[j])+1+vacuum[i]*vacuum[j].conjugate()).contains(0)
               for i,j in combinations(range(4),2))
    assert not excluded(rows)
    grouped={}
    for i,j,k,l in product((-1,0,1),repeat=4):
        center=[acb(i/4+.0625,j/4+.03125),acb(k/4+.09375,l/4+.015625)]
        e=radius(center)
        grouped[e]=grouped.get(e,0)+1
    print('81 generic four-real-dimensional boxes, all three branches excluded',sorted(grouped.items()))
    print('signed anchor, all three branches excluded, dyadic half-width exponent',radius(signed_anchor()))


if __name__=='__main__':
    main()
