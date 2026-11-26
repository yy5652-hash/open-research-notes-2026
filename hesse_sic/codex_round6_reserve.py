"""Exact pooling of the two orders of a repeated-label pair."""
from fractions import Fraction as F
from codex_round4_marginals import branch, mass_coeff, word_coeff
from codex_round3_protocol import I, Q, sample, trace
from codex_round5_repair import add, mul, bernstein

C = F(659,1000)
BASE = F(44,1000)
EXTRA = F(95,10000)
ROWS = [(5,67753,78237),(6,67411,62775),(7,67175,52334),
        (8,67003,44851),(9,66871,39189)]


def fractions(seq):
    return [F(int(v.p),int(v.q)) for v in seq]


def pair_polynomials():
    u,v,w=fractions(mass_coeff)
    d,e,f,g=fractions(word_coeff)
    return [u+v,2*v+w], [2*(2*d+f-e)/3,2*(f-g)/3]


def prove(poly, end, parts=128):
    return min(min(bernstein(poly,end*k/parts,end*(k+1)/parts)) for k in range(parts))>0


def verify():
    q,b=pair_polynomials()
    q0=add(q,[-BASE-EXTRA])
    assert prove(q0,F(1))
    assert prove(add(mul(q0,q0),mul([-1,1],mul(b,b))),F(1))
    for n,row,slope in ROWS:
        t=F(row,100000)
        m=F(slope,10**6)
        lam=1-C/t
        # a(p) = p^2/4 + 3*BASE*p*(1-p) + 3*EXTRA*p*(1-p-(n-1)*p/4).
        a=[0,3*(BASE+EXTRA),F(1,4)-3*BASE-3*EXTRA*(1+F(n-1,4))]
        den=add([1-C],[-v for v in a])
        assert prove(den,F(1,3)) and n<=9
        short=[0]+add(a,[-lam])
        low=add(short,[m/n,-m])
        assert prove(low,F(1,3)) and prove(add(mul(low,den),[3*C*v for v in short]),F(1,3))
        print('EXACT joint binary pool',n,t)


def replay():
    q,b=pair_polynomials()
    for n in (5,6,9):
        es=sample(n)
        rays=[e/trace(e) for e in es]
        for i,p in enumerate(rays):
            for r in rays[:i]:
                x=trace(r*p)
                mass,slots=branch((p,r,r))
                other,rev=branch((r,p,p))
                assert mass==other
                expected=Q(b[0].numerator,b[0].denominator)+Q(b[1].numerator,b[1].denominator)*x
                assert slots[0]+rev[1]+rev[2]==mass*I+expected*(p-r)
        print('EXACT reciprocal branch identities',n)


if __name__=='__main__':
    verify()
    replay()
