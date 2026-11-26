"""Exact algebra audit. All calculations use Python integers or fractions."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

DIM = 8
BITS = (1, 2, 4)
PAIRS = tuple(product(range(DIM), repeat=2))


def tensor_units(x, y, a, b, retention):
    """(2D)^tensor3(E_xy)[a,b]."""
    value = 1
    for bit in BITS:
        value *= (
            2 * retention * ((x & bit) == (a & bit) and (y & bit) == (b & bit))
            + (1 - retention) * ((x & bit) == (y & bit) and (a & bit) == (b & bit))
        )
    return value


def marginal_unit(x, y, a, b, retained):
    dropped = 7 ^ retained
    return (
        ((x ^ y) & dropped) == ((a ^ b) & dropped) == 0
        and (x & retained) == (a & retained)
        and (y & retained) == (b & retained)
    )


def subset_units(x, y, a, b, retention):
    return sum(
        (2 * retention) ** retained.bit_count()
        * (1 - retention) ** (3 - retained.bit_count())
        * marginal_unit(x, y, a, b, retained)
        for retained in range(DIM)
    )


def spin_units(x, y, a, b, retention):
    """8 D^tensor3(E_xy)[a,b] via transposed spin flip."""
    trace_eye = int(x == y and a == b)
    local = 2 * sum(marginal_unit(x, y, a, b, bit) for bit in BITS) - 3 * trace_eye
    unit = int(x == a and y == b)
    flipped = (-1) ** ((x ^ y).bit_count()) * (a == (7 ^ y) and b == (7 ^ x))
    c = 1 - retention**2
    h = retention * c
    u = 4 * retention**2 * (1 + retention)
    v = 4 * retention**2 * (1 - retention)
    return c * trace_eye + h * local + u * unit + v * flipped


def audit_unit_identities():
    # Each entry is a polynomial in retention of degree at most three.
    # Four distinct exact evaluations thus certify the entire identity.
    for retention in (Q(-1, 3), Q(0), Q(1, 2), Q(1)):
        for (x, y), (a, b) in product(PAIRS, repeat=2):
            expected = tensor_units(x, y, a, b, retention)
            assert subset_units(x, y, a, b, retention) == expected
            assert spin_units(x, y, a, b, retention) == expected
            flip_sign = (-1) ** ((x ^ y).bit_count())
            assert tensor_units(x, y, a, b, -retention) == flip_sign * tensor_units(
                7 ^ y, 7 ^ x, a, b, retention
            )
    print("Exact tensor, marginal, spin and sign-reflection identities: 64 matrix units.")


def audit_scalar_certificate():
    # Each variable has degree at most two in this polynomial identity.
    # A three-point rational grid per variable certifies the identity.
    for h, v, slack, delta in product((Q(-1), Q(0), Q(2, 3)), repeat=4):
        bottom = 4 * h - slack
        characteristic = slack**2 + (bottom - v) * slack - bottom * v * delta
        nonnegative_form = (
            2 * h * (4 * h - 3 * v) * slack
            + v * slack**2
            + bottom * v * (slack - 2 * h * delta)
        )
        assert 2 * h * characteristic == nonnegative_form

    # Degree at most three for the reference knots and the sign factor.
    for r in (Q(0), Q(1, 7), Q(1, 2), Q(1)):
        c, h = 1 - r**2, r * (1 - r**2)
        u, v = 4 * r**2 * (1 + r), 4 * r**2 * (1 - r)
        assert c - h == (1 + r) * (1 - r)**2
        assert c + h == (1 + r)**2 * (1 - r)
        assert c - h - (1 - r)**3 == 2 * r * (1 - r)**2
        assert (1 + r)**3 - (c + h) == 2 * h + u
        assert 4 * h - 3 * v == 4 * r * (1 - r) * (1 - 2 * r)
    print("Exact polynomial identities for the uniform certificate and reference knots.")


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*right)] for row in left]


def audit_calibration():
    references = (
        ({0: 1}, (27, 9, 9, 9, 3, 3, 3, 1)),
        ({0: 1, 7: 1}, (18, 10, 6, 6, 6, 6, 6, 6)),
        *(({0: 1, sum(bits): 1}, (21, 9, 9, 9, 7, 3, 3, 3))
          for bits in combinations(BITS, 2)),
    )
    for state, spectrum in references:
        norm = sum(amplitude**2 for amplitude in state.values())
        # Integer matrix for norm * 64Y, using marginal expansion at p=1/2.
        matrix = [[sum(
            vx * vy * sum(
                2 ** mask.bit_count() * marginal_unit(x, y, a, b, mask)
                for mask in range(DIM)
            ) for (x, vx), (y, vy) in product(state.items(), repeat=2)
        ) for b in range(DIM)] for a in range(DIM)]
        # Eight trace powers determine the characteristic polynomial (Newton identities).
        power = matrix
        for k in range(1, DIM + 1):
            assert sum(power[i][i] for i in range(DIM)) == sum((norm * e)**k for e in spectrum)
            if k < DIM:
                power = multiply(power, matrix)
        assert all(sum(max(e - knot, 0) for e in spectrum) <= bound
                   for knot, bound in ((3, 42), (9, 18)))
    print("Exact calibration spectra: product, GHZ, and Bell x pure on three cuts.")


if __name__ == "__main__":
    audit_unit_identities()
    audit_scalar_certificate()
    audit_calibration()
