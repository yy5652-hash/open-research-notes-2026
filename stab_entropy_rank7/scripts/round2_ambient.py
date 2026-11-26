"""Exact sparse set of rank-eight physical tests beyond the 3|3 theorem."""
from fractions import Fraction
from itertools import combinations
from math import prod
from round2_physical import ROOT, conj, mul, norm2, scale, total, walsh


def columns(labels, phases):
    # Unnormalised columns of H diag(i^e) H. Its denominator is the dimension.
    return [[total(scale(walsh(i, k)*walsh(k, j), ROOT[e]) for k, e in enumerate(phases))
             for j in labels] for i in range(len(phases))]


def purity(state):
    dim = len(state)
    mass = sum(map(norm2, state))
    moment = 0
    for x in range(dim):
        z = [mul(conj(state[j ^ x]), state[j]) for j in range(dim)]
        stride = 1
        while stride < dim:
            for start in range(0, dim, 2*stride):
                for k in range(start, start+stride):
                    (a, b), (c, d) = z[k], z[k+stride]
                    z[k], z[k+stride] = (a+c, b+d), (a-c, b-d)
            stride *= 2
        moment += sum(norm2(value)**2 for value in z)
    return Fraction(moment, dim*mass**4)


def closed(mu):
    planes = [p for p in combinations(range(8), 4) if p[0]^p[1]^p[2]^p[3] == 0]
    numerator = (7*sum(m**4 for m in mu)**2 - 6*sum(m**8 for m in mu)
                 + 168*sum(prod(mu[i]**2 for i in p) for p in planes) + 1344*prod(mu))
    return Fraction(numerator, sum(m*m for m in mu)**4)


if __name__ == '__main__':
    source = [0, 1, 2, 3, 4, 5, 6, 8]
    small = columns(range(8), (0, 1, 2, 0, 3, 0, 1, 2))
    left = columns(source, (2,0,0,3,1,0,1,1,0,2,3,1,0,2,2,1))
    right = columns(source, (0,0,1,0,2,2,0,2,3,0,1,2,3,1,1,3))
    paired = [[conj(z) for z in row] for row in left]
    for mu in ((11,9,7,6,5,4,2,1), (100,99,98,97,96,95,94,93), (80,20,7,5,4,3,2,1)):
        reference = closed(mu)
        for name, a, b in [('3|4', small, right), ('4|4', left, right), ('4|4 paired', left, paired)]:
            psi = [total(scale(m, mul(x[i], y[i])) for i, m in enumerate(mu)) for x in a for y in b]
            assert sum(map(norm2, psi)) == (len(a)*len(b))**2*sum(m*m for m in mu)
            ratio = purity(psi)/reference
            assert 0 < ratio < 1
            print(mu[0], name, 'purity/CB', ratio)
