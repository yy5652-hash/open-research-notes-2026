"""Certify a WH fiducial cap around the second Clifford orbit of Hesse SICs.

The conjugation and label permutations below transport the 72 Hesse contact
measurements. Their Weyl–Heisenberg twirls give 10 distinct branch seeds.
The frame operator on the contact hyperplane yields positive mixture weights
throughout a certified Hilbert–Schmidt ball about their weighted centroid.
"""
from itertools import combinations

from codex_local_certificate import (
    D, acb_mat, adj, arb, arb_mat, column, eye, f, h, ii, is_triangle,
    labels, pi, polar, positive, proj, require, vec,
)


COVER_CAP = arb(1)/9000
eta = (ii*(2*pi/9)).exp()
V = acb_mat([[1, 0, 0], [0, eta, 0], [0, 0, eta**2]])
secondary_f = V*f


def relabel(index):
    a, b = labels[index]
    return 3*a + (b-int(a == 1)) % 3


def translated_key(ids):
    return min(tuple(sorted(3*((k//3+a) % 3)+(k%3+b) % 3 for k in ids))
               for a, b in labels)


def weighted_vertices():
    classes = {}
    for old in combinations(range(9), 3):
        if is_triangle(old):
            new = tuple(relabel(k) for k in old)
            key = translated_key(new)
            if key not in classes:
                u = V*polar(old)
                parts = [proj(adj(D[k])*column(u, j)) for j, k in enumerate(new)]
                classes[key] = [0, (parts[0]+parts[1]+parts[2])/3]
            classes[key][0] += 1
    require(sorted(n for n, _ in classes.values()) == [3]*3+[9]*7,
            "incorrect translation multiplicities")
    return [(arb(n)/72, r) for n, r in classes.values()]


def hs_column(a):
    entries = vec(a)
    root_two = arb(2).sqrt()
    return arb_mat([[x if i < 3 else x*root_two] for i, x in enumerate(entries)])


def main():
    p = proj(secondary_f)
    centre = h*p + (1-h)*eye/3
    normals = [hs_column(eye/arb(3).sqrt()),
               hs_column((p-eye/3)*(arb(3)/2).sqrt())]
    s = normals[0]*normals[0].transpose()+normals[1]*normals[1].transpose()
    vertices = [(weight, hs_column(r-centre)) for weight, r in weighted_vertices()]
    for weight, b in vertices:
        s += weight*b*b.transpose()
    positive(s)
    # On the affine hyperplane, coefficients w_j(1+<S^{-1}b_j,x>) sum
    # to 1 and reconstruct centre+x. Bound the norm of each covector.
    distances = []
    for _, b in vertices:
        covector = s.solve(b)
        distances.append(1/(covector.transpose()*covector)[0, 0].sqrt())
    radius = min(v.lower() for v in distances)
    visibility = h/(1-3*COVER_CAP/2)
    displacement = ((arb(2)/3)*(visibility**2-h**2)).sqrt()
    require(visibility < 1 and radius > displacement, "insufficient cap margin")
    print("Ten contact seeds; affine rank 7.")
    print("Certified ball radius at least", radius.str(55))
    print("Cap edge displacement", displacement.str(55))
    print("PASS: exact secondary WH visibility for infidelity <=", COVER_CAP)


if __name__ == "__main__":
    main()
