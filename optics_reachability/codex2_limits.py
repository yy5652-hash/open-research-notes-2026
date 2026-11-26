"""Numerical checks for smooth-cubic boundary formulas. No global numerical claims."""
import itertools
import json
from math import prod, factorial
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial


GRID=np.array([(i,j,1.) for i in range(4) for j in range(4-i)]).T
PAIRS=list(itertools.combinations(range(3),2))


def inner(x,y):
    return np.dot(x,np.conj(y))


def normalized(x):
    return x/np.linalg.norm(x)


def tensor():
    data=json.loads(Path(__file__).with_name('candidate_targets.json').read_text())['B']
    t=np.zeros((3,3,3),complex)
    for n,parts in zip(data['fock_basis_order'],data['amplitudes']):
        val=complex(*(float(a[11:-1]) for a in parts))*np.sqrt(prod(map(factorial,n)))/6
        indices=[j for j,k in enumerate(n) for _ in range(k)]
        for p in set(itertools.permutations(indices)):
            t[p]=val
    return t


def tangent_flags(t):
    # Three fibres R of the line z=0. In each fibre all four residual
    # tangencies through R are given by one quartic discriminant.
    coeff=[t[0,0,0],3*t[0,0,1],3*t[0,1,1],t[1,1,1]]
    for r in Polynomial(coeff).roots():
        R=np.array([1,r,0])
        e=np.eye(3,dtype=complex)
        def tri(a,b,c):
            return np.einsum('ijk,i,j,k',t,a,b,c)
        lead=Polynomial([3*tri(R,R,e[1]),3*tri(R,R,e[2])])
        middle=Polynomial([3*tri(R,e[1],e[1]),6*tri(R,e[1],e[2]),3*tri(R,e[2],e[2])])
        last=Polynomial([tri(e[1],e[1],e[1]),3*tri(e[1],e[1],e[2]),
                         3*tri(e[1],e[2],e[2]),tri(e[2],e[2],e[2])])
        pts=[normalized(e[1]+s*e[2]-middle(s)/(2*lead(s))*R)
             for s in (middle**2-4*lead*last).roots()]
        assert len(pts)==4
        for p,q in itertools.combinations(pts,2):
            W=normalized(np.cross(p,q))
            A=normalized(np.einsum('ijk,j,k->i',t,p,p))
            B=normalized(np.einsum('ijk,j,k->i',t,q,q))
            for line,point in ((A,p),(A,R),(B,q),(B,R),(W,p),(W,q)):
                assert abs(np.dot(line,point))<1e-9
            yield W,A,B


def tangent_coefficients(f,W,A,B):
    d,a,b=[x@GRID for x in (W,A,B)]
    basis=np.stack([*list(GRID*a*b),d*d*b,d*d*a],axis=1)
    v=np.linalg.lstsq(basis,f,rcond=None)[0]
    assert np.linalg.norm(basis@v-f)<1e-8*max(1,np.linalg.norm(f))
    return v[:3],v[3],v[4]


def real_columns(fn,n):
    cols=[fn(x) for x in [*np.eye(n,dtype=complex),*list(1j*np.eye(n))]]
    v=np.array(cols).T
    return np.vstack((v.real,v.imag))


def ray_error(matrix,f):
    target=np.stack([np.r_[f.real,f.imag],np.r_[-f.imag,f.real]],axis=1)/np.linalg.norm(f)
    return min(np.linalg.svd(target-matrix@np.linalg.lstsq(matrix,target,rcond=1e-11)[0],
                             compute_uv=False))


def finite_jet(w,a,b):
    W,A,B=[q[:3]@GRID for q in (w,a,b)]
    def jet(u):
        return (2*((u[:3]@GRID)+inner(w,u)*W)*A*B +
                W**2*(inner(a,u)*B+inner(b,u)*A))
    return jet


def routed_jet(W,A,B):
    d,a,b=[q@GRID for q in (W,A,B)]
    def jet(v):
        u,eta=v[:3],v[3]
        return 2*((u@GRID)+inner(W,u)*d)*a*b+d**2*(inner(B,u)*a+eta*b)
    return jet


def finite_ray(coeffs,triple):
    # For unit line reps with all three Gram edges nonzero. General pivot/edge
    # cases are detailed in the report. For compatible lifts the candidate
    # squared hidden length is strictly positive real.
    W,A,B=triple
    h,j,k=inner(W,A),inner(W,B),inner(A,B)
    length=-np.conj(h)*j/k
    if abs(length.imag)>1e-9 or length.real<=0:
        return None
    v=np.sqrt(length.real)
    frame=np.array([normalized(np.r_[q,a]) for q,a in
                    zip(triple,(v,-np.conj(h)/v,-np.conj(j)/v))])
    assert np.linalg.norm(frame@frame.conj().T-np.eye(3))<1e-8
    return ray_error(real_columns(finite_jet(*frame),4),coeffs)


def controls():
    rng=np.random.default_rng(834)
    rand=lambda n: rng.normal(size=n)+1j*rng.normal(size=n)
    Q=np.linalg.qr(rand((4,4)))[0]
    w,a,b=Q[:3]
    u=rand(4)
    f=finite_jet(w,a,b)(u)
    triple=[normalized(q[:3]) for q in (w,a,b)]
    # Recover the actual lifted rays from data Gram alone.
    assert finite_ray(f,triple)<1e-11
    assert np.linalg.matrix_rank(real_columns(finite_jet(w,a,b),4),tol=1e-9)==7
    # Check both cleared scalar identities against a physical jet with arbitrary
    # projective phase and independently scaled line representatives.
    D,A,B=[v*rand(1)[0] for v in triple]
    M,ca,cb=tangent_coefficients(f*rand(1)[0],D,A,B)
    x,y,k=inner(D,A),inner(D,B),inner(A,B)
    t=(-np.conj(x)*y/k).real
    R=inner(D,D).real+t
    HA,HB,HD=inner(A,M),inner(B,M),inner(D,M)
    J=2*R*(ca*np.conj(y)-cb*np.conj(x))
    K=HA*np.conj(y)-HB*np.conj(x)
    L=HD+t*HA/np.conj(x)+np.conj(2*t*R*ca/np.conj(x))
    assert abs(abs(J)-abs(K))<1e-9*(1+abs(K))
    assert abs(J*L-K*np.conj(L))<1e-9*(1+abs(J*L))

    D,B=Q[0,:3],Q[1,:3]
    D=normalized(D)
    B=normalized(B-inner(B,D)*D)
    A=normalized(rand(3))
    jet=routed_jet(D,A,B)
    f=jet(u)
    assert ray_error(real_columns(jet,4),f)<1e-12
    assert np.linalg.matrix_rank(real_columns(jet,4),tol=1e-9)==7
    tangent_coefficients(f,D,A,B)

    # A genuine physical arc whose two vanishing data rows have direction D.
    X,Y,Z=np.eye(3,dtype=complex)
    D=normalized(rand(3))
    r1=np.r_[np.zeros(3),np.sqrt(3)/2,.5]
    r2=np.r_[np.zeros(3),-.5,np.sqrt(3)/2]
    H=np.r_[np.zeros(3),.5,np.sqrt(3)/2]
    V=np.r_[D,0,0]
    rows=np.stack([r1,r2,np.r_[X,0,0],np.r_[Y,0,0],np.r_[Z,0,0]])
    errs=[]
    for angle in (.02,.01,.005):
        rot=(np.eye(5)+(np.cos(angle)-1)*(np.outer(H.conj(),H)+np.outer(V.conj(),V))
             +np.sin(angle)*(np.outer(H.conj(),V)-np.outer(V.conj(),H)))
        q=rows@rot
        assert np.linalg.norm(q@q.conj().T-np.eye(5))<1e-12
        # Extract the coefficient ratio directly from normalized singleton rows.
        ratio=q[2,3]/q[3,3]
        errs.append(abs(ratio-inner(X,D)/inner(Y,D)))
        vals=q[:4,:3]@GRID
        f=sum(q[i,3]*np.prod(np.delete(vals,i,axis=0),axis=0) for i in range(4))
        assert np.linalg.norm(f)>1e-3*angle**3
    assert max(errs)<1e-12
    print("physical derivative controls passed; finite/routed real ranks 7/7; two-row ratio error",max(errs))


def main():
    controls()
    t=tensor()
    f=np.einsum('ijk,ia,ja,ka->a',t,GRID,GRID,GRID)
    imag=[]
    for W,A,B in tangent_flags(t):
        tangent_coefficients(f,W,A,B)
        p=inner(W,A)*inner(A,B)*inner(B,W)
        imag.append(abs(p.imag))
    print("tangent flags sampled",len(imag),"min |Im cyclic Gram product|",min(imag))
    assert len(imag)==18 and min(imag)>1e-7


if __name__=='__main__':
    main()
