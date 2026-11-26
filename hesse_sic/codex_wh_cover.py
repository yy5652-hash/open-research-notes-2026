"""Cover the WH fiducial space by verified radial margins and quadratic interpolation.

Each accepted box has an analytic certificate (symmetry, Hesse cap, or its
sixteen certified corners). Only a completed traversal yields a global result.
"""
import argparse
import os
import time
import warnings
from functools import lru_cache
from itertools import product
from pathlib import Path

from codex_local_certificate import (
    acb, acb_mat, adj, arb, eye, f, frame, h, ii, inner, proj, rays,
    unit, w,
)
from codex_wh_membership import MembershipOracle, coords, verify
from codex_wh_facet import main as verify_primary_cap
from codex_wh_secondary import COVER_CAP, main as verify_secondary_cap

SIGNS = tuple(product((-1, 1), repeat=4))
BALL = arb(3)/(4*arb(6).sqrt())


def dot(v, x):
    return sum(a*b for a,b in zip(v,x))


def domain_tests():
    # The two generators fix f itself. Words always represent true symmetries.
    nu = (unit(0) + w*(unit(1)+unit(2))) / arb(3).sqrt()
    gens = [eye + (w-1)*proj(v) for v in (unit(0),nu)]
    normals, group, seen = [], [eye], set()
    secondary = set()
    second_points = []
    offset = -(arb.pi()/9).tan()*frame[3]
    # Duplicate detection only saves work. Any subset of valid symmetries is safe.
    for g in group:
        key = tuple(round(float(v), 6) for z in g.entries() for v in (z.real,z.imag))
        if key in seen:
            continue
        seen.add(key)
        if len(seen) > 24:
            raise ArithmeticError("failed to identify fiducial stabiliser")
        group.extend(u*g for u in gens)
        direction = (3,2,1,-1)
        for anti in (False,True):
            # f_(2pi/9) in this affine chart is f - i tan(pi/9) e_plus.
            image = g*(offset.conjugate() if anti else offset)
            point = [inner(t,image) for t in frame]
            point_key = tuple(round(float(v),6) for v in point)
            if point_key not in secondary:
                secondary.add(point_key)
                second_points.append(point)
            rotated = []
            for col in frame:
                col = g*(col.conjugate() if anti else col)
                rotated.append(dot(direction, [inner(t,col) for t in frame]))
            normals.append([a-b for a,b in zip(direction,rotated)])
    overlap = [[(adj(p)*v)[0,0] for v in [f,*frame]] for p in rays[1:]]
    return normals,overlap,second_points


class Cover:
    def __init__(self):
        self.normals, self.overlap, self.second_points = domain_tests()
        self.oracle = MembershipOracle()
        self.counts = dict(pruned=0, cap=0, secondary=0, interpolated=0, split=0, corners=0)
        self.start = time.monotonic()
        self.next_update = self.start + 30

    @lru_cache(maxsize=250000)
    def margin(self, coord):
        # All cache keys are exactly representable small dyadic floats.
        x = [arb(t) for t in coord]
        u = f
        for z,t in zip(x,frame):
            u = u+z*t
        trace = 1+dot(x,x)
        r = h*proj(u)/trace+(1-h)*eye/3
        target = coords(r)
        margin = verify(target, self.oracle.propose(target))/BALL
        self.counts['corners'] += 1
        return (margin * trace).lower()

    def outside(self, c, d):
        if sum(max(0,abs(v)-d)**2 for v in c) > 1:
            return True
        for normal in self.normals:
            if dot(normal,c) + d*sum(abs(v) for v in normal) < 0:
                return True
        for z0,*row in self.overlap:
            z = z0+dot(row,c)
            re = max(arb(0), (abs(z.real)-d*sum(abs(v.real) for v in row)).lower())
            im = max(arb(0), (abs(z.imag)-d*sum(abs(v.imag) for v in row)).lower())
            if re**2+im**2 > 1:
                return True
        return False

    def visit(self, center, radius, depth, limit):
        if time.monotonic() >= self.next_update:
            print(f'{time.monotonic()-self.start:.0f}s depth={depth}', self.counts, flush=True)
            self.next_update += 30
        if self.outside(center, radius):
            self.counts['pruned'] += 1
            return
        if sum((abs(arb(x))+radius)**2 for x in center)*4095 <= 1:
            self.counts['cap'] += 1
            return
        # q(P_y,P_x) = ||(I-P_y)u(x)||²/T(x) <= ||x-y||².
        # The secondary certificate supplies an exact closed cap size.
        if any(sum((abs(arb(c)-y)+radius)**2 for c,y in zip(center,point)) <= COVER_CAP
               for point in self.second_points):
            self.counts['secondary'] += 1
            return
        # T - gamma(A) margins use the gauge of the centered seed set.
        # Group the two pairs of repeated orthogonal axis projectors.
        # By convexity the maximum cost occurs at a variance-rectangle vertex.
        if depth >= 3:
            threshold = arb(25)*arb(radius)**2/4
            if all(self.margin(tuple(x+s*radius for x,s in zip(center,sign))) > threshold
                   for sign in SIGNS):
                self.counts['interpolated'] += 1
                return
        if depth >= limit:
            raise RuntimeError(f'unresolved box centre={center!r}, radius={radius!r}')
        self.counts['split'] += 1
        half = radius/2
        for sign in SIGNS:
            self.visit(tuple(x+s*half for x,s in zip(center,sign)),half,depth+1,limit)

    def run(self, limit, record_progress):
        # These sixteen closed orthants partition the root box.
        self.counts['split'] += 1
        for number, sign in enumerate(SIGNS, 1):
            self.visit(tuple(s/2 for s in sign),0.5,1,limit)
            if number % 4 == 0:
                line = (f'WH cover finished {number}/16 root boxes, '
                        f'{self.counts["corners"]} distinct corner checks.')
                print(line,flush=True)
                if record_progress:
                    with Path(__file__).with_name("STATUS.md").open("a") as status:
                        print("- "+line,file=status)
        print('PASS: complete WH cover',self.counts,flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-depth',type=int,default=14)
    parser.add_argument('--record-progress',action='store_true',
                        help='append four traversal milestones to STATUS.md')
    args = parser.parse_args()
    if not 4 <= args.max_depth <= 20:
        parser.error('use depth 4 through 20 to keep all box coordinates exact dyadics')
    if os.getpriority(os.PRIO_PROCESS,0) < 10:
        raise SystemExit('start with nice -n 10 for this cover')
    warnings.filterwarnings('ignore',message='Solution may be inaccurate.*')
    if not h < arb(51)/64:
        raise ArithmeticError("interpolation constant failed")
    verify_primary_cap()
    verify_secondary_cap()
    Cover().run(args.max_depth,args.record_progress)
