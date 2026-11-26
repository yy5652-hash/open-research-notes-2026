"""Independent Gaussian-integer check of the d=8 marginal, Hodge and purity formulas."""
from fractions import Fraction
from itertools import combinations, permutations
from math import prod

LABELS = range(8)
BLOCKS = list(combinations(LABELS, 4))
PLANES = [b for b in BLOCKS if b[0] ^ b[1] ^ b[2] ^ b[3] == 0]
COMPLEMENT = [BLOCKS.index(tuple(j for j in LABELS if j not in b)) for b in BLOCKS]
ROOT = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def conj(z):
    return z[0], -z[1]


def total(zs):
    a = b = 0
    for x, y in zs:
        a += x
        b += y
    return a, b


def scale(k, z):
    return k*z[0], k*z[1]


def norm2(z):
    return z[0]**2 + z[1]**2


def parity(p):
    return (-1)**sum(x > y for x, y in combinations(p, 2))


DET_TERMS = [(p, parity(p)) for p in permutations(range(4))]


def minor(matrix, rows, cols):
    def term(p, sign):
        a = (sign, 0)
        for i, j in enumerate(p):
            a = mul(a, matrix[rows[i]][cols[j]])
        return a
    return total(term(p, sign) for p, sign in DET_TERMS)


def walsh(i, j):
    return (-1)**((i & j).bit_count())


def test_frame(numerator, denominator, mu, diagonal):
    for i in LABELS:
        for j in LABELS:
            gram = total(mul(conj(row[i]), row[j]) for row in numerator)
            assert gram == (denominator**2*(i == j), 0)
    plane_pairs = [(b, tuple(i for i in LABELS if i not in b)) for b in PLANES if 0 in b]
    assert all(parity(b+c) == 1 for b, c in plane_pairs)
    rows = [[total([minor(numerator, b, s), minor(numerator, c, s)]) for s in BLOCKS]
            for b, c in plane_pairs]
    den = denominator**8
    gram = [[total(mul(conj(r[i]), r[j]) for r in rows) for j in range(70)] for i in range(70)]
    weight = [gram[i][i][0] for i in range(70)]  # w times den
    mass = [[norm2(z) for z in row] for row in gram]
    for triple in combinations(LABELS, 3):
        assert sum(w for w, s in zip(weight, BLOCKS) if set(triple) <= set(s)) == den
    for i, row in enumerate(mass):
        assert sum(row) == 2*den*weight[i]
        for k in LABELS:
            assert sum(v for v, s in zip(row, BLOCKS) if k in s) == den*weight[i]
        assert all(v == mass[COMPLEMENT[i]][COMPLEMENT[j]] for j, v in enumerate(row))
    a = [prod(mu[i] for i in b) for b in BLOCKS]
    cF = Fraction(sum(w*v*v for w, v in zip(weight, a)), 2*den)
    Q = Fraction(sum(v*a[i]*a[j] for i, row in enumerate(mass) for j, v in enumerate(row)), 4*den**2)
    cap_slack = cF/2 + Fraction(7, 2)*prod(mu) - Q
    assert cap_slack >= 0 and (not diagonal or cap_slack == 0)
    if not diagonal:
        assert any(z[1] for row in gram for z in row)
    # Construct the Hermitian amplitude matrix, independently compute all 64²
    # traces. X^x Z^z acts by a signed XOR shift, times i^popcount(x&z).
    N = [[total(scale(m, mul(numerator[i][k], conj(numerator[j][k])))
                for k, m in enumerate(mu)) for j in LABELS] for i in LABELS]
    pn = []
    for x in LABELS:
        for z in LABELS:
            phase = ROOT[(x & z).bit_count() % 4]
            pn.append([[scale(walsh(z, i ^ x), mul(phase, N[i ^ x][j])) for j in LABELS] for i in LABELS])
    fourth = 0
    for p in pn:
        for q in pn:
            re, im = total(mul(p[i][j], q[j][i]) for i in LABELS for j in LABELS)
            assert im == 0
            fourth += re**4
    G = Fraction(fourth, 64*denominator**16)
    inv = 7*sum(m**4 for m in mu)**2 - 6*sum(m**8 for m in mu)
    cb = inv + 168*sum(prod(mu[i]**2 for i in b) for b in PLANES) + 1344*prod(mu)
    assert G <= cb and ((G == cb) == diagonal)
    assert inv + 384*Q + 144*cF >= G
    norm = sum(m*m for m in mu)**4
    print('CB' if diagonal else 'complex frame', 'purity', G/norm,
          'CB purity', Fraction(cb, norm), 'corrected-cap slack', cap_slack/norm)


if __name__ == '__main__':
    mu = (11, 9, 7, 6, 5, 4, 2, 1)
    test_frame([[(int(i == j), 0) for j in LABELS] for i in LABELS], 1, mu, True)
    phases = [ROOT[k] for k in (0, 1, 2, 0, 3, 0, 1, 2)]
    walsh_frame = [[total(scale(walsh(i, k)*walsh(k, j), phases[k]) for k in LABELS)
                    for j in LABELS] for i in LABELS]
    test_frame(walsh_frame, 8, mu, False)
