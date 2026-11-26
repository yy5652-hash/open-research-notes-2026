"""Round 2 of the symmetric order-24 search (ks3 worker, own code). Same claim and encoding as sym_search.py,
plus certified SYMMETRY BREAKING (lex-leader / dominance clauses) under the normaliser of <sigma>.

Why lex-leader clauses are sound here (full argument in ROUND2.md):
  Let N = {pi : pi sigma pi^-1 = sigma^k, gcd(k, ord sigma) = 1}. Each pi in N maps <sigma>-orbits of pairs to
  <sigma>-orbits of pairs, hence permutes the orbit variables x_1..x_m, maps sigma-invariant graphs to
  sigma-invariant graphs, and preserves every property used (squarefree, degrees, triangles, colourability,
  containing an obstruction as a subgraph). Among the images of a solution graph under the group N pick the one
  whose vector x is lex-least; it satisfies x <=lex pi(x) for EVERY pi in N, and all other clauses (they hold for
  every graph with the properties). So adding  x <=lex pi(x)  for any recorded list of pi in N loses no class.
  Encoding of x <=lex x o pi (y_i := x_{pi(i)}), aux e_i ("prefix 1..i equal"), e_0 = true:
     (not e_{i-1} or not x_i or y_i)                         for every i with pi(i) != i
     (not e_{i-1} or x_i or y_i or e_i), (not e_{i-1} or not x_i or not y_i or e_i)   (pi(i) != i)
     (not e_{i-1} or e_i)                                      (pi(i) == i)
  for i = 1..K (prefix length K <= m; truncation only weakens the constraint).
  Any lex-leader assignment extends by e_i := [prefix 1..i equal].

Memory: clauses are streamed to <out>.body (not kept in Python); seen-sets hold 64-bit hashes only.
Witness file <out>.wit: header, then one JSON per clause group: {"L": pi, "base": first aux var, "K": K},
{"C": f}, {"B": k, "map": h}. Final CNF <out>.cnf = header + body.
Usage: sym2_search.py --n 24 --type 3,3,3,3,3,3,3,3 --out runs/sym2/t3x8 [--nlex 3000] [--images 8]
"""
import argparse, itertools, json, os, random, sys, time
import networkx as nx
from networkx.algorithms import isomorphism as iso
from pysat.solvers import Cadical195

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sym_search import make_sigma, orbits, colouring, OBS_FILE


def normaliser_sampler(n, cyc, seed=1):
    """random pi with pi sigma = sigma^k pi (k a unit mod each nontrivial cycle length L; all nontrivial cycles
    must have the same length L): permute cycles, multiply positions by k, rotate each cycle, permute fixed pts."""
    rnd = random.Random(seed)
    full = list(cyc) + [1] * (n - sum(cyc))
    Ls = set(L for L in full if L > 1); assert len(Ls) <= 1
    L0 = Ls.pop() if Ls else 1
    units = [k for k in range(1, max(L0, 2)) if L0 == 1 or __import__('math').gcd(k, L0) == 1]
    starts = []; v = 0
    for L in full: starts.append((v, L)); v += L
    bylen = {}
    for st, L in starts: bylen.setdefault(L, []).append(st)
    def draw(k=None):
        if k is None: k = rnd.choice(units)
        pi = [None] * n
        for L, sts in bylen.items():
            tgt = sts[:]; rnd.shuffle(tgt)
            for a, b in zip(sts, tgt):
                r = rnd.randrange(L)
                for i in range(L): pi[a + i] = b + (k * i + r) % L
        return pi
    def structured():
        """deterministic small elements: swap two cycles, rotate one cycle, swap two fixed points"""
        out = []
        for L, sts in bylen.items():
            for a, b in itertools.combinations(sts, 2):
                pi = list(range(n))
                for i in range(L): pi[a + i] = b + i; pi[b + i] = a + i
                out.append(pi)
            if L > 1:
                for a in sts:
                    for r in range(1, L):
                        pi = list(range(n))
                        for i in range(L): pi[a + i] = a + (i + r) % L
                        out.append(pi)
        return out
    return draw, structured


class Enc2:
    def __init__(self, n, sigma, body):
        self.n = n; self.sigma = sigma; self.body = body; self.ncl = 0
        act = lambda S: frozenset(sigma[x] for x in S)
        self.poid, self.preps = orbits([frozenset(p) for p in itertools.combinations(range(n), 2)], act)
        self.np = len(self.preps)
        self.toid, self.treps = orbits([frozenset(t) for t in itertools.combinations(range(n), 3)], act)
        self.nv = self.np + len(self.treps)

    def e(self, a, b): return 1 + self.poid[frozenset((a, b))]
    def t(self, a, b, c): return 1 + self.np + self.toid[frozenset((a, b, c))]

    def add(self, cl, solver=None):
        cl = sorted(set(cl))
        if any(-l in cl for l in cl): return
        self.body.write(' '.join(map(str, cl)) + ' 0\n'); self.ncl += 1
        if solver is not None: solver.add_clause(cl)

    def structural(self, solver):
        n = self.n
        for k, T in enumerate(self.treps):
            a, b, c = sorted(T); tv = self.np + 1 + k
            es = [self.e(a, b), self.e(b, c), self.e(a, c)]
            for x in es: self.add([-tv, x], solver)
            self.add([tv] + [-x for x in es], solver)
        for a, b, c, d in itertools.permutations(range(n), 4):
            if a < min(b, c, d) and b < d:
                self.add([-self.e(a, b), -self.e(b, c), -self.e(c, d), -self.e(d, a)], solver)
        for v in range(n):
            w = {}
            for u in range(n):
                if u != v: w[self.e(v, u)] = w.get(self.e(v, u), 0) + 1
            vs = list(w)
            Rs = [()] + [(x,) for x in vs if w[x] <= 2] + \
                 [(x, y) for x, y in itertools.combinations(vs, 2) if w[x] + w[y] <= 2]
            for R in Rs: self.add([x for x in vs if x not in R], solver)
            self.add([self.t(v, a, b) for a, b in itertools.combinations([u for u in range(n) if u != v], 2)], solver)

    def var_perm(self, pi):
        """orbit-variable permutation induced by pi: P[i] = index (1-based) of orbit pi(O_i)"""
        return [None] + [1 + self.poid[frozenset(pi[x] for x in self.preps[i])] for i in range(self.np)]

    def lex(self, pi, K, solver):
        P = self.var_perm(pi); base = self.nv + 1; prev = None
        for i in range(1, K + 1):
            ei = self.nv + 1; self.nv += 1
            pre = [] if prev is None else [-prev]
            if P[i] != i:
                x, y = i, P[i]
                self.add(pre + [-x, y], solver)
                self.add(pre + [x, y, ei], solver)
                self.add(pre + [-x, -y, ei], solver)
            else:
                self.add(pre + [ei], solver)
            prev = ei
        return base

    def colour_clause(self, f):
        ones = [i for i in range(self.n) if f[i]]; zeros = [i for i in range(self.n) if not f[i]]
        return [self.e(a, b) for a, b in itertools.combinations(ones, 2)] + \
               [self.t(a, b, c) for a, b, c in itertools.combinations(zeros, 3)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=24); ap.add_argument('--type', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--maxiter', type=int, default=10 ** 7)
    ap.add_argument('--nlex', type=int, default=3000); ap.add_argument('--images', type=int, default=8)
    ap.add_argument('--seed', type=int, default=1)
    A = ap.parse_args()
    cyc = [int(x) for x in A.type.split(',')]
    sigma = make_sigma(A.n, cyc)
    OBS = [nx.from_graph6_bytes(l.strip().encode()) for l in open(OBS_FILE) if l.strip()]
    body = open(A.out + '.body', 'w')
    E = Enc2(A.n, sigma, body)
    s = Cadical195()
    E.structural(s); nstruct = E.ncl
    hdr = {'n': A.n, 'type': cyc, 'sigma': sigma, 'nstruct': nstruct, 'round': 2}
    wit = open(A.out + '.wit', 'w'); wit.write(json.dumps(hdr) + '\n')
    log = open(A.out + '.log', 'w')
    draw, structured = normaliser_sampler(A.n, cyc, A.seed)
    lexperms = structured(); seenL = set(tuple(p) for p in lexperms)
    tries = 0
    while len(lexperms) < A.nlex and tries < 20 * A.nlex:
        tries += 1; p = draw()
        if tuple(p) not in seenL and p != list(range(A.n)): seenL.add(tuple(p)); lexperms.append(p)
    for pi in lexperms:
        K = E.np
        base = E.lex(pi, K, s)
        wit.write(json.dumps({'L': pi, 'base': base, 'K': K}) + '\n')
    print(f'type {cyc} pair orbits {E.np} triple orbits {len(E.treps)} structural {nstruct} '
          f'lex perms {len(lexperms)} clauses so far {E.ncl}', file=log, flush=True)
    it = 0; ncol = nobs = 0; t0 = time.time(); seenC = set(); seenB = set(); res = 'MAXITER'
    rnd = random.Random(A.seed + 7)
    while it < A.maxiter:
        it += 1
        if not s.solve(): res = 'UNSAT'; break
        m = s.get_model()
        edges = [tuple(sorted(p)) for p, o in E.poid.items() if m[o] > 0]
        f = colouring(A.n, edges)
        if f is not None:
            for j in range(A.images + 1):
                pi = list(range(A.n)) if j == 0 else draw()
                g = [0] * A.n
                for i in range(A.n): g[pi[i]] = f[i]
                h = hash(tuple(g))
                if h in seenC: continue
                seenC.add(h); E.add(E.colour_clause(g), s); wit.write(json.dumps({'C': g}) + '\n'); ncol += 1
        else:
            G = nx.Graph(); G.add_nodes_from(range(A.n)); G.add_edges_from(edges)
            hit = None
            for k, H in enumerate(OBS):
                for mp in iso.GraphMatcher(G, H).subgraph_monomorphisms_iter():
                    inv = {hh: gg for gg, hh in mp.items()}
                    hit = (k, [inv[hh] for hh in range(H.number_of_nodes())]); break
                if hit: break
            if hit is None:
                print('SURVIVOR', nx.to_graph6_bytes(G, header=False).decode().strip(), file=log, flush=True)
                res = 'SURVIVOR'; break
            k, img0 = hit; H = OBS[k]
            for j in range(A.images + 1):
                pi = list(range(A.n)) if j == 0 else draw()
                img = [pi[x] for x in img0]
                key = hash((k, frozenset(frozenset((img[a], img[b])) for a, b in H.edges())))
                if key in seenB: continue
                seenB.add(key)
                E.add([-E.e(img[a], img[b]) for a, b in H.edges()], s)
                wit.write(json.dumps({'B': k, 'map': img}) + '\n'); nobs += 1
        if it % 500 == 0:
            print(f'{time.time()-t0:.0f}s iter {it} colour {ncol} obstruction {nobs}', file=log, flush=True)
    print(f'RESULT {res} iter {it} colour-clauses {ncol} obstruction-clauses {nobs} lex {len(lexperms)} '
          f'time {time.time()-t0:.0f}s', file=log, flush=True)
    body.close(); wit.close()
    with open(A.out + '.cnf', 'w') as o:
        o.write(f'p cnf {E.nv} {E.ncl}\n')
        with open(A.out + '.body') as b:
            for line in b: o.write(line)
    os.remove(A.out + '.body')
    print(res)


if __name__ == '__main__':
    main()
