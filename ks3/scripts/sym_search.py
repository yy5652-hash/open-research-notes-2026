"""Exhaustive search for 24-vertex (or n-vertex) KS-candidate graphs invariant under a FIXED permutation sigma
of a given cycle type (ks3 worker, own code).

Claim checked: there is no graph G on n vertices with sigma in Aut(G) that is
  squarefree (holds for every orthogonality graph in R^3), min degree >= 3, every vertex in a triangle,
  non-010-colourable, and contains none of the obstruction graphs OBS (each certified non-embeddable).
Since every permutation of a cycle type is conjugate to sigma, this covers every automorphism of that type.

Encoding (one CNF, all clauses sound consequences of the definitions):
  x_O  for each orbit O of unordered pairs under <sigma>   (G is sigma-invariant <=> edge set is a union of orbits)
  t_P  for each orbit P of triples: t_P <-> AND of the 3 edge literals of a representative
  S  squarefree: for every 4-cycle a-b-c-d: not all 4 edges
  D  min degree >= 3, as plain clauses (for each vertex and each neighbour-set R of weight <= 2: some edge outside R)
  T  every vertex in some triangle
  C  CEGAR: for every 010-colouring f found for a model: OR(edges inside f^-1(1)) OR OR(triangles inside f^-1(0))
     (if G has none of these, f is a 010-colouring of G); sigma-shifted copies of f are added too
  B  obstruction: for an injective map h: V(H) -> V with all h-images of H-edges present: not(all those edges)
Witnesses for C and B clauses are written to <out>.wit so verify_sym.py can re-derive every clause.
UNSAT of the final CNF is then certified externally (cadical -> DRAT -> drat-trim).
Usage: sym_search.py --n 24 --type 6,6,6,6 --out runs/sym/t6x4 [--maxiter 200000]
"""
import argparse, itertools, json, os, sys, time
import networkx as nx
from networkx.algorithms import isomorphism as iso
from pysat.solvers import Cadical195

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBS_FILE = os.path.join(ROOT, 'ext/MathCheck/embedability/min_nonembed_graph_10-12.txt')


def make_sigma(n, cyc):
    assert sum(cyc) <= n
    cyc = list(cyc) + [1] * (n - sum(cyc))
    s = list(range(n)); v = 0
    for L in cyc:
        for k in range(L):
            s[v + k] = v + (k + 1) % L
        v += L
    return s


def orbits(items, act):
    """items: list of frozensets; act: frozenset -> frozenset. returns dict item -> orbit id, list of reps"""
    oid = {}; reps = []
    for it in items:
        if it in oid: continue
        k = len(reps); reps.append(it); cur = it
        while cur not in oid:
            oid[cur] = k; cur = act(cur)
    return oid, reps


class Enc:
    def __init__(self, n, sigma):
        self.n = n; self.sigma = sigma
        act = lambda S: frozenset(sigma[x] for x in S)
        pairs = [frozenset(p) for p in itertools.combinations(range(n), 2)]
        self.poid, self.preps = orbits(pairs, act)
        self.np = len(self.preps)
        triples = [frozenset(t) for t in itertools.combinations(range(n), 3)]
        self.toid, self.treps = orbits(triples, act)
        self.clauses = []

    def e(self, a, b): return 1 + self.poid[frozenset((a, b))]
    def t(self, a, b, c): return 1 + self.np + self.toid[frozenset((a, b, c))]

    def add(self, cl, tag):
        cl = sorted(set(cl))
        if any(-l in cl for l in cl): return None  # tautology
        self.clauses.append(cl); return cl

    def structural(self):
        n = self.n
        for k, T in enumerate(self.treps):
            a, b, c = sorted(T); tv = self.np + 1 + k
            es = [self.e(a, b), self.e(b, c), self.e(a, c)]
            for x in es: self.add([-tv, x], 'Tdef')
            self.add([tv] + [-x for x in es], 'Tdef')
        for a, b, c, d in itertools.permutations(range(n), 4):
            if a < min(b, c, d) and b < d:  # each 4-cycle once
                self.add([-self.e(a, b), -self.e(b, c), -self.e(c, d), -self.e(d, a)], 'S')
        for v in range(n):
            w = {}
            for u in range(n):
                if u != v: w[self.e(v, u)] = w.get(self.e(v, u), 0) + 1
            vs = list(w)
            Rs = [()] + [(x,) for x in vs if w[x] <= 2] + \
                 [(x, y) for x, y in itertools.combinations(vs, 2) if w[x] + w[y] <= 2]
            for R in Rs:
                self.add([x for x in vs if x not in R], 'D')
            self.add([self.t(v, a, b) for a, b in itertools.combinations([u for u in range(n) if u != v], 2)], 'T')

    def colour_clause(self, f):
        ones = [i for i in range(self.n) if f[i]]; zeros = [i for i in range(self.n) if not f[i]]
        return [self.e(a, b) for a, b in itertools.combinations(ones, 2)] + \
               [self.t(a, b, c) for a, b, c in itertools.combinations(zeros, 3)]


def centraliser_sampler(n, cyc, seed=1):
    """random elements pi of the centraliser of sigma=make_sigma(n,cyc) (pi sigma = sigma pi): permute cycles of
    equal length, rotate each cycle, permute fixed points. Images of witnesses under pi are again witnesses."""
    import random
    rnd = random.Random(seed)
    full = list(cyc) + [1] * (n - sum(cyc))
    starts = []; v = 0
    for L in full: starts.append((v, L)); v += L
    bylen = {}
    for st, L in starts: bylen.setdefault(L, []).append(st)
    def draw():
        pi = [None] * n
        for L, sts in bylen.items():
            tgt = sts[:]; rnd.shuffle(tgt)
            for a, b in zip(sts, tgt):
                r = rnd.randrange(L)
                for k in range(L): pi[a + k] = b + (k + r) % L
        return pi
    return draw


def colouring(n, edges):
    """exact 010-colouring by SAT; returns list or None"""
    adj = [set() for _ in range(n)]
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    s = Cadical195()
    for a, b in edges: s.add_clause([-(a + 1), -(b + 1)])
    for a in range(n):
        for b in adj[a]:
            if b > a:
                for c in adj[a] & adj[b]:
                    if c > b: s.add_clause([a + 1, b + 1, c + 1])
    if not s.solve(): s.delete(); return None
    m = s.get_model(); s.delete()
    return [1 if m[i] > 0 else 0 for i in range(n)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=24); ap.add_argument('--type', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--maxiter', type=int, default=500000)
    ap.add_argument('--images', type=int, default=24, help='random centraliser images added per witness')
    A = ap.parse_args()
    cyc = [int(x) for x in A.type.split(',')]
    sigma = make_sigma(A.n, cyc)
    OBS = [nx.from_graph6_bytes(l.strip().encode()) for l in open(OBS_FILE) if l.strip()]
    E = Enc(A.n, sigma); E.structural()
    nstruct = len(E.clauses)
    hdr = {'n': A.n, 'type': cyc, 'sigma': sigma, 'nstruct': nstruct}
    old = []
    if os.path.exists(A.out + '.wit'):  # resume: re-derive every learned clause from its witness
        W = [json.loads(l) for l in open(A.out + '.wit') if l.strip().endswith('}')]
        if W and W[0] == hdr: old = W[1:]
    log = open(A.out + '.log', 'a')
    wit = open(A.out + '.wit', 'w')
    wit.write(json.dumps(hdr) + '\n')
    print(f'type {cyc} sigma {sigma}\npair orbits {E.np} triple orbits {len(E.treps)} structural clauses {nstruct}',
          file=log, flush=True)
    s = Cadical195(bootstrap_with=E.clauses)
    draw = centraliser_sampler(A.n, cyc)
    seenC = set(); seenB = set()
    for w in old:
        if 'C' in w:
            seenC.add(tuple(w['C'])); cl = E.add(E.colour_clause(w['C']), 'C')
        else:
            H = OBS[w['B']]; img = w['map']
            seenB.add((w['B'], frozenset(frozenset((img[a], img[b])) for a, b in H.edges())))
            cl = E.add([-E.e(img[a], img[b]) for a, b in H.edges()], 'B')
        s.add_clause(cl); wit.write(json.dumps(w) + '\n')
    print(f'resumed {len(old)} witness clauses', file=log, flush=True)
    it = 0; ncol = sum('C' in w for w in old); nobs = len(old) - ncol; t0 = time.time(); survivors = []
    while it < A.maxiter:
        it += 1
        if not s.solve():
            res = 'UNSAT'; break
        m = s.get_model()
        on = [k for k in range(E.np) if m[k] > 0]
        edges = []
        for k in on:
            for p in [p for p, o in E.poid.items() if o == k]:
                edges.append(tuple(sorted(p)))
        f = colouring(A.n, edges)
        if f is not None:
            for j in range(A.images + 1):
                pi = list(range(A.n)) if j == 0 else draw()
                g = [0] * A.n
                for i in range(A.n): g[pi[i]] = f[i]          # g = f o pi^-1
                if tuple(g) in seenC: continue
                seenC.add(tuple(g))
                cl = E.add(E.colour_clause(g), 'C')
                if cl is not None:
                    s.add_clause(cl); wit.write(json.dumps({'C': g}) + '\n'); ncol += 1
            continue
        G = nx.Graph(); G.add_nodes_from(range(A.n)); G.add_edges_from(edges)
        hit = None
        for k, H in enumerate(OBS):
            gm = iso.GraphMatcher(G, H)
            for mp in gm.subgraph_monomorphisms_iter():
                inv = {h: g_ for g_, h in mp.items()}
                hit = (k, [inv[h] for h in range(H.number_of_nodes())]); break
            if hit: break
        if hit is None:
            survivors.append(edges)
            print('SURVIVOR', nx.to_graph6_bytes(G, header=False).decode().strip(), file=log, flush=True)
            res = 'SURVIVOR'; break
        k, img0 = hit; H = OBS[k]
        for j in range(A.images + 1):
            pi = list(range(A.n)) if j == 0 else draw()
            img = [pi[x] for x in img0]
            key = (k, frozenset(frozenset((img[a], img[b])) for a, b in H.edges()))
            if key in seenB: continue
            seenB.add(key)
            cl = E.add([-E.e(img[a], img[b]) for a, b in H.edges()], 'B')
            s.add_clause(cl); wit.write(json.dumps({'B': k, 'map': img}) + '\n'); nobs += 1
        if it % 200 == 0:
            print(f'{time.time()-t0:.0f}s iter {it} colour-clauses {ncol} obstruction-clauses {nobs}', file=log, flush=True)
    else:
        res = 'MAXITER'
    print(f'RESULT {res} iter {it} colour-clauses {ncol} obstruction-clauses {nobs} time {time.time()-t0:.0f}s',
          file=log, flush=True)
    nv = E.np + len(E.treps)
    with open(A.out + '.cnf', 'w') as o:
        o.write(f'p cnf {nv} {len(E.clauses)}\n')
        for cl in E.clauses: o.write(' '.join(map(str, cl)) + ' 0\n')
    print(res)


if __name__ == '__main__':
    main()
