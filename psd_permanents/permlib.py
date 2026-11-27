"""Fast complex permanent (Glynn formula with Gray code), numba-jitted, plus the conjecture gaps.

Each gap function returns log(RHS) - log(LHS) style quantity 'margin'; a NEGATIVE margin
means a violation of the conjectured inequality.
"""
import numpy as np
from numba import njit
from math import factorial


@njit(cache=True)
def perm(M):
    n = M.shape[0]
    if n == 0:
        return 1.0 + 0j
    if n == 1:
        return M[0, 0]
    # Glynn: per = 2^{-(n-1)} sum_{d, d0=+1} (prod d) prod_j sum_i d_i M_ij
    rs = np.empty(n, dtype=np.complex128)
    for j in range(n):
        s = 0j
        for i in range(n):
            s += M[i, j]
        rs[j] = s
    d = np.ones(n, dtype=np.int64)
    total = 0j
    sign = 1
    p = 1 + 0j
    for j in range(n):
        p *= rs[j]
    total += p
    gray_prev = 0
    for k in range(1, 1 << (n - 1)):
        g = k ^ (k >> 1)
        diff = g ^ gray_prev
        gray_prev = g
        # bit index
        b = 0
        while (diff >> b) & 1 == 0:
            b += 1
        i = b + 1  # row 0 fixed at +1
        d[i] = -d[i]
        for j in range(n):
            rs[j] += 2.0 * d[i] * M[i, j]
        sign = -sign
        p = 1 + 0j
        for j in range(n):
            p *= rs[j]
        total += sign * p
    return total / (1 << (n - 1))


def gram(G):
    return G.conj().T @ G


# ---------- Marcus per-in-per: m blocks of size k ----------
def marcus_margin(A, m, k):
    P = np.empty((m, m), dtype=np.complex128)
    for i in range(m):
        for j in range(m):
            P[i, j] = perm(np.ascontiguousarray(A[i*k:(i+1)*k, j*k:(j+1)*k]))
    pa = perm(A).real
    pp = perm(P).real
    return np.log(pa) - np.log(pp), pa, pp


# ---------- LSZ tensor: (per A)^m (per B)^n <= per(A kron B) ----------
def lsz_tensor_margin(A, B):
    n, m = A.shape[0], B.shape[0]
    pk = perm(np.ascontiguousarray(np.kron(A, B))).real
    pa, pb = perm(A).real, perm(B).real
    return np.log(pk) - (m*np.log(pa) + n*np.log(pb)), pk, pa, pb


# ---------- LSZ Hadamard-Kronecker: per(A o B)^n <= per(A kron B) ----------
def lsz_hk_margin(A, B):
    n = A.shape[0]
    pk = perm(np.ascontiguousarray(np.kron(A, B))).real
    ph = perm(np.ascontiguousarray(A*B)).real
    return np.log(pk) - n*np.log(ph), pk, ph


# ---------- Drury (20) and (21) ----------
def drury_terms(A):
    n = A.shape[0]
    pa = perm(A).real
    B = np.ascontiguousarray(A[1:, 1:])
    pb = perm(B).real
    s = 0.0
    for k in range(1, n):
        idx = [i for i in range(1, n) if i != k]
        s += abs(A[0, k])**2 * perm(np.ascontiguousarray(A[np.ix_(idx, idx)])).real
    t1 = A[0, 0].real * pb
    return pa, t1, s


def drury20_margin(A):
    pa, t1, s = drury_terms(A)
    return 2*np.log(pa) - np.log(t1**2 + s**2), pa, t1, s


def drury21_margin(A):
    pa, t1, s = drury_terms(A)
    return np.log(pa) - np.log(s), pa, s
