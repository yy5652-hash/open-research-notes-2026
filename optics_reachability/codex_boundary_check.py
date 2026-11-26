"""Independent 320-bit interval check of the routed-row minimum, using permanents.
Run from the research directory with the research venv. No optimizer is imported.
"""
import itertools
import json
import os
import sys
from math import factorial, prod
from pathlib import Path

from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.prec = 320
N = 25
PAIRS = ((0, 1), (0, 2), (1, 2))
PIVOTS = (1, 1, 0)
TARGET = json.loads(Path(__file__).with_name("candidate_targets.json").read_text())["B"]
STORAGE = os.environ.get("CODEX_B_STORAGE", "decimal")
assert STORAGE in ("decimal", "binary64")


def component(s):
    digits = s.removeprefix("np.float64(").removesuffix(")")
    return arb(digits if STORAGE == "decimal" else float(digits))


B = [acb(*(component(s) for s in row)) for row in TARGET["amplitudes"]]
NORM = sum(abs(z)**2 for z in B)
PERMS = tuple(itertools.permutations(range(4)))
# Rounded seed only. Interval inclusion below establishes existence.
SEED = """
 .09703144 .05859918 .07924954 .21448959 -.14471882 -.05063572
 -.27597246 .24272571 -.01796447 -.42393864 -.29671064 .14031956
 .09016783 .92104959 .06660280 .50614516 .00463164 -.32437477
 .73789750 -1.52154755 .36559177 .17303313 -.03334095 .09189664 -.06570366
 -.00002296 .00000432 -.00011749 -.00000583 .00003382 -.00001215
"""


def entries(x):
    """Each entry with its affine directional derivatives."""
    rows = [[None] * 4 for _ in range(4)]
    k = 0
    for j in range(4):
        for i in range(4):
            if i < 3 and j == PIVOTS[i]:
                rows[i][j] = (acb(1), {})
                continue
            a = x[k]
            deriv = {k: acb(1)}
            k += 1
            b = arb(0)
            if (i, j) != (0, 3):
                b = x[k]
                deriv[k] = acb(0, 1)
                k += 1
            rows[i][j] = (acb(a, b), deriv)
    assert k == N
    return rows


def conjugate(entry):
    v, ds = entry
    return v.conjugate(), {k: z.conjugate() for k, z in ds.items()}


def polynomial(terms, weight):
    """Value, differential and upper-triangular second differential of products."""
    val, diff, hess = acb(0), {}, {}
    for factors in terms:
        vals = [v for v, _ in factors]
        val += prod(vals)
        for i, (_, di) in enumerate(factors):
            pre = prod(vals[:i] + vals[i+1:])
            for j, c in di.items():
                diff[j] = diff.get(j, 0) + c * pre
            for k in range(i):
                left = prod(vals[:k] + vals[k+1:i] + vals[i+1:])
                for j, c in di.items():
                    for l, f in factors[k][1].items():
                        idx = tuple(sorted((j, l)))
                        hess[idx] = hess.get(idx, 0) + c*f*left*(2 if j == l else 1)
    return (val / weight, {i: v / weight for i, v in diff.items()},
            {i: v / weight for i, v in hess.items()})


def equations(point):
    rows = entries(point)
    mult = point[N:]
    grad = [arb(0) for _ in range(N)]
    H = arb_mat(N, N)
    gap = arb(0)
    for n, target in zip(TARGET["fock_basis_order"], B, strict=True):
        cols = [j for j, power in enumerate(n) for _ in range(power)] + [3]
        terms = ([rows[i][cols[p[i]]] for i in range(4)] for p in PERMS)
        val, ds, hs = polynomial(terms, arb(prod(map(factorial, n))).sqrt())
        err = val-target
        gap += abs(err)**2
        for j, a in ds.items():
            grad[j] += (err.conjugate()*a).real
            for k, b in ds.items():
                if j <= k:
                    H[j, k] += (a.conjugate()*b).real
        for (j, k), a in hs.items():
            H[j, k] += (err.conjugate()*a).real
    C, J = [], arb_mat(6, N)
    for pair_index, (i, j) in enumerate(PAIRS):
        terms = ([rows[i][k], conjugate(rows[j][k])] for k in range(4))
        val, ds, hs = polynomial(terms, arb(1))
        r = pair_index*2
        C.extend((val.real, val.imag))
        for k, a in ds.items():
            J[r, k], J[r+1, k] = a.real, a.imag
            grad[k] += mult[r]*a.real + mult[r+1]*a.imag
        for (k,l), a in hs.items():
            H[k,l] += mult[r]*a.real + mult[r+1]*a.imag
    for j in range(N):
        for k in range(j):
            H[j, k] = H[k, j]
    K = arb_mat(N+6, N+6)
    for i in range(N):
        for j in range(N):
            K[i, j] = H[i, j]
        for j in range(6):
            K[i,N+j] = K[N+j,i] = J[j,i]
    u = [sum(rows[i][k][0]*rows[3][k][0].conjugate() for k in range(4))
         for i in range(3)]
    normal = [t for i, j in PAIRS for t in ((u[i]*u[j].conjugate()).real,
                                               (u[i]*u[j].conjugate()).imag)]
    derivative = 2*sum(a*b for a,b in zip(mult, normal))/NORM
    return arb_mat([[v] for v in grad+C]), K, H, J, gap/NORM, derivative


def positive_pivots(A):
    """Interval symmetric elimination with strictly positive diagonal pivots."""
    A = arb_mat(A)
    pivots = []
    for i in range(A.nrows()):
        p = A[i,i]
        assert p > 0, (i, p)
        pivots.append(p.lower())
        for j in range(i+1, A.nrows()):
            for k in range(j, A.nrows()):
                A[j,k] -= A[i,j]*A[i,k]/p
    return min(pivots)


def permanents(rows):
    values = []
    for n in TARGET["fock_basis_order"]:
        cols = [j for j,power in enumerate(n) for _ in range(power)] + [3]
        perm = sum(prod(rows[i][cols[p[i]]] for i in range(4)) for p in PERMS)
        values.append(perm / arb(prod(map(factorial, n))).sqrt())
    return values


def ray_gap(values):
    coeff = sum(b.conjugate()*a for b,a in zip(B,values))/NORM
    return sum(abs(a-b*coeff)**2 for b,a in zip(B,values))/sum(abs(a)**2 for a in values)


def visible(coords):
    return [[v for v,_ in row] for row in entries(coords)]


def all_fourth_rows(coords, width):
    # The first three visible rows define a four-dimensional linear output space.
    q = visible([b+arb(0,width) for b in coords])[:3]
    columns = [permanents(q+[[acb(int(k==i)) for k in range(4)]]) for i in range(4)]
    def ip(x,y):
        return sum(a.conjugate()*b for a,b in zip(x,y))
    gram = acb_mat([[ip(x,y) for y in columns] for x in columns])
    rhs = acb_mat([[ip(x,B)] for x in columns])
    weights = list(gram.solve(rhs))
    err = [b-sum(w*v[i] for w,v in zip(weights,columns)) for i,b in enumerate(B)]
    return sum(abs(z)**2 for z in err)/NORM


def physical_example(coords, s):
    qs = visible(coords)
    a = qs[-1]
    def inner(x,y):
        return sum(u*v.conjugate() for u,v in zip(x,y))
    def metric(x,y):
        return inner(x,y)+s*inner(x,a)*inner(y,a).conjugate()
    orth = []
    for q in qs[:3]:
        for w in orth:
            coeff = metric(q,w)/metric(w,w).real
            q = [x-coeff*y for x,y in zip(q,w)]
        orth.append(q)
    values = permanents(orth+[a])
    probability = (s*sum(abs(b)**2 for b in values) /
                   ((1+s*inner(a,a).real)*prod(metric(q,q).real for q in orth)))
    return ray_gap(values),probability


def dyadic_center(x, label):
    denominator = 1 << 240
    if "--from-report" in sys.argv:
        assert STORAGE == "decimal"
        report = Path(__file__).with_name("CODEX_ROUND.md").read_text()
        text = report.split(f"<!-- dyadic {label} -->\n```text\n",1)[1].split("\n```",1)[0]
        nums = [int(v) for v in text.split()]
        assert len(nums) == x.nrows()
    else:
        nums = [int((v*denominator).floor().unique_fmpz()) for v in x]
    if "--emit-center" in sys.argv:
        print("dyadic numerators", *nums, sep="\n")
        print("end numerators")
    return arb_mat([[arb(a)/denominator] for a in nums])


def main():
    center = arb_mat([[arb(s).mid()] for s in SEED.split()])
    for _ in range(0 if "--from-report" in sys.argv else 5):
        F, K, *_ = equations(list(center))
        center = (center - K.solve(F)).mid()
    center = dyadic_center(center, "boundary")
    F, K, *_ = equations(list(center))
    Y = K.inv().mid()
    dim = center.nrows()
    identity = arb_mat([[int(i == j) for j in range(dim)] for i in range(dim)])
    radii = arb_mat([[arb(0, "1e-65")] for _ in range(dim)])
    box = center+radii
    _, Kbox, H, J, gap, inward = equations(list(box))
    defect = identity-Y*Kbox
    contraction = max(sum(abs(defect[i,j]) for j in range(dim)).upper() for i in range(dim))
    assert contraction < 1
    inclusion = -Y*F+defect*radii
    assert all(r.contains_interior(k) for r,k in zip(radii,inclusion))
    assert positive_pivots(J*J.transpose()) > 0
    # The penalty vanishes on the constraint tangent space.
    smallest = positive_pivots(H+J.transpose()*J)
    assert inward > 0 and gap > arb("8.75e-7")
    print("Krawczyk inclusion verified. Dimension", dim, "radius 1e-65")
    print("contraction <", float(contraction.upper()))
    print("normalized gap", gap.str(65))
    print("inward derivative", inward.str(65))
    print("minimum augmented Hessian LDL pivot >", float(smallest)*0.999)
    local_box = ray_gap(permanents(visible([v+arb(0,"1e-10") for v in list(center)[:N]])))
    assert local_box > arb("8.75e-7")
    print("projective gap across 1e-10 coordinate box", local_box.str(15))
    any_row = all_fourth_rows(list(center)[:N],"1e-12")
    assert any_row > arb("8.75e-7")
    print("minimum gap for unrestricted fourth row, 1e-12 triple box",any_row.str(15))
    physical_gap, p = physical_example(list(center)[:N], arb("1e-12"))
    assert 0 < p and p < 1 and arb("8.75e-7") < physical_gap < arb("8.7508e-7")
    print("physical example infidelity", physical_gap.str(60))
    print("physical example success probability", p.str(60))
    print("All checks passed.")


if __name__ == "__main__":
    main()
