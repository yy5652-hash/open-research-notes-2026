"""Replay the two original seed-0 LP searches, then check their candidates exactly."""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations
from math import prod
from operator import xor

import numpy as np
from scipy.optimize import linprog

POINTS = set(range(7))
TRIPLES = list(combinations(range(7), 3))
QUADS = [sorted(POINTS-set(t)) for t in TRIPLES]
PAIR = list(combinations(range(7), 2))
CB = [reduce(xor, s) == 0 for s in QUADS]
ROWS = [[int(set(p) <= set(t)) for t in TRIPLES] for p in PAIR]
ROWS += [[int(set(t) <= set(s)) for t in TRIPLES] for s in combinations(range(7), 4)]
ROWS += [[int(j in t and i not in t) for t in TRIPLES] for i, j in permutations(range(7), 2)]
RHS = [1]*56 + [2]*42


def is_vertex(active_rows, support):
    # Full column rank modulo 101 implies full column rank over Q. Zero
    # coordinates already have their nonnegativity constraint active.
    pivots = {}
    for row in active_rows:
        r = [row[i] for i in support]
        for pivot in sorted(pivots):
            d = r[pivot]
            r = [(a-d*b) % 101 for a, b in zip(r, pivots[pivot])]
        if any(r):
            k = next(i for i, a in enumerate(r) if a)
            inv = pow(r[k], -1, 101)
            pivots[k] = [(v*inv) % 101 for v in r]
    return len(pivots) == len(support)


def certify(t, y):
    assert all(v >= 0 for v in y)
    totals = [sum(v for v, a in zip(y, row) if a) for row in ROWS]
    assert all(a <= b for a, b in zip(totals, RHS))
    active = [row for row, a, b in zip(ROWS, totals, RHS) if a == b]
    assert is_vertex(active, [i for i, v in enumerate(y) if v])
    costs = [prod(t[i] for i in s) for s in QUADS]
    base = sum(c for c, yes in zip(costs, CB) if yes)
    excess = sum(c*v for c, v in zip(costs, y)) - base
    assert excess > 0
    pairs = {p: sum(v for s, v in zip(QUADS, y) if set(p) <= set(s)) for p in PAIR}
    if max(pairs.values()) <= Fraction(7, 3):
        nu = pairs[0, 1] + pairs[0, 2] - 4
        g = (t[0]-t[1])*(t[2]-t[3])
        h, k, q = t[0]-t[1], t[1]-t[2], t[2]-t[3]
        R = k*k*(k*k + (h*h+q*q)/2)
        v = pairs[0, 1] - 2
        payment = g*g*nu/12 + R*v/4
        print('defect / required', float(payment/(168*excess)), 'nu,v', nu, v)
        assert nu > 0 and v > 0 and payment > 168*excess
    return excess/base, max(pairs.values())


def replay(probe):
    rng = np.random.default_rng(0)
    results = []
    for trial in range(4000 if probe else 2000):
        mode = 2 if probe else trial % 4
        if mode == 2:
            t = np.exp(rng.normal(0, 3, 7))
        elif mode == 1:
            t = rng.random(7)**4
        elif mode == 0:
            t = rng.random(7)
        else:
            t = 1+0.01*rng.random(7)
        t = np.sort(t)[::-1]
        t = t/t.sum()
        cost = np.array([np.prod(t[s]) for s in QUADS])
        res = linprog(-cost, A_ub=ROWS, b_ub=RHS, bounds=(0, None), method='highs')
        if not res.success:
            raise ValueError(res.message)
        if -res.fun <= (1+1e-9)*sum(c for c, yes in zip(cost, CB) if yes):
            continue
        y = [Fraction(float(v)).limit_denominator(10000) for v in res.x]
        ratio, pair = certify([Fraction(float(p)) for p in t], y)
        results.append((trial, ratio, pair))
        if trial == (2542 if probe else 1014):
            # A more convenient strictly ordered, integer probability ray.
            ray = (33317,1319,743,135,133,109,100) if probe else (8675,1446,173,140,126,125,100)
            r, _ = certify([Fraction(v) for v in ray], y)
            print('integer ray', trial, 'relative excess', r)
            print('support (four times y):', ' '.join(''.join(map(str, z))+'='+str(4*v)
                  for z, v in zip(TRIPLES, y) if v))
    print('lp_probe' if probe else 'fano_lp', 'pair caps', dict(Counter(a[2] for a in results)),
          'max (trial, percent)', max(((i, 100*float(r)) for i, r, _ in results), key=lambda a:a[1]))
    print('candidate trial indices', [x[0] for x in results])


if __name__ == '__main__':
    replay(False)
    replay(True)
