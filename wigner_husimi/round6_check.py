"""Exact intervals for Round 6 constants and an optional floating-point screen."""

import argparse
from fractions import Fraction
from math import factorial, isqrt


def arctan_bounds(x, terms=64):
    partial = sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(terms))
    return partial, partial + x**(2*terms+1) / (2*terms+1)


def log2_bounds(terms=64):
    x = Fraction(1, 3)
    partial = 2 * sum(x**(2*k+1) / (2*k+1) for k in range(terms))
    first_omitted = 2 * x**(2*terms+1) / (2*terms+1)
    return partial, partial + first_omitted / (1-x*x)


def exp_bounds(x, terms=64):
    partial = sum(x**k / factorial(k) for k in range(terms))
    first_omitted = x**terms / factorial(terms)
    return partial, partial + first_omitted / (1-x/Fraction(terms+1))


def show_enclosure(label, lower, upper, digits=55):
    scale = 10**digits
    left = lower * scale
    right = upper * scale
    lower_int = left.numerator // left.denominator
    upper_int = -(-right.numerator // right.denominator)
    assert upper_int - lower_int <= 2

    def format_int(value):
        return f"{value // scale}.{value % scale:0{digits}d}"

    print(label, f"[{format_int(lower_int)}, {format_int(upper_int)}]")


def certify_constants():
    a, b = arctan_bounds(Fraction(1, 5))
    c, d = arctan_bounds(Fraction(1, 239))
    pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
    ln_lo, ln_hi = log2_bounds()
    e_lo, e_hi = exp_bounds(Fraction(1, 5))

    assert Fraction(49, 16) < pi_lo
    global_lo = (2+4*ln_lo) / pi_hi
    global_hi = (2+4*ln_hi) / pi_lo
    assert global_hi < Fraction(38, 25)
    show_enclosure("Universal ratio factor", global_lo, global_hi)

    band_lo = Fraction(2, 3) * (1+Fraction(50, 81)/pi_hi) * e_lo
    band_hi = Fraction(2, 3) * (1+Fraction(50, 81)/pi_lo) * e_hi
    assert band_hi < Fraction(49, 50)
    show_enclosure("Band limsup at C=1/5", band_lo, band_hi)


def screen():
    from round5_band_search import ratios, vectors

    for n in (49, 100, 225, 324):
        width = isqrt(n) // 5
        indices, states = vectors(n, width)
        coarse = ratios(indices, states, 4800, 128)
        best = max(range(len(coarse)), key=coarse.__getitem__)
        fine, = ratios(indices, [states[best]], 12000, 512)
        print(n, width, len(states), states[best][0],
              f"coarse={coarse[best]:.9f}", f"refined={fine:.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screen", action="store_true")
    arguments = parser.parse_args()
    certify_constants()
    if arguments.screen:
        screen()
