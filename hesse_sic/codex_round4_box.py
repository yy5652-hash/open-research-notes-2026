"""Interval support certificate around an extremal complex nine-ray frame."""
from itertools import combinations
from fractions import Fraction as F
import numpy as np

from codex_round3_protocol import Mat,Q,I,trace
from codex_round3_general import COORD

S = Q(41,50)
T = Q(4,5)
DEN = 1<<36
REAL = ((3,4,3,2,4,3),(2,-4,-1,5,-2,3),(5,-2,4,2,1,-4))
IMAG = ((0,0,0,0,0,0),(0,2,1,-1,3,-1),(0,-1,2,2,-3,1))
OFF = ((0,1),(0,2),(1,2))


def box(scale):
    # Intersecting dyadic endpoints stay within 2^-17 of the rational centre.
    radius=scale//(1<<17)
    out=[]
    for r,j,part in COORD:
        v=F((IMAG if part else REAL)[r][j],20)*scale
        out.append((-(int((-v)//1))-radius,int(v//1)+radius))
    return tuple(out)


def frame():
    x=Mat(6,12)
    for r in range(3):
        for j in range(6):
            a,b=Q(REAL[r][j],20),Q(IMAG[r][j],20)
            x[2*r,2*j],x[2*r,2*j+1]=a,-b
            x[2*r+1,2*j],x[2*r+1,2*j+1]=b,a
    k=x*x.transpose()
    for h in range(1,7):
        assert Mat([[(I-k)[i,j] for j in range(h)] for i in range(h)]).det()>0
    core=(I+k).solve(I-k)
    rest=(I+k).solve(2*x)
    v=Mat([[core[i,j] if j<6 else rest[i,j-6] for j in range(18)] for i in range(6)])
    assert v*v.transpose()==I
    effects=[]
    for j in range(9):
        u=Mat([[v[i,2*j],v[i,2*j+1]] for i in range(6)])
        effects.append(u*u.transpose())
    dets=[Mat([[v[i,j] for a in tri for j in (2*a,2*a+1)] for i in range(6)]).det()
          for tri in combinations(range(9),3)]
    # Realification gives |det_complex|^2.
    assert dets[0]==max(dets) and dets.count(dets[0])==1
    assert Mat([[trace(a*b) for a in effects] for b in effects]).det()>0
    return effects


def traceless(values):
    a,b,*off=values
    x=Mat(6,6)
    for j,d in enumerate((a,b,-a-b)):
        x[2*j,2*j]=x[2*j+1,2*j+1]=Q(d,DEN)
    for (i,j), r,s in zip(OFF,off[::2],off[1::2]):
        r,s=Q(r,DEN),Q(s,DEN)
        for h,k,z in ((2*i,2*j,r),(2*i+1,2*j+1,r),
                      (2*i+1,2*j,s),(2*i,2*j+1,-s)):
            x[h,k]=x[k,h]=z
    return x


def verify(rows):
    es=frame()
    assert len({trace(e) for e in es})>1
    masses=[trace(e)/3 for e in es]
    approx=[Mat(6,6) for _ in es]
    total=Q(0)
    for tri,q,*v in rows:
        assert len(set(tri))==3 and all(0<=j<9 for j in tri) and len(v)==16
        weight=Q(q,DEN)
        total+=weight
        x,y=traceless(v[:8]),traceless(v[8:])
        for i,h in zip(tri,(x,y,-x-y)):
            z=weight*I/3+h
            for k in range(1,7):
                assert Mat([[z[i,j] for j in range(k)] for i in range(k)]).det()>0
            approx[i]+=z
    assert 0<total<=1
    for e,p,z in zip(es,masses,approx):
        error=S*e+(1-S)*p*I-(z+(1-total)*p*I)
        # Algebraic row sums bound the complex Hermitian operator norm via realification.
        assert max(sum(abs(error[i,j]) for j in range(6)) for i in range(6))<p/10000
        # Cayley map Lipschitz bound: d <= 2 sqrt(28) 2^-17 < 11*2^-17.
        d=Q(11,1<<17)
        assert (2*d+d*d)/p+(T/S)/10000 < (1-T/S)/2
    print('EXACT extremal nine-ray open box at 4/5,',len(rows),'rank triples')


def propose():
    import cvxpy as cp
    es=frame()
    E=[np.array([[complex(float(e[2*i,2*j]),float(e[2*i+1,2*j]))
                  for j in range(3)] for i in range(3)]) for e in es]
    weights=[e.trace().real/3 for e in E]
    triples=list(combinations(range(9),3))
    # Favour triples spanning three distinct directions; retain ample trace freedom.
    triples.sort(key=lambda t:-np.linalg.det(sum(E[j]/(3*weights[j]) for j in t)).real)
    triples=triples[:45]
    q=cp.Variable(len(triples))
    slack=cp.Variable()
    terms=[[] for _ in E]
    cons=[cp.sum(q)==0.999]
    slots=[]
    for k,tri in enumerate(triples):
        a=cp.Variable((3,3),hermitian=True)
        b=cp.Variable((3,3),hermitian=True)
        slots.append((a,b))
        cons.extend([cp.real(cp.trace(a))==0,cp.real(cp.trace(b))==0])
        for j,h in zip(tri,(a,b,-a-b)):
            f=q[k]*np.eye(3)/3+h
            terms[j].append(f)
            cons.append(f-slack*np.eye(3)>>0)
    for j,e in enumerate(E):
        cons.append(sum(terms[j])==(float(S)*e+(1-float(S)-0.001)*weights[j]*np.eye(3)))
    prob=cp.Problem(cp.Maximize(slack),cons)
    prob.solve(solver='CLARABEL')
    if slack.value is None or slack.value<=0:
        raise RuntimeError(f'no strictly feasible proposal: {prob.status} {slack.value}')
    def coords(h):
        return [h[0,0].real,h[1,1].real,*[v for i,j in OFF for v in (h[i,j].real,h[i,j].imag)]]
    rows=[]
    for k,t in enumerate(triples):
        a,b=slots[k]
        rows.append((t,int(np.floor(q.value[k]*DEN)),
                     *(int(round(v*DEN)) for v in coords(a.value)+coords(b.value))))
    return rows


if __name__=='__main__':
    import sys
    if '--generate' in sys.argv:
        rows=propose()
        verify(rows)
        with open('codex_round4_box_witness.py','x') as out:
            print('"""Dyadic feasibility witnesses for the central rank-vector SDP."""',file=out)
            print('ROWS = (',file=out)
            for row in rows:
                print('    '+repr(row)+',',file=out)
            print(')',file=out)
    else:
        from codex_round4_box_witness import ROWS
        verify(ROWS)
