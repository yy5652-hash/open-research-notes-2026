"""Three-parameter certificate for the degree-two Bargmann polynomial.

Read CODEX_ROUND.md for the inequalities and the binary64 error bounds.
Run with the research virtualenv, -B, and OPENBLAS_NUM_THREADS=1.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import product
import os

import numpy as np
from flint import arb, ctx

ctx.prec = 200
ONE = arb(1)
PI = arb.pi()
ROUND_PAD = 2.0 ** -22
H_PAD = ONE / 2**26
TAIL = 530 * arb(-32).exp()


def magnitude(real, imag):
    """Binary64 Euclidean norm for bounded real and imaginary parts."""
    return np.sqrt(real * real + imag * imag)


def as_ball(pair):
    return arb(pair[0]).union(arb(pair[1]))


def round_and_verify(x, *, relative=False):
    value = float(x.mid())
    allowed = abs(arb(value)) if relative else max(ONE, abs(arb(value)))
    if not abs(x - arb(value)) < allowed / 2**49:
        raise ArithmeticError("Gaussian moment conversion")
    return value


class GaussianGrid:
    """Conditional Gaussian moments over [-8,8]^2, on a dyadic grid."""

    def __init__(self, density):
        self.step = 1.0 / density
        count = 16 * density
        endpoints = [arb(j - count // 2) / density for j in range(count + 1)]
        pdf = [(-x * x / 2).exp() / (2 * PI).sqrt() for x in endpoints]
        cdf = [(x / arb(2).sqrt()).erf() / 2 for x in endpoints]
        mass = []
        moments = []
        for j in range(count):
            lo, hi = endpoints[j:j + 2]
            flo, fhi = pdf[j:j + 2]
            p = cdf[j + 1] - cdf[j]
            values = [p, flo - fhi]
            for k in range(2, 5):
                values.append(lo**(k - 1) * flo - hi**(k - 1) * fhi
                              + (k - 1) * values[k - 2])
            mass.append(round_and_verify(p, relative=True))
            moments.append([round_and_verify(value / p) for value in values[1:]])
        centers = (np.arange(count) - count / 2 + 0.5) * self.step
        self.x, self.y = (a.ravel() for a in np.meshgrid(centers, centers, indexing="ij"))
        self.weights = np.outer(mass, mass).ravel()

        # Arrays are ordered as the real and imaginary parts of E[Z]
        # and E[Z^2], followed by radial and cubic moments for W.
        moments = np.array(moments)
        mx, my = moments[:, 0, None], moments[None, :, 0]
        xx, yy = moments[:, 1, None], moments[None, :, 1]
        xxx, yyy = moments[:, 2, None], moments[None, :, 2]
        xxxx, yyyy = moments[:, 3, None], moments[None, :, 3]
        self.mx = np.broadcast_to(mx, (count, count)).ravel()
        self.my = np.broadcast_to(my, (count, count)).ravel()
        self.re2 = (xx - yy).ravel()
        self.im2 = (2 * mx * my).ravel()
        self.rad2 = (xx + yy).ravel()
        self.rad4 = (xxxx + 2 * xx * yy + yyyy).ravel()
        self.cubx = (xxx + mx * yy - 2 * mx).ravel()
        self.cuby = (yyy + xx * my - 2 * my).ravel()

    def support(self, coeffs):
        a, br, bi, u, v = coeffs
        pre = a + br * self.mx - bi * self.my + u * self.re2 - v * self.im2
        pim = br * self.my + bi * self.mx + u * self.im2 + v * self.re2
        denom = np.maximum(magnitude(pre, pim), 2.0 ** -40)
        shrink = 1 - 2.0 ** -40
        wr = self.weights * (shrink * pre / denom)
        wi = self.weights * (shrink * pim / denom)
        h = (np.sum(wr),
             np.sum(wr * self.mx + wi * self.my),
             np.sum(wi * self.mx - wr * self.my),
             np.sum(wr * self.re2 + wi * self.im2),
             np.sum(wi * self.re2 - wr * self.im2))
        return tuple(arb(float(x), H_PAD) for x in h)

    def negative_upper(self, coeffs):
        a, br, bi, u, v = coeffs
        x, y = self.x, self.y
        pr = a + br*x - bi*y + u*(x*x-y*y) - 2*v*x*y
        pi = br*y + bi*x + v*(x*x-y*y) + 2*u*x*y
        dr = br + 2*(u*x-v*y)
        di = bi + 2*(v*x+u*y)
        csq = u*u+v*v
        w = pr*pr + pi*pi - dr*dr - di*di + 2*csq
        d = 0.75 * self.step
        ca = np.sqrt(csq)
        pa, da = magnitude(pr, pi), magnitude(dr, di)
        lr = pr*dr+pi*di - 2*(dr*u+di*v)
        li = pr*di-pi*dr - 2*(dr*v-di*u)
        linear = self.step * (np.abs(lr) + np.abs(li))
        quadratic = 2*pa*ca*d*d
        change = d * (da + ca*d)
        lo = w - linear - quadratic - 4*csq*d*d - ROUND_PAD
        possible = lo < 0
        if not np.any(possible):
            return TAIL

        hi = (w + linear + quadratic + change*change + ROUND_PAD)[possible]
        lo = lo[possible]
        def active(array):
            return array[possible]

        bsq = br*br+bi*bi
        dot_r = br*u+bi*v
        dot_i = br*v-bi*u
        mean = (a*a - bsq + 2*csq + (bsq-4*csq)*active(self.rad2)
                + csq*active(self.rad4) + 2*a*(br*active(self.mx)-bi*active(self.my)
                + u*active(self.re2)-v*active(self.im2))
                + 2*(dot_r*active(self.cubx)-dot_i*active(self.cuby)))
        mean -= ROUND_PAD
        values = -mean
        cross = hi > 0
        values[cross] = -lo[cross] * np.clip(
            (hi[cross] - mean[cross]) / (hi[cross] - lo[cross]), 0, 1)
        estimate = np.sum(active(self.weights) * np.maximum(values, 0))
        return arb(float(estimate)) * (1 + ONE / 2**34) + ONE / 2**50 + TAIL


def coeffs(chart, p):
    x, y, z = p
    if chart == 0:
        return (1, x, 0, y, z)
    if chart == 1:
        return (x, 1, 0, y, z)
    return (x, y, z, 1, 0)


def exact_norm(c):
    a, br, bi, u, v = tuple(map(arb, c))
    return a*a + br*br + bi*bi + 2*(u*u + v*v)


def sq(x):
    """Squared ball with a safe lower bound also for balls crossing zero."""
    lo, hi = x.abs_lower(), x.abs_upper()
    return (lo*lo).union(hi*hi)


def analytic_box(box):
    """Short positive square-root series and Gaussian tails, vacuum chart."""
    b, u, v = map(as_ball, box)
    bh = arb(b.upper())
    mag_c2 = sq(u) + sq(v)
    ch2 = arb(mag_c2.upper())
    if bh <= arb(3) / 32 and ch2 <= (arb(3) / 32)**4 / 4:
        return "local"
    if bh > arb(1) / 2 or ch2 > arb(1) / 12:
        return None

    t = sq(b)
    d2 = sq(u - t/2) + sq(v)
    e2 = sq(u - t/4) + sq(v)
    gap = 2*d2 + 8*t*e2
    if not gap > 0:
        return None
    disc_re = t - 4*u
    disc_mod2 = sq(disc_re) + 16*sq(v)
    disc_mod = arb(disc_mod2.upper()).sqrt()
    root_re = ((disc_mod + arb(disc_re.upper())) / 2).nonnegative_part().sqrt()
    reciprocal_upper = ((bh*bh + disc_mod + 2*bh*root_re) / 4).sqrt()
    if not reciprocal_upper > 0:
        return None
    radius = 1 / reciprocal_upper
    y_h = radius**2 / 2

    # Discard the tail of terms k>=1; the constant term is global.
    k1 = arb(t.upper()) / 2
    k2 = 2 * arb(e2.upper())
    k3 = 3 * arb(t.upper()) * arb(e2.upper())
    h_full = 1 + k1 + k2 + k3
    h_tail = (-y_h).exp() * (k1*(1+y_h) +
                            k2*(1+y_h+y_h**2/2) +
                            k3*(1+y_h+y_h**2/2+y_h**3/6))
    gap -= 2 * h_full * h_tail
    if not gap > 0:
        return None

    width = arb(2)
    disc_low = arb(disc_mod2.lower())
    if disc_low > 0 and ch2 > 0:
        separation = (disc_low.sqrt() / ch2).sqrt()
        if separation > 4:
            width = 1 + 1 / (separation - 3)
    r_w = radius - width
    if not r_w > 0:
        return None
    y_w = r_w**2 / 2
    neg = (-y_w).exp() * (arb(t.upper()) + 8*ch2*(1+y_w))
    if gap > 2*neg:
        return "root-tail"
    return None


def solve(max_boxes, chart_filter, densities):
    if not 10 * (-arb(200)/9).exp() < (arb(3)/32)**6/64:
        raise ArithmeticError("local Gaussian tail")
    grids = [GaussianGrid(density) for density in densities]
    take = ((0, ((0., 1.), (-1., 1.), (0., 1.))),
            (1, ((0., 1.), (-1., 1.), (0., 1.))),
            (2, ((0., 1.), (0., 1.), (0., 1.))))
    total = 0
    print(f"precision={ctx.prec} bits nice={os.getpriority(os.PRIO_PROCESS, 0)}",
          flush=True)
    for chart, initial in take:
        if chart_filter is not None and chart != chart_filter:
            continue
        counts = Counter()
        min_grid_gap = None
        deepest = 0
        unresolved = []
        stack = [(initial, 0)]
        factors = ((3, 18, 18), (1, 18, 18), (1, 3, 3))[chart]
        caches = [lru_cache(maxsize=30000)(g.negative_upper) for g in grids]
        while stack:
            box, depth = stack.pop()
            total += 1
            deepest = max(deepest, depth)
            if total > max_boxes:
                print(f"INCOMPLETE: box limit, chart={chart}, boxes={total-1}, "
                      f"pending={len(stack)+1}, counts={dict(counts)}", flush=True)
                return False
            if chart == 0:
                method = analytic_box(box)
                if method:
                    counts[method] += 1
                    continue
            half = tuple((hi-lo) / 2 for lo, hi in box)
            middle = tuple(lo+h for (lo, hi), h in zip(box, half))
            variation = sum(k*arb(h)**2 for k, h in zip(factors, half))
            center = coeffs(chart, middle)
            accepted = False
            # Refine parameters before using a finely spaced Gaussian grid.
            nlevels = 1 + sum(max(half) <= h for h in (1/16, 1/64))
            for level in range(min(len(grids), nlevels)):
                grid, negative = grids[level], caches[level]
                support = grid.support(center)
                scale = sum(s*arb(c) for s, c in zip(support, center)).mid()
                if not scale >= 0:
                    continue
                vertex_gaps = []
                for vertex in product(*box):
                    p = coeffs(chart, vertex)
                    lower = 2*scale*sum(s*arb(c) for s, c in zip(support, p)) - scale**2
                    corner_budget = lower - exact_norm(p) - variation
                    if not corner_budget > 0:
                        break
                    margin = corner_budget - 2*negative(p)
                    if not margin > 0:
                        break
                    vertex_gaps.append(margin.lower())
                else:
                    smallest = min(vertex_gaps)
                    if min_grid_gap is None or smallest < min_grid_gap:
                        min_grid_gap = smallest
                    counts[f"grid-{densities[level]}"] += 1
                    accepted = True
                    break
            if accepted:
                continue
            if depth >= 42:
                unresolved.append(box)
                if len(unresolved) >= 8:
                    break
                continue
            idx = max(range(3), key=lambda i: factors[i] * half[i]**2)
            lo, hi = box[idx]
            left = box[:idx] + ((lo, middle[idx]),) + box[idx+1:]
            right = box[:idx] + ((middle[idx], hi),) + box[idx+1:]
            stack.extend(((right, depth+1), (left, depth+1)))
            if total % 2000 == 0:
                print(f"progress chart={chart}, boxes={total}, d={depth}, "
                      f"pending={len(stack)}, counts={dict(counts)}", flush=True)
        print(f"chart={chart} leaves={dict(counts)} max_depth={deepest} "
              f"unresolved={len(unresolved)} pending={len(stack)} "
              f"min_grid_gap={min_grid_gap}", flush=True)
        if unresolved or stack:
            for box in unresolved:
                print("unresolved", box, flush=True)
            return False
    print("CERTIFIED" if chart_filter is None else "CERTIFIED CHART", total, flush=True)
    return True


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--chart", type=int, choices=(0, 1, 2))
    parser.add_argument("--max-boxes", type=int, default=500000)
    parser.add_argument("--densities", type=int, nargs="+", default=[4, 8, 16])
    args = parser.parse_args()
    if any(d not in (4, 8, 16) for d in args.densities):
        parser.error("densities must be 4, 8 or 16")
    raise SystemExit(0 if solve(args.max_boxes, args.chart, args.densities) else 1)
