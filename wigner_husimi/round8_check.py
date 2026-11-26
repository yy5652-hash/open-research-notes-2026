"""Exact scalar checks and optional finite-grid diagnostics for Round 8."""

import argparse
from fractions import Fraction as F
from math import asin, cos, exp, lgamma, log, pi, sin, sqrt


def arctan_bracket(q):
    partial = sum(F((-1) ** k, (2 * k + 1) * q ** (2 * k + 1))
                  for k in range(8))
    return partial, partial + F(1, 17 * q ** 17)


def exact_checks():
    a_lo, a_hi = arctan_bracket(5)
    b_lo, b_hi = arctan_bracket(239)
    pi_lo, pi_hi = F(314159, 100000), F(22, 7)
    assert pi_lo < 16 * a_lo - 4 * b_hi
    assert 16 * a_hi - 4 * b_lo < pi_hi

    coefficient, moment, kernel_upper = F(1, 4), F(1, 2), F(1)
    for j in range(1, 1025):
        kernel_upper -= coefficient * moment
        coefficient *= (j - F(1, 4)) / (j + 1)
        moment *= F(2 * j + 1, 2 * j + 2)
    angular_lower = pi_lo / 4 * (1 - (pi_hi / 19) ** 2 / 2) ** 2
    assert kernel_upper < F(7637, 10000) < F(191, 250) < angular_lower
    assert pi_hi / 2 * kernel_upper ** 2 < F(24, 25) ** 2

    assert pi_hi ** 2 / 8 < F(11, 10) ** 4
    assert 4 * pi_hi < 4 ** 2 and 8 < 3 ** 2
    assert F(32) / pi_hi ** 3 > F(101, 100) ** 2
    assert sum(F(5, 2) ** j / factorial for j, factorial in
               enumerate((1, 1, 2, 6, 24))) > 10
    assert 40 * (10 ** 14 + 2) < 49 * 10 ** 14
    delta = F(9, 10 ** 7)
    assert delta < F(1, 32) ** 4 and delta < F(1, 1000) ** 2
    w_upper = F(24, 25) + F(11, 10 * 32) + F(7, 1000) + 3 * delta
    g_lower = F(1009, 1000)
    assert w_upper < F(501, 500) < g_lower
    assert F(101, 100) ** 2 * (1 - F(7, 10 ** 7)) > g_lower ** 2
    print("Exact: k0 < 0.7637 < 0.764 < b, kappa < 0.96.")
    print("Exact: high nearby pairs have L/sqrt(n) < 1.002 and G^2/sqrt(n) > 1.009.")


def absolute_cosine_mean(offset, amplitude):
    offset, amplitude = abs(offset), abs(amplitude)
    if offset >= amplitude:
        return offset
    return 2 / pi * (
        sqrt((amplitude - offset) * (amplitude + offset))
        + offset * asin(offset / amplitude)
    )


def weighted_laguerre(degree, alpha, x, weight):
    previous, current = 0.0, weight
    for j in range(degree):
        previous, current = current, (
            (2 * j + 1 + alpha - x) * current - (j + alpha) * previous
        ) / (j + 1)
    return current


def pair_grid(m, n, population, cells):
    d = n - m
    w_step = sqrt(4 * n + 16 * sqrt(n + 1) + 30) / cells
    log_ratio = (lgamma(m + 1) - lgamma(n + 1)) / 2
    diagonal_signs = ((-1) ** m, (-1) ** n)
    w_sum = 0.0
    trace_sum = 0.0
    for i in range(cells):
        root_u = (i + 0.5) * w_step
        u = root_u ** 2
        base = exp(-u / 2)
        offset = (
            diagonal_signs[0] * population * weighted_laguerre(m, 0, u, base)
            + diagonal_signs[1] * (1 - population) * weighted_laguerre(n, 0, u, base)
        )
        cross_weight = exp(log_ratio + (d * log(u) - u) / 2)
        amplitude = (
            2 * sqrt(population * (1 - population))
            * weighted_laguerre(m, d, u, cross_weight)
        )
        trace_sum += offset * root_u
        w_sum += absolute_cosine_mean(offset, amplitude) * root_u

    g_cells = cells // 2
    g_step = (n / 2 + 12 * sqrt(n + 1) + 16) / g_cells
    angle_cosines = [cos(2 * pi * k / 192) for k in range(192)]
    log_m = lgamma(m + 1) / 2
    log_n = lgamma(n + 1) / 2
    g_sum = 0.0
    for i in range(g_cells):
        y = (i + 0.5) * g_step
        x = log(2 * y)
        a = sqrt(population) * exp(m * x / 2 - y - log_m)
        b = sqrt(1 - population) * exp(n * x / 2 - y - log_n)
        g_sum += sum(sqrt(max(0.0, (a - b) ** 2 + 2 * a * b * (1 + c)))
                     for c in angle_cosines) / len(angle_cosines)
    assert abs(trace_sum * w_step - 1) < 0.003
    return w_sum * w_step, (g_sum * g_step) ** 2


def screen():
    for m, n, p in ((61, 64, 0.5), (108, 128, 0.5),
                    (211, 256, 0.5), (211, 256, 0.15)):
        coarse_l, coarse_g2 = pair_grid(m, n, p, 4096)
        l, g2 = pair_grid(m, n, p, 8192)
        delta = sqrt(max((j + 1 - n) ** 2 + j + 1 for j in (m, n))) / n
        upper = (
            0.96 + 2 ** (-0.75) * sqrt(pi) * delta ** 0.25
            + (2 * sqrt(pi) + sqrt(8)) * sqrt(delta) + sqrt(8) * delta
        )
        lower = 8 / pi ** 2 * sqrt(pi * m / 2)
        assert abs(l / g2 - coarse_l / coarse_g2) < 0.001
        assert l / sqrt(n) < upper and g2 > lower
        print(f"Grid ({m}, {n}, {p:g}): L/G^2={l/g2:.8f}")

    for amplitudes in ((1, 1, 1, 1), (1, -1j, 0.4, -0.2), (3, 1, 0.1, -1j)):
        frequencies = (0, 1, 19, 361)
        size = 16384
        angular_sum = 0.0
        for j in range(size):
            t = 2 * pi * j / size
            angular_sum += abs(sum(a * complex(cos(k * t), sin(k * t))
                                   for a, k in zip(amplitudes, frequencies)))
        ratio = angular_sum / (size * sqrt(sum(abs(a) ** 2 for a in amplitudes)))
        assert ratio >= sqrt(pi) / 2 * cos(pi / 19)
        print(f"Grid relation-free L1/L2={ratio:.8f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--screen", action="store_true")
    args = parser.parse_args()
    exact_checks()
    if args.screen:
        screen()
