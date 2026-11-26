"""Rigorous (ball arithmetic, python-flint/Arb) certificate that on the slice
psi_t = sqrt(1-t)|0> + sqrt(t)|1>, 0 < t <= 1:   ||W_t||_1 < M(t)^2/(8 pi).
Variable y = c^2 = (1-t)/(2t) in [0, inf);  t = 1/(1+2y);  beta^2 = 1/(2y).
  LHS(y) := M^2/(8pi) = G^2 * 2y/(1+2y),   G >= G_K(y) = sum_{n<=K} a_n [ y^{-n} gamma(n+1,y) + y^{n-1/2} Gamma(3/2-n,y) ],
           a_n = binom(1/2,n)^2   (A(r) = sum a_n r^{2n} for r<=1 and r*A(1/r) for r>=1, all a_n>0).
  F(y)  := ||W||_1 = 1 + 4 e^{-y} S(y)/(1+2y),  S(y) = sum_k y^k j_k/(k!)^2,
           j_k = int_0^{1/2} (1/2-u) u^k e^{-u} du = (1/2) gamma(k+1,1/2) - gamma(k+2,1/2),  0 < j_k <= 2^{-k} j_0.
Region I  : y in [0, y0]     crude monotone bounds (see PROOF.md).
Region II : y in [y0, 10]    interval subdivision with Arb balls.
Region III: y >= 10          analytic (PROOF.md), here only re-evaluated as a sanity check.
"""
from flint import arb, ctx
import sys
ctx.prec = 200
K = 30          # terms in G_K
KS = 60         # terms in S before tail bound
half = arb(1) / 2


def a_n(n):
    b = arb(1)
    for i in range(n):
        b = b * (half - i) / (i + 1)
    return b * b


AN = [a_n(n) for n in range(K + 1)]
J = [half * half.gamma_lower(k + 1) - half.gamma_lower(k + 2) for k in range(KS + 1)]
if not all(j > 0 for j in J): raise ArithmeticError('j_k sign')
FACT2 = [arb(1)]
for k in range(1, KS + 2):
    FACT2.append(FACT2[-1] * k * k)


def lower_gamma_scaled(y, n, KT=60):
    """LOWER bound of y^{-n} gamma(n+1,y) = y e^{-y} sum_k y^k/((n+1)...(n+1+k)) (all terms > 0, truncated).
    (Arb's gamma_lower on wide balls loses all precision through cancellation, so we use this series.)"""
    s = arb(0); term = arb(1) / (n + 1)
    for k in range(KT):
        s += term
        term = term * y / (n + 2 + k)
    return y * (-y).exp() * s


def GK(y):
    s = arb(0)
    for n in range(K + 1):
        s += AN[n] * (lower_gamma_scaled(y, n) + y ** n / y.sqrt() * y.gamma_upper(half * 3 - n))
    return s


def S_upper(y):
    """upper bound of S on ball y (y <= 10)."""
    s = arb(0)
    for k in range(KS + 1):
        s += y ** k * J[k] / FACT2[k]
    yu = arb(y.upper())
    # tail k > KS: j_k <= 2^-k j0, term ratio (y/2)/(k+1)^2 <= q
    first = J[0] * (yu / 2) ** (KS + 1) / FACT2[KS + 1]
    q = (yu / 2) / (KS + 2) ** 2
    if not q < 1: raise ArithmeticError('tail ratio')
    return s + first / (1 - q)


def lhs(y):
    g = GK(y)
    return g * g * 2 * y / (1 + 2 * y)


def F_upper(y):
    return 1 + 4 * (-y).exp() * S_upper(y) / (1 + 2 * y)


def check_interval(lo, hi, depth=0):
    """Certify LHS > F on [lo,hi] using monotonicity (PROOF.md, Step 6):
    G(y) is nonincreasing in y (A(r) = circle mean of the subharmonic |1+z| is nondecreasing in r),
    2y/(1+2y) is increasing, S(y) is increasing, e^{-y}/(1+2y) is decreasing. Hence on [lo,hi]
      LHS(y) >= G_K(hi)^2 * 2lo/(1+2lo),   F(y) <= 1 + 4 e^{-lo} S(hi)/(1+2lo).
    Only point evaluations (exact rationals enclosed in tiny balls) are needed."""
    fa = lambda q: arb(q.numerator) / q.denominator  # ball containing the exact rational
    ylo, yhi = fa(lo), fa(hi)
    g = GK(yhi)
    L = g * g * 2 * ylo / (1 + 2 * ylo)
    R = 1 + 4 * (-ylo).exp() * S_upper(yhi) / (1 + 2 * ylo)
    if L.lower() > R.upper():
        return 1, float((L - R).lower())
    if depth > 22:
        raise RuntimeError("fail at [%s,%s]: L=%s R=%s" % (lo, hi, L, R))
    mid = (lo + hi) / 2
    n1, m1 = check_interval(lo, mid, depth + 1)
    n2, m2 = check_interval(mid, hi, depth + 1)
    return n1 + n2, min(m1, m2)


if __name__ == "__main__":
    from fractions import Fraction
    y0 = Fraction(1, 100)
    # ---- Region I: y in [0, y0]
    # LHS >= 2 Gamma(3/2,y)^2/(1+2y) >= 2 Gamma(3/2,y0)^2/(1+2 y0);  F <= 1 + 4 S(y0)
    Y0 = arb(y0.numerator) / y0.denominator
    lhsI = 2 * Y0.gamma_upper(half * 3) ** 2 / (1 + 2 * Y0)
    FI = 1 + 4 * S_upper(Y0)
    print("Region I  : LHS >=", lhsI.lower(), " F <=", FI.upper(), " OK" if lhsI.lower() > FI.upper() else " FAIL")
    if not lhsI.lower() > FI.upper(): raise SystemExit("Region I FAILED")
    # ---- Region II: subdivide [y0, 10] into 2000 starting pieces
    N0 = 2000
    lo = y0; step = (Fraction(10) - y0) / N0
    leaves = 0; minmarg = 1e9
    for i in range(N0):
        a = lo + i * step; b = a + step
        n, m = check_interval(a, b)
        leaves += n; minmarg = min(minmarg, m)
        if i % 100 == 0: print('  piece', i, float(a), 'leaves', leaves, 'minmarg', minmarg, flush=True)
    print("Region II : certified, leaves =", leaves, " min certified margin =", minmarg)
    # ---- Region III sanity: h(10) < 1 (analytic proof in PROOF.md)
    y = arb(10)
    h = (8 * y * y + 4 * y) * (-y).exp() * (arb('2.678') + arb('0.4262') * (2 * y).sqrt().exp() / (1 + 2 * y))  # = h~(10) with 1.705 -> see PROOF Step 5
    print("Region III: h(10) =", h, " OK" if h < 1 else " FAIL")
    if not h < 1: raise SystemExit("Region III FAILED")
    print("j0 =", J[0], " 4 j0 =", 4 * J[0])
    print("CERTIFIED")
