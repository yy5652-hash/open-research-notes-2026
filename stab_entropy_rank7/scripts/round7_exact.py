"""Integer/Fraction checks for the Pauli-transfer bounds in CODEX_ROUND7.md."""

from fractions import Fraction
from itertools import combinations
from math import sqrt
from random import Random
import sys


ZERO = (0, 0)
WEIGHTS = tuple(range(8, 0, -1))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def scale(k, x):
    return k * x[0], k * x[1]


def conjugate(x):
    return x[0], -x[1]


def modulus2(x):
    return x[0] ** 2 + x[1] ** 2


def walsh(values):
    values = list(values)
    stride = 1
    while stride < len(values):
        for start in range(0, len(values), 2 * stride):
            for left in range(start, start + stride):
                right = left + stride
                x, y = values[left], values[right]
                values[left] = x[0] + y[0], x[1] + y[1]
                values[right] = x[0] - y[0], x[1] - y[1]
        stride *= 2
    return values


def transitions(u, v):
    # X^shift Z^phase differs from the Hermitian Pauli by a fourth root of unity.
    for shift in range(len(u)):
        yield from walsh(mul(conjugate(u[i ^ shift]), x) for i, x in enumerate(v))


def purity(v):
    return Fraction(sum(modulus2(z) ** 2 for z in transitions(v, v)), len(v))


def moments(u, v):
    first = tuple(map(modulus2, transitions(u, u)))
    second = tuple(map(modulus2, transitions(v, v)))
    cross = tuple(transitions(u, v))
    d = len(u)
    overlap = Fraction(sum(a * b for a, b in zip(first, second)), d)
    assert overlap == Fraction(sum(modulus2(z) ** 2 for z in cross), d)
    phase = Fraction(sum(mul(mul(z, z), mul(z, z))[0] for z in cross), d)
    return purity(u), purity(v), overlap, phase


def cube(weights):
    size = len(weights)
    return sum(
        sum(weights[i] * weights[i ^ a] * weights[i ^ b] * weights[i ^ a ^ b]
            for i in range(size)) ** 2
        for a in range(size) for b in range(size)
    )


def spectral_vertices(weights):
    g = [x * x for x in sorted(weights, reverse=True)]
    s = sum(x * x for x in g)
    k = (g[0] + g[1]) ** 2 + (g[2] + g[3]) ** 2
    return [(x, min(x, k - x) / 2)
            for x in (Fraction(s), min(Fraction(s), Fraction(k, 2)))]


def two_line_cap(a, b):
    return max(s * t + 12 * d * e
               for s, d in spectral_vertices(a)
               for t, e in spectral_vertices(b))


def split_certificate():
    target = cube(WEIGHTS)
    normalizer = sum(w * w for w in WEIGHTS) ** 4
    assert target == 1091996928
    assert purity(tuple((w, 0) for w in WEIGHTS)) == target
    assert Fraction(target, normalizer) == Fraction(473957, 751689)
    margin = normalizer * Fraction(939, 1000) ** 8
    assert margin < normalizer * Fraction(943, 1000) ** 8 < target
    assert Fraction(939, 1000) + Fraction(1, 250) == Fraction(943, 1000)
    old_passes = 0
    worst_line = 0
    for tail in combinations(WEIGHTS[1:], 3):
        a = (8,) + tail
        b = tuple(w for w in WEIGHTS if w not in a)
        aa, bb = cube(a), cube(b)
        assert purity(tuple((w, 0) for w in a)) == aa
        assert purity(tuple((w, 0) for w in b)) == bb
        scalar_comparator(a, b, aa, bb)
        old_passes += target > aa + bb and (target - aa - bb) ** 2 > 196 * aa * bb
        # l=2, l=1, and p>=1 respectively. The last destroys a square root exactly.
        assert aa + bb + 14 * sum(w ** 4 for w in a) * sum(w ** 4 for w in b) < margin
        line_bound = aa + bb + 14 * two_line_cap(a, b)
        assert line_bound < margin
        worst_line = max(worst_line, line_bound)
        assert margin > aa + bb and (margin - aa - bb) ** 2 > 49 * aa * bb
    assert old_passes == 14
    assert worst_line == 1039960216
    print(f"35/35 partitions in all three code cases; old test {old_passes}/35")
    print(f"largest common-line raw ceiling = {worst_line}")


def scalar_comparator(a, b, aa, bb):
    def place(weights, labels, d):
        entries = dict(zip(labels, weights))
        return tuple((entries.get(i, 0), 0) for i in range(d))

    def determinants(weights):
        return (weights[0] * weights[1]) ** 2 + (weights[2] * weights[3]) ** 2

    base = sum(x ** 4 for x in a) * sum(y ** 4 for y in b)
    for d, labels, expected in (
        (8, (0, 1, 4, 5), base + 12 * determinants(a) * determinants(b)),
        (16, (0, 4, 8, 12), base),
    ):
        u = place(a, (0, 1, 2, 3), d)
        v = place(b, labels, d)
        assert moments(u, v) == (aa, bb, expected, expected)
        assert purity(u + v) == aa + bb + 14 * expected <= cube(WEIGHTS)


def rank_one_rotation(columns, indices, phase, denominator):
    """Return integer numerators, multiplying the common frame denominator."""
    multiplier = len(indices) * denominator
    offset = (phase[0] - denominator, phase[1])
    result = []
    for col in columns:
        total = (sum(col[i][0] for i in indices), sum(col[i][1] for i in indices))
        shift = mul(offset, total)
        result.append(tuple(add(scale(multiplier, x), shift) if i in indices
                            else scale(multiplier, x) for i, x in enumerate(col)))
    return tuple(result), multiplier


def basis(d, indices):
    return tuple(tuple((int(j == i), 0) for j in range(d)) for i in indices)


def rank_two_matrix_checks():
    for d in (2, 4, 8):
        left, ld = rank_one_rotation(basis(d, (0, 1)), range(d), (24, 7), 25)
        right, rd = rank_one_rotation(basis(d, (d - 1, 0)), range(d), (20, -21), 29)
        for a, b in ((1, 1), (2, 1), (13, 8), (13, 1), (3, 0)):
            matrix = tuple(
                tuple(add(scale(a, mul(left[0][i], conjugate(right[0][j]))),
                          scale(b, mul(left[1][i], conjugate(right[1][j]))))
                      for j in range(d))
                for i in range(d)
            )
            fourth = sum(modulus2(z) ** 2 for shift in range(d)
                         for z in walsh(matrix[i][i ^ shift] for i in range(d)))
            cap = a ** 4 + 6 * a * a * b * b + b ** 4
            assert fourth <= d * (ld * rd) ** 4 * cap
            assert purity(((a, 0), (b, 0)) + (ZERO,) * (d - 2)) == (
                a ** 8 + 14 * a ** 4 * b ** 4 + b ** 8
            )
            assert sum(modulus2(z) ** 2 for z in walsh(
                ((a, 0), (b, 0)) + (ZERO,) * (d - 2))) == d * cap
    print("rank-two transfer inequality: 15 complex matrix checks and diagonal equality")


def vector(weights, left, right):
    return tuple(
        tuple(sum(mul(left[k][i], right[k][j])[s] * w for k, w in enumerate(weights))
              for s in range(2))
        for i in range(len(left[0])) for j in range(len(right[0]))
    )


def no_pauli_eigenvector(v):
    weights = tuple(map(modulus2, v))
    assert min(weights) > 0 and weights.count(max(weights)) == 1
    norm_squared = sum(weights)
    assert all(modulus2(z) < norm_squared ** 2
               for z in tuple(transitions(v, v))[1:])


def physical_checks():
    lines = ((0, 1, 2, 3), (8, 9, 12, 13))
    a, ad = rank_one_rotation(basis(16, lines[0]), lines[0], (24, 7), 25)
    b, bd = rank_one_rotation(basis(16, lines[1]), lines[1], (24, -7), 25)
    assert ad == bd
    bob, bobd = rank_one_rotation(basis(8, range(8)), range(8), (20, 21), 29)
    no_pauli_eigenvector(bob[0])
    v0 = vector(WEIGHTS, a + b, bob)
    u, v = v0[:len(v0) // 2], v0[len(v0) // 2:]
    aa, bb, mixed, phase = moments(u, v)
    raw_scale = (ad * bobd) ** 8
    assert mixed <= raw_scale * two_line_cap(WEIGHTS[:4], WEIGHTS[4:])
    assert purity(v0) == aa + bb + 12 * mixed + 2 * phase
    assert abs(phase) <= mixed
    # Add an incompatible stabilizer qubit |0> versus |+>, keeping integers.
    aa2, bb2, mixed2, _ = moments(u + (ZERO,) * len(u), v + v)
    assert aa2 == aa and bb2 == 16 * bb and mixed2 == 2 * mixed
    # Arbitrarily small dense Alice rotation removes even the original flag check.
    moved, md = rank_one_rotation(a + b, range(16), (999999, 2000), 1000001)
    no_pauli_eigenvector(moved[0])
    eps2 = Fraction((999999 - 1000001) ** 2 + 2000 ** 2, 1000001 ** 2)
    assert eps2 < Fraction(1, 500) ** 2
    moved_purity = purity(vector(WEIGHTS, moved, bob)) / (raw_scale * md ** 8 * 204 ** 4)
    assert moved_purity < Fraction(473957, 751689)
    print("physical 4|3 checks: transfer identity, code factor, and two dense frames")


def scan():
    """Floating exploratory search on unrestricted frames, separate from certificates."""
    rng = Random(701)

    def frame(d, width):
        cols = []
        for _ in range(width):
            col = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(d)]
            for prev in cols:
                coeff = sum(x.conjugate() * y for x, y in zip(prev, col))
                col = [y - coeff * x for x, y in zip(prev, col)]
            norm = sqrt(sum(abs(x) ** 2 for x in col))
            cols.append(tuple(x / norm for x in col))
        return tuple(tuple((x.real, x.imag) for x in col) for col in cols)

    for db in (8, 16):
        best = 0.0
        for sample in range(16):
            w = WEIGHTS if sample < 8 else tuple(
                sorted((rng.randrange(1, 101) for _ in WEIGHTS), reverse=True))
            psi = vector(w, frame(16, 8), frame(db, 8))
            ratio = sum(modulus2(z) ** 2 for z in transitions(psi, psi)) / (len(psi) * cube(w))
            best = max(best, ratio)
        print(f"floating 4|{db.bit_length() - 1}: 16 trials, highest P/CB {best:.6f}")


if __name__ == "__main__":
    if "--scan" in sys.argv:
        scan()
    else:
        split_certificate()
        rank_two_matrix_checks()
        physical_checks()
