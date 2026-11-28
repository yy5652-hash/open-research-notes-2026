"""Exact rational certificate for entropy on the fixed-tensor CHSH maximum."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod


def partial(z, n):
    """Positive partial sum for phi(sqrt(z))."""
    power = z
    total = Q(0)
    for j in range(1, n + 1):
        total += power / (2*j*(2*j-1))
        power *= z
    return total


def enclosure(z, n):
    lower = partial(z, n)
    return lower, lower + z**(n+1) / ((2*n+2)*(2*n+1)*(1-z))


def print_interval(name, lower, upper):
    scale = 10**50
    left = int(lower*scale)
    assert Q(left, scale) <= lower <= upper < Q(left+1, scale)
    print(name, f"[{left//scale}.{left%scale:050d}, left + 1e-50]")


def cap_cells(a, b, radius):
    c = a*b/radius
    return c+a-b, radius-c, c-a+b


def entropy_certificate():
    klo, khi = enclosure(Q(121,128), 2400)
    mlo, mhi = enclosure(Q(121,256), 2400)
    lower, upper = (2*klo-mhi)*Q(8,3), (2*khi-mlo)*Q(8,3)
    print_interval("Trial secant in R units", lower, upper)
    assert upper < Q(131,50)
    a, b, r = Q(24,25), Q(18,25), Q(6,5)
    hi, mid, lo = cap_cells(a, b, r)
    terms = [(1,a),(1,b),(-Q(1,4),hi),(-Q(1,2),mid),(-Q(1,4),lo)]
    low = high = 0
    for weight, x in terms:
        l, h = enclosure(x*x, 1600)
        low += weight*(l if weight > 0 else h)
        high += weight*(h if weight > 0 else l)
    print_interval("Least entropy on the example cap", low, high)


def trig(r):
    return (1-r*r)/(1+r*r), 2*r/(1+r*r)


def mesh(x, up):
    scale = 2**22
    n = x.numerator * scale
    return Q(-((-n)//x.denominator) if up else n//x.denominator, scale)


def trunc(x):
    return partial(x*x, 12)


def middle_cover():
    stack = [(Q(23,20), Q(129,100), Q(0), Q(5,12), 0)]
    leaves = outside = depth = 0
    while stack:
        l, h, i, j, d = stack.pop()
        # b and c are normalized singular values (decreasing, increasing).
        b1, c0 = trig(i)
        b0, c1 = trig(j)
        a0, a1 = mesh(l*b0, False), mesh(h*b1, True)
        t0, t1 = mesh(l*c0, False), mesh(h*c1, True)
        if a0 > 1 or b1 < c0:
            outside += 1
            continue
        # Degree-24 truncation is a lower bound on the whole cost:
        # every omitted order has nonnegative spectral-minus-cell coefficient.
        z0, z1 = mesh(l*b0*c0, False), mesh(h*b1*c1, True)
        diff_lo, diff_hi = max(0, a0-t1), a1-t0
        upper_hi = min(1, z1+diff_hi)
        upper_mid = min(1, h-z0)
        upper_lo = min(1, max(abs(z0-diff_hi), abs(z1-diff_lo)))
        bound = trunc(a0)+trunc(t0)-(trunc(upper_hi)+2*trunc(upper_mid)+trunc(upper_lo))/4
        if bound > Q(131,50)*(h-1) + Q(1,40):
            leaves += 1
            depth = max(depth,d)
            continue
        assert d < 28, (l,h,i,j)
        if h-l >= j-i:
            m = (l+h)/2
            stack.extend([(l,m,i,j,d+1),(m,h,i,j,d+1)])
        else:
            m = (i+j)/2
            stack.extend([(l,h,i,m,d+1),(l,h,m,j,d+1)])
    print("Middle cover accepted, outside, maximum accepted depth:", leaves, outside, depth)


def polynomial_controls():
    count = 0
    for u,v in product([Q(i,7) for i in range(-6,7)], repeat=2):
        d2 = u*u+v*v-u*u*v*v
        ys = [r*u+s*v-r*s*u*v for r,s in product((-1,1),repeat=2)]
        for z in (Q(-3),Q(-2,7),Q(1),Q(5,3),Q(3)):
            assert prod(z-y for y in ys) == (z*z-d2)**2-4*(u*v*(z-1))**2
            count += 1
    print("Exact polynomial controls:", count)


def born_controls():
    # Build physical axes directly at selected points of the cap orbit.
    # This uses Born and Bell probabilities, independently of the quartic.
    with localcontext() as ctx:
        ctx.prec = 85
        one = Decimal(1)
        two = Decimal(2)
        a, b = Decimal(".96"), Decimal(".72")
        rad = (a*a+b*b).sqrt()
        w = rad/(a+b)
        entropy = lambda ps: -sum(p*p.ln() for p in ps if p)
        spectrum = [(one+r*a)*(one+s*b)/4 for r,s in product((-1,1), repeat=2)]
        lower = Decimal(".66748123997144550555933946022406659092955341922373")
        for j in range(22):
            cos2 = w if j == 21 else Decimal(j-10)/10
            co, si = ((one+cos2)/2).sqrt(), ((one-cos2)/2).sqrt()
            e, f = (co,si), (si,-co)
            te, tf = (a*co,b*si), (a*si,-b*co)
            A = sum(x*x for x in te).sqrt()
            B = sum(x*x for x in tf).sqrt()
            alice = [tuple(x/A for x in te),tuple(x/B for x in tf)]
            bob = [tuple((A*x+t*B*y)/rad for x,y in zip(e,f)) for t in (1,-1)]
            cells = [a*x[0]*y[0]+b*x[1]*y[1] for x,y in product(alice,bob)]
            assert abs(sum(cells)-2*cells[-1]-2*rad) < Decimal("1e-80")
            outputs = [entropy([(one+r*s*c)/4 for r,s in product((-1,1),repeat=2)])
                       for c in cells]
            value = sum(outputs)/4-entropy(spectrum)
            if j == 21:
                assert lower < value < lower+Decimal("1e-50")
            else:
                assert value > lower+Decimal("1e-50")
    print("Direct Born/spectrum numerical controls:", 22)


def referee_example():
    x, y = Q(53751,94450), Q(5712,9445)
    k2 = (x+y)**2/2
    assert x*x+y*y > Q(689,1000) and Q(1,2) < k2 < Q(17,20)**2
    total_lo = total_hi = 0
    for w,z in [(1,Q(41,50)**2),(1,Q(21,25)**2),(-Q(1,2),x*x),
                (-Q(1,2),y*y),(-2,k2),(1,k2/2)]:
        l,h = enclosure(z,96)
        total_lo += w*(l if w > 0 else h)
        total_hi += w*(h if w > 0 else l)
    assert -Q(3,100000) < total_lo <= total_hi < -Q(1,100000)


def endpoints():
    # Lower interval, using product >= sqrt(R^2-1).
    R = Q(23,20)
    assert Q(9,16)*(R+1) > Q(131,50)**2*(R-1)
    # Continuity estimate for the off-cap tube.
    assert 4*R**2 < (Q(51,10)-1)**2*(R**2-1)
    assert Q(51,10)**2*Q(2,10**6)/4 < Q(37,10000)**2
    assert sum(Q(17,3)**j/factorial(j) for j in range(15)) > Q(10000,37)
    assert Q(37,10000)*(1+Q(17,3)) < Q(1,40)
    # High interval. atan h(k)/k is evaluated via its positive series.
    k = Q(91,100)
    d = 1/k**2-1
    assert d < Q(21,100)
    assert 1-d*d > (Q(100,51)-1)**2
    assert 2**2*Q(51,100) < Q(143,100)**2
    assert (k+Q(143,100)*(1/k-k))**2 < 2*Q(84,100)**2
    assert 1+2*Q(51,100)**2*d*d < Q(103,100)
    z = k*k
    n = 100
    atanh_ratio = sum(z**j/(2*j+1) for j in range(n)) + z**n/((2*n+1)*(1-z))
    assert 1/(1-z)-atanh_ratio > Q(103,100)/(1-Q(84,100)**2)
    assert Q(129,100)**2 > 2*k*k


if __name__ == "__main__":
    endpoints()
    born_controls()
    referee_example()
    polynomial_controls()
    middle_cover()
    entropy_certificate()
