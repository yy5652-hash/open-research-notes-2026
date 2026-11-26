"""Certify the mode-specific boundary root and its inclusion in round-3 squares."""
from itertools import combinations

from flint import acb, arb, arb_mat, ctx

import codex_boundary_check as boundary
from codex2_tangent_boxes import cross, dot
from codex2_zero_herald import setup
from codex3_fibres import boundary_centers

ctx.prec = 320


def main():
    center = arb_mat([[arb(s).mid()] for s in boundary.SEED.split()])
    for _ in range(5):
        values, jac, *_ = boundary.equations(list(center))
        center = (center-jac.solve(values)).mid()
    dim = center.nrows()
    values, jac, *_ = boundary.equations(list(center))
    inverse = jac.inv().mid()
    radius = arb(0,'1e-65')
    perturbation = arb_mat([[radius] for _ in range(dim)])
    box = center+perturbation
    _, bounds, H, J, gap, inward = boundary.equations(list(box))
    identity = arb_mat([[int(i == j) for j in range(dim)] for i in range(dim)])
    defect = identity-inverse*bounds
    krawczyk = -inverse*values+defect*perturbation
    assert max(sum(abs(defect[i,j]) for j in range(dim)) for i in range(dim)) < 1
    assert all(radius.contains_interior(k) for k in krawczyk)
    assert boundary.positive_pivots(J*J.transpose()) > 0
    assert boundary.positive_pivots(H+J.transpose()*J) > 0 and inward > 0
    assert gap > arb('8.75e-7')
    positive_gap, probability = boundary.physical_example(list(center)[:boundary.N],arb('1e-12'))
    assert 0 < probability < 1 and positive_gap < arb('8.7508e-7')

    rows = boundary.visible(list(box)[:boundary.N])
    width = arb(2)**-26
    displacement = arb(0)
    count = 0
    for param in setup():
        _,_,C = param
        pivots = [cross(C[(i+1)%3],C[(i+2)%3]) for i in range(3)]
        for (i,j),(_,old) in zip(combinations(range(4),2),boundary_centers(param,width),strict=True):
            P = cross(rows[i][:3],rows[j][:3])
            offset = dot(P,pivots[0])/dot(P,pivots[2])-old
            size = max(offset.real.abs_upper(),offset.imag.abs_upper())
            assert size < width
            displacement = max(displacement,size)
            count += 1
    print(boundary.STORAGE, 'certified boundary root, gap',gap.str(58))
    print('positive-success example gap',positive_gap.str(24))
    print('all',count,'previously covered squares contain these projections',
          'with maximum component displacement <',displacement.upper().str(8))


if __name__ == '__main__':
    main()
