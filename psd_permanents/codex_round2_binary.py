"""Maximum binary permanents in order five for every row-degree multiset."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb

from codex_round2_spectral import (BASE, CUBIC, LINEAR, exp_bounds_nonnegative,
                                   poly, sqrt_upper, verify_polynomial)


def binary_maxima():
    table = {}
    # Sort the row degrees. Relabel columns to make the first row an initial
    # segment. Remaining masks are ordered only when their degrees agree.
    groups = [[x for x in range(1, 32) if x.bit_count() == d] for d in range(6)]
    masks = [x for group in groups for x in group]
    children = [[(j, m | (1 << j)) for j in range(5) if not m & (1 << j)]
                for m in range(32)]

    def visit(prefix, partial, start):
        if len(prefix) == 4:
            for k in range(start, len(masks)):
                row = masks[k]
                value = sum(count for m, count in partial.items() if row & (31^m))
                key = prefix + (row.bit_count(),)
                if value > table.get(key, 0):
                    table[key] = value
            return
        for k in range(start, len(masks)):
            row = masks[k]
            nxt = {}
            for m, count in partial.items():
                for j, extension in children[m]:
                    if row & (1 << j):
                        nxt[extension] = nxt.get(extension, 0) + count
            visit(prefix + (row.bit_count(),), nxt, k)

    for degree in range(1, 6):
        row = (1 << degree)-1
        visit((degree,), {1 << j: 1 for j in range(degree)}, masks.index(row))
    return table


def independent_maxima():
    """Enumerate columns, collect row degrees, and evaluate Ryser sign sums."""
    masks = sorted(range(1, 32), key=lambda x: (x.bit_count(), x))
    counts = {m: tuple((m & subset).bit_count() for subset in range(1, 32)) for m in masks}
    signs = [1 if s.bit_count() % 2 else -1 for s in range(1, 32)]
    table = {}
    for d in range(1, 6):
        first = (1 << d)-1
        for others in combinations_with_replacement(masks[masks.index(first):], 4):
            columns = (first,)+others
            degrees = tuple(sorted(sum((m>>j)&1 for m in columns) for j in range(5)))
            if not degrees[0]:
                continue
            terms = zip(signs, *(counts[m] for m in columns))
            value = sum(s*a*b*c*e*f for s,a,b,c,e,f in terms)
            table[degrees] = max(table.get(degrees, 0), value)
    return table


def check_angle(packet_bound, mesh, tail):
    """Cover ordered |P|/packet_bound row sums with closed dyadic boxes."""
    maxima = binary_maxima()
    assert len(maxima) == comb(9, 5) and maxima == independent_maxima()
    target = Q(1000001, 1000000)
    spread = packet_bound/2 - (1-5*tail)**2/4
    den = packet_bound.denominator
    num = packet_bound.numerator
    @lru_cache(maxsize=100000)
    def interp(rows):
        for i, entry in enumerate(rows):
            j, rem = divmod(entry, mesh)
            if rem:
                low = tuple(sorted(rows[:i]+(j*mesh,)+rows[i+1:]))
                high = tuple(sorted(rows[:i]+((j+1)*mesh,)+rows[i+1:]))
                result, remainder = divmod((mesh-rem)*interp(low) + rem*interp(high), mesh)
                assert not remainder
                return result
        return mesh**5 * maxima.get(tuple(x//mesh for x in rows), 0)

    @lru_cache(maxsize=None)
    def fine_scaled(index):
        v = Q(index, 10000)
        exponent = v*(LINEAR - CUBIC*sqrt_upper(v))
        return (BASE*(1-10*tail)*exp_bounds_nonnegative(exponent, 20)[0]
                * mesh**5 / (target*packet_bound**5) * 10**9)//1

    @lru_cache(maxsize=20000)
    def affine_data(center_sum, slope_eighths):
        z0 = max(Q(0), packet_bound*center_sum/(100*mesh) - Q(1,4) - tail**2)
        slope = (16 + z0*(160+600*z0))*slope_eighths/8
        assert slope_eighths == 8 or z0 == 0
        scale = BASE*(1-10*tail)*mesh**5*10**9/(target*packet_bound**5)
        a = scale*(poly(z0)-slope*(z0 + Q(1,4) + tail**2))
        b = scale*slope*packet_bound/(50*mesh)
        return a//1, b//1

    def affine_test(lo, hi):
        center_sum = sum(lo)+sum(hi)
        use_slopes = (8, 6, 4, 2) if packet_bound*center_sum <= 100*mesh*(Q(1,4)+tail**2) else (8,)
        corners = [(sum(c), interp(tuple(sorted(c))))
                   for c in product(*(set((l,h)) for l,h in zip(lo,hi)))]
        for slope in use_slopes:
            a,b = affine_data(center_sum, slope)
            if all(a+b*t > 10**9*u for t,u in corners):
                return True
        return False

    stack = []
    for initial in combinations_with_replacement(range(5), 5):
        stack.append((tuple(j*mesh for j in initial), tuple((j+1)*mesh for j in initial)))
    leaves, affine_leaves = 0, 0
    while stack:
        lo, hi = stack.pop()
        delta = max(Q(0), Q(num*lo[-1], 10*mesh*den)-Q(1,4))
        # The row bound uses the traceless parts of the compressed packet
        # and normalized frame operators, as derived in CODEX_ROUND2.md.
        v = max(Q(0), Q(num*sum(lo), 50*mesh*den)-tail**2-Q(1,4),
                delta**2/spread)
        if v > Q(3,4):
            continue
        lower = fine_scaled(v*10000//1)
        upper = interp(hi)
        if lower > 10**9*upper:
            leaves += 1
            continue
        if affine_test(lo, hi):
            affine_leaves += 1
            continue
        axis = max(range(5), key=lambda k: hi[k]-lo[k])
        if hi[axis]-lo[axis] <= 1:
            raise AssertionError(f"uncovered row box {lo}, {hi}")
        mid = (hi[axis]+lo[axis])//2
        left_hi = tuple(min(x, mid) if k <= axis else x for k, x in enumerate(hi))
        right_lo = tuple(max(x, mid) if k >= axis else x for k, x in enumerate(lo))
        stack.extend(((lo, left_hi), (right_lo, hi)))
    print(f'{len(maxima)} binary profiles verified by two enumerations')
    print(f'D={packet_bound}, tail<={tail}, mesh={mesh}, target={target}')
    print(f'{leaves} interval leaves, {affine_leaves} affine leaves')


if __name__ == '__main__':
    import signal
    signal.alarm(300)
    verify_polynomial()
    check_angle(Q(10, 9), 2048, Q(1, 10000))
