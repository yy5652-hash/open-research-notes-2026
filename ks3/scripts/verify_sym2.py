"""Independent, streaming re-derivation of a round-2 CNF (sym2_search.py). Separately written; imports nothing from
the search scripts. Checks, in file order:
  1. sigma is a permutation of the claimed cycle type; numbering of pair / triple orbit variables.
  2. first nstruct clauses = structural clauses re-derived here (multiset).
  3. each witness group, in order:
     L pi base K : pi is a permutation with pi sigma pi^-1 = sigma^k, gcd(k, ord sigma) = 1 (normaliser of <sigma>);
                   base = next free variable; the K-step lex encoding of x <=lex x o P_pi is re-derived and must
                   match the next clauses exactly (aux vars base..base+K-1).
     C f         : clause = OR(edges inside f^-1(1)) OR OR(triangles inside f^-1(0)).
     B k h       : h injective, clause = NOT(all h-images of edges of obstruction k).
  4. header variable / clause counts.
Usage: verify_sym2.py PREFIX   (PREFIX.cnf, PREFIX.wit)"""
import itertools, json, math, os, sys
from collections import Counter
import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBS = [nx.from_graph6_bytes(l.strip().encode())
       for l in open(os.path.join(ROOT, 'ext/MathCheck/embedability/min_nonembed_graph_10-12.txt')) if l.strip()]


def ctype(s):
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
        if c in num: continue
        nxt += 1; cur = c
        while cur not in num:
            num[cur] = nxt; cur = tuple(sorted(s[x] for x in cur))
    return num, nxt


def norm(cl):
    st = set(cl)
    if any(-l in st for l in st): return None
    return tuple(sorted(st))


def compose(a, b): return [a[b[i]] for i in range(len(b))]


def main():
    pre = sys.argv[1]
    wf = open(pre + '.wit'); hdr = json.loads(wf.readline())
    n = hdr['n']; s = hdr['sigma']
    assert sorted(s) == list(range(n))
    assert ctype(s) == sorted(hdr['type'] + [1] * (n - sum(hdr['type'])), reverse=True)
    order = 1
    for L in ctype(s): order = order * L // math.gcd(order, L)
    powers = {}; p = list(range(n))
    for k in range(order): powers[tuple(p)] = k; p = compose(s, p)
    P, npair = numbering(n, s, 2); T3, ntri = numbering(n, s, 3)
    e = lambda a, b: P[tuple(sorted((a, b)))]
    t = lambda a, b, c: npair + T3[tuple(sorted((a, b, c)))]
    orb_members = {}
    for pr, k in P.items(): orb_members.setdefault(k, pr)
    cf = open(pre + '.cnf'); nv, nc = map(int, cf.readline().split()[2:4])
    def nextcl():
        L = cf.readline(); assert L, 'cnf ended early'
        return tuple(int(x) for x in L.split()[:-1])
    want = Counter(); reps = {}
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
        mult = Counter(e(v, u) for u in range(n) if u != v); keys = sorted(mult)
        Rs = [set()] + [{x} for x in keys if mult[x] <= 2] + \
             [{x, y} for x, y in itertools.combinations(keys, 2) if mult[x] + mult[y] <= 2]
        for R in Rs: want[norm([x for x in keys if x not in R])] += 1
        want[norm([t(v, a, b) for a, b in itertools.combinations([u for u in range(n) if u != v], 2)])] += 1
    got = Counter(norm(nextcl()) for _ in range(hdr['nstruct']))
    assert got == want, 'structural mismatch'
    nxt_var = npair + ntri; cnt = hdr['nstruct']; nL = nC = nB = 0; used = Counter()
    for line in wf:
        line = line.strip()
        if not line: continue
        w = json.loads(line)
        if 'L' in w:
            pi = w['L']; assert sorted(pi) == list(range(n)), 'L not a permutation'
            inv = [0] * n
            for i, x in enumerate(pi): inv[x] = i
            conj = compose(compose(pi, s), inv)          # pi sigma pi^-1
            k = powers.get(tuple(conj)); assert k is not None and math.gcd(k, order) == 1, 'pi not in normaliser'
            assert w['base'] == nxt_var + 1, 'aux base'
            Pv = {kk: P[tuple(sorted((pi[a], pi[b])))] for kk, (a, b) in orb_members.items()}
            prev = None
            for i in range(1, w['K'] + 1):
                ei = nxt_var + 1; nxt_var += 1
                pr = [] if prev is None else [-prev]
                if Pv[i] != i:
                    exp = [pr + [-i, Pv[i]], pr + [i, Pv[i], ei], pr + [-i, -Pv[i], ei]]
                else:
                    exp = [pr + [ei]]
                for cl in exp:
                    assert norm(nextcl()) == norm(cl), 'lex clause mismatch'; cnt += 1
                prev = ei
            nL += 1
        elif 'C' in w:
            f = w['C']; ones = [i for i in range(n) if f[i]]; zeros = [i for i in range(n) if not f[i]]
            d = [e(a, b) for a, b in itertools.combinations(ones, 2)] + \
                [t(a, b, c) for a, b, c in itertools.combinations(zeros, 3)]
            assert norm(nextcl()) == norm(d), 'colour clause mismatch'; cnt += 1; nC += 1
        else:
            H = OBS[w['B']]; h = w['map']
            assert len(set(h)) == len(h) == H.number_of_nodes()
            assert norm(nextcl()) == norm([-e(h[a], h[b]) for a, b in H.edges()]), 'obstruction mismatch'
            cnt += 1; nB += 1; used[w['B']] += 1
    assert cf.readline() == '', 'extra clauses in cnf'
    assert cnt == nc and nxt_var == nv, ('counts', cnt, nc, nxt_var, nv)
    print(f'VERIFY2_OK n={n} type={hdr["type"]} vars={nv} clauses={nc} structural={hdr["nstruct"]} lex_perms={nL} '
          f'colour={nC} obstruction={nB} obstructions_used={dict(used)}')


if __name__ == '__main__':
    main()
