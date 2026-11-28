"""Exact necessary selected-detector rank checks on the residual rail types.

For each hit prints (with --all) one or two three-input cuts and their normalized
determinants as (eta power, rho power): integer coefficient. Reads local inputs only.
"""
import itertools
import json
import sys
from collections import Counter

from codex_verify import ROOT, THREE, components, private_pair_test


def multiply(p, q):
    out = Counter()
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            out[i + k, j + l] += a * b
    return {key: a for key, a in out.items() if a}


def signed_sum(products):
    total = Counter()
    for sign, terms in products:
        term = {(0, 0): sign}
        for data in terms:
            term = multiply(term, data)
        total.update(term)
    return {key: a for key, a in total.items() if a}


def sign(perm):
    return (-1)**sum(a > b for a, b in itertools.combinations(perm, 2))


def gauge(columns):
    parent = list(range(12))
    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i
    extra = []
    entries = {}
    for j, rows in enumerate(columns):
        for i in rows:
            a, b = find(i), find(j + 6)
            if a == b:
                extra.append((i, j))
            else:
                parent[a] = b
            entries[i, j] = {(int(a == b), 0): 1}
    assert len(extra) <= 1
    det = signed_sum((sign(p), (entries.get((i, j), {}) for i, j in enumerate(p)))
                     for p in itertools.permutations(range(6)))
    assert det and all(j == 0 and i <= 1 for i, j in det)
    root = None
    if len(det) == 2:
        assert abs(det[0, 0]) == abs(det[1, 0]) == 1
        root = -det[0, 0] * det[1, 0]
    return entries, extra, root


def nowhere_zero(poly, root):
    # Certify a nonzero constant times rho^j eta^i (eta-root)^k.
    if not poly or len({j for _, j in poly}) != 1:
        return False
    top = max(i for i, _ in poly)
    low = min(i for i, _ in poly)
    if top == low:
        return True
    if root is None:
        return False
    from math import comb
    return all(a == poly[top, j] * comb(top - low, i - low) * (-root)**(top - i)
               for (i, j), a in poly.items()) and len(poly) == top - low + 1


def target_table(entries, side):
    values = {}
    for triple in THREE:
        complement = tuple(sorted(set(range(6)) - set(triple)))
        coeffs = Counter()
        for j, rows in enumerate((side, sorted(set(range(6)) - set(side)))):
            for perm in itertools.permutations(complement):
                term = {(0, j): 1}
                for r, k in zip(rows, perm):
                    term = multiply(term, entries.get((r, k), {}))
                coeffs.update(term)
        values[triple] = coeffs
    return values


def certificate(cols, side):
    entries, extra, root = gauge(cols)
    values = target_table(entries, side)
    minors = []
    for cut in THREE:
        pairs = list(itertools.combinations(sorted(set(range(6)) - set(cut)), 2))
        table = [[values[tuple(sorted((i, *pair)))] for pair in pairs] for i in cut]
        minor = signed_sum((sign(perm), (table[i][j] for i, j in enumerate(perm)))
                           for perm in itertools.permutations(range(3)))
        if nowhere_zero(minor, root):
            return extra, root, [(cut, minor)]
        minors.append((cut, minor))
    # On the six-cycle, a first cut forces rho = -1 if its minor vanishes.
    # Specialize another minor there and use det(M) != 0 for the remaining factor.
    first = None
    for cut, minor in minors:
        if len(minor) == 2:
            (i, j), (k, l) = sorted(minor)
            if i == k and l == j + 1 and minor[i, j] == minor[k, l]:
                first = cut, minor
                break
    if first is not None:
        for cut, minor in minors:
            at_minus_one = Counter()
            for (i, j), coefficient in minor.items():
                at_minus_one[i, 0] += (-1)**j * coefficient
            if nowhere_zero({k: v for k, v in at_minus_one.items() if v}, root):
                return extra, root, [first, (cut, minor)]
    return None


if __name__ == "__main__":
    supports = json.loads((ROOT / "railtypes.json").read_text())
    one, rho, er = {(0, 0): 1}, {(0, 1): 1}, {(1, 1): 1}
    expected = {(0, 1, 2): one, (0, 1, 3): one,
                (0, 2, 3): one | er, (1, 2, 3): one | rho}
    for j, k in ((2, 5), (3, 4), (4, 5)):
        expected[0, j, k] = er
        expected[1, j, k] = rho
    entries, extra, root = gauge(supports[307])
    assert extra == [(1, 1)] and root == 1
    assert {k: dict(v) for k, v in target_table(entries, (0, 2, 4)).items() if v} == expected
    expected = {(0, 1, 2): rho, (0, 1, 3): rho,
                (0, 2, 3): one | rho, (1, 2, 3): one}
    for j, k in ((2, 5), (3, 4), (4, 5)):
        for i in (0, 1):
            expected[i, j, k] = one
    entries, extra, root = gauge(supports[59])
    assert not extra and root is None
    assert {k: dict(v) for k, v in target_table(entries, (0, 2, 4)).items() if v} == expected
    counts = Counter()
    for i, cols in enumerate(supports):
        shape = tuple(map(len, components(cols)))
        if shape not in ((6,), (1, 5)) or private_pair_test(cols) != "open":
            continue
        tests = []
        for b, c in itertools.product((2, 3), (4, 5)):
            side = (0, b, c)
            if all(len(set(col) & set(side)) <= 1 and len(set(col) - set(side)) <= 1
                   for col in cols):
                tests.append((side, certificate(cols, side)))
        assert tests
        found = all(hit for _, hit in tests)
        counts[shape, found] += 1
        if "--all" in sys.argv or i in (307, 342, 332, 360, 361, 372):
            print(i, tests)
    assert sum(counts.values()) == 137
    assert not any(n for (_, found), n in counts.items() if not found)
    print("Before the two orbit exclusions, types with rank-3 certificate for all splits:", dict(counts))
