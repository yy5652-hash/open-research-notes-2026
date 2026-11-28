"""Symbolic certificates for the Gale elimination of the alternating six-cycle.

Run locally with the project Python and -B. All field operations are exact.
The scalar symbols e and r are nonzero and e != 1. The exceptional e*r=-1
case is independently checked in codex_cycle360.py.
"""
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
import json

import sympy as s

from codex_rank_filter import ROOT, THREE, gauge, target_table


def verify(expr):
    assert s.cancel(expr) == 0, s.factor(expr)


e, r, t = s.symbols("e r t")
a, b, c, d, h, i, x, y, z = s.symbols("a b c d h i x y z")
L = 1 + e*r
K = s.Matrix([[1, a, b, 0, 0, x], [0, y, c, 1, 0, d], [0, h, z, 0, 1, i]])
minor = {tri: K[:, tri].det() for tri in THREE}
alternate = (0, 3, 4), (1, 2, 5)


def chart_and_boundary(columns, m):
    # Reflection preserving both branch colors and interchanging the two cuts.
    rails = (0, 3, 4, 1, 2, 5)
    image = tuple(columns.index(sorted(rails[j] for j in col)) for col in columns)
    assert sorted(image[j] for j in alternate[0]) == list(alternate[1])
    for cut, comp, power in [(*alternate, 1), (*reversed(alternate), 2)]:
        block = s.Matrix([[m[tuple(sorted((j, *p)))] for p in combinations(comp, 2)]
                          for j in cut])
        verify(block.det() + 1 + e**power*r**3)
    # P_T = det(K_T) is the signed complementary minor of the detector row
    # space. For each pair, contracting the complementary four-column vector
    # dependence with the two fixed columns yields the oriented boundary.
    w = {tri: m[tri]*minor[tri] for tri in THREE}
    boundary = {p: sum((-1)**j*w[tri] for tri in THREE for j in range(3)
                       if tri[:j]+tri[j+1:] == p) for p in combinations(range(6), 2)}
    equations = {
        (0, 3): i + e*r*(h+1) + 1, (0, 4): -(c+r*(d+e)+1),
        (3, 4): a+e*r*(b+1)+1,
        (0, 1): r*(i*y-h*(d+e)), (0, 2): c*(i+1)-d*z,
        (1, 4): b*y-a*(c+1), (2, 3): -e*r*(a*z-b*(h+1)),
        (3, 5): i*(a+1)-h*x, (4, 5): r*(c*x-d*(b+1)),
    }
    for p, eq in equations.items():
        verify(boundary[p] - eq)
    verify(boundary[1, 2]+boundary[1, 4]-boundary[2, 3]+boundary[3, 4]
           - L - (1+r)*minor[1, 2, 5])


def delta(u, v):
    return (u+L)*(v+L) + e**2*r**3*u*v


def branch_equations():
    linear = {b: -(a+L)/(e*r), h: -(i+L)/(e*r), d: -(c+L)/r}
    # Products of the two expressions for each x, y, z. No pivot is used.
    cross = (c*i*(a+1)-h*d*(b+1), a*i*(c+1)-b*h*(d+e),
             a*c*(i+1)-b*d*(h+1))
    for p, q in zip(cross, ((a+1)*delta(c, i), (c+1)*delta(a, i),
                            (i+1)*delta(a, c)), strict=True):
        verify(e**2*r**3*p.subs(linear)-q)
    balance = L+(1+r)*minor[1, 2, 5]
    verify(delta(-1, c)-e*r*((1-e*r**2)*c+L))
    # Exactly one -1 forces the other two equal to k. With L nonzero, both
    # k and k+L are nonzero, and 1-e*r**2=0 would give L=0 in delta(-1,k).
    k = -L/(1-e*r**2)
    for special in (a, c, i):
        case = {v: (-s.S.One if v == special else k) for v in (a, c, i)}
        case.update({u: value.subs(case) for u, value in linear.items()})
        case.update({x: (i*(a+1)/h).subs(case), y: (a*(c+1)/b).subs(case),
                     z: (b*(h+1)/a).subs(case)})
        verify(balance.subs(case) + r*(e-1)*L/(e*r**2-1))
    # Exactly two -1 force r=-1. The remaining balance would require L=0.
    verify(delta(-1, -1)-e**2*r**2*(1+r))
    verify(balance.subs(r, -1)-L.subs(r, -1))
    # All three -1 give the following unique chart and r=-e.
    minus_one = {a: -1, c: -1, i: -1, b: -1, h: -1, d: -e, x: 0, y: 0, z: 0}
    verify(balance.subs(minus_one)+r+e)
    # For zero occurrences of -1, all three deltas vanish. None of a,c,i
    # is 0 or -L: a zero forces the other two to -L, and delta(-L,-L)
    # is nonzero. A -L forces a zero. The three pair-products of the
    # nonzero values (v+L)/v are identical, so a=c=i. Set t=b/a.
    verify(delta(0, c)-L*(c+L))
    verify(delta(-L, -L)-e**2*r**3*L**2)
    u = -(1-e*t**2)/(1-e*t**3)
    generic = {r: -t**2, a: u, c: u, i: u, b: t*u, h: t*u, d: e*t*u,
               x: (u+1)/t, y: (u+1)/t, z: t*(t*u+1)}
    # a(1-e*t**3)=-L here, so the displayed denominator cannot vanish.
    verify(balance.subs(generic)+t**2*(e-1)*(e*t-1)/(e*t**3-1))
    return K.subs(generic).subs(t, 1/e), K.subs(minus_one)


def check_cubic(gale, coords, m, r_value, pivot_rows, determinant, f, point, defect):
    # Every detector basis is GL(3)-equivalent to coords. In either case
    # coords has an identity column minor even at special e. The ternary
    # form of a detector triple in these coordinates must split.
    assert any(coords[:, tri] == s.eye(3) for tri in THREE)
    for entry in gale*coords.T:
        verify(entry)
    variables = U, V, W = s.symbols("U V W")
    multis = tuple(combinations_with_replacement(range(3), 3))
    orderings = [tuple(set(permutations(mult))) for mult in multis]
    evaluation = s.Matrix([[sum(prod(coords[ax, j] for ax, j in zip(word, tri))
                                for word in words) for words in orderings] for tri in THREE])
    verify(evaluation[list(pivot_rows), :].det()-determinant)
    poly = s.Poly(f, *variables)
    coeffs = s.Matrix([poly.coeff_monomial(prod(variables[j] for j in mult))/len(words)
                       for mult, words in zip(multis, orderings)])
    target = s.Matrix([m[tri].subs(r, r_value) for tri in THREE])
    for entry in evaluation*coeffs-target:
        verify(entry)
    where = dict(zip(variables, point))
    verify(f.subs(where))
    verify(s.hessian(f, variables).subs(where).det()-defect)


if __name__ == "__main__":
    columns = json.loads((ROOT / "railtypes.json").read_text())[360]
    entries, _, excluded = gauge(columns)
    assert excluded == 1
    table = target_table(entries, (0, 2, 4))
    m = {tri: s.sympify(sum(n*e**ii*r**jj for (ii, jj), n in value.items()))
         for tri, value in table.items()}
    chart_and_boundary(columns, m)
    generic, all_minus = branch_equations()
    U, V, W = s.symbols("U V W")
    check_cubic(generic, s.Matrix([[1, 1, 1, 0, 0, 0], [e, e+1, 0, -e, 1, 0],
                                   [-e, -e, 0, e, 0, 1]]), m, -1/e**2,
                (0, 1, 2, 4, 5, 7, 10, 11, 15, 17), -e**9,
                3/e**2*(e**2*U**2*V+e**2*U**2*W-e*U**2*V-2*U*V*W-U*W**2+V**2*W+V*W**2),
                (0, 1, 0), -216*(e-1)/e**5)
    check_cubic(all_minus, s.Matrix([[1, 0, 1, 1, 0, 0], [1, 1, 0, 0, 1, 0],
                                    [-e-1, -1, -e, 0, 0, 1]]), m, -e,
                (0, 1, 2, 4, 5, 7, 10, 11, 13, 19), -e**4*(e+1),
                -3*(e**2*U**2*V+e*U**2*W-U*V**2+U*W**2-V**2*W-V*W**2),
                (0, 0, 1), 216*(e-1))
    print("Exact chart swap, oriented boundary, Delta branches and two cubic obstructions verified.")
