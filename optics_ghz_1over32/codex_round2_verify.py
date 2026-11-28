"""Exact four-column certificates, the 342 determinant identity, and the round census."""
import json
from fractions import Fraction
from itertools import combinations, permutations
from math import prod

from codex_rank_filter import ROOT, THREE, gauge, target_table
from codex_sparse_pivot import E, R, MISSING_EDGE, PIVOTS, Poly, as_poly, canonical, unit
from codex_verify import components, private_pair_test


def read_table(columns):
    entries, _, excluded = gauge(columns)
    table = target_table(entries, (0, 2, 4))
    def coefficient(*indices):
        return Poly({(i, j, 0, 0): n for (i, j), n in table[tuple(sorted(indices))].items()})
    return coefficient, excluded


def silent_pairs(supports):
    cases = {67: (5, 4, (0, 1, 2, 3)), 316: (5, 4, (0, 1, 2, 3)),
             349: (2, 4, (0, 1, 3, 5)), 352: (5, 2, (0, 3, 1, 4))}
    for rep, (k, s, group) in cases.items():
        cf, excluded = read_table(supports[rep])
        a, b, c, d = group
        assert all(not cf(k, s, j) for j in group)
        assert not cf(k, a, b) and not cf(k, c, d)
        # Cross entries normalize to one by these nonzero column multipliers.
        scales = {a: as_poly(1), b: cf(k,a,c)/cf(k,b,c),
                  c: as_poly(1)/cf(k,a,c), d: as_poly(1)/cf(k,a,d)}
        def val(p, i, j):
            return cf(p,i,j)*scales[i]*scales[j]
        one = as_poly(1)
        assert all(val(k,i,j) == one for i in (a,b) for j in (c,d))
        A, B, C, D, F, G = [val(s,i,j) for i,j in ((a,b),(c,d),(a,c),(a,d),(b,c),(b,d))]
        assert unit(C*G-D*F, excluded) or rep == 352
        if rep == 352:
            # Possible singular cross matrix. Compare the pair columns on the two
            # independent linear functionals given by their common complementary indices.
            # a,b normalized directions are distinguished at the c,d pair with input 2;
            # c,d are distinguished at a,b with input 0,3.
            assert unit(cf(2,0,4)-cf(2,3,4), excluded)
            assert cf(5,0,1) == cf(5,3,1) and unit(cf(5,0,1), excluded)
            assert not cf(0,3,4) and unit(cf(0,3,1), excluded)
        assert unit(A, excluded)
        if not unit(B, excluded):
            assert not B and (unit(C-F, excluded) or unit(D-G, excluded))
        defects = [C-G-eps*(F-D) for eps in (1,-1)]
        if rep == 316:
            assert defects == [(1-E)/(E*R), (1+E)/(E*R)] and excluded == 1
            expected = [0,1,1,1]
            assert [cf(*t) for t in combinations(group,3)] == list(map(as_poly,expected))
            def specialize(v):
                return sum((Poly({(0,j,0,0): n*(-1)**i}) for (i,j,_,_),n in v.items()), as_poly(0))
            m = [-R, R, as_poly(0), as_poly(0)]
            l = [v+Fraction(delta,2) for v,delta in zip(m,(1,1,1,-1))]
            for i,j in combinations(group,2):
                assert specialize(cf(k,i,j)) == m[i]+m[j]
                assert specialize(cf(s,i,j)) == l[i]+l[j]
            def quadratic_sum(values, triple):
                return sum((values[i]*values[j] for i,j in combinations(triple,2)), as_poly(0))
            first, second, third = ((0,1,2),(0,1,3),(0,2,3))
            assert quadratic_sum(m,second) == quadratic_sum(m,first)
            assert quadratic_sum(l,second)-quadratic_sum(l,first) == as_poly(-1)
            assert not quadratic_sum(m,third) and quadratic_sum(l,third) == as_poly(Fraction(-1,4))
        else:
            assert all(unit(v, excluded) for v in defects)
        print(rep, 'four-column obstruction')


def certificate_282(supports):
    cf, _ = read_table(supports[282])
    assert cf(2,5,0) == R and not any(cf(2,5,i) for i in (1,3,4))
    assert cf(0,5,1) == R and not cf(0,5,3) and not cf(0,5,4)
    grid = [[cf(i,*p) for p in ((0,1),(0,5),(1,5))] for i in (2,3,4)]
    assert grid == [[as_poly(x) for x in row] for row in ((0,R,0),(R,0,1),(0,0,1))]


def det3(cols):
    a,b,c = cols
    return sum((1 if p in ((0,1,2),(1,2,0),(2,0,1)) else -1)*a[p[0]]*b[p[1]]*c[p[2]]
               for p in permutations(range(3)))


def verify_342(supports):
    # Laurent ring in rho. The rowwise determinant-preserving normalization is
    # z4=(1,1,0); z0=(x,0,h), h=-rho/2, 2xh=1.
    cf, _ = read_table(supports[342])
    h = Poly({(0,1,0,0): Fraction(-1,2)})
    x = Poly({(0,-1,0,0): -1})
    cols = [(x,0,h),(x+1,1,h),(x-1,-1,h),(-x,0,h),(1,1,0),(-1,1,0)]
    for triple in THREE:
        per = sum((prod(cols[j][k] for j,k in zip(triple,p)) for p in permutations(range(3))), as_poly(0))
        expected = sum((as_poly(coef*(-1)**a)*Poly({(0,b,0,0):1})
                        for (a,b,_,_),coef in cf(*triple).items()),as_poly(0))
        assert per == expected
    d1,d2 = (det3([cols[j] for j in triple]) for triple in ((0,3,4),(1,2,5)))
    assert d1*d2 == -2*R
    entries, _, _ = gauge(supports[342])
    signal_det = 0
    for p in permutations(range(6)):
        sign = (-1)**sum(a>b for a,b in combinations(p,2))
        signal_det += sign*prod(sum(n*(-1)**i for (i,_),n in entries.get((j,k),{}).items())
                                for j,k in enumerate(p))
    assert abs(signal_det) == 2
    print('342: all 20 formal permanents and complementary determinant product -2 rho')


def attainable():
    """Direct creation-polynomial check. Rows are divided by 2 (signal) or 2 sqrt(2) (detector)."""
    columns = []
    for block in range(3):
        for sign in (1, -1):
            column = {2*block: 1, 2*block+1: sign}
            for side in (0, 1):
                column[6+2*((block+1)%3)+side] = 1
                column[6+2*((block-1)%3)+side] = sign*(-1)**side
            columns.append(column)
    for i, first in enumerate(columns):
        for j, second in enumerate(columns):
            assert sum((2 if r<6 else 1)*v*second.get(r,0)
                       for r,v in first.items()) == 8*(i==j)
    state = {(): 1}
    for column in columns:
        updated = {}
        for monomial, coefficient in state.items():
            for row, value in column.items():
                key = tuple(sorted((*monomial,row)))
                updated[key] = updated.get(key,0)+coefficient*value
        state = {key:v for key,v in updated.items() if v}
    hits = []
    for i in (6,7):
        for j in (8,9):
            for k in (10,11):
                amplitudes = {key[:3]:v for key,v in state.items() if key[3:]==(i,j,k)
                              and key[2]<6}
                assert set(amplitudes) == {(0,2,4),(1,3,5)}
                assert set(map(abs,amplitudes.values())) == {8}
                hits.append(sum(Fraction(v*v, 4**3*8**3) for v in amplitudes.values()))
    assert hits == [Fraction(1,256)]*8 and sum(hits)==Fraction(1,32)
    print('Exact isometry: eight heralds of 1/256, total 1/32')


def main():
    supports = json.loads((ROOT/'railtypes.json').read_text())
    verify_342(supports)
    silent_pairs(supports)
    certificate_282(supports)
    prev = {59,62,212,236,307,308,330,332}
    open_ids = [i for i,c in enumerate(supports) if i not in prev and
                tuple(map(len,components(c))) in ((1,5),(6,)) and private_pair_test(c)=='open']
    reps = set(PIVOTS) | set(MISSING_EDGE) | {67,282,316,349,352,360}
    by_key = {canonical(supports[i]):i for i in reps}
    assert len(open_ids)==129 and len(by_key)==26
    groups = {rep:[] for rep in reps}
    for i in open_ids:
        c=supports[i]
        admissible = [s for s in ((0,j,k) for j in (2,3) for k in (4,5))
                      if all(len(set(col)&set(s))<=1 and len(set(col)-set(s))<=1 for col in c)]
        assert admissible == [(0,2,4)]
        balanced = [s for s in combinations(range(6),3) if 0 in s and
                    all(len(set(col)&set(s))<=1 and len(set(col)-set(s))<=1 for col in c)]
        assert balanced == [(0,2,4)]
        groups[by_key[canonical(c)]].append(i)
    assert groups[360] == [360,361,372] and len(groups[342]) == 5
    print('Zero:',sum(len(ids) for rep,ids in groups.items() if rep not in (342,360)))
    print('Bound:',groups[342], 'Six-cycle for separate Gale test:',groups[360])
    attainable()


if __name__ == '__main__':
    main()
