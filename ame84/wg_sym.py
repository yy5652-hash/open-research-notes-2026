"""Weighted-graph AME(n,4) search with weights constant on orbits of a party-permutation group G
(qubit (p,a) -> (g(p),a)); optional swap of the two qubits inside every party is NOT applied.
Exhaustive over orbit weights when small, else z3. Exact criterion as in wgraph.py."""
import sys, itertools, json, time
import numpy as np, z3
from wgraph import setup, violations

def orbits(n, gens):
    nb = 2 * n; party = [j // 2 for j in range(nb)]
    edges = [(i, j) for i in range(nb) for j in range(i + 1, nb) if party[i] != party[j]]
    idx = {e: k for k, e in enumerate(edges)}; parent = list(range(len(edges)))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in gens:
        for (i, j) in edges:
            a, b = 2 * g[i // 2] + i % 2, 2 * g[j // 2] + j % 2
            k2 = idx[(min(a, b), max(a, b))]; parent[find(idx[(i, j)])] = find(k2)
    roots = sorted({find(k) for k in range(len(edges))})
    return edges, [roots.index(find(k)) for k in range(len(edges))], len(roots)

GROUPS = {
    "cyc": lambda n: [[(p + 1) % n for p in range(n)]],
    "dih": lambda n: [[(p + 1) % n for p in range(n)], [(-p) % n for p in range(n)]],
    "f8add": lambda n: [[p ^ t for p in range(8)] for t in (1, 2, 4)],          # translations of F_8
}

def solve(n, k, gname, tmo):
    m = 1 << k; gens = GROUPS[gname](n)
    edges, orb, no = orbits(n, gens); _, splits, V = setup(n); nb = 2 * n
    x = [z3.BitVec(f"o{t}", k) for t in range(no)]; half = z3.BitVecVal(m // 2, k)
    Wz = {}
    for (i, j), t in zip(edges, orb): Wz[(i, j)] = Wz[(j, i)] = x[t]
    s = z3.Then("simplify", "bit-blast", "sat").solver(); s.set("timeout", tmo * 1000)
    for rows, cols in splits:
        for v in V:
            ors = []
            for c in cols:
                terms = [Wz[(r, c)] if vi == 1 else -Wz[(r, c)] for r, vi in zip(rows, v) if vi]
                ors.append((z3.Sum(terms) if len(terms) > 1 else terms[0]) == half)
            s.add(z3.Or(ors))
    t0 = time.time(); r = s.check(); out = dict(n=n, m=m, group=gname, orbits=no, result=str(r), secs=round(time.time() - t0, 1))
    if r == z3.sat:
        mod = s.model(); W = np.zeros((nb, nb), np.int64)
        for (i, j), t in zip(edges, orb): W[i, j] = W[j, i] = mod.eval(x[t], model_completion=True).as_long()
        out["recheck"] = violations(W, m, splits, V)[0]; out["odd"] = int((W % 2).sum() // 2)
        np.savetxt(f"wgsym_n{n}_m{m}_{gname}.txt", W, fmt="%d")
    return out

if __name__ == "__main__":
    n, k, tmo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[4])
    print(json.dumps(solve(n, k, sys.argv[3], tmo)), flush=True)
