"""Outward rational bounds for the four-dimensional angular integral."""
from fractions import Fraction as Q
from math import factorial, isqrt

from codex_rank3_certificate import exp_bounds_nonnegative

BASE = Q(factorial(13), 6) / exp_bounds_nonnegative(Q(55, 3), 100)[1]
LINEAR = Q(100, 7) + Q(7, 20)*Q(20, 7)**2
CUBIC = (Q(2000, 147) + Q(7, 90)*Q(20, 7)**3)*Q(3, 5)


def sqrt_upper(x):
    scale = 10**6
    root = isqrt(x.numerator * scale**2 // x.denominator)
    return Q(root+1, scale)


def poly(v):
    return 1 + v*(16 + v*(80 + 200*v))


def verify_polynomial():
    assert LINEAR == Q(120, 7) and CUBIC == Q(1360, 147)
    assert LINEAR > Q(3, 2)*CUBIC  # monotonicity through v=3/4
    for j in range(750):
        lo, hi = Q(j, 1000), Q(j+1, 1000)
        k = LINEAR-CUBIC*sqrt_upper(hi)
        assert k > 0
        if k + k*k*lo/2 >= 16 + 80*hi + 200*hi**2:
            continue  # exp(kv) >= 1+kv+(kv)^2/2
        assert exp_bounds_nonnegative(k*lo, 16)[0] >= poly(hi)
    print('spectral polynomial majorized by the lower exponential on 750 closed intervals')


if __name__ == '__main__':
    verify_polynomial()
