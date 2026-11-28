"""Exact six-cycle detector-row certificates, standard library, run with -B.

In the squarefree algebra C[x0,...,x5]/(x_i^2), write a selected row a and
the other two rows b,c. The target m=(sum a_i x_i)h has h_ij=b_i c_j+c_i b_j.
Normalize the nonzero overall herald amplitude away.

If T has three zero columns of a, m_T vanishes and m_i,j,k=a_i h_jk for
i outside T, j,k in T. A nowhere-zero minor excludes each such T. If two
zeros Z remain, all four m_Zi must be nonzero (one is a unit, and h_Z is
common). Only opposite pairs survive. Rescale a_i=m_Zi off Z. For t in Z,
m_tij/(a_i a_j) must be a sum of two one-index quantities. On four indices
the three sums over perfect matchings must be equal. For each opposite pair
these equalities force rho=-1 and eta*rho=-1, violating eta!=1.

A single zero can be moved to 0 by simultaneous input/rail relabeling around
the cycle, allowing interchange of the two branch colors and regauging.
Put a3=1 and u_i=h_0i/a_i on the remaining five inputs. Then
m_0ij=a_i a_j(u_i+u_j). The structural zeros 012,014,023 imply
u1=u3=u=-u2=-u4, forcing m034=0 and eta*rho=-1. Set r=rho.
From m015/m035 and m025/m045 obtain a1=r and a2=a4/r.
From m013=-1 and m024=1 get u=-1/(2r), a2=sign, a4=sign*r.
Then a5(u5+u)=1, a5(u5-u)=sign. Since a5 and u are nonzero, sign=-1
and a5=-2r. Thus a=(0,r,-1,1,-r,-2r). The off-diagonal h is determined:
the 0ij equations determine h_0i (sums u_i+u_j determine all u_i);
on inputs 1,...,5 divide by a_i a_j a_k to recover h_ij/(a_i a_j) using
the invertible inclusion matrix on pairs vs triples of a five-element set.
The explicit h below satisfies all twenty equations. Its disjoint 015|234
minor is -(r+1)/(4r), impossible since eta*r=-1 and eta!=1. Such a minor
of b_i c_j+c_i b_j has rank at most two.

For each dense a, set d_i=1/a_i and n_ijk=d_i d_j d_k m_ijk. The normalized
h must satisfy n_ijk=h_ij+h_ik+h_jk. Its unique candidate is obtained from
triple incidence sums by the explicit left inverse below. The 20 consistency
equations have rank 20-15=5. The remaining requirement is factorization of
this off-diagonal h, equivalently existence of a symmetric rank <=2 diagonal
completion over C. No claim here that the dense branch is empty.

For four columns S, no two detector rows b,c restrict proportionally there.
Indeed let c_i=t b_i on S and put u_i=a_i/b_i. For the two outside columns
x,y, divide H_ij=X m_xij+Y m_yij by b_i b_j. The resulting pencil is
K(X,Y)(u_i+u_j)+L(X,Y), with K,L linear. Differences of the three opposite
matching products H_ij H_kl are scalar multiples of K^2, since the terms
in KL and L^2 cancel. All three quadratic discriminants would vanish.
The exact catalog check below finds a forbidden or incompatible pair of
discriminants for each four-set.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
import json

from codex_rank_filter import ROOT, gauge, target_table
from codex_sparse_pivot import E, R, Poly, as_poly

INDICES = tuple(range(6))
PAIRS = tuple(combinations(INDICES, 2))
TRIPLES = tuple(combinations(INDICES, 3))


def determinant(matrix):
    answer = 0
    for p in permutations(range(len(matrix))):
        inversions = sum(i > j for i, j in combinations(p, 2))
        term = (-1)**inversions
        for i, j in enumerate(p):
            term *= matrix[i][j]
        answer += term
    return answer


def scalar_monomial(p):
    return len(p) == 1


def monomial_multiple(p, factor):
    """Compare translated exponent dictionaries up to a nonzero scalar."""
    if len(p) != len(factor):
        return False
    a, b = min(p), min(factor)
    delta = tuple(x-y for x, y in zip(a, b))
    return all(p.get(tuple(x+y for x, y in zip(k, delta)), 0)*factor[b] == v*p[a]
               for k, v in factor.items())


def multiple_zeros(m):
    for zeros in TRIPLES:
        if scalar_monomial(m(*zeros)):
            continue
        outside = sorted(set(INDICES)-set(zeros))
        pairs = list(combinations(zeros, 2))
        assert any(scalar_monomial(m(i,*p)*m(j,*q)-m(i,*q)*m(j,*p))
                   for i, j in combinations(outside, 2) for p, q in combinations(pairs, 2))
    opposite = []
    for zeros in PAIRS:
        outside = sorted(set(INDICES)-set(zeros))
        a = {i: m(*zeros,i) for i in outside}
        assert any(map(scalar_monomial, a.values()))
        if any(not v for v in a.values()):
            continue
        assert all(map(scalar_monomial, a.values()))
        opposite.append(zeros)
        residuals = []
        for t in zeros:
            sums = []
            i, j, k, l = outside
            for u, v, w, x in ((i,j,k,l),(i,k,j,l),(i,l,j,k)):
                sums.append(m(t,u,v)*a[w]*a[x] + m(t,w,x)*a[u]*a[v])
            residuals.extend(z-sums[0] for z in sums[1:])
        for factor in (1+R, 1+E*R):
            assert any(monomial_multiple(p, factor) for p in residuals)
    assert opposite == [(0,5),(1,3),(2,4)]


def lone_zero(table):
    # Substitute eta=-1/r exactly in the original complementary polynomial.
    def m(*t):
        coeffs = table[tuple(sorted(t))]
        return sum((Poly({(0,j-i,0,0): n*(-1)**i}) for (i,j), n in coeffs.items()), as_poly(0))

    assert not m(0,1,2) and not m(0,1,4) and not m(0,2,3) and not m(0,3,4)
    assert [m(0,1,3),m(0,2,4),m(0,1,5),m(0,3,5),m(0,2,5),m(0,4,5)] == [
        as_poly(-1),as_poly(1),R,as_poly(1),as_poly(1),R]
    a = [0,R,-1,1,-R,-2*R]
    numerators = [-2*R,-2,-2,-2*R,0, -3*(R+1),R-3,0,2*R*R,0,1-3*R,-2,R+1,-2,2*R*R]
    q = dict(zip(PAIRS, map(as_poly,numerators), strict=True))  # 4r h
    for i,j,k in TRIPLES:
        assert a[i]*q[j,k]+a[j]*q[i,k]+a[k]*q[i,j] == 4*R*m(i,j,k)
    matrix = [[q[tuple(sorted((i,j)))] for j in (2,3,4)] for i in (0,1,5)]
    assert determinant(matrix) == -16*R*R*(R+1)


def inverse_check():
    five = tuple(range(1,6))
    pairs, triples = list(combinations(five,2)), list(combinations(five,3))
    rows = [[int(set(p)<=set(t)) for p in pairs] for t in triples]
    # Fraction-preserving elimination for the five-variable homogeneous system.
    rows = [list(map(Fraction,row)) for row in rows]
    for j in range(len(rows)):
        pivot = next(k for k in range(j,len(rows)) if rows[k][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        for k in range(j+1,len(rows)):
            multiple = rows[k][j]/rows[j][j]
            rows[k] = [v-multiple*w for v,w in zip(rows[k],rows[j])]
    for pair in PAIRS:
        n = {t: int(set(pair)<=set(t)) for t in TRIPLES}
        for i,j in PAIRS:
            Ni = sum(v for t,v in n.items() if i in t)
            Nj = sum(v for t,v in n.items() if j in t)
            Nij = sum(v for t,v in n.items() if i in t and j in t)
            assert 6*Nij-2*(Ni+Nj)+sum(n.values()) == 12*int((i,j)==pair)


def distinct_ratio_check(m):
    forbidden = R*R*(E-1)*(E-1)
    mixed = E*R*R
    incompatible = [(mixed-1)*(mixed-1), 1-4*mixed]
    for x,y in PAIRS:
        i,j,k,l = sorted(set(INDICES)-{x,y})
        matchings = []
        for a,b,c,d in ((i,j,k,l),(i,k,j,l),(i,l,j,k)):
            f,g = m(x,a,b),m(y,a,b)
            h,k0 = m(x,c,d),m(y,c,d)
            matchings.append((f*h, f*k0+g*h, g*k0))
        discriminants = []
        for first, second in combinations(matchings,2):
            A,B,C = [a-b for a,b in zip(first,second)]
            discriminants.append(B*B-4*A*C)
        assert forbidden in discriminants or all(p in discriminants for p in incompatible)


def exceptional_gale(table):
    """Check the L=0 chart. Write e=eta,r=rho; er=-1 so r!=-1.

    In the Gale chart with anchors 034, a=b, c=-rd, i=h. If b,d,h vanish,
    respectively 0 is proportional to 5, 3 to 1, or 4 to 2, contradicting
    m125!=0 and m012=m235=m145=0. Otherwise y=d+e=1-rd,
    z=-r(h+1)=h+1 and x=b+1=-(b+1)/r. Thus d=1/r, h=b=-1, x=y=z=0.
    The pure-sector cycle equation forces the 125 Gale minor to vanish,
    hence r=1. At this point use input columns 125 as the basis. The cubic
    of three detector rows must split, hence its Hessian determinant must be
    proportional to that cubic. Their values at (1,0,0) disprove this.
    """
    def sub(t, numeric=False):
        return sum((as_poly(n*(-1)**i) if numeric else Poly({(0,j-i,0,0): n*(-1)**i})
                    for (i,j),n in table[t].items()), as_poly(0))
    assert sub((1,2,5))==R+1
    assert all(not sub(t) for t in ((0,1,2),(2,3,5),(1,4,5)))
    rinv = as_poly(1)/R
    minor = determinant([[-1,-1,0],[0,-1,rinv],[-1,0,-1]])
    assert minor == rinv-1
    columns = [(1,1,0),(1,0,0),(0,1,0),(0,1,-1),(1,0,1),(0,0,1)]
    basis = list(combinations_with_replacement(range(3),3))
    tensor = dict(zip(basis,(0,-1,-1,1,2,1,0,-1,-1,0), strict=True))
    equations = []
    for t in TRIPLES:
        row = {p:0 for p in basis}
        for i,j,k in product(range(3),repeat=3):
            row[tuple(sorted((i,j,k)))] += columns[t[0]][i]*columns[t[1]][j]*columns[t[2]][k]
        assert as_poly(sum(row[p]*tensor[p] for p in basis))==sub(t, numeric=True)
        equations.append([Fraction(row[p]) for p in basis])
    for j in range(len(basis)):  # rank ten, so these tensor entries are forced
        pivot = next(k for k in range(j,len(equations)) if equations[k][j])
        equations[j],equations[pivot] = equations[pivot],equations[j]
        for k in range(j+1,len(equations)):
            multiplier = equations[k][j]/equations[j][j]
            equations[k] = [v-multiplier*w for v,w in zip(equations[k],equations[j])]
    hessian = [[6*tensor[tuple(sorted((0,i,j)))] for j in range(3)] for i in range(3)]
    assert tensor[0,0,0]==0 and determinant(hessian)==432


def key(columns):
    return min(tuple(sorted(tuple(sorted(p[i] for i in col)) for col in columns))
               for p in permutations(INDICES))


def main():
    catalog = json.loads((ROOT/'railtypes.json').read_text())
    columns = catalog[360]
    cycle_key = key(columns)
    assert [i for i,cols in enumerate(catalog) if all(len(c)==2 for c in cols)
            and len({tuple(c) for c in cols})==6
            and all(sum(r in c for c in cols)==2 for r in INDICES)
            and key(cols)==cycle_key] == [360,361,372]
    autos = [p for p in permutations(INDICES)
             if {tuple(sorted(p[i] for i in col)) for col in columns} == set(map(tuple,columns))]
    assert len({tuple(sorted(p[i] for i in columns[0])) for p in autos}) == 6
    entries, _, excluded = gauge(columns)
    assert excluded == 1
    table = target_table(entries,(0,2,4))
    def m(*idx):
        return Poly({(i,j,0,0): v for (i,j),v in table[tuple(sorted(idx))].items()})
    multiple_zeros(m)
    lone_zero(table)
    inverse_check()
    distinct_ratio_check(m)
    exceptional_gale(table)
    print('360/361/372: three-or-more, two and one zero all excluded; every accepted row is dense.')
    print('Dense six-variable inclusion map has an exact left inverse and five independent consistency equations.')
    print('No two selected rows are proportional on any four-input subset (15 exact discriminant checks).')
    print('Gale L=0 chart: rank 10, F(1,0,0)=0, det Hess(F)(1,0,0)=432.')


if __name__ == '__main__':
    main()
