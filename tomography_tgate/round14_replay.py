"""Read the C++ --profiles stream. Use bits indexed by physical centers."""
from collections import Counter
from itertools import combinations, product
import sys


def parity(v):
    return v.bit_count() % 2


def symp(x, y, mask):
    return parity(((x & (y >> 1)) ^ (y & (x >> 1))) & mask)


def rank(vectors):
    space = {0}
    for x in vectors:
        if x not in space:
            space.update([x ^ y for y in space])
    return (len(space) - 1).bit_length()


def encode(x, sites):
    return sum((parity(x & a) + 2 * parity(x & b)) << (2 * i)
               for i, (a, b) in enumerate(sites))


def letter_masks():
    grid = (1 << 65536) - 1
    eq = []
    for i in range(8):
        width = 4 ** i
        stripe = (grid // ((1 << (4 * width)) - 1)) * ((1 << width) - 1)
        eq.append([stripe << (v * width) for v in range(4)])
    return grid, eq


GRID, EQ = letter_masks()
PLANES = sorted({tuple(sorted((x, y, x ^ y))) for x, y in combinations(range(1, 32), 2)})
SITE_MASK = 0x5555


def replay(sites):
    words = [encode(i, sites) for i in range(32)]
    assert len(set(words)) == 32
    avoid = []
    for h in words:
        centers = GRID
        for i, eq in enumerate(EQ):
            centers &= ~eq[(h >> (2 * i)) & 3]
        avoid.append(centers)
    other = 0
    for mask in avoid[1:]:
        other |= mask
    assert (other | avoid[0]) == GRID
    unique = avoid[0] & ~other
    points = []
    while unique:
        bit = unique & -unique
        points.append(bit.bit_length() - 1)
        unique ^= bit
    assert rank(x ^ points[0] for x in points) == 16
    chars = [sum(symp(x, words[1 << i], SITE_MASK) << i for i in range(5)) for x in points]
    # Compute nine-site orthogonality by pairing full physical words directly.
    tests = 0
    for a, b, _ in PLANES:
        v = [encode(h, [(a, b)]) for h in range(32)]
        nine = [w | (c << 16) for w, c in zip(words, v)]
        null = {h for h, w in enumerate(nine)
                if all(not symp(w, nine[1 << i], 0x15555) for i in range(5))}
        for x, y, z in PLANES:
            if x in null and y in null and 0 not in (v[x], v[y], v[z]):
                assert {(parity(s & x), parity(s & y)) for s in chars} == set(product(range(2), repeat=2))
                tests += 1
    return len(points), tests


def check_triples():
    # Put the local check at ZZZ, encoded by the digit 3 at each site.
    sizes = Counter()
    for axes in product((1, 2, 3), repeat=3):
        marks = {min(w, w ^ 63) for w in range(64) if not symp(w, 63, 0x15)
                 and all((w >> (2*i)) & 3 != a for i, a in enumerate(axes))}
        sizes[len(marks)] += 1
    assert sizes == {10: 14, 13: 13}, sizes
    return sizes


def main():
    sizes = Counter()
    tests = 0
    for line in sys.stdin:
        if not line.startswith("profile "):
            continue
        numbers = list(map(int, line.split()[1:]))
        assert len(numbers) == 16
        n, count = replay(list(zip(numbers[::2], numbers[1::2])))
        sizes[n] += 1
        tests += count
    assert sizes == {141: 89, 160: 123} and tests == 16960
    print("eight-site profiles", dict(sizes), "radical checks", tests, "triple marks", dict(check_triples()))


if __name__ == "__main__":
    main()
