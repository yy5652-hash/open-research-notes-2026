"""Simultaneous erasure of two orthogonal equally weighted rays, arbitrary survivor basis."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import comb
import argparse

from codex_round9_cone import Cone, EYE, add, scale
from codex_round9_pair import rings


@lru_cache(None)
def rotation_controls(l,r):
    # Index (i,j): polar form of sin(angle)^i cos(angle)^j, with common
    # denominator (1+x^2)^2, x=tan(angle/2), normalized by its own mass.
    out=[]
    for k in range(5):
        m=[sum(comb(k,j)*comb(4-k,s-j)*r**j*l**(s-j)
               for j in range(max(0,s-4+k),min(s,k)+1))/comb(4,s) for s in range(5)]
        den=m[0]+2*m[2]+m[4]
        assert den>0
        out.append({(0,0):F(1),(1,0):(2*m[1]+2*m[3])/den,(0,1):(m[0]-m[4])/den,
                    (2,0):4*m[2]/den,(1,1):(2*m[1]-2*m[3])/den,
                    (0,2):(m[0]-2*m[2]+m[4])/den})
    return out


# (sign, power of sin alpha, cos alpha, sin beta, cos beta)
COLUMNS=(((1,0,1,0,0),(0,0,0,0,0),(1,1,0,0,0)),
         ((-1,1,0,1,0),(1,0,0,0,1),(1,0,1,1,0)),
         ((-1,1,0,0,1),(-1,0,0,1,0),(1,0,1,0,1)))
ENTRIES=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))


def core(A,B,y,yy,t):
    out=[]
    for col in COLUMNS:
        entries=[]
        for i,j in ENTRIES:
            a,b=col[i],col[j]
            e=a[0]*b[0]*A[a[1]+b[1],a[2]+b[2]]*B[a[3]+b[3],a[4]+b[4]]
            entries.append(e*(1 if i==j==2 else yy if j<2 else y))
        d,e,f,g,h,k=entries
        mat=(d,e,f,g,0,h,0,k,0)
        out.append(add(scale(t,mat),scale((1-t)*(d+e+f)/3,EYE)))
    return out


def sphere(ring_count):
    # Threefold rotations in the sqrt(-3) plane and their negatives. Conjugation
    # is a symmetry of the real core. Distinct x coordinates include both signs.
    # Vertices of the circumscribed twelve-gon used in the Fourier atlas.
    p=F(31,200)
    assert 3*(1+p)**2>=4
    for z,rho in rings(ring_count):
        ring=set()
        for s in (1,-1):
            x,y=F(1),s*p
            for _ in range(6):
                ring.add((rho*x,rho*abs(y)))
                x,y=(x-3*y)/2,(x+y)/2
        for x,y in sorted(ring):
            if z or x>=0: # at z=0 label exchange also flips x
                yield z,x,y


def heavy(w,direction,t):
    z,x,y=direction
    pair=[]
    for sign in (1,-1):
        h=scale(w/2,(1+sign*z,1-sign*z,0,sign*x,sign*y,0,0,0,0))
        pair.append(add(scale(t,h),scale((1-t)*w/3,EYE)))
    return pair


def run(args):
    cone=Cone()
    vertices=list(sphere(args.rings))
    seen=set()
    nodes=leaves=0
    def visit(a,b,l,r,u,v,depth):
        nonlocal nodes,leaves
        nodes+=1
        for A,B in product(rotation_controls(a,b),rotation_controls(l,r)):
            for e,f in ((u,u),(u,v),(v,v)):
                cores=core(A,B,(e+f)/2,e*f,args.visibility)
                for w in vertices:
                    target=cores+heavy(1-e*f,w,args.visibility)
                    key=tuple(target)
                    if key in seen:
                        continue
                    if not cone.certify(target):
                        if depth>=args.limit:
                            raise RuntimeError(f'unclosed {(a,b,l,r,u,v)} at {w}')
                        ranges=[(a,b),(l,r),(u,v)]
                        axis=max(range(3),key=lambda i:(2,2,1)[i]*(ranges[i][1]-ranges[i][0]))
                        lo,hi=ranges[axis]
                        for child in ((lo,(lo+hi)/2),((lo+hi)/2,hi)):
                            bounds=ranges[:]
                            bounds[axis]=child
                            visit(*sum((tuple(iv) for iv in bounds),()),depth+1)
                        return
                    seen.add(key)
        leaves+=1
    visit(F(0),F(1,3),F(0),F(5,12),args.lo,args.hi,0)
    assert nodes==2*leaves-1
    print('orthogonal equal pair',args.visibility,(args.lo,args.hi),'vertices',len(vertices),
          'nodes',nodes,'leaves',leaves,'exact controls',len(seen),'solver calls',cone.nsolve,
          'reuse',cone.hits,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--lo',type=F,default=F(3,10))
    p.add_argument('--hi',type=F,default=F(1,2))
    p.add_argument('--visibility',type=F,default=F(1983,2500))
    p.add_argument('--rings',type=int,default=4)
    p.add_argument('--limit',type=int,default=10)
    run(p.parse_args())
