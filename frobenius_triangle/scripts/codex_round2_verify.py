"""Exact scalar certificates and independent high-precision matrix checks for round 2."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from mpmath import mp


mp.dps = 100
rng = Random(261126)
tol = mp.mpf("1e-85")


def certificate():
    lo, hi = Q(607, 1000), Q(608, 1000)
    quartic = lambda x: 2*x**4-x**3+2*x*x+2*x-2
    assert quartic(lo) < 0 < quartic(hi)
    upper = (hi**8-2*lo**7+3*hi**6-4*lo**4+4*hi**3+4)/(2*(lo**4+2))
    assert upper < Q(21, 20) and Q(21, 20)**2 < Q(9, 8)
    print("exact rational certificates passed")


def trace(a):
    return sum(a[i, i] for i in range(a.rows))


def sym(a):
    u, s, v = mp.svd(a)
    return (u*mp.diag(s)*u.H + v.H*mp.diag(s)*v)/2


def psd_norm(a, p):
    return sum(abs(e)**p for e in mp.eighe(a, eigvals_only=True))**(1/p)


def nuclear(a):
    return sum(mp.svd(a, compute_uv=False))


def close(x, y):
    assert abs(x-y) < tol*(1+abs(x)+abs(y)), (x, y)


def random_matrix(n):
    def entry():
        return mp.mpc(rng.randrange(-5, 6), rng.randrange(-5, 6))/7
    return mp.matrix([[entry() for _ in range(n)] for _ in range(n)])


def two_dimensional():
    for _ in range(12):
        a, b = random_matrix(2), random_matrix(2)
        T = a+b
        T /= nuclear(T)
        ev, v = mp.eighe(sym(T))
        v = v[:, ::-1]
        M = v.H*T*v
        gap = ev[1]-ev[0]
        u, w = mp.mpf(7)/5, mp.mpf(2)/3
        G = mp.diag([mp.sqrt(u), mp.sqrt(w)])
        close(nuclear(G*M*G)**2, gap*u*u+(1-gap)*u*w+abs(M[1, 1])**2*(u-w)**2)

    for p, r in ((mp.mpf("1.2"), mp.mpf(".21")), (mp.mpf(2), mp.mpf(".46")),
                 (mp.mpf("3.3"), mp.mpf(".47")), (mp.mpf(8), mp.mpf(".81"))):
        lo, hi = mp.mpf(1), 1/mp.sqrt(r)
        for _ in range(315):
            t = (lo+hi)/2
            d, e = 1/t+r*t, (1-r)*t
            if (r-t**-2)*d**(p-1)+(1-r)*e**(p-1) > 0:
                hi = t
            else:
                lo = t
        t = (lo+hi)/2
        d, e = 1/t+r*t, (1-r)*t
        a, b = mp.sqrt(r), mp.sqrt(1-r)
        T = mp.matrix([[2*a, b], [-b, 0]])
        g = mp.diag([d**((p-1)/2), e**((p-1)/2)])
        left, _, right = mp.svd(g*T*g)
        transport = g**-1*left*right*g
        assert mp.norm(transport.H*transport-mp.eye(2)) > mp.mpf(".001")
        total, D = mp.zeros(2), mp.zeros(2)
        for sign in (-1, 1):
            x = mp.matrix([1/mp.sqrt(t)+sign*mp.sqrt(t)*a, -sign*mp.sqrt(t)*b])/mp.sqrt(2)
            y = mp.matrix([mp.sqrt(t)*a+sign/mp.sqrt(t), mp.sqrt(t)*b])/mp.sqrt(2)
            close(mp.norm(transport*y-x), 0)
            total += x*y.H
            D += sym(x*y.H)
        close(mp.norm(T-total), 0)
        close(mp.norm(D-mp.diag([d, e])), 0)
        y = e/d
        curve = ((1+y-y**p)**p+y**p)**(1/p)*(1+y**p)**(mp.mpf("0.5")-1/p)/mp.sqrt(1+2*y-y**p)
        close(psd_norm(sym(T), p)/psd_norm(D, p), curve)
        close(2*r*y, (1-r)*(1-y**p))
    print("2D dual identity, finite-p stationary curve and rank-one transport passed")


def unrestricted():
    t = mp.sqrt(1+mp.sqrt(2))
    u = 1/(2*t)
    k = (t+1/t)/2
    close(k*k, 1+2*u*u)
    for j in range(18):
        As = [random_matrix(3) for _ in range(2+j % 2)]
        T = sum(As, mp.zeros(3))
        L, sv, V = mp.svd(T)
        U, A = L*V, V.H*mp.diag(sv)*V
        P, E = mp.zeros(3), mp.zeros(3)
        for a in As:
            l, s, vstar = mp.svd(a)
            P += l*mp.diag(s)*l.H
            E += vstar.H*mp.diag(s)*vstar
        C = U.H*P*U
        x = trace(P*E).real
        y = trace(C*U*E*U.H).real
        z = trace(A*U*A*U.H).real
        aa = trace(A*A).real
        assert aa <= trace(C*E).real+tol and z*z <= x*y+tol
        rotated = U*E*U.H-U.H*E*U
        close(trace(E*rotated).real, 0)
        assert mp.norm(rotated)**2 <= 2*mp.norm(E)**2+tol
        middle = trace(C*E).real+u*(y-x)
        assert aa+z-k*x <= middle+tol
        assert middle <= k*mp.norm(C)*mp.norm(E)+tol
        assert psd_norm(sym(T), mp.mpf(2)) <= mp.sqrt(k)*mp.norm((P+E)/2)+tol
    print("3D polar inequalities passed on 18 complex tuples")


def cyclic():
    L = mp.sqrt(3*mp.sqrt(2)/4)
    for _ in range(40):
        edges = [(i, j, mp.mpf(rng.randint(1, 75))) for i, j in combinations(range(3), 2)]
        s = [sum(a for i, j, a in edges if k in (i, j))/2 for k in range(3)]
        w = [1/mp.sqrt(3)]*3
        for _ in range(100):
            incident = [sum(a*mp.sqrt(w[i]*w[j]) for i, j, a in edges if k in (i, j))
                        for k in range(3)]
            w = [mp.sqrt(d/sum(incident)) for d in incident]
        B_test = sum(a*mp.sqrt(w[i]*w[j]) for i, j, a in edges)
        assert mp.norm(mp.matrix(s))/B_test <= L+tol

    alpha = mp.root(2, 8)
    beta = 1/alpha
    terms = []
    for sign in (1, -1):
        x = mp.matrix([alpha, sign*beta, 0])
        y = mp.matrix([0, beta, sign*alpha])
        terms.append(x*y.H/2)
    for eps in (0, mp.mpf(1)/100, mp.mpf("1e-55")):
        closing = mp.zeros(3)
        closing[2, 0] = eps
        a, b = terms[0]+closing, terms[1]
        ratio = mp.norm(sym(a+b))/mp.norm(sym(a)+sym(b))
        q = alpha**2
        close(ratio**2, ((1+eps)**2+2)/((q+eps)**2+2/q**2))
        if eps == 0:
            close(ratio, L)
        else:
            close(abs(mp.det(a+b)), eps)
            assert ratio < L
    print("3-cycle dual tests and SVD witness passed")
    print("3D lower", mp.nstr(L, 65))
    print("3D upper", mp.nstr(mp.root((1+mp.sqrt(2))/2, 4), 65))


if __name__ == "__main__":
    certificate()
    two_dimensional()
    unrestricted()
    cyclic()
