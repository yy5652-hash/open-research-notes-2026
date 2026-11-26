"""Finite exact certificate for the one-bit step in the arbitrary-rank theorem."""
from itertools import combinations, permutations
from fractions import Fraction
from math import comb, prod
from random import Random

from round2_physical import conj, mul, norm2, total
from round3_purity import cube, correlation_purity, frame
from round2_physical import scale

VERTICES = range(8)
BASES = [sum(1 << x for x in b) for b in combinations(VERTICES,4)
         if b[0]^b[1]^b[2]^b[3]]
BITS = [sum(((b+(j & x).bit_count())%2) << x for x in VERTICES)
        for j in VERTICES for b in range(2)]


def contains_basis(mask):
    return any(mask & b == b for b in BASES)


def certify_bits():
    patterns = 0
    counts = {k: set() for k in range(1,5)}
    for mask in range(256):
        if not contains_basis(mask):
            continue
        missing = 8-mask.bit_count()
        if missing:
            counts[missing].add(sum(mask & b == b for b in BASES))
        ones = mask
        while True:
            # A one-bit affine minorant on mask, tight on a spanning subset.
            assert any(
                (h & mask & ~ones) == 0 and contains_basis(mask & ~(h ^ ones))
                for h in BITS
            )
            patterns += 1
            if ones == 0:
                break
            ones = (ones-1) & mask
    assert len(BASES) == 56 and counts == {1:{28},2:{12},3:{4},4:{1}}
    for k in counts:
        m, = counts[k]
        assert 56**(4-k) <= m**4
    print('spanning partial Boolean maps',patterns,'affine bases',len(BASES),'multiplicities',counts)


def check_born_marginals():
    # One-qubit alphabet; alternate row/column choices across cube sites.
    v = [[(3,0),(0,4)],[(0,4),(3,0)]]
    weights = {}
    for word in range(256):
        terms = []
        for affine in BITS:
            amp = (1,0)
            for x in VERTICES:
                z = v[(affine>>x)&1][(word>>x)&1]
                amp = mul(amp,conj(z) if x<4 else z)
            terms.append(amp)
        weights[word]=norm2(total(terms))
    for basis in BASES:
        marginal = {}
        for word, mass in weights.items():
            cell = word & basis
            marginal[cell] = marginal.get(cell,0) + mass
        assert len(marginal)==16 and set(marginal.values()) == {5**16}
    assert sum(weights[w] > 0 for w in weights) > 16
    print('complex rotated tensor: all 896 information-set marginals exact')


def check_pointwise_failure():
    mu = (9, 8, 7, 6, 5, 4, 3, 2)
    word = (0, 5, 6, 2, 2, 4, 1, 5)
    interpolation_sum = 0
    for basis in BASES:
        output = [0] * 8
        for bit in range(3):
            values = sum(((word[x] >> bit) & 1) << x for x in VERTICES)
            extension, = (h for h in BITS if (h ^ values) & basis == 0)
            for x in VERTICES:
                output[x] |= ((extension >> x) & 1) << bit
        interpolation_sum += prod(mu[i] for i in output)
    target = len(BASES) * prod(mu[i] for i in word)
    assert (interpolation_sum, target) == (39654788, 47416320)
    print('pointwise test fails on an unrestricted spectrum', interpolation_sum, '<', target)


def four_site_relaxation():
    # Amount per exact marker mask of that cardinality, in units of 16^-4.
    masses = {0:10387, 1:4017, 2:117, 3:351, 8:81}
    for j in range(5):
        assert sum(comb(8-j,k-j)*m for k,m in masses.items() if k >= j) == 3**j*16**(4-j)
    mu = [13,12,11,5,4,3,2,1]
    inside = Fraction(sum(mu[:3]),3)
    outside = Fraction(sum(mu[3:]),13)
    objective = sum(comb(8,k)*m*inside**k*outside**(8-k) for k,m in masses.items())
    reference = cube(mu)
    assert objective > masses[8]*inside**8 == 34828517376 > reference == 34545087513
    print('all four-site marginals uniform: nonphysical objective', objective, 'CB', reference)


def four_tail_tables():
    # Complement individual coordinates to move a selected simplex vertex to zero.
    terms = [(p,(-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1,4)))
             for p in permutations(range(4))]
    largest = 0
    for rows in combinations(range(1,16),4):
        det = sum(sign for p,sign in terms if all(row & (1 << c) for row,c in zip(rows,p)))
        largest = max(largest, abs(det))
    assert largest == 3
    levels = sorted((sum(v for i,v in enumerate((1,2,4,8)) if mask & (1<<i))
                     for mask in range(16)))
    assert levels == list(range(16))
    print('four-bit simplex determinants at most three; sixteen tail product levels checked')


def higher_rank():
    rng = Random(6203)
    for rank in (9,11):
        mu = [3**(rank-i-1) for i in range(rank)]
        # A different nongeometric ray at rank eleven; all ratios still <=1/3.
        if rank == 11:
            mu[:4]=[2*v for v in mu[:4]]
        left, right = [frame(16,rng,False,rank) for _ in range(2)]
        state=[total(scale(m,mul(u,v)) for m,u,v in zip(mu,a,b)) for a in left for b in right]
        mass=sum(m*m for m in mu)
        reference = cube(mu+[0]*(16-rank))
        ratio=correlation_purity(state)*mass**4/reference
        assert 0 < ratio <= 1
        print('rank',rank,'exact physical/CB ratio',ratio)


if __name__=='__main__':
    certify_bits()
    check_born_marginals()
    check_pointwise_failure()
    four_site_relaxation()
    four_tail_tables()
    higher_rank()
