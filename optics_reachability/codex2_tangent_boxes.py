"""Interval flex, Weierstrass coordinates and physical secants of target B."""
import itertools
import math

from flint import acb, acb_mat, acb_poly, arb, ctx
from codex_boundary_check import B, TARGET

ctx.prec=192
ZERO=acb(0)
ONE=acb(1)
E=[[acb(int(i==j)) for j in range(3)] for i in range(3)]
def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),ZERO)
def herm(a,b):
    return dot(a,[z.conjugate() for z in b])
def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def det(m):
    return dot(m[0],cross(m[1],m[2]))
def lin(cols,xyz):
    return [dot(s,xyz) for s in zip(*cols)]

T=[[[ZERO]*3 for _ in E] for _ in E]
for n,b in zip(TARGET['fock_basis_order'],B):
    val=b*arb(math.prod(map(math.factorial,n))).sqrt()/6
    for i,j,k in set(itertools.permutations(sum(([j]*u for j,u in enumerate(n)),[]))):
        T[i][j][k]=val

def polar(p,q):
    return [dot(p,[dot(row,q) for row in plane]) for plane in T]
def tri(a,b,c):
    return dot(a,polar(b,c))

def flex_system(p):
    g=polar(p,p)
    M=[[dot(row,p) for row in plane] for plane in T]
    cof=[cross(M[(i+1)%3],M[(i+2)%3]) for i in range(3)]
    h=[sum(cof[i][j]*T[i][j][k] for i in range(3) for j in range(3)) for k in range(2)]
    return acb_mat([[dot(p,g)],[det(M)]]),acb_mat([[3*g[0],3*g[1]],h])

def weierstrass():
    v=acb_mat([[acb(.4,.7)],[acb(-.3,.2)]])
    for _ in range(18):
        f,j=flex_system([*v,ONE])
        v=(v-j.solve(f)).mid()
    rad=arb(0,'1e-36')
    err=acb(rad,rad)
    p=[v[0,0]+err,v[1,0]+err,ONE]
    f,j=flex_system([*v,ONE])
    Y=j.inv().mid()
    _,J=flex_system(p)
    rem=acb_mat([[1,0],[0,1]])-Y*J
    assert max(sum(abs(rem[i,j]) for j in range(2)) for i in range(2))<1
    assert all(err.contains_interior(s) for s in -Y*f+rem*acb_mat([[err],[err]]))
    g=polar(p,p)
    j=max(range(3),key=lambda i:float(abs(g[i]).mid()))
    w=E[j]
    candidates=[[a-b*g[k]/g[j] for a,b in zip(E[k],w)] for k in range(3) if k!=j]
    v=max(candidates,key=lambda a:float(abs(det([a,p,w])).mid()))
    aa=3*tri(p,p,w)
    b=6*tri(v,p,w)
    d=3*tri(p,w,w)
    root=(-tri(v,v,v)/aa).sqrt()
    V=[x-y*b/(2*aa) for x,y in zip(v,p)]
    W=[x-y*d/(2*aa) for x,y in zip(w,p)]
    Y=[root*x for x in p]
    leading=tri(V,V,V)
    roots=acb_poly([tri(W,W,W)/leading,3*tri(V,W,W)/leading,
                    3*tri(V,V,W)/leading,1]).roots(tol=1e-27)
    shift=sum(roots,ZERO).mid()/3
    size=2.**math.ceil(math.log2(max(float(abs(r-shift).upper()) for r in roots)))
    W=[w+shift*v for w,v in zip(W,V)]
    V=[size*v for v in V]
    Y=[arb(size).sqrt()**3*y for y in Y]
    roots=[(r-shift)/size for r in roots]
    assert not det([V,Y,W]).contains(0) and max(abs(r) for r in roots)<1
    return [V,Y,W],roots

def sqrt_pair(z):
    if z.contains(0):
        radius=abs(z).upper().sqrt()
        return acb(arb(0,radius),arb(0,radius))
    rot=max((1,-1,1j,-1j),key=lambda u:float((u*z).real.mid()))
    return (acb(rot)*z).sqrt()/acb(rot).sqrt()

def points(cols,roots,chart,z,ti):
    e=roots[ti]
    f,g=[r for i,r in enumerate(roots) if i!=ti]
    k=(e-f)*(e-g)
    if chart==0:
        x=z
        y=sqrt_pair((x-e)*(x-f)*(x-g))
        p=(x,y,ONE)
        if float(abs(x-e).mid())>.4:
            q=(e+k/(x-e),-k*y/(x-e)**2,ONE)
        else:
            v=y/((x-f)*(x-g))
            q=(-(e*(x-e)+k)*v/k,ONE,-(x-e)*v/k)
    else:
        u=z
        prod_=(1-e*u)*(1-f*u)*(1-g*u)
        v=sqrt_pair(u/prod_)
        p=(v,ONE,u*v)
        q=(e+k*u/(1-e*u),-k*v*prod_/(1-e*u)**2,ONE)
    # Both signs of y. In the outer chart negate normalized X,Z when Y=1.
    def reverse(pt):
        return (pt[0],-pt[1],pt[2])
    return [(lin(cols,p),lin(cols,q)),(lin(cols,reverse(p)),lin(cols,reverse(q)))]
