"""Exact finite checks for the spin-flip and orthogonal-branch arguments."""

from fractions import Fraction
from itertools import accumulate, product
from math import comb


def layer_scale(n, j, weight):
    if weight > j:
        return 0
    return 2 ** (n - j) * comb(n - weight, j - weight)


def check_pauli_scalars():
    checks = 0
    for n in range(4, 10):
        # Both sides act diagonally on every Pauli string of the given weight.
        for w in range(n + 1):
            l0, l1, l2, l3, l4 = (layer_scale(n, j, w) for j in range(5))
            flipped = (-1) ** w * l4
            assert flipped == (
                comb(n, 4) * l0
                - comb(n - 1, 3) * l1
                + comb(n - 2, 2) * l2
                - (n - 3) * l3
                + l4
            )
            for x in (Fraction(1), Fraction(1, 2), Fraction(-1, 2)):
                c = x**3 / (n - 3)
                rewritten = (
                    (1 + c * comb(n, 4)) * l0
                    + (x - c * comb(n - 1, 3)) * l1
                    + (x**2 + c * comb(n - 2, 2)) * l2
                    + (x**4 + c) * l4
                    - c * flipped
                    + sum(x**j * layer_scale(n, j, w) for j in range(5, n + 1))
                )
                assert rewritten == (2 + x) ** (n - w) * x**w
                checks += 1
    return checks


def apply_integer_channel(matrix, n, d, m, q):
    """Apply (m id + q Tr(.) I) on each site in the computational basis."""
    size = d**n
    for place in range(n):
        stride = d**place
        digits = [(i // stride) % d for i in range(size)]
        bases = [i - digit * stride for i, digit in enumerate(digits)]
        matrix = [
            [
                m * matrix[i][j]
                + (
                    q * sum(
                        matrix[bases[i] + z * stride][bases[j] + z * stride]
                        for z in range(d)
                    )
                    if digits[i] == digits[j]
                    else 0
                )
                for j in range(size)
            ]
            for i in range(size)
        ]
    return matrix


def outer(vector):
    return [[a * b for b in vector] for a in vector]


def product_reference(n, d, m, q, mass):
    return [
        mass * (q + m) ** matches * q ** (n - matches)
        for matches in range(n + 1)
        for _ in range(comb(n, matches) * (d - 1) ** (n - matches))
    ]


def charpoly(matrix):
    """Faddeev–LeVerrier with exact integer divisibility at each step."""
    size = len(matrix)
    columns = list(zip(*matrix))
    iterate = [[int(i == j) for j in range(size)] for i in range(size)]
    coefficients = [1]
    for step in range(1, size + 1):
        iterate = [
            [sum(a * b for a, b in zip(row, col)) for col in columns]
            for row in iterate
        ]
        coeff, remainder = divmod(-sum(iterate[i][i] for i in range(size)), step)
        assert remainder == 0
        coefficients.append(coeff)
        for i in range(size):
            iterate[i][i] += coeff
    return coefficients


def spectral_grid(matrix):
    """Exact eigenvalue enclosures on a dyadic grid for real symmetric matrices."""
    size = len(matrix)
    grid = 1 << 30
    radius = max(sum(abs(entry) for entry in row) for row in matrix) + 1
    coefficients = charpoly(matrix)
    scaled = [a * grid**j for j, a in enumerate(coefficients)]

    def root_counts(point):
        # Horner shift: the resulting coefficients describe
        # grid**size * characteristic_polynomial((y + point) / grid).
        shifted = [scaled[0]]
        for value in scaled[1:]:
            shifted = [
                shifted[0],
                *[a + point * b for a, b in zip(shifted[1:], shifted)],
                point * shifted[-1] + value,
            ]
        signs = [a > 0 for a in shifted if a]
        above = sum(left != right for left, right in zip(signs, signs[1:]))
        multiplicity = next(j for j, value in enumerate(reversed(shifted)) if value)
        return above, multiplicity

    ceilings = []
    floors = []
    for k in range(1, size + 1):
        low, high = -radius * grid, ceilings[-1] if ceilings else radius * grid
        while high - low > 1:
            mid = (high + low) // 2
            if root_counts(mid)[0] >= k:
                low = mid
            else:
                high = mid
        ceilings.append(high)
        above, at = root_counts(high)
        floors.append(high if above < k <= above + at else high - 1)
    return grid, ceilings, floors


def check_prefixes(matrix, reference, ranks=None):
    grid, ceilings, floors = spectral_grid(matrix)
    size = len(matrix)
    if ranks is None:
        ranks = range(1, size)
    trace = sum(matrix[i][i] for i in range(size))
    expected = list(accumulate(sorted(reference, reverse=True)))
    assert trace == expected[-1]
    upper_prefix = 0
    for k, upper in enumerate(ceilings, 1):
        upper_prefix += upper
        if k in ranks:
            lower_tail = sum(floors[k:])
            upper_bound = min(upper_prefix, grid * trace - lower_tail)
            assert upper_bound <= grid * expected[k - 1], (size, k)
    return len(ranks)


def dense_vector(size, shift):
    return [((i * i + (7 + shift) * i + 3 + shift) % 37) - 18 for i in range(size)]


def spin_flip_real(matrix):
    size = len(matrix)
    signs = [(-1) ** i.bit_count() for i in range(size)]
    return [
        [signs[i] * signs[j] * matrix[size - i - 1][size - j - 1] for j in range(size)]
        for i in range(size)
    ]


def check_four_qubits():
    vectors = [dense_vector(16, seed) for seed in (0, 1, 2)]
    vectors.append([53, *dense_vector(16, 5)[1:]])
    pure = [outer(v) for v in vectors]
    mixed = [[2 * a + b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(*pure[:2])]
    checks = 0
    for source in [*pure, mixed]:
        mass = sum(source[i][i] for i in range(16))
        for m, q in ((1, 1), (1, 2), (1, 5), (-1, 2), (-1, 3), (-1, 7)):
            output = apply_integer_channel(source, 4, 2, m, q)
            if m < 0:
                assert output == apply_integer_channel(spin_flip_real(source), 4, 2, -m, q + m)
            checks += check_prefixes(output, product_reference(4, 2, m, q, mass))
    return checks


def check_larger_block(n, interval_rank, full_range_rank):
    v = dense_vector(2**n, 4)
    mass = sum(a * a for a in v)
    samples = [
        (1, 2, (interval_rank, full_range_rank)),
        (-1, 3, (interval_rank, full_range_rank)),
        (2, 1, (full_range_rank,)),
        (-1, 2, (full_range_rank,)),
    ]
    return sum(
        check_prefixes(
            apply_integer_channel(outer(v), n, 2, m, q),
            product_reference(n, 2, m, q, mass),
            ranks,
        )
        for m, q, ranks in samples
    )


def check_orthogonal_branches():
    spectral_checks = 0
    for d in (2, 3, 4, 5):
        # A dense bipartite vector tests the channel independently of the
        # proof's Schmidt-basis block decomposition.
        v = dense_vector(d * d, d)
        mass = sum(a * a for a in v)
        for m, q in ((1, 1), (-1, d), (-1, d + 1)):
            matrix = apply_integer_channel(outer(v), 2, d, m, q)
            spectral_checks += check_prefixes(matrix, product_reference(2, d, m, q, mass))

    block_checks = 0
    for n, d in ((3, 3), (4, 2), (4, 3), (5, 2), (3, 4)):
        strings = list(product(range(d), repeat=n))
        words = [strings.index((a,) * n) for a in range(d)]
        amplitudes = list(range(1, d + 1))
        v = [0] * d**n
        for index, amplitude in zip(words, amplitudes):
            v[index] = amplitude
        mass = sum(a * a for a in amplitudes)
        for m, q in ((1, 1), (-1, d), (-1, d + 1)):
            matrix = apply_integer_channel(outer(v), n, d, m, q)
            c = (q + m) ** n - q**n
            h = m**n
            word_set = set(words)
            for i, word in enumerate(words):
                for j, other in enumerate(words):
                    assert matrix[word][other] == (
                        mass * q**n + c * amplitudes[i] ** 2
                        if i == j
                        else h * amplitudes[i] * amplitudes[j]
                    )
                assert all(matrix[word][j] == 0 for j in range(d**n) if j not in word_set)
            for i, string in enumerate(strings):
                if i in word_set:
                    continue
                assert all(matrix[i][j] == 0 for j in range(d**n) if i != j)
                assert matrix[i][i] == sum(
                    amplitude**2 * (q + m) ** string.count(a) * q ** (n - string.count(a))
                    for a, amplitude in enumerate(amplitudes)
                )
            sign = 1 if c > 0 else -1
            assert sign * (c - h) >= 0 and sign * (c + (d - 1) * h) >= 0
            block_checks += 1
    return spectral_checks, block_checks


if __name__ == "__main__":
    print("Pauli-weight polynomial checks:", check_pauli_scalars())
    print("Four-qubit exact non-full prefixes:", check_four_qubits())
    print("Five-qubit exact non-full prefixes:", check_larger_block(5, 6, 16))
    print("Six-qubit exact non-full prefixes:", check_larger_block(6, 22, 42))
    spectra, blocks = check_orthogonal_branches()
    print("Two-use exact non-full prefixes:", spectra)
    print("Orthogonal-branch exact matrix checks:", blocks)
