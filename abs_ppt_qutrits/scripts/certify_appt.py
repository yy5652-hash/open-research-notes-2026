"""Replay the finite SDP certificates with integers and exact fractions."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import accumulate


@dataclass(frozen=True)
class Quadratic:
    """a + b sqrt(483), with rational coefficients."""

    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def convert(value):
        return value if isinstance(value, Quadratic) else Quadratic(F(value))

    def __add__(self, value):
        other = self.convert(value)
        return Quadratic(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b)

    def __sub__(self, value):
        return self + (-self.convert(value))

    def __rsub__(self, value):
        return self.convert(value) - self

    def __mul__(self, value):
        other = self.convert(value)
        return Quadratic(self.a * other.a + 483 * self.b * other.b,
                         self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, value):
        other = self.convert(value)
        norm = other.a * other.a - 483 * other.b * other.b
        return self * Quadratic(other.a / norm, -other.b / norm)


def nonnegative(value):
    a, b = Quadratic.convert(value).a, Quadratic.convert(value).b
    if b == 0:
        return a >= 0
    if a >= 0 and b > 0:
        return True
    if a <= 0 and b < 0:
        return False
    return a * a >= 483 * b * b if a > 0 else 483 * b * b >= a * a


def zero(value):
    return Quadratic.convert(value) == Quadratic()


def hildebrand(x):
    a, b, c, d, e, f, g, h, i = x
    return ((2*i, h-a, f-b, 2*g, e-c, 2*d),
            (2*i, h-a, g-b, 2*f, e-c, 2*d))


def minors(entries):
    a, b, c, d, e, f = entries
    return (a, d, f, a*d-b*b, a*f-c*c, d*f-e*e,
            a*d*f + 2*b*c*e - a*e*e - d*c*c - f*b*b)


def check_spectrum(x, boundary=False):
    assert zero(sum(x) - 1)
    assert all(nonnegative(a - b) for a, b in zip(x, [*x[1:], 0]))
    lm_minors = [minors(entries) for entries in hildebrand(x)]
    assert all(nonnegative(value) for group in lm_minors for value in group)
    if boundary:
        assert any(zero(group[-1]) for group in lm_minors)


def lower_bound(weights, gamma, alpha, u, v):
    # Coefficients of (1,u,v) L1(x) (1,u,v)^T in the x coordinates.
    h = [-2*u, -2*v, -2*u*v, 2*v*v, 2*u*v, 2*v, 2*u*u, 2*u, 2]
    beta = list(accumulate(w - gamma - alpha * c for w, c in zip(weights, h)))
    assert nonnegative(alpha) and all(nonnegative(value) for value in beta)


def exact_optimum(weights, x, gamma, alpha, u, v):
    check_spectrum(x, boundary=True)
    lower_bound(weights, gamma, alpha, u, v)
    assert zero(sum(w * eigenvalue for w, eigenvalue in zip(weights, x)) - gamma)


def fractions(levels, total=None):
    return [F(level, total or sum(levels)) for level in levels]


def main():
    for levels in ([3, *([1]*8)], [2, 2, 2, *([1]*6)], [*([3]*6), 1, 1, 1],
                   [*([1]*8), 0], [11, 6, 6, *([4]*6)], [13, 11, *([5]*7)]):
        check_spectrum(fractions(levels), boundary=True)
    assert not nonnegative(minors(hildebrand(fractions([21, 8, *([7]*7)]))[0])[-1])
    print("Exact: six literature boundary spectra and one negative control.")

    endpoint = fractions([-1, -1, *([1]*5), 3, 3])
    refined = fractions([-1, -1, *([1]*6), 3])
    for weights in (endpoint, refined):
        assert sum(weights) == 1 and max(weights) <= F(1, 2)
        assert sum(w for w in weights if w < 0) >= -F(1, 2)

    y = Quadratic(F(-18, 201), F(2, 201))
    c = (19 - 83*y) / 161
    a = c + y
    b = (1 - 2*a - 2*c) / 5
    u, v = (a-c)/(2*b), (a-b)/(2*b)
    gamma = (1 - 4*y) / 9
    alpha = (gamma - endpoint[0]) / (u+v)
    exact_optimum(endpoint, [a, a, *([b]*5), c, c], gamma, alpha, u, v)
    print("Exact: Sacchi endpoint minimum (1 - 4(-18+2 sqrt(483))/201)/9.")

    x = fractions([4, 4, *([2]*6), 1])
    exact_optimum(refined, x, F(1, 21), F(4, 21), F(1, 2), F(1, 2))
    print("Exact: refined Sacchi minimum 1/21.")

    weights = fractions([-1, 0, 0, 0, 1, 1, 1, 2, 2])
    lo = F(52681, 1000000)
    lower_bound(weights, lo, F(83369, 500000), F(68319, 100000), F(33191, 100000))
    x = fractions([*([311348]*4), *([188558]*3), 94467, 94467], 2000000)
    check_spectrum(x)
    hi = sum(w * eigenvalue for w, eigenvalue in zip(weights, x))
    assert hi == F(316097, 6000000) and lo <= hi
    print(f"Exact: unfiltered Choi minimum in [{lo}, {hi}].")


if __name__ == "__main__":
    main()
