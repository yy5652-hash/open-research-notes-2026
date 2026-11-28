"""Fraction checks of the conditional reset, serial test and determinant bounds."""

from fractions import Fraction as Q
from itertools import product


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(r, s)) for r, s in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in r) for r in a)


def transpose(a):
    return tuple(zip(*a))


def matmul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in transpose(b)) for row in a)


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def expect(a, v):
    return sum(v[i] * a[i][j] * v[j] for i, j in product(range(len(v)), repeat=2))


def rotate(a, u):
    return matmul(matmul(u, a), transpose(u))


I = ((1, 0), (0, 1))
FLIP = ((0, 1), (1, 0))
P1 = ((0, 0), (0, 1))
BITS = tuple(product(range(2), repeat=2))


def parity(x, y, z, w):
    assert z*z < (1-x)*y and w*w < x*(1-y)
    return (((1-x, 0), (0, x)), ((0, z), (w, 0)),
            ((0, w), (z, 0)), ((1-y, 0), (0, y)))


def action(blocks, a):
    return tuple(tuple(sum(a[i][j] * blocks[2*i+j][k][l] for i, j in BITS)
                       for l in range(2)) for k in range(2))


def serial(first, second):
    c = [action(second, block) for block in first]
    return tuple(tuple(c[2*i+j][l][k] / 2 for j, l in BITS) for i, k in BITS)


def midpoint(first, second, ket):
    return tuple(tuple(sum(ket[2*i+k] * ket[2*j+l] *
                           first[2*i+j][a][c] * second[2*k+l][d][b]
                           for (i, k), (j, l) in product(BITS, repeat=2))
                       for c, d in BITS) for a, b in BITS)


def check(t, off_axis, input_flip):
    first = parity(t**6, t*t, 3*t/4, t**3/2)
    second = parity(t*t/8, Q(1, 2), Q(1, 2), t/8)
    if input_flip:
        first = first[::-1]
    if off_axis:
        b = t**3
        u = scale(1/(1+b*b), ((1-b*b, -2*b), (2*b, 1-b*b)))
        second = tuple(action(second, rotate(tuple(tuple(int((k, l) == ij)
                                            for l in range(2)) for k in range(2)), u))
                       for ij in BITS)
    x = t*t
    eta = Q(41, 400)
    j, k = ((3, 0) if input_flip else (1, 2))
    original = serial(first, second)
    vector = [Q(0)] * 4
    vector[j] = 1
    vector[k] = -original[j][k] / original[k][k]
    v = tuple(vector)
    assert expect(original, v) < 0

    h_index = 0 if input_flip else 1
    effect = rotate(P1, FLIP) if input_flip else P1
    reset = tuple(scale(effect[l][i], P1) for i, l in BITS)
    added = tuple(add(a, scale(eta, b)) for a, b in zip(first, reset))
    norm_inv = [Q(1), Q(1)]
    norm_inv[h_index] = Q(20, 21)
    damped = tuple(scale(norm_inv[i]*norm_inv[l], added[2*i+l]) for i, l in BITS)
    assert all(sum(damped[2*i+l][n][n] for n in range(2)) == int(i == l) for i, l in BITS)

    q_unscaled = expect(serial(reset, second), v)
    assert 0 < q_unscaled <= v[k]**2/2
    unconditional = (P1, scale(0, P1), scale(0, P1), P1)
    assert q_unscaled * 8 < expect(serial(unconditional, second), v)
    v_pulled = tuple(z / norm_inv[i] for z, (i, _) in zip(v, BITS))
    attenuated_score = expect(serial(damped, second), v_pulled)
    assert attenuated_score == expect(original, v) + eta*q_unscaled < 0

    normalizer = ((norm_inv[0], 0), (0, norm_inv[1]))
    for a, b in ((Q(1), Q(0)), (Q(3, 5), Q(2, 5)), (Q(1, 10), Q(1, 5))):
        s = ((a, b), (b, 2-a))
        assert det(s) > 0
        source = rotate(s, normalizer)
        base = action(first, source)
        result = action(damped, s)
        assert det(result) == det(base) + eta*source[h_index][h_index]*base[0][0]
        assert det(result) >= eta*(1-x)*det(s)/(1+eta)**2

    ket = (Q(2), Q(-3), Q(5), Q(-7))
    scaled = tuple(norm_inv[i]*z for z, (i, _) in zip(ket, BITS))
    test = (Q(11), Q(2), Q(4), Q(-7))
    reset_score = expect(midpoint(reset, second, scaled), test)
    assert reset_score > 0
    assert (expect(midpoint(damped, second, ket), test) ==
            expect(midpoint(first, second, scaled), test) + eta*reset_score)


for t, off_axis, input_flip in product((Q(1, 8), Q(1, 128), Q(1, 2**20)), (False, True), (False, True)):
    check(t, off_axis, input_flip)

assert Q(1, 1152) < Q(1, 1024)  # x < 2 sqrt(s)/48 <= sqrt(2)/48 < 1/32
assert Q(73, 2304) == Q(1, 48) + 25*Q(1, 48)**2 < Q(31, 864)
print("12 exact conditional-reset fixtures, 36 determinant checks, constants verified")
