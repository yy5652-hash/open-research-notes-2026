"""Exact rational certificates for selected two-qubit CSS examples."""

from fractions import Fraction as F
from itertools import combinations


def x_matrix(weights):
    """Convert weights in (00, 11, psi+, psi-) to computational coordinates."""
    a, d, plus, minus = weights
    b, c = (plus + minus) / 2, (plus - minus) / 2
    return [[a, 0, 0, 0], [0, b, c, 0], [0, c, b, 0], [0, 0, 0, d]]


def partial_transpose(matrix):
    return [
        [matrix[2 * (i // 2) + j % 2][2 * (j // 2) + i % 2] for j in range(4)]
        for i in range(4)
    ]


def determinant(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** j * entry * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
        for j, entry in enumerate(matrix[0])
    )


def psd_rank(matrix):
    rank = 0
    for size in range(1, len(matrix) + 1):
        minors = [
            determinant([[matrix[i][j] for j in indices] for i in indices])
            for indices in combinations(range(len(matrix)), size)
        ]
        assert min(minors) >= 0
        if max(minors) > 0:
            rank = size
    return rank


def check_certificate(rho, sigma, q_block, eta, ranks):
    """Check I-W=P+Q^Gamma, primal/dual PSD, and complementarity."""
    r = x_matrix(rho)
    s = x_matrix(sigma)
    p = x_matrix([F(0), F(0), F(0), eta])
    a, b, d = q_block
    q = [[a, 0, 0, b], [0, 0, 0, 0], [0, 0, 0, 0], [b, 0, 0, d]]
    ratios = []
    for a, b in zip(rho, sigma):
        if b == 0:
            assert a == 0
        ratios.append(a / b if b else F(0))
    w = x_matrix(ratios)
    rt, st, qt = map(partial_transpose, (r, s, q))
    assert sum(sigma) == sum(rho) == 1
    assert (psd_rank(r), psd_rank(s), psd_rank(st)) == ranks
    assert psd_rank(q) > 0 and eta >= 0
    assert determinant([[rt[i][j] for j in (0, 3)] for i in (0, 3)]) < 0
    for i in range(4):
        for j in range(4):
            assert (i == j) - w[i][j] == p[i][j] + qt[i][j]
            assert sum(st[i][k] * q[k][j] for k in range(4)) == 0
            assert sum(s[i][k] * p[k][j] for k in range(4)) == 0


def check_product_span(a, b):
    """Exact test of 11 membership in span(00, a tensor b)."""
    v = [x * y for x in a for y in b]
    # The minor on 00 and 11 gives rank two for each product span.
    assert v[3] != 0
    u, e = [1, 0, 0, 0], [0, 0, 0, 1]
    augmented = [[u[i], v[i], e[i]] for i in range(4)]
    contains_11 = all(
        determinant([augmented[i] for i in indices]) == 0
        for indices in combinations(range(4), 3)
    )
    assert contains_11 == (a[0] == b[0] == 0)


def main():
    # Rank-2 maximally correlated input on span(01, 10).
    rho = [F(0), F(0), F(3, 4), F(1, 4)]
    sigma = [F(0), F(0), F(1, 2), F(1, 2)]
    check_certificate(rho, sigma, (F(1), F(-1, 2), F(1)), F(0), (2, 2, 2))
    print("Maximally correlated ranks (rho, CSS, PT(CSS)) = (2, 2, 2), exact:", sigma)

    # Rank-3 Chen input. The proposed full-rank optimizer is rational.
    rho = [F(0), F(1, 4), F(1, 2), F(1, 4)]
    sigma = [F(1, 96), F(25, 96), F(5, 12), F(5, 16)]
    check_certificate(rho, sigma, (F(1), F(-1, 5), F(1, 25)), F(0), (3, 4, 3))
    print("Chen ranks (rho, CSS, PT(CSS)) = (3, 4, 3), exact:", sigma)

    # Rank-2 Horodecki input. Strict complementarity on psi- is useful.
    rho = [F(1, 2), F(0), F(1, 2), F(0)]
    sigma = [F(9, 16), F(1, 16), F(3, 8), F(0)]
    check_certificate(rho, sigma, (F(1, 9), F(-1, 3), F(1)), F(2, 3), (2, 3, 3))
    print("Horodecki ranks (rho, CSS, PT(CSS)) = (2, 3, 3), exact:", sigma)

    # Both, only one, and neither of the local overlaps equal to zero.
    for a in ([0, 1], [F(3, 5), F(4, 5)]):
        for b in ([0, 1], [F(5, 13), F(12, 13)]):
            check_product_span(a, b)
    print("Product-span rank check passed for all four overlap patterns.")


if __name__ == "__main__":
    main()
