"""Finite, volume-accounted global chart pilot at 4/5 (Hesse cap at h)."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from math import prod
import argparse
import json

from codex_round3_general import COORD, cover, near_four_bound

SCALE = 1 << 480
AXES = {i for i,(r,j,part) in enumerate(COORD) if r==j//2 and part==0}
SCAN = COORD.index((1,0,0))
assert len(AXES)==6 and SCAN not in AXES
PILOT = tuple((SCALE//8,3*SCALE//8) if i in AXES else
              (-SCALE//64,SCALE//64) if i==SCAN else
              (-SCALE//8192,SCALE//8192) for i in range(28))


def volume(box):
    return prod(hi-lo for lo,hi in box)


def clip(box, region):
    overlap = tuple((max(lo,a),min(hi,b)) for (lo,hi),(a,b) in zip(box,region))
    return overlap if all(lo<hi for lo,hi in overlap) else None


def difference(box, inside):
    rest=list(box)
    for i,(a,b) in enumerate(inside):
        lo,hi=rest[i]
        if lo<a:
            yield (*rest[:i],(lo,a),*rest[i+1:])
        if b<hi:
            yield (*rest[:i],(b,hi),*rest[i+1:])
        rest[i]=(a,b)
    assert tuple(rest)==inside


def certificate(box, use_min=False):
    # Keep the six axial coordinates as free variables in the reference POVM.
    upper_k=2*max(F(box[i][1],SCALE)**2 for i in AXES)
    low_x=min(F(box[i][0],SCALE) for i in AXES)
    length=min(1-upper_k,2*low_x)/(1+upper_k)
    assert length>0
    def size(lo,hi):
        return max(lo,-hi,0) if use_min else max(abs(lo),abs(hi))
    sq=sum(F(size(*iv),SCALE)**2 for i,iv in enumerate(box) if i not in AXES)
    return 4*64**2*sq <= length**2


def run(emit):
    from codex_round4_box import box as central_box, verify
    from codex_round4_box_witness import ROWS
    verify(ROWS)
    interior = central_box(SCALE)
    assert clip(interior,PILOT) is None
    near_four_bound()
    assert F(2,64)+F(1,64**2)<F(1,30)
    counts=Counter()
    vols=Counter()
    old_volume=0
    def record(label, box):
        counts[label]+=1
        vols[label]+=volume(box)
        if emit and label in ('retained','tube_unresolved'):
            print(json.dumps({'bounds_2_to_minus_480':box}),file=output)
    def visit(box, depth):
        if certificate(box):
            record('tube_certified',box)
        elif depth==8 or not certificate(box,use_min=True):
            record('tube_unresolved',box)
        else:
            lo,hi=box[SCAN]
            mid=(lo+hi)//2
            assert lo<mid<hi
            counts['tube_splits']+=1
            for interval in ((lo,mid),(mid,hi)):
                child=list(box)
                child[SCAN]=interval
                visit(tuple(child),depth+1)
    def outside_tube(box):
        inside=clip(box,interior)
        if inside is None:
            record('retained',box)
        else:
            for piece in difference(box,inside):
                record('retained',piece)
            record('rank_SDP_certified',inside)
    class Frontier:
        def write(self,s):
            nonlocal old_volume
            if not s.startswith('{"bounds_2_to_minus_480"'):
                return len(s)
            box=tuple(map(tuple,json.loads(s)['bounds_2_to_minus_480']))
            old_volume+=volume(box)
            inside=clip(box,PILOT)
            if inside is None:
                outside_tube(box)
            else:
                counts['old_leaf_intersections']+=1
                for piece in difference(box,inside):
                    outside_tube(piece)
                visit(inside,0)
            return len(s)
        def flush(self):
            pass
    import sys
    output=sys.stdout
    with redirect_stdout(Frontier()):
        cover(True)
    assert vols['rank_SDP_certified']==volume(interior)
    assert sum(vols.values())==old_volume
    assert vols['tube_certified']+vols['tube_unresolved']==volume(PILOT)
    assert 0<vols['tube_certified']<volume(PILOT)
    print(dict(counts),'fraction of pilot certified',
          F(vols['tube_certified'],volume(PILOT)),
          'remaining global boxes',counts['retained']+counts['tube_unresolved'])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--frontier',action='store_true')
    run(parser.parse_args().frontier)
