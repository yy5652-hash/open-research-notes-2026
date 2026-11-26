"""Load the published real-ray obstructions and replay their exact certificates."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import sys

import networkx as nx

DATA = Path(__file__).resolve().parents[1] / 'runs/codex/kscert'


@lru_cache(maxsize=1)
def load(replay=False):
    if replay:
        sys.path.insert(0, str(DATA / 'tests'))
        from run_certs import check_cert
    graphs = []
    for n in (10, 11, 12, 13):
        with (DATA / f'certs_{n}.json').open() as stream:
            data = json.load(stream)
        if data['schema_version'] != 1 or data['n'] != n:
            raise ValueError(f'Unexpected certificate format for order {n}')
        for cert in data['graphs']:
            listed = [tuple(edge) for edge in cert['edges']]
            if replay:
                # Bind the checked statement straight to the edge set used by SAT.
                exact = dict(cert, indices=[0])
                check_cert(exact, n, [set(listed)])
            graph = nx.Graph()
            graph.add_nodes_from(range(n))
            graph.add_edges_from((a - 1, b - 1) for a, b in listed)
            graphs.append(graph)
    return tuple(graphs)


class Pattern:
    def __init__(self, graph):
        self.neighbors = [tuple(graph[v]) for v in graph]
        self.degree = [len(adj) for adj in self.neighbors]
        self.triangles = [sum(graph.has_edge(a, b) for a in adj for b in adj if a < b)
                          for adj in self.neighbors]


class Host:
    def __init__(self, n, edges):
        self.adj = [0] * n
        for a, b in edges:
            self.adj[a] |= 1 << b
            self.adj[b] |= 1 << a
        self.degree = [bits.bit_count() for bits in self.adj]
        self.triangles = [
            sum((bits & self.adj[v]).bit_count() for v in range(n) if bits & (1 << v)) // 2
            for bits in self.adj
        ]

    def find(self, pattern):
        n = len(pattern.degree)
        domains = [
            sum(1 << v for v, (d, t) in enumerate(zip(self.degree, self.triangles))
                if d >= degree and t >= tri)
            for degree, tri in zip(pattern.degree, pattern.triangles)
        ]
        image = [-1] * n

        def visit(remaining, available, allowed):
            if not remaining:
                return image.copy()
            u = min(remaining, key=lambda w: ((allowed[w] & available).bit_count(),
                                               -pattern.degree[w]))
            others = tuple(v for v in remaining if v != u)
            choices = allowed[u] & available
            while choices:
                bit = choices & -choices
                choices ^= bit
                value = bit.bit_length() - 1
                narrowed = allowed.copy()
                image[u] = value
                for v in pattern.neighbors[u]:
                    narrowed[v] &= self.adj[value]
                found = visit(others, available ^ bit, narrowed)
                if found is not None:
                    return found
            return None

        return visit(tuple(range(n)), (1 << len(self.degree)) - 1, domains)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    graphs = load(replay=True)
    print(f'EXACT_REPLAY_OK graphs={len(graphs)}')
