"""Read-only, 120-digit checks of the clipping and entrywise examples."""

import json
from pathlib import Path

import mpmath as mp
import numpy as np


ROOT = Path(__file__).resolve().parent


def descending(values):
    return sorted(values, reverse=True)


def singular_values(matrix):
    return descending(mp.svd_c(matrix, compute_uv=False))


def hermitian_power(spectrum, exponent):
    values, basis = spectrum
    return basis * mp.diag([value**exponent for value in values]) * basis.H


def crossed_heinz(a, b, t):
    return (
        hermitian_power(a, t) * hermitian_power(b, 1 - t)
        + hermitian_power(b, t) * hermitian_power(a, 1 - t)
    )


def decimal_complex(value):
    real, sign, imaginary = value.strip("()").split()
    return mp.mpc(real, sign + imaginary.removesuffix("j"))


def check_clipping():
    data = json.loads((ROOT / "clip_counterexample_data.json").read_text())
    x, y = (
        mp.matrix([[decimal_complex(value) for value in row] for row in data[key]])
        for key in ("X", "Y")
    )
    a, b = x * x.H, y * y.H
    h, basis = mp.eigh(a + b)
    h1, h2 = h[2], h[1]
    vector = basis[:, 2]
    k = mp.eye(3) + (mp.sqrt(h2 / h1) - 1) * vector * vector.H
    t = mp.mpf(data["t"])
    before = singular_values(crossed_heinz(mp.eigh(a), mp.eigh(b), t))
    after = singular_values(crossed_heinz(mp.eigh(k * a * k), mp.eigh(k * b * k), t))
    budget = h1 - h2
    differences = [left - right for left, right in zip(before, after)]
    excess = sum(max(value, 0) for value in differences) - budget
    assert sum(differences[:2]) < budget < sum(differences)
    assert sum(before[:2]) < h1 + h2
    print("clipping excess:", mp.nstr(excess, 22))
    print("normalized excess:", mp.nstr(excess / (h1 + h2), 14))


def log_spectrum(generator, logarithms):
    entries = [mp.mpf(float(value)) for value in generator]
    hermitian = mp.diag(entries[6:9])
    for index, (row, col) in enumerate(((0, 1), (0, 2), (1, 2))):
        hermitian[row, col] = mp.mpc(entries[index], entries[index + 3])
        hermitian[col, row] = hermitian[row, col].conjugate()
    angles, vectors = mp.eigh(hermitian)
    basis = vectors * mp.diag([mp.exp(mp.j * angle) for angle in angles]) * vectors.H
    values = [
        mp.exp(min(mp.mpf(5), mp.mpf(float(value)))) if value > -60 else mp.mpf(0)
        for value in logarithms
    ]
    return values, basis


def check_entrywise(kind):
    params = np.load(ROOT / f"sv_entry_{kind}_j2.npy", allow_pickle=False)
    a = log_spectrum(params[:9], params[18:21])
    b = log_spectrum(params[9:18], params[21:24])
    t = mp.mpf(1) / 8
    h = hermitian_power(a, 1) + hermitian_power(b, 1)
    if kind == "C":
        target = crossed_heinz(a, b, t)
        values = singular_values(target)
    else:
        x, y = hermitian_power(a, t), hermitian_power(b, t)
        target = y * hermitian_power(a, 1 - 2 * t) * y
        target += x * hermitian_power(b, 1 - 2 * t) * x
        values = descending(mp.eigh(target, eigvals_only=True))
    h_values = descending(mp.eigh(h, eigvals_only=True))
    assert values[1] > h_values[1]
    assert sum(values[:2]) < sum(h_values[:2])
    print(f"{kind} at 1/8: entrywise ratio:", mp.nstr(values[1] / h_values[1], 14))
    print(f"{kind} at 1/8: Ky Fan 2 ratio:", mp.nstr(sum(values[:2]) / sum(h_values[:2]), 14))


if __name__ == "__main__":
    with mp.workdps(120):
        check_clipping()
        check_entrywise("C")
        check_entrywise("f")
