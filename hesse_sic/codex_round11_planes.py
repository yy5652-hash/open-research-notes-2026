"""Exact replay for three orthogonal pairs in the three qutrit coordinate planes."""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, sqrt
from time import monotonic
import warnings

import cvxpy as cp
import numpy as np

from codex_round9_cone import EYE, OFF, SCALE, ZERO, add, positive, rounded, scale, sub

LABELS = 6
EDGES = ((0, 1), (1, 2), (2, 0))
TRIPLES = tuple(combinations(range(LABELS), 3))
PAIRS = tuple(combinations(range(LABELS), 2))


def intersections(lines):
    vertices = set()
    for (a, b, d), (c, e, f) in combinations(lines, 2):
        det = a*e-b*c
        if det:
            x, y = (d*e-b*f)/det, (a*f-d*c)/det
            if all(p*x+q*y <= r for p, q, r in lines):
                vertices.add((x, y))
    return tuple(sorted(vertices))


def meridian():
    # Five supporting half-planes enclose the entire unit quadrant.
    lines = [(F(-1), F(0), F(0)), (F(0), F(-1), F(0)), (F(1), F(1), F(99, 70))]
    for t in (F(1, 13), F(6, 25)):
        c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        lines.extend(((c, s, F(1)), (s, c, F(1))))
    assert all(d > 0 and d*d >= a*a+b*b for a, b, d in lines[2:])
    vertices = intersections(lines)
    assert len(vertices) == 7 and vertices[0] == (0, 0)
    return vertices[1:]


def phases():
    # A pair (x, y) represents x + i sqrt(3) y. This polygon encloses
    # x^2 + 3 y^2 <= 1 and is invariant under y -> -y.
    t = F(2, 27)
    c, s = (1-3*t*t)/(1+3*t*t), 2*t/(1+3*t*t)
    directions = ((F(1), F(0), F(1)), (c, s, F(1)), (c, -s, F(1)),
                  (F(1), F(1, 3), F(97, 84)))
    lines = set()
    for a, b, d in directions:
        for _ in range(6):
            lines.add((a, 3*b, d))
            a, b = (a-3*b)/2, (a+b)/2
    assert all(d > 0 and d*d >= a*a+b*b/3 for a, b, d in lines)
    vertices = intersections(lines)
    assert len(vertices) == 24 and all(y and (x, -y) in vertices for x, y in vertices)
    return tuple(sorted(p for p in vertices if p[1] > 0))


def controls(t, meridians, phase):
    effects = []
    for edge, (x, z) in enumerate(meridians):
        i, j = EDGES[edge]
        re, im = phase if edge == 2 else (1, 0)
        if i > j:
            im = -im
        k = 3+2*OFF.index(tuple(sorted((i, j))))
        for sign in (1, -1):
            block = [(1-t)/6]*3 + [F(0)]*6
            block[i] += t*(1+sign*z)/4
            block[j] += t*(1-sign*z)/4
            block[k] = t*sign*x*re/4
            block[k+1] = t*sign*x*im/4
            effects.append(tuple(block))
    return effects


class Cone:
    """Propose witnesses with floating arithmetic and recover integer branches."""

    def __init__(self):
        self.targets = cp.Parameter((LABELS-1, 9))
        margin = cp.Variable()
        terms = [[] for _ in range(LABELS)]
        self.groups = []
        constraints = []
        for labels in TRIPLES + PAIRS:
            mass = cp.Variable()
            free = [cp.Variable((3, 3), hermitian=True) for _ in labels[:-1]]
            blocks = free + [mass*np.eye(3)-sum(free)]
            constraints.extend(block-margin*np.eye(3) >> 0 for block in blocks)
            if len(labels) == 3:
                constraints.extend(cp.real(cp.trace(block)) == mass for block in free)
            self.groups.append((labels, mass, free))
            for i, block in zip(labels, blocks):
                terms[i].append(block)
        constraints.append(sum(mass for _, mass, _ in self.groups) == 1)
        for i in range(LABELS-1):
            h = sum(terms[i])
            entries = [cp.real(h[j, j]) for j in range(3)]
            for j, k in OFF:
                entries.extend((cp.real(h[j, k]), cp.imag(h[j, k])))
            constraints.append(cp.hstack(entries) == self.targets[i])
        self.problem = cp.Problem(cp.Maximize(margin), constraints)

    def propose(self, targets):
        if not all(positive(h) for h in targets):
            return None
        target_float = np.array(targets[:-1], dtype=float)
        target_float[:, [4, 6, 8]] *= sqrt(3)
        self.targets.value = target_float
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            try:
                margin = self.problem.solve(solver="CLARABEL")
            except cp.error.SolverError:
                return None
        if margin is None or margin < 1e-9:
            return None
        den = lcm(SCALE, *(v.denominator for h in targets for v in h))
        factor = den//SCALE
        exact_targets = [tuple(int(den*v) for v in h) for h in targets]
        used = 0
        fixed = [ZERO]*LABELS
        branches = []
        stars = []
        for labels, mass, free in self.groups:
            q = round(float(mass.value)*SCALE) if labels != (4, 5) else SCALE-used
            used += q
            if len(labels) == 2 and labels[-1] == LABELS-1:
                stars.append((labels, q*factor))
                continue
            blocks = [scale(factor, rounded(v.value, q if len(labels)==3 else None))
                      for v in free]
            last = sub(scale(q*factor, EYE), tuple(map(sum, zip(*blocks))))
            blocks.append(last)
            for i, block in zip(labels, blocks):
                fixed[i] = add(fixed[i], block)
            branches.append((labels, q*factor, blocks))
        for labels, q in stars:
            i, _ = labels
            block = sub(exact_targets[i], fixed[i])
            branches.append((labels, q, [block, sub(scale(q, EYE), block)]))
        return den, branches


def verify(targets, witness):
    if witness is None:
        return False
    den, branches = witness
    marginals = [ZERO]*LABELS
    total_mass = 0
    for labels, mass, blocks in branches:
        if (mass <= 0 or len(labels) != len(blocks) or
                tuple(map(sum, zip(*blocks))) != scale(mass, EYE) or
                not all(positive(h) for h in blocks)):
            return False
        if len(labels) == 3 and any(sum(h[:3]) != mass for h in blocks):
            return False
        for i, block in zip(labels, blocks):
            marginals[i] = add(marginals[i], block)
        total_mass += mass
    return total_mass == den and all(scale(den, t) == f for t, f in zip(targets, marginals))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--visibility", type=F, default=F(83, 100))
    args = parser.parse_args()
    if not __debug__ or not 0 < args.visibility <= 1:
        raise SystemExit("Run with assertions enabled and visibility in (0,1].")
    started = monotonic()
    vertex_set, phase_set = meridian(), phases()
    cone = Cone()
    indices_set = product(range(len(vertex_set)), repeat=3)
    for count, (indices, phase) in enumerate(product(indices_set, phase_set), 1):
        target = controls(args.visibility, tuple(vertex_set[i] for i in indices), phase)
        assert tuple(map(sum, zip(*target))) == EYE and all(sum(h[:3]) == F(1, 2) for h in target)
        if not verify(target, cone.propose(target)):
            raise SystemExit(f"Uncertified at {args.visibility}: control {count}, {indices}, {phase}")
    print(f"PASS: {count} exact six-label controls at {args.visibility}, {monotonic()-started:.1f} s")


if __name__ == "__main__":
    main()
