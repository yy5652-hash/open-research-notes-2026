"""Exact-decimal B, signed inverse, independent 320-bit permanent/Krawczyk check."""
import sys
from math import factorial, prod

from codex_boundary_check import B, N, PAIRS, PERMS, TARGET, acb, arb, arb_mat
from codex_boundary_check import conjugate, dyadic_center, entries, polynomial

SEED = """
.11022027 .05651006 .11631812 .25053856 -.11964781 -.04798641
-.28098202 .25967717 .01406668 -.34874493 -.29466932 .08990068
.24481774 1.01387053 .07048064 .51690359 .02326386 -.26590351
.66551988 -1.54536738 .49054031 .21428633 -.04091502 .10184325 -.05235233
-.17388344
"""


def gram(rows, i, j):
    return polynomial(([a,conjugate(b)] for a,b in zip(rows[i],rows[j])), arb(1))[:2]


def system(x):
    rows, s = entries(x), x[-1]
    v = [gram(rows,i,3) for i in range(3)]
    equations = []
    for n,b in zip(TARGET["fock_basis_order"], B, strict=True):
        cols = [j for j,num in enumerate(n) for _ in range(num)] + [3]
        g, ds, _ = polynomial(([rows[i][cols[p[i]]] for i in range(4)] for p in PERMS),
                              arb(prod(map(factorial,n))).sqrt())
        equations.append((g-b,ds))
    for i,j in PAIRS:
        g, dg = gram(rows,i,j)
        w,dw = v[i]
        z,dz = v[j]
        n = w*z.conjugate()
        for k in set(dw) | set(dz):
            dg[k] = dg.get(k,0)+s*(dw.get(k,0)*z.conjugate()+w*acb(dz.get(k,0)).conjugate())
        dg[N] = n
        equations.append((g+s*n,dg))
    A = arb_mat(N+1,N+1)
    F = []
    for k,(v0,dv) in enumerate(equations):
        F.extend([[v0.real],[v0.imag]])
        for j,a in dv.items():
            A[2*k,j], A[2*k+1,j] = a.real,a.imag
    return arb_mat(F), A


def main():
    x = arb_mat([[arb(a).mid()] for a in SEED.split()])
    for _ in range(0 if "--from-report" in sys.argv else 7):
        F,A = system(list(x))
        x = (x-A.solve(F)).mid()
    x = dyadic_center(x, "signed")
    bx = arb_mat([[arb(0,"1e-65")] for _ in x])
    F,A = system(list(x))
    Y = A.inv().mid()
    box = list(x+bx)
    _,J = system(box)
    identity = arb_mat([[int(i==j) for j in range(N+1)] for i in range(N+1)])
    T = identity-Y*J
    assert max(sum(abs(T[i,j]) for j in range(N+1)).upper() for i in range(N+1)) < 1
    assert all(a.contains_interior(b) for a,b in zip(bx,-Y*F+T*bx))
    rows,s = entries(box),box[-1]
    a2 = sum(abs(v)**2 for v,_ in rows[3])
    assert s<0 and 1+s*a2>0
    for i in range(3):
        assert gram(rows,i,i)[0].real + s*abs(gram(rows,i,3)[0])**2 > 0
    print("Exact inverse verified for the signed continuation.")
    print("s =", s.str(60))
    print("r^2 =", (s*a2/(1+s*a2)).str(60))


if __name__ == "__main__":
    main()
