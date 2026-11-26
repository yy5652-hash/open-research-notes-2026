"""Uniform certified exclusion of the complex discriminant near B in Fock norm."""
from itertools import product
from math import factorial, prod

from codex_boundary_check import B, NORM, TARGET, acb, arb, arb_mat, positive_pivots


def monomials(d):
    return [n for n in product(range(d+1),repeat=3) if sum(n)==d]


def main():
    quadratics, quartics = monomials(2), monomials(4)
    M = [[acb(0) for _ in range(18)] for _ in quartics]
    for b,n in zip(B,TARGET["fock_basis_order"],strict=True):
        coeff = b/arb(prod(map(factorial,n))).sqrt()
        for i,k in enumerate(n):
            if k==0:
                continue
            for t,alpha in enumerate(quadratics):
                idx = tuple(alpha[j]+n[j]-int(j==i) for j in range(3))
                M[quartics.index(idx)][6*i+t] = k*coeff
    # Realification of M M*. Certified positive principal pivots give a strict
    # lower bound on its smallest eigenvalue.
    G = arb_mat(30,30)
    for i,row in enumerate(M):
        for j,col in enumerate(M):
            a = sum(u*v.conjugate() for u,v in zip(row,col))
            G[i,j] = G[i+15,j+15] = a.real
            G[i,j+15], G[i+15,j] = -a.imag,a.imag
    identity = arb_mat([[int(i==j) for j in range(30)] for i in range(30)])
    for exp in range(0,-32,-1):
        bound = arb(2)**exp
        try:
            positive_pivots(G-bound*identity)
        except AssertionError:
            continue
        gap = bound/(18*NORM)
        assert gap > arb("8.75e-7")
        print("M M* >", bound, "I")
        print("uniform singular-output gap >", gap.str(55))
        return
    raise AssertionError("No spectral separation established")


if __name__ == "__main__":
    main()
