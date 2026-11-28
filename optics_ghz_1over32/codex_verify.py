"""Exact checks for the two-triple proof; numerical queue2 ranking is separate.

Run with --rank to print all 326 originally open types in screening priority order.
Only reads existing inputs. Uses the Python standard library.
"""

import argparse
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
THREE = tuple(itertools.combinations(range(6), 3))
PATTERNS = tuple(itertools.combinations_with_replacement(range(6), 3))


def components(columns):
    parts = [{i} for i in sorted(set().union(*columns))]
    for col in columns:
        touched = [part for part in parts if part.intersection(col)]
        parts = [part for part in parts if part not in touched]
        parts.append(set.union(*touched))
    return sorted(parts, key=lambda part: (len(part), min(part)))


def two_triple_test(columns, groups):
    """Test every physical split using the stated grouping, independently of screening."""
    if len(groups) == 2:
        left, right = groups
    else:
        left = groups[-1]
        right = set(range(6)) - left
    verdicts = set()
    count = 0
    for second, third in itertools.product((2, 3), (4, 5)):
        side = {0, second, third}
        if any(len(side.intersection(col)) > 1 or len(set(col) - side) > 1
               for col in columns):
            continue
        count += 1
        regular = True
        for block in (left, right):
            colors = sorted((block & side, block - side), key=len)
            assert list(map(len, colors)) == [1, 2]
            center, = colors[0]
            sizes = sorted(sum(r in col for col in columns) for r in colors[1])
            assert sizes[0] == 1
            regular &= sizes == [1, 2] and sum(center in col for col in columns) == 3
        verdicts.add("bound" if regular else "zero")
    assert count and len(verdicts) == 1
    return verdicts.pop()


def four_block_test(columns, groups):
    block = groups[-1]
    results = set()
    for second, third in itertools.product((2, 3), (4, 5)):
        side = {0, second, third}
        if any(len(side.intersection(col)) > 1 or len(set(col) - side) > 1
               for col in columns):
            continue
        parts = sorted((side & block, block - side), key=len)
        degree = lambda rail: sum(rail in col for col in columns)
        if len(parts[0]) == 1:
            private = all(degree(r) == 1 for r in parts[1])
            results.add("star" if private else "zero")
        else:
            small_dense = sum(len(col) == 2 and set(col).isdisjoint(block)
                              for col in columns) == 2
            signatures = sorted(sorted(degree(r) for r in part) for part in parts)
            results.add("four" if small_dense and signatures == [[1, 3], [2, 2]]
                        else "zero")
    assert len(results) == 1
    return results.pop()


def private_pair_test(columns):
    decisions = set()
    for second, third in itertools.product((2, 3), (4, 5)):
        side = {0, second, third}
        other = set(range(6)) - side
        if any(len(side.intersection(col)) > 1 or len(other.intersection(col)) > 1
               for col in columns):
            continue
        groups = []
        for color in (side, other):
            private = [r for r in color if sum(r in col for col in columns) == 1]
            if len(private) != 2:
                break
            indices = {j for j, col in enumerate(columns) if set(private) & set(col)}
            center, = color - set(private)
            groups.append((indices, center))
        if len(groups) < 2:
            decisions.add("open")
            continue
        (x, c), (y, d) = groups
        z = set(range(6)) - x - y
        assert len(x) == len(y) == len(z) == 2
        attached = all(d in columns[j] for j in x | z) and all(
            c in columns[j] for j in y | z)
        decisions.add("private" if attached else "zero")
    assert len(decisions) == 1
    return decisions.pop()


def det(rows):
    size = len(rows)
    total = 0
    for perm in itertools.permutations(range(size)):
        sign = (-1) ** sum(perm[i] > perm[j] for i, j in
                           itertools.combinations(range(size), 2))
        total += sign * math.prod(row[k] for row, k in zip(rows, perm))
    return total


def support_orbit(columns):
    """Forget the physical qubit pairing but retain all rail/input incidences."""
    return {tuple(sorted(tuple(sorted(p[i] for i in col)) for col in columns))
            for p in itertools.permutations(range(6))}


def check_four_block():
    # Enumerate the ten lines in II. Test both rail-factor rows from each
    # assignment directly, including the complement index in equation (4).
    cases = []
    for i in range(4):
        a = tuple(int(j == i) for j in range(4))
        b = tuple(1 - value for value in a)
        cases.append((tuple(v - u for u, v in zip(a, b)), a, b, 2))
    for i, j in itertools.combinations(range(4), 2):
        q = tuple(int(k == i) - int(k == j) for k in range(4))
        b = tuple(int(k not in (i, j)) for k in range(4))
        cases.append((q, q, b, -1))
    for w, a, b, scale in cases:
        for i, j in itertools.combinations(range(4), 2):
            k, l = sorted(set(range(4)) - {i, j})
            assert w[k] + w[l] == scale * (a[i] * b[j] + a[j] * b[i])
    connected = 0
    for (p, a, b, _), (q, c, d, _) in itertools.combinations(cases, 2):
        rows = a, b, c, d
        cols = [tuple(i for i in range(4) if rows[i][j]) for j in range(4)]
        if det(rows) == 0 or not any(len(part) == 4 for part in components(cols)):
            continue
        connected += 1
        assert p.count(-1) == 1 and p.count(1) == 3 and q[p.index(-1)] == 0
        def mixed(u, v):
            return [sum(u[i] * v[j] for i, j, k in itertools.permutations(t))
                    for t in itertools.combinations(range(4), 3)]
        assert mixed(p, q) == [0] * 4
        pp, qq = mixed(p, p), mixed(q, q)
        assert any(pp[i]*qq[j] != pp[j]*qq[i]
                   for i, j in itertools.combinations(range(4), 2))
    assert connected == 12
    print("Four-block algebra: 10 lines, 45 pairs, 12 invertible connected pairs")


def check_local_identity():
    # Each side after substituting Z = 1-X-Y has degree at most four in
    # each variable. This grid gives an exact polynomial identity check.
    for x, y in itertools.product(range(5), repeat=2):
        z = 1 - x - y
        assert (x + 4*y - 9*x*y - 27*x*y*y*z ==
                (3*y - 1)**2 * (1 + (3*y - 1)*z) + 27*y*y*z*z)
    print("Sharp three-block local bound: exact polynomial identity")


def census_and_queue(full):
    supports = json.loads((ROOT / "railtypes.json").read_text())
    excluded = support_orbit(supports[307]) | support_orbit(supports[59])
    orbit_ids = [i for i, cols in enumerate(supports)
                 if tuple(sorted(tuple(sorted(col)) for col in cols)) in excluded]
    assert orbit_ids == [59, 62, 212, 236, 307, 308, 330, 332]
    old = set()
    for name in ("block_types.json", "zero_types.json"):
        old.update(json.loads((ROOT / name).read_text()))
    shapes, classes = {}, defaultdict(list)
    for i, cols in enumerate(supports):
        groups = components(cols)
        shapes[i] = tuple(map(len, groups))
        if shapes[i] in ((3, 3), (1, 2, 3), (1, 1, 1, 3)):
            assert i not in old
            classes[two_triple_test(cols, groups)].append(i)
        if shapes[i] in ((2, 4), (1, 1, 4)):
            assert i not in old
            classes[four_block_test(cols, groups)].append(i)
        if shapes[i] in ((6,), (1, 5)):
            verdict = private_pair_test(cols)
            if i in orbit_ids:
                assert verdict == "open" and shapes[i] == (6,)
                verdict = "zero"
            if verdict != "open":
                classes[verdict].append(i)
    assert len(supports) == 373 and len(old) == 47
    assert classes["bound"] == [320, 322, 347, 364, 366]
    assert classes["four"] == [318, 319, 324, 344, 363, 369]
    new = set(itertools.chain.from_iterable(classes.values()))
    assert len(new) == 197 and len(classes["zero"]) == 183
    assert classes["private"] == [303, 333]
    print("Newly covered shapes:", dict(Counter(shapes[i] for i in sorted(new))))
    print("Allowed full-support pairs:", classes["bound"])
    print("Remaining candidates within (2,4) / unbalanced (1,1,4):",
          classes["four"], classes["star"])
    print("Other new types with zero probability:", len(classes["zero"]))
    print("Remaining shapes:", dict(Counter(shapes[i] for i in shapes if i not in old | new)))
    records = [json.loads(line) for line in (ROOT / "logs/type_screen.jsonl").read_text().splitlines()]
    assert sorted(r["type"] for r in records) == list(range(len(supports)))
    ranked = []
    for row in records:
        i = row["type"]
        assert row["S"] == supports[i]
        if i in old:
            continue
        def priority(values):
            inf, det = values
            if inf <= 1e-10 and det > 1e-3:
                return 0, -det, max(0., inf)
            if det > 1e-3:
                return 1, max(0., inf), -det
            return 2, -det, max(0., inf)
        variant, values = min(row["best"].items(), key=lambda item: priority(item[1]))
        ranked.append((priority(values), i, variant, *values))
    ranked.sort()
    pending = [row for row in ranked if row[1] not in new]
    print("Priority tier counts (original 326 / still open):",
          sorted(Counter(r[0][0] for r in ranked).items()),
          sorted(Counter(r[0][0] for r in pending).items()))
    for label, which in (("Remaining", pending),
                         ("(3,3)", [r for r in ranked if shapes[r[1]] == (3, 3)])):
        print(label, "first six (ID, infidelity, normalized determinant):",
              [(i, "%.3g" % inf, "%.3g" % det) for _, i, _, inf, det in which[:6]])
    if full:
        for key, i, v, inf, det in ranked:
            print(f"{i:3}  tier={key[0]}  shape={shapes[i]}  O={v}  "
                  f"inf={inf:.12g}  det={det:.12g}  {'covered' if i in new else 'open'}")


def permanents3(matrix, rows):
    return {cols: sum(math.prod(matrix[r][j] for r, j in zip(rows, p))
                      for p in itertools.permutations(cols)) for cols in THREE}


def check_representative():
    """Direct Fock amplitudes, using integer entries and rational squared scales.

    The physical rails are grouped left/right. Pair each left rail with the
    corresponding right rail. Within each group signal rows are leaf, centre, leaf.
    """
    leaf, center, other = (1, 2, 1), (1, 0, 1), (1, 0, -1)
    bright, dark = (1, -1, 1), other
    zero = (0, 0, 0)
    local = (leaf, center, other)
    signal = [s + zero for s in local] + [zero + s for s in local]
    detector = [v + tuple(s * a for a in v) for v in (bright, dark) for s in (1, -1)]
    detector += [zero + zero] * 2
    signal_scale = [Q(1, 12), Q(1, 4), Q(1, 4)] * 2
    detector_scale = [Q(1, 12)] * 2 + [Q(1, 8)] * 2 + [Q(1)] * 2
    column_scale = (1, 2, 1) * 2
    for i in range(6):
        for j in range(6):
            dot = sum(row[i] * row[j] * sq for row, sq in
                      zip(signal + detector, signal_scale + detector_scale))
            assert dot == (Q(1, column_scale[i]) if i == j else 0)
    # Rail type independent of nonzero row and column rescalings. Cofactor
    # support of the local 3x3 integer matrix is the support of A^{-T}.
    def cofactor(i, j):
        a, b = [k for k in range(3) if k != i]
        c, d = [k for k in range(3) if k != j]
        return local[a][c] * local[b][d] - local[a][d] * local[b][c]
    assert [sum(bool(cofactor(i, j)) for j in range(3)) for i in range(3)] == [1, 3, 2]
    complements = {s: tuple(i for i in range(6) if i not in s) for s in THREE}
    signal_perms = {s: permanents3(signal, s) for s in PATTERNS}
    accepted = {}
    for t in PATTERNS:
        det_perms = permanents3(detector, t)
        states = {}
        for s, table in signal_perms.items():
            integer = sum(a * det_perms[complements[j]] for j, a in table.items())
            if integer:
                prob = Q(integer**2 * math.prod(column_scale))
                for indices, squares in ((s, signal_scale), (t, detector_scale)):
                    prob *= math.prod(squares[i] for i in indices)
                    prob /= math.prod(math.factorial(n) for n in Counter(indices).values())
                states[s] = prob
        if len(states) == 2:
            first, second = states
            if (set(first) | set(second) == set(range(6))
                and {i % 3 for i in first} == {0, 1, 2}
                and {i % 3 for i in second} == {0, 1, 2}
                and states[first] == states[second]):
                # Every entry is real, so equal nonzero magnitudes imply relative sign ±.
                accepted[t] = 2 * states[first]
    assert accepted == {(0, 1, 2): Q(1, 108), (0, 1, 3): Q(1, 108)}
    assert sum(accepted.values()) == Q(1, 54)
    print("Exact representative:", accepted, "total", sum(accepted.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", action="store_true")
    census_and_queue(parser.parse_args().rank)
    check_local_identity()
    check_four_block()
    check_representative()
