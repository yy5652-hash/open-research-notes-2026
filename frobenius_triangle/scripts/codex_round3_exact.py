"""Exact rational matrices and polynomial identities for round three."""
from fractions import Fraction as Q

import sympy as sp


def check_four_by_four():
    # Rational certificate: each proposed modulus is PSD and has the right square.
    zero = sp.zeros(4)
    e = [sp.eye(4)[:, j] for j in range(4)]
    unit = lambda i, j: e[i] * e[j].T
    pair, right, left = [], [], []
    for sign in (1, -1):
        x = 5 * e[0] + sign * 3 * e[2]
        y = 3 * e[1] + sign * 5 * e[3]
        a, r, l = x * y.T / 30, y * y.T / 30, x * x.T / 30
        if sign == 1:
            a += 4 * unit(1, 2)
            r += 4 * unit(2, 2)
            l += 4 * unit(1, 1)
        assert r**2 == a.T * a and l**2 == a * a.T
        pair.append(a)
        right.append(r)
        left.append(l)
    total = sum(pair, zero)
    rt, lt = sp.diag(0, 1, 4, 1), sp.diag(1, 4, 1, 0)
    assert rt**2 == total.T * total and lt**2 == total * total.T
    denom = (sum(right, zero) + sum(left, zero)) / 2
    assert denom == sp.diag(sp.Rational(5, 6), sp.Rational(23, 10),
                            sp.Rational(23, 10), sp.Rational(5, 6))
    ratio_sq = (((rt + lt) / 2)**2).trace() / (denom**2).trace()
    assert ratio_sq == sp.Rational(2925, 2693) and ratio_sq**2 > sp.Rational(9, 8)
    print("exact rational 4x4 tuple, squared ratio", ratio_sq)


def check_elimination():
    a, c, q, r, h, t = sp.symbols("a c q r h t")
    A, B, C = a*(2*a+1), a+c+2, c*(2*c+1)
    F = a*B**4-(B+C)*(2*a+1)**3
    G = c*B**4-(A+B)*(2*c+1)**3
    f = -4*q**2*r + q**2 - 8*q*r + q + 8*r**2 - 10*r + 1
    g = q**5-4*q**3+16*q**2*r-16*q*r**2+48*q*r+q-32*r**2+40*r-4
    sub = {q: a+c, r: a*c}
    cross = a*(A+B)*(2*c+1)**3-c*(B+C)*(2*a+1)**3
    assert sp.expand(cross-2*(a-c)*f.subs(sub)) == 0
    assert sp.expand(F+G-g.subs(sub)) == 0
    quintic = 3*q**5-2*q**4-8*q**3+12*q**2+15*q-2
    assert sp.factor(sp.resultant(f, g, r) + 64*q**2*(q+2)**3*quintic) == 0
    remainder = q*(q**4-8*q**2*r-2*q**2-16*q*r+6*q-4*r+7)
    assert sp.expand(sp.rem(g, f, r)-remainder) == 0
    assert all(v>0 for v in sp.Poly(quintic.subs(q, 1+t), t).all_coeffs())
    path = (h**2+(h**4+h-1)**2)/(h**4+h**8)
    quartic = h**4-h**3-h**2+h-2
    deriv = -2*(h-1)*(3*h**4+1)*quartic/(h**5*(h**4+1)**2)
    assert sp.cancel(sp.diff(path, h)-deriv) == 0
    assert sp.expand(quartic.subs(h, 1+t)) == t**4+3*t**3+2*t**2-2
    cycle = (3+2*t**3+3*t**6)**2/(8*(1+t**4)**3)
    assert sp.rem(sp.together(cycle-sp.Rational(8, 7)).as_numer_denom()[0], t*t-3*t+1,t)==0
    k = sp.sqrt(2)
    assert sp.expand((h-k)**2*(h+2*k)) == h**3-6*h+4*k
    assert sp.expand((h-k)**2*(h**2+2*k*h-4) -
                     ((h**2-1)**2-(2*k*h-3)**2)) == 0
    print("path elimination, path and cycle critical values, rank-two equality factors: exact")


def bounds():
    weights = [Q(1,100),Q(1,4),Q(1),Q(1,4),Q(1,100)]
    scales = [Q(7,2),Q(5,3),Q(1),Q(3,5),Q(2,7)]
    s, d = [Q(0)]*6, [Q(0)]*6
    for i, (w, h) in enumerate(zip(weights, scales)):
        s[i] += w
        s[i+1] += w
        d[i] += w*h
        d[i+1] += w/h
    ratio = sum(v*v for v in s)/sum(v*v for v in d)
    assert ratio == Q(28756728,26455153)
    lo, hi = Q(1669797,10**6), Q(1669798,10**6)
    poly = lambda h: h**4-h**3-h**2+h-2
    assert poly(lo)<0<poly(hi)
    path_upper = (hi**2+(hi**4+hi-1)**2)/(lo**4+lo**8)
    assert path_upper < ratio
    u = Q(32283,100000)
    a = 1+2*u*u
    v = 2*u*u/a
    target = Q(419,400)  # 1.0475, norm ratio
    assert u+1/(4*u)<target**2 and a*(1-v*v/16)**2<target**4
    print("6x6 squared ratio",ratio,"and uniform upper < 419/400: exact")


if __name__ == "__main__":
    check_four_by_four()
    check_elimination()
    bounds()
