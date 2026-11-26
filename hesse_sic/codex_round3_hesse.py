"""Quantitative constants and a dyadic 28-dimensional Hesse chart cell."""
from fractions import Fraction as F
from flint import acb, acb_mat, arb, arb_mat, ctx
import codex_local_certificate as local


def shifted_positive(m, shift):
    diff = arb_mat(m)
    for i in range(m.nrows()):
        diff[i, i] -= shift
    local.positive(diff)


def analytic_constants():
    r, b, a = (F(1, 2**k) for k in (32, 100, 150))
    assert 72*73*b*512/r**2 < F(1, 2)
    assert 128*a/r < b/2
    assert 2*F(1, 2**460)/a**3 < F(1, 20)
    assert 2**23*r <= F(1, 512)
    assert 6*2*11*F(1, 2**480) < F(1, 2**461)


def right_inverse_bound():
    analytic_constants()
    u = local.polar([0, 1, 3])
    pf = [local.adj(u)*local.P[k]*u for k in [0, 1, 3]]
    hess = arb_mat(6, 6)
    for i, a in enumerate(local.generators):
        for j, b in enumerate(local.generators):
            val = arb(0)
            for p, e in zip(pf, local.e):
                val += local.inner(p, local.comm(a, local.comm(b, e))
                                   + local.comm(b, local.comm(a, e)))
            hess[i, j] = -val/4
    shifted_positive(hess, arb(2)**-10)
    shifted_positive(local.gramian(), arb(2)**-20)
    print("CERTIFIED triangle H > 2^-10 I, metric M > 2^-20 I")


@ctx.workprec(1024)
def hesse_cell():
    """Integer centre in units 2^-480. Cell radii are 2^-480 in every coordinate."""
    roots = (acb(0, 2)*arb.pi()/3).exp()
    cols = []
    for a in range(3):
        for b in range(3):
            f = [0, roots**b, -roots**(2*b)]
            cols.append(acb_mat([[f[(i-a) % 3]/arb(6).sqrt()] for i in range(3)]))
    ids = [0, 1, 3]
    c = local.columns([cols[k] for k in ids])
    rest = acb_mat([[cols[k][i, 0] for k in range(9) if k not in ids]
                    for i in range(3)])
    gram = local.adj(c)*c
    eye = acb_mat([[int(i == j) for j in range(3)] for i in range(3)])
    singular = [arb(2).sqrt()/arb(3).sqrt()*(arb.pi()*n/18).cos()*sign
                for n, sign in ((1, 1), (7, 1), (13, -1))]
    a = acb_mat(3, 3)
    for i, s in enumerate(singular):
        term = eye*s
        for j, t in enumerate(singular):
            if i != j:
                term = term*(gram-eye*t*t)/(s*s-t*t)
        a += term
    x = (eye+a).solve(a*c.solve(rest))
    for i in range(3):
        z = x[i, 0]
        if not abs(z) > 0:
            raise ArithmeticError("first-column phase undefined")
        phase = z.conjugate()/abs(z)
        for j in range(6):
            x[i, j] *= phase
    for j in range(6):
        z = x[0, j]
        if not abs(z) > 0:
            raise ArithmeticError("first-row phase undefined")
        phase = z.conjugate()/abs(z)
        for i in range(3):
            x[i, j] *= phase
    center = []
    for j in range(6):
        for i in range(3):
            z = x[i, j]
            components = [z.real] if i == 0 or j == 0 else [z.real, z.imag]
            for v in components:
                scaled = v*2**480
                n = (scaled.mid()+arb(1)/2).floor().unique_fmpz()
                if n is None or not abs(scaled-n) < 1:
                    raise ArithmeticError("dyadic enclosure failed")
                center.append(int(n))
    if len(center) != 28:
        raise ArithmeticError("wrong chart dimension")
    return tuple(center)


if __name__ == "__main__":
    right_inverse_bound()
    center = hesse_cell()
    print("CERTIFIED 28 Hesse centre coordinates, error < 2^-480")
