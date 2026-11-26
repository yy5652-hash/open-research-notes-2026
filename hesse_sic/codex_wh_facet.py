"""Certify the inner radius of the Weyl–Heisenberg Hesse contact simplex.

The eight exact vertices, their common witness value, and the identity of
their centroid follow from the symmetry and polar formulas in CODEX_ROUND.md.
This script uses 320-bit Arb balls to certify affine rank and face distances.
Run in the project venv with -B.
"""
from itertools import combinations

from codex_local_certificate import (
    D, adj, arb, arb_mat, column, eye, f, h, inner, is_triangle, labels,
    polar, positive, proj, require,
)


def representative_triangles():
    """A common translation preserves the seed and the label sum modulo 3."""
    representatives = {}
    for ids in combinations(range(9), 3):
        if is_triangle(ids):
            key = tuple(sum(labels[j][k] for j in ids) % 3 for k in range(2))
            representatives.setdefault(key, ids)
    require(set(representatives) == set(labels) - {(0, 0)}, "wrong orbit sums")
    return list(representatives.values())


def twirled_polar_seed(ids):
    u = polar(ids)
    columns = [adj(D[k]) * column(u, j) for j, k in enumerate(ids)]
    return (proj(columns[0]) + proj(columns[1]) + proj(columns[2])) / 3


def main():
    seeds = [twirled_polar_seed(ids) for ids in representative_triangles()]
    centre = h * proj(f) + (1-h) * eye/3
    offsets = [r - centre for r in seeds]
    # G has null direction 1. Adding its orthogonal projector lifts solely
    # that direction. Positive definiteness then verifies affine rank seven.
    lift = arb_mat([[inner(a, b) + arb(1)/8 for a in offsets] for b in offsets])
    positive(lift)
    unit = arb_mat([[int(i == j) for j in range(8)] for i in range(8)])
    inverse = lift.solve(unit)
    # For a perturbed seed centre+x, coefficient i is 1/8 + <b_i,x>,
    # with ||b_i||²=(G^+)_{ii}. Thus the following are the eight distances
    # from the centre to the bounding hyperplanes in Hilbert–Schmidt norm.
    distances_squared = [1 / (64 * (inverse[i, i] - arb(1)/8))
                         for i in range(8)]
    bound = arb(9) / 500
    require(all(r2 > bound**2 for r2 in distances_squared), "radius bound failed")
    # q=1-|<f,phi>|². The ray-plane intersection has v=h/(1-3q/2)
    # and squared offset (2/3)(v²-h²), both increasing in this cap.
    cap = arb(1) / 4096
    v = h / (1-3*cap/2)
    cap_norm_squared = arb(2)/3 * (v**2 - h**2)
    require(v < 1 and cap_norm_squared < bound**2, "fiducial cap failed")
    print("Affine rank 7; every face distance exceeds 9/500.")
    print("First face distance:", distances_squared[0].sqrt().str(55))
    print("At infidelity 1/4096, seed displacement:",
          cap_norm_squared.sqrt().str(55))
    print("PASS: exact local visibility throughout the closed WH fidelity cap.")


if __name__ == "__main__":
    main()
