"""Exact two-free-packet test and independent Gaussian polynomial norm check."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import factorial, prod
from codex_round2_grams import IM, MOD, coarse, gram, largest_deletion_ratio, permanent, values

# Rounded coordinate-descent endpoint, encoded as Gaussian-integer atom rows.
POINT = [
 [(940,15),(-94,-66),(-277,-78),(-109,-85)], [(932,-15),(-95,-93),(251,-179),(-122,-64)],
 [(135,-4),(772,605),(41,-63),(61,106)], [(136,4),(779,606),(5,-31),(14,78)],
 [(429,90),(-77,-20),(-588,-674),(-14,-45)], [(409,-93),(-91,-50),(255,-864),(-44,7)],
 [(-147,-5),(138,26),(-23,-33),(-848,-488)], [(129,-5),(-86,1),(-3,50),(854,494)],
 [(-620,82),(26,25),(190,-746),(100,66)], [(-607,-83),(9,75),(-438,-643),(99,66)]]
PAIRS = list(combinations_with_replacement(range(4),2))


def product_norm(factors,mode_weights):
    # Complex integer coefficients, no modular arithmetic or permanent algorithm.
    coeff = {(): (1,0)}
    for factor in factors:
        result = {}
        for word,(a,b) in coeff.items():
            for j,(c,d) in enumerate(factor):
                ix = tuple(sorted((*word,j)))
                x,y = result.get(ix,(0,0))
                result[ix] = x+a*c-b*d,y+a*d+b*c
        coeff = result
    return sum((a*a+b*b)*prod(factorial(word.count(j))*mode_weights[j]**word.count(j)
                              for j in set(word)) for word,(a,b) in coeff.items())


def packet_coeff(u,v):
    result = []
    for a,b in PAIRS:
        x=y=0
        for i,j in ([(a,b)] if a==b else [(a,b),(b,a)]):
            r,s=u[i]; t,w=v[j]
            x+=r*t-s*w
            y+=r*w+s*t
        result.append((x,y))
    return result


def positive_lower(m):
    # Integer lower Schur complements. Rounding and subtracting n*I
    # loses at most n in operator norm by the row-sum bound.
    n = len(m)
    m=[row[:] for row in m]
    for k in range(n):
        pivot=m[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                value=m[i][j]-(m[i][k]*m[j][k]//pivot)
                if i==j:
                    value-=n-k
                m[i][j]=m[j][i]=value
    return True


def two_free(core,ratio):
    """For six given atoms certify per A > ratio * per P for any last two quadratics."""
    assert len(core)==6
    units = [[(int(i==j),0) for j in range(4)] for i in range(4)]
    atom = gram(core+units)
    # Every mixed fine or coarse Gram entry has modulus below this Cauchy bound.
    bound = factorial(10)*prod(atom[j][j] for j in range(6))
    assert 2*(ratio.denominator+ratio.numerator)*bound < MOD
    packet_ids=[(0,1),(2,3),(4,5)]+[(a+6,b+6) for a,b in PAIRS]
    inner=[[(atom[a][c]*atom[b][d]+atom[a][d]*atom[b][c])%MOD for c,d in packet_ids]
           for a,b in packet_ids]

    @lru_cache(None)
    def fine(x,y):
        left=(*range(6),*(j+6 for j in x));right=(*range(6),*(j+6 for j in y))
        return permanent([[atom[i][j] for j in right] for i in left])

    @lru_cache(None)
    def outer(x,y):
        left=(0,1,2,x[0]+3,x[1]+3);right=(0,1,2,y[0]+3,y[1]+3)
        return permanent([[inner[i][j] for j in right] for i in left])

    quart = [[tuple(sorted(a+b)) for b in PAIRS] for a in PAIRS]
    idx = [(a,b) for a in range(10) for b in range(10)]
    h=[[(ratio.denominator*fine(quart[a][d],quart[c][b]) -
         ratio.numerator*outer(tuple(sorted((a,d))),tuple(sorted((c,b)))))%MOD
        for c,d in idx] for a,b in idx]
    def centered(x):
        return (x+MOD//2)%MOD-MOD//2
    inv2=(MOD+1)//2
    inv2i=(-IM*inv2)%MOD
    real=[[centered((x+h[j][i])*inv2) for j,x in enumerate(row)] for i,row in enumerate(h)]
    imag=[[centered((x-h[j][i])*inv2i) for j,x in enumerate(row)] for i,row in enumerate(h)]
    matrix=[r+[-x for x in s] for r,s in zip(real,imag)] + [s+r for s,r in zip(imag,real)]
    return positive_lower(matrix)


def check_point():
    a=gram(POINT); p=coarse(a)
    fine,outer=values(a)
    packets=[packet_coeff(u,v) for u,v in zip(POINT[::2],POINT[1::2])]
    assert fine==product_norm(POINT,[1]*4)
    assert outer==product_norm(packets,[1+int(i==j) for i,j in PAIRS])
    mass=sum(Q(a[i][j]*a[j][i]%MOD,a[i][i]*a[j][j]) for i in range(10) for j in range(10))
    deletion=largest_deletion_ratio(a)
    cos2=[Q(a[i][i+1]*a[i+1][i]%MOD,a[i][i]*a[i+1][i+1]) for i in range(0,10,2)]
    mu2=max(Q(p[i][j]*p[j][i]%MOD,p[i][i]*p[j][j]) for j in range(5) for i in range(j))
    assert 26<mass<27 and deletion<5 and max(cos2)>Q(1,9)
    assert min(cos2)<Q(2499,2501)**2 and mu2>Q(19,100)**2
    det=sum((-1)**sum(q[i]>q[j] for i in range(4) for j in range(i+1,4))
            *prod(a[i][4+q[i]] for i in range(4)) for q in permutations(range(4)))
    assert det % MOD  # disjoint two-packet unions, hence rank 4 even after block-diagonal subtraction
    print('two exact norm implementations:',fine,outer)
    print('mass',float(mass),'max deletion',float(deletion),'mu^2',float(mu2),'ratio',float(Q(fine,outer)))


if __name__=='__main__':
    check_point()
    core=[v for i,v in enumerate(POINT) if i//2 in (0,1,2)]
    assert two_free(core,Q(11,10))
    print('first three dense packets: strict ratio 11/10 for all two-packet completions')
