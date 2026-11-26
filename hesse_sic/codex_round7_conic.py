"""Exact four-label cone reconstruction. The optimizer proposes real symmetric branches."""
from itertools import combinations
import warnings
import numpy as np
import cvxpy as cp
from codex_round3_four import Q,UPPER
from flint import fmpq_mat as Mat

IDENT=Mat([[int(i==j) for j in range(3)] for i in range(3)])
ZERO=Mat(3,3)
EDGES=list(combinations(range(4),2))
TRIPLES=list(combinations(range(4),3))
SCALE=1<<40

def rat(x):
    return Q(int(round(float(x)*SCALE)),SCALE)

def matrix(entries):
    a=Mat(3,3)
    for val,(i,j) in zip(entries,UPPER):
        a[i,j]=a[j,i]=val
    return a

def rounded(a,trace=None):
    b=matrix([rat(a[i,j]) for i,j in UPPER])
    if trace is not None:b[2,2]=trace-b[0,0]-b[1,1]
    return b

def positive(a):
    # Positive definiteness suffices, and Sylvester uses only leading minors.
    return a[0,0]>0 and a[0,0]*a[1,1]>a[0,1]**2 and a.det()>0

class Cone:
    def __init__(self):
        self.targets=[cp.Parameter((3,3),symmetric=True) for _ in range(3)]
        self.triples=[]
        self.pairs=[]
        margin=cp.Variable()
        terms=[[] for _ in range(4)]
        constraints=[]
        masses=[]
        eye=np.eye(3)
        for labels in TRIPLES+EDGES:
            q=cp.Variable()
            masses.append(q)
            xs=[cp.Variable((3,3),symmetric=True) for _ in labels[:-1]]
            mats=xs+[q*eye-sum(xs)]
            constraints.extend(m-margin*eye>>0 for m in mats)
            if len(labels)==3:
                constraints.extend(cp.trace(x)==q for x in xs)
                self.triples.append((q,xs))
            else:
                self.pairs.append((q,xs[0]))
            for i,m in zip(labels,mats):terms[i].append(m)
        constraints.append(sum(masses)==1)
        constraints.extend(sum(terms[i])==self.targets[i] for i in range(3))
        self.problem=cp.Problem(cp.Maximize(margin),constraints)
        self.accepted=0
        self.solved=0
        self.saved=[]
    def certify(self,rhs):
        mass=rhs[0]
        if mass<=0:return False
        target=[matrix(rhs[1+6*i:7+6*i])/mass for i in range(3)]
        for core,rest in reversed(self.saved[-48:]):
            if all(positive(x-y) and positive(q*IDENT-x+y)
                   for x,y,q in zip(target,core,rest)):
                self.accepted+=1
                return True
        for i,t in enumerate(target):
            if not positive(t):return False
            self.targets[i].value=np.array(t.tolist(),float)
        if not positive(IDENT-sum(target,ZERO)):return False
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            try:self.problem.solve(solver='CLARABEL')
            except cp.error.SolverError:return False
        self.solved+=1
        if self.problem.value is None or self.problem.value<1.e-10:return False
        # Three star-edge successes will enforce the input marginals exactly.
        fixed=[Mat(3,3) for _ in range(4)]
        total=Q(0)
        for labels,(q,xs) in zip(TRIPLES,self.triples):
            m=rat(q.value); total+=m
            first=[rounded(x.value,m) for x in xs]
            mats=first+[m*IDENT-sum(first,ZERO)]
            if not all(positive(a) for a in mats):return False
            assert all(sum(a[d,d] for d in range(3))==m for a in mats)
            for i,a in zip(labels,mats):fixed[i]+=a
        star={}
        for (i,j),(q,x) in zip(EDGES,self.pairs):
            m=1-total if (i,j)==EDGES[-1] else rat(q.value)
            total+=m
            if j==3:
                star[i]=m
            else:
                a=rounded(x.value)
                if not positive(a) or not positive(m*IDENT-a):return False
                fixed[i]+=a; fixed[j]+=m*IDENT-a
        assert total==1
        q=[star[i] for i in range(3)]
        last=IDENT-sum(target,ZERO)
        actual=fixed[3]
        for i in range(3):
            a=target[i]-fixed[i]
            if not positive(a) or not positive(q[i]*IDENT-a):return False
            actual+=q[i]*IDENT-a
        assert actual==last
        self.saved.append((fixed[:3],q))
        self.accepted+=1
        return True
