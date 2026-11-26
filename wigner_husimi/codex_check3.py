"""Local sanity checks, independent of the three-parameter cover."""
from fractions import Fraction
from math import factorial

import numpy as np
from flint import arb

from codex_cert3 import GaussianGrid, exact_norm
from wq import Grid


def expansion():
    """Square the formal series and check the Gaussian coefficients exactly."""
    q = [Fraction(1)]
    target = [Fraction(1), Fraction(1), Fraction(1, 2)]
    for k in range(1, 4):
        desired = target[k] if k < len(target) else 0
        q.append((desired - sum(q[j]*q[k-j] for j in range(1, k))) / 2)
    g = [c*c*2**k*factorial(k) for k, c in enumerate(q)]
    if g != [1, Fraction(1, 2), Fraction(1, 8), Fraction(3, 16)]:
        raise ArithmeticError("Husimi expansion")
    gap6 = sum(g[j]*g[3-j] for j in range(4))
    if gap6 != Fraction(1, 2):
        raise ArithmeticError("sixth-order deficit")


def exact_fock_points():
    grid = GaussianGrid(4)
    upper = 1 + 1 / arb(2).sqrt()
    lower = 1 - 1 / arb(2).sqrt()

    def primitive(x):
        return (-x).exp() * (4*x*x+2)

    points = (
        ((1., 0., 0., 0., 0.), arb(1), arb(0)),
        ((0., 1., 0., 0., 0.), (arb.pi()/2).sqrt(),
         2*(-arb(1)/2).exp()-1),
        ((0., 0., 0., 1., 0.), arb(2), primitive(upper)-primitive(lower)),
    )
    for p, g, neg in points:
        support = sum(x*arb(y) for x, y in zip(grid.support(p), p))
        if not (support.lower() < g and grid.negative_upper(p) > neg):
            raise ArithmeticError("exact Fock point")


def compare_legacy_formula():
    grid = Grid(3, nr=100, nth=128)
    z = np.sqrt(2) * grid.r[None, :] * np.exp(-1j*grid.th[:, None])
    tuples = ((1., .25, 0., .25**2/2, 0.), (.5, 1., 0., -.35, .6),
              (.25, .5, .625, 1., 0.))
    for p in tuples:
        a, br, bi, u, v = p
        b, c = complex(br, bi), complex(u, v)
        f = np.abs(a+b*z+c*z*z)**2 - np.abs(b+2*c*z)**2 + 2*abs(c)**2
        from_polynomial = f*np.exp(-grid.r[None, :]**2)/np.pi
        from_laguerre = grid.W([a, b, np.sqrt(2)*c])
        if np.max(np.abs(from_polynomial-from_laguerre)) > 2e-13:
            raise ArithmeticError("Wigner polynomial versus Laguerre")
        hs = np.abs(a+b*z/2+c*z*z/4)*np.exp(-grid.r[None, :]**2/4)
        from_polynomial_h = hs/np.sqrt(2*np.pi)
        if np.max(np.abs(from_polynomial_h-grid.sqrtQ(
                [a, b, np.sqrt(2)*c]))) > 2e-13:
            raise ArithmeticError("Husimi Gaussian scale")
        if abs(grid.integ(from_polynomial)-float(exact_norm(p))) > 2e-13:
            raise ArithmeticError("trace normalization")


if __name__ == "__main__":
    expansion()
    exact_fock_points()
    compare_legacy_formula()
    print("CHECKED: exact curve coefficients, Arb Fock endpoints, independent Laguerre scale")
