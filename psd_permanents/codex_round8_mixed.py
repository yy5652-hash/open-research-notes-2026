"""Exact stress test of the unrestricted mixed sector for three or four peers."""
from itertools import product
from random import Random

from codex_round8_separators import dot, inner, multiply, permanent, polynomial, random_row


def insertion(rows):
    h = {(): 1}
    for row in rows:
        h = multiply(h, polynomial(row))
    extensions = [multiply(h, {(i,): 1}) for i in range(len(rows[0]))]
    return [[inner(a, b) for b in extensions] for a in extensions]


def border(left, right):
    n = len(left)
    g = [[dot(a, b)*dot(c, d) for b, d in zip(left, right)]
         for a, c in zip(left, right)]
    p = permanent(g)
    m = [[permanent([[g[k][l] for l in range(n) if l != j]
                     for k in range(n) if k != i]) for j in range(n)] for i in range(n)]
    ka, kb = insertion(left), insertion(right)
    positions = list(product(range(len(ka)), range(len(kb))))
    weights = [[a[i]*b[j] for a, b in zip(left, right)] for i, j in positions]
    mw = [[dot(row, w) for row in m] for w in weights]
    gap = [[ka[i][k]*kb[j][l] - int((i, j) == (k, l))*p - dot(weights[s], mw[t])
            for t, (k, l) in enumerate(positions)] for s, (i, j) in enumerate(positions)]
    return gap


def positive_definite(matrix):
    # Bareiss elimination. With positive leading pivots Sylvester applies.
    a = [row[:] for row in matrix]
    old = 1
    for k in range(len(a)):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                entry, remainder = divmod(pivot*a[i][j]-a[i][k]*a[k][j], old)
                assert remainder == 0
                a[i][j] = entry
        old = pivot
    return True


def direct_border(left, right, t):
    """Independent literal Fischer and packet norm calculation on a test tensor."""
    nleft, nright = len(left[0]), len(right[0])
    forms = [multiply(polynomial(a + [0]*nright), polynomial([0]*nleft + b))
             for a, b in zip(left, right)]
    forms.append({(i, nleft+j): t[i*nright+j] for i in range(nleft) for j in range(nright)})
    f = {(): 1}
    for q in forms:
        f = multiply(f, q)
    return inner(f, f) - permanent([[inner(a, b) for b in forms] for a in forms])


def check():
    rng = Random(817781)
    for n in (3, 4):
        for index in range(20):
            left = [random_row(rng, n) for _ in range(n)]
            right = [random_row(rng, n) for _ in range(n)]
            matrix = border(left, right)
            assert positive_definite(matrix)
            if index < 3:
                t = random_row(rng, n*n)
                assert direct_border(left, right, t) == dot(t, [dot(row, t) for row in matrix])
        print("mixed peers", n, "20 exact positive definite borders of size", n*n)
    # Two distinct assignments of the free atoms may cancel in mixed degree.
    # Use one peer e0*f0, and free atoms e0+f0, e0-f0: the mixed packet is zero.
    left = right = [[1]]
    single = direct_border(left, right, [1])
    assert single == 2 and direct_border(left, right, [0]) == 0
    print("two mixed assignments: separate gaps 2+2, combined gap 0")


if __name__ == "__main__":
    check()
