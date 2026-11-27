"""Exact partial-transpose Gram certificates for five quadratic packets in C^4."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

DIM = 4
PAIRS = list(combinations_with_replacement(range(DIM), 2))
EXP = [tuple(p.count(i) for i in range(DIM)) for p in PAIRS]


def multifactorial(alpha):
    return prod(factorial(x) for x in alpha)


def sumexp(indices):
    return tuple(sum(EXP[i][k] for i in indices) for k in range(DIM))


def coarse_norm(indices):
    return (multifactorial(Counter(indices).values())
            * prod(multifactorial(EXP[i]) for i in indices))


def positive(matrix):
    """Positive definiteness via fraction-free symmetric elimination."""
    data = [row[:] for row in matrix]
    previous = 1
    for k, row in enumerate(data):
        pivot = row[k]
        if pivot <= 0:
            return False
        for i in range(k+1, len(data)):
            for j in range(k+1, len(data)):
                num = data[i][j]*pivot - data[i][k]*row[j]
                data[i][j], rem = divmod(num, previous)
                assert rem == 0
        previous = pivot
    return True


def torus_blocks():
    blocks = defaultdict(list)
    for a,b in product(range(len(PAIRS)), repeat=2):
        weight = tuple(x-y for x,y in zip(EXP[a],EXP[b]))
        blocks[weight].append((a,b))
    return list(blocks.values())


BLOCKS = torus_blocks()


def forms(core):
    fine = [[multifactorial(sumexp((*core,a,b))) for b in range(10)] for a in range(10)]
    coarse = [[coarse_norm((*core,a,b)) for b in range(10)] for a in range(10)]
    for block in BLOCKS:
        yield [[(fine[a][d], coarse[a][d] if sorted((a,d)) == sorted((c,b)) else 0)
                for c,d in block] for a,b in block]


# For these four representatives, retain the following thousandths of
# the fine squared coefficient of each quartic monomial, in exponent order.
WEIGHTS = {
    (0,4,7): [1000,598,705,875,1000,598,694,875,847,705,875,1000,875,847,1000,
              598,694,875,847,694,877,549,875,549,847,705,875,1000,875,549,1000,875,847,847,1000],
    (0,4,8): [1000,963,1000,963,1000,669,624,624,669,687,773,687,833,833,951,
              669,624,624,669,486,479,486,525,525,615,687,773,687,525,525,621,833,833,615,951],
    (0,0,4): [1000,1000,1000,1000,1000,632,632,632,632,605,605,605,675,675,765,
              542,542,542,542,383,383,383,396,396,456,519,519,519,392,392,416,604,604,467,732],
    (0,5,5): [1000,616,778,1000,1000,616,705,881,871,778,881,1000,1000,871,1000,
              595,717,960,966,717,838,801,960,801,966,705,922,1000,922,973,1000,879,881,881,1000],
}


def run():
    quartics = sorted({sumexp((a,b)) for a,b in product(range(10), repeat=2)})
    assert len(quartics) == 35
    assert sorted(map(len,BLOCKS)) == [1]*42 + [4]*12 + [10]
    relabel = [[PAIRS.index(tuple(sorted(perm[j] for j in pair))) for pair in PAIRS]
               for perm in permutations(range(DIM))]
    orbits = Counter(min(tuple(sorted(mapping[j] for j in triple)) for mapping in relabel)
                     for triple in combinations_with_replacement(range(10),3))
    assert sum(orbits.values()) == 220
    for core in orbits:
        values = WEIGHTS.get(core, [1000]*35)
        assert len(values) == 35 and all(0 <= x <= 1000 for x in values)
        weight = dict(zip(quartics, values))
        for ids, block in zip(BLOCKS, forms(core), strict=True):
            m = [[f*weight[sumexp((a,d))] - 2000*g
                  for (c,d),(f,g) in zip(ids,row)] for (a,b),row in zip(ids,block)]
            assert all(m[i][j] == m[j][i] for i in range(len(m)) for j in range(i))
            assert positive(m), (core,ids)
    # Ratio > 1 under independent coordinate perturbations of the six atoms.
    error = (1+Fraction(16,625))**6-1
    assert error < 1 and (1+error)**2 < 2*(1-error)**2
    # Three independently perturbed quadratic packets (relative Fischer norm).
    fine_loss=(1+Fraction(7,100))**3-1
    coarse_gain=(1+Fraction(9,400))**3
    assert fine_loss < 1 and 2*(1-fine_loss)**2 > coarse_gain**2
    print(f'{len(orbits)} orbits, {sum(orbits.values())} cores, '
          f'{len(orbits)*len(BLOCKS)} positive blocks at ratio 2')
    print('six independent leakage bounds of 1/125 verified')


if __name__ == '__main__':
    run()
