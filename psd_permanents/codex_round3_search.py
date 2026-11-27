"""Alternating one-atom Rayleigh minimization, with exact checks of its inputs/outputs."""
import os
for key in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key] = '1'

from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import factorial, prod
from random import Random
import numpy as np
from codex_round2_grams import MOD, gram, largest_deletion_ratio, values

DIM = 4
PAIRS = list(combinations_with_replacement(range(4),2))
IDENTITY = np.eye(4)
PERMS = {n:np.array(list(permutations(range(n)))) for n in (3,4,5)}

# Coefficient indices for multiplication by one coordinate in the Fock norm.
SHIFTS = []
for n in range(10):
    words = list(combinations_with_replacement(range(4),n))
    target = {w:i for i,w in enumerate(combinations_with_replacement(range(4),n+1))}
    SHIFTS.append(np.array([[target[tuple(sorted((*w,j)))] for w in words] for j in range(4)]))
FACT = np.array([prod(factorial(w.count(i)) for i in range(4)) for w in target])


def small_permanent(b):
    n=len(b)
    return b[np.arange(n),PERMS[n]].prod(axis=1).sum()


def quadr(u,v):
    return np.array([2**.5*u[i]*v[i] if i==j else u[i]*v[j]+u[j]*v[i] for i,j in PAIRS])


def conditional(v,h):
    c = np.ones(1,dtype=complex)
    for n,vec in enumerate(np.delete(v,h,axis=0)):
        out = np.zeros(int(SHIFTS[n].max())+1,dtype=complex)
        for j,idx in enumerate(SHIFTS[n]):
            out[idx] += vec[j]*c
        c = out
    basis=np.zeros((len(FACT),4),dtype=complex)
    for j,idx in enumerate(SHIFTS[9]):
        basis[idx,j]=c
    fine=basis.conj().T @ (FACT[:,None]*basis)
    packets=np.array([quadr(v[i],v[i+1]) for i in range(0,10,2) if i//2!=h//2])
    b=packets.conj() @ packets.T
    minors=np.array([[small_permanent(np.delete(np.delete(b,i,axis=0),j,axis=1)) for j in range(4)]
                     for i in range(4)])
    lin=np.array([quadr(v[h^1],e) for e in IDENTITY]).T
    link=packets.conj() @ lin
    outer=small_permanent(b)*(lin.conj().T @ lin) + link.conj().T @ minors.T @ link
    assert np.allclose(outer,outer.conj().T) and np.allclose(fine,fine.conj().T)
    return fine,outer


def step(v,h):
    fine,outer=conditional(v,h)
    root=np.linalg.cholesky(outer)
    inv=np.linalg.solve(root,IDENTITY)
    vals,vec=np.linalg.eigh(inv @ fine @ inv.conj().T)
    new=inv.conj().T @ vec[:,0]
    old=(v[h].conj()@fine@v[h])/(v[h].conj()@outer@v[h])
    assert vals[0] <= old.real*(1+1e-10)
    v[h] = new/np.linalg.norm(new)
    return vals[0]


def exact_info(vec):
    a=gram(vec)
    fine,outer=values(a)
    mass=sum(Fraction(a[i][j]*a[j][i]%MOD,a[i][i]*a[j][j]) for i in range(10) for j in range(10))
    hist=largest_deletion_ratio(a)
    # Evaluate all four-atom minors until a nonzero Gram determinant is found.
    from itertools import combinations
    for ix in combinations(range(10),4):
        det=sum((-1)**sum(s[i]>s[j] for i in range(4) for j in range(i+1,4)) *
                prod(a[ix[i]][ix[s[i]]] for i in range(4)) for s in permutations(range(4)))
        if det%MOD:
            break
    else:
        return None
    return mass,hist,Fraction(fine,outer)


def run():
    rng=Random(1731)
    starts=[]
    for n in range(200):
        v=[]
        strength=(4,8,16,32)[n%4]
        for k in [0,1,2,3,n%4]:
            for _ in range(2):
                v.append([(strength*(j==k)+rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(4)])
        info=exact_info(v)
        if info and info[0]<45 and info[1]<5:
            assert info[2]>1
            starts.append((n,v,info))
    print('exact targeted starts',len(starts),'minimum ratio',min(item[2][2] for item in starts),flush=True)
    best=None
    valid=0
    for n,start,info in starts[::5]:
        v=np.array([[complex(x,y) for x,y in row] for row in start])
        v /= np.linalg.norm(v,axis=1)[:,None]
        fine,outer=conditional(v,0)
        ratio=(v[0].conj()@fine@v[0])/(v[0].conj()@outer@v[0])
        assert abs(ratio-float(info[2]))<1e-9
        for sweep in range(35):
            prev=ratio.real
            for h in range(10):
                ratio=step(v,h)
            if abs(prev-ratio)<1e-11:
                break
        point=[[(round(float(z.real)*1000),round(float(z.imag)*1000)) for z in row] for row in v]
        end=exact_info(point)
        assert end and end[2]>1
        if end[0]<45 and end[1]<5:
            valid+=1
            if best is None or end[2]<best[1][2]:
                best=n,end,point,ratio
    print('target endpoints',valid,'of',len(starts[::5]))
    if best:
        print('best rounded endpoint start, mass, deletion, ratio',best[0],*best[1],flush=True)
        print('unrounded numerical ratio',best[3])
        print('Gaussian integer directions',best[2])


if __name__=='__main__':
    run()
