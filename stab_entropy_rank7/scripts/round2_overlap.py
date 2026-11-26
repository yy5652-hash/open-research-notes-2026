"""Verify the rank-eight overlap theorem using exact arithmetic (Python stdlib).

--generate writes a replacement certificate to stdout using SciPy. The normal
verification path uses only the frozen signed duals and integer arithmetic.
"""
from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from math import lcm
from operator import xor
import sys

TRIPLES = list(combinations(range(8), 3))
BLOCKS = list(combinations(range(8), 4))
GAPS = list(combinations_with_replacement(range(8), 4))
PLANES = [i for i, block in enumerate(BLOCKS) if reduce(xor, block) == 0]


def generate():
    from fractions import Fraction
    from scipy.optimize import linprog

    rows = [[set(t) <= set(b) for b in BLOCKS] for t in TRIPLES]
    print('"""Signed triple-row duals. One row per lexicographic gap monomial.')
    print('Each row is a common denominator followed by triple:numerator terms."""')
    print('DUALS = """')
    for gap in GAPS:
        arrangements = set(permutations(gap))
        cost = [sum(all(i <= j for i, j in zip(b, p)) for p in arrangements) for b in BLOCKS]
        res = linprog([-x for x in cost], A_eq=rows, b_eq=[1]*56, method='highs')
        if not res.success:
            raise ValueError(res.message)
        dual = [Fraction(-v).limit_denominator(10**6) for v in res.eqlin.marginals]
        denominator = lcm(*(v.denominator for v in dual))
        terms = [''.join(map(str, t)) + ':' + str(int(v*denominator))
                 for t, v in zip(TRIPLES, dual) if v]
        print(denominator, *terms)
    print('""".splitlines()[1:]')


def verify():
    from round2_duals import DUALS

    if len(DUALS) != len(GAPS) or len(PLANES) != 14:
        raise ValueError('certificate or reference size')
    # Independently expand each of the 70 quartics by multiplication.
    expansion = [Counter(tuple(sorted(choice)) for choice in
                         product(*(range(i, 8) for i in block))) for block in BLOCKS]
    valid_keys = {''.join(map(str, t)) for t in TRIPLES}
    keys = [[''.join(map(str, t)) for t in combinations(b, 3)] for b in BLOCKS]
    for gap, line in zip(GAPS, DUALS):
        first, *terms = line.split()
        scale = int(first)
        dual = dict((key, int(val)) for key, val in (s.split(':') for s in terms))
        if scale <= 0 or len(dual) != len(terms) or dual.keys() - valid_keys:
            raise ValueError(('malformed', gap))
        cost = [p[gap] for p in expansion]
        if sum(dual.values()) != scale*sum(cost[i] for i in PLANES):
            raise ValueError(('dual cost', gap))
        for b, (triples, c) in enumerate(zip(keys, cost)):
            if sum(dual.get(t, 0) for t in triples) < scale*c:
                raise ValueError(('dual infeasible', gap, BLOCKS[b]))
    print('330 exact dual objectives; 23100 integer column comparisons; 14 CB planes')


if __name__ == '__main__':
    if sys.argv[1:] == ['--generate']:
        generate()
    else:
        verify()
