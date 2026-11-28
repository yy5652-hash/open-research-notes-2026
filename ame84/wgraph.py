"""Exact combinatorial search for weighted-graph-state AME(n,4) (each ququart = 2 qubits).
State: psi = 2^{-n} sum_{x in F2^{2n}} exp(2 pi i/m * sum_{i<j} w_ij x_i x_j).
Criterion (exact): AME iff for every balanced split S|S^c of parties and every nonzero
v in {-1,0,1}^{n} (over the n qubits on side S), some column j of the cross block W_S (qubits of S
x qubits of S^c) has (v^T W_S)_j == m/2 (mod m).  [Proof: (M M^dag)_{a,a'} is proportional to
prod_j (1 + exp(2 pi i c_j/m)), c = (a-a')^T W_S.]
Cost = number of (split, +-v) violations (v and -v identified)."""
import sys, itertools, json, time
import numpy as np

def setup(n):
    nb = 2 * n; party = [j // 2 for j in range(nb)]
    edges = [(i, j) for i in range(nb) for j in range(i + 1, nb) if party[i] != party[j]]
    splits = []
    for S in itertools.combinations(range(n), n // 2):
        if 0 not in S: continue
        rows = [b for p in S for b in (2 * p, 2 * p + 1)]
        cols = [b for p in range(n) if p not in S for b in (2 * p, 2 * p + 1)]
        splits.append((rows, cols))
    V = np.array([v for v in itertools.product((-1, 0, 1), repeat=n) if any(v)], dtype=np.int64)
    V = V[[next(x for x in v if x) == 1 for v in V]]  # one of each +-v pair
    return edges, splits, V

def violations(W, m, splits, V):
    tot = 0; per = []
    for rows, cols in splits:
        C = (V @ W[np.ix_(rows, cols)]) % m
        bad = int((~(C == m // 2).any(axis=1)).sum()); per.append(bad); tot += bad
    return tot, per

def search(n, m, steps, seed, T0=3.0, T1=0.05):
    edges, splits, V = setup(n); nb = 2 * n
    rng = np.random.default_rng(seed)
    W = np.zeros((nb, nb), np.int64)
    for (i, j) in edges: W[i, j] = W[j, i] = rng.integers(m)
    c, _ = violations(W, m, splits, V); best = (c, W.copy())
    for t in range(steps):
        T = T0 * (T1 / T0) ** (t / steps)
        i, j = edges[rng.integers(len(edges))]; old = W[i, j]; new = (old + rng.integers(1, m)) % m
        W[i, j] = W[j, i] = new
        c2, _ = violations(W, m, splits, V)
        if c2 <= c or rng.random() < np.exp((c - c2) / T):
            c = c2
            if c < best[0]: best = (c, W.copy())
            if c == 0: break
        else:
            W[i, j] = W[j, i] = old
    return best

if __name__ == "__main__":
    n, m, steps, s0, ns = map(int, sys.argv[1:6])
    for seed in range(s0, s0 + ns):
        t0 = time.time(); c, W = search(n, m, steps, seed)
        print(json.dumps(dict(n=n, m=m, seed=seed, best=c, secs=round(time.time() - t0, 1))), flush=True)
        if c == 0:
            np.savetxt(f"wg_witness_n{n}_m{m}_s{seed}.txt", W, fmt="%d")
