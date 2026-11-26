"""Exact partial cover in the 28-real-coordinate Cayley chart for nine columns.

The coarse search stops after two extra columns exceed its small-coordinate
threshold. Each remaining cell is either excluded, Hesse-certified or reported.
"""
from argparse import ArgumentParser
from collections import Counter
import json
from fractions import Fraction as F
from functools import lru_cache
from math import prod

from codex_round3_hesse import hesse_cell, right_inverse_bound

DIM = 28
GROUPS = tuple(tuple((r, j, part) for r in range(3)
                     for part in range(1 if r == 0 or j == 0 else 2))
               for j in range(6))
COORD = sum(GROUPS, ())
assert len(COORD) == DIM
# Represent endpoints as integers in units of 1/256.
CUTS = (-256, -152, -128, -1, 1, 128, 152, 256)
PARTS = tuple(zip(CUTS, CUTS[1:]))


def near_four_bound():
    tail = F(1, 384)
    ratio = (tail/(1-tail) + F(4, 3)*tail)/(1-tail)
    assert ratio < F(1, 150)
    t = F(4, 5)
    y = 6*t-1
    assert y > 2 and y**3-12*y-8 > 0  # strict upper bound on h


def cover(emit_frontier=False):
    right_inverse_bound()
    centre = hesse_cell()
    fine_scale = 2**480
    coarse_unit = fine_scale//256
    hbox = [(c-1, c+1) for c in centre]
    counts = Counter()
    volumes = Counter()
    offsets = [sum(map(len, GROUPS[:j])) for j in range(6)]

    @lru_cache(None)
    def distance(interval):
        lo, hi = interval
        return max(lo, -hi, 0)**2

    def visit(box, group, coord, large):
        lower = [distance(iv) for iv in box]
        unit = 256**2
        row_lower = [sum(v for (r, _, _), v in zip(COORD, lower) if r == a)
                     for a in range(3)]
        col_lower = [sum(v for (_, j, _), v in zip(COORD, lower) if j == a)
                     for a in range(6)]
        impossible = any(3*v > unit for v in col_lower) or any(
            v >= unit or 4*v*unit > 6*(unit-v)**2 for v in row_lower)
        if impossible or len(large) >= 2 or group == len(GROUPS):
            if impossible:
                label = "outside_max_volume_chart"
            elif len(large) <= 1:
                # Remove a possible fourth core column. Other tail columns
                # of V have norms at most 2 times the corresponding X norms.
                remove = large[0] if large else 0
                upper_sq = sum(max(abs(lo), abs(hi))**2
                               for (_, j, _), (lo, hi) in zip(COORD, box)
                               if j != remove)
                assert 4*upper_sq*384 <= 256**2
                label = "certified_at_four_fifths"
            else:
                label = "unresolved"
            fine = [(lo*coarse_unit, hi*coarse_unit) for lo, hi in box]
            def record(name, region):
                if emit_frontier and name == "unresolved":
                    print(json.dumps({"bounds_2_to_minus_480": region}, separators=(",", ":")))
                counts[name] += 1
                volumes[name] += prod(hi-lo for lo, hi in region)
            overlap = [(max(lo, left), min(hi, right))
                       for (lo, hi), (left, right) in zip(fine, hbox)]
            if label == "unresolved" and all(lo < hi for lo, hi in overlap):
                for idx, (left, right) in enumerate(overlap):
                    lo, hi = fine[idx]
                    if lo < left:
                        piece = fine.copy()
                        piece[idx] = (lo, left)
                        record("unresolved", piece)
                    if right < hi:
                        piece = fine.copy()
                        piece[idx] = (right, hi)
                        record("unresolved", piece)
                    fine[idx] = (left, right)
                record("certified_Hesse", fine)
            else:
                record(label, fine)
            return
        idx = offsets[group] + coord
        for part in PARTS:
            child = list(box)
            child[idx] = part
            if part == (-1, 1):
                if coord+1 == len(GROUPS[group]):
                    visit(child, group+1, 0, large)
                else:
                    visit(child, group, coord+1, large)
            else:
                visit(child, group+1, 0, large+(group,))

    visit([(-256, 256)]*DIM, 0, 0, ())
    assert sum(volumes.values()) == (2*fine_scale)**DIM
    assert volumes["certified_Hesse"] == 2**DIM
    assert counts["unresolved"] > 0
    print("PARTIAL 28-dimensional cover", dict(counts),
          "exact total volume checked")


if __name__ == "__main__":
    near_four_bound()
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", action="store_true",
                        help="also print exact unresolved boxes as JSON lines")
    cover(parser.parse_args().frontier)
