"""Enumerate triangle skeletons and look for one or two forced-1 terminals."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LABELG = ROOT / 'ext/MathCheck/nauty2_8_8/labelg'


@cache
def order(n):
    return [(a,b) for b in range(n) for a in range(b)]


def encode(adj):
    n = len(adj)
    v = 0
    for a,b in order(n):
        v = (v << 1) | ((adj[a] >> b) & 1)
    size = len(order(n))
    v <<= -size % 6
    return bytes([63+n] + [63 + ((v >> shift) & 63) for shift in
                 reversed(range(0, size, 6))])


def decode(g):
    n = g[0]-63
    adj = [0]*n
    for i,(a,b) in enumerate(order(n)):
        if (g[1+i//6]-63) >> (5-i%6) & 1:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
    return adj


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask -= low


def far_pairs(adj):
    far = []
    for i,nb in enumerate(adj):
        reached = (1 << i) | nb
        for _ in range(2):
            for j in tuple(indices(reached)):
                reached |= adj[j]
        far.append(((1 << len(adj))-1) & ~reached)
    return far


def children(adj, limit):
    n = len(adj)
    far = far_pairs(adj)
    for old in range(max(0,n+3-limit),4):
        for vs in combinations(range(n),old):
            if any(not (far[a] >> b) & 1 for a,b in combinations(vs,2)):
                continue
            ext = adj+[0]*(3-old)
            tri = vs+tuple(range(n,len(ext)))
            for u,v in combinations(tri,2):
                ext[u] |= 1 << v
                ext[v] |= 1 << u
            yield encode(ext)


def canon(raw):
    if not raw:
        return set()
    out = subprocess.run([LABELG,'-q'], input=b'\n'.join(sorted(raw))+b'\n',
                         stdout=subprocess.PIPE,check=True)
    result = out.stdout.splitlines()
    if len(result) != len(raw):
        raise RuntimeError('labelg returned a different number of graphs')
    return set(result)


def skeletons(n):
    current = {b'?'}
    while current:
        yield from sorted(current)
        pending = set()
        next_level = set()
        for g in current:
            pending.update(children(decode(g),n))
            if len(pending)>12000:
                next_level |= canon(pending)
                pending.clear()
        current = next_level | canon(pending)


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('n',type=int,choices=range(3,19))
    args=p.parse_args()
    print(dict(sorted(Counter(len(decode(g)) for g in skeletons(args.n)).items())),flush=True)
