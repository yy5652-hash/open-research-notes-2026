"""Verify the real interferometer and the port Gram convention in exact arithmetic."""

from itertools import combinations_with_replacement, permutations
from math import factorial, prod

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, simplify, sqrt, zeros


PATTERNS = tuple(combinations_with_replacement(range(5), 3))
BELL_INPUTS = ((0, 2, 1, 3, 1), (0, 2, 1, 3, -1),
               (0, 3, 1, 2, 1), (0, 3, 1, 2, -1))
BELL_MATRICES = (eye(2), diag(1, -1), Matrix([[0, 1], [1, 0]]),
                 Matrix([[0, 1], [-1, 0]]))


def permanent_amplitude(unitary, inputs, outputs):
    return sum(prod(unitary[row, port] for row, port in zip(inputs, ordering))
               for ordering in permutations(outputs))


def bell_amplitudes(unitary, outputs):
    multiplicity = prod(factorial(outputs.count(port)) for port in set(outputs))
    return Matrix([simplify((permanent_amplitude(unitary, (i, j, 4), outputs)
                             + sign * permanent_amplitude(unitary, (k, l, 4), outputs))
                            / sqrt(2 * multiplicity))
                   for i, j, k, l, sign in BELL_INPUTS])


def verify(unitary):
    assert (unitary * unitary.H).applyfunc(simplify) == eye(5)
    grams = [zeros(4) for _ in range(5)]
    conclusive_grams = [zeros(4) for _ in range(5)]
    conditional = [0] * 4
    total_gram = zeros(4)
    determinant_weight = 0

    for outputs in PATTERNS:
        amplitudes = bell_amplitudes(unitary, outputs)
        gram = amplitudes.conjugate() * amplitudes.T
        total_gram += gram
        active = [label for label, amplitude in enumerate(amplitudes) if amplitude != 0]
        conclusive = len(active) == 1
        if conclusive:
            label = active[0]
            conditional[label] += gram[label, label]

        matrix = sum((amplitude * bell for amplitude, bell in
                      zip(amplitudes, BELL_MATRICES)), zeros(2)) / sqrt(2)
        weight = abs(simplify(matrix.det()))
        determinant_weight += weight
        if conclusive:
            assert simplify(2 * weight - gram[label, label]) == 0

        for port in set(outputs):
            count = outputs.count(port)
            grams[port] += count * gram
            if conclusive:
                conclusive_grams[port] += count * gram

    assert total_gram.applyfunc(simplify) == eye(4)
    bell_basis = Matrix.hstack(*(Matrix(list(bell)) / sqrt(2) for bell in BELL_MATRICES))
    for port, gram in enumerate(grams):
        a = unitary[:2, port]
        b = unitary[2:4, port]
        s = abs(unitary[4, port]) ** 2
        x = simplify((a.H * a)[0])
        y = simplify((b.H * b)[0])
        number_operator = (s * eye(4) + kronecker_product(a.conjugate() * a.T, eye(2))
                           + kronecker_product(eye(2), b.conjugate() * b.T))
        assert (gram - bell_basis.H * number_operator * bell_basis).applyfunc(simplify) == zeros(4)
        assert simplify(conclusive_grams[port].trace()) <= 4 * s + 2 * min(x, y)

    conditional = tuple(map(simplify, conditional))
    assert simplify(sum(gram.trace() for gram in conclusive_grams)) == 3 * sum(conditional)
    return conditional, simplify(determinant_weight)


def main():
    v = Matrix([[sqrt(Rational(2, 3)), -1 / sqrt(6), -1 / sqrt(6)],
                [0, 1 / sqrt(2), -1 / sqrt(2)]])
    unitary = (v.row_join(eye(2)).col_join(v.row_join(-eye(2))) / sqrt(2)).col_join(
        Matrix([[1, 1, 1, 0, 0]]) / sqrt(3))
    conditional, determinant_weight = verify(unitary)
    assert conditional == (Rational(1, 6), 0, Rational(13, 18), 1)
    success = sum(conditional) / 4
    assert success == Rational(17, 36)
    assert determinant_weight == Rational(7, 6)
    print(f"Conditional successes {conditional}. Average {success}. All-pattern determinant weight {determinant_weight}.")

    verify(diag(1, I, 1, 1, 1) * unitary)
    print("Port Gram identities and inequalities verified on real and complex inputs.")


if __name__ == "__main__":
    main()
