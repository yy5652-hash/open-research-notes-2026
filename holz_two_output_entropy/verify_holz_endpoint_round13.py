"""Exact Taylor checks and independent high-precision endpoint probes."""

from decimal import Decimal, localcontext
from fractions import Fraction as F


def add(*series):
    return tuple(sum(column) for column in zip(*series))


def scale(series, factor):
    return tuple(coefficient * factor for coefficient in series)


def multiply(left, right):
    return tuple(sum(left[k] * right[n - k] for k in range(n + 1)) for n in range(4))


def square_root(series, root_at_zero):
    assert series[0] == root_at_zero**2
    root = [root_at_zero]
    for n in range(1, 4):
        root.append(
            (series[n] - sum(root[k] * root[n - k] for k in range(1, n))) /
            (2 * root_at_zero)
        )
    return tuple(root)


def trig_series(angle):
    # The angle is pi/6 + sqrt(3) * angle * epsilon.
    sine = (F(1, 2), 3 * angle / 2, -3 * angle**2 / 4, -3 * angle**3 / 4)
    cosine_scaled = (F(1), -angle, -3 * angle**2 / 2, angle**3 / 2)
    return sine, cosine_scaled


def exact_checks():
    for t in map(F, ("0", "1/7", "1/2", "1", "2", "-1")):
        t1 = 7 * t / 3
        b, u = trig_series(2 * t / 3)
        z, v = trig_series(-t / 3)
        p = scale(multiply(u, v), F(3, 4))
        epsilon_t = (0, t, t1, 0)
        diagonal = multiply(b, add((1, 0, 0, 0), scale(z, -1), epsilon_t))
        coupling = multiply(u, epsilon_t)
        roots = []
        for sign, initial_value in ((1, F(1)), (-1, F(1, 2))):
            shifted = add(diagonal, scale(p, sign))
            radicand = add(
                multiply(shifted, shifted),
                scale(multiply(coupling, coupling), F(3, 4)),
            )
            roots.append(square_root(radicand, initial_value))

        plus, minus = roots
        energy = add(z, plus)
        # The log-reference derivatives at t0 are tanh(t0)=1/2 and sech^2(t0)=3/4.
        assert energy[0] == F(3, 2)
        assert energy[1] == t / 2
        assert energy[2] - t1 / 2 == 7 * t**2 / 8
        assert energy[3] - F(3, 8) * t1**2 == 49 * t**2 / 24 - 11 * t**3 / 8
        assert plus[1] - minus[1] == 5 * t / 2
    print("Exact Taylor checks passed at six rational parameter samples.")


def eigenvalues(s, b, z, t):
    # In the common P,Q eigenbasis, -A0 B0 joins (P,Q) to (-P,-Q).
    u, v = (1 - b * b).sqrt(), (1 - z * z).sqrt()
    levels = []
    for q, p_sign in ((1, 1), (1, -1)):
        top = s * (z + b * (1 - z) * q + u * v * p_sign) + t * b * q
        bottom = s * (z - b * (1 - z) * q - u * v * p_sign) - t * b * q
        mid = (top + bottom) / 2
        radius = (((top - bottom) / 2) ** 2 + (u * t) ** 2).sqrt()
        levels.extend((mid + radius, mid - radius))
    return sorted(levels, reverse=True)


def candidate(epsilon, t0):
    return (
        Decimal("0.5") + t0 * epsilon,
        Decimal("0.5") - t0 * epsilon / 2,
        t0 * (1 + 7 * epsilon / 3),
    )


def numerical_checks():
    with localcontext() as context:
        context.prec = 245
        t0 = Decimal(3).ln() / 2
        probabilities = (Decimal(3) / 8,) * 2 + (Decimal(1) / 8,) * 2
        f_star = -sum(probability * probability.ln() for probability in probabilities)
        coefficient_c = 7 * t0**2 / 8
        coefficient_d = 49 * t0**2 / 24 - 11 * t0**3 / 8
        epsilon = Decimal("1e-56")
        s = 1 / epsilon
        b, z, t = candidate(epsilon, t0)
        top, runner_up, _, _ = eigenvalues(s, b, z, t)
        top_only = top - (2 * (t.exp() + (-t).exp())).ln()
        extracted_d = (top_only - 3 * s / 2 + f_star - coefficient_c * epsilon) / epsilon**2
        extracted_gap_shift = top - runner_up - s / 2
        d_error = abs(extracted_d - coefficient_d)
        gap_error = abs(extracted_gap_shift - 5 * t0 / 2)
        assert max(d_error, gap_error) < Decimal("1e-50")
        print(f"245-digit spectral probe: D error {d_error:.3E}; gap-shift error {gap_error:.3E}.")

        prefactor = (-5 * t0 / 2).exp()
        errors = []
        for s in map(Decimal, ("80", "160", "320", "640")):
            levels = eigenvalues(s, *candidate(1 / s, t0))
            relative_trace = sum((level - levels[0]).exp() for level in levels)
            scaled = relative_trace.ln() * (s / 2).exp()
            errors.append(abs(scaled / prefactor - 1))
            print(f"s={s}: scaled trace correction {scaled:.10f}.")
        assert all(next_error < error for error, next_error in zip(errors, errors[1:]))
        assert errors[-1] < Decimal("0.01")
        print(f"Predicted limiting coefficient {prefactor:.10f}.")


if __name__ == "__main__":
    exact_checks()
    numerical_checks()
