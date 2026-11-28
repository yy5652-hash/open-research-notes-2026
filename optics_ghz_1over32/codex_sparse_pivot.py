"""Exact sparse-pivot certificates. Run with project Python and -B. Standard library only."""
from collections import Counter
from itertools import combinations, permutations
import json

from codex_rank_filter import ROOT, gauge, target_table
from codex_verify import components


class Poly(dict):
    """Sparse integral Laurent polynomials in (eta, rho, B, u)."""

    def __add__(self, other):
        result = Counter(self)
        result.update(as_poly(other))
        return Poly({k: a for k, a in result.items() if a})

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -a for k, a in self.items()})

    def __sub__(self, other):
        return self + (-as_poly(other))

    def __rsub__(self, other):
        return as_poly(other) + (-self)

    def __mul__(self, other):
        result = Counter()
        for k, a in self.items():
            for l, b in as_poly(other).items():
                result[tuple(i + j for i, j in zip(k, l))] += a * b
        return Poly({k: a for k, a in result.items() if a})

    __rmul__ = __mul__

    def __truediv__(self, other):
        # Only inverses of signed unit monomials arise in the three U-column rescalings.
        (powers, coefficient), = other.items()
        assert abs(coefficient) == 1 and powers[3] == 0
        return self * Poly({tuple(-i for i in powers): coefficient})


def as_poly(x):
    if isinstance(x, Poly):
        return x
    return Poly({(0, 0, 0, 0): x} if x else {})


def unit(p, excluded):
    """Sufficient certificates for being nowhere zero in the entire admissible chart."""
    if len(p) == 1:
        return next(iter(p))[3] == 0
    if len(p) == 2 and excluded == 1:
        (a, c), (b, d) = sorted(p.items())
        return a[3] == 0 and b == (a[0] + 1, *a[1:]) and c == -d
    return False


E, R, B, U = [Poly({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]
PIVOTS = {1: (3, (0, 1, 2)), 10: (5, (0, 1, 2)), 13: (4, (0, 1, 2)),
          14: (4, (0, 1, 2)), 17: (5, (0, 1, 2)), 258: (5, (1, 2, 4)),
          264: (0, (1, 2, 3)), 269: (5, (1, 2, 3)), 278: (5, (1, 3, 4)),
          305: (5, (0, 1, 4)), 306: (3, (0, 1, 2)),
          310: (5, (0, 1, 3)), 315: (4, (0, 1, 2)), 342: (5, (0, 1, 2))}
MISSING_EDGE = {15: (5, (0, 1, 3)), 58: (3, (0, 1, 2)), 60: (4, (0, 1, 5)),
                64: (5, (0, 1, 2)), 65: (5, (0, 1, 2)), 68: (4, (0, 1, 2))}


def missing_edge_check(columns, representative):
    k, us = MISSING_EDGE[representative]
    vs = sorted(set(range(6)) - set(us) - {k})
    entries, _, excluded = gauge(columns)
    table = target_table(entries, (0, 2, 4))
    def cf(*indices):
        return Poly({(i, j, 0, 0): n for (i, j), n in table[tuple(sorted(indices))].items()})
    assert not cf(k, *vs) and not any(cf(k, i, j) for i in us for j in vs)
    pairs = list(combinations(us, 2))
    m, p, q = [[cf(j, *pair) for pair in pairs] for j in [k, *vs]]
    assert sum(bool(f) for f in m) == sum(unit(f, excluded) for f in m) == 2
    minors = [p[i]*q[j]-q[i]*p[j] for i, j in combinations(range(3), 2)]
    if any(unit(f, excluded) for f in minors):
        return
    # A rank-one restriction on span(us) would fill all three triangle edges.
    # The parallel alternative forces the repeated-column table in the report.
    one, zero = as_poly(1), as_poly(0)
    assert m == [R, R, zero] and p == q == [zero, one, one]
    assert [cf(*vs, j) for j in us] == [one, one, zero]


def pivot_data(columns, representative, eta=None, b=B, u=U):
    k, group = PIVOTS[representative]
    others = tuple(sorted(set(range(6)) - set(group) - {k}))
    entries, _, excluded = gauge(columns)
    table = target_table(entries, (0, 2, 4))
    def coefficient(*indices):
        terms = table[tuple(sorted(indices))]
        if eta is None:
            return Poly({(i, j, 0, 0): n for (i, j), n in terms.items()})
        return sum((Poly({(0, j, 0, 0): n * eta**i}) for (i, j), n in terms.items()), as_poly(0))

    assert not coefficient(k, *others)
    assert not any(coefficient(k, i, j) for i in group for j in others)
    pairs = list(combinations(group, 2))
    m01, m02, m12 = (coefficient(k, *pair) for pair in pairs)
    assert all(unit(m, excluded) for m in (m01, m02, m12))
    scale = dict(zip(group, (as_poly(1), m02/m12, m01/m12)))

    def normalized(*indices):
        result = coefficient(*indices)
        for j in indices:
            result *= scale.get(j, 1)
        return result

    inner = [normalized(k, *pair) for pair in pairs]
    assert inner[0] == inner[1] == inner[2]
    p, q = [[normalized(v, *pair) for pair in pairs] for v in others]
    h = [normalized(*others, i) for i in group]
    # h != 0 excludes a one-coordinate pivot when a V-column is radical.
    assert any(unit(f, excluded) for f in h)
    minors = [p[a]*q[c]-p[c]*q[a] for a, c in combinations(range(3), 2)]
    different = any(unit(f, excluded) for f in minors)
    different |= any(unit(f-g, excluded) for f, g in combinations(minors, 2))
    if representative in (264, 306):
        # The parallel alternative is ruled out by the separate repeated-column
        # lemma, whose full assumptions are precisely the equalities below.
        assert p == q and not p[0] and h == [p[1], p[2], as_poly(0)]
        assert all(unit(f, excluded) for f in (p[1], p[2], p[1]-p[2]))
    elif not different:
        # Proportional nonzero V-columns cannot have one identically zero table and
        # a guaranteed nonzero entry in the other; unequal entries also exclude dim U=1.
        assert (not any(p) and any(unit(f, excluded) for f in q)) or (
            not any(q) and any(unit(f, excluded) for f in p))
        assert any(unit(f-g, excluded) for values in (p, q) for f, g in combinations(values, 2))

    result = {}
    for s, pv, qv in ((others[0], p, q), (others[1], q, p)):
        b1, b2, ell = pv[2]-pv[1], pv[2]-pv[0], pv[0]+pv[1]-pv[2]
        result[s] = [
            b*(qv[0]-qv[1])-(b1-b2)*h[0],
            b*(qv[2]-qv[1])-b1*h[2],
            b*(qv[2]-qv[0])-b2*h[1],
            h[1]-h[0]-b1*u,
            h[2]-h[0]-b2*u,
            3*(b*qv[0]-(b1+ell)*h[0])+u*(b*normalized(*group)-(b1+b2)*ell-b1*b2)]
    return result, excluded


def canonical(columns):
    return min(tuple(sorted(tuple(sorted(p[r] for r in col)) for col in columns))
               for p in permutations(range(6)))


def main():
    supports = json.loads((ROOT/'railtypes.json').read_text())
    reps = sorted(set(PIVOTS) | set(MISSING_EDGE))
    rep_keys = {canonical(supports[i]): i for i in reps}
    groups = {i: [] for i in reps}
    for j, columns in enumerate(supports):
        if tuple(map(len, components(columns))) not in ((1, 5), (6,)):
            continue
        rep = rep_keys.get(canonical(columns))
        if rep is None:
            continue
        # Both component shapes have one legal unordered color split. Check each
        # against the physical qubit pairs directly, before quotienting by all rails.
        admissible = [side for side in ((0, a, b) for a in (2, 3) for b in (4, 5))
                      if all(len(set(c) & set(side)) <= 1 and len(set(c)-set(side)) <= 1
                             for c in columns)]
        assert admissible == [(0, 2, 4)]
        groups[rep].append(j)

    for rep in reps:
        if rep in MISSING_EDGE:
            missing_edge_check(supports[rep], rep)
            print(rep, 'zero', groups[rep])
            continue
        data, excluded = pivot_data(supports[rep], rep)
        for s, eq in data.items():
            if any(unit(f, excluded) for f in eq):
                continue
            if rep == 310 and s == 2:
                assert eq[0] == B*E+1 and eq[2] == -E*(B+E)
                assert eq[3] == -(U-1)*(E-1) and excluded == 1
                # E^2=1, E!=1, hence E=-1 and B=u=1.
                special, _ = pivot_data(supports[rep], rep, eta=-1, b=as_poly(1), u=as_poly(1))
                assert special[s][5] == -3*R
            elif rep == 342 and s == 4:
                assert eq[1] == R*(B+R) and eq[2] == R*(B+E*E*R)
                assert excluded == 1  # E^2=1 implies E=-1.
            else:
                raise AssertionError((rep, s, eq))
        print(rep, 'eta=-1 only' if rep == 342 else 'zero', groups[rep])
    print('Zero types:', sum(len(g) for rep, g in groups.items() if rep != 342))
    print('Type 342 orbit:', len(groups[342]))


if __name__ == '__main__':
    main()
