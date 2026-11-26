"""Floating-point exploration of phase-independent shell bounds, not a certificate."""
from math import comb, factorial, sqrt
from collections import defaultdict
import random
import math


def kernels(r):
    return {(i, j): sum((-1)**k*factorial(k)*comb(i,k)*comb(j,k)*r**(i+j-2*k)
                        for k in range(i+1)) for j in range(5) for i in range(j+1)}


def phase_terms(H):
    """Group the constant coefficient of F(theta)^2 by quartic monomial."""
    terms = defaultdict(float)
    for a in range(5):
        for b in range(a,5):
            for c in range(5):
                d=c+b-a
                if d>4:
                    continue
                key = (tuple(sorted((b,c))), tuple(sorted((a,d))))
                terms[key] += (1 if a==b else 2)*H[a,b]*H[c,d]
    return terms


def explore(amplitudes):
    from numpy import asarray, maximum, abs as mod, sqrt as root
    v = asarray(amplitudes)
    mon = asarray([v[i]*v[j]*v[k]*v[l] for ((i,j),(k,l)) in keys])
    base = root(maximum(0,(terms[:,diagonal]*mon[diagonal]).sum(axis=1)))
    weights = mass / maximum(base,1e-9)
    coeff = (weights @ terms)*mon
    wu = (mass@base+coeff[diagonal].sum()+mod(coeff[~diagonal]).sum())/2
    val = (v*powers)**2
    g = mass@root(maximum(maximum((val/fwd).sum(axis=1),(val/rev).sum(axis=1)),val.max(axis=1)))
    return g*g-wu, g*g, wu


if __name__ == '__main__':
    import numpy as np
    from wq import Grid
    grid=Grid(5,nr=128,nth=96)
    rng=np.random.default_rng(261130969)
    sample=[grid.stats(rng.normal(size=5)+1j*rng.normal(size=5))['ratio'] for _ in range(160)]
    print('160 Haar directions, grid max', max(sample))
    print('coherent truncations', [grid.stats([b**j/sqrt(factorial(j)) for j in range(5)])['ratio']
                                   for b in (.2,.4,.6,.8,1,1.5,2,3)])
    r=(np.arange(1000)+.5)*.012
    mass=.012*r*np.exp(-r*r/2)
    keys=sorted(phase_terms(kernels(1)))
    terms=np.array([[v[k] for k in keys] for v in (phase_terms(kernels(t)) for t in r)])
    diagonal=np.array([a==b for a,b in keys])
    powers=r[:,None]**np.arange(5)
    fwd=np.arange(1,6)
    rev=fwd[::-1]
    for chart in (4,3,2,1,0):
        worst=(float('inf'),())
        for a in [[1]*5]+[list(x) for x in rng.random((160,5))]:
            a[chart]=1
            val=explore(a)
            worst=min(worst,(val[0],a))
        print('chart',chart,'worst radial test',worst)
