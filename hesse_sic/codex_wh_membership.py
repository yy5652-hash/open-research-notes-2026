"""Certified inner membership oracle for the WH seed body, using trace-one qutrit branches.

A seed is specified by eight real coordinates: the first two diagonal entries
and Re, Im of entries (0,1), (0,2), (1,2), in that order. Trace one and
Hermiticity determine the remaining entries. Inputs can be arb intervals.
Instantiate MembershipOracle once. witness = oracle.propose(coords) is a tuple
of dyadic numerator rows or None. verify(coords, witness) returns a certified
Frobenius radius around every indicated seed, or zero on failure. The function
verify does not call a solver. A zero result is inconclusive.

Solver references: CVXPY v1.9.3 doc/source/tutorial/dpp/index.rst and
Clarabel through CVXPY. Verification uses python-flint 0.9.0 (arb/arb_mat).
"""
from functools import lru_cache
from itertools import combinations, product
from math import ceil, isfinite
from time import perf_counter

from flint import acb, acb_mat, arb, arb_mat, ctx

SCALE = 1 << 44
PAIRS = list(combinations(range(3), 2))


def triples():
    labels = list(product(range(3), repeat=2))
    reps = set()
    for tri in combinations(labels, 3):
        reps.add(min(tuple(sorted(((i+a) % 3, (j+b) % 3) for i, j in tri))
                     for a, b in labels))
    if len(reps) != 12:
        raise ArithmeticError("translation orbit count")
    return sorted(reps)


def coords(m):
    return [m[0, 0].real, m[1, 1].real] + [
        v for i, j in PAIRS for v in (m[i, j].real, m[i, j].imag)]


def basis():
    out = []
    for k in range(8):
        m = acb_mat(3, 3)
        if k < 2:
            m[k, k], m[2, 2] = 1, -1
        else:
            i, j = PAIRS[(k-2)//2]
            m[i, j] = acb(0, 1) if k % 2 else 1
            m[j, i] = m[i, j].conjugate()
        out.append(m)
    return out


@lru_cache(maxsize=1)
@ctx.workprec(224)
def seed_map():
    """For branch b: A0=qI/3+X, A1=qI/3+Y, A2=qI/3-X-Y."""
    w = acb(-1, arb(3).sqrt())/2
    d = {(a,b): acb_mat([[w**(b*j) if i == (j+a) % 3 else 0
                           for j in range(3)] for i in range(3)])
         for a,b in product(range(3), repeat=2)}
    cols = []
    for tri in triples():
        for label in tri[:2]:
            for m in basis():
                u, v = d[label], d[tri[2]]
                cols.append(coords((u.conjugate().transpose()*m*u
                                    - v.conjugate().transpose()*m*v)/3))
    return arb_mat(cols).transpose()


def strict_pd(q, x):
    """Sylvester's criterion for the Gaussian integer matrix 3*SCALE*A."""
    a, b, c = q+3*x[0], q+3*x[1], q-3*(x[0]+x[1])
    u, v, w, z, s, t = [3*j for j in x[2:]]
    norm01, norm02, norm12 = u*u+v*v, w*w+z*z, s*s+t*t
    triple = (u*s-v*t)*w + (u*t+v*s)*z
    return (a > 0 and a*b > norm01 and
            a*b*c + 2*triple > a*norm12 + b*norm02 + c*norm01)


@ctx.workprec(224)
def verify(target, witness):
    if witness is None:
        return arb(0)
    if len(witness) != 12 or any(len(row) != 17 or any(type(k) is not int for k in row)
                                 for row in witness):
        raise ValueError("expected 12 rows of 17 integer numerators")
    remaining = SCALE - sum(row[0] for row in witness)
    if remaining <= 0:
        return arb(0)
    all_x = []
    for row in witness:
        q, x, y = row[0], row[1:9], row[9:]
        if not all(strict_pd(q, t) for t in (x, y, [-i-j for i,j in zip(x,y)])):
            return arb(0)
        all_x.extend(x+y)
    if len(target) != 8:
        raise ValueError("expected eight real seed coordinates")
    output = seed_map()*arb_mat([[k] for k in all_x])/SCALE
    err = [arb(t) - output[i,0] - (arb(1)/3 if i < 2 else 0)
           for i,t in enumerate(target)]
    norm2 = sum(e.abs_upper()**2 for e in (err[0], err[1], err[0]+err[1]))
    norm2 += 2*sum(e.abs_upper()**2 for e in err[2:])
    # Four WH mutually unbiased bases: choose line seed I/12+(E-pi_l E)/3.
    # The four sum to I/3+E and are PSD if ||E||_F <= 3/(4 sqrt(6)).
    radius = arb(remaining)*3/(4*SCALE*arb(6).sqrt()) - norm2.sqrt()
    return radius.lower() if radius > 0 else arb(0)


class MembershipOracle:
    def __init__(self):
        import cvxpy as cp
        import numpy as np
        self.cp, self.np = cp, np
        exact = seed_map()
        forward = np.array([[float(exact[i,j]) for j in range(exact.ncols())]
                            for i in range(8)])
        # Realify the PSD blocks explicitly. Each has shape 6x6.
        self.q = q = cp.Variable(12)
        self.x = x = cp.Variable(192)
        self.target = cp.Parameter(8)
        center = np.array([1/3, 1/3, 0, 0, 0, 0, 0, 0])
        cons = [forward @ x == self.target-center]
        mats = []
        for m in basis():
            a = np.array([[complex(m[i,j]) for j in range(3)] for i in range(3)])
            mats.append(np.block([[a.real, -a.imag], [a.imag, a.real]]).reshape(-1))
        form = np.array(mats).T
        for k in range(12):
            a = cp.reshape(form @ x[16*k:16*k+8], (6,6), order="C")
            b = cp.reshape(form @ x[16*k+8:16*k+16], (6,6), order="C")
            for traceless in (a,b,-a-b):
                cons.append(q[k]*np.eye(6)/3 + traceless >> 0)
        self.problem = cp.Problem(cp.Minimize(cp.sum(q)), cons)
        if not self.problem.is_dpp():
            raise ArithmeticError("parameterized solver compilation failed")

    def propose(self, target):
        self.target.value = [float(arb(t).mid()) for t in target]
        try:
            self.problem.solve(solver="CLARABEL", warm_start=True, max_iter=150,
                               max_threads=1, tol_gap_abs=1e-9, tol_feas=1e-9)
        except self.cp.error.SolverError:
            return None
        if self.problem.status not in ("optimal", "optimal_inaccurate"):
            return None
        if not all(isfinite(v) for v in [*self.q.value, *self.x.value]):
            return None
        if sum(self.q.value) > 1+1e-6:
            return None
        out = []
        for k, weight in enumerate(self.q.value):
            x = tuple(round(float(v)*SCALE) for v in self.x.value[16*k:16*k+16])
            q = ceil(float(weight)*SCALE)
            a, b = x[:8], x[8:]
            # Repair rounding and solver cone errors with exact isotropic padding.
            pad = 1
            while not all(strict_pd(q, z) for z in (a,b,tuple(-i-j for i,j in zip(a,b)))):
                q += pad
                pad *= 2
            out.append((q, *x))
        return tuple(out)


if __name__ == "__main__":
    oracle = MembershipOracle()
    with ctx.workprec(224):
        h = (1 + 4*(arb.pi()/9).cos())/6
        for name, t in [
            ("center", [arb(1)/3,arb(1)/3,0,0,0,0,0,0]),
            ("computational at h", [(1+2*h)/3,(1-h)/3,0,0,0,0,0,0]),
            ("Hesse at h", [(1-h)/3,(1-h)/3+h/2,0,0,0,0,-h/2,0]),
            ("Hesse at 3/4", [arb(1)/12,arb(1)/12+arb(3)/8,0,0,0,0,-arb(3)/8,0]),
        ]:
            start = perf_counter()
            radius = verify(t, oracle.propose(t))
            print(name, "radius", radius.str(12), "seconds", round(perf_counter()-start,3))
            if name != "Hesse at h" and not radius > 0:
                raise ArithmeticError("expected interior certificate")
            if name == "Hesse at h" and radius > 0:
                raise ArithmeticError("unexpected interior at known exposed boundary")
