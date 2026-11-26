"""Exact scalar replay and optional, unenclosed phase-space diagnostics."""

import argparse
import cmath
import itertools
import math
from fractions import Fraction as F


def atan_bounds(x, terms=48):
    assert terms % 2 == 0
    lower = sum((-1)**j * x**(2*j + 1) / (2*j + 1) for j in range(terms))
    return lower, lower + x**(2*terms + 1) / (2*terms + 1)


def exact_replay():
    a, b = atan_bounds(F(1, 5)), atan_bounds(F(1, 239))
    pi_low, pi_high = 16*a[0] - 4*b[1], 16*a[1] - 4*b[0]
    assert F(314159, 100000) < pi_low < pi_high < F(22, 7)
    x, terms = F(1, 3), 48
    log_low = 2*sum(x**(2*j + 1) / (2*j + 1) for j in range(terms))
    log_high = log_low + 2*x**(2*terms + 1) / ((2*terms + 1)*(1 - x*x))
    assert log_high < F(693148, 1000000)

    # Exact constants remain valid at the stated endpoint of each condition.
    pi_short = F(314159, 100000)
    round6_upper = (2 + 4*F(693148, 1000000)) / pi_short
    rotation_upper = 2/pi_short + F(1, 20000)
    overlap_lower = 1 - F(2, 40000)
    copies_upper = round6_upper * (F(1, 17) + F(16, 17)*rotation_upper) / overlap_lower**2
    root2_upper = F(10, 7)
    assert root2_upper**2 > 2
    gaussian_pair_upper = root2_upper * (2/pi_short + 2*F(22, 7)/256)
    assert copies_upper < F(9998, 10000)
    assert gaussian_pair_upper < F(19, 20)
    print(f"exact rational replay: copies ratio < 0.9998 ({float(copies_upper):.12f})")
    print(f"exact rational replay: Gaussian cross coefficient < 0.95 ({float(gaussian_pair_upper):.12f})")
    exact_tangent_moments()


def exact_tangent_moments():
    # Coefficients in the unnormalized monomials (a†)^j|0>.
    for sqrt_n in (1, 3, 10):
        poisson = [F(1), F(0)]
        for k in range(1, 8):
            # The centered, scaled Poisson moment generating function F(t)
            # solves F'(t) = sqrt(N)*(exp(t/sqrt(N))-1)*F(t).
            poisson.append(sum(F(math.comb(k, j), sqrt_n**(j-1)) * poisson[k-j]
                               for j in range(1, k+1)))
        coefficients = [F(1)]
        for moment in poisson:
            assert coefficients[0] == moment
            updated = [F(0)] * (len(coefficients) + 1)
            for j, coefficient in enumerate(coefficients):
                updated[j+1] += coefficient
                if j:
                    updated[j-1] += j * coefficient
                    updated[j] += F(j, sqrt_n) * coefficient
            coefficients = updated
    print("exact tangent replay: Poisson and displaced-operator vacuum moments agree through order 8")


def covariance(a):
    return (1/(2*a.real), -a.imag/(2*a.real), abs(a)**2/(2*a.real))


def det(c):
    xx, xp, pp = c
    return xx*pp - xp*xp


def gaussian_g(a):
    xx, xp, pp = covariance(a)
    return det((xx + 0.5, xp, pp + 0.5))**0.25


def gaussian_cross(a, b):
    return det(tuple(u + v for u, v in zip(covariance(a), covariance(b))))**0.25


def wigner_parameters(a, b):
    s = a + b.conjugate()
    return ((a.real*b.real)**0.25 * cmath.sqrt(2/s) / math.pi,
            2*a*b.conjugate()/s, -1j*(a - b.conjugate())/s, 2/s)


def wigner_at(parameters, x, p):
    prefactor, xx, xp, pp = parameters
    return prefactor * cmath.exp(-xx*x*x - 2*xp*x*p - pp*p*p)


def overlap_at(a, q, p):
    return (a.real**0.25 * cmath.sqrt(2/(1+a))
            * cmath.exp(-q*q/2 + 1j*p*q/2 + (q-1j*p)**2/(2*(1+a))))


def gaussian_screen():
    profiles = (0.8 + 0.35j, 2.1 + 0.2j, 0.55 - 0.8j)
    amplitudes = (1, 0.65 + 0.4j, -0.4 + 0.3j)
    sites = ((0.0, 0.0), (5.5, 0.8), (1.5, 7.0))
    pair_indices = list(itertools.combinations_with_replacement(range(len(profiles)), 2))
    limit_g = sum(abs(c)*gaussian_g(a) for a, c in zip(profiles, amplitudes))
    limit_l = sum(abs(c)**2 for c in amplitudes)
    limit_l += 4/math.pi * sum(abs(amplitudes[i]*amplitudes[j]) * gaussian_cross(profiles[i], profiles[j])
                               for i, j in pair_indices if i < j)
    print(f"Gaussian three-packet limiting ratio from covariances: {limit_l/limit_g**2:.9f}")

    for scale in (1, 2, 4):
        centers = [(scale*q, scale*p) for q, p in sites]
        data = []
        for i, j in pair_indices:
            qi, pi = centers[i]
            qj, pj = centers[j]
            weight = amplitudes[i]*amplitudes[j].conjugate() * (1 if i == j else 2)
            phase = (pj*qi - pi*qj)/2
            data.append((wigner_parameters(profiles[i], profiles[j]),
                         (qi+qj)/2, (pi+pj)/2, pi-pj, qj-qi,
                         weight * cmath.exp(1j*phase)))
        h = 0.085 if scale < 4 else 0.055
        n_x = math.ceil((max(q for q, p in centers) + 18)/h)
        n_p = math.ceil((max(p for q, p in centers) + 18)/h)
        l_total, g_total = 0.0, 0.0
        for ix in range(n_x):
            x = -9 + h*(ix + 0.5)
            for ip in range(n_p):
                p = -9 + h*(ip + 0.5)
                w = sum((weight * cmath.exp(1j*(kx*x + kp*p))
                         * wigner_at(params, x-q0, p-p0)).real
                        for params, q0, p0, kx, kp, weight in data)
                a = sum(c * cmath.exp(0.5j*(p0*x-q0*p)) * overlap_at(profile, x-q0, p-p0)
                        for profile, c, (q0, p0) in zip(profiles, amplitudes, centers))
                l_total += abs(w)
                g_total += abs(a)
        l_total *= h*h
        g_total *= h*h/(4*math.pi)
        print(f"Gaussian finite grid scale {scale}: L/G²={l_total/g_total**2:.9f}")


def laguerre(k, d, x):
    prev, current = 0.0, 1.0
    for j in range(k):
        prev, current = current, ((2*j+1+d-x)*current - (j+d)*prev)/(j+1)
    return current


def fock_screen():
    maximum, diagonal = (0.0, -1, -1), (0.0, -1)
    radial_count, dr = 2400, 1/200
    levels = range(13)
    g = [2**(n/2) * math.gamma(1+n/2)/math.sqrt(math.factorial(n)) for n in levels]
    for m, n in itertools.combinations_with_replacement(levels, 2):
        prefactor = math.sqrt(math.factorial(m)/math.factorial(n))
        total = 0.0
        for j in range(radial_count):
            r = (j+0.5)*dr
            t = 2*r*r
            total += r*math.exp(-t/2)*t**((n-m)/2)*abs(laguerre(m, n-m, t))
        k = 2*dr*prefactor*total/(g[m]*g[n])
        if m == n:
            diagonal = max(diagonal, (k, m))
        else:
            maximum = max(maximum, (2/math.pi*k, m, n))
    print(f"Fock radial grid: max diagonal {diagonal[0]:.9f} at {diagonal[1]}")
    print(f"Fock radial grid: max scaled cross {maximum[0]:.9f} at {maximum[1:]}")


def tangent_screen():
    c, t = 2, 1.25
    count = 4000
    h = 2*c/count
    target = sum((1-(y/c)**2)**2 * math.exp(-y*y/2) / math.sqrt(2*math.pi)
                 for y in (-c + h*(j+0.5) for j in range(count))) * h
    for n in (25, 100, 400):
        u = t/math.sqrt(n)
        xi = math.sqrt(n)*(cmath.exp(1j*u)-1)
        phase = n*(math.sin(u)-u)
        poisson_characteristic = cmath.exp(n*(cmath.exp(1j*u)-1-1j*u))
        numerical_difference = abs(poisson_characteristic - cmath.exp(1j*phase - abs(xi)**2/2))
        assert numerical_difference < 1e-13
        window = 0.0
        for j in range(math.ceil(n-c*math.sqrt(n)), math.floor(n+c*math.sqrt(n))+1):
            y = (j-n)/math.sqrt(n)
            window += (1-(y/c)**2)**2 * math.exp(-n+j*math.log(n)-math.lgamma(j+1))
        print(f"tangent vacuum at N={n}: window={window:.9f}, Gaussian target={target:.9f}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--screen", action="store_true")
    args = cli.parse_args()
    exact_replay()
    if args.screen:
        gaussian_screen()
        fock_screen()
        tangent_screen()
