"""Replay the exact harmonic cap and optionally screen compact packet families."""

import argparse
from cmath import exp as cexp
from fractions import Fraction as Q
from math import cos, exp, pi, sin, sqrt


def exp_upper(x):
    """Bound exp(x) by the positive series for artanh(x/32)."""
    y = x / 32
    assert 0 <= y < 1
    return ((1 + y) / (1 - y)) ** 16


def sine_half_angle(t):
    return 2*t/(1 + t*t)


def certify():
    h, c, a = Q(157, 500), Q(999, 1000), Q(1, 100)
    pi_lower = 4 * sum(sum((-1)**j * x**(2*j+1) / (2*j+1)
                           for j in range(12)) for x in (Q(1, 2), Q(1, 3)))
    # The diagonal bound 4h/sqrt(pi) fits the majorant at angle zero.
    assert 16*h*h < (c - a)**2*pi_lower
    steps, split = 16000, 1960
    gaussian_exp = exp_upper(16*h*h)
    for i in range(steps):
        t0, t1 = Q(i, steps), Q(i + 1, steps)
        s0, s1 = sine_half_angle(t0), sine_half_angle(t1)
        # c-a*cos(2theta) increases on 0<=theta<=pi/2.
        target = pi_lower/2 * (c - a*(1 - 2*s0*s0))
        assert target > 0
        if i < split:
            assert (1 + Q(225, 64)*s1*s1)*gaussian_exp < target**4, i
        else:
            assert 2*s1*exp_upper(2*h*h/t0) < target**2, i
    # This exact angle has a fractional-kernel envelope above one before
    # application of the harmonic majorant (it is no lower bound on Wigner).
    t = Q(3, 4)
    x = 2*h*h/t
    pi_upper = 4 * sum(sum((-1)**j * y**(2*j+1) / (2*j+1)
                           for j in range(13)) for y in (Q(1, 2), Q(1, 3)))
    assert 2*sine_half_angle(t)*(1 + x + x*x/2) > (pi_upper/2)**2
    print(f'Exact harmonic cap passed on {steps} rational intervals.')


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def grid(lo, hi, count):
    step = (hi - lo)/count
    return [lo + (i + 0.5)*step for i in range(count)], step


def packet(h, mode):
    def value(x):
        u = x/h
        if abs(u) >= 1:
            return 0j
        bump = (1 - u*u)**3
        if mode == 0:
            return complex(bump)
        if mode == 1:
            return bump*(1 + 0.8*u + 0.45j*u*u)*cexp(5j*u)
        return bump*(cos(6*u) + 0.7j*sin(3*u))*cexp(3j*u*u)
    return value


def sample(h, count, limit, step):
    x, dx = grid(-h, h, count)
    p, dp = grid(-limit, limit, round(2*limit/step))
    transform = [[cexp(-1j*k*u) for u in x] for k in p]
    return x, dx, dp, transform


def husimi(f, h, samples):
    x, dx, dp, transform = samples
    q, dq = grid(-h - 6, h + 6, 90)
    values = [f(u) for u in x]
    total = 0.0
    for center in q:
        windowed = [value*exp(-(u - center)**2/2) for u, value in zip(x, values)]
        total += sum(abs(dot(row, windowed)) for row in transform)
    return total*dx*dp*dq/(4*pi**1.25)


def diagonal(f, h, samples):
    y, dy, dp, transform = samples
    x, dx = grid(-h, h, len(y))
    total = 0.0
    for center in x:
        products = [f(center + u)*f(center - u).conjugate() for u in y]
        total += sum(abs(dot(row, products)) for row in transform)
    # Fourier arguments 2p in the Wigner formula contribute the factor 1/2.
    return total*dx*dy*dp/(2*pi)


def cross(f, g, angle, samples, scale=1.0):
    x, dx, dp, transform = samples
    s, c = sin(angle), cos(angle)
    a, b = [f(u) for u in x], [g(u).conjugate() for u in x]
    kernel = [[fu*gv*cexp(1j*scale**2*(c*(u*u + v*v)/2 + u*v)/s)
               for v, gv in zip(x, b)] for u, fu in zip(x, a)]
    columns = list(zip(*kernel))
    total = 0.0
    for phase in transform:
        row_transform = [dot(phase, col) for col in columns]
        total += sum(abs(dot(row_transform, row)) for row in transform)
    return sqrt(abs(s))*total*(dx*dp)**2/(2*(2*pi)**1.5*scale)


def screen(h, count, limit):
    samples = sample(h, count, limit, 1.0)
    profiles = [packet(h, mode) for mode in range(3)]
    angles = (0.0, 0.58, 1.39)
    gs = [husimi(f, h, samples) for f in profiles]
    ds = [diagonal(f, h, samples)/g**2 for f, g in zip(profiles, gs)]
    pairs = [(i, j) for i in range(3) for j in range(i + 1, 3)]
    cs = {}
    for i, j in pairs:
        angle = angles[j] - angles[i]
        a = cross(profiles[i], profiles[j], angle, samples)
        cs[i, j] = 2*a/(pi*gs[i]*gs[j])
        if h < 0.4:
            scale = 0.97
            moved = cross(profiles[i], profiles[j], scale**2*angle, samples, scale)
            direct = cross(packet(h*scale, i), packet(h*scale, j), scale**2*angle,
                           sample(h*scale, count, limit/scale, 1.0/scale))/scale
            assert abs(moved - direct) < 1e-12*max(a, 1.0)
    best = 0.0
    for i in range(33):
        for j in range(33 - i):
            w = (i/32, j/32, (32 - i - j)/32)
            ratio = sum(d*v*v for d, v in zip(ds, w))
            ratio += 2*sum(cs[i, j]*w[i]*w[j] for i, j in pairs)
            best = max(best, ratio)
    print(f'Unenclosed grid h={h:.3f} nodes={count} cutoff={limit}: '
          f'angular matrix max={best:.8f}; off-diagonals='
          + ','.join(f'{v:.6f}' for v in cs.values()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--screen', action='store_true')
    args = parser.parse_args()
    certify()
    if args.screen:
        for width in (0.314, 0.85):
            screen(width, 80, 36)
            screen(width, 112, 52)
