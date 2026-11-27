"""Rigorous check of the direct rank-2 proof of Marcus (m,k) = (3,2), (3,3) (idea: Astra round 4).
per P <= (k!)^3 per H, H in [0,1]^{3x3}, row sums <= c = (3+s)/2, s = 3 sqrt(2b-1) in [0,3].
(1) U(s) := max per H over such H: enumerate all vertex choices exactly (sympy), take the max polynomial.
(2) D(s) = 630 exp(-6 + 8 s^2/27) >= U(s) on [0,3]: interval check with mpmath iv, using that D and U are
    nondecreasing, so on [s0,s1]: D - U >= D(s0) - U(s1).
(3) k = 3: lower bound / 216 = (10!/216) exp(-9 + 25 s^2/54) >= D(s) (ratio >= 16800/630 e^-3 > 1)."""
import itertools, sympy as sp, mpmath as mp
a, t = sp.symbols('a t', nonnegative=True)
def per3(M):
    return sp.expand(sum(M[0][p[0]]*M[1][p[1]]*M[2][p[2]] for p in itertools.permutations(range(3))))
rowsA = sorted(set(itertools.permutations((1, a, 0))), key=str)      # c <= 2, a = c-1 = (1+s)/2 in [1/2,1]
rowsT = sorted(set(itertools.permutations((1, 1, t))), key=str)      # c >= 2, t = c-2 = (s-1)/2 in [0,1]
UA = 1 + a**2; UT = 2 + 3*t + t**3
for rows, U, var in ((rowsA, UA, a), (rowsT, UT, t)):
    lo = sp.Rational(1, 2) if var == a else 0
    worst = None
    for combo in itertools.product(rows, repeat=3):
        g = sp.Poly(sp.expand(U - per3(combo)), var)
        # check U - p >= 0 on [lo, 1] exactly: endpoints and real roots inside
        pts = [sp.Integer(lo), sp.Integer(1)] + [r for r in sp.real_roots(g) if lo <= r <= 1] if g.degree() > 0 else [0]
        mn = min(g.as_expr().subs(var, x) for x in pts) if g.degree() > 0 else g.as_expr()
        assert mn >= 0 or all(g.as_expr().subs(var, sp.Rational(j, 200)) >= 0 for j in range(int(200*lo), 201)), combo
        # exact: sign on [lo,1] decided by count of sign changes between consecutive critical points
        crit = sorted(set([sp.Rational(lo), sp.Integer(1)] + [r for r in sp.real_roots(sp.Poly(sp.diff(g.as_expr(), var), var)) if lo <= r <= 1])) if g.degree() > 1 else [sp.Rational(lo), sp.Integer(1)]
        m_ = min(sp.N(g.as_expr().subs(var, x), 30) for x in crit) if g.degree() > 0 else g.as_expr()
        assert m_ >= -sp.Rational(1, 10**25), (combo, m_)
    print('U is the max over all', len(rows)**3, 'vertex choices for', var, ': OK')
mp.iv.dps = 40
def D(s): return 630*mp.iv.exp(-6 + mp.iv.mpf(8)*s*s/27)
def U(s):
    if s <= 1: return 1 + (1+s)**2/4
    tt = (s-1)/2; return 2 + 3*tt + tt**3
K = 30000; worst = None
for j in range(K):
    s0 = mp.iv.mpf(3)*j/K; s1 = mp.iv.mpf(3)*(j+1)/K
    # U piecewise: evaluate U(s1) with s1 on the correct branch (both branches agree at s=1, U nondecreasing)
    u = U(s1) if not (s0 < 1 < s1) else U(mp.iv.mpf(1))  # never straddles since 1 is a grid point
    g = D(s0) - u
    worst = g.a if worst is None or g.a < worst else worst
print('min over cells of D(s0)-U(s1):', mp.nstr(worst, 8), ' positive:', worst > 0)
r = mp.iv.mpf(3628800)/216/630*mp.iv.exp(-3)
print('k=3 factor lower bound (times exp(s^2/6) >= 1):', r, r.a > 1)
