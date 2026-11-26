"""Exact independent real-frame enumeration for the phase-averaged Naimark erasure."""
from fractions import Fraction as F
from codex_round3_protocol import Mat, Q, eye


def check(n):
    unit = eye(n)
    h = Mat(n,n)
    for i in range(n):
        for j in range(i):
            h[i,j] = Q((i+3)*(j+1)%11+1,17)
            h[j,i] = -h[i,j]
    orth = (unit+h).solve(unit-h)
    assert orth*orth.transpose()==unit
    v = [Mat([[orth[r,i]] for r in range(3)]) for i in range(n)]
    e = [u*u.transpose() for u in v]
    out = [Mat(3,3) for _ in v]
    mass = Q(0)
    for row in range(3,n):
        g = [orth[row,i] for i in range(n)]
        for j in range(n):
            for c in (1,-1):
                prob = (1-c*g[j])/(2*(n-3))
                q = (1-c*g[j])**2
                assert prob>=0 and q>0
                total = Mat(3,3)
                for i in range(n):
                    if i==j:
                        continue
                    ray = v[i]+c*g[i]*v[j]/(1-c*g[j])
                    effect = ray*ray.transpose()
                    out[i] += prob*q*effect
                    total += effect
                assert total==eye(3)
                mass += prob*q
    assert mass==n+3
    for i,m in enumerate(out):
        w = sum(e[i][r,r] for r in range(3))
        assert m==(n+2)*e[i]+(1-w)*eye(3)/(n-3)
    print('EXACT normalized erasures',n,'to',n-1)


if __name__=='__main__':
    for n in (5,6):
        check(n)
    k = F(79,50)
    assert k*k*F(2,5)<1
    assert F(5,6)*(5+2*k)/(6+2*k)>F(371,500)
