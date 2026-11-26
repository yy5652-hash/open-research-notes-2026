"""Exact scalar certificate for the cyclic vacuum-extension theorem."""

from fractions import Fraction as F
from math import factorial, isqrt


def require(comparison, label):
    if not comparison:
        raise ArithmeticError(label)
    print(f"PASS {label}")


COS_SCALE = 1 << 36
RADIAL_SCALE = 1024


def atan_reciprocal_bounds(denominator):
    # Odd final index gives the lower alternating Taylor sum.
    lower = sum(F((-1)**j, (2*j + 1) * denominator**(2*j + 1))
                for j in range(16))
    return lower, lower + F(1, 33 * denominator**33)


def pi_floor():
    lo5, hi5 = atan_reciprocal_bounds(5)
    lo239, hi239 = atan_reciprocal_bounds(239)
    lo = (16 * lo5 - 4 * hi239) * COS_SCALE
    hi = (16 * hi5 - 4 * lo239) * COS_SCALE
    lower_integer = lo.numerator // lo.denominator
    require(hi < lower_integer + 1, "Machin pi enclosure")
    return lower_integer


def cosine_lower(numerator, denominator, pi_scaled):
    """Lower bound in units of COS_SCALE for cos(pi*numerator/denominator)."""
    numerator %= 2 * denominator
    numerator = min(numerator, 2 * denominator - numerator)
    scale = COS_SCALE
    x = numerator * pi_scaled // denominator
    # x/scale differs from the exact argument by less than 2/scale.
    term_low = term_high = lower = scale
    for j in range(1, 12):
        divisor = scale**2 * (2*j - 1) * (2*j)
        term_low = term_low * x**2 // divisor
        term_high = (term_high * x**2 + divisor - 1) // divisor
        lower += term_low if j % 2 == 0 else -term_high
    # The next Taylor term is positive, and the tail is alternating decreasing.
    return max(-scale, lower - 2)


def certify_cyclic_order(q, pi_scaled):
    # Conjugation and cyclic symmetry reduce orientation to [0, pi/q].
    bins = (640 + q - 1) // q
    angles = [[cosine_lower(4*bins*j + 2*i + 1, 2*q*bins, pi_scaled)
               for j in range(q)] for i in range(bins)]
    scale, unit = COS_SCALE, RADIAL_SCALE
    denominator = q * scale * unit
    pending = [(unit//2, unit), (unit, 2*unit), (2*unit, 4*unit)]
    leaves = 0
    while pending:
        left, right = pending.pop()
        mid = (left + right) // 2
        if left == mid:
            raise ArithmeticError(f"Unresolved angular certificate for q={q}")
        # The two pieces of C are 1- and 2-Lipschitz in amplitude,
        # and t- and 2t-Lipschitz in angle. Bound t^2/[64(1+t)] at right.
        budget = (F(3*(right-left), 2*unit) + F(3*right*22, 14*q*bins*unit)
                  + F(right**2, 64 * unit * (unit + right)))
        base = scale**2 * (unit**2 + mid**2)
        cross = 2 * scale * mid * unit
        for polygon in angles:
            # Both |1+t*omega| and -(-1-2t*cos(theta))_+ increase in cos(theta).
            lower = sum(isqrt(base + cross*c) - scale*unit
                        - max(0, -scale*unit - 2*mid*c) for c in polygon)
            if lower * budget.denominator <= denominator * budget.numerator:
                pending.extend(((left, mid), (mid, right)))
                break
        else:
            leaves += 1
    return leaves


def main():
    # Archimedes' upper bound on pi. For t >= 1/2, t <= 2 min(t,t^2).
    require(4 * F(22, 7) / 32**2 < F(1, 64), "cyclic quadrature loss")
    # e = sum_{j>=0} 1/j! < 1+1+1/2+1/6+(1/24)/(1-1/5).
    e_upper = 1 + 1 + F(1, 2) + F(1, 6) + F(1, 24) / (1 - F(1, 5))
    require(e_upper < F(11, 4), "exponential upper bound")
    tilt_loss = F(11, 4)**40 * F(2, 3)**129
    require(tilt_loss < F(1, 16384), "Gamma(129,1) left tail at 80")
    require(80**128 > 2**24 * factorial(128), "radial amplitude at 80")

    tilt_mass = 1 - F(1, 16384)
    require(2 * tilt_mass > 1, "small-amplitude convex minorant")
    large_ratio = (1 - F(128, 2**24)) * tilt_mass
    require(large_ratio**2 > F(4999, 5000), "large-amplitude squared gain")
    require(F(4999, 5000) > F(1991, 2000), "strict tail cost margin")

    # Example n_j = 1+5j^2, j=8,11,...  The derivative of sqrt(1+n_j/2)
    # as a function of j is positive increasing.
    require(1 + 5 * 8**2 >= 256, "example minimum number")
    require((3 * F(5, 2) * 8)**2 > F(9, 2)**2 * (F(3, 2) + F(5, 2)*8**2),
            "example gamma shell spacing")
    # At t>=4, C_q >= (1-1/sqrt(2))*t-1 >= t/64. At t<=1/2,
    # the real supporting line and the mean squared sine give a stronger bound.
    require(F(1, 2) < (1 - F(1, 4) - F(1, 64))**2,
            "large radial endpoint for cyclic angular comparison")
    pi_scaled = pi_floor()
    counts = [certify_cyclic_order(q, pi_scaled) for q in range(5, 32)]
    print("PASS cyclic orders 5 through 31; radial leaves", ",".join(map(str, counts)))


if __name__ == "__main__":
    main()
