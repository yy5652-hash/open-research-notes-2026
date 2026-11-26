"""Uniform target ball separated from the projectively real ternary cubics."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

from flint import acb, arb, ctx
from codex_boundary_check import B, NORM, TARGET

ctx.prec = 320
DIM = range(3)
SLOTS = tuple(combinations_with_replacement(DIM, 3))
PERMS = list(permutations(DIM))


def sign(p):
    return (-1)**sum(a > b for i,a in enumerate(p) for b in p[i+1:])


def idx(*indices):
    return SLOTS.index(tuple(sorted(indices)))


def invariants():
    # Four alternating brackets, each meeting three of the four tensor factors.
    S = Counter()
    for a,b,c,d in product(PERMS, repeat=4):
        keys = (idx(a[0],b[0],c[0]),idx(a[1],b[1],d[0]),
                idx(a[2],c[1],d[1]),idx(b[2],c[2],d[2]))
        S[tuple(sorted(keys))] += prod(map(sign,(a,b,c,d)))
    S = {m:k for m,k in S.items() if k}
    # Symmetric tensor of 6*det(T_ijk x_k).
    H = [Counter() for _ in SLOTS]
    for p in PERMS:
        for u in product(DIM, repeat=3):
            m = tuple(sorted(idx(i,p[i],u[i]) for i in DIM))
            H[idx(*u)][m] += sign(p)*prod(factorial(u.count(i)) for i in DIM)
    T = Counter()
    for m,k in S.items():
        for i,v in enumerate(m):
            for mon,c in H[v].items():
                T[tuple(sorted(m[:i]+m[i+1:]+mon))] += k*c
    return S, {m:k for m,k in T.items() if k}


def value(poly, coords):
    return sum((c*prod(coords[i] for i in m) for m,c in poly.items()), acb(0))


def norm(values):
    return sum(z.abs_upper()**2 for z in values).sqrt()


def log_bounds(poly, center, weights, radius):
    coords = [z+acb(arb(0,w*radius),arb(0,w*radius)) for z,w in zip(center,weights)]
    grad = [acb(0) for _ in center]
    hess = [[acb(0) for _ in center] for _ in center]
    for m,c in poly.items():
        for a,i in enumerate(m):
            rem = m[:a]+m[a+1:]
            grad[i] += c*weights[i]*prod(center[j] for j in rem)
            for b,j in enumerate(rem):
                hess[i][j] += c*weights[i]*weights[j]*prod(coords[k] for k in rem[:b]+rem[b+1:])
    hnorm = norm(v for row in hess for v in row)
    gnorm = norm(grad)
    f = value(poly,center)
    floor = abs(f).lower()-radius*gnorm-radius**2*hnorm/2
    if not floor > 0:
        return None
    # Hessian(log f) = Hessian(f)/f - grad(f) grad(f)^T / f^2.
    return [z/f for z in grad], hnorm/floor+((gnorm+radius*hnorm)/floor)**2


def weierstrass_check(S,T,s,t):
    # y^2 z = x^3 + a*x*z^2 + b*z^3 at a=b=1 calibrates the two weights.
    W = [acb(0) for _ in SLOTS]
    W[idx(0,0,0)] = W[idx(2,2,2)] = 1
    W[idx(0,2,2)], W[idx(1,1,2)] = acb(1)/3, -acb(1)/3
    v, w = (s/value(S,W))**3, (t/value(T,W))**2
    j = 1728*4*v/(4*v+27*w)
    from codex2_tangent_boxes import weierstrass
    _, roots = weierstrass()
    lam = (roots[2]-roots[0])/(roots[1]-roots[0])
    separate = 256*(1-lam+lam**2)**3/(lam**2*(1-lam)**2)
    assert j.overlaps(separate) and not j.imag.contains(0)
    print('j(B) via invariants',j.str(54))


def main():
    basis = list(map(tuple,TARGET['fock_basis_order']))
    occ = [tuple(u.count(i) for i in DIM) for u in SLOTS]
    weights = [arb(prod(map(factorial,n))).sqrt()/6 for n in occ]
    center = [B[basis.index(n)]*w for n,w in zip(occ,weights)]
    S,T = invariants()
    s,t = value(S,center),value(T,center)
    print('terms',len(S),len(T))
    weierstrass_check(S,T,s,t)
    ctx.prec = 320
    for exponent in range(5,26):
        radius = arb(2)**-exponent
        bounds = [log_bounds(f,center,weights,radius) for f in (S,T)]
        if any(u is None for u in bounds):
            continue
        (du,hu),(dv,hv) = bounds
        variation = radius*norm(3*a-2*b for a,b in zip(du,dv))+radius**2*(3*hu+2*hv)/2
        phase = (s**3/t**2).arg()
        if variation < abs(phase) and abs(phase)+variation < arb.pi():
            print('Euclidean radius',radius,'infidelity lower bound', (radius**2/NORM).str(54))
            print('absolute phase',abs(phase).str(14),'angular variation <',variation.upper().str(14))
            assert radius**2/NORM > arb('8.751e-7')
            return
    raise ArithmeticError('separation failed')


if __name__ == '__main__':
    main()
