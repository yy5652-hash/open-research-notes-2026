"""Exact finite checks for the PPT contact arguments in CODEX_ROUND2.md."""

from fractions import Fraction
from itertools import combinations, groupby, product
from random import Random


PAIRS = tuple(combinations(range(3), 2))
MODULUS = 1009


def hildebrand(spectrum, second=False):
    a, b, c, d, e, f, g, h, k = spectrum
    if second:
        f, g = g, f
    return ((2 * k, h - a, f - b), (h - a, 2 * g, e - c), (f - b, e - c, 2 * d))


def principal_minors(matrix):
    (a, x, y), (_, b, z), (_, _, c) = matrix
    det = a * b * c + 2 * x * y * z - a * z**2 - b * y**2 - c * x**2
    return (a, b, c, a * b - x**2, a * c - y**2, b * c - z**2, det)


def monomials():
    return [(i, i, 1) for i in range(3)] + [(i, j, sign) for i, j in PAIRS for sign in (-1, 1)]


def value(label, amplitudes):
    i, j, sign = label
    return sign * amplitudes[i] * amplitudes[j]


def gradient(label, amplitudes):
    i, j, sign = label
    return tuple(sign * ((k == i) * amplitudes[j] + (k == j) * amplitudes[i]) for k in range(3))


def check_ties(amplitudes):
    labels = sorted(monomials(), key=lambda label: value(label, amplitudes))
    for _, group in groupby(labels, key=lambda label: value(label, amplitudes)):
        tied = list(group)
        if len(tied) > 1:
            assert len({gradient(label, amplitudes) for label in tied}) > 1
    return labels


def check_contact(spectrum, amplitudes):
    assert list(spectrum) == sorted(spectrum, reverse=True) and spectrum[-1] >= 0
    for second in (False, True):
        minors = principal_minors(hildebrand(spectrum, second))
        assert min(minors) >= 0
    labels = check_ties(amplitudes)
    assigned = dict(zip(labels, spectrum, strict=True))
    assert sum(weight * value(label, amplitudes) for label, weight in assigned.items()) == 0
    for _, group in groupby(labels, key=lambda label: value(label, amplitudes)):
        assert len({assigned[label] for label in group}) == 1

    diagonal = [assigned[i, i, 1] for i in range(3)]
    allocation = [Fraction(0) for _ in diagonal]
    edges = []
    for i, j in PAIRS:
        plus, minus = assigned[i, j, 1], assigned[i, j, -1]
        c = Fraction(minus - plus, 2)
        b = Fraction(plus + minus, 2)
        assert b - c == plus >= 0 and c >= 0
        if not c:
            continue
        assert amplitudes[i] > 0 and amplitudes[j] > 0
        a = c * Fraction(amplitudes[j], amplitudes[i])
        d = c * Fraction(amplitudes[i], amplitudes[j])
        assert a * d == c**2
        assert a * amplitudes[i] ** 2 == d * amplitudes[j] ** 2
        p, q = b, c**2 / b
        assert 0 < q <= b and p * q / a == d and p * q == c**2
        allocation[i] += a
        allocation[j] += d
        edges.append((i, j))
    for i, s in enumerate(amplitudes):
        assert allocation[i] == (diagonal[i] if s else 0)
    assert all(d - a >= 0 for d, a in zip(diagonal, allocation, strict=True))
    return len(edges)


def gaussian_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def gaussian_scale(a, scale):
    return scale * a[0], scale * a[1]


def gaussian_multiply(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gaussian_conjugate(a):
    return a[0], -a[1]


def product_vector(x, y):
    return [gaussian_multiply(a, b) for a, b in product(x, y)]


def insert_modular_row(basis, row):
    row = [value % MODULUS for value in row]
    for i, value in enumerate(row):
        if not value:
            continue
        if i not in basis:
            inverse = pow(value, -1, MODULUS)
            basis[i] = [entry * inverse % MODULUS for entry in row]
            return
        row = [(entry - value * pivot) % MODULUS for entry, pivot in zip(row, basis[i], strict=True)]


def check_face_span(s):
    rng = Random(223)
    basis = {}
    for trial in range(1, 1001):
        x2, x3, y2, y3 = [(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(4)]
        first = gaussian_add(
            gaussian_scale(gaussian_multiply(x2, y2), -s[1]),
            gaussian_scale(gaussian_multiply(x3, y3), -s[2]),
        )
        vector = product_vector(((1, 0), x2, x3), (first, gaussian_scale(y2, s[0]), gaussian_scale(y3, s[0])))
        for part in range(2):
            assert sum(s[j] * vector[4 * j][part] for j in range(3)) == 0
        # Dropping coordinate 00 is an isomorphism on the hyperplane since s[0] != 0.
        reduced = vector[1:]
        row = [a * a + b * b for a, b in reduced]
        for i, j in combinations(range(8), 2):
            row.extend(gaussian_multiply(reduced[i], gaussian_conjugate(reduced[j])))
        insert_modular_row(basis, row)
        if len(basis) == 64:
            return trial
    raise AssertionError(f"Did not certify span for {s}")


def check_sacchi():
    # Rational Gaussian representatives of the two zero-expectation families.
    probes = [
        ((0, 1, 0), (1, 0, 0)), ((1, 0, 0), (0, -1, 0)),
        ((1, 1, 0), (1, -1, 0)), ((1, 1j, 0), (1j, -1, 0)),
        ((1, 0, 1), (1, 0, -1)), ((1, 0, -1), (1, 0, 1)),
        ((1, 0, 1j), (1, 0, -1j)), ((5, 3, 4), (5, -3, -4)),
        ((5, 3, 4j), (5, -3, -4j)),
    ]
    imaginary_unit = next(x for x in range(1, MODULUS) if (x * x + 1) % MODULUS == 0)
    basis = {}
    for y, x in probes:
        vector = product_vector([(int(z.real), -int(z.imag)) for z in y], [(int(z.real), int(z.imag)) for z in x])
        # 3 times the refined witness has entries 2 and 1 on the two off-diagonal blocks.
        expectation = sum(a * a + b * b for k, (a, b) in enumerate(vector) if k not in (1, 3))
        expectation += 4 * gaussian_multiply(gaussian_conjugate(vector[0]), vector[8])[0]
        expectation += 2 * gaussian_multiply(gaussian_conjugate(vector[1]), vector[3])[0]
        assert expectation == 0
        insert_modular_row(basis, [a + imaginary_unit * b for a, b in vector])
    assert len(basis) == 9
    print("Sacchi refinement: nine Gaussian-integer zero-expectation product vectors span")


def main():
    cases = [
        ((28, 25, 22, 20, 18, 17, 17, 12, 5), (4, 2, 1)),
        ((13, 11, 5, 5, 5, 5, 5, 5, 5), (5, 4, 3)),
        ((2, 2, 2, 1, 1, 1, 1, 1, 1), (1, 1, 1)),
        ((3, 1, 1, 1, 1, 1, 1, 1, 1), (1, 1, 0)),
        ((1, 1, 1, 1, 1, 1, 1, 1, 0), (1, 0, 0)),
    ]
    for spectrum, s in cases:
        edges = check_contact(spectrum, s)
        print(f"s={s}: both Hildebrand LMIs, saturation, tied weights and {edges} pair allocations checked")
        if s[1]:
            trials = check_face_span(s)
            print(f"  exact rank-64 product-projector span certified after {trials} samples modulo {MODULUS}")

    for amplitudes in product(range(5), repeat=3):
        if any(amplitudes):
            check_ties(amplitudes)
    print("checked tied gradients on all 124 nonzero triples in {0,1,2,3,4}^3")

    control = (28, 25, 22, 20, 18, 18, 16, 12, 5)
    s0 = (4, 2, 1)
    s1 = (4, Fraction(199, 100), 1)
    labels = check_ties(s0)
    weights = list(zip(labels, control, strict=True))
    assert sum(weight * value(label, s0) for label, weight in weights) == 0
    negative_pairing = sum(weight * value(label, s1) for label, weight in weights)
    assert negative_pairing == Fraction(-191, 5000)
    assert any(principal_minors(hildebrand(control, second))[-1] < 0 for second in (False, True))
    print(f"split-tie control: pairing {negative_pairing} at s={s1} (before trace normalization)")
    check_sacchi()


if __name__ == "__main__":
    main()
