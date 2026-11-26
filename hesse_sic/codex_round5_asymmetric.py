"""Pointwise certificate for arbitrary four-ray qubit tetrahedra with a qutrit flag."""
from fractions import Fraction as F
from itertools import combinations, product

from codex_round3_protocol import Q,Mat

EDGES = list(combinations(range(4),2))
T = F(159,200)
S = 3*T/(2+T)
G = (1-T)/(2+T)
UNIT = 1<<32


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def sphere(x,y):
    d=1+x*x+y*y
    return (2*x/d,2*y/d,(1-x*x-y*y)/d)


def weights(rays):
    m=Mat([[1]*4]+[[Q(x[k].numerator,x[k].denominator) for x in rays] for k in range(3)])
    w=m.solve(Mat([[2],[0],[0],[0]])).entries()
    w=[F(int(x.p),int(x.q)) for x in w]
    assert min(w)>0 and len(set(w))==4
    assert sum(w)==2 and all(dot(w,row)==0 for row in zip(*rays))
    return w


def build_proposer():
    import numpy as np
    import cvxpy as cp
    x=cp.Variable(6)
    z=cp.Variable((12,3))
    slack=cp.Variable()
    wp=cp.Parameter(4)
    vp=cp.Parameter((4,3))
    constraints=[]
    for h,(i,j) in enumerate(EDGES):
        constraints += [cp.norm(z[2*h,:])+slack<=x[h],
                        cp.norm(z[2*h+1,:])+slack<=x[h],
                        cp.norm(z[2*h,:]+z[2*h+1,:])+slack<=float(2*G)*x[h]]
    for i in range(4):
        ids=[j for j,e in enumerate(EDGES) if i in e]
        ends=[2*j+EDGES[j].index(i) for j in ids]
        constraints += [cp.sum(x[ids])==wp[i],
                        cp.sum(z[ends,:],axis=0)==vp[i,:]]
    problem=cp.Problem(cp.Maximize(slack),constraints)
    def solve(w,rays):
        wp.value=np.asarray(w,float)
        vp.value=np.array([[float(S*weight*c) for c in ray] for weight,ray in zip(w,rays)])
        problem.solve(solver='CLARABEL')
        if slack.value is None or slack.value<=0:
            raise ValueError('no strictly feasible proposal')
        def dyadic(num):
            return F(int(round(float(num)*UNIT)),UNIT)
        return [dyadic(v) for v in x.value[:2]], [[dyadic(v) for v in row] for row in z.value]
    return solve


def verify(rays,propose):
    w=weights(rays)
    (a,b),z=propose(w,rays)
    x=[a,b,w[0]-a-b,1-w[3]-a-b,w[1]-a-(1-w[3]-a-b),w[2]-b-(1-w[3]-a-b)]
    for i in range(4):
        ids=[j for j,e in enumerate(EDGES) if i in e]
        assert sum(x[j] for j in ids)==w[i]
        ends=[2*j+EDGES[j].index(i) for j in ids]
        last=ends[-1]
        z[last]=[S*w[i]*rays[i][k]-sum(z[j][k] for j in ends[:-1]) for k in range(3)]
    assert sum(x)==1 and min(x)>0
    for h,mass in enumerate(x):
        p,q=z[2*h:2*h+2]
        total=[u+v for u,v in zip(p,q)]
        assert dot(p,p)<mass**2 and dot(q,q)<mass**2
        assert dot(total,total)<(2*G*mass)**2
    return min(w),max(w)


def controls(lo,hi):
    return ((lo,lo*lo),((lo+hi)/2,lo*hi),(hi,hi*hi)) if lo!=hi else ((lo,lo*lo),)


def chart(xrange,yrange):
    out=[]
    for (x,xx),(y,yy) in product(controls(*xrange),controls(*yrange)):
        den=1+xx+yy
        assert den>0
        out.append((2*x/den,2*y/den,(1-xx-yy)/den))
    return out


if __name__=='__main__':
    proposal=build_proposer()
    ranges=[]
    r=lambda a,b:(F(a,100),F(b,100))
    charts=(chart(r(67,75),r(0,0)),chart(r(-42,-36),r(55,65)),chart(r(-37,-29),r(-67,-61)))
    orientation=None
    for vectors in product(*charts):
        rays=[(F(0),F(0),F(-1)),*vectors]
        m=Mat([[1]*4]+[[Q(x[k].numerator,x[k].denominator) for x in rays] for k in range(3)])
        sign=m.det()>0
        if orientation is None:
            orientation=sign
        assert m.det()!=0 and sign==orientation
        ranges.append(verify(rays,proposal))
    assert len(ranges)==243
    print('EXACT full asymmetric five-parameter flagged box at',T,
          'Bernstein controls',len(ranges),'control trace bounds',
          float(min(x for x,_ in ranges)),float(max(y for _,y in ranges)))
