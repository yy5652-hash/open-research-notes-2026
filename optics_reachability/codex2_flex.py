"""Projective modular rank certificate excluding the triple-line limit at B."""
from fractions import Fraction
from itertools import permutations
from math import factorial, prod
from pathlib import Path
import json
import sys

from flint import nmod_mat


def monomials(d):
    return [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]


def add(*terms):
    out = {}
    for poly in terms:
        for m, v in poly.items():
            out[m] = (out.get(m, 0) + v) % P
    return {m: v for m, v in out.items() if v}


def scale(poly, a):
    return {m: a * v % P for m, v in poly.items() if a * v % P}


def mul(*terms):
    out = {(0, 0, 0): 1}
    for term in terms:
        out = add(*({tuple(a+b for a,b in zip(m,n)): u*v}
                    for m,u in out.items() for n,v in term.items()))
    return out


def grad(f):
    return [add(*({tuple(n - int(k == i) for k,n in enumerate(m)): m[i]*a}
                  for m,a in f.items() if m[i])) for i in range(3)]


def hessian(f):
    h = [grad(g) for g in grad(f)]
    return add(*(scale(mul(*(h[i][s[i]] for i in range(3))),
                       (-1)**sum(s[i]>s[j] for i in range(3) for j in range(i+1,3)))
                 for s in permutations(range(3))))


def basis_rows(forms, d):
    ms = monomials(d)
    return [[f.get(tuple(a-b for a,b in zip(m,n)), 0) for m in ms]
            for f, degree in forms for n in monomials(d-degree)]


def independent(rows):
    m, rank = nmod_mat(rows,P).transpose().rref()
    return [next(j for j in range(m.ncols()) if m[i,j]) for i in range(rank)]


def obstruction(f, covectors):
    # 19 fixed degree-six rows and nine variable rows give a minor of the
    # homogeneous ideal. A common projective zero forces its determinant to vanish.
    fixed = basis_rows([(f,3),(hessian(f),3)],6)
    fixed = [fixed[i] for i in independent(fixed)]
    assert len(fixed) == 19
    z2 = {(0,0,2):1}
    generic = basis_rows([(z2,2)],6)
    selected = [j-19 for j in independent(fixed + generic) if j>=19]
    assert len(selected) == 9
    grid = [(i,j,1) for i,j,_ in monomials(9)]
    basis9 = monomials(9)
    ev = [[pow(i,a,P)*pow(j,b,P)%P for a,b,_ in basis9] for i,j,_ in grid]
    vals = []
    for u in grid:
        g = add(*(scale(t, v) for t,v in zip(covectors,u)))
        rows = basis_rows([(g,2)],6)
        vals.append([int(nmod_mat(fixed+[rows[j] for j in selected],P).det())])
    coeff = nmod_mat(ev,P).solve(nmod_mat(vals,P))
    return {m:int(coeff[i,0]) for i,m in enumerate(basis9) if coeff[i,0]}


def compose(form, args):
    powers = [[mul(*([a]*k)) for k in range(10)] for a in args]
    return add(*(scale(mul(*(powers[i][k] for i,k in enumerate(m))),v)
                 for m,v in form.items()))


def coeff(s):
    digits = s[11:-1]
    a = Fraction(float(digits)) if '--binary64' in sys.argv else Fraction(digits)
    return a.numerator * pow(a.denominator,-1,P) % P


def check(prime):
    global P
    P = prime
    radical = lambda n: next(a for a in range(P) if a*a%P == n%P)
    ii, w2, w6 = map(radical,(-1,2,6))
    target = json.loads(Path(__file__).with_name('candidate_targets.json').read_text())['B']
    def cubic(sign):
        return {tuple(m): (coeff(r)+sign*ii*coeff(j)) *
                pow({1:1, 2:w2, 6:w6}[prod(map(factorial,m))],-1,P)%P
                for m,(r,j) in zip(target['fock_basis_order'],target['amplitudes'])}
    f, fb = cubic(1), cubic(-1)
    x = [{m:1} for m in [(1,0,0),(0,1,0),(0,0,1)]]
    g = grad(fb)
    # det1 detects perpendicularity with any flex normal of f.
    # det2 detects a tangent to fb through any of its flexes.
    det1 = compose(obstruction(f,grad(f)),g)
    det2 = compose(obstruction(fb,[mul(t,x[2]) for t in x]),g)
    rows = basis_rows([(fb,3),(det1,18),(det2,18)],37)
    mat = nmod_mat(rows,P)
    rank = mat.rank()
    print(f'p={P} i={ii} sqrt2={w2} sqrt6={w6} matrix={mat.nrows()}x{mat.ncols()} rank={rank}')
    assert rank == mat.ncols()


if __name__ == '__main__':
    check(int(next((a for a in sys.argv[1:] if a.isdigit()),'97')))
