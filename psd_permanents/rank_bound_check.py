"""Numerical sanity checks of the chain behind the rank-d Marcus bound (Astra round 2):
 (1) per G >= (d)_N exp(-N H_{d-1} + (N - d/(d+1)) (b - 1/d)),  G Gram of N unit vectors in C^d, b = tr R^2
 (2) |per M| <= s! ((1/s^2) sum |M_ij|^2)^{s/2}
 and the final ratio per A / per P >= C_{m,k} for d = 2."""
import numpy as np
from math import factorial, lgamma, log, exp
from permlib import perm, marcus_margin
rng = np.random.default_rng(5)
H = lambda r: sum(1/j for j in range(1, r+1))
worst1 = worst2 = worst3 = np.inf
for trial in range(3000):
    d = int(rng.integers(2, 5)); N = int(rng.integers(2, 11))
    U = rng.normal(size=(N, d)) + 1j*rng.normal(size=(N, d))
    if rng.random() < 0.5:  # concentrated
        U[:, 1:] *= rng.random()**3
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    G = U.conj() @ U.T
    R = (U.T @ U.conj()) / N; b = np.trace(R @ R).real
    lhs = log(perm(np.ascontiguousarray(G)).real)
    rhs = lgamma(N+d) - lgamma(d) - N*H(d-1) + (N - d/(d+1))*(b - 1/d)
    worst1 = min(worst1, lhs - rhs)
    s = int(rng.integers(1, 9)); M = rng.normal(size=(s, s)) + 1j*rng.normal(size=(s, s))
    if rng.random() < 0.3: M = np.ones((s, s)) + 0.01*M
    worst2 = min(worst2, log(factorial(s)) + s/2*log(np.sum(abs(M)**2)/s**2) - log(abs(perm(M))))
for trial in range(300):
    m = int(rng.integers(5, 7)); k = 2
    U = rng.normal(size=(m*k, 2)) + 1j*rng.normal(size=(m*k, 2))
    if rng.random() < 0.5: U[:, 1] *= rng.random()**2
    A = U.conj() @ U.T
    C = 0.5*m*log(2) + lgamma(m*k+2) - m*k - lgamma(m+1) - m*log(factorial(k))
    worst3 = min(worst3, marcus_margin(np.ascontiguousarray(A), m, k)[0] - C)
print('min slack (1):', worst1, ' min slack (2):', worst2, ' min [log ratio - log C] rank2 m=5,6 k=2:', worst3)
