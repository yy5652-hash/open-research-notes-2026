"""Clip a rational polytope for three planar light outputs and a heavy binary pair."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import cos, gcd, lcm, pi, sin, sqrt
import argparse

from codex_round9_cone import Cone, EYE, add, scale
from codex_round9_pair import rings


def integer_row(row):
    den=lcm(*(F(x).denominator for x in row))
    ints=tuple(int(x*den) for x in row)
    g=reduce(gcd,ints)
    return tuple(x//g for x in ints) if g else ints


def point(row):
    v=integer_row(row)
    return v if v[0]>0 else tuple(-x for x in v)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


class Polytope:
    """Bounded convex hull by rational halfspace intersection, including degeneracies."""
    def __init__(self, ranges):
        self.dim=len(ranges)
        self.facets=[]
        self.vertices={}
        for i,(lo,hi) in enumerate(ranges):
            for c,sign in ((-lo,1),(hi,-1)):
                h=[c]+[0]*self.dim
                h[i+1]=sign
                self.facets.append(integer_row(h))
        for bits in product((0,1),repeat=self.dim):
            v=point((1,)+tuple(ranges[i][b] for i,b in enumerate(bits)))
            self.vertices[v]=sum(1<<(2*i+b) for i,b in enumerate(bits))

    def clip(self,h):
        h=integer_row(h)
        old=list(self.vertices.items())
        values=[dot(v,h) for v,mask in old]
        if min(values)>=0:
            return
        assert max(values)>0
        tag=1<<len(self.facets)
        self.facets.append(h)
        kept={v:(mask|tag if s==0 else mask) for (v,mask),s in zip(old,values) if s>=0}
        # The smallest old face containing two vertices has exactly their common
        # facet incidences. It is an edge iff it contains just those vertices.
        incidence=[0]*(len(self.facets)-1)
        for i,(v,mask) in enumerate(old):
            while mask:
                bit=mask & -mask
                incidence[bit.bit_length()-1] |= 1<<i
                mask-=bit
        pos=[i for i,s in enumerate(values) if s>0]
        neg=[i for i,s in enumerate(values) if s<0]
        for i in pos:
            v,mi=old[i]
            for j in neg:
                u,mj=old[j]
                common=mi & mj
                if common.bit_count()<self.dim-1:
                    continue
                bits=common
                coface=(1<<len(old))-1
                while bits:
                    bit=bits & -bits
                    coface &= incidence[bit.bit_length()-1]
                    bits-=bit
                if coface.bit_count()!=2:
                    continue
                cut=point(tuple(values[i]*b-values[j]*a for a,b in zip(v,u)))
                assert dot(cut,h)==0
                kept[cut]=common|tag
        self.vertices=kept


def normals(m):
    found=set()
    # Only inclusion in the unit ball is required. Trig chooses short rationals.
    for i,j in product(range(m+1),range(2*m)):
        th,ph=pi*i/m,pi*j/m
        a,b,c=(int(1000*sin(th)*cos(ph)),int(1000*sin(th)*sin(ph)/sqrt(3)),
               int(1000*cos(th)))
        assert a*a+3*b*b+c*c<=1000**2
        found.add((a,b,c))
    return sorted(found,key=lambda v:(-max(map(abs,v)),v))


def make_poly(lo,hi,m,floor):
    # Coordinates (mean weight, x1,z1,x2,y2/sqrt(3),z2[, weight1,weight2]).
    free=floor is not None
    maxw=min(F(1),3*hi-2*floor) if free else hi
    ranges=[(lo,hi),(0,maxw),(-maxw,maxw),(-maxw,maxw),(0,maxw),(-maxw,maxw)]
    P=Polytope(ranges+([(floor,maxw)]*2 if free else []))
    def cut(row):
        P.clip(tuple(row)+(0,)*(1+P.dim-len(row)))
    cut((0,0,0,1,0,0,-1))
    cut((-2,3,0,1,0,0,2))
    if free:
        cut((-floor,3,0,0,0,0,0,-1,-1))
        cut((maxw,-3,0,0,0,0,0,1,1))
    for a,b,c in normals(m):
        if free:
            cut((0,0,-a,-c,0,0,0,1000,0))
            cut((0,0,0,0,-a,-3*b,-c,0,1000))
            cut((-2*c,3000+3*c,a,c,a,3*b,c,-1000,-1000))
        else:
            cut((0,1000,-a,-c,0,0,0))
            cut((0,1000,0,0,-a,-3*b,-c))
            cut((-2*c,1000+3*c,a,c,a,3*b,c))
    assert P.vertices
    return P


def target(vertex,t,anchor,hz=F(0),hx=F(1)):
    den,*coords=vertex
    p,x,z,u,v,s,*weights=[F(q,den) for q in coords]
    p1,p2=weights if weights else (p,p)
    heavy_eig=2-3*p
    major=(anchor*anchor+heavy_eig)/(2*anchor)
    assert major>=0 and major*major>=heavy_eig
    # Positive Bloch z denotes larger third physical diagonal.
    mats=[scale(F(1,2),(0,w-k,w+k,0,0,0,0,a,b))
          for a,b,k,w in ((x,0,z,p1),(u,v,s,p2),(-x-u,-v,heavy_eig-z-s,3*p-p1-p2))]
    mats.extend(scale(F(1,2),(1+sign*hz,heavy_eig*(1-sign*hz),0,sign*major*hx,0,0,0,0,0))
                for sign in (-1,1))
    return [add(scale(t,h),scale((1-t)*sum(h[:3])/3,EYE)) for h in mats]


def main(args):
    P=make_poly(args.lo,args.hi,args.mesh,args.floor)
    print('rational outer polytope:',len(P.vertices),'vertices',len(P.facets),'planes',flush=True)
    if args.count:
        return
    cone=Cone()
    for i,v in enumerate(P.vertices):
        for hz,hx in (list(rings(args.pair_rings))[1:] if args.pair_rings else [(F(0),F(1))]):
            if not cone.certify(target(v,args.visibility,args.anchor,hz,hx)):
                raise RuntimeError(f'unclosed vertex {i}: {v} binary control {(hz,hx)}')
    print('two-plane atlas',args.visibility,(args.lo,args.hi),'mesh',args.mesh,
          'anchor',args.anchor,'exact vertices',len(P.vertices),'solves',cone.nsolve,
          'reuse',cone.hits,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--lo',type=F,default=F(11,25))
    p.add_argument('--hi',type=F,default=F(23,50))
    p.add_argument('--visibility',type=F,default=F(1983,2500))
    p.add_argument('--anchor',type=F,default=F(4,5))
    p.add_argument('--mesh',type=int,default=5)
    p.add_argument('--floor',type=F)
    p.add_argument('--pair-rings',type=int,default=0)
    p.add_argument('--count',action='store_true')
    main(p.parse_args())
