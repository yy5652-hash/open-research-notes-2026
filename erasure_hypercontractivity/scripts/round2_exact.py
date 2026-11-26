"""Exact small-system checks for the power transfer and local boundary proof."""

from fractions import Fraction
from random import Random


N = 3
D = 1 << N
MASKS = range(D)
I = tuple(tuple(int(a == b) for b in MASKS) for a in MASKS)
ZERO = tuple(tuple(0 for _ in MASKS) for _ in MASKS)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(u, v)) for u, v in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def multiply(a, b):
    columns = tuple(zip(*b))
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in columns) for row in a)


def trace(a):
    return Fraction(sum(a[j][j] for j in MASKS), D)


def moment(a, exponent):
    power = a
    for _ in range(exponent - 1):
        power = multiply(power, a)
    return trace(power)


def erase(a, retained):
    discarded = (D - 1) ^ retained
    erased_bits = [j for j in MASKS if j & retained == 0]
    return tuple(
        tuple(
            Fraction(sum(a[x & retained | j][y & retained | j] for j in erased_bits), len(erased_bits))
            if (x ^ y) & discarded == 0 else 0
            for y in MASKS
        )
        for x in MASKS
    )


def weight(retained, r):
    count = retained.bit_count()
    return r**count * (1 - r)**(N - count)


def pauli(word):
    flips = sum(1 << j for j, letter in enumerate(word) if letter == "X")
    signs = sum(1 << j for j, letter in enumerate(word) if letter == "Z")
    return tuple(
        tuple((-1)**((y & signs).bit_count()) if x == (y ^ flips) else 0 for y in MASKS)
        for x in MASKS
    )


def sum_matrices(matrices):
    total = ZERO
    for a in matrices:
        total = add(total, a)
    return total


def jet_moment(coeffs, exponent, order):
    power = {0: I}
    for _ in range(exponent):
        updated = {}
        for j, a in power.items():
            for k, b in coeffs.items():
                if j + k <= order:
                    updated[j + k] = add(updated.get(j + k, ZERO), multiply(a, b))
        power = updated
    return [trace(power.get(j, ZERO)) for j in range(order + 1)]


def scalar_power_jet(coeffs, exponent, order):
    assert coeffs[0] == 1
    result = [1] + [0] * order
    term = result.copy()
    binomial = Fraction(1)
    for k in range(1, order + 1):
        term = [sum(term[j - i] * coeffs[i] for i in range(1, j + 1)) for j in range(order + 1)]
        binomial *= (exponent - k + 1) / k
        result = [x + binomial * y for x, y in zip(result, term)]
    return result


def boundary_check(q, order, bit_coefficient):
    r = Fraction(2, q - 1)
    a, b, c = scale(2, pauli("XII")), scale(-1, pauli("IZI")), add(pauli("IIX"), scale(2, pauli("IIZ")))
    w2 = add(scale(3, pauli("ZXI")), scale(-1, pauli("IXZ")))
    w3 = add(pauli("XZZ"), scale(-2, pauli("ZXX")))
    coeffs = {
        0: I,
        1: sum_matrices((a, b, c)),
        2: sum_matrices((multiply(a, b), multiply(a, c), multiply(b, c))),
        3: multiply(multiply(a, b), c),
    }
    assert multiply(coeffs[1], w2) != multiply(w2, coeffs[1])
    coeffs[order // 2] = add(coeffs[order // 2], add(w2, w3))
    rhs = scalar_power_jet(jet_moment(coeffs, 3, order), Fraction(q, 3), order)
    lhs = [Fraction(0)] * (order + 1)
    for retained in MASKS:
        conditional = {j: erase(m, retained) for j, m in coeffs.items()}
        lhs = [x + weight(retained, r) * y for x, y in zip(lhs, jet_moment(conditional, q, order))]
    gap = [u - v for u, v in zip(rhs, lhs)]

    expected = bit_coefficient * sum(moment(m, 2)**(order // 2) for m in (a, b, c))
    expected += q * ((1 - r) * moment(w2, 2) + (1 - r**2) * moment(w3, 2))
    assert gap == [0] * order + [expected]
    print(f"q={q}, r={r}: first nonzero gap coefficient t^{order} = {expected}")


def gram(rng):
    factor = tuple(tuple(rng.randrange(-2, 3) for _ in MASKS) for _ in MASKS)
    return multiply(factor, tuple(zip(*factor)))


def global_checks():
    rng = Random(83016)
    for _ in range(16):
        x = gram(rng)
        for q, r in ((6, Fraction(1, 3)), (6, Fraction(2, 5)), (8, Fraction(2, 7))):
            lhs = sum(weight(m, r) * moment(erase(x, m), q) for m in MASKS)
            assert lhs**3 <= moment(x, 3)**q

        r = Fraction(3, 5)
        terms = [(weight(m, r), erase(gram(rng), m)) for m in MASKS]
        adjoint = sum_matrices(scale(w, y) for w, y in terms)
        flag_moment = sum(w * moment(y, 3) for w, y in terms)
        assert moment(adjoint, 4)**3 <= flag_moment**4
    print("3 qubits: 48 exact forward and 16 exact adjoint inequalities passed")


if __name__ == "__main__":
    boundary_check(q=6, order=4, bit_coefficient=3)
    boundary_check(q=8, order=6, bit_coefficient=Fraction(16, 3))
    global_checks()
