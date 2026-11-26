"""Exact checks for the orbit-neighborhood and rank-two noise arguments."""

from fractions import Fraction as Q
from itertools import combinations, product


def partial_transpose(matrix):
    return [
        [matrix[3 * i + l][3 * k + j] for k, l in product(range(3), repeat=2)]
        for i, j in product(range(3), repeat=2)
    ]


def projector(vector):
    norm_squared = sum(entry * entry for entry in vector)
    return [[Q(left * right, norm_squared) for right in vector] for left in vector]


def ball_slack(matrix):
    trace = sum(matrix[i][i] for i in range(9))
    squared_norm = sum(entry * entry for row in matrix for entry in row)
    return trace * trace - 8 * squared_norm


def check_curve():
    for denominator in range(1, 41):
        for numerator in range(denominator + 1):
            u = Q(numerator, denominator)
            a, b = 3 - u * u, 1 + u
            total = a + 2 * b + 6
            probe = (1, 1, u)
            hildebrand = ((2, 1 - a, 1 - b), (1 - a, 2, 1 - b), (1 - b, 1 - b, 2))
            assert a >= b >= 1
            assert all(sum(x * y for x, y in zip(row, probe)) == 0 for row in hildebrand)
            for i, j in combinations(range(3), 2):
                assert 4 - hildebrand[i][j] ** 2 >= 0
            assert 8 * (a * a + 2 * b * b + 6) - total * total == (1 - u) ** 2 * (
                7 * u * u + 18 * u + 15
            )
            assert a + b - 4 == u * (1 - u)
    print("Boundary curve: 860 rational parameter checks, including both endpoints")


def check_swap_contact():
    swap = [
        [int((i, j) == (l, k)) for k, l in product(range(3), repeat=2)]
        for i, j in product(range(3), repeat=2)
    ]
    omega = projector((1, 0, 0, 0, 1, 0, 0, 0, 1))
    assert partial_transpose(swap) == [[3 * entry for entry in row] for row in omega]
    rho = [[Q(3 * (i == j) - swap[i][j], 24) for j in range(9)] for i in range(9)]
    assert partial_transpose(rho) == [
        [(int(i == j) - omega[i][j]) / 8 for j in range(9)] for i in range(9)
    ]
    assert ball_slack(rho) == 0
    print("Antisymmetric contact: exact swap and partial-transpose identities")


def check_rank_two_shift():
    psi = projector((1, 0, 0, 0, 1, 0, 0, 0, 0))
    phi = projector((0, 0, 1, 0, 0, 0, 1, 0, 0))
    assert sum(psi[i][j] * phi[j][i] for i in range(9) for j in range(9)) == 0
    t = Q(16, 15)
    shift = (2 * t - 1) / 6
    original = [
        [int(i == j) + t * (psi[i][j] + phi[i][j]) for j in range(9)] for i in range(9)
    ]
    remainder = [row.copy() for row in original]
    for i in (0, 4):
        remainder[i][i] -= shift
    assert 0 < shift < 1
    assert ball_slack(original) == -Q(29, 75)
    assert ball_slack(remainder) == Q(28, 675)

    psi = projector((0, 1, 0, -1, 0, 0, 0, 0, 0))
    phi = projector((0, 0, 1, 0, 0, 0, -1, 0, 0))
    t = Q(3, 2)
    state = [[int(i == j) + t * (psi[i][j] + phi[i][j]) for j in range(9)] for i in range(9)]
    partial = partial_transpose(state)
    test = (3, 0, 0, 0, 2, 0, 0, 0, 2)
    assert sum(test[i] * partial[i][j] * test[j] for i in range(9) for j in range(9)) == -1
    print("Rank two: exact ball improvement at t=16/15 and NPT control at t=3/2")


if __name__ == "__main__":
    check_curve()
    check_swap_contact()
    check_rank_two_shift()
