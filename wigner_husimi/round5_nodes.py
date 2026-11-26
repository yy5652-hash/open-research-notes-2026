"""Enclose the coherent-pair nodal integral for all 0 < d <= 5/4."""
import os
for backend in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[backend] = "1"

from flint import arb as A, ctx
import numpy as np

ctx.prec = 256
# Both matrix products below use int64; assert a no-overflow bound first.
MASS, VALUE = 2**19, 2**20


def integer_bound(z, scale, upper):
    if upper:
        return int((z * scale).upper().ceil().unique_fmpz())
    return int((z * scale).lower().floor().unique_fmpz())


def close_test(ok, label):
    if not ok:
        raise ArithmeticError(label)


def gaussian_masses(center, step, count, wide, upper):
    # Histogram of absolute displacement from a one-dimensional Gaussian.
    factor = A(2).sqrt() if wide else A(1)
    last = 0
    masses = []
    for i in range(1, count+1):
        t = i*step
        cdf = (((t-center)/factor).erf() + ((t+center)/factor).erf())/2
        bound = min(MASS, max(last, integer_bound(cdf, MASS, upper)))
        masses.append(bound-last)
        last = bound
    return masses


def coupled(mx, kernel, my):
    mx, my, kernel = (np.asarray(v, dtype=np.int64) for v in (mx, my, kernel))
    close_test(np.all(kernel[:-1] >= kernel[1:]) and np.all(kernel[:, :-1] >= kernel[:, 1:]),
               "decreasing kernel for cumulative rounding")
    xmax, ymax = int(mx.sum(axis=1).max()), int(my.sum(axis=1).max())
    close_test(xmax * ymax * int(kernel.max()) < 2**63, "integer sum overflow")
    return (mx @ kernel) @ my.T


def slab(a0, a1, grid, spatial):
    step, width = A(1)/spatial, A(1)/grid
    boxes = 8*grid
    # H: f(s)=integral_0^1 exp(-2su)du is positive and decreasing.
    # Drop the two Gaussian tails at distance > 12 from the node coordinates.
    hcount = 12*spatial
    sx = [((a1*k*step).sinh()/a1)**2 for k in range(1,hcount+1)]
    sy = [(k*step)**2 for k in range(1,hcount+1)]
    # Avoid storing Arb objects or caching the large 2-D kernel.
    h_kernel = [[max(0, integer_bound(-(-2*(v+w)).expm1()/(2*(v+w)), VALUE, False))
                 for w in sy] for v in sx]
    h_mass = [gaussian_masses((i+1)*width, step, hcount, False, False) for i in range(boxes)]
    lower = coupled(h_mass, h_kernel, h_mass)

    # 2K / |B|, on the support of the positive part, has both distances < 2.
    # sin(a eta)^2 exp(a^2)/a^2 >= (1+a0^2/2) eta^2 there.
    kcount = 2*spatial
    xi = [k*step for k in range(kcount)]
    h = (a1**2).sinh()/a1**2
    kx = [(-a1**2).exp()*(((a0*t).sinh()/a0)**2 if a0 > 0 else t*t) for t in xi]
    ky = [(1+a0**2/2)*t*t for t in xi]
    k_kernel = [[max(0, integer_bound(2*(h-v-w), VALUE, True)) for w in ky] for v in kx]
    k_mass = [gaussian_masses(i*width, step, kcount, True, True) for i in range(boxes)]
    folded = []
    period = (A.pi()/a1).lower()
    for i in range(boxes):
        lo, hi = i*width, (i+1)*width
        # If the box has a physical point, y is at most the actual half-period.
        masses = k_mass[i].copy()
        for k in (1,2):
            for c in (max(k*period-hi, (2*k-1)*lo), k*period+lo):
                part = gaussian_masses(c, step, kcount, True, True)
                masses = [x+y for x,y in zip(masses,part)]
        folded.append(masses)
    upper = coupled(k_mass, k_kernel, folded)
    differences = lower-upper
    # Unit of differences is (MASS^2 VALUE)^(-1), remainder < 1e-20.
    least = int(differences.min())
    idx = tuple(int(i) for i in np.unravel_index(differences.argmin(), differences.shape))
    print("slab", a0, a1, "grid", grid, spatial, "boxes", boxes**2,
          "min integer gap", least, "at", idx, flush=True)
    close_test(least*10**20 > MASS**2*VALUE, "unclosed parameter rectangle")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--slab", type=int, choices=[0,1,2], required=True)
    parser.add_argument("--grid", type=int, default=40)
    parser.add_argument("--spatial", type=int, default=48)
    args = parser.parse_args()
    close_test(args.grid>0 and args.spatial>0, "positive grid resolutions")
    top = A(5)/8
    h = (top**2).sinh()/top**2
    close_test(h < A(26)/25 and A.pi() < A(22)/7, "negative domain")
    close_test(A.pi()/top>5 and (-A(21)**2/8).exp()*12/(1-(-A(5)).exp()) < A(10)**-20,
               "periodic tails")
    # At R>=8, lower >= 1/(5+4R^2 e^(5R/4)+2R^2);
    # upper <= 6 exp(-(R-2)^2/2), product decreases on [8,infinity).
    close_test(6*(-A(18)).exp()*(5+256*A(10).exp()+128)<1, "unbounded nodes")
    ends = [A(0), A(9)/20, A(11)/20, top]
    slab(ends[args.slab], ends[args.slab+1], args.grid, args.spatial)


if __name__ == "__main__":
    main()
