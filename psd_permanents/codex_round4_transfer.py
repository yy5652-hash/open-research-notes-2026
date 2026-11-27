"""One marked quadratic, eight remaining fine atoms. Exact tridiagonal tests."""
from fractions import Fraction as Q
from math import comb

T = Q(31, 20)
A = T*T-1


def slope(h):
    return A/(2*(A-1+h))


def certify(lo, hi):
    # h is the smaller squared singular value, and t=1+h*slope(h).
    t = 1+hi*slope(hi)
    for n in range(1, 9):
        for parity in (0, 1):
            prev = None
            for i in range(parity, n+1, 2):
                j = n-i
                if i == 0:
                    # Use pivot/h, so h=0 does not produce interval division by zero.
                    gain = sum(comb(n, k)*hi**(k-1)*slope(lo)**k for k in range(1,n+1))
                    pivot = 2*n+Q(n*(n-1),2)-gain
                else:
                    pivot = (1+(1-hi)*(2*i+Q(i*(i-1),2))
                             + lo*(2*j+Q(j*(j-1),2))-T**i*t**j)
                if prev is not None:
                    squared = (1-lo)*i*(i-1)*(j+1)*(j+2)/4
                    # Previous even pivot i=0 was divided by h.
                    if i != 2:
                        squared *= hi
                    pivot -= squared/prev
                if pivot <= 0:
                    return False
                prev = pivot
    return True


def run():
    assert 1 < T and A > 1
    stack = [(Q(0), Q(1,10), 0)]
    count = depth = 0
    while stack:
        lo,hi,k = stack.pop()
        if certify(lo, hi):
            count += 1
            depth = max(depth,k)
            continue
        assert k < 20, (lo,hi)
        mid = (lo+hi)/2
        stack.extend([(lo,mid,k+1),(mid,hi,k+1)])
    print('marked-packet interval 0 <= h <= 1/10:',count,'leaves, depth',depth)


if __name__ == '__main__':
    run()
