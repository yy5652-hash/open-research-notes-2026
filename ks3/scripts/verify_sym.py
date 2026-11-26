"""Independent re-derivation of the CNF written by sym_search.py (separately written; shares no code with it).
Checks:
  1. sigma has the claimed cycle type.
  2. variable numbering: pair orbits numbered by first appearance in lexicographic order of pairs, then triple orbits.
  3. the first nstruct clauses are exactly (as a multiset of sorted clauses) the structural clauses re-derived here
     from the definitions (triangle definitions, no C4, min degree >= 3, every vertex in a triangle).
  4. every later clause equals the clause re-derived from its witness:
       C f   : OR of edges inside f^-1(1) and triangles inside f^-1(0)   (sound for ANY f: if all absent, f colours G)
       B k h : NOT(all h-images of the edges of obstruction k), h injective
  5. reports which obstructions were used (their non-embeddability must be certified separately).
Usage: verify_sym.py PREFIX      (reads PREFIX.cnf and PREFIX.wit)"""
import itertools, json, os, sys
from collections import Counter
import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBS = [nx.from_graph6_bytes(l.strip().encode())
       for l in open(os.path.join(ROOT, 'ext/MathCheck/embedability/min_nonembed_graph_10-12.txt')) if l.strip()]


def cycle_type(s):
    seen = [False] * len(s); out = []
    for v in range(len(s)):
        if not seen[v]:
            L = 0; x = v
            while not seen[x]: seen[x] = True; x = s[x]; L += 1
            out.append(L)
    return sorted(out, reverse=True)


def numbering(n, s, r):
    num = {}; nxt = 0
    for c in itertools.combinations(range(n), r):
        key = tuple(sorted(c))
        if key in num: continue
        nxt += 1; cur = key
        for _ in range(10 ** 6):
            if cur in num: break
            num[cur] = nxt; cur = tuple(sorted(s[x] for x in cur))
    return num, nxt


def norm(cl):
    st = set(cl)
    if any(-l in st for l in st): return None
    return tuple(sorted(st))


def main():
    pre = sys.argv[1]
    W = [json.loads(l) for l in open(pre + '.wit')]
    hdr = W[0]; n = hdr['n']; s = hdr['sigma']
    assert sorted(s) == list(range(n)), 'sigma not a permutation'
    typ = sorted(hdr['type'] + [1] * (n - sum(hdr['type'])), reverse=True)
    assert cycle_type(s) == typ, ('cycle type', cycle_type(s), typ)
    P, npair = numbering(n, s, 2); T3, ntri = numbering(n, s, 3)
    e = lambda a, b: P[tuple(sorted((a, b)))]
    t = lambda a, b, c: npair + T3[tuple(sorted((a, b, c)))]
    lines = open(pre + '.cnf').read().split('\n')
    nv, nc = map(int, lines[0].split()[2:4]); assert nv == npair + ntri, 'var count'
    cls = [tuple(int(x) for x in L.split()[:-1]) for L in lines[1:] if L.strip()]
    assert len(cls) == nc, 'clause count'
    want = Counter()
    reps = {}
    for c3, k in T3.items(): reps.setdefault(k, c3)
    for k, (a, b, c) in reps.items():
        tv = npair + k; E = [e(a, b), e(a, c), e(b, c)]
        for x in E: want[norm([-tv, x])] += 1
        want[norm([tv] + [-x for x in E])] += 1
    for q in itertools.combinations(range(n), 4):
        for a, b, c, d in [(q[0], q[1], q[2], q[3]), (q[0], q[1], q[3], q[2]), (q[0], q[2], q[1], q[3])]:
            cl = norm([-e(a, b), -e(b, c), -e(c, d), -e(d, a)])
            if cl: want[cl] += 1
    for v in range(n):
        mult = Counter(e(v, u) for u in range(n) if u != v)
        keys = sorted(mult)
        Rs = [set()] + [{x} for x in keys if mult[x] <= 2] + \
             [{x, y} for x, y in itertools.combinations(keys, 2) if mult[x] + mult[y] <= 2]
        for R in Rs:
            want[norm([x for x in keys if x not in R])] += 1
        want[norm([t(v, a, b) for a, b in itertools.combinations([u for u in range(n) if u != v], 2)])] += 1
    got = Counter(norm(c) for c in cls[:hdr['nstruct']])
    assert got == want, ('structural mismatch', sum((got - want).values()), sum((want - got).values()))
    used = Counter(); nC = nB = 0
    rest = cls[hdr['nstruct']:]; assert len(rest) == len(W) - 1, ('witness count', len(rest), len(W) - 1)
    for cl, w in zip(rest, W[1:]):
        if 'C' in w:
            f = w['C']; assert len(f) == n
            ones = [i for i in range(n) if f[i]]; zeros = [i for i in range(n) if not f[i]]
            d = [e(a, b) for a, b in itertools.combinations(ones, 2)] + \
                [t(a, b, c) for a, b, c in itertools.combinations(zeros, 3)]
            assert norm(cl) == norm(d), 'colour clause mismatch'; nC += 1
        else:
            H = OBS[w['B']]; h = w['map']
            assert len(set(h)) == len(h) == H.number_of_nodes(), 'map not injective'
            assert norm(cl) == norm([-e(h[a], h[b]) for a, b in H.edges()]), 'obstruction clause mismatch'
            used[w['B']] += 1; nB += 1
    print(f'VERIFY_OK n={n} type={hdr["type"]} vars={nv} clauses={nc} structural={hdr["nstruct"]} '
          f'colour={nC} obstruction={nB} obstructions_used={dict(used)}')


if __name__ == '__main__':
    main()
