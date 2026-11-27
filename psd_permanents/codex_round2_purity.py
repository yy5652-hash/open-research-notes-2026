"""Dimension-independent spectral cover for five quadratic packets."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, prod

from codex_rank3_certificate import envelope, exp_bounds_nonnegative
from codex_round2_spectral import BASE, CUBIC, LINEAR, sqrt_upper


@lru_cache(maxsize=None)
def harmonic(n):
    return sum((Q(1,j) for j in range(1,n+1)), Q(0))


@lru_cache(maxsize=None)
def lower(dim, r, mass):
    bounds = []
    for k in (2, 3, 4, 5, 6, 8, 10):
        penalty = ((10-k)*harmonic(dim+k-1) + k*harmonic(r+k-1)
                   - 10*mass*(harmonic(r+k-1)-harmonic(r-1)))
        base = Q(factorial(dim+9)*factorial(r+k-1), factorial(dim+k-1)*factorial(r-1))
        assert penalty >= 0
        bounds.append(base/exp_bounds_nonnegative(penalty, 90)[1])
    return max(bounds)


def cover(threshold, dim=10, depth_limit=25):
    stack = [(Q(0), Q(1), Q(0), Q(1), 0)]
    nlow = npos = 0
    min_ratio = None
    while stack:
        a,b,c,d,depth = stack.pop()
        if a+c > 1 or c > b:
            continue
        # x=lambda1, y=lambda2; all other eigenvalues are at most y.
        rest = 1-a-c
        hi = min(b, b*b+d*d+min(d,rest)*rest)
        if hi < threshold:
            nlow += 1
            continue
        third = (1-a-c)/(dim-2)
        fine = max(lower(dim,1,a), lower(dim,2,a+c), lower(dim,3,a+c+third))
        outer = (2*envelope(5*hi))**5
        ratio = fine/outer
        if ratio > Q(10001,10000):
            npos += 1
            min_ratio = ratio if min_ratio is None else min(ratio, min_ratio)
            continue
        if depth == depth_limit:
            raise AssertionError(f"uncovered spectral box {a,b,c,d}")
        if b-a >= d-c:
            mid = (a+b)/2
            stack.extend(((a,mid,c,d,depth+1),(mid,b,c,d,depth+1)))
        else:
            mid = (c+d)/2
            stack.extend(((a,b,c,mid,depth+1),(a,b,mid,d,depth+1)))
    print(f"dimension {dim}, purity >= {threshold}, {nlow} below threshold, {npos} positive, "
          f"ratio >= {min_ratio*10**9//1}/1000000000")


def coordinate_audit():
    def partitions(total, cap):
        if not total:
            yield ()
        for n in range(min(cap,total), 0, -1):
            for suffix in partitions(total-n, n):
                yield (n,)+suffix

    counts = [0, 0]
    for shape in partitions(10,10):
        fine = prod(map(factorial, shape))
        for index, dim in enumerate((4,10)):
            if len(shape) > dim:
                continue
            counts[index] += 1
            for r in (1,2,3):
                assert lower(dim,r,Q(sum(shape[:r]),10)) <= fine
            if dim == 4:
                v = Q(sum(x*x for x in shape),100)-Q(1,4)
                lo = BASE*exp_bounds_nonnegative(v*(LINEAR-CUBIC*sqrt_upper(v)),20)[0]
                assert lo <= fine
    print(f'exact coordinate-frame tests in dimensions four and ten: {counts}')


if __name__ == '__main__':
    coordinate_audit()
    cover(Q(1,2), dim=10)
    cover(Q(9,20), dim=4)
