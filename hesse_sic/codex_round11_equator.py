"""Rational checks for the explicit equatorial simulation and its dual bound."""

from fractions import Fraction as F


def multiply(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def conjugate(a):
    return a[0], -a[1]


def phase(t):
    assert isinstance(t, F)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def outer(vector, weight):
    return [[multiply(multiply((weight, 0), a), conjugate(b)) for b in vector]
            for a in vector]


def accumulate(total, matrix):
    for i in range(3):
        for j in range(3):
            re, im = total[i][j]
            total[i][j] = re+matrix[i][j][0], im+matrix[i][j][1]


def zero():
    return [[(0, 0) for _ in range(3)] for _ in range(3)]


def check_simulation(c, s, t):
    edges = ((0, 1), (1, 2), (2, 0))
    for angles in ((F(0), F(0), F(0)), (F(1, 2), F(2, 3), F(-3, 4))):
        phases = tuple(map(phase, angles))
        totals = {(edge, sign): zero() for edge in edges for sign in (1, -1)}
        for a in edges:
            for b in edges:
                if a == b:
                    continue
                y, = set(a) & set(b)
                x, = set(a)-{y}
                z, = set(b)-{y}
                alpha, beta = phases[edges.index(a)], phases[edges.index(b)]
                if a != (x, y):
                    alpha = conjugate(alpha)
                if b != (y, z):
                    beta = conjugate(beta)
                for sign in (1, -1):
                    u, v = [(0, 0)]*3, [(0, 0)]*3
                    u[x], u[y], u[z] = (0, 0), (s, 0), multiply((sign*c, 0), conjugate(beta))
                    v[x], v[y], v[z] = (0, 0), (c, 0), multiply((-sign*s, 0), conjugate(beta))
                    branch = zero()
                    for label in (1, -1):
                        w = [multiply(multiply((label, 0), conjugate(alpha)), coord)
                             for coord in v]
                        w[x] = (1, 0)
                        accumulate(branch, outer(w, F(1, 2)))
                        accumulate(totals[a, label], outer(w, F(1, 24)))
                    accumulate(branch, outer(u, 1))
                    assert branch == [[(int(i == j), 0) for j in range(3)] for i in range(3)]
                    accumulate(totals[b, sign], outer(u, F(1, 12)))
        for (i, j), gamma in zip(edges, phases):
            for sign in (1, -1):
                expected = zero()
                for k in range(3):
                    expected[k][k] = ((1-t)/6 + (t/4 if k in (i, j) else 0), 0)
                expected[i][j] = multiply((sign*t/4, 0), gamma)
                expected[j][i] = conjugate(expected[i][j])
                assert totals[(i, j), sign] == expected


def check_dual(c, s, t):
    kappa = F(9, 20)
    d0, d1, d2 = c/2, c*(1+s)/2, -kappa*s*s+s*c/2
    off = (c*c-s)/2
    assert off == kappa*s*c+s*s/2
    bound = d0+d1+d2
    assert bound == F(63, 52) == 3*t/2-kappa*(1-t)
    assert F(71, 60) < bound and 1-kappa < bound
    for sign in (1, -1):
        matrix = ((d0, -F(sign, 2), 0), (-F(sign, 2), d1, off), (0, off, d2+kappa))
        kernel = (1, sign*c, -sign*s)
        assert all(sum(a*b for a, b in zip(row, kernel)) == 0 for row in matrix)
        assert d0 > 0 and d0*d1 > F(1, 4)
    trailing = ((d1, off-F(1, 2)), (off-F(1, 2), d2))
    assert all(row[0]*s+row[1]*c == 0 for row in trailing)
    assert d0+kappa > 0 and d1 > 0


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    c, s, t = F(12, 13), F(5, 13), F(144, 169)
    assert c*c == t and s*s == 1-t and c*(1+s)/6 == t/4
    check_simulation(c, s, t)
    check_dual(c, s, t)
    target = F(1983, 2500)
    cos_bound = (6*target-1)/4
    assert F(1, 2) < cos_bound < 1 and 8*cos_bound**3-6*cos_bound-1 > 0
    s0, r, delta = F(83, 100), F(18, 25), F(3, 500)
    slack = (1-target/s0)/6-(2*target/r-1)*delta
    assert slack > 0
    print(f"PASS: equatorial endpoint {t}; perturbation slack {slack}")


if __name__ == "__main__":
    main()
