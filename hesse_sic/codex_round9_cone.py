"""Five-label rational cone recovery over Q(sqrt(-3)); the solver only proposes."""
from itertools import combinations
from fractions import Fraction as F
from math import lcm, sqrt
import warnings

import cvxpy as cp
import numpy as np

SCALE = 1 << 36
EYE = (1, 1, 1, 0, 0, 0, 0, 0, 0)
ZERO = (0,) * 9
PAIRS = list(combinations(range(5), 2))
TRIPLES = list(combinations(range(5), 3))
OFF = ((0, 1), (0, 2), (1, 2))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(k, a):
    return tuple(k*x for x in a)


def positive(h):
    a, b, c, x, y, u, v, s, t = h
    m = a*b - x*x - 3*y*y
    # 2 Re(h01 h12 conj(h02))
    triple = (x*s-3*y*t)*u + 3*(x*t+y*s)*v
    return (a > 0 and m > 0 and
            m*c - a*(s*s+3*t*t) - b*(u*u+3*v*v) + 2*triple > 0)


def rounded(mat, tr=None):
    h = [round(float(mat[i, i].real)*SCALE) for i in range(3)]
    if tr is not None:
        h[2] = tr-h[0]-h[1]
    for i, j in OFF:
        h.extend((round(float(mat[i,j].real)*SCALE),
                  round(float(mat[i,j].imag)*SCALE/sqrt(3))))
    return tuple(h)


class Cone:
    def __init__(self):
        p = cp.Parameter((4, 9))
        self.p = p
        terms = [[] for _ in range(5)]
        self.groups = []
        margin = cp.Variable()
        cons, masses = [], []
        for labels in TRIPLES + PAIRS:
            mass = cp.Variable()
            masses.append(mass)
            free = [cp.Variable((3, 3), hermitian=True) for _ in labels[:-1]]
            mats = free + [mass*np.eye(3)-sum(free)]
            cons.extend(x-margin*np.eye(3) >> 0 for x in mats)
            if len(labels) == 3:
                cons.extend(cp.real(cp.trace(x)) == mass for x in free)
            self.groups.append((labels, mass, free))
            for i, x in zip(labels, mats):
                terms[i].append(x)
        cons.append(sum(masses) == 1)
        for i in range(4):
            h = sum(terms[i])
            entries = [cp.real(h[j,j]) for j in range(3)]
            for j, k in OFF:
                entries.extend((cp.real(h[j,k]), cp.imag(h[j,k])))
            cons.append(cp.hstack(entries) == p[i])
        self.problem = cp.Problem(cp.Maximize(margin), cons)
        self.nsolve = self.hits = 0
        self.cache = []

    @staticmethod
    def fits(target, weights, fixed):
        # The remaining star successes are forced by the first four marginals.
        for t, w, f in zip(target, weights, fixed):
            delta = sub(t, f)
            if not positive(delta) or not positive(sub(scale(w,EYE), delta)):
                return False
        return True

    def certify(self, target):
        assert len(target) == 5 and tuple(map(sum,zip(*target))) == EYE
        t = [scale(SCALE,h) for h in target[:4]]
        # Clear exact target denominators once. All stored branch matrices are integers.
        den = lcm(*(F(x).denominator for h in t for x in h))
        tnum = [tuple(int(v*den) for v in h) for h in t]
        def fits(record):
            weights, fixed = record
            return self.fits(tnum, [w*den for w in weights], [scale(den,f) for f in fixed])
        for record in reversed(self.cache[-12:]):
            if fits(record):
                self.hits += 1
                return True
        if any(not positive(h) for h in target):
            return False
        value = np.array(target[:4],float)
        value[:,[4,6,8]] *= sqrt(3)
        self.p.value = value
        with warnings.catch_warnings():
            warnings.simplefilter("ignore",UserWarning)
            try:
                self.problem.solve(solver="CLARABEL")
            except cp.error.SolverError:
                return False
        self.nsolve += 1
        if self.problem.value is None or self.problem.value < 1.e-9:
            return False
        fixed = [ZERO]*4
        stars = [None]*4
        used = 0
        for labels, mass, variables in self.groups:
            q = round(float(mass.value)*SCALE)
            if labels == (3,4):
                q = SCALE-used  # last pair, forces total mass exactly
            used += q
            if len(labels) == 2 and labels[1] == 4:
                stars[labels[0]] = q
                continue
            mats = [rounded(v.value, q if len(labels)==3 else None) for v in variables]
            last = scale(q,EYE)
            for h in mats:
                last = sub(last,h)
            mats.append(last)
            if not all(positive(h) for h in mats):
                return False
            assert tuple(map(sum,zip(*mats))) == scale(q,EYE)
            if len(labels)==3:
                assert all(sum(h[:3])==q for h in mats)
            for i,h in zip(labels,mats):
                if i < 4:
                    fixed[i] = add(fixed[i],h)
        assert used==SCALE and all(w is not None for w in stars)
        record = (stars,fixed)
        if not fits(record):
            return False
        self.cache.append(record)
        return True
