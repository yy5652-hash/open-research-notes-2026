"""Replay both inherited frontiers. All acceptance predicates use integers or rationals."""
import argparse
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
import json
from math import isqrt

from codex_round3_general import COORD, cover, near_four_bound
from codex_round4_cover import PILOT, SCALE, clip, run, volume


def chart_excluded(box):
    # X=(9/40) Z+R with ||R|| <= 1/5, |Z_ij| <= 1.
    excess = [[0]*6 for _ in range(3)]
    sq = [[0]*6 for _ in range(3)]
    for (r, j, _), (lo, hi) in zip(COORD, box):
        sq[r][j] += max(lo, -hi, 0)**2
    for r in range(3):
        for j in range(6):
            excess[r][j] = max(40*isqrt(sq[r][j])-9*SCALE, 0)**2
    cap = (8*SCALE)**2
    return (any(sum(row) > cap for row in excess)
            or any(sum(col) > cap for col in zip(*excess))
            or sum(map(sum, excess)) > 3*cap)


def two_core(box):
    # A^2 = I-4K(I+K)^(-2) >= I-4K. The tail labels may be tiny.
    upper = [0,0,0]
    for (r,_,_), (lo,hi) in zip(COORD,box):
        upper[r] += max(abs(lo),abs(hi))**2
    return sum(1000*v <= SCALE**2 for v in upper) >= 2


def two_core_proof():
    m = F(249,250)
    wmax = 3-2*m
    s = F(4,5)*wmax/m
    angle = F(8,125)
    assert angle**2 >= 1-m
    assert s*angle+F(2,3)*F(4,5)*(wmax-m)/m < (1-s)/3


def tube_proof():
    # Retain the six axial coordinates and the real scan. Other 21 go to zero.
    cross = F(3, 8*64)
    diag = 2*F(3, 8)**2 + F(1, 64)**2
    k = diag+cross
    core = (1-k)/(1+k)
    length = min(core, F(1, 4)/(1+k))
    assert core > F(1, 2)
    assert 2*cross/core < F(1, 5)
    assert (cross+(1+diag)/8)/(1-cross/8) < F(1, 5)
    assert (F(5, 13)**2+F(12, 13)**2 == 1 and
            F(23, 25)*F(2, 5) < F(5, 13) and F(23, 25) < F(12, 13))
    ref = F(23, 26)
    assert 3*ref/(2+ref) == F(23, 25)
    # Rational overestimate of 2 sqrt(21)/8192.
    d = F(19, 2*8192)
    assert d*d > 4*F(21, 8192**2)
    assert 3*(2*d/length+(d/length)**2) < (1-F(4, 5)/ref)/2


class Frontier:
    def __init__(self, emit):
        self.count, self.vol = Counter(), Counter()
        self.emit = emit
        self.input_volume = 0

    def write(self, line):
        if line.startswith('{"bounds_2_to_minus_480"'):
            box = tuple(map(tuple, json.loads(line)['bounds_2_to_minus_480']))
            if chart_excluded(box):
                label = 'outside_chart'
            elif two_core(box):
                label = 'two_core_support'
            elif clip(box, PILOT) == box:
                label = 'tube_dual'
            else:
                label = 'unresolved'
            self.count[label] += 1
            before = volume(box)
            self.input_volume += before
            if label == 'unresolved':
                # Outward dyadic rounding preserves every physical chart point.
                cap = (17*SCALE+39)//40
                box = tuple((max(lo,-cap),min(hi,cap)) for lo,hi in box)
                assert all(lo<hi for lo,hi in box)
                self.vol['removed_slabs'] += before-volume(box)
            self.vol[label] += volume(box)
            if self.emit and label == 'unresolved':
                self.emit.write(json.dumps({'bounds_2_to_minus_480':box},separators=(',',':'))+'\n')
        return len(line)

    def flush(self):
        pass


def check(which, emit):
    import sys
    import hashlib
    two_core_proof()
    tube_proof()
    near_four_bound()
    stream = Frontier(sys.stdout if emit else None)
    with redirect_stdout(stream):
        (cover if which == 3 else run)(True)
    assert sum(stream.count.values()) == {3:4795, 4:5053}[which]
    assert stream.count['outside_chart'] and stream.count['unresolved']
    assert sum(stream.vol.values()) == stream.input_volume
    if which == 4:
        assert stream.count['tube_dual'] == 42
        assert stream.vol['tube_dual'] == 117*volume(PILOT)//128
    digest = lambda n: hashlib.sha256(str(n).encode()).hexdigest()
    print('frontier', which, dict(stream.count), 'remaining integer volume SHA256',
          digest(stream.vol['unresolved']), 'remaining coordinate volume fraction',
          float(F(stream.vol['unresolved'],stream.input_volume)))
    return stream


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--frontier', choices=(3,4), type=int)
    args = parser.parse_args()
    if args.frontier:
        check(args.frontier, True)
    else:
        a, b = check(3, False), check(4, False)
        assert 0 < b.vol['unresolved'] < a.vol['unresolved']
