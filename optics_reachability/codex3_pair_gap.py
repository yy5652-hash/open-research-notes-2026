"""Dual two-row sum of squares for all completions around the routed minimizer."""
from itertools import combinations, combinations_with_replacement
from math import factorial, prod
from pathlib import Path

from flint import acb, arb, ctx
from codex_boundary_check import B, NORM, TARGET, permanents, visible

ctx.prec = 320


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def norm2(row):
    return sum(abs(z)**2 for z in row)


def dual(rows):
    a,b = rows
    P = cross(a[:3],b[:3])
    M = [a[3]*v+b[3]*u for u,v in zip(a[:3],b[:3])]
    W = cross(M,[u.conjugate() for u in P])
    n,m = norm2(P),norm2(W)
    assert n>0 and m>0
    coeff,der = [],[]
    for degrees in TARGET['fock_basis_order']:
        seq = [i for i,num in enumerate(degrees) for _ in range(num)]
        fac = arb(prod(map(factorial,degrees))).sqrt()
        coeff.append(prod(P[i] for i in seq)/fac)
        der.append(sum(W[i]*prod(P[k] for k in seq[:j]+seq[j+1:]) for j,i in enumerate(seq))/fac)
    return coeff,der,n,m


def apply(f,t):
    return sum(a*b for a,b in zip(f,t))


def gap(rows):
    c,d,n,m = dual(rows)
    return (6*abs(apply(c,B))**2/n**3+2*abs(apply(d,B))**2/(n**2*m))/NORM


def main():
    report = Path(__file__).with_name('CODEX_ROUND.md').read_text()
    txt = report.split('<!-- dyadic boundary -->')[1].split('```')[1].split()[1:]
    center = visible([arb(int(v))/2**240 for v in txt][:25])
    r = arb(0,arb(2)**-20)
    eps = acb(r,r)
    unit = [[acb(int(i==j)) for i in range(4)] for j in range(4)]
    for i,j in combinations(range(4),2):
        rows = [center[i],center[j]]
        c,d,n,m = dual(rows)
        assert (norm2(c)-n**3/6).contains(0) and (norm2(d)-n**2*m/2).contains(0)
        assert apply(c,[z.conjugate() for z in d]).contains(0)
        for u,v in combinations_with_replacement(unit,2):
            f = permanents([*rows,u,v])
            assert all(apply(y,f).contains(0) for y in (c,d))
        floor = gap([[z+eps for z in row] for row in rows]).lower()
        print((i+1,j+1),'center',gap(rows).str(51),'box lower',floor.str(10))
        assert floor>0
        eta2=6*abs(apply(c,B))**2/(n**3*NORM)
        assert eta2>0
        # sin(Fubini-Study distance) between a data vertex and any zero of B.
        vertex_radius=(1-(1-eta2)**(arb(1)/3)).sqrt()
        print('vertex sine radius',vertex_radius.lower().str(12))


if __name__ == '__main__':
    main()
