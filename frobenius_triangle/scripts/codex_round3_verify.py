"""Independent raw-matrix checks at 100 digits; finite checks are not upper proofs."""
from mpmath import mp

mp.dps = 100
tol = mp.mpf('1e-85')


def symmod(t):
    u, s, v = mp.svd(t)
    return (u * mp.diag(s) * u.H + v.H * mp.diag(s) * v) / 2


def ratio_squared(first, second):
    return (mp.norm(symmod(first + second)) /
            mp.norm(symmod(first) + symmod(second)))**2


def verify_witnesses():
    # Rows written out independently, bypassing factor construction and diagonal formulas.
    a = mp.matrix([[0,mp.mpf(1)/2,0,mp.mpf(5)/6],
                   [0,0,4,0], [0,mp.mpf(3)/10,0,mp.mpf(1)/2],[0,0,0,0]])
    b = mp.matrix([[0,mp.mpf(1)/2,0,-mp.mpf(5)/6],
                   [0,0,0,0], [0,-mp.mpf(3)/10,0,mp.mpf(1)/2],[0,0,0,0]])
    r2 = ratio_squared(a, b)
    assert abs(r2-mp.mpf(2925)/2693) < tol
    print('4x4 norm ratio', mp.nstr(mp.sqrt(r2), 70))

    for shape in (4, 6):
        if shape == 4:
            h = mp.findroot(lambda x: x**4-x**3-x*x+x-2, (1.6,1.8))
            v = h/(h**4-1)
            weights, scales = [v,1,v], [h,1,1/h]
            expected = (h*h+(h**4+h-1)**2)/(h**4+h**8)
        else:
            weights = [mp.mpf(1)/100,mp.mpf(1)/4,1,mp.mpf(1)/4,mp.mpf(1)/100]
            scales = [mp.mpf(7)/2,mp.mpf(5)/3,1,mp.mpf(3)/5,mp.mpf(2)/7]
            expected = mp.mpf(28756728)/26455153
        e = mp.eye(shape)
        first, second = mp.zeros(shape), mp.zeros(shape)
        mid = (shape-2)//2
        first[mid,mid+1] = weights[mid]
        for i in range(mid):
            j = shape-2-i
            for sign in (1, -1):
                x = mp.sqrt(weights[i]*scales[i])*e[:,i] + sign*mp.sqrt(weights[j]*scales[j])*e[:,j]
                y = mp.sqrt(weights[i]/scales[i])*e[:,i+1] + sign*mp.sqrt(weights[j]/scales[j])*e[:,j+1]
                if sign == 1:
                    first += x*y.H/2
                else:
                    second += x*y.H/2
        result = ratio_squared(first, second)
        assert abs(result-expected)<tol
        print(f'{shape}-vertex path norm ratio',mp.nstr(mp.sqrt(result), 65))


def verify_dual_slope():
    j = mp.matrix([[0,1,0],[0,0,1],[0,0,0]])
    d = mp.diag([1/mp.sqrt(2), mp.power(2,-mp.mpf(1)/4),1/mp.sqrt(2)])
    h = mp.zeros(3)
    h[2,0] = mp.exp(mp.j/3)
    trace_norm = lambda a: sum(mp.svd(a, compute_uv=False))
    s = mp.mpf('1e-35')
    slope = (trace_norm(d*(j+s*h)*d)-trace_norm(d*j*d))/s
    assert abs(slope-mp.mpf('.5')) < mp.mpf('1e-62')
    assert abs(mp.norm(symmod(j+s*h))**2-mp.norm(symmod(j))**2-s-s*s/2)<tol
    print('rank-two transverse slope',mp.nstr(slope,50))


if __name__ == '__main__':
    verify_witnesses()
    verify_dual_slope()
