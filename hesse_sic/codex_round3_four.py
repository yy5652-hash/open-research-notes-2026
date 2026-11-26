"""Exact rational branch-and-bound for rank-one four-outcome qutrit POVMs.

HiGHS only selects candidate rational PVM columns. A successful test reconstructs
and checks the conic combination over Q. See CODEX_ROUND3.md for the chart.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd
from time import monotonic

from flint import fmpq as Q, fmpq_mat
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog

UPPER = list(combinations_with_replacement(range(3), 2))
PARTITIONS = [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]
T = Q(5, 6)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


@lru_cache(maxsize=8192)
def quadratic(x, y):
    s = 1 + dot(x, y)
    cols = [tuple(int(i == j)*s - x[i]*y[j] - y[i]*x[j]
                  for i in range(3)) for j in range(3)]
    cols.append(tuple(a+b for a, b in zip(x, y)))
    return s, cols


def control(points):
    """Unnormalised symmetric four-linear blossom in (1,x)."""
    mass = Q(0)
    effects = [[Q(0) for _ in UPPER] for _ in range(4)]
    for a, b, c, d in PARTITIONS:
        s, left = quadratic(points[a], points[b])
        t, right = quadratic(points[c], points[d])
        mass += s*t/3
        for j, (u, v) in enumerate(zip(left, right)):
            noise = (1-T)*dot(u, v)/3
            for k, (m, n) in enumerate(UPPER):
                effects[j][k] += (T*(u[m]*v[n] + v[m]*u[n])/2
                                  + int(m == n)*noise)/3
    assert all(sum(e[k] for e in effects) == int(m == n)*mass
               for k, (m, n) in enumerate(UPPER))
    return [mass] + sum(effects[:3], [])


def rotation_basis(q):
    """Integer quaternion gives a rational orthonormal frame."""
    w, x, y, z = q
    s = dot(q, q)
    rows = [[s-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
            [2*(x*y+w*z), s-2*(x*x+z*z), 2*(y*z-w*x)],
            [2*(x*z-w*y), 2*(y*z+w*x), s-2*(x*x+y*y)]]
    cols = list(zip(*rows))
    assert all(dot(cols[i], cols[j]) == (i == j)*s*s
               for i in range(3) for j in range(3))
    return tuple(sorted(tuple(Q(col[i]*col[j], s*s) for i, j in UPPER)
                        for col in cols))


class PVMLibrary:
    def __init__(self, height):
        bases = set()
        for q in product(range(-height, height+1), repeat=4):
            if q[0] < 0 or gcd(*q) != 1:
                continue
            bases.add(rotation_basis(q))
        self.cols = []
        for basis in sorted(bases):
            for labels in permutations(range(4), 3):
                zero = (Q(0),)*6
                dest = [zero]*4
                for p, j in zip(basis, labels):
                    dest[j] = p
                self.cols.append((Q(1), *dest[0], *dest[1], *dest[2]))
        # Repeated labels allow traces on either side of one at blossom controls.
        for j in range(4):
            self.cols.append((Q(1), *(Q(i == j and m == n)
                                      for i in range(3) for m, n in UPPER)))
        self.matrix = np.array([[float(v.p)/float(v.q) for v in col]
                                for col in self.cols]).T.copy()
        self.used = set()

    def certify(self, rhs):
        b = np.array([float(v.p)/float(v.q) for v in rhs])
        previous = sorted(self.used)
        sets = [previous, None] if len(previous) >= 19 else [None]
        for indices in sets:
            mat = self.matrix if indices is None else self.matrix[:, indices]
            res = linprog(np.zeros(mat.shape[1]), A_eq=mat, b_eq=b,
                          method="highs-ds")
            if not res.success:
                continue
            support = np.flatnonzero(res.x > 1e-10)
            picked = [int(i) if indices is None else indices[i] for i in support]
            if len(picked) > 19 or not picked:
                continue
            # Select independent rows numerically. All subsequent tests are exact.
            rows = list(map(int, qr(self.matrix[:, picked].T, pivoting=True,
                                    mode='economic')[2][:len(picked)]))
            a = fmpq_mat([[self.cols[j][i] for j in picked] for i in rows])
            try:
                coeff = a.solve(fmpq_mat([[rhs[i]] for i in rows]))
            except ZeroDivisionError:
                continue
            if any(q < 0 for q in coeff.entries()):
                continue
            full = fmpq_mat([list(self.cols[j]) for j in picked]).transpose()
            if full*coeff == fmpq_mat([[v] for v in rhs]):
                self.used.update(picked)
                return True
        return False


def midpoint(u, v):
    return tuple((x+y)/2 for x, y in zip(u, v))


def run():
    counts = Counter()
    start = monotonic()
    libraries = [PVMLibrary(2)]
    passed = set()

    def point(points):
        key = tuple(sorted(points))
        if key in passed:
            return True
        rhs = control(key)
        for lib in libraries:
            if lib.certify(rhs):
                passed.add(key)
                return True
        return False

    def visit(vertices, depth):
        counts["visited"] += 1
        counts["max_depth"] = max(counts["max_depth"], depth)
        rmin = sum(min(p[i] for p in vertices)**2 for i in range(3))
        if rmin + 2*min(p[0] for p in vertices) > 1:
            counts["outside"] += 1
            return
        if 4*max(dot(p, p) for p in vertices) <= 2*(1-T)/(2+T):
            counts["pvm_cap"] += 1
            return
        controls = list(combinations_with_replacement(vertices, 4))
        if all(point(points) for points in controls):
            counts["exact_simplex"] += 1
            return
        if len(libraries) < 4 and depth >= 4+3*len(libraries):
            libraries.append(PVMLibrary(2+len(libraries)))
            if all(point(points) for points in controls):
                counts["exact_simplex"] += 1
                return
        if depth >= 24:
            raise RuntimeError(f"unresolved simplex {vertices}")
        edge = max(combinations(range(4), 2),
                   key=lambda ij: sum((a-b)**2 for a, b in
                                      zip(vertices[ij[0]], vertices[ij[1]])))
        u, v = edge
        mid = midpoint(vertices[u], vertices[v])
        counts["split"] += 1
        for j in edge:
            child = list(vertices)
            child[j] = mid
            visit(child, depth+1)

    vertices = [tuple(Q(int(i < j), 2) for i in range(3)) for j in range(4)]
    visit(vertices, 0)
    assert counts["visited"] == 1+2*counts["split"]
    print("COMPLETE", dict(counts), "certified controls", len(passed),
          "PVM library sizes", [len(lib.cols) for lib in libraries],
          "seconds", round(monotonic()-start, 2), flush=True)


if __name__ == "__main__":
    run()
