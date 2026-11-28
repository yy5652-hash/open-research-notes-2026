"""Exact algebra and independent Fock-space checks for CODEX_ROUND.md."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial, prod

from sympy import I, Matrix, Rational, Symbol, diag, diff, expand, eye, ones, simplify, sqrt


def check_spectral_identities():
    u = Matrix([Symbol(f"u{i}", positive=True) for i in range(4)])
    g = eye(4) - u * u.T
    s = Matrix.zeros(4)
    for k, l in combinations(range(4), 2):
        i, j = sorted(set(range(4)) - {k, l})
        s[k, l] = s[l, k] = u[i] * u[j]

    p0 = prod(u)
    q = u.applyfunc(lambda value: value**-2)
    scale = diag(*u)
    reduced = -diag(*q) + ones(4, 1) * (q - 3 * ones(4, 1)).T
    assert (scale * s * g * scale.inv() - p0 * reduced).applyfunc(expand).is_zero_matrix
    assert expand((s * g).trace() + 12 * p0) == 0
    assert expand(s.det() + 3 * p0**2) == 0
    assert expand(g.det() - (1 - (u.T * u)[0])) == 0

    last = Symbol("q")
    z = Symbol("z")
    triplet = reduced.subs({u[0]: 1 / sqrt(6), u[1]: 1 / sqrt(6),
                           u[2]: 1 / sqrt(6), u[3]: 1 / sqrt(last)})
    expected = (z + 6)**2 * (z**2 - 9 * (last - 2))
    assert expand(triplet.charpoly(z).as_expr() - expected) == 0
    print("Exact: rank-one similarity, trace, determinant, triplet spectrum")


def assert_herald_amplitudes(isometry, expected):
    photon_count = isometry.cols
    perm_indices = tuple(permutations(range(photon_count)))
    herald_rows = (4,) * (photon_count - 2)
    probability = 0
    for pair in combinations_with_replacement(range(4), 2):
        rows = pair + herald_rows
        permanent = sum(
            prod(isometry[row, col] for row, col in zip(rows, ordering))
            for ordering in perm_indices
        )
        amplitude = simplify(
            permanent / sqrt(prod(factorial(n) for n in Counter(rows).values()))
        )
        assert simplify(amplitude - expected.get(pair, 0)) == 0, (pair, amplitude)
        probability += amplitude * amplitude.conjugate()
    return simplify(probability)


def check_entangled_witness():
    # Let h >= 0, g >= 0 with g**2 = 1 - 2*h**2; t = h**2.
    h = Symbol("h", positive=True)
    g = Symbol("g", positive=True)
    e = Matrix([[1, 1, 1, 0]]) / sqrt(3)
    f = Matrix([[0, 0, 0, 1]])
    v = Matrix([[1, -1, 0, 0]]) / sqrt(2)
    w = Matrix([[1, 1, -2, 0]]) / sqrt(6)
    isometry = Matrix.vstack(
        e / sqrt(2) - h * f,
        (v + I * w) / sqrt(2),
        g * f,
        (-v + I * w) / sqrt(2),
        e / sqrt(2) + h * f,
    )
    gram = (isometry.H * isometry - eye(4)).subs(g**2, 1 - 2 * h**2)
    assert gram.applyfunc(simplify).is_zero_matrix
    unused_column = Matrix([g / sqrt(2), 0, sqrt(2) * h, 0, -g / sqrt(2)])
    unitary = isometry.row_join(unused_column)
    assert (unitary.H * unitary - eye(5)).subs(g**2, 1 - 2 * h**2).applyfunc(simplify).is_zero_matrix
    amplitudes = {(0, 2): g / sqrt(12), (1, 3): h / sqrt(3)}
    p = assert_herald_amplitudes(isometry, amplitudes).subs(g**2, 1 - 2 * h**2)
    assert simplify(p - (1 + 2 * h**2) / 12) == 0
    print("Exact: parametric isometry and all ten entangled herald amplitudes")

    # Schmidt-weight fractions and probabilities of both branches.
    s = Symbol("s", positive=True)
    t = Symbol("t", positive=True)
    p = (1 + 2 * t) / 12
    for weight, branch, expected in [
        (t / 3, s / (2 * (2 - s)), 1 / (6 * (2 - s))),
        ((1 - 2 * t) / 12, (1 - s) / (2 * (1 + s)), 1 / (6 * (1 + s))),
    ]:
        assert simplify((weight / p).subs(t, branch) - s) == 0
        assert simplify(p.subs(t, branch) - expected) == 0
    print("Exact: both success branches as functions of the smaller Schmidt weight")


def check_product_witness():
    half = 1 / sqrt(2)
    isometry = Matrix([
        [1, 0, 0, 0],
        [0, 0, half, -half],
        [0, 1, 0, 0],
        [0, 0, 0, 0],
        [0, 0, half, half],
    ])
    assert (isometry.H * isometry - eye(4)).applyfunc(simplify).is_zero_matrix
    assert assert_herald_amplitudes(isometry, {(0, 2): half}) == Rational(1, 2)
    print("Exact: product witness p = 1/2, all ten herald amplitudes")


def check_product_marginal():
    n = Symbol("n", nonnegative=True)
    x = Symbol("x")
    # At uniform support m the binomial-moment generating function is
    # E[x**N] = sum_k k! * e_k * (x - 1)**k.
    expected = [
        0,
        n**2 / 2,
        Rational(2, 3) * n**2 * (1 - n),
        3 * n**2 / 4 - 9 * n**3 / 8 + 9 * n**4 / 16,
    ]
    for m, polynomial in enumerate(expected, start=1):
        weights = [n / m] * m
        generating = sum(
            factorial(k) * sum(map(prod, combinations(weights, k))) * (x - 1)**k
            for k in range(m + 1)
        )
        assert expand(expand(generating).coeff(x, 2) - polynomial) == 0
    assert expand(Rational(8, 81) - expected[2]
                  - Rational(2, 81) * (3 * n - 2)**2 * (3 * n + 1)) == 0
    assert expand(diff(expected[3], n)
                  - n / 16 * (36 * (n - Rational(3, 4))**2 + Rational(15, 4))) == 0
    assert expected[3].subs(n, 1) == Rational(3, 16)
    print("Exact: product marginal polynomials and their one-variable bounds")


def check_five_photon_compression():
    u = Matrix([Symbol(f"u{i}", positive=True) for i in range(5)])
    scale = diag(*u)
    p0 = prod(u)
    s = p0 * scale.inv() * (ones(5, 5) - eye(5)) * scale.inv()
    projection = eye(5) - u * u.T
    pencil = (ones(5, 1) - 4 * u.applyfunc(lambda value: value**2)) * ones(1, 5) - eye(5)
    assert (scale * projection * s * scale - p0 * pencil).applyfunc(expand).is_zero_matrix
    assert expand((projection * s).trace() + 20 * p0) == 0
    print("Exact: five-photon compression identity and trace")


def check_five_photon_witnesses():
    e = Matrix([[1, 1, 1, 1, 0]]) / 2
    f = Matrix([[0, 0, 0, 0, 1]])
    v = Matrix([[1, -1, 0, 0, 0]]) / sqrt(2)
    w = Matrix([[0, 0, 1, -1, 0]]) / sqrt(2)
    z = Matrix([[1, 1, -1, -1, 0]]) / 2
    for r, t, phase, probability in [
        (Rational(1, 5), Rational(1, 5), I, Rational(12, 125)),
        (Rational(1, 10), Rational(3, 5), 1, Rational(9, 125)),
    ]:
        u = 2 * sqrt(r) * e + sqrt(t) * f
        d = sqrt(t) * e - 2 * sqrt(r) * f
        unitary = Matrix.vstack(
            (d + phase * z) / sqrt(2),
            (v + I * w) / sqrt(2),
            phase**2 * (d - phase * z) / sqrt(2),
            (-v + I * w) / sqrt(2),
            u,
        )
        assert (unitary.H * unitary - eye(5)).applyfunc(simplify).is_zero_matrix
        amplitude = sqrt(probability / 2)
        assert assert_herald_amplitudes(unitary, {(0, 2): amplitude, (1, 3): amplitude}) == probability
    print("Exact: five-photon unitaries and all ten amplitudes at 12/125 and 9/125")


if __name__ == "__main__":
    check_spectral_identities()
    check_entangled_witness()
    check_product_marginal()
    check_product_witness()
    check_five_photon_compression()
    check_five_photon_witnesses()
