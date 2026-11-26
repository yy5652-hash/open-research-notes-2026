"""Independent high-precision cycle check and numerical interior identity checks."""

from decimal import Decimal, localcontext

import numpy as np


def solve_decimal(matrix, rhs):
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    size = len(rows)
    for k in range(size):
        rows[k] = [entry / rows[k][k] for entry in rows[k]]
        for i in range(size):
            if i != k:
                scale = rows[i][k]
                rows[i] = [a - scale*b for a, b in zip(rows[i], rows[k])]
    return [row[-1] for row in rows]


def cycle_high_precision():
    with localcontext() as ctx:
        ctx.prec = 90
        zero, one = Decimal(0), Decimal(1)
        d = tuple(map(Decimal, (4, 5, 6)))

        def margins(mu):
            rows = [[zero]*3 for _ in d]
            rhs = []
            for i in range(3):
                j = (i + 1) % 3
                rows[i][i], rows[i][j] = d[i] + mu, d[j] - mu
                rhs.append(2*d[j]*(d[j] - mu))
            p = solve_decimal(rows, rhs)
            return p, [2*di - pi for di, pi in zip(d, p)]

        lo, hi = Decimal("-.1"), Decimal("-.09")
        for _ in range(255):
            mu = (lo + hi)/2
            p, q = margins(mu)
            if sum(p) > sum(q):
                lo = mu
            else:
                hi = mu
        assert abs(sum(p) - sum(q)) < Decimal("1e-77")
        imbalance = [p[i] - q[(i + 1) % 3] for i in range(3)]
        assert imbalance[0] > 0 and imbalance[1] > 0 and imbalance[2] < 0
        g, _, h = imbalance
        c, s = (-h/(g - h)).sqrt(), (g/(g - h)).sqrt()
        half = one/Decimal(2).sqrt()
        rotation = [[c, -s*half, -s*half],
                    [zero, half, -half],
                    [s, c*half, c*half]]
        x = [[p[i].sqrt()*rotation[i][j] for j in range(3)] for i in range(3)]
        y = [[q[i].sqrt()*rotation[(i - 1) % 3][j] for j in range(3)]
             for i in range(3)]
        for k in range(3):
            assert abs(sum(row[k]**2 for row in x) -
                       sum(row[k]**2 for row in y)) < Decimal("1e-76")
        for i in range(3):
            for j in range(3):
                tij = sum(x[i][k]*y[j][k] for k in range(3))
                dij = sum(x[i][k]*x[j][k] + y[i][k]*y[j][k]
                          for k in range(3))/2
                expected = (p[i]*q[j]).sqrt() if (i + 1) % 3 == j else zero
                assert abs(tij - expected) < Decimal("1e-76")
                assert abs(dij - (d[i] if i == j else zero)) < Decimal("1e-76")
        weighted_cost = sum(
            ((d[i] + mu)*p[i]*(d[(i + 1) % 3] - mu)*q[(i + 1) % 3]).sqrt()
            for i in range(3)
        )
        assert abs(weighted_cost - 77) < Decimal("1e-76")
        print("Independent 76-digit cycle margins, true rank-one tuple, dual cost = 77")
        print(f"mu = {mu:.60f}")


def construct(q, eps):
    n = len(q)
    d = 1 + eps*np.arange(1, n + 1)
    identity = np.eye(n*n)

    def margins(mu):
        f = q*np.sqrt(d - mu)[None, :]/np.sqrt(d + mu)[:, None]
        e = np.linalg.solve(identity + np.kron(f, f.conj()),
                            np.diag(2*d).reshape(-1)).reshape(n, n)
        return f, (e + e.conj().T)/2

    lo, hi = -0.01, 0.01
    for _ in range(42):
        mu = (lo + hi)/2
        f, e = margins(mu)
        if e.trace().real > d.sum():
            hi = mu
        else:
            lo = mu
    p = f@e@f.conj().T
    t = f@e
    assert np.max(abs(p + e - np.diag(2*d))) < 2e-12
    assert abs(e.trace().real - d.sum()) < 2e-12
    assert np.linalg.eigvalsh(e)[0] > 0
    signs = np.linalg.eigvalsh(f.conj().T@f - np.eye(n))
    assert signs[-2] < 0 < signs[-1]
    gradient_half = np.sqrt(d + mu)[:, None]*q*np.sqrt(d - mu)[None, :]
    return t, d@d, gradient_half


def numerator(t):
    u, s, vh = np.linalg.svd(t)
    v = vh.conj().T
    a = (v*s)@vh
    c = (u*s)@u.conj().T
    mean = (a + c)/2
    pair_sums = s[:, None] + s[None, :]
    ja = v@((vh@mean@v)/pair_sums)@vh
    jc = u@((u.conj().T@mean@u)/pair_sums)@u.conj().T
    return np.vdot(mean, mean).real, t@ja + jc@t


def interior_checks():
    eps, step = 0.0002, 0.000001
    for n in range(2, 8):
        index = np.arange(n)
        basis = np.exp(2j*np.pi*index[:, None]*index[None, :]/n)/np.sqrt(n)
        angles = (-2*np.pi + 0.03)*index/n
        q = (basis*np.exp(1j*angles))@basis.conj().T
        t, _, gb = construct(q, eps)
        tl, bl, _ = construct(q, eps - step)
        tr, br, _ = construct(q, eps + step)
        direction = (tr - tl)/(2*step)
        _, gn = numerator(t)
        nl, nr = numerator(tl)[0], numerator(tr)[0]
        assert abs((br - bl)/(2*step) - 2*np.vdot(gb, direction).real) < 1e-6
        assert abs((nr - nl)/(2*step) - 2*np.vdot(gn, direction).real) < 1e-6
    print("Numerical checks: pointwise obstruction and both gradients for n=2,...,7")


def polar_checks():
    rng = np.random.default_rng(401)
    for angle in np.linspace(0, 0.7, 15):
        angles = np.array([-angle, 0.4*angle, angle])
        distance_squared = np.cos(2*angle)**2
        kernel = np.sqrt(1 + np.sin(angles[:, None] - angles[None, :])**2/2)
        upper = (1 + 2*np.sqrt(1 + 3*(1 - distance_squared)/8))/3
        for _ in range(12):
            z = rng.standard_normal((3, 3)) + 1j*rng.standard_normal((3, 3))
            f = z@z.conj().T
            f /= np.linalg.norm(f, "fro")
            assert np.sum(abs(f)**2*kernel) <= upper + 1e-13
    print("Numerical checks: polar spectral estimate on 180 positive matrices")


if __name__ == "__main__":
    cycle_high_precision()
    interior_checks()
    polar_checks()
