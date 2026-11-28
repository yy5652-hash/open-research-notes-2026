"""Exact (sympy) checks of every algebraic step in PROOF.md.
Steps:
 (1) S u = 3 p u~ ,  S^2 - (Su)(Su)^T = p^2 [ (Q-9) u~u~^T - u~ c^T - c u~^T + L^-4 ]
 (2) Groebner basis of the full system in q, s, beta (with q_k != 0) -> only q_k = 6 (or q_k = 3, which is infeasible)
 (3) exact optimal U (u_k = 1/sqrt6): unitarity and heralded state checked by permanents
"""
import itertools, sympy as sp

u = sp.symbols('u1:5', positive=True)
p = u[0]*u[1]*u[2]*u[3]
S = sp.zeros(4)
for k, l in itertools.combinations(range(4), 2):
    i, j = [m for m in range(4) if m not in (k, l)]
    S[k, l] = S[l, k] = u[i]*u[j]
uv = sp.Matrix(u)
ut = sp.Matrix([1/x for x in u])
c = sp.Matrix([x**-3 for x in u])
Q = sum(x**-2 for x in u)
L4 = sp.diag(*[x**-4 for x in u])
ok1 = sp.simplify(S*uv - 3*p*ut) == sp.zeros(4, 1)
lhs = S*S - (S*uv)*(S*uv).T
rhs = p**2*((Q-9)*ut*ut.T - ut*c.T - c*ut.T + L4)
ok2 = sp.simplify(lhs - rhs) == sp.zeros(4)
print("(1) Su = 3p u~:", ok1, "  S(I-uu^T)S identity:", ok2)

# (2) polynomial system in q_k = 1/u_k^2 > 0, s = sigma^2/p^2, beta = s/(1-n)
q = sp.symbols('q1:5'); s, b, t = sp.symbols('s b t')
Qs = sum(q)
eqs = []
for k, l in itertools.combinations(range(4), 2):   # off-diagonal, times q_k q_l
    eqs.append(sp.expand((9-Qs)*q[k]*q[l] + q[k]**2*q[l] + q[k]*q[l]**2 + b))
for k in range(4):                                  # diagonal, times q_k
    eqs.append(sp.expand(s*q[k] + q[k]**3 + (9-Qs)*q[k]**2 + b))
prodq = q[0]*q[1]*q[2]*q[3]
e3 = sum(sp.prod(c3) for c3 in itertools.combinations(q, 3))
eqs.append(sp.expand(b*(prodq - e3) - s*prodq))     # beta (1 - sum 1/q) = s, times prod q
eqs.append(sp.expand(t*prodq - 1))                  # q_k != 0
G = sp.groebner(eqs, t, b, s, *q, order='lex')
sols = sp.solve(list(G.exprs), [t, b, s, *q], dict=True)
print("(2) Groebner basis size", len(G.exprs), " solutions:")
for so in sols:
    print("    ", {str(k): v for k, v in so.items()})

# (3) explicit optimal U, exact
r = 1/sp.sqrt(6)
uu = sp.Matrix([r]*4)
e = uu/uu.norm()
n = (uu.T*uu)[0]
D = sp.eye(4) - (1 - sp.sqrt(1-n))*e*e.T
Sx = S.subs({x: r for x in u})
T = sp.simplify(D*Sx*D)
sig = sp.Rational(1, 6)
H = sp.simplify(T/sig)
J = sp.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
# orthonormal eigenbases: H = O diag(1,-1,-1,-1) O^T ; J = O2 diag(1,1,-1,-1) O2^T
O = sp.Matrix([[1,1,1,1],[1,-1,0,0],[1,1,-2,0],[1,1,1,-3]]).T
O = sp.Matrix.hstack(*[O[:, i]/O[:, i].norm() for i in range(4)])
O2 = sp.Matrix([[1,0,1,0],[0,1,0,1],[1,0,-1,0],[0,1,0,-1]]).T/sp.sqrt(2)
assert sp.simplify(O*sp.diag(1,-1,-1,-1)*O.T - H) == sp.zeros(4)
assert sp.simplify(O2*sp.diag(1,1,-1,-1)*O2.T - J) == sp.zeros(4)
Y = sp.diag(1, sp.I, 1, 1)
Z = O2*Y*O.T
W = Z*D
V = sp.Matrix.vstack(W, uu.T)                       # 5x4 isometry
col5 = sp.Matrix([0, 0, 0, 0, 1]) - V*(V.H*sp.Matrix([0,0,0,0,1]))
col5 = col5/sp.sqrt(sp.simplify((col5.H*col5)[0]))
U = sp.simplify(sp.Matrix.hstack(V, col5))
print("(3) U^dag U == I:", sp.simplify(U.H*U - sp.eye(5)) == sp.zeros(5))
def perm(M):
    return sum(sp.prod([M[i, sg[i]] for i in range(4)]) for sg in itertools.permutations(range(4)))
amps = {}
for pat in itertools.product(range(3), repeat=4):
    if sum(pat) != 2: continue
    rows = sum([[m]*cnt for m, cnt in enumerate(pat)], []) + [4, 4]
    nf = sp.sqrt(sp.prod([sp.factorial(x) for x in pat])*2)
    amps[pat] = sp.nsimplify(sp.simplify(perm(U.extract(rows, [0,1,2,3]))/nf))
print("    heralded amplitudes:", {k: v for k, v in amps.items() if v != 0})
others_zero = all(v == 0 for k, v in amps.items() if k not in [(1,0,1,0),(0,1,0,1)])
Pex = sp.simplify(sum(abs(v)**2 for v in amps.values()))
print("    other 8 amplitudes zero:", others_zero, " equal target amps:", sp.simplify(amps[(1,0,1,0)]-amps[(0,1,0,1)]) == 0, " P =", Pex)
with open('U_optimal_exact.txt', 'w') as f:
    f.write(sp.srepr(U) + "\n\n" + sp.pretty(U) + "\n")
