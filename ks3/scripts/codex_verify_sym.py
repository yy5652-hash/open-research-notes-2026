"""Strict file validation and independent structural/lex/witness re-derivation."""
import argparse
import json
from pathlib import Path
import sys

from codex_obstructions import load
import verify_sym2


def check(prefix, expected=None):
    if not __debug__:
        raise RuntimeError('Run the legacy checker with assertions enabled')
    with prefix.with_suffix('.wit').open() as file:
        header = json.loads(file.readline())
        n, kind = header['n'], header['type']
        assert n == 24 and kind and kind[0] in (2, 3)
        assert all(p == kind[0] for p in kind) and sum(kind) <= n
        if expected is not None:
            assert kind == expected, 'unexpected cycle type'
        assert header['round'] == 2
        num_pairs = verify_sym2.numbering(n, header['sigma'], 2)[1]
        for line in file:
            w = json.loads(line)
            if set(w) == {'C'}:
                assert len(w['C']) == n and all(type(c) is int and c in (0, 1) for c in w['C'])
            elif set(w) == {'B', 'map'}:
                assert type(w['B']) is int and 0 <= w['B'] < len(load())
                assert all(type(v) is int and 0 <= v < n for v in w['map'])
            elif set(w) == {'L', 'base', 'K'}:
                assert 1 <= w['K'] <= num_pairs
            else:
                raise ValueError('Unknown witness format')
    with prefix.with_suffix('.cnf').open() as file:
        p, fmt, nvars, nclauses = file.readline().split()
        assert (p, fmt) == ('p', 'cnf')
        nvars, nclauses = int(nvars), int(nclauses)
        count = 0
        for line in file:
            literals = tuple(map(int, line.split()))
            assert literals and literals[-1] == 0
            assert all(0 < abs(lit) <= nvars for lit in literals[:-1])
            count += 1
        assert count == nclauses
    verify_sym2.OBS = load(replay=True)
    verify_sym2.main()
    print(f'VERIFY_CODEX_OK n={n} type={kind} exact_obstructions={len(verify_sym2.OBS)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prefix', type=Path)
    parser.add_argument('--expect-type', type=lambda s: list(map(int, s.split(','))))
    args = parser.parse_args()
    sys.argv[1] = str(args.prefix)
    check(args.prefix, args.expect_type)
