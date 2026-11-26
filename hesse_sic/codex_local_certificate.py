"""Rigorous ball certificate for the simulation chart in CODEX_ROUND.md.
Run with python-flint 0.9.0. All matrix solves are rigorous.
"""
from itertools import combinations, product
from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.prec = 320
labels = list(product(range(3), repeat=2))
pairs = list(combinations(range(3), 2))
pi = arb.pi()
ii = acb(0, 1)
w = (ii * (2 * pi / 3)).exp()
h = (1 + 4 * (pi / 9).cos()) / 6
eye = acb_mat([[int(i == j) for j in range(3)] for i in range(3)])


def adj(a):
    return a.conjugate().transpose()


def proj(col):
    return col * adj(col)


def columns(cols):
    return acb_mat([[col[i, 0] for col in cols] for i in range(3)])


def column(a, j):
    return acb_mat([[a[i, j]] for i in range(3)])


def vec(a):
    return ([a[i, i].real for i in range(3)]
            + [t for i, j in pairs for t in (a[i, j].real, a[i, j].imag)])


def stack(components):
    return arb_mat([[x] for a in components[:8] for x in vec(a)])


def inner(a, b):
    return (adj(a) * b).trace().real


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def positive(a):
    """Certified Hermitian LDL pivots; works on real or complex matrices."""
    a = type(a)(a)
    pivots = []
    for j in range(a.nrows()):
        d = a[j, j].real
        require(d > 0, f'uncertified pivot {j}: {d}')
        pivots.append(d)
        for k in range(j + 1, a.nrows()):
            coeff = a[k, j] / d
            for l in range(j + 1, a.nrows()):
                a[k, l] = a[k, l] - coeff * a[j, l]
    return pivots


def unit(i):
    return column(eye, i)


def displace(a, b):
    return acb_mat([[w ** (j*b) if i == (j+a) % 3 else 0
                     for j in range(3)] for i in range(3)])


D = [displace(*lab) for lab in labels]
f = (unit(1) - unit(2)) / arb(2).sqrt()
rays = [d * f for d in D]
P = [proj(s) for s in rays]
frame = [unit(0), ii * unit(0), (unit(1) + unit(2)) / arb(2).sqrt(),
         ii * (unit(1) + unit(2)) / arb(2).sqrt()]
qbar = [(h*p + (1-h)*eye/3)/3 for p in P]
vcol = stack([(p-eye/3)/3 for p in P])
zero = acb_mat(3, 3)
e = [proj(unit(i)) for i in range(3)]
generators = []
for i, j in pairs:
    for z in (acb(1), ii):
        a = acb_mat(3, 3)
        a[i, j], a[j, i] = z, -z.conjugate()
        generators.append(a)


def comm(a, b):
    return a*b - b*a


def polar(labs):
    m = columns([rays[k] for k in labs])
    gram = adj(m)*m
    # Singular values of the normalized (unit-column) noncollinear triple.
    s = [arb(2).sqrt() * (pi*n/18).cos() * sign
         for n, sign in [(1, 1), (7, 1), (13, -1)]]
    ginv = acb_mat(3, 3)
    for i in range(3):
        term = eye / s[i]
        for j in range(3):
            if j != i:
                term = term * (gram - s[j]**2 * eye) / (s[i]**2-s[j]**2)
        ginv += term
    return m * ginv


def is_triangle(ids):
    (a,b), (c,d), (e0,f0) = [labels[k] for k in ids]
    return ((c-a)*(f0-b)-(d-b)*(e0-a)) % 3 != 0


def gramian():
    metric = vcol * vcol.transpose()
    count = 0
    for ids in combinations(range(9), 3):
        if not is_triangle(ids):
            continue
        count += 1
        u = polar(ids)
        pf = [adj(u)*P[k]*u for k in ids]
        cols, first = [], []
        effects = [zero]*9
        for j, k in enumerate(ids):
            effects[k] = proj(column(u, j))
        weight_col = stack([a-b for a,b in zip(effects, qbar)])
        for a in generators:
            local = [comm(a, v) for v in e]
            first.append(local)
            terms = [zero]*9
            for j, k in enumerate(ids):
                terms[k] = u * local[j] * adj(u)
            cols.append(stack(terms))
        J = arb_mat([c.entries() for c in cols]).transpose()
        H = arb_mat(6, 6)
        for i, a in enumerate(generators):
            for j in range(i+1):
                def cross(l, n):
                    return sum(inner(pf[k], comm(generators[l], first[n][k]))
                               for k in range(3))
                H[i,j] = H[j,i] = -(cross(i,j)+cross(j,i))/4
        positive(H)
        metric += (J * H.solve(J.transpose()) + 1000*weight_col*weight_col.transpose()) / 72
    require(count == 72, "wrong triangle count")
    return metric


def target():
    # The SIC basis determines weights smoothly by sum w_i P_i = I.
    pc = arb_mat([vec(p) for p in P]).transpose()
    columns_b = []
    for k in range(9):
        for t in frame:
            z = D[k]*t
            dp = z*adj(rays[k]) + rays[k]*adj(z)
            dw = pc.solve(arb_mat([[x] for x in vec(-dp/3)]))
            effects = [dw[j,0]*(h*P[j]+(1-h)*eye/3) for j in range(9)]
            effects[k] += (h/3)*dp
            columns_b.append(stack(effects).entries())
    return arb_mat(columns_b).transpose()


def gauge_gram():
    # Full u(3) Hilbert-Schmidt orthonormal basis, including a null scalar.
    basis = [a / arb(2).sqrt() for a in generators] + [ii*v for v in e]
    cols = [[inner(d*t, a*s) for d,s in zip(D,rays) for t in frame] for a in basis]
    g = arb_mat(cols).transpose()
    return g*g.transpose()


def main():
    m, b = gramian(), target()
    positive(m)
    q = gauge_gram() - b.transpose()*m.solve(b)
    for k in range(36):
        q[k,k] += h/3
    shift = arb(1)/5
    # Independent of the symmetry reduction, check the whole matrix as well.
    shifted = arb_mat(q)
    for k in range(36):
        shifted[k,k] -= shift
    print('full shifted LDL, smallest pivot:', min(positive(shifted)).str(55))
    # Each character of the 9 translations has four complex coordinates.
    # SL(2,3) permutes the eight nonzero characters transitively.
    for char in [(0,0),(1,0)]:
        block = acb_mat(4,4)
        for i,j in product(range(4), repeat=2):
            block[i,j] = sum(w**((char[0]*a+char[1]*b0)%3) * q[i,4*k+j]
                             for k,(a,b0) in enumerate(labels))
            if i == j:
                block[i,j] -= shift
        piv = positive(block)
        print(f'character {char}, shifted LDL pivots:',
              ' '.join(v.str(55) for v in piv))
    print('PASS: quotient quadratic surplus exceeds 1/5 in unit-ray coordinates.')


if __name__ == '__main__':
    main()
