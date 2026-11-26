"""Exact exterior contractions on 16 coordinate modes. Only Python integers are used."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import prod

from round2_physical import conj, mul, norm2, scale, total
from round3_purity import correlation_purity, cube

ZERO = (0, 0)
ONE = (1, 0)


def flats(dimension, degree):
    flats_by_direction = defaultdict(list)
    for basis in combinations(range(1, dimension), degree):
        space = {0}
        for vector in basis:
            space |= {point ^ vector for point in space}
        direction = tuple(sorted(space))
        if len(space) != 2**degree or direction in flats_by_direction:
            continue
        flats_by_direction[direction] = sorted({
            tuple(sorted(point ^ shift for point in space)) for shift in range(dimension)
        })
    return flats_by_direction


def check(frame, gram_scale, mu, real, expected=None, separated=False, audit=False):
    # The physical columns are frame/sqrt(gram_scale).
    dim, rank = len(frame), len(mu)
    for i in range(rank):
        for j in range(rank):
            assert total(mul(conj(row[i]), row[j]) for row in frame) == (gram_scale*(i == j), 0)

    @lru_cache(maxsize=None)
    def minor(rows, cols):
        if not rows:
            return ONE
        terms = []
        for k, col in enumerate(cols):
            entry = frame[rows[0]][col]
            if entry != ZERO:
                tail = minor(rows[1:], cols[:k] + cols[k+1:])
                terms.append(scale((-1)**k, mul(entry, tail)))
        return total(terms)

    blocks = list(combinations(range(rank), 4))
    weights = [prod(mu[i] for i in block) for block in blocks]
    # Gram of normalized sums of plane minors, with the common denominator removed.
    gram = [[ZERO for _ in blocks] for _ in blocks]
    for parallel in flats(dim, 2).values():
        row = [total(minor(plane, block) for plane in parallel) for block in blocks]
        active = [(i, z) for i, z in enumerate(row) if z != ZERO]
        for i, z in active:
            for j, v in active:
                gram[i][j] = total((gram[i][j], mul(conj(z), v)))

    den = gram_scale**4
    c = Fraction(sum(gram[i][i][0]*a*a for i, a in enumerate(weights)), den)
    q = Fraction(sum(norm2(z)*weights[i]*weights[j]
                     for i, row in enumerate(gram) for j, z in enumerate(row)), den**2)
    cubes = [cube for parallel in flats(dim, 3).values() for cube in parallel]
    correction = Fraction()
    for eight in combinations(range(rank), 8):
        theta = total(minor(cube, eight) for cube in cubes)
        correction += Fraction(14*norm2(theta)*prod(mu[i] for i in eight), den**2)
        assert norm2(theta) <= den**2
    if real:
        assert q - c <= correction
    if expected is not None:
        assert (q - c, correction) == expected
    # Exact all-spectrum identity. Accumulate in units of 4*den^2.
    loss = [4*gram[i][i][0]*(den-gram[i][i][0]) for i in range(len(blocks))]
    crossing = disjoint_total = 0
    for i, first in enumerate(blocks):
        for j in range(i+1,len(blocks)):
            m = sum(k in blocks[j] for k in first)
            mass = norm2(gram[i][j])
            loss[i] -= m*mass
            loss[j] -= m*mass
            a,b = weights[i],weights[j]
            if m:
                crossing += mass*(8*a*b-m*(a*a+b*b))
            else:
                disjoint_total += 8*mass*a*b
    assert min(loss) >= 0
    leakage = sum(s*a*a for s,a in zip(loss,weights))
    assert q-c == Fraction(disjoint_total+crossing-leakage,4*den**2)
    if separated:
        ordered = sorted(weights, reverse=True)
        assert all(a >= 3*b for a, b in zip(ordered, ordered[1:]))
        by_union = defaultdict(int)
        for i, I in enumerate(blocks):
            for j, J in enumerate(blocks):
                if set(I).isdisjoint(J):
                    by_union[tuple(sorted(I+J))] += norm2(gram[i][j])
        assert all(h <= 14*den**2 for h in by_union.values())
        disjoint = sum(h*prod(mu[i] for i in S) for S,h in by_union.items())
        assert q - c <= Fraction(disjoint, den**2)
    if audit:
        state = [total(scale(m,mul(u,conj(v))) for m,u,v in zip(mu,left,right))
                 for left in frame for right in frame]
        paired = correlation_purity(state)*sum(m*m for m in mu)**4
        reference = cube(mu)
        overlap_cb = sum(a*a for I,a in zip(blocks,weights) if I[0]^I[1]^I[2]^I[3] == 0)
        determinant_gap = 96*(q-c-14*prod(mu))
        overlap_gap = 168*(c-overlap_cb)
        defect = determinant_gap+overlap_gap+reference-paired
        assert paired < reference and defect >= 0
        print('paired audit',mu,'determinant',determinant_gap,'overlap',overlap_gap,
              'defect (master residual)',defect,'purity/CB',paired/reference)
    return q - c, correction


def real_frame(rank, rotation=(3, 4, 5)):
    # Two noncommuting rational Givens layers, including internal and escaping modes.
    rows = [[int(i == j) for j in range(rank)] for i in range(16)]
    a, b, d = rotation
    for pairs in [[(0, 8), (2, 11), (6, 15)], [(0, 1), (3, 8), (7, 11)]]:
        previous = rows
        rows = [[d*v for v in row] for row in previous]
        for i, j in pairs:
            rows[i] = [a*x-b*y for x, y in zip(previous[i], previous[j])]
            rows[j] = [b*x+a*y for x, y in zip(previous[i], previous[j])]
    return [[(v, 0) for v in row] for row in rows]


def main():
    for rank in (8, 9):
        mu = tuple(range(rank+2, 2, -1))
        print('real', rank, 'excess and eight-form allowance',
              check(real_frame(rank), 25**2, mu, True))
    assert check(real_frame(9, (1,0,1)), 1, (1,)*9, True) == (14,14)
    excess, allowance = check(real_frame(9,(399,40,401)), 401**4, (1,)*9, True)
    assert 0 < excess < allowance
    # Multiply selected rows by i to leave the real class.
    phased = [[mul((0,1),v) if i in (0,3,6) else v for v in row]
              for i,row in enumerate(real_frame(9))]
    check(phased, 25**2, tuple(3**(2**i) for i in range(9)), False, separated=True)
    print('rank nine: coordinate equality, positive leaky excess, and complex disjoint bound passed')
    audit_frame = [[mul((0,1),v) if i in (0,3,6) else v for v in row]
                   for i,row in enumerate(real_frame(8))]
    for mu in ((9,8,7,4,4,4,4,4), (13,12,11,5,4,3,2,1)):
        check(audit_frame,25**2,mu,False,audit=True)
    # A complex product ancilla. Direct wedge minors versus the one-qubit Pauli formula.
    rows = [[(3, 0) if i == j else (1, 1) if i == j+8 else ZERO
             for j in range(8)] for i in range(16)]
    w = Fraction(11**4 + 2*6**4 + 7**4, 2*11**4)
    theta = Fraction(3**8 - 14*3**4*4 + 16, 11**4)
    expected = (14*w*(2*w-1), 14*theta**2)
    assert expected[0] > expected[1] and expected[0] < 14
    print('complex flat', check(rows, 11, (1,)*8, False, expected))
    for mu in [(7, 6, 3, 3, 3, 3, 3, 3), (5, 5, 5, 5, 5, 5, 3, 1),
               (5, 4, 4, 4, 4, 4, 4, 1)]:
        excess, unused = check(rows, 11, mu, False)
        assert excess <= 14*prod(mu)
    # Three-bit marginal relaxation: parity vertex (weight 1/2 on each even word).
    z = 2
    mean = Fraction(1+3*z*z, 2)
    second = Fraction(1+3*z**4, 2)
    gap = mean**2 - second - 2*z**3
    assert gap == Fraction((z-1)**3*(3*z+1), 4) == Fraction(7, 4)
    print('three-bit relaxed excess', gap)


if __name__ == '__main__':
    main()
