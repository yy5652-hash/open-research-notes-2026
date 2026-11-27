"""Exact replay for Round 11. Standard library only. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
from random import Random

# Gaussian integers, encoded as (real, imaginary).
ZERO, ONE = (0, 0), (1, 0)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def mul(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]


def conj(a):
    return a[0], -a[1]


def norm(a):
    return a[0]**2 + a[1]**2


def gram(vectors):
    rows = []
    for u in vectors:
        row = []
        for v in vectors:
            entry = ZERO
            for a, b in zip(u, v):
                entry = add(entry, mul(conj(a), b))
            row.append(entry)
        rows.append(row)
    return rows


def permanent(matrix):
    """Subset row expansion for a Hermitian matrix over the Gaussian integers."""
    size = 1 << len(matrix)
    dp = [ZERO] * size
    dp[0] = ONE
    for mask in range(1, size):
        row = matrix[mask.bit_count() - 1]
        bits = mask
        while bits:
            bit = bits & -bits
            dp[mask] = add(dp[mask], mul(row[bit.bit_length()-1], dp[mask ^ bit]))
            bits ^= bit
    real, imag = dp[-1]
    assert imag == 0
    return real


def direct_pair(matrix):
    # First all marks, then all partners.
    m = len(matrix) // 2
    coarse = [[add(mul(matrix[i][j], matrix[m+i][m+j]),
                   mul(matrix[i][m+j], matrix[m+i][j]))
               for j in range(m)] for i in range(m)]
    return permanent(matrix), permanent(coarse)


def occupations(partners):
    # Independent Fischer expansion of the product, with b the last coordinate.
    dim = len(partners[0])
    terms = {(0,) * dim: ONE}
    for vector in partners:
        nxt = {}
        for exponent, value in terms.items():
            for j, entry in enumerate(vector):
                if entry == ZERO:
                    continue
                index = exponent[:j] + (exponent[j]+1,) + exponent[j+1:]
                nxt[index] = add(nxt.get(index, ZERO), mul(value, entry))
        terms = nxt
    m = len(partners)
    masses = [0]*(m+1)
    for exponent, value in terms.items():
        masses[exponent[-1]] += norm(value) * prod(map(factorial, exponent))
    return [sum(comb(j,k)*masses[j] for j in range(k,m+1)) for k in range(m+1)]


def rank_one(partners, u, diagonal):
    """Unnormalized X=diagonal*I, cross entries u_i beta_j."""
    m = len(u)
    assert sum(map(norm, u)) <= diagonal
    y = gram(partners)
    cross = [[mul(a, v[-1]) for v in partners] for a in u]
    matrix = [[(diagonal * (i==j), 0) for j in range(m)] + cross[i]
              for i in range(m)]
    matrix += [[conj(cross[j][i]) for j in range(m)] + y[i] for i in range(m)]
    fine, coarse = direct_pair(matrix)
    A = occupations(partners)
    assert A[0] == permanent(y)
    fine_formula, coarse_formula = 0, 0
    for k in range(m+1):
        for subset in combinations(range(m), k):
            weight = factorial(k) * diagonal**(m-k) * prod(norm(u[i]) for i in subset)
            fine_formula += weight * A[k]
            coarse_formula += weight * prod(norm(partners[i][-1]) if i in subset
                                             else y[i][i][0] for i in range(m))
    assert (fine, coarse) == (fine_formula, coarse_formula)
    assert fine >= coarse
    return fine, coarse, A


def balanced(v):
    desc = sorted(v, reverse=True)
    m = len(v)
    return all((factorial(k)*prod(desc[:k]))**m <= (factorial(m)*prod(v))**k
               for k in range(1,m+1))


def check_caps():
    # Symmetry-reduced rational-grid replay, independent of the continuous proof.
    count = 0
    for z in combinations_with_replacement(range(19), 5):
        if sum(z) > 18:
            continue
        v = [max(j,6) for j in z]  # all numbers are in units of 1/36
        assert sum(v[1:]) <= 36 and balanced(v)
        count += 1
    for k in range(1,6):
        # Clear R=120^(1/4) from (k!)^5 R^(5-k) <= 120^k.
        assert factorial(k)**20 * 120**(5-k) <= 120**(4*k)
    return count


def example():
    rows = [(1,0,0,0), (4,1,1,1), (0,1,0,0), (0,0,1,0), (0,0,0,1)]
    partners = [[(x,0) for x in v] for v in rows]
    fine, coarse, A = rank_one(partners, [ONE]*5, 5)
    assert (fine,coarse,A) == (248750,72125,[38,40,2,0,0,0])
    m = [Q(factorial(k)*comb(5,k),5**k) for k in range(6)]
    y = gram(partners)
    B = permanent([[(norm(a),0) for a in row] for row in y])
    assert B == 620
    value = Q(fine, 5**5)
    assert value == Q(398,5) < sum(A)
    assert value**2 < B * sum(m)**2
    return value, Q(coarse,5**5), sum(m)


def dense_example(n):
    # Marks (nI+J) times the original marks of squared norm five.
    x = [[(5*((n*n if i==j else 0) + 2*n+5),0) for j in range(5)] for i in range(5)]
    a = n+5
    basis = [(1,0,0,0), (4,1,1,1), (0,1,0,0), (0,0,1,0), (0,0,0,1)]
    ys = [[(n*v[j]+sum(v), v[1] if j==0 else 0) for j in range(4)] for v in basis]
    y = gram(ys)
    beta = [v[-1] for v in ys]
    cross = [mul((a,0),b) for b in beta]
    matrix = [row+cross for row in x] + [[conj(cross[i])]*5+y[i] for i in range(5)]
    assert all(matrix[i][j] != ZERO for i in range(10) for j in range(i))
    triangle = mul(mul(y[0][2],y[2][3]),y[3][0])
    assert triangle[1] == n*(2*n+4)**2
    f,c = direct_pair(matrix)
    # Independent fine value from the two occupations. per(dI+hJ) is
    # sum_j (5)_j d^(5-j) h^j, and the tilt adds s*a^2 to h.
    d,h = 5*n*n, 5*(2*n+5)
    x_moments = [sum(comb(5,j)*factorial(j)*d**(5-j)*comb(j,k)*h**(j-k)*a**(2*k)
                     for j in range(k,6)) for k in range(6)]
    assert f == sum(p*q for p,q in zip(x_moments,occupations(ys)))
    x_tilt = [[add(v,(a*a,0)) for v in row] for row in x]
    y_tilt = [[add(v,mul(conj(beta[i]),beta[j])) for j,v in enumerate(row)]
              for i,row in enumerate(y)]
    def self_value(g):
        return permanent([[(norm(v),0) for v in row] for row in g])
    xf = self_value(x)*permanent(y_tilt)**2
    yf = self_value(y)*permanent(x_tilt)**2
    assert xf > f*f and yf > f*f and f > 3*c
    return Q(f,c)


def referee_margin():
    minima = (Q(2769583417200959148729,1370000000000000000000),
              Q(869724632929687500000,396762978272602675501))
    assert min(minima) > Q(71,50)**2


def probes():
    rng = Random(261111)
    def atom(d):
        return [(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(d)]
    for i in range(72):
        d = 3+i%3
        ys = [atom(d) for _ in range(5)]
        if i%3 == 0:
            u = [ONE]*5
        else:
            u = atom(5)
        total = max(1, sum(map(norm,u)))
        diagonal = (total, 2*total, total+1)[i%3]
        rank_one(ys,u,diagonal)
    for i in range(24):
        d = 5+i%4
        f,c = direct_pair(gram([atom(d) for _ in range(10)]))
        assert f >= c


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    referee_margin()
    print('rank-eight normalized F, C and sum of marked moments:', *example())
    print('dense complex rank-eight F/C:', dense_example(10000))
    print('ordered cap profiles on the 1/36 half-simplex:', check_caps())
    probes()
    print('72 rank-one Gaussian-integer formula replays and 24 unrestricted Gram probes passed')
