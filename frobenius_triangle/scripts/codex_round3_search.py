"""Smooth polar-factor search for the relaxed three-dimensional inequality."""
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.optimize import minimize


def evaluate(raw, details=False):
    """Return minus log squared quotient and its real Euclidean gradient."""
    z = (raw[:9] + 1j * raw[9:18]).reshape(3, 3)
    h = np.exp(raw[18:21])
    u = np.exp(1j * raw[21:])
    uz = u[:, None] * z
    n = z @ z.conj().T + uz @ uz.conj().T
    left = (uz * h) @ uz.conj().T
    d = left + (z / h) @ z.conj().T
    nsq = np.vdot(n, n).real
    dsq = np.vdot(d, d).real
    if details:
        a = np.linalg.eigvalsh(z @ z.conj().T)
        return np.sqrt(nsq / dsq), a[0] / a[-1]
    nz = n @ z
    nuz = n @ uz
    dz = d @ z
    duz = d @ uz
    gz = 4 * ((dz / h + u.conj()[:, None] * duz * h) / dsq
              - (nz + u.conj()[:, None] * nuz) / nsq)
    gh = 2 * ((uz.conj() * duz).real.sum(axis=0) * h
              - (z.conj() * dz).real.sum(axis=0) / h) / dsq
    phase_grad = 4 * ((uz.conj() * duz * h).imag.sum(axis=1) / dsq
                      - (uz.conj() * nuz).imag.sum(axis=1) / nsq)
    return np.log(dsq / nsq), np.r_[gz.real.ravel(), gz.imag.ravel(), gh, phase_grad]


def interior(raw, strength):
    """The scale-invariant log determinant penalizes approach to the singular set."""
    value, grad = evaluate(raw)
    z = (raw[:9] + 1j * raw[9:18]).reshape(3, 3)
    trace = np.vdot(z, z).real
    _, logdet = np.linalg.slogdet(z)
    penalty = 3 * np.log(trace / 3) - 2 * logdet
    dz = 6 * z / trace - 2 * np.linalg.inv(z).conj().T
    grad[:18] += strength * np.r_[dz.real.ravel(), dz.imag.ravel()]
    return value + strength * penalty, grad


def check_kernel(rng):
    for n in (3, 4, 6):
        for _ in range(18):
            theta = rng.uniform(-np.pi, np.pi, n)
            phase = np.exp(1j*(theta[:, None] - theta[None, :]))
            u = rng.uniform(0.15, 0.48)
            kernel = 1 + u * (phase-phase.conj())
            factors = [rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
                       for _ in range(2)]
            c, e = (z @ z.conj().T for z in factors)
            c /= np.linalg.norm(c)
            e /= np.linalg.norm(e)
            mc, me = (np.vdot(z, abs(kernel)*z).real for z in (c,e))
            assert abs(np.vdot(c, kernel*e))**2 <= mc*me + 1e-12
            dim_bound = 1/n + (1-1/n)*np.sqrt(1 + 2*u*u/(1-1/n))
            a = 1 + 2*u*u
            uniform_bound = np.sqrt(a)*(1-(2*u*u/a)**2/16)
            assert max(mc,me) <= min(dim_bound, uniform_bound) + 1e-12
    print("54 positive-matrix spectral kernel checks passed")


def normal_form(raw):
    """Evaluate (6), with unit nuclear norm, using eight real parameters."""
    a, b, r, s, t, phi, theta, eta = raw
    d = np.sqrt([a, (1-a)*b, (1-a)*(1-b)])
    cross = r*s + np.sqrt((1-r*r)*(1-s*s))*t*np.exp(1j*phi)
    corr = np.array([[1, r, s], [r, 1, cross], [s, cross.conjugate(), 1]])
    x = d[:, None]*corr*d[None, :]
    phase = np.exp(1j*np.array([0, theta, eta]))
    m = phase[:, None]*x
    h = (x + m*phase.conj()[None, :])/2
    eig, basis = np.linalg.eigh(h)
    inv_quarter = (basis * eig**(-0.25)) @ basis.conj().T
    total = inv_quarter @ m @ inv_quarter
    u, sigma, vh = np.linalg.svd(total)
    modulus = (vh.conj().T*sigma) @ vh
    left_modulus = (u*sigma) @ u.conj().T
    return np.linalg.norm((modulus+left_modulus)/2), sigma[-1]/sigma[0]


def profile_normal_form(rng):
    # Bounds stay inside the parametrization to avoid singular fractional powers.
    bounds = [(0.0001, 0.9999)]*2 + [(0, 0.9999)]*3 + [(-2*np.pi, 2*np.pi)]*3
    for cutoff in (0.03, 0.15, 0.35):
        observations = []
        for _ in range(10):
            start = np.r_[1/3, 1/2, rng.uniform(0.03, 0.16, 3),
                          rng.uniform(-np.pi, np.pi, 3)]
            optimum = minimize(lambda v: -normal_form(v)[0], start,
                               constraints=[{"type": "ineq",
                                             "fun": lambda v: normal_form(v)[1]-cutoff}],
                               bounds=bounds, method="SLSQP",
                               options={"maxiter": 140, "ftol": 2e-11})
            ratio, condition = normal_form(optimum.x)
            if optimum.success and condition >= cutoff-1e-8:
                observations.append((ratio, condition))
        assert observations
        ratio, condition = max(observations)
        print(f"eight-parameter form: cutoff={cutoff}, feasible converged "
              f"{len(observations)}/10, best={ratio:.12f}, sigma3/sigma1={condition:.8f}")


def main():
    rng = np.random.default_rng(317357)
    probe, direction = rng.normal(size=(2, 24))
    f = lambda x: evaluate(x)[0]
    derivative = (f(probe + 1e-6 * direction) - f(probe - 1e-6 * direction)) / 2e-6
    assert abs(derivative - evaluate(probe)[1] @ direction) < 1e-7
    bounds = [(None, None)] * 18 + [(-8., 8.)] * 3 + [(None, None)] * 3
    results = []
    for _ in range(48):
        raw = rng.normal(size=24)
        raw[21:] *= 2
        fit = minimize(evaluate, raw, jac=True, method="L-BFGS-B", bounds=bounds,
                       options={"ftol": 1e-15, "gtol": 1e-9, "maxiter": 220})
        results.append(evaluate(fit.x, details=True))
    ratio, relative_min = max(results)
    near = sum(r > 1.02988 for r, _ in results)
    print(f"48 relaxed starts, best={ratio:.15f}, sigma3/sigma1={relative_min:.3g}, "
          f"above 1.02988={near}")
    for strength in (0.0003, 0.003, 0.015):
        f = lambda x: interior(x, strength)[0]
        derivative = (f(probe+1e-6*direction) - f(probe-1e-6*direction)) / 2e-6
        assert abs(derivative - interior(probe, strength)[1] @ direction) < 1e-7
        observations = []
        for _ in range(16):
            start = rng.normal(size=24)
            fit = minimize(interior, start, args=(strength,), jac=True, method="L-BFGS-B",
                           bounds=bounds, options={"maxiter": 220, "ftol": 1e-14})
            observations.append(evaluate(fit.x, details=True))
        ratio, relative_min = max(observations)
        print(f"16 starts, barrier={strength:g}, best actual relaxed ratio={ratio:.12f}, "
              f"sigma3/sigma1={relative_min:.6f}")
    check_kernel(rng)
    profile_normal_form(rng)


if __name__ == "__main__":
    main()
