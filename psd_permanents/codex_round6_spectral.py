"""Replay the two round-five covers with the referee's exact order guard."""
import sys
from fractions import Fraction

import codex_round5_spectral as spectral


def main():
    if not __debug__:
        sys.exit("Run with Python assertions enabled")
    original = spectral.proposal
    count = 0

    def guarded(d, values):
        nonlocal count
        r, k, ns = original(d, values)
        assert len(ns) == d and all(type(x) is int for x in ns)
        assert ns[-1] == 0 and all(a >= b for a, b in zip(ns, ns[1:]))
        count += 1
        return r, k, ns

    spectral.proposal = guarded
    try:
        assert spectral.cover(10, Fraction(33, 100), 4)
        assert spectral.cover(5, Fraction(3, 10), 4)
    finally:
        spectral.proposal = original
    assert count == 110878
    print("Ordered integer proposals checked:", count)


if __name__ == "__main__":
    main()
