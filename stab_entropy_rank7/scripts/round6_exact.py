"""Exact integer checks for Pauli readouts, binary compression and equality."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random


def cubes(d):
    for x, a, b, c in product(range(d), repeat=4):
        yield (x, x ^ a, x ^ b, x ^ a ^ b, x ^ c, x ^ a ^ c,
               x ^ b ^ c, x ^ a ^ b ^ c)


def cube_sum(values, words):
    return sum(prod(values[j] for j in word) for word in words)


def walsh(values):
    step = 1
    while step < len(values):
        for start in range(0, len(values), 2 * step):
            for i in range(start, start + step):
                a, b = values[i], values[i + step]
                values[i], values[i + step] = a + b, a - b
        step *= 2


def squared_paulis(vector):
    # Unphased X^a Z^b expectations can be imaginary. Their moduli are invariant.
    d = len(vector)
    out = []
    for a in range(d):
        real, imag = [], []
        for x, (r, s) in enumerate(vector):
            t, u = vector[x ^ a]
            real.append(r * t + s * u)
            imag.append(r * u - s * t)
        walsh(real)
        walsh(imag)
        out.extend(v * v + w * w for v, w in zip(real, imag))
    return out


def purity(vector):
    profile = squared_paulis(vector)
    return Fraction(sum(t * t for t in profile), len(vector))


def compress(values, direction):
    out = values.copy()
    for x in range(len(out)):
        y = x ^ direction
        if x < y and out[x] < out[y]:
            out[x], out[y] = out[y], out[x]
    return out


def check_rearrangement(words):
    rng = Random(61289)
    for _ in range(24):
        values = [rng.randrange(12) for _ in range(8)]
        before = cube_sum(values, words)
        target = cube_sum(sorted(values, reverse=True), words)
        for direction in range(1, 8):
            assert before <= cube_sum(compress(values, direction), words) <= target


def check_readouts(words):
    # Rank eight on 3|4; conditional columns have disjoint supports of size two.
    mu = [8, 7, 6, 5, 4, 3, 2, 1]
    target = cube_sum(mu, words)
    perm = [0, 1, 2, 3, 4, 6, 7, 5]
    branches, profiles = [], []
    for i in range(8):
        branch = [(0, 0)] * 16
        branch[perm[i]] = (3, 0)
        branch[8 + perm[i]] = (0, 4) if i % 3 else (4, 0)
        branches.append(branch)
        profiles.append(squared_paulis(branch))
    state = [(m*x, m*y) for m, branch in zip(mu, branches) for x, y in branch]
    actual = purity(state) / 5**8
    self_loss = sum(m**8 * (1 - purity(v) / 5**8) for m, v in zip(mu, branches))
    pair_loss = Fraction()
    for i, j in combinations(range(8), 2):
        overlap = Fraction(sum(a*b for a, b in zip(profiles[i], profiles[j])), 16 * 5**8)
        pair_loss += 14 * mu[i]**4 * mu[j]**4 * (1 - overlap)
    assert 0 < self_loss + pair_loss <= target - actual
    norm = sum(m*m for m in mu)**4
    assert Fraction(target, norm) == Fraction(473957, 751689) < Fraction(3, 4)
    print("3|4 actual, certified deficit, CB:", actual/norm, (self_loss+pair_loss)/norm, Fraction(target, norm))

    # On 3|3, read one Alice bit and two Bob bits. Within each sector use
    # independently chosen scaled Gaussian-integer orthogonal columns.
    state = [(0, 0)] * 64
    for i, m in enumerate(mu):
        a, b = divmod(perm[i], 4)
        for flip_a, flip_b in product(range(2), repeat=2):
            # Residual Alice has two bits and residual Bob one; use 3I+4iX.
            ra = b ^ (flip_a * (1 + a))
            rb = a ^ flip_b
            index = (4*a + ra)*8 + 2*b + rb
            value = (3 if not flip_a else 4) * (3 if not flip_b else 4) * m
            phase = flip_a + flip_b + 2 * (b % 2) * flip_b
            dr, di = ((1, 0), (0, 1), (-1, 0), (0, -1))[phase % 4]
            state[index] = (dr*value, di*value)
    shuffled = [mu[perm.index(i)] for i in range(8)]
    block = cube_sum(shuffled, words)
    assert sum(r*r+s*s for r, s in state) == 25**2 * sum(m*m for m in mu)
    assert purity(state)/25**8 < block < target
    print("joint readout actual, label ceiling, CB:", purity(state)/25**8/norm, Fraction(block,norm), Fraction(target,norm))



def check_coarse_sectors(words):
    mu = list(range(8, 0, -1))
    four = list(cubes(4))
    target = cube_sum(mu, words)
    norm = sum(x*x for x in mu)**4
    count = 0
    for tail in combinations(range(1, 8), 3):
        selected = {0, *tail}
        a, b = [cube_sum([x for i, x in enumerate(mu) if (i in selected) == keep], four)
                for keep in (True, False)]
        slack = (target-a-b)**2 - 196*a*b
        assert target > a+b and slack != 0
        count += slack > 0
        if selected == {0, 1, 2, 7}:
            assert (a, b, slack) == (298861776, 6336720, 247866307527573504)
            ceiling = Fraction(a+b+14*43517852, norm)
            assert a*b < 43517852**2 and ceiling < Fraction(37,40)**8
    assert count == 14 and Fraction(15,16)**8 < Fraction(target,norm)
    # A dense one-sided unitary, with a complex non-Clifford frame on B.
    sites = [0, 1, 2, 8, 9, 12, 13, 3]
    den = 16 * 40001
    state = [(0, 0)] * 256
    for i, m in enumerate(mu):
        for x in range(16):
            re = den*(x == sites[i]) - 2
            im = 400
            state[16*x+i] = (3*m*re, 3*m*im)
            state[16*x+i+8] = (-4*m*im, 4*m*re)
    actual = purity(state) / ((den*5)**8 * norm)
    assert actual < Fraction(15,16)**8
    assert all(re*re+im*im > 0 for re, im in state)
    print("coarse split passes: 14/35; dense 4|4 physical check passed")


def check_equality(words):
    for r in (5, 6, 7, 8):
        allowed = [word for word in words if max(word) < r]
        planes = {tuple(sorted(set(word))) for word in allowed if len(set(word)) == 4}
        maps = {f for f in permutations(range(8), r)
                if all(f[a]^f[b]^f[c]^f[d] == 0 for a,b,c,d in planes)}
        affine = set()
        for a,b,c in permutations(range(1,8), 3):
            if a^b == c:
                continue
            linear = (0,a,b,a^b,c,a^c,b^c,a^b^c)
            for offset in range(8):
                affine.add(tuple(offset^x for x in linear[:r]))
        assert maps == affine
        constraints = set()
        for w in allowed:
            row = [0] * r
            for v, x in enumerate(w):
                row[x] += (-1) ** v.bit_count()
            row = tuple(t % 4 for t in row[1:])  # pin phase at zero
            if any(row):
                constraints.add(row)
        phases = {t for t in product(range(4),repeat=r-1)
                  if all(sum(a*b for a,b in zip(t,k)) % 4 == 0 for k in constraints)}
        clifford = set()
        for l in product(range(4),repeat=3):
            for q in product(range(2),repeat=3):
                table = []
                for x in range(1,r):
                    bits = [(x>>j)&1 for j in range(3)]
                    value = sum(a*b for a,b in zip(l,bits))
                    value += 2*sum(qj*bits[i]*bits[j] for qj,(i,j) in zip(q,combinations(range(3),2)))
                    table.append(value % 4)
                clifford.add(tuple(table))
        assert phases == clifford
        print("prefix, affine injections, phase tables:", r,len(maps),len(phases))


if __name__ == "__main__":
    words = list(cubes(8))
    check_rearrangement(words)
    check_readouts(words)
    check_coarse_sectors(words)
    check_equality(words)
