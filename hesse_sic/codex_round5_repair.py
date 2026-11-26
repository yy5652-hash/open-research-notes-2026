"""Exact one-variable dual certificates for label-dependent thinning and binary repair."""
from fractions import Fraction as F
from math import comb
from codex_round3_protocol import I, Mat, Q, sample, trace

C = F(659,1000)
# (number of pure labels, guaranteed visibility, slope of scalar lower support)
ROWS = ((5,675600,7558),(6,672460,6012),(7,670300,4979),
        (8,668740,4242),(9,667550,3692))


def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]


def mul(a,b):
    val = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            val[i+j] += x*y
    return val


def bernstein(poly, lo, hi):
    degree = len(poly)-1
    local = [sum(poly[j]*comb(j,i)*lo**(j-i)*(hi-lo)**i
                 for j in range(i,degree+1)) for i in range(degree+1)]
    return [sum(local[i]*F(comb(k,i),comb(degree,i)) for i in range(k+1))
            for k in range(degree+1)]


def certify(n,t,slope):
    lam = 1-C/t
    a = [0,F(132,1000),F(118,1000)]
    den = add([1-C],[-x for x in a])
    assert 1-C-sum(v*F(1,3)**i for i,v in enumerate(a))>0
    short = [0]+add(a,[-lam])
    # Both analytic pieces dominate the same affine lower support.
    low = add(short,[slope/n,-slope])
    polynomials = [low,add(mul(low,den),[3*C*v for v in short])]
    assert 0 < lam < 1-C
    lower = min(min(bernstein(poly,F(k,384),F(k+1,384)))
                for k in range(128) for poly in polynomials)
    assert lower>0,(n,lower)
    print('EXACT pure labels <=',n,'t',t,'minimum Bernstein control',float(lower))


def replay(frame,t):
    c = Q(659,1000)
    p = [trace(e)/3 for e in frame]
    lam = 1-c/t
    s = [w*(Q(132,1000)*w+Q(118,1000)*w*w) for w in p]
    b = [(1-c)*w-z for w,z in zip(p,s)]
    f = [min(Q(1),(1-c-lam)*w/bb) for w,bb in zip(p,b)]
    beta = [(1-c-lam)*w-keep*bb for w,keep,bb in zip(p,f,b)]
    remaining = sum(s)-lam
    out = []
    pool = Mat(6,6)
    for e,w,bb,keep in zip(frame,p,b,f):
        original = c*e+bb*I
        cost = 3*c*(1-keep)*w
        remaining -= cost
        success = c*(1-keep)*e
        out.append(keep*original+success)
        pool += (1-keep)*original+cost*I-success
    assert remaining>=0 and min(beta)>=0
    pool += remaining*I
    assert pool == sum(beta)*I
    for j,e in enumerate(frame):
        if sum(beta):
            out[j] += (beta[j]/sum(beta))*pool
        assert out[j]/(1-lam) == t*e+(1-t)*p[j]*I
    return sum(x<1 for x in f)


if __name__=='__main__':
    for n,vis,m in ROWS:
        certify(n,F(vis,10**6),F(m,10**5))
    for n,vis,_ in (ROWS[0],ROWS[1],ROWS[-1]):
        count = replay(sample(n),Q(vis,10**6))
        print('EXACT labelled repair',n,'labels;',count,'thinned')
    assert F(667550,10**6)>F(2,3)
