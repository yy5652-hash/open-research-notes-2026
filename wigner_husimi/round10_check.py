"""Exact scalar bounds and optional finite-grid diagnostics for Round 10."""

import argparse
from cmath import exp as complex_exp
from fractions import Fraction as F
from math import cos, isqrt, pi, sin, sqrt


def exp_upper(x, degree=18):
    term = total = F(1)
    for k in range(1, degree + 1):
        term *= x / k
        total += term
    return total + term * x / (degree + 1) / (1 - x / (degree + 2))


def sqrt_upper(x, scale=10**9):
    return F(isqrt(x.numerator * scale**2 // x.denominator) + 1, scale)


def atan_bounds(inverse, terms=12):
    partial = sum(F((-1)**k, (2*k + 1) * inverse**(2*k + 1)) for k in range(terms))
    return partial, partial + F(1, (2*terms + 1) * inverse**(2*terms + 1))


def certify():
    h = F(3, 10)
    cap = F(313, 200)
    # Fourth power of the Gaussian bound, maximized on s <= 1/3.
    assert (1 + F(225, 64*9)) * exp_upper(16*h*h) < cap**4

    # Square of the fractional-Fourier bound on s in [a,b].
    grid = 3000
    worst = F(0)
    for index in range(grid // 3, grid):
        a, b = F(index, grid), F(index + 1, grid)
        exponent = 2*h*h*(1 + sqrt_upper(1 - a*a)) / a
        worst = max(worst, 2*b*exp_upper(exponent))
    assert worst < cap**2

    lo5, _ = atan_bounds(5)
    _, hi239 = atan_bounds(239)
    pi_lo = 16*lo5 - 4*hi239
    assert (4*h)**2 < pi_lo
    assert 2*cap/pi_lo < F(997, 1000)
    print('Exact checks passed on 2,000 rational intervals; 2K/pi < 997/1000.')


def radial_screen():
    """Check the two monotone ratios for one complex Fock polynomial."""
    amplitudes = (1, 0.1j, -2, 0, 1 + 2j, -0.5j, 2)
    angles = [complex_exp(2j*pi*k/256) for k in range(256)]
    radii = [0.25 + index/40 for index in range(81)]
    stripped = [sum(abs(sum(c*(r*z)**k for k, c in enumerate(amplitudes)))
                    for z in angles) / len(angles) for r in radii]
    reversed_means = [mean/r**6 for mean, r in zip(stripped, radii)]
    assert all(a < b for a, b in zip(stripped, stripped[1:]))
    assert all(a > b for a, b in zip(reversed_means, reversed_means[1:]))
    print('Radial screen passed for a complex polynomial with seven offsets.')


def cross_screen():
    """Integrate a truncated transform for two rotated triangular profiles."""
    h = 0.3
    dx = 2*h/48
    x = [-h + (index + 0.5)*dx for index in range(48)]
    values = [1 - abs(u)/h for u in x]
    dp = 0.75
    frequencies = [dp*index for index in range(-100, 101)]
    fourier = [[complex_exp(-1j*p*u) for u in x] for p in frequencies]
    for angle in (0.55, 1.2, pi/2):
        s, c = sin(angle), cos(angle)
        kernel = [[a*b*complex_exp(-1j*(c*(u*u+v*v)/2+u*v)/s)
                   for v, b in zip(x, values)] for u, a in zip(x, values)]
        rows = list(zip(*kernel))
        area = 0.0
        for phase_row in fourier:
            transformed = [sum(z*w for z, w in zip(row, phase_row)) for row in rows]
            area += sum(abs(sum(z*w for z, w in zip(transformed, row))) for row in fourier)
        # Each triangular profile has Fourier L1 norm sqrt(2*pi).
        scaled_cross_norm = sqrt(2*s)*area*(dx*dp)**2/(4*pi*pi)
        assert scaled_cross_norm < 1.565
        print(f'Triangular-profile screen at {angle:.4f} rad: {scaled_cross_norm:.6f}.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--screen', action='store_true')
    args = parser.parse_args()
    certify()
    if args.screen:
        radial_screen()
        cross_screen()
