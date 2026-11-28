"""Exact rational spot checks for CODEX_ROUND1 (Python standard library)."""

from fractions import Fraction as Q
from itertools import permutations, product


def determinant(matrix):
    total = 0
    for perm in permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4))
        term = (-1) ** inversions
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


def covariance(xplus, xminus, pplus, pminus):
    # Twice the physical covariance, in x_A, p_A, x_B, p_B order.
    x, cx = (xplus + xminus) / 2, (xplus - xminus) / 2
    p, cp = (pplus + pminus) / 2, (pplus - pminus) / 2
    return [[x, 0, cx, 0], [0, p, 0, cp], [cx, 0, x, 0], [0, cp, 0, p]]


def transform(matrix, left, right):
    local = [list(row) + [0, 0] for row in left] + [[0, 0] + list(row) for row in right]
    return [[sum(local[i][k] * matrix[k][l] * local[j][l]
                 for k in range(4) for l in range(4))
             for j in range(4)] for i in range(4)]


def check(a, b, sign):
    # a=exp(2r) and b=exp(2r'); choose a rational transmissivity giving this pair.
    t = (b*b - 1) / (a - 1 + b*b * (1 - 1/a))
    q = 1 - t
    target_x = [a**sign, a**(-sign)]
    target = covariance(*target_x, *(1/v for v in target_x))
    measured = [q*v + t for v in target_x]
    rho = sign * (measured[0] - measured[1]) / sum(measured)
    assert rho == (a*a - b*b) / (a*a + b*b)
    # Condition each joint x Gaussian by a Schur complement. Retained p
    # is uncorrelated with measured x, so its covariance needs no update.
    x = [t*v + q - t*q*(v - 1)**2/m for v, m in zip(target_x, measured)]
    p = [t/v + q for v in target_x]
    assert all(u*v == 1 for u, v in zip(x, p))
    scale_squared = (q + t*a) / b
    x = [u * scale_squared for u in x]
    p = [v / scale_squared for v in p]
    assert x == [b**sign, b**(-sign)] and p == x[::-1]
    corrected = covariance(*x, *p)
    optimum = 4*a*b / (a + b)**2
    cosine = 2*a*b / (a*a + b*b)
    assert rho*rho + cosine*cosine == 1 and optimum == 2*cosine/(1 + cosine)
    gates = [((1, 0), (0, 1)), ((0, -1), (1, 0)), ((2, 1), (1, 1)),
             ((Q(2, 3), 0), (Q(-3, 2), Q(3, 2)))]
    for left, right in product(gates, repeat=2):
        trial = transform(corrected, left, right)
        cov_sum = [[u + v for u, v in zip(row, other)] for row, other in zip(target, trial)]
        fidelity_squared = Q(16) / determinant(cov_sum)
        assert fidelity_squared <= optimum**2
        if left == right == gates[0]:
            assert fidelity_squared == optimum**2
    return len(gates)**2


if __name__ == "__main__":
    cases = comparisons = 0
    for a, fraction, sign in product(map(Q, ["5/4", "2", "9"]), map(Q, ["0", "1/7", "1/2", "1"]), [-1, 1]):
        comparisons += check(a, 1 + fraction*(a - 1), sign)
        cases += 1
    print(f"PASS: {cases} signed conditional covariances, {comparisons} exact fidelity comparisons.")
