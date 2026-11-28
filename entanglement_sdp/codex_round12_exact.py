"""Exact interval margins and an independent matrix-unit check at its endpoint."""

from sympy import I, Matrix, Rational as Q, diag, eye, kronecker_product as kron, zeros


PAULI = (eye(2), Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
BELL = [Matrix(v) for v in ((1, 0, 0, 1), (0, 1, 1, 0), (0, 1, -1, 0), (1, 0, 0, -1))]
GRID = [(i, j) for i in range(4) for j in range(4)]
OFF = [4 * i + j for i, j in GRID if i != j]
ON = [4 * i + i for i in range(4)]


def pt(matrix, mask):
    def swap(i, j):
        return (i & ~mask) | (j & mask)

    return Matrix(matrix.rows, matrix.cols, lambda i, j: matrix[swap(i, j), swap(j, i)])


def channel(weights, matrix):
    return sum((p * sigma * matrix * sigma for p, sigma in zip(weights, PAULI)), zeros(2)).expand()


def choi(apply):
    units = [eye(2)[:, i] * eye(2)[j, :] for i in range(2) for j in range(2)]
    return (sum((kron(unit, apply(unit)) for unit in units), zeros(4)) / 2).expand()


def crossed(left, right):
    def reorder(i):
        return (i & 9) | ((i & 2) << 1) | ((i & 4) >> 1)

    matrix = kron(left, right)
    return Matrix(16, 16, lambda i, j: matrix[reorder(i), reorder(j)])


def positive_definite(matrix):
    assert matrix == matrix.H
    while matrix.rows:
        pivot = matrix[0, 0]
        assert pivot > 0
        matrix = (matrix[1:, 1:] - matrix[1:, 0] * matrix[0, 1:] / pivot).expand()


def boundary_coefficients():
    projectors = [v * v.T / 2 for v in BELL]
    H = Matrix(4, 4, lambda i, j: (BELL[i].T * pt(projectors[j], 1) * BELL[i])[0] / 2)
    assert H * H == eye(4)
    assert all(pt(projectors[j], 1) == sum((H[i, j] * projectors[i] for i in range(4)), zeros(4))
               for j in range(4))
    p0 = Matrix([6, 3, 2, 1]) / 12
    q1 = Matrix([-9, 5, 3, 1]) / 4
    h = Matrix([-1, 1, 1, 1]) / 2
    ones = Matrix([1] * 4)
    w = (p0 * h.T, -Q(2, 3) * ones * h.T - p0 * q1.T, Q(2, 3) * ones * q1.T)
    # This is the alternate certificate from the Round 11 referee.
    v1 = Matrix([[0, 4, -1230, 4], [4, 0, -1321, 36], [70, 4, 0, 154], [4, 4, -1121, 0]]) / 600
    v2 = zeros(4)
    v2[3, :] = Matrix([[-Q(8, 3), -2, Q(4, 3), 0]])
    v = (H * w[0] * H, v1, v2)
    u = [w_i - H * v_i * H for w_i, v_i in zip(w, v)]
    assert u[0] == zeros(4)
    assert all(A[i] == 0 for i in ON for A in (*u, *v))
    assert min(u[1][i] for i in OFF) >= Q(1, 150)
    assert min(v[1][i] for i in OFF if v[0][i] == 0) >= Q(1, 150)
    assert all(v[0][i] >= Q(1, 4) and abs(v[1][i]) < 3 for i in OFF if v[0][i] != 0)
    assert max(abs(A[i]) for A in (u[2], v[2]) for i in OFF) <= 3
    return v


def main():
    v = boundary_coefficients()
    t = Q(1, 1000)
    eps = t**2 / 10**8
    c = 1 - 8 * t / 3
    delta = t / 300
    g_floor = Q(29, 100) / (Q(22, 3) * 2)
    z_floor = (Q(9, 4) - Q(3080, 87 * 16)) * g_floor
    assert g_floor == Q(87, 4400) and z_floor == Q(13, 17600) > Q(1, 1400)
    assert Q(1, 150) - 3 * t > Q(1, 300)
    assert Q(1, 4) - 3 * t - 3 * t**2 > delta
    assert t + Q(1, 2) + 9 <= 11
    assert Q(11 + 121 * 1400, 10**8) < Q(1, 300)
    assert (2 + Q(1, 2)) / (4 * (1 + Q(1, 2))**2) == Q(5, 18)

    p = tuple((x / 12 - 2 * t / 3) / c for x in map(Q, (6, 3, 2, 1)))
    q = (1 - 9 * t / 4, 5 * t / 4, 3 * t / 4, t / 4)
    P = lambda x: channel(p, x)
    T = lambda x: channel(q, x)
    F = PAULI[0] + sum(((1 - t) * k * sigma / 3 for k, sigma in zip((2, 2, 1), PAULI[1:])), zeros(2))
    D = T(F)
    E = P(D)
    reset_core = lambda x: (D * x).trace() * F.inv() / 2
    B_eps_core = lambda x: (1 + eps) * T(x) - eps * reset_core(x)
    positive_definite(choi(P))
    positive_definite(choi(B_eps_core))
    for i in range(2):
        for j in range(2):
            unit = eye(2)[:, i] * eye(2)[j, :]
            assert (D * P(unit)).trace().expand() == (E * unit).trace()
            assert (F * B_eps_core(unit)).trace().expand() == (D * unit).trace()
    serial_core = pt(choi(lambda x: T(P(x))), 1)
    bell_basis = Matrix.hstack(*BELL)
    serial_diagonal = (bell_basis.T * serial_core * bell_basis / 2).expand()
    assert serial_diagonal == diag(*serial_diagonal.diagonal())
    assert serial_diagonal[2, 2] == 0 and all(serial_diagonal[i, i] > 0 for i in (0, 1, 3))

    W = pt(crossed(choi(P), choi(T)), 1)
    W_reset = pt(crossed(choi(P), choi(reset_core)), 1)
    G = kron(E.T, D.T, D.inv(), F.inv().T).expand()
    v_t = (v[0] + t * v[1] + t**2 * v[2]) / c
    v0 = zeros(16)
    for i, j in GRID:
        v0 += v_t[i, j] * crossed(BELL[i] * BELL[i].T, BELL[j ^ 2] * BELL[j ^ 2].T) / 4
    u0 = (W - pt(v0, 3)).expand()
    h = [kron(BELL[i], BELL[j ^ 2]) / 2 for i, j in GRID]
    H_basis = Matrix.hstack(*h)
    Z = (W - W_reset + Q(9, 4) * t * G).expand()
    for i in ON:
        assert u0 * h[i] == zeros(16, 1) and v0 * h[i] == zeros(16, 1)
        assert (h[i].H * Z * h[i])[0].expand() >= 1 / (1400 * t)
    v1 = zeros(16)
    for i, j in GRID:
        if i != j:
            z = (h[4 * i + i].H * Z * h[4 * j + j])[0].expand()
            v1 += z * h[4 * i + j] * h[4 * j + i].H
    V = (v0 + eps * v1).expand()
    U = (u0 + eps * (Z - pt(v1, 3))).expand()
    assert (U + pt(V, 3) - W - eps * Z).expand() == zeros(16)
    assert all(V * h[i] == zeros(16, 1) for i in ON)
    positive_definite((H_basis[:, OFF].H * V * H_basis[:, OFF]).expand())
    positive_definite(U)
    assert -eps / 4 == -Q(1, 4 * 10**14)
    assert -Q(9, 4) * t * eps == -Q(9, 4 * 10**17)
    print("Exact interval margins and Gaussian-rational endpoint dual passed.")
    print("t=1/1000, epsilon=1e-14: ell=-1/(4*10^14), r>-9/(4*10^17).")


if __name__ == "__main__":
    main()
