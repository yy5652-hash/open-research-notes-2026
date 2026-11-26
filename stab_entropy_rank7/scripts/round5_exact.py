"""Exact round-5 checks. Run with the project Python and -B."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from random import Random


def mat_elements(left, right):
    """<left|i^popcount(x&z) X^x Z^z|right>, as Gaussian integer pairs."""
    d = len(left)
    for x, z in product(range(d), repeat=2):
        real = imag = 0
        for j, (c, e) in enumerate(right):
            a, b = left[j ^ x]
            sign = (-1) ** ((z & j).bit_count() % 2)
            real += sign * (a * c + b * e)
            imag += sign * (a * e - b * c)
        for _ in range((x & z).bit_count() % 4):
            real, imag = -imag, real
        yield real, imag


def normsqr(vector):
    return sum(a*a + b*b for a, b in vector)


def homogeneous(vector):
    values = list(mat_elements(vector, vector))
    assert all(b == 0 for _, b in values)
    return F(sum(a**4 for a, _ in values), len(vector))


def binary(t):
    return 1 - 4*t*(1-t)*(1-2*t)**2


def cb_rows(raw):
    """Keep separate the eight-site sums by the label at site zero."""
    d, norm = len(raw), sum(x*x for x in raw)
    rows = []
    for i in range(d):
        total = sum(prod(raw[i ^ a ^ b ^ c]
                         for a, b, c in product((0, j), (0, k), (0, l)))
                    for j, k, l in product(range(d), repeat=3))
        rows.append(F(total, norm**4))
    return rows


def two_qubit_fidelity(values, n):
    """Maximize all joint-outcome probabilities of independent commuting pairs."""
    best = 0
    for i in range(1, 16):
        x, z = divmod(i, 4)
        for j in range(i+1, 16):
            y, w = divmod(j, 4)
            phase = ((x & z).bit_count() + (y & w).bit_count()
                     - ((x ^ y) & (z ^ w)).bit_count() + 2*(z & y).bit_count()) % 4
            if phase % 2:
                continue
            uv = (1-phase)*values[i ^ j]
            for a, b in product((-1, 1), repeat=2):
                best = max(best, n+a*values[i]+b*values[j]+a*b*uv)
    return F(best, 4*n)


def test_binary():
    rng = Random(5701)
    high = 0
    for i in range(64):
        d = (2, 4, 8)[i % 3]
        v = [(rng.randint(-4, 4), rng.randint(-4, 4)) for _ in range(d)]
        if i % 2 == 0:
            v[0] = (20+i, 1)
        if d == 4 and i % 2 == 0:
            # Unnormalized H on the first bit, followed by a CNOT and S.
            w = [tuple(a+(-1)**(j//2)*b for a,b in zip(v[j % 2],v[2+j % 2]))
                 for j in range(4)]
            v = [w[0], w[1], (-w[3][1], w[3][0]), (-w[2][1], w[2][0])]
        n = normsqr(v)
        if not n:
            continue
        f, g = v[:d//2], v[d//2:]
        xf, yg = list(mat_elements(f, f)), list(mat_elements(g, g))
        zfg = list(mat_elements(f, g))
        c = F(sum(x*x*y*y for (x, _), (y, _) in zip(xf, yg)), len(f))
        k = F(sum((x*x+y*y)**2 for x,y in zfg), len(f))
        e = F(sum(x**4-6*x*x*y*y+y**4 for x,y in zfg), len(f))
        a, b, full = homogeneous(f), homogeneous(g), homogeneous(v)
        assert c == k and c*c <= a*b
        assert full == a+b+12*c+2*e and abs(e) <= c
        purity = full/n**4
        for j, (x, y) in enumerate(v):
            t = 1-F(x*x+y*y, n)
            if t <= F(1, 2):
                assert purity <= binary(t)
        if purity > F(3, 4):
            high += 1
            vals = [x for x, _ in mat_elements(v, v)]
            group = {j for j, x in enumerate(vals) if 2*x*x > n*n}
            assert len(group) == d and all(i^j in group for i in group for j in group)
            overlap = F(sum(abs(vals[i]) for i in group), d*n)
            assert overlap > F(1,2) and 2*(2*overlap-1)**2 > 1
            assert purity <= binary(1-overlap)
            if d == 4:
                assert overlap == two_qubit_fidelity(vals, n)
    # Saturation and the actual minority-branch scaling polynomial.
    for x in range(4, 22):
        v = [(x, 0), (1, 0)]
        t = F(1, x*x+1)
        assert homogeneous(v)/normsqr(v)**4 == binary(t)
    for u in (F(0), F(1, 10), F(1, 6), F(1, 4)):
        assert 1+14*u*u+u**4-F(3,4)*(1+u)**4 == (u*u-6*u+1)**2/4
    print("Pauli split, fixed-stabilizer bound, saturation: passed;", high,
          "of 64 fixtures above 3/4")


def test_transfer():
    # Rational square-root brackets for the dimension-independent test.
    assert F(15, 16)**4 > binary(F(1, 10))
    assert F(19, 20)**4 > binary(F(7, 100))
    # 2/sqrt(alpha)*(sqrt(.95)-sqrt(.90)), by rationalization.
    assert F(96, 100)**2 < F(19, 20) and F(94, 100)**2 < F(9, 10)
    assert F(1033, 1000)**2 > F(16, 15)
    assert 2*F(1033, 1000)*F(1, 20)/F(190, 100) < F(7, 100)
    p = F(7, 100)
    assert 4*(1-7*(1-F(15, 16)+p/2)) > 15*p

    raw = (100, 99, 98, 97, 96, 95, 94, 24)
    rows = cb_rows(raw)
    n = sum(x*x for x in raw)
    f = sum(rows)
    # A separate Pauli enumeration on the logical amplitudes checks the cube.
    assert f == homogeneous([(x, 0) for x in raw])/n**4
    eta, p = F(3, 25), F(3, 50)
    assert f > binary(eta) and 2*(1-f) > F(1, 4)
    alpha = F(n, 8*raw[0]**2)
    flat = F(sum(raw)**2, 8*n)
    assert 1-eta > 1/(2*alpha)
    # 2/sqrt(alpha)*(sqrt(flat)-sqrt(1-eta)) < p.
    assert F(1,1)/alpha < F(11, 10)**2
    assert flat < F(965, 1000)**2 and 1-eta > F(938, 1000)**2
    assert 2*F(11, 10)*F(27, 1000) < p
    slopes = []
    for row, x in zip(rows, raw):
        prob = F(x*x, n)
        u = min(1, p/prob)
        slopes.append(row/prob * sum((1-u)**j for j in range(4)))
    assert min(slopes) > F(3, 2) > 15*p
    print("All-cut certificate: CB =", f, "; slope min =", min(slopes))


def test_slice():
    # Independently filtered Walsh input, one arbitrary-polar fixture on 4|3.
    raw = (13, 12, 11, 5, 4, 3, 2, 1)
    u = [F(j, 200) for j in range(35, 43)]
    co = [(1-v*v)/(1+v*v) for v in u]
    si = [2*v/(1+v*v) for v in u]
    assert all(x*x+y*y == 1 for x,y in zip(co,si))
    upper = max(x*x for x in co)
    lower = min(x*x for x in co)
    bound = upper**4+(1-lower)**4+14*upper**2*(1-lower)**2
    assert len(set(co)) == 8 and bound < 1
    den = lcm(*(x.denominator for x in co+si))
    state = []
    for branch, weights in enumerate((co, si)):
        for i, j in product(range(8), repeat=2):
            # The second polar cyclically shifts the eight rows and applies i^i.
            k = (i-1) % 8 if branch else i
            sign = (-1)**((k & j).bit_count() % 2)
            a = int(den*weights[k])*raw[j]*sign
            phase = i % 4 if branch else 0
            state.append(((a,0),(0,a),(-a,0),(0,-a))[phase])
    assert normsqr(state) == 8*den**2*sum(x*x for x in raw)
    ratio = homogeneous(state)/normsqr(state)**4/sum(cb_rows(raw))
    assert ratio < bound
    print("Eight distinct slice eigenvalues: physical ratio < envelope < 1;",
          "envelope =", bound)
    # A sharp failure of a universal branch-norm-only comparison, at CB itself.
    first = homogeneous([(x,0) for x in raw[:4]])
    second = homogeneous([(x,0) for x in raw[4:]])
    total = homogeneous([(x,0) for x in raw])
    gap = total-first-second
    assert gap > 0 and 196*first*second > gap**2
    print("Branch-norm comparison fails at CB; squared excess =", 196*first*second-gap**2)


if __name__ == "__main__":
    test_binary()
    test_transfer()
    test_slice()
