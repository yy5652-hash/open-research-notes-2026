"""Check of the dihedral obstruction (paper argument): for ANY integer (hence any real) weights
invariant under the dihedral action p->p+1, p->-p on parties (bit labels preserved), the split
S={0,2,4,6} with signs (+,-,+,-) on the A-bits (bit 0) of S gives column sums identically 0,
so no factor 1+exp(i c) vanishes and that reduced state is not maximally mixed.
Done symbolically: weights as orbit symbols, column sums as integer combinations of orbits."""
import sympy as sp
from wg_sym import orbits, GROUPS
n = 8
edges, orb, no = orbits(n, GROUPS["dih"](n))
x = sp.symbols(f"o0:{no}")
W = {}
for (i, j), t in zip(edges, orb): W[(i, j)] = W[(j, i)] = x[t]
S = [0, 2, 4, 6]; signs = [1, -1, 1, -1]
rows = [2 * p for p in S]          # A-bits of S
cols = [b for p in range(n) if p not in S for b in (2 * p, 2 * p + 1)]
sums = [sp.expand(sum(s * W[(r, c)] for r, s in zip(rows, signs))) for c in cols]
print("orbits", no, "column sums:", sums)
print("ALL IDENTICALLY ZERO:", all(s == 0 for s in sums))
