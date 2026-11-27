"""Exact cut bound for a rank-seven family with both atom layers sheared."""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from codex_round7_audit import (Z, ZERO, PAIRS, layer_gram, minor_function,
                                one_exchange, packet_matrix, permutation_sum, rank_seven_cross)


def shear_gram(num, den=1):
    # Real change of atom lists by den*I + num*J, separately on the two layers.
    base = layer_gram(rank_seven_cross(),150)
    sides = [range(5), range(5,10)]
    result = []
    for i in range(10):
        row = []
        for j in range(10):
            left, right = sides[i//5], sides[j//5]
            a = sum((base[k][j] for k in left),ZERO)
            b = sum((base[i][l] for l in right),ZERO)
            c = sum((base[k][l] for k in left for l in right),ZERO)
            row.append(base[i][j]*Z(den**2) + (a+b)*Z(num*den) + c*Z(num**2))
        result.append(row)
    return result


def cut_gap(matrix, per, cut, coarse):
    base, exchange = one_exchange(matrix, cut, per)
    return base+exchange-coarse


def coefficients(values):
    # Newton interpolation in the binomial basis, then monomial conversion.
    basis = [1]
    poly = [Fraction()] * len(values)
    differences = values.copy()
    for j in range(len(values)):
        multiplier = Fraction(differences[0], factorial(j))
        for k,v in enumerate(basis):
            poly[k] += multiplier*v
        differences = [b-a for a,b in zip(differences, differences[1:])]
        basis = [a-j*b for a,b in zip([0]+basis, basis+[0])]
    assert all(v.denominator == 1 for v in poly)
    return [int(v) for v in poly]


def left_shift(poly, offset):
    # Coefficients of P(offset+x).
    return [sum(poly[i]*comb(i,j)*offset**(i-j) for i in range(j,len(poly)))
            for j in range(len(poly))]


def evaluate(poly, num, den):
    return sum(c*num**j*den**(len(poly)-1-j) for j,c in enumerate(poly))


def compact_chart(poly):
    # Bernstein coefficients of P(-s), then both closed halves of 0 <= s <= 1.
    n = len(poly)-1
    row = [sum(Fraction(poly[j]*(-1)**j*comb(k,j),comb(n,j))
               for j in range(k+1)) for k in range(n+1)]
    left, right = [row[0]], [row[-1]]
    while len(row)>1:
        row = [(a+b)/2 for a,b in zip(row,row[1:])]
        left.append(row[0])
        right.append(row[-1])
    assert min(left+right)>0
    print("two compact Bernstein charts, positive coefficients",len(left)+len(right))


def psd_rank(matrix):
    # Unscaled positive Schur complements. In a PSD matrix a zero diagonal
    # implies a zero row, so no nonzero residual can lack a positive pivot.
    rank = 0
    while matrix:
        pivot = next((i for i,row in enumerate(matrix) if row[i].real()>0),None)
        if pivot is None:
            assert all(z==ZERO for row in matrix for z in row)
            break
        others = [i for i in range(len(matrix)) if i!=pivot]
        d = matrix[pivot][pivot]
        matrix = [[d*matrix[i][j]+Z(-1)*matrix[i][pivot]*matrix[pivot][j]
                   for j in others] for i in others]
        rank += 1
    return rank


def independent_cut_check(matrix, cut, per):
    # Interpolate the full permanent after scaling both directions across the cut.
    left = set(cut)
    values = []
    for s in range(9):
        scaled = [[v*Z(s) if (i in left)!=(j in left) else v for j,v in enumerate(row)]
                  for i,row in enumerate(matrix)]
        values.append(minor_function(scaled)(1023,1023).real())
    poly = coefficients(values)
    assert all(x==0 for x in poly[1::2]) and all(x>=0 for x in poly[::2])
    assert (poly[0],poly[2]) == one_exchange(matrix,cut,per)


def main():
    cut = (*PAIRS[0],*PAIRS[1])
    values = []
    for t in range(21):
        m = shear_gram(t)
        c = permutation_sum(packet_matrix(m,PAIRS)).real()
        values.append(cut_gap(m,minor_function(m),cut,c))
    poly = coefficients(values)
    print("degree",len(poly)-1,"positive coefficients",sum(x>0 for x in poly),
          "constant",poly[0],"leading",poly[-1])
    assert len(poly)==21 and all(v>0 for v in poly)
    # Test the projective charts for t on the entire real line.
    neg = [v*(-1)**i for i,v in enumerate(poly)]
    tail = left_shift(neg,1)
    print("minus infinity to -1:", sum(v>0 for v in tail), "positive shifted coefficients")
    assert min(tail)>0
    compact_chart(poly)
    for num,den in [(-3,2),(-1,5),(1,64),(7,3)]:
        m = shear_gram(num,den)
        per = minor_function(m)
        c = permutation_sum(packet_matrix(m,PAIRS)).real()
        gap = cut_gap(m,per,cut,c)
        assert gap == evaluate(poly,num,den)
        if (num,den)==(-1,5):
            assert psd_rank(m)==7
            print("rank at the singular shear",7)
        if (num,den)==(1,64):
            independent_cut_check(m,cut,per)
            assert all(m[i][j].norm() for i,j in combinations(range(10),2))
            d=m[0][0].real()
            assert all(m[i][i].real()==d for i in range(10))
            purity=Fraction(sum(z.norm() for row in m for z in row), d**2)
            angle=Fraction(max(m[i][j].norm() for i,j in PAIRS), d**2)
            delete=[]
            for i,j in PAIRS:
                mask=1023^(1<<i)^(1<<j)
                p=packet_matrix(m,[pair for pair in PAIRS if pair != (i,j)])
                delete.append(Fraction(per(mask,mask).real(),permutation_sum(p).real()))
            print("dense t=1/64 ratio",Fraction(per(1023,1023).real(),c),
                  "cut/coarse",Fraction(c+gap,c))
            print("purity",purity,"max c^2",angle,"max deletion",max(delete))
    return poly


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    main()
