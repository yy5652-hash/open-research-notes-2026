"""Exhaust the three transpositions and all incident fixed vertices (standard library)."""
from collections import Counter
from itertools import combinations, product
from math import comb


def attachments():
    # Fixed vertices outside the neighbourhood need no labels in a local view.
    for labels in product(range(-1, 3), repeat=3):
        used = tuple(dict.fromkeys(v for v in labels if v >= 0))
        if used == tuple(range(len(used))):
            yield labels, len(used)


def admissible(n, edges):
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    if any(len(neighbors[u] & neighbors[v]) > 1 for u, v in combinations(range(n), 2)):
        return False
    return all(len(neighbors[v]) >= 3 and
               any((a, b) in edges for a, b in combinations(sorted(neighbors[v]), 2))
               for v in range(6))


def signature(n, edges, deleted=None):
    edges = {e for e in edges if deleted not in e}
    pair_masks = [(1 << a) | (1 << b) for a, b in edges]
    triple_masks = [(1 << a) | (1 << b) | (1 << c)
                    for a, b, c in combinations(range(n), 3)
                    if {(a, b), (a, c), (b, c)} <= edges]
    return {x >> 6 for x in range(1 << n)
            if all(x & m != m for m in pair_masks) and all(x & m for m in triple_masks)}


def classify():
    total = Counter()
    witnesses = Counter()
    for rungs in range(8):
        internal = {(2*i, 2*i+1) for i in range(3) if rungs >> i & 1}
        for choices in product((-1, 0, 1), repeat=3):
            edges = internal.copy()
            for (i, j), sign in zip(combinations(range(3), 2), choices):
                if sign >= 0:
                    edges.update((2*i+b, 2*j+(b ^ sign)) for b in (0, 1))
            for labels, r in attachments():
                n = 6 + r
                joined = edges | {(v, 6+labels[v//2]) for v in range(6) if labels[v//2] >= 0}
                if not admissible(n, joined):
                    continue
                port_pairs = list(combinations(range(6, n), 2))
                for switches in product((False, True), repeat=len(port_pairs)):
                    closed = joined | {e for e, s in zip(port_pairs, switches) if s}
                    if not admissible(n, closed):
                        continue
                    total['locally feasible'] += 1
                    s = signature(n, closed)
                    if any(signature(n, closed, v) == s for v in range(6)):
                        total['deletion'] += 1
                        continue
                    # Recognize the Clifton core directly from the two disjoint bases.
                    assert len(internal) == 1
                    rung = next(iter(internal))
                    outer = [i for i in range(3) if 2*i != rung[0]]
                    p, q = (labels[i] for i in outer)
                    assert p >= 0 and q >= 0 and p != q
                    assert len(edges) == 7 and all(sign >= 0 for sign in choices)
                    check_bases(edges, rung)
                    assert not any(e[0] >= 6 for e in closed)
                    assert s == {x for x in range(1 << r) if not (x >> p & x >> q & 1)}
                    witnesses[r] += 1
    assert sum(witnesses.values()) + total['deletion'] == total['locally feasible']
    return total, witnesses


def check_bases(edges, rung):
    tri = [t for t in combinations(range(6), 3) if set(combinations(t, 2)) <= edges]
    assert len(tri) == 2 and set(tri[0]).isdisjoint(tri[1])
    assert set(tri[0]) | set(tri[1]) == set(range(6))
    assert all(len(set(t) & set(rung)) == 1 for t in tri)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    print('moved patterns', 8 * 3**comb(3, 2), 'port patterns', len(list(attachments())))
    counts, surviving = classify()
    print(dict(counts), 'surviving by port count', dict(sorted(surviving.items())))
