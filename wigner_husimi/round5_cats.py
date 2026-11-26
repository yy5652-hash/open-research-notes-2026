"""Outward 256-bit lognormal certificate for two-coherent-state spans."""
from fractions import Fraction
from functools import lru_cache
from math import isfinite
import signal

from flint import arb as A, ctx

ctx.prec = 256
SCALE = 2**192
ZERO, ONE, TWO = A(0), A(1), A(2)
ROOT2 = TWO.sqrt()
PI = A.pi()


def rat(q):
    return A(q.numerator) / q.denominator


def down(x):
    return int((x * SCALE).lower().floor().unique_fmpz())


def up(x):
    return int((x * SCALE).upper().ceil().unique_fmpz())


def endpoints(l, r):
    return rat(l).union(rat(r))


def restricted(x, low=-1, high=1):
    return x.max(A(low)).min(A(high))


def increments(values):
    prev = 0
    terms = []
    for j, value in enumerate(values):
        diff = value - prev
        if diff:
            terms.append((j, diff))
        prev = value
    return terms


def mean_lower(terms, survival):
    return sum(delta * survival[j][delta < 0] for j, delta in terms)


@lru_cache(maxsize=None)
def eval_log(x):
    return (A(x) / 32).exp()


@lru_cache(maxsize=None)
def chord_table():
    # On each angle interval, the two linear basis functions of cos(theta).
    mesh, modes = 32, 4
    angles = [PI*j/mesh for j in range(mesh+1)]
    cs = [ONE] + [z.cos() for z in angles[1:-1]] + [-ONE]
    table = [[ZERO]*(mesh+1) for _ in range(modes+1)]
    for j in range(mesh):
        l, r = angles[j:j+2]
        def integral(k):
            if k == 0:
                return (r-l)/PI
            return ((k*r).sin()-(k*l).sin())/(k*PI)
        for n in range(modes+1):
            I = integral(n)
            Ic = (integral(n+1)+integral(n-1))/2
            w = (Ic-cs[j+1]*I)/(cs[j]-cs[j+1])
            table[n][j] += w
            table[n][j+1] += I-w
    return cs, table


@lru_cache(maxsize=None)
def chord_moments(tick):
    # h(p,c)/p^2 vanishes at both endpoints, even at p=1,c=-1.
    p = eval_log(-abs(tick))
    cs, table = chord_table()
    vals = [ZERO]
    for c in cs[1:-1]:
        vals.append((1-c*c)/((1+p*p+2*p*c).sqrt()+1+p*c))
    vals.append(ZERO)
    return [sum(x*y for x,y in zip(row,vals)) for row in table]


def extra_negative(q):
    if q >= ONE:
        return [ZERO]*3
    angle = q.acos()
    def sin_over(k):
        return (k*angle).sin()/k
    return [2*(-1)**n/PI *
            ((sin_over(n-1)+sin_over(n+1))/2 - q*sin_over(n))
            for n in (2,3,4)]


def verify_strip(dl, dr, phase_count, log_step, spatial_step, fourier=False):
    d = endpoints(dl, dr)
    s = (-d*d/2).exp()
    smin = s.lower()
    tail = (2*s**4/(1-s**5)).upper()
    # The Taylor endpoint D/b^2 >= sinh(d^2)-1-(1/2+64/27)b exp(3d^2).
    # log b on the grid has units 1/32.
    weak = 0
    weak_constant = (rat(dl)**2).cosh()-1 if fourier else (rat(dl)**2).sinh()-1
    weak_loss = A(4) if fourier else ONE/2+64*ONE/27
    while not (weak_constant > weak_loss * eval_log(weak) * (3*rat(dr)**2).exp()):
        weak -= log_step

    ticks = list(range(-1024, -128, 4)) + list(range(-128, 161, spatial_step))
    ticks += list(range(164, 677, 4))
    if ticks[-1] != 676 or not smin**2*eval_log(ticks[-1]) > 2:
        raise RuntimeError("Positive Wigner far tail not reached")

    @lru_cache(maxsize=None)
    def survival_at(k):
        v = (A(k)/32)/d - d/2
        return (max(0, down((v.upper()/ROOT2).erfc()/2)),
                min(SCALE, up((v.lower()/ROOT2).erfc()/2)))

    weights = []
    for left in range(weak, 0, log_step):
        right = min(left + log_step, 0)
        cells = [(survival_at(j-left)[0], survival_at(j-right)[1]) for j in ticks]
        weights.append((left, up(eval_log(right)), down(eval_log(left)), cells))

    angular = []
    for j, tick in enumerate(ticks):
        t = eval_log(tick)
        p = t.min(1/t)
        v = ZERO.max(1-1/t)
        denom = ONE if tick <= 0 else t
        if j == len(ticks)-1:
            q = ONE
        else:
            q = ONE.min(smin.max((1/eval_log(ticks[j+1]) + smin*smin*t)/2)).lower()
        if q >= ONE:
            U, W = ZERO, ZERO
        else:
            w = (1-q*q).sqrt()
            U = 2*(w-q*q.acos())/PI
            W = (q.acos()-q*w)/PI
        extra = (chord_moments(tick), extra_negative(q)) if fourier else None
        angular.append((p, v, denom, U, W,extra))

    worst = None
    failures = []
    for k in range(phase_count):
        c = endpoints(Fraction(2*k, phase_count)-1, Fraction(2*k+2, phase_count)-1)
        a = s*c
        c2 = restricted(2*c*c-1)
        c3 = restricted(4*c**3-3*c)
        sine = 1-s**4*c2
        m = restricted((a-s**9*c3)/(2*sine)).upper()
        hs, gaps, hs_upp = [], [], []
        if fourier:
            theta = rat(Fraction(2*k,phase_count)-1).acos().union(
                rat(Fraction(2*k+2,phase_count)-1).acos())
            beta = [2*s**(j*j)*(j*theta).cos() for j in range(1,5)]
            remainder = (2*s**25/(1-s**11)).upper()
        for p, v, denom, U, W, extra in angular:
            if fourier:
                moments, Nm = extra
                # The chord is nonnegative, so the Fourier remainder in its
                # wrapped mean is bounded by remainder times its uniform mean.
                J = p/denom*((1-remainder)*moments[0]+sum(
                    coeff*F for coeff,F in zip(beta,moments[1:])))
                n = ((1+remainder)*U-beta[0]*W+
                     sum(coeff*F for coeff,F in zip(beta[1:],Nm))).upper()
            else:
                J = sine.lower()*p/(2*denom*((1+p*p+2*p*m).sqrt()+1+p*m))
                n = ((1+tail)*U-2*a.lower()*W).upper()
            h = (v*(1-a.upper())+J).lower()
            if fourier:
                hs_upp.append(up((1-a).min(v*(1-a)+p/(2*denom))))
            hs.append(down(h))
            gaps.append(down(h-n))
        dh, dg = increments(hs), increments(gaps)
        if fourier:
            baseline = up(eval_log(ticks[0])/2)
            upper_steps = hs_upp[1:]+[up(1-a)]
            neg_upper = increments([baseline-val for val in upper_steps])
        a_int = down(a)
        for left, bmax, bmin, cells in weights:
            C = mean_lower(dg, cells)
            H = mean_lower(dh, cells)
            gmin = max(0, H + a_int*SCALE)
            # D/b >= 2 E(H-N) - b + b [max(0, E H + a)]^2.
            if fourier:
                negative = mean_lower(neg_upper,cells)-(baseline+up(a))*SCALE
                gmin = max(gmin,negative)
                factor = gmin*gmin-SCALE**4
                certificate = 2*C*SCALE**3+(bmax if factor < 0 else bmin)*factor
            else:
                certificate = (2*C - bmax*SCALE)*SCALE**3 + bmin*gmin*gmin
            if certificate <= 0:
                failures.append((left,k))
            margin = certificate / (bmax*SCALE**4)
            if worst is None or margin < worst:
                worst = margin
    return (weak, len(weights)*phase_count, worst, failures)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--start', type=Fraction)
    ap.add_argument('--stop', type=Fraction)
    ap.add_argument('--d-denom', type=int, default=32)
    ap.add_argument('--fourier', action='store_true')
    ap.add_argument('--phase', type=int, default=16)
    ap.add_argument('--log-step', type=int, default=2)
    ap.add_argument('--radial-step', type=int, choices=(1,2,4), default=2)
    args = ap.parse_args()
    if args.start is None and args.stop is None:
        plan = [
            (Fraction(9,10), Fraction(15,16), 256, 96, 1, 1, True),
            (Fraction(15,16), Fraction(9,8), 128, 64, 1, 1, True),
            (Fraction(9,8), Fraction(5,4), 64, 32, 1, 1, True),
            (Fraction(5,4), Fraction(11,8), 128, 64, 1, 1, False),
            (Fraction(11,8), Fraction(13,8), 64, 32, 1, 1, False),
            (Fraction(13,8), Fraction(9,4), 32, 16, 2, 2, False),
            (Fraction(9,4), Fraction(3), 8, 8, 4, 2, False),
        ]
    elif args.start is None or args.stop is None:
        ap.error("supply both --start and --stop, or neither for full replay")
    else:
        plan = [(args.start, args.stop, args.d_denom, args.phase,
                 args.log_step, args.radial_step, args.fourier)]
    signal.alarm(20*60)
    all_boxes = 0
    for start, stop, d_denom, phase, log_step, radial_step, fourier in plan:
        if not ((Fraction(1,2) if fourier else Fraction(1)) <= start < stop <= 3
                and d_denom > 0 and phase > 0 and log_step > 0):
            raise ValueError("invalid interval or mesh")
        dl, total, smallest = start, 0, float('inf')
        while dl < stop:
            dr = min(stop, dl+Fraction(1,d_denom))
            weak, count, margin, bad = verify_strip(dl, dr, phase, log_step, radial_step, fourier)
            if bad:
                print('UNRESOLVED',dl,dr,len(bad),bad[:5],margin, flush=True)
                return 1
            smallest = min(smallest,margin)
            total += count
            print('closed',dl,dr,weak,count,format(margin,'.8g'),flush=True)
            dl = dr
        if not isfinite(smallest):
            raise ArithmeticError
        print('CERTIFIED',start,stop,'boxes',total,'min scaled point/upper b',smallest,flush=True)
        all_boxes += total
    print('TOTAL',all_boxes,flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
