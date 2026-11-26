"""Exact port projection for three through six transpositions."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def port_labels(k):
    if k == 0:
        yield ()
        return
    for seq in port_labels(k-1):
        for p in range(-1, max(seq, default=-1)+2):
            yield seq+(p,)


def images(k, rungs, signs, pairs):
    # Vertex flips on the endpoints toggle a matching between straight and crossed.
    for perm in permutations(range(k)):
        order = [pairs.index(tuple(sorted((perm[i], perm[j])))) for i,j in pairs]
        renamed = sum((1 << perm[i]) for i in range(k) if (rungs >> i) & 1)
        for flip in range(1 << (k-1)):  # global simultaneous flip fixes every matching
            edge = [-1]*len(pairs)
            for idx,(i,j) in enumerate(pairs):
                if signs[idx] >= 0:
                    edge[order[idx]] = signs[idx] ^ ((flip >> i ^ flip >> j) & 1)
            yield renamed, tuple(edge)


@cache
def bits(n):
    # Bit j represents colouring j. Low bits in j are the moved colours.
    all_bits = (1 << (1 << n))-1
    return [all_bits // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)]


@cache
def separates(r, bad):
    # Strict integer separation from the uniform marginal vector (1/3,...,1/3).
    for weights in product((-1,0,1), repeat=r):
        if all(3 * sum(w for i,w in enumerate(weights) if x >> i & 1) > sum(weights) for x in bad):
            return True
    return False


def direct_signature(m, r, adj, deleted):
    # Independent evaluation by selecting a unit in each triangle. Vertices
    # outside the triangles may all be left zero apart from prescribed port ones.
    triangles=[(1<<a)|(1<<b)|(1<<c) for a,b,c in combinations(range(m+r),3)
               if not deleted & ((1<<a)|(1<<b)|(1<<c)) and
               adj[a] & (1<<b) and adj[a] & adj[b] & (1<<c)]
    def feasible(pos, neg):
        if any(pos & (1<<i) and pos & v for i,v in enumerate(adj)):
            return False
        for tri in triangles:
            if pos & tri:
                continue
            left = tri & ~neg
            while left:
                unit = left & -left
                left ^= unit
                if feasible(pos | unit, neg):
                    return True
            return False
        return True
    return frozenset(x for x in range(1<<r) if feasible(x<<m, (((1<<r)-1)^x)<<m))


def classify_graph(m, r, adj, hist, patterns=(), residuals=None, cross=False):
    n = m+r
    ones = bits(n)
    constraints = []
    # For each forbidden event store its vertex support and all violating colours.
    for u,v in combinations(range(n), 2):
        if not adj[u] >> v & 1:
            continue
        constraints.append(((1 << u) | (1 << v), ones[u] & ones[v]))
        for w in range(v+1, n):
            if adj[u] & adj[v] & (1 << w):
                constraints.append(((1 << u) | (1 << v) | (1 << w), ~(ones[u]|ones[v]|ones[w])))
    width = 1 << m
    chunk = (1 << width)-1

    def relation(deleted):
        colors = (1 << (1 << n))-1
        for support, forbidden in constraints:
            if not support & deleted:
                colors &= ~forbidden
        result=frozenset(u for u in range(1 << r) if (colors >> (u*width)) & chunk)
        if cross and result != direct_signature(m,r,adj,deleted):
            raise ValueError('Independent port projection mismatch')
        return result

    sig = relation(0)
    if any(relation(1 << v) == sig for v in range(m)):
        hist['deletion'] += 1
        return
    if patterns:
        from codex_obstructions import Host
        host = Host(n, [(i,j) for i,j in combinations(range(n),2) if adj[i] >> j & 1])
        for pat in patterns:
            if len(pat.degree)>n:
                break
            image = host.find(pat)
            if image is not None:
                assert len(set(image)) == len(image)
                assert all(adj[image[u]] & (1 << image[v]) for u,ns in enumerate(pat.neighbors) for v in ns)
                hist['obstruction'] += 1
                return
    hist['survives'] += 1
    # Can the exterior be properly 3-coloured? Each one-colour indicator is
    # then a valid 010-colouring. Test all ways those classes can meet the ports.
    portedges = [(i,j) for i,j in combinations(range(r),2) if adj[m+i] & (1 << (m+j))]
    for part in product(range(3), repeat=r):
        if any(part[i]==part[j] for i,j in portedges):
            continue
        if all(sum(1 << i for i in range(r) if part[i]==c) not in sig for c in range(3)):
            hist['compatible with 3-colour test'] += 1
            break
    else:
        hist['requires exterior chromatic number >=4'] += 1
    # On port colours valid in the exterior, is failure exactly p=q=1?
    exterior = [(x, x in sig) for x in range(1 << r)
                if not any(x >> i & x >> j & 1 for i,j in portedges)
                and all(any(x >> i & 1 for i in t) for t in combinations(range(r),3)
                        if all((a,b) in portedges for a,b in combinations(t,2)))]
    bad = [x for x, allowed in exterior if not allowed]
    if bad and any(all(x & (1 << i) for x in bad) for i in range(r)):
        hist['requires a forced 1'] += 1
    if bad and any(all(x & ((1 << i) | (1 << j)) for x in bad)
                   for i,j in combinations(range(r),2)):
        hist['requires a pair never both 0'] += 1
    if separates(r, tuple(bad)):
        hist['separated from uniform thirds'] += 1
    elif residuals is not None:
        residuals.add((r,tuple(bad), tuple(adj)))
    if any(all(ok == (not (x >> i & x >> j & 1)) for x,ok in exterior)
           for i,j in combinations(range(r),2)):
        hist['exact two-true conflict'] += 1


def representatives(k):
    m = 2*k
    pairs = list(combinations(range(k),2))
    seen = set()
    for rung in range(1 << k):
        for sign in product((-1,0,1), repeat=len(pairs)):
            if (rung, sign) in seen:
                continue
            seen.update(images(k,rung,sign,pairs))
            yield rung, sign
    assert len(seen) == 2**k * 3**len(pairs)


def switched_representatives(k):
    # Unlabelled simple quotient, then fix zero signs along a spanning forest.
    # Rung subsets and signs on other edges may repeat isomorphic cases.
    pairs = list(combinations(range(k),2))
    perms = [[pairs.index(tuple(sorted((p[i],p[j])))) for i,j in pairs]
             for p in permutations(range(k))]
    seen = set()
    for mask in range(1 << len(pairs)):
        if mask in seen:
            continue
        present = [i for i in range(len(pairs)) if mask >> i & 1]
        seen.update(sum(1 << p[i] for i in present) for p in perms)
        parts = list(range(k))
        chords = []
        for e in present:
            i,j = pairs[e]
            if parts[i] == parts[j]:
                chords.append(e)
            else:
                a,b = parts[i],parts[j]
                parts = [a if x==b else x for x in parts]
        for chord_bits in range(1 << len(chords)):
            sign = [0 if i in present else -1 for i in range(len(pairs))]
            for j,e in enumerate(chords):
                sign[e] = chord_bits >> j & 1
            for rung in range(1 << k):
                yield rung, sign
    assert len(seen) == 1 << len(pairs)


def enumerate_type(k, omit_port_edges=False, patterns=(), residuals=None, cross=False):
    m = 2*k
    pairs = list(combinations(range(k),2))
    hist = Counter()
    cases = switched_representatives(k) if k>=5 else representatives(k)
    for rung, sign in cases:
        hist['internal representatives'] += 1
        edges = [(2*i,2*i+1) for i in range(k) if rung >> i & 1]
        for (i,j),s in zip(pairs,sign):
            if s >= 0:
                edges.extend((2*i+b,2*j+(s^b)) for b in (0,1))
        inside = adjacency(m,edges)
        if min(v.bit_count() for v in inside) < 2 or not squarefree(inside):
            continue
        for labels in port_labels(k):
            r = max(labels)+1
            joined = edges + [(v,m+labels[v//2]) for v in range(m) if labels[v//2] >= 0]
            partial = adjacency(m+r,joined)
            if not squarefree(partial) or any(partial[v].bit_count()<3 or
                    not any(partial[v] & partial[u] for u in range(m+r) if partial[v] >> u & 1)
                    for v in range(m)):
                continue
            # No moved vertex has two distinct ports. Adding port-port edges
            # cannot repair a missing triangle at a moved vertex.
            possible = list(combinations(range(m,m+r),2))
            for mask in range(1 if omit_port_edges else (1 << len(possible))):
                adj = adjacency(m+r, joined + [e for i,e in enumerate(possible) if mask >> i & 1])
                if squarefree(adj):
                    hist['interfaces'] += 1
                    classify_graph(m,r,adj,hist,patterns,residuals,cross)
    return hist


def adjacency(n, edges):
    adj = [0]*n
    for a,b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return adj


def squarefree(adj):
    return all((a & b).bit_count() <= 1 for a,b in combinations(adj,2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('k', type=int, choices=(3,4,5,6))
    parser.add_argument("--omit-port-edges", action="store_true")
    parser.add_argument("--obstructions", action="store_true")
    parser.add_argument("--cross-check", action="store_true")
    parser.add_argument("--show-residuals", action="store_true")
    args = parser.parse_args()
    patterns = ()
    if args.obstructions:
        from codex_obstructions import Pattern, load
        patterns = [Pattern(g) for g in load(replay=True)]
    residuals = set() if args.show_residuals else None
    print(dict(enumerate_type(args.k, args.omit_port_edges, patterns, residuals, args.cross_check)))
    if residuals is not None:
        for item in sorted(residuals):
            print(item)
