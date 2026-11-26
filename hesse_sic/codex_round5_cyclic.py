"""Rational certification of the four-label seeds for cyclic qutrit measurements."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from codex_round3_protocol import Mat, Q, I, trace

# Weight / 1000, third label, real-imag coordinates of two proposed basis rays.
ROWS = {
    5: ((220,2,(4732,1229,7040,231,5046,-1011),(7225,0,-273,-841,-5548,4031)),
        (352,3,(5789,1714,5038,-54,5753,-2250),(5789,-1714,1506,4808,-5977,1562)),
        (428,3,(5797,1969,5004,0,5797,-1969),(5797,-1969,1546,4759,-5847,1815))),
    6: ((353,2,(4817,3076,6247,-1765,4925,-970),(5889,0,1982,3433,-7043,0)),
        (443,3,(6700,342,3887,0,6306,-342),(3265,0,4636,4578,-6452,-2295)),
        (204,3,(6591,465,4412,0,6055,-465),(3011,0,4264,4699,-6591,-2687))),
}


def rank_one(v):
    u = Mat([[v[i], v[i+1]] if i%2==0 else [v[i], -v[i-1]] for i in range(6)])
    # The second column represents -i times the complex vector.
    outer = u*u.transpose()
    return outer/trace(outer)


def root_approx(n):
    unit = 10**12
    if n == 5:
        c, s = F(309016994374,unit), F(951056516295,unit)
        polynomial = lambda x: 4*x*x+2*x-1
        assert polynomial(c) < 0 < polynomial(c+F(1,unit))
    else:
        c, s = F(1,2), F(866025403784,unit)
    eps = F(1,unit)
    assert 1-c*c < (s+2*eps)**2
    # Both coordinate errors < 2eps, with n=6 exact cosine.
    assert (s-2*eps)**2 < 1-(c+(eps if n==5 else 0))**2
    powers = [(F(1),F(0))]
    for _ in range(n-1):
        x,y = powers[-1]
        powers.append((x*c-y*s,x*s+y*c))
    # Telescoping, |w|<=1+3eps, power at most 5.
    assert 5*3*eps*(1+3*eps)**4 < F(1,10**10)
    return powers


def check(n):
    orbits = {min(tuple(sorted((a*x+b)%n for x in k))
                  for a in range(n) if gcd(a,n)==1 for b in range(n))
              for k in combinations(range(n),3)}
    assert orbits == ({(0,1,2)} if n==5 else {(0,1,2),(0,1,3),(0,2,4)})
    k = (0,1,2) if n==5 else (0,1,3)
    powers = root_approx(n)
    seed = [Mat(6,6) for _ in range(4)]
    for mass,j,u,v in ROWS[n]:
        a = rank_one(u)
        b = (I-a)*rank_one(v)*(I-a)
        b = b/trace(b)
        c = I-a-b
        for label,p in zip((0,1,j),(a,b,c)):
            assert p*p == p and p.transpose()==p and trace(p)==1
            seed[label] += Q(mass,1000)*p
    assert sum(seed,Mat(6,6)) == I and all(trace(p)>0 for p in seed)
    t = F(86 if n==5 else 82,100)
    # Reflection of labels and complex conjugation give the real part.
    intervals = []
    for i,h in combinations(range(3),2):
        moment = F(0)
        for j,p in enumerate(seed):
            z = powers[(j*(k[h]-k[i]))%n]
            re,im = p[2*i,2*h],p[2*i+1,2*h]
            moment += z[0]*F(int(re.p),int(re.q))-z[1]*F(int(im.p),int(im.q))
        err = F(4,10**10)  # Four effects of norm <= 1.
        assert moment-err > t
        intervals.append((t/(moment+err),t/(moment-err)))
    # Real diagonal sign dephasing. Strict barycentric coordinates throughout.
    for signs in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)):
        assert 1+sum(s*interval[0 if s==1 else 1] for s,interval in zip(signs,intervals)) > 0
    print('EXACT four-label cyclic kernel',n,'visibility',t)


if __name__ == '__main__':
    for size in (5,6):
        check(size)
