"""Exact certificates for the two referee repairs and the three-cycle denominator."""

import sympy as sp


def legacy_certificate():
    p, x = sp.symbols("p x")
    g = p**3 - 3*p**2 - p + 1
    r = 2*p - p**2
    y = 1 + p - 2*p**2
    assert sp.rem(r**2 - (1 - 2*p + 2*p**2), g, p) == 0
    assert sp.rem(y*(p + r) - (1 + p**2), g, p) == 0
    assert sp.rem(y**3 + 16*y**2 - 8*y - 10, g, p) == 0
    penalty = y**2*(1 - 2*x + 2*x**2) - (1 + x**2 - y*x)**2
    q = x**2 + (4*p**2 - 2)*x + 1 - 2*p - 2*p**2
    assert sp.rem(penalty + (x - p)**2*q, g, p) == 0
    assert sp.rem(q.subs(x, 1) - 2*p*(p - 1), g, p) == 0
    assert g.subs(p, sp.Rational(2, 5)) > 0 > g.subs(p, sp.Rational(1, 2))
    assert q.subs({p: sp.Rational(2, 5), x: 0}) < 0
    print("Legacy exact_R replacement: exact factorization and both endpoint signs")


def referee_perturbation():
    eps = sp.symbols("eps", real=True)
    t = sp.Matrix([[eps, 1, 0], [0, 0, 1], [eps, 0, 0]])
    right, left = t.T*t, t*t.T
    assert t.det() == eps
    assert (right*left - left*right)[1, 2] == eps**3
    a, b, c = sp.symbols("a b c", positive=True)
    cycle = sp.Matrix([[eps, a, 0], [0, 0, b], [c, 0, 0]])
    right, left = cycle.T*cycle, cycle*cycle.T
    assert cycle.det() == a*b*c
    assert (right*left - left*right)[1, 2] == a*c*eps**2
    print("Round 3 perturbation: determinant eps and commutator entry eps**3")


def balanced_cycle():
    u = sp.symbols("u")
    d = (4, 5, 6)
    den = u*u + 8
    num = (
        (5 - u)*(u*u + u + 2),
        (6 - u)*(u*u + u + 12),
        (4 - u)*(u*u - 2*u + 9),
    )
    p = tuple(poly/den for poly in num)
    q = tuple(2*di - pi for di, pi in zip(d, p))
    f = 3*u**3 + 20*u + 2
    lo, hi = sp.Rational(-1, 10), sp.Rational(-9, 100)
    assert f.subs(u, lo) < 0 < f.subs(u, hi)
    assert sp.expand(sp.diff(f, u)) == 9*u*u + 20
    assert sp.cancel(sum(p) - sum(d) + f/den) == 0
    # These rational upper bounds hold across [lo, 0].
    for bound, di in zip((sp.Rational("5.1")*sp.Rational("2.01")/8,
                          sp.Rational("6.1")*sp.Rational("12.01")/8,
                          sp.Rational("4.1")*sp.Rational("9.21")/8), d):
        assert 0 < bound < 2*di
    for i in range(3):
        j = (i + 1) % 3
        assert sp.cancel((d[i] + u)*p[i] - (d[j] - u)*q[j]) == 0
        gap = d[j] - d[i] - 2*u
        assert gap.subs(u, lo)*gap.subs(u, hi) > 0
    assert sum(di**2 for di in d) == 77
    print("Cycle certificate: balanced optimum squared 77, three nonzero imbalances")


def angle_certificate():
    root_two = sp.sqrt(2)
    u = 1/(2*root_two)
    limit = 3*root_two/4
    nu_squared = 3*root_two - sp.Rational(15, 4)
    assert sp.simplify(u + 1/(4*u) - limit) == 0
    assert sp.expand(1 + 3*(1 - nu_squared)/8 - ((3*limit - 1)/2)**2) == 0
    print("Polar-angle cutoff: exact radical identity")


if __name__ == "__main__":
    legacy_certificate()
    referee_perturbation()
    balanced_cycle()
    angle_certificate()
