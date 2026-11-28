"""Independent exact check of Conjecture 2' ((2,1) heralds never give GHZ), following the
finite reduction suggested by the Astra review, re-implemented from scratch.

Setting (no unitarity used). Variant v: O = rails {0,1,2} ("a,b,c"), E = {3,4,5} ("A,B,C"),
G_v = x0 x1 x2 + s x3 x4 x5 (any variant is this one after relabelling rails and x -> -x).
By Theorem 1 the columns of M = A^{-T} have <=1 O-rail and <=1 E-rail; M invertible gives a
perfect matching, so after permuting columns, column i contains rail i and optionally one rail
of the opposite side: 4^6 support patterns.
(2,1) herald with rows b (twice) and g: rescale columns with b_i != 0 to b_i = 1; Z = {b_i = 0}.
mu(K) = sum_{i in K, K\\{i} disjoint from Z} g_i, and c(J) ~ mu(J^c).  Need c = lam * gv,
gv(J) = perm(M[O,J]) + s perm(M[E,J]).
Stage 1 (linear filter): d_J = number of nonzero permanents; d_J = 0 -> mu(J^c) = 0;
  d_J = 1 -> mu(J^c) != 0 for generic g in the allowed space; g_i != 0 needed for i in Z.
Stage 2 (exact): for every survivor, Groebner basis of {mu(J^c) - lam gv(J)} with all support
  entries, lam, g_i (i in Z) and det M nonzero (Rabinowitsch variable); infeasible iff {1}.
"""
import itertools, sys, json
import sympy as sp

SUB = list(itertools.combinations(range(6), 3))
O, E = (0, 1, 2), (3, 4, 5)

def perm3(Mm, rows, cols):
    return sum(Mm[rows[0], cols[p[0]]] * Mm[rows[1], cols[p[1]]] * Mm[rows[2], cols[p[2]]]
               for p in itertools.permutations(range(3)))

def supports():
    for ch in itertools.product(range(4), repeat=6):
        S = []
        for i, c in enumerate(ch):
            opp = E if i in O else O
            S.append((i,) if c == 0 else (i, opp[c - 1]))
        yield tuple(S)

def symbolic_M(S):
    Mm = sp.zeros(6, 6); vars_ = []
    for col, rails in enumerate(S):
        for r in rails:
            v = sp.Symbol(f'm{r}{col}'); Mm[r, col] = v; vars_.append(v)
    return Mm, vars_

def stage1(S, Z, dJ):
    L = sp.zeros(20, 6)
    for jn, J in enumerate(SUB):
        K = [i for i in range(6) if i not in J]
        for i in K:
            if not (set(K) - {i}) & Z:
                L[jn, i] = 1
    rows0 = [jn for jn in range(20) if dJ[jn] == 0]
    N = L.extract(rows0, list(range(6))).nullspace() if rows0 else [sp.eye(6)[:, k] for k in range(6)]
    if not N: return None
    N = sp.Matrix.hstack(*N)
    LN = L * N
    if LN.is_zero_matrix: return None
    if any(all(x == 0 for x in N.row(i)) for i in Z): return None
    if any(dJ[jn] == 1 and all(x == 0 for x in LN.row(jn)) for jn in range(20)): return None
    return L, N

def main():
    surv = []; seen = 0
    cache = {}
    for S in supports():
        Mm, mv = symbolic_M(S)
        if sp.expand(Mm.det()) == 0:
            continue
        gv0 = [sp.expand(perm3(Mm, O, J)) for J in SUB]; gv1 = [sp.expand(perm3(Mm, E, J)) for J in SUB]
        dJ = [(gv0[k] != 0) + (gv1[k] != 0) for k in range(20)]
        for z in range(5):
            for Z in itertools.combinations(range(6), z):
                seen += 1
                r = stage1(S, set(Z), dJ)
                if r is not None:
                    surv.append((S, Z, r, Mm, mv, gv0, gv1))
    print('cases', seen, 'stage-1 survivors', len(surv), flush=True)
    feasible = []
    for (S, Z, (L, N), Mm, mv, gv0, gv1) in surv:
        al = sp.symbols(f'al0:{N.shape[1]}'); lam, t = sp.symbols('lam t')
        g = N * sp.Matrix(al)
        mu = L * g
        for s in (1, -1):
            eqs = [sp.expand(mu[k] - lam * (gv0[k] + s * gv1[k])) for k in range(20)]
            nz = sp.Mul(*mv) * lam * sp.Mul(*[g[i] for i in Z]) * sp.expand(Mm.det())
            eqs = [e for e in eqs if e != 0] + [sp.expand(t * nz - 1)]
            gb = sp.groebner(eqs, *mv, *al, lam, t, order='grevlex')
            ok = list(gb.exprs) != [1]
            print('survivor', S, 'Z', Z, 's', s, 'FEASIBLE' if ok else 'infeasible', flush=True)
            if ok: feasible.append((S, Z, s))
    print('RESULT feasible cases:', feasible)

if __name__ == '__main__':
    main()
