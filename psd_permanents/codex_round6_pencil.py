"""Exact Hermitian insertion pencil on all quadratic forms of an eight-atom span."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial, prod
from random import Random

from codex_round6_audit import ZERO, ONE, add, mul, norm, grams, positive_per, permanent, residual_statistics, omit
from codex_round6_deletion import scale, conj, minor, matmul, matrix_test, core_from_seed


def polynomial_product(p, q):
    out = defaultdict(lambda: ZERO)
    for a,u in p.items():
        for b,v in q.items():
            out[a+b] = add(out[a+b],mul(u,v))
    return {k:z for k,z in out.items() if z!=ZERO}


def cholesky_signs(matrix):
    """Bareiss on the Hermitian matrix. All divisions by a real pivot are exact."""
    a = [r[:] for r in matrix]
    n = len(a)
    assert all(a[i][j] == conj(a[j][i]) for i in range(n) for j in range(i+1))
    previous = 1
    for i in range(n):
        pivot, im = a[i][i]
        assert im == 0
        if pivot <= 0:
            return False, i+1
        for j in range(i+1,n):
            for k in range(j,n):
                w = add(scale(a[j][k],pivot), scale(mul(a[j][i],a[i][k]),-1))
                x, xr = divmod(w[0],previous)
                y, yr = divmod(w[1],previous)
                assert xr==yr==0
                a[j][k],a[k][j] = (x,y),(x,-y)
        previous = pivot
    return True,n


def form_pencils(atoms):
    d = len(atoms[0])
    axes = [16**i for i in range(d)]  # no exponent exceeds ten
    modes = [i+j for i,j in combinations_with_replacement(axes,2)]
    def weight(a):
        return prod(factorial(a//axis%16) for axis in axes)
    polys = [{axis:v for axis,v in zip(axes,u) if v!=ZERO} for u in atoms]
    packets = [polynomial_product(p,q) for p,q in zip(polys[::2],polys[1::2])]
    h = {0:ONE}
    for packet in packets:
        h = polynomial_product(h,packet)
    a,g = grams(atoms)
    fine,coarse = positive_per(a),positive_per(g)
    assert sum(weight(k)*(x*x+y*y) for k,(x,y) in h.items()) == fine
    # Column for H z^b in the unnormalized monomial basis.
    cols = [{k+b:v for k,v in h.items()} for b in modes]
    weights = {k:weight(k) for k in set().union(*(col.keys() for col in cols))}
    K = [[ZERO]*len(modes) for _ in modes]
    for i,col in enumerate(cols):
        weighted = {k:scale(conj(u),weights[k]) for k,u in col.items()}
        for j in range(i,len(modes)):
            total = ZERO
            for k,v in cols[j].items():
                if k in weighted:
                    total = add(total,mul(weighted[k],v))
            K[i][j], K[j][i] = total,conj(total)
    b = [[scale(conj(packet.get(k,ZERO)),weight(k)) for k in modes] for packet in packets]
    m = [[conj(permanent(minor(g,i,j))) for j in range(4)] for i in range(4)]
    L = matmul([list(map(conj,row)) for row in zip(*b)],matmul(m,b))
    for i,k in enumerate(modes):
        L[i][i] = add(L[i][i], (coarse*weight(k),0))
    return K,L,Q(fine,coarse)


def test(k,l,r):
    return cholesky_signs([[add(scale(x,r.denominator),scale(y,-r.numerator)) for x,y in zip(row,other)]
                           for row,other in zip(k,l)])


def main():
    # Dense cross-packet correlations, eight independent atoms close to the coordinate axes.
    atoms = core_from_seed(8)
    for i in range(8):
        atoms[i][i]=(6,0)
    k,l,baseline=form_pencils(atoms)
    assert not matrix_test(atoms,Q(1))[0]
    print("Four-packet ratio:",baseline)
    inside,n = test(k,l,baseline)
    assert inside and n == 36 and baseline == Q(100101276831,57140650906)
    print("At the sharp ratio all",n,"leading minors are positive")
    eps = Q(1,160)
    assert 2 > (1+7*eps)**4
    assert baseline*(2-(1+7*eps)**4)**2 > (1+Q(9,4)*eps)**8

    rng = Random(30000)
    u,v = [[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(8)] for _ in range(2)]
    coeffs = [[mul(u[i],v[j]) if i==j else add(mul(u[i],v[j]),mul(u[j],v[i]))]
              for i,j in combinations_with_replacement(range(8),2)]
    adjoint = [[conj(z) for z, in coeffs]]
    a,g,s,angle,_ = residual_statistics(atoms+[u,v])
    for pencil,gram in ((k,a),(l,g)):
        assert matmul(adjoint,matmul(pencil,coeffs))[0][0] == (positive_per(gram),0)
    ray = sum(Q(norm(a[8][j]),a[8][8][0]*a[j][j][0]) for j in range(10))
    deletion = max(Q(positive_per(omit(a,{2*i,2*i+1})),positive_per(omit(g,{i}))) for i in range(5))
    assert s<33 and angle<Q(12,25)**2 and ray>Q(5,3) and deletion<5
    print("rank-eight sample purity, squared angle, Rayleigh, max deletion:",s,angle,ray,deletion)

    x,y,plus,minus = [ONE,ZERO],[ZERO,ONE],[ONE,ONE],[ONE,(-1,0)]
    atoms = [x]*6+[plus,minus]
    ratios = []
    for family in (atoms,atoms+[y,y]):
        a,g = grams(family)
        ratios.append(Q(positive_per(a),positive_per(g)))
    assert ratios == [87,85]
    print("Failure of monotonicity under insertion:",*ratios)


if __name__=='__main__':
    main()
