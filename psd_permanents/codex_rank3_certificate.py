"""Exact rational covers for Marcus (m, 2), 5 <= m <= 8, rank <= 3."""
from fractions import Fraction as Q
from math import comb, factorial

SCALE = 10**12
ONE_THIRD = Q(1, 3)


def rounded_down(x):
    return Q(x * SCALE // 1, SCALE)


def rounded_up(x):
    return -rounded_down(-x)


def exp_bounds_nonnegative(x, degree):
    assert 0 <= x < degree + 2
    term = total = Q(1)
    for k in range(1, degree + 1):
        term *= x / k
        total += term
    tail = term * x / (degree + 1) / (1 - x / (degree + 2))
    return rounded_down(total), rounded_up(total + tail)


def log_bounds_ge_one(x):
    assert x >= 1
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    total = error = Q(0)
    for value, count in [(x, 1), (Q(2), shift)]:
        ratio = (value - 1) / (value + 1)
        total += 2 * count * sum(ratio**(2*j + 1) / (2*j + 1) for j in range(20))
        error += 2 * count * ratio**41 / (41 * (1 - ratio**2))
    return rounded_down(total), rounded_up(total + error)


def log_bounds(x):
    assert x > 0
    if x >= 1:
        return log_bounds_ge_one(x)
    lower, upper = log_bounds_ge_one(1 / x)
    return -upper, -lower


def bregman_roots(n):
    upper = [Q(0), Q(1)]
    for k in range(2, n + 1):
        left, right = 0, k * SCALE
        target = factorial(k) * SCALE**k
        while right - left > 1:
            mid = (left + right) // 2
            if mid**k < target:
                left = mid
            else:
                right = mid
        assert (right - 1)**k < target <= right**k
        upper.append(Q(right, SCALE))
    assert all(2 * upper[k] > upper[k-1] + upper[k+1] for k in range(1, n))
    assert all(x < y for x, y in zip(upper, upper[1:]))
    return upper


ROOTS = bregman_roots(8)


def envelope(x):
    assert 0 <= x <= 8
    k = int(x)
    if x == k:
        return ROOTS[k]
    return ROOTS[k] + (x - k) * (ROOTS[k+1] - ROOTS[k])


def tilt_entropy_upper(t):
    if t == Q(1, 2):
        return log_bounds(Q(3, 2))[1] - Q(1, 3)
    if t == 1:
        return log_bounds(Q(3))[1] - Q(5, 6)
    a, b = 3*t, 3*(1-t)
    u = a*a * (log_bounds(a)[1]/6 - Q(5, 36))
    v = b*b * (log_bounds(b)[0]/6 - Q(5, 36))
    return rounded_up(2 * (u - v) / (a - b))


TILTS = [(t, tilt_entropy_upper(t)) for t in map(lambda j: Q(j, 50), range(25, 51))]


def base_lower(m):
    return rounded_down(
        Q(factorial(2*m+2), 2**(m+1)) / exp_bounds_nonnegative(Q(3*m), 100)[1]
    )


def lower(m, purity_lower, top_offset=Q(0), middle_offset=Q(0)):
    exponent = (2*m - Q(3, 4)) * (purity_lower - ONE_THIRD)
    if m == 5:
        exponent = max(exponent, *(
            10 * (t * top_offset + (1-t) * middle_offset) - entropy
            for t, entropy in TILTS
        ))
    value = exp_bounds_nonnegative(exponent, 26)[0]
    return rounded_down(BASES[m] * value)


BASES = {m: base_lower(m) for m in range(5, 9)}


def two_entries_upper(cap, total, min_row):
    excess_cap = cap - 1
    budget = max(0, (total - 4 - min_row)/2)
    first = min(excess_cap, budget)
    second = min(excess_cap, budget - first)
    return max(1 + excess_cap**2, (1 + first**2) * (1 + second**2))


def five_rows_upper(cap, total, min_row):
    """Upper bound conditional on the count of rows whose sum exceeds two."""
    clipped_cap = min(2, cap)
    maximum = two_entries_upper(clipped_cap, total, min_row)
    if cap <= 2:
        return maximum
    assert cap <= 3 and total <= 10
    for h in range(1, 5):
        excess = min(h * (cap - 2), total - 2*h - (5-h) * min_row)
        if excess <= 0:
            continue
        split_bregman = ROOTS[2]**h * envelope((total - 2*h)/(5-h))**(5-h)
        coefficients = [
            Q(comb(h,j), h**j) * envelope(min(2, (total-2*j)/(5-j)))**(5-j)
            for j in range(1, h+1)
        ]
        pieces = 8
        clipped_bound = Q(0)
        for j in range(pieces):
            left, right = excess * j / pieces, excess * (j+1) / pieces
            residual = sum(a * right**k for k, a in enumerate(coefficients, 1))
            clipped_bound = max(
                clipped_bound, two_entries_upper(2, total - left, min_row) + residual
            )
        maximum = max(maximum, min(split_bregman, clipped_bound))
    return maximum


def certify_scalar(m):
    stack = [(ONE_THIRD, Q(1), 0)]
    accepted = 0
    minimum_ratio = None
    while stack:
        lo, hi, depth = stack.pop()
        lhs, rhs = lower(m, lo), envelope(m*hi)**m
        if lhs > rhs:
            accepted += 1
            ratio = rounded_down(lhs/rhs)
            minimum_ratio = ratio if minimum_ratio is None else min(minimum_ratio, ratio)
        else:
            assert depth < 20, (m, lo, hi)
            mid = (lo + hi)/2
            stack.extend([(lo, mid, depth+1), (mid, hi, depth+1)])
    return accepted, minimum_ratio


def square_min(a, b):
    return 0 if a <= 0 <= b else min(a*a, b*b)


def middle(r, v):
    return -r/2 + v * (min(r, ONE_THIRD-r) + r/2)


def certify_five():
    # Split at r=1/6 so s and r+s are bilinear on each spectral rectangle.
    stack = [(Q(0), Q(1,6), Q(0), Q(1), 0), (Q(1,6), Q(2,3), Q(0), Q(1), 0)]
    accepted = refined = 0
    minimum_ratio = None
    while stack:
        a, b, c, d, depth = stack.pop()
        s_values = [middle(r,v) for r in (a,b) for v in (c,d)]
        sums = [r + middle(r,v) for r in (a,b) for v in (c,d)]
        s_lo, s_hi = min(s_values), max(s_values)
        t_lo, t_hi = min(sums), max(sums)
        p_lo = ONE_THIRD + a*a + square_min(s_lo,s_hi) + t_lo*t_lo
        p_hi = min(1, ONE_THIRD + b*b + max(s_lo*s_lo,s_hi*s_hi) + t_hi*t_hi)
        lhs, rhs = lower(5, p_lo, a, s_lo), envelope(5*p_hi)**5
        cap, total = 5*(ONE_THIRD+b), 25*p_hi
        use_refined = lhs <= rhs and cap <= 3 and total <= 10
        if use_refined:
            rhs = min(rhs, five_rows_upper(cap, total, 5*(ONE_THIRD-t_hi)))
        if lhs > rhs:
            accepted += 1
            refined += use_refined
            ratio = rounded_down(lhs/rhs)
            minimum_ratio = ratio if minimum_ratio is None else min(minimum_ratio, ratio)
        else:
            assert depth < 26, (a, b, c, d, lhs, rhs)
            if depth % 2 == 0:
                mid = (a+b)/2
                stack.extend([(a, mid, c, d, depth+1), (mid, b, c, d, depth+1)])
            else:
                mid = (c+d)/2
                stack.extend([(a, b, c, mid, depth+1), (a, b, mid, d, depth+1)])
    return accepted, refined, minimum_ratio


if __name__ == "__main__":
    count, refined, ratio = certify_five()
    print(f"m=5 closed on {count} rational boxes, {refined} using cycle bound, ratio >= {ratio}", flush=True)
    for m in range(6, 9):
        count, ratio = certify_scalar(m)
        print(f"m={m} closed on {count} rational intervals, ratio >= {ratio}", flush=True)
