"""Exact spot checks of the new row bounds and the block-diagonal increment."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
from random import Random

from codex_rank3_certificate import envelope, five_rows_upper
from exact_check import GQ, gram_gq, perm_gq


def audit_rows(rng):
    checked = 0
    for trial in range(600):
        rows = []
        for i in range(5):
            target = rng.randrange(5, 28) if i < trial % 4 else rng.randrange(3, 22)
            k, extra = divmod(target, 10)
            row = [Q(1)] * k + [Q(extra, 10)] + [Q(0)] * (4-k)
            rng.shuffle(row)
            rows.append(row)
        sums = list(map(sum, rows))
        total = sum(sums)
        value = sum(prod(rows[i][p[i]] for i in range(5)) for p in permutations(range(5)))
        assert value <= envelope(total / 5)**5
        if 1 <= max(sums) <= 3 and total <= 10:
            assert value <= five_rows_upper(max(sums), total, min(sums))
            checked += 1
    print(f"row bounds passed 600 exact spot checks ({checked} on the refined bound)")


def gap(matrix):
    n = len(matrix)
    blocks = range(0,n,2)
    coarse = [[matrix[i][j]*matrix[i+1][j+1] + matrix[i+1][j]*matrix[i][j+1]
               for j in blocks] for i in blocks]
    value = perm_gq(matrix) - perm_gq(coarse)
    assert value.b == 0
    return value.a


def audit_block_increments(rng):
    for rank in (3, 8, 10):
        for trial in range(2):
            def draw():
                return GQ(rng.randrange(-2,3), rng.randrange(-2,3))

            base = gram_gq([[draw() for _ in range(10)] for _ in range(rank)])
            col = [GQ(0)] * 10
            start = 2 * rng.randrange(5)
            col[start:start+2] = [draw(), draw()]
            direction = gram_gq([col])
            values = [gap([[base[i][j] + t*direction[i][j] for j in range(10)]
                           for i in range(10)]) for t in range(4)]
            quadratic = (values[2] - 2*values[1] + values[0])/2
            linear = values[1] - values[0] - quadratic
            assert linear >= 0 and quadratic >= 0
            assert values[3] == values[0] + 3*linear + 9*quadratic
    print("block increment coefficients passed six exact Gaussian-rational spot checks")


if __name__ == "__main__":
    rng = Random(20261126)
    audit_rows(rng)
    audit_block_increments(rng)
