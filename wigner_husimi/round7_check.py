"""Exact scalar checks and optional Fourier-grid diagnostics for Round 7."""

import argparse
from fractions import Fraction
from math import exp, isqrt, lgamma, log, pi, sqrt


def arctan_bracket(reciprocal):
    partial = sum(
        Fraction((-1) ** j, (2 * j + 1) * reciprocal ** (2 * j + 1))
        for j in range(60)
    )
    return partial, partial + Fraction(1, 121 * reciprocal**121)


def minus_log_bracket(value):
    z = (1 - value) / (1 + value)
    partial = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(40))
    return partial, partial + 2 * z**81 / (81 * (1 - z**2))


def exact_checks():
    atan5_lo, atan5_hi = arctan_bracket(5)
    atan239_lo, atan239_hi = arctan_bracket(239)
    pi_lo = 16 * atan5_lo - 4 * atan239_hi
    pi_hi = 16 * atan5_hi - 4 * atan239_lo
    assert Fraction(157, 50) < pi_lo < pi_hi < Fraction(22, 7)
    b_low = Fraction(2, 3) * (1 + 50 / (81 * pi_hi))
    b_high = Fraction(2, 3) * (1 + 50 / (81 * pi_lo))
    log_lo = minus_log_bracket(b_high)[0]
    log_hi = minus_log_bracket(b_low)[1]
    scale = 10**55
    for name, rate in (("C_*", Fraction(5)), ("C_**", Fraction(9, 2))):
        scaled_lo = log_lo / rate * scale**2
        scaled_hi = log_hi / rate * scale**2
        lower = isqrt(scaled_lo.numerator // scaled_lo.denominator)
        upper = isqrt(scaled_hi.numerator // scaled_hi.denominator) + 1
        assert upper == lower + 1
        print(f"0.{lower:055d} < {name} < 0.{upper:055d}")

    coefficient = Fraction(1, 4)
    moment = Fraction(1, 2)
    kernel_mean_upper = Fraction(1)
    for j in range(1, 257):
        kernel_mean_upper -= coefficient * moment
        coefficient *= (j - Fraction(1, 4)) / (j + 1)
        moment *= Fraction(2 * j + 1, 2 * j + 2)
    assert kernel_mean_upper < Fraction(77, 100)
    assert Fraction(11, 7) * kernel_mean_upper**2 < Fraction(24, 25) ** 2
    assert (4 * Fraction(11, 25)) ** 2 < pi_lo
    print("Exact checks: k0 < 77/100, kappa < 24/25, 11/25 < sqrt(pi)/4")


def screen():
    import numpy as np

    radial_errors = []
    for center in (256, 1024, 4096):
        x = center / 2
        ratios = []
        for t in (-0.8, 0.4, 1.1):
            shift = t * sqrt(center) / 2
            moment = exp(lgamma(x + 1 + shift) - lgamma(x + 1) - shift * log(x))
            ratios.append(abs(moment / exp(t * t / 4) - 1))
        radial_errors.append(max(ratios))
    assert radial_errors[0] > radial_errors[1] > radial_errors[2]
    print("Radial moment relative errors:", ", ".join(f"{v:.4g}" for v in radial_errors))

    def wigner(samples, step):
        count = len(samples)
        offsets = np.arange(count) - count // 2
        padded = np.pad(samples, count // 2)
        products = padded[count + offsets[:, None] + offsets]
        products = products * padded[count + offsets[:, None] - offsets].conj()
        transforms = np.fft.fft(np.fft.ifftshift(products, axes=1), axis=1)
        return np.fft.fftshift(transforms.real, axes=1) * step / pi

    def compact_husimi(samples, positions, step):
        gaussian = np.exp(-(positions[None, :] - positions[:, None]) ** 2 / 2)
        windowed = gaussian * samples
        amplitudes = np.fft.fft(windowed, axis=1) * step / pi**0.25
        momentum_step = 2 * pi / (len(samples) * step)
        return np.abs(amplitudes).sum() * step * momentum_step / (4 * pi)

    def oscillator_samples(coefficients, positions):
        previous = np.zeros_like(positions)
        current = np.exp(-positions**2 / 2) / pi**0.25
        result = np.zeros_like(positions, dtype=complex)
        for level, coefficient in enumerate(coefficients):
            result += coefficient * current
            previous, current = current, (
                2**0.5 * positions * current - level**0.5 * previous
            ) / (level + 1) ** 0.5
        return result

    def band_husimi(coefficients):
        levels = np.flatnonzero(coefficients)
        radius = (np.arange(1200) + 0.5) * ((len(coefficients)**0.5 + 9) / 1200)
        angles = 2 * pi * np.arange(1024) / 1024
        norm = np.array([lgamma(int(n) + 1) / 2 for n in levels])
        radial = np.exp(-radius[:, None] ** 2 / 2 + np.log(radius[:, None]) * levels - norm)
        phases = np.exp(-1j * levels[:, None] * angles)
        coherent_amplitude = (radial * coefficients[levels]) @ phases
        return (np.abs(coherent_amplitude).mean(axis=1) * radius).sum() * (radius[1] - radius[0])

    def metrics(w):
        area = pi / len(w)
        trace = w.sum() * area
        purity = 2 * pi * np.square(w).sum() * area
        assert abs(trace - 1) < 1e-8 and abs(purity - 1) < 1e-8
        return np.abs(w).sum() * area

    step = 0.035
    positions = (np.arange(1024) - 512) * step
    momenta = np.fft.fftshift(np.fft.fftfreq(len(positions), step)) * pi
    coefficients = np.array([1, -0.21j, 0.35 + 0.2j, 0.13, -0.28j])
    coefficients /= np.linalg.norm(coefficients)
    w = wigner(oscillator_samples(coefficients, positions), step)
    metrics(w)
    alpha = (positions[:, None] - 1j * momenta[None, :]) / 2**0.5
    polynomial = sum(c * alpha**n * np.exp(-lgamma(n + 1) / 2) for n, c in enumerate(coefficients))
    husimi = np.exp(-np.abs(alpha) ** 2) * np.abs(polynomial) ** 2 / (2 * pi)
    squared_wigner = 2 * pi * np.square(w)
    area = pi / len(positions)
    errors = []
    for u, v in [(0, 0.6), (0.36, -0.71), (0.17, 0.31), (0.94, 0)]:
        phase_x = np.exp(0.5j * u * positions)
        phase_p = np.exp(0.5j * v * momenta)
        q_hat = (phase_x @ husimi @ phase_p) * area
        p_hat = (phase_x**2 @ squared_wigner @ phase_p**2) * area
        errors.append(abs(q_hat**2 - p_hat * np.exp(-(u * u + v * v) / 8)))
    assert max(errors) < 1e-10
    print(f"Midpoint identity, four characteristic values: max error {max(errors):.3g}")

    step = 0.016
    positions = (np.arange(1024) - 512) * step
    for a in (0.25, 0.44, 0.63):
        for chirp in (0, 2, 8):
            t = positions / a
            wave = np.maximum(0, 1 - t**2) ** 3 * (1 + 0.2 * t) * np.exp(1j * chirp * t**2)
            wave /= (np.vdot(wave, wave).real * step) ** 0.5
            l1 = metrics(wigner(wave, step))
            g = compact_husimi(wave, positions, step)
            ratio = l1 / g**2
            assert ratio < 4 * a / pi**0.5
            print(f"Strip a={a:.2f} chirp={chirp}: ratio {ratio:.7f}")

    step = 0.035
    positions = (np.arange(1536) - 768) * step
    for center, width in ((49, 9), (144, 26)):
        for occupation in (0.50, 0.80):
            j = np.arange(-width, width + 1)
            envelope = np.exp(-2 * (j / width) ** 2 + 0.23j * j**2)
            envelope[width] = 0
            envelope *= ((1 - occupation) / np.vdot(envelope, envelope).real) ** 0.5
            envelope[width] = occupation**0.5
            coefficients = np.pad(envelope, (center - width, 0))
            l1 = metrics(wigner(oscillator_samples(coefficients, positions), step))
            g = band_husimi(coefficients)
            print(
                f"Band ({center},{width}) center mass={occupation:.2f}: "
                f"ratio {l1 / g**2:.7f}, L/sqrt(N) {l1 / center**0.5:.7f}"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screen", action="store_true", help="also run the binary64 diagnostics")
    exact_checks()
    if parser.parse_args().screen:
        screen()
