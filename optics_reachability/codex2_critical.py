"""Exact sparse lower bound for reduced 26-variable projective fidelity KKT.

Full constraint supports mod 97 and sparse restrictions of the target-objective
part give genuine characteristic-zero support points. The recorded endpoints are indexed in sorted support order; both endpoint
membership and the determinant are checked with integer arithmetic.
"""
import itertools
import json
import sys
from fractions import Fraction
from math import factorial, prod
from pathlib import Path

from flint import fmpz_mat, fmpz_mod_mpoly_ctx

P = 97
ctx = fmpz_mod_mpoly_ctx.get(tuple(f'x{i}' for i in range(26)), P)
x = ctx.gens()
one = ctx.constant(1)
zero = ctx.constant(0)


def rows(coords):
    return [coords[0:3], coords[3:6], coords[6:9], (*coords[9:11],one)]


def faces(m,n):
    h = [[sum(a*b for a,b in zip(mi,nj)) for nj in n] for mi in m]
    forms = []
    for i,j in itertools.combinations(range(4),2):
        k,l = [t for t in range(4) if t not in (i,j)]
        forms.append((h[i][k]*h[j][l]-h[i][l]*h[j][k],
                      h[i][k]+h[j][l]-h[i][l]-h[j][k]))
    a,b = forms[0]
    return [b*d-a*e for d,e in forms[1:5]]


def amplitudes(m,basis):
    out = []
    for occ in basis:
        cols = sum(([j]*k for j,k in enumerate(occ)),[])
        perm = sorted(set(itertools.permutations(cols)))
        f = sum(prod(m[i][j] for i,j in zip(triple,p))
                for triple in itertools.combinations(range(4),3) for p in perm)
        out.append(f*{1:1,2:14,6:43}[prod(map(factorial,occ))])
    return out


def modq(txt):
    digits=txt.removeprefix('np.float64(').removesuffix(')')
    r=Fraction(float(digits) if '--binary64' in sys.argv else digits)
    return r.numerator*pow(r.denominator,-1,P)%P


def objective_points():
    data=json.loads(Path(__file__).with_name('candidate_targets.json').read_text())['B']
    basis=data['fock_basis_order']
    br=[(modq(a)+22*modq(b))%P for a,b in data['amplitudes']]
    bc=[(modq(a)-22*modq(b))%P for a,b in data['amplitudes']]
    pts=[set() for _ in range(22)]
    # Setting coordinates to zero only deletes monomials. The surviving
    # objective terms have no multipliers and cannot cancel a constraint term.
    for turn in range(3):
        active={3*i+(i+turn)%3 for i in range(3)}|{9+turn%2}
        active |= {11+3*i+(2*i+turn)%3 for i in range(3)}|{20+(turn+1)%2}
        v=[p if i in active else zero for i,p in enumerate(x[:22])]
        a=amplitudes(rows(v[:11]),basis)
        b=amplitudes(rows(v[11:22]),basis)
        z=sum(t*u for t,u in zip(a,bc))
        w=sum(t*u for t,u in zip(b,br))
        norm=sum(t*u for t,u in zip(a,b))
        for i in active:
            u=z if i<11 else w
            other=w if i<11 else z
            d=other*(norm*u.derivative(i)-u*norm.derivative(i))
            pts[i].update(tuple(map(int,p)) for p in d.monoms())
    return pts


def support_points():
    constraints=faces(rows(x[:11]),rows(x[11:22]))
    pts=objective_points()
    for k,c in enumerate(constraints):
        for p in c.monoms():
            p=tuple(map(int,p))
            for j,d in enumerate(p[:22]):
                if d%P:
                    q=list(p)
                    q[j]-=1
                    q[22+k]+=1
                    pts[j].add(tuple(q))
    pts.extend({tuple(map(int,p)) for p in c.monoms()} for c in constraints)
    return [sorted(s) for s in pts]


def certificate(pts):
    # Indices are a portable witness and need no numerical direction search.
    ends=[(231,266),(13,320),(54,307),(275,74),(368,396),(289,220),
          (110,55),(192,94),(120,33),(141,224),(13,192),(219,30),
          (223,55),(192,50),(207,235),(234,76),(205,70),(485,212),
          (34,127),(313,8),(261,27),(61,239),(105,162),(128,251),
          (3,242),(98,210)]
    matrix=[[b-a for a,b in zip(s[lo],s[hi])] for s,(lo,hi) in zip(pts,ends)]
    value=abs(int(fmpz_mat(matrix).det()))
    print("exact absolute determinant:",value)
    expected=126434522311 if '--binary64' in sys.argv else 1727471751516
    assert value==expected


if __name__=='__main__':
    pts=support_points()
    print("support subset cardinalities:",list(map(len,pts)),flush=True)
    certificate(pts)
