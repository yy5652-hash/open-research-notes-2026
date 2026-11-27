"""Independent integer permanent and polynomial checks, no external packages."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial, prod
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def permanent(matrix):
    n = len(matrix)
    dp = [1] + [0]*((1 << n)-1)
    for mask in range(1, 1 << n):
        row = matrix[mask.bit_count()-1]
        bits = mask
        value = 0
        while bits:
            bit = bits & -bits
            value += row[bit.bit_length()-1]*dp[mask-bit]
            bits -= bit
        dp[mask] = value
    return dp[-1]


def permanents(atoms):
    g = [[dot(a, b) for b in atoms] for a in atoms]
    p = [[g[i][j]*g[i+1][j+1] + g[i][j+1]*g[i+1][j]
          for j in range(0, len(g), 2)] for i in range(0, len(g), 2)]
    return permanent(g), permanent(p)


def polynomial(atom):
    return {(j,): x for j, x in enumerate(atom) if x}


def multiply(p, q):
    out = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            out[tuple(sorted(a+b))] += x*y
    return {key: v for key, v in out.items() if v}


def inner(p, q):
    return sum(x*q.get(a, 0)*prod(factorial(a.count(i)) for i in set(a))
               for a, x in p.items())


def literal_coarse(forms):
    gram = [[inner(p, q) for q in forms] for p in forms]
    return sum(prod(row[j] for row, j in zip(gram, perm))
               for perm in permutations(range(len(gram))))


def sector_replay(atoms, split):
    packets = [multiply(polynomial(a), polynomial(b)) for a, b in zip(atoms[::2], atoms[1::2])]
    core = {(): 1}
    for p in packets[:-1]:
        core = multiply(core, p)
    fine, coarse = permanents(atoms)
    result = []
    for left_degree in range(3):
        q = {a: v for a, v in packets[-1].items() if sum(i < split for i in a) == left_degree}
        product = multiply(core, q)
        result.append((inner(product, product), literal_coarse(packets[:-1] + [q])))
    assert tuple(map(sum, zip(*result))) == (fine, coarse)
    assert all(f >= c for f, c in result)
    return result


def rank(rows):
    pivots = {}
    for source in rows:
        row = list(map(Fraction, source))
        for i in sorted(pivots):
            value = row[i]
            row = [a-value*b for a, b in zip(row, pivots[i])]
        i = next((j for j, a in enumerate(row) if a), None)
        if i is not None:
            pivots[i] = [a/row[i] for a in row]
    return len(pivots)


def random_row(rng, n):
    while True:
        row = [rng.randrange(-2, 3) for _ in range(n)]
        if any(row):
            return row


def example(rng):
    def left():
        return random_row(rng, 4) + [0]*3

    def right():
        return [0]*4 + random_row(rng, 3)

    return [left(), right(), left(), right(), left(), left(), left(), left(),
            random_row(rng, 7), random_row(rng, 7)]


def biconnected(rows):
    n = len(rows)
    for removed in range(n):
        todo = [int(removed == 0)]
        seen = set(todo)
        while todo:
            i = todo.pop()
            for j in range(n):
                if j != removed and j not in seen and dot(rows[i], rows[j]):
                    seen.add(j)
                    todo.append(j)
        if len(seen) != n-1:
            return False
    return True


def chosen_example():
    rng = Random(86173)
    for index in range(1, 5001):
        rows = example(rng)
        norms = [dot(a, a) for a in rows]
        angles = [Fraction(dot(rows[i], rows[i+1])**2, norms[i]*norms[i+1])
                  for i in range(0, 10, 2)]
        if max(angles) >= Fraction(144, 625):
            continue
        if not all(any(dot(a, b) for a in rows[2*i:2*i+2] for b in rows[2*j:2*j+2])
                   for i, j in combinations(range(5), 2)):
            continue
        if not biconnected(rows) or rank(rows) != 7:
            continue
        if min(rank([v[:4] for v in rows[-2:]]), rank([v[4:] for v in rows[-2:]])) != 2:
            continue
        deletion = []
        for i in range(0, 10, 2):
            f, c = permanents(rows[:i]+rows[i+2:])
            deletion.append(Fraction(f, c))
        if max(deletion) >= 5:
            continue
        purity = sum(Fraction(dot(a, b)**2, norms[i]*norms[j])
                     for i, a in enumerate(rows) for j, b in enumerate(rows))
        if not Fraction(50, 3) < purity < 33:
            continue
        print("rank-seven example seed 86173 proposal", index, "rows", rows)
        print("purity", purity, "max squared cosine", max(angles), "max deletion", max(deletion))
        print("sectors (right, mixed, left)", sector_replay(rows, 4))
        return
    raise AssertionError("no qualifying point")


def probe():
    rng = Random(81009)
    minimum = None
    for r in (5, 6, 7, 8):
        for _ in range(10):
            rows = [random_row(rng, r) for _ in range(10)]
            assert rank(rows) == r
            f, c = permanents(rows)
            assert f >= c > 0
            ratio = Fraction(f, c)
            minimum = ratio if minimum is None else min(minimum, ratio)
    print("40 unrestricted integer Gram probes, minimum ratio", minimum)
    for _ in range(8):
        rows = example(rng)
        sector_replay(rows, 4)
        # Removing either a whole packet or just one atom can split the core.
        pure = rows[4:8] + [rows[1], rows[3], rows[1], rows[3]]
        sector_replay(pure + rows[-2:], 4)
        # Four mixed peers force the order-five Chollet branch for a single bridge.
        mixed = [rows[0], rows[1], rows[2], rows[3]]*2
        sector_replay(mixed + [rows[4], rows[-1]], 4)
    print("24 separator probes: ambient fine and coarse each equal exact sums of three sectors")


if __name__ == "__main__":
    probe()
    chosen_example()
