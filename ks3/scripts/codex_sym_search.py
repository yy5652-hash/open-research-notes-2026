"""Order-24 CEGAR with recorded lex-leader witnesses and exact graph obstructions."""
import argparse
from array import array
from collections import Counter
import json
from pathlib import Path
import shutil
import time

import networkx as nx
from pysat.solvers import Cadical195

from codex_obstructions import Host, Pattern, load
from sym2_search import Enc2, normaliser_sampler
from sym_search import colouring, make_sigma


def generate(args, enc, solver, witness_file, log):
    cycles = args.type
    n = len(enc.sigma)
    enc.structural(solver)
    graphs = load()
    patterns = [Pattern(g) for g in graphs]
    moved = sum(cycles)
    core_first = cycles == [3, 3, 3]
    draw, structured = normaliser_sampler(n, cycles, args.seed)
    seen_permutations = set()
    seen_clauses = set()
    counts = Counter()

    def record(witness):
        witness_file.write(json.dumps(witness, separators=(',', ':')) + '\n')

    def lex(permutation):
        induced = tuple(enc.var_perm(permutation)[1:])
        if induced in seen_permutations or all(i == v for i, v in enumerate(induced, 1)):
            return
        seen_permutations.add(induced)
        base = enc.lex(permutation, enc.np, solver)
        record({'L': permutation, 'base': base, 'K': enc.np})
        counts['L'] += 1

    def add(witness):
        if 'C' in witness:
            clause = enc.colour_clause(witness['C'])
            tag = 'C'
        else:
            tag = 'B'
            index, image = witness['B'], witness['map']
            clause = [-enc.e(image[a], image[b]) for a, b in graphs[index].edges]
        normalized = sorted(set(clause))
        key = array('h', normalized).tobytes()
        if key in seen_clauses:
            return
        seen_clauses.add(key)
        enc.add(normalized, solver)
        record(witness)
        counts[tag] += 1

    def block_obstruction(edges, vertices, limit=None):
        if len(vertices) < 10:
            return False
        labels = {v: i for i, v in enumerate(vertices)}
        host = Host(len(vertices), [(labels[a], labels[b]) for a, b in edges
                                    if a in labels and b in labels])
        for index, pattern in enumerate(patterns[:limit]):
            if len(pattern.degree) > len(vertices):
                continue
            mapping = host.find(pattern)
            if mapping is None:
                continue
            for j in range(args.images + 1):
                permutation = draw() if j else identity
                image = [permutation[vertices[v]] for v in mapping]
                add({'B': index, 'map': image})
            return True
        return False

    record({'n': n, 'type': cycles, 'sigma': enc.sigma, 'nstruct': enc.ncl, 'round': 2,
            'codex_obstructions': True})
    for permutation in structured():
        lex(permutation)
    for _ in range(args.random_lex):
        lex(draw())
    if args.resume:
        with args.resume.open() as previous:
            old = json.loads(previous.readline())
            if old['n'] != n or old['sigma'] != enc.sigma:
                raise ValueError('Resume witness has a different graph action')
            for row in previous:
                if not row.endswith('\n'):
                    break
                witness = json.loads(row)
                if 'C' in witness or ('B' in witness and old.get('codex_obstructions')):
                    add(witness)
    # Keep the legacy lex witness format; the batch uses separate Codex run paths.
    witness_file.flush()
    print(f'START type={cycles} pair_orbits={enc.np} counts={dict(counts)}',
          file=log, flush=True)
    t0 = time.monotonic()
    identity = list(range(n))
    for iteration in range(1, args.iterations + 1):
        if not solver.solve():
            result = 'UNSAT'
            break
        model = solver.get_model()
        edges = [tuple(sorted(pair)) for pair, idx in enc.poid.items() if model[idx] > 0]
        before = enc.ncl
        ports = {b for a, b in edges if a < moved <= b} if core_first else set()
        if (core_first and block_obstruction(edges, [*range(moved), *sorted(ports)])) or (
                args.early_obstructions and block_obstruction(
                    edges, identity, args.early_obstructions)):
            pass
        elif (colors := colouring(n, edges)) is not None:
            for j in range(args.images + 1):
                permutation = draw() if j else identity
                image = [0] * n
                for v, c in enumerate(colors):
                    image[permutation[v]] = c
                add({'C': image})
        elif not block_obstruction(edges, list(range(n))):
            graph = nx.Graph()
            graph.add_nodes_from(range(n))
            graph.add_edges_from(edges)
            graph6 = nx.to_graph6_bytes(graph, header=False).decode().strip()
            print(f'SURVIVOR {graph6}', file=log, flush=True)
            result = 'SURVIVOR'
            break
        if enc.ncl == before:
            raise RuntimeError('CEGAR model was not blocked')
        if iteration % 200 == 0:
            witness_file.flush()
            print(f'{time.monotonic()-t0:.1f}s iter={iteration} counts={dict(counts)}',
                  file=log, flush=True)
    else:
        result = 'ITER_LIMIT'
    print(f'RESULT {result} iterations={iteration} counts={dict(counts)}',
          file=log, flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--type', type=lambda s: list(map(int, s.split(','))), required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--images', type=int, default=2)
    parser.add_argument('--random-lex', type=int, default=0)
    parser.add_argument('--early-obstructions', type=int, default=0)
    parser.add_argument('--iterations', type=int, default=10**7)
    parser.add_argument('--seed', type=int, default=1)
    parser.add_argument('--resume', type=Path)
    args = parser.parse_args()
    n = 24
    if len(set(args.type)) != 1 or args.type[0] not in (2, 3) or sum(args.type) > n:
        parser.error('Expected a nonidentity order-2 or order-3 cycle type')
    body = args.out.with_suffix('.body')
    with (body.open('x') as stream, args.out.with_suffix('.wit').open('x') as wit,
          args.out.with_suffix('.log').open('x') as log, Cadical195() as solver):
        enc = Enc2(n, make_sigma(n, args.type), stream)
        result = generate(args, enc, solver, wit, log)
    if result == 'UNSAT':
        with args.out.with_suffix('.cnf').open('x') as cnf, body.open() as source:
            cnf.write(f'p cnf {enc.nv} {enc.ncl}\n')
            shutil.copyfileobj(source, cnf)
    body.unlink()
    print(result)


if __name__ == '__main__':
    main()
