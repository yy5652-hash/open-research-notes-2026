"""Generate rational projective columns from a restricted LP's dual score."""
from itertools import combinations,product
from math import atan2,cos,sin
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from codex_round3_four import Q,UPPER,rotation_basis

def enrich(lib,rhs):
    b=np.array([float(v) for v in rhs])
    eye=np.eye(19)
    a=np.column_stack((lib.matrix,eye,-eye))
    result=linprog(np.r_[np.zeros(lib.matrix.shape[1]),np.ones(38)],A_eq=a,b_eq=b,method='highs-ds')
    if not result.success or result.fun<1e-10:
        return False
    dual=result.eqlin.marginals
    score=np.zeros((4,3,3))
    for i in range(3):
        for (k,l),v in zip(UPPER,dual[1+6*i:7+6*i]):
            score[i,k,l]=score[i,l,k]=v if k==l else v/2
    rotations=[]
    for i,j in combinations(range(4),2):
        rotations.append(np.linalg.eigh(score[i]-score[j])[1])
    for labels in combinations(range(4),3):
        basis=np.eye(3)
        for _ in range(12):
            gain=0.
            for i,j in combinations(range(3),2):
                x,y=basis[:,i].copy(),basis[:,j].copy()
                d=score[labels[i]]-score[labels[j]]
                v=x@d@x-y@d@y
                h=2*(x@d@y)
                theta=atan2(h,v)/2
                gain+=np.hypot(v,h)-v
                basis[:,i]=cos(theta)*x+sin(theta)*y
                basis[:,j]=-sin(theta)*x+cos(theta)*y
            if gain<1e-9:
                break
        rotations.append(basis)
    cols=[]
    for basis in rotations:
        if np.linalg.det(basis)<0:
            basis[:,0]*=-1
        x,y,z,w=Rotation.from_matrix(basis).as_quat()
        q=tuple(int(round(v*8192)) for v in (w,x,y,z))
        projectors=rotation_basis(q)
        axes=np.array(projectors,float)
        scores=np.column_stack([axes@dual[1+6*i:7+6*i] for i in range(3)]+[np.zeros(3)])
        labels=scores.argmax(axis=1)
        if dual[0]+scores.max(axis=1).sum()<=1e-8:
            continue
        dest=[[Q(0)]*6 for _ in range(4)]
        for p,label in zip(projectors,labels):
            dest[label]=[u+v for u,v in zip(dest[label],p)]
        col=(Q(1),*dest[0],*dest[1],*dest[2])
        if col not in lib.extra:
            lib.extra.add(col)
            cols.append(col)
    if not cols:
        return False
    lib.cols.extend(cols)
    lib.matrix=np.column_stack((lib.matrix,np.array(cols,float).T))
    return True
