"""Exact quartic-completion certificate at the low-ratio cyclic binary frames."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod
from codex_round3_two_free import EXP, PAIRS, positive

SIX = (6,0,0,0)
THREE = (3,3,0,0)
SIX_Y = (0,6,0,0)
# Terms are (exponent, power of h, scalar).
FINE = [(THREE,0,1),(THREE,2,-3),(SIX,3,1),(SIX_Y,3,1)]
XX,XY,YY = (PAIRS.index(v) for v in ((0,0),(0,1),(1,1)))
def profile(modes):
    return tuple(modes.count(i) for i in range(10))
COARSE = [(profile([XY]*3),0,1),(profile([XX,XY,YY]),2,-3),
          (profile([XX]*3),3,1),(profile([YY]*3),3,1)]


@lru_cache(None)
def norm(exponent):
    value=prod(map(factorial,exponent))
    if len(exponent)==10:
        value*=2**sum(n for (i,j),n in zip(PAIRS,exponent) if i==j)
    return value


def shifted(terms,delta):
    return [(tuple(x+y for x,y in zip(exp,delta)),d,v) for exp,d,v in terms]


def inner(left,right):
    result=[0]*7
    for alpha,i,x in left:
        for beta,j,y in right:
            if alpha==beta:
                result[i+j]+=x*y*norm(alpha)
    return result


def check_blocks():
    # The direct Gram polynomial at two test parameters agrees with the listed
    # cubic products. Compute their coefficients independently in Z[omega],
    # with omega^2 = -1-omega, using the three linearized packets.
    for den in (2,3,5):
        powers=[(1,0),(0,1),(-1,-1)]
        poly={(): (1,0)}
        for j in range(3):
            out={}
            packet=[(XX,powers[-j%3]),(XY,(den,0)),(YY,powers[j%3])]
            for word,(a,b) in poly.items():
                for mode,(c,d) in packet:
                    ix=tuple(sorted((*word,mode)))
                    x,y=out.get(ix,(0,0))
                    out[ix]=(x+a*c-b*d,y+a*d+b*c-b*d)
            poly=out
        counts={profile(word):v for word,v in poly.items() if v!=(0,0)}
        assert counts=={exp:(den**(3-k)*coef,0) for exp,k,coef in COARSE}
        actual={}
        for word,(a,b) in poly.items():
            exp=tuple(sum(EXP[i][j] for i in word) for j in range(4))
            actual[exp]=actual.get(exp,0)+a
            assert not b
        fine={}
        for exp,k,coef in FINE:
            fine[exp]=fine.get(exp,0)+den**(3-k)*coef
        assert {e:v for e,v in actual.items() if v}==fine
        assert sum(v*v*norm(e) for e,v in fine.items())==sum(v*den**(6-k) for k,v in enumerate(FN))
        assert sum(v*v*norm(e) for e,(v,_) in counts.items())==sum(v*den**(6-k) for k,v in enumerate(CN))


def matrices(ratio, weights=(100,100,100,100,100)):
    fine={}
    coarse={}
    for a,b in product(range(10),repeat=2):
        fine[a,b]=shifted(FINE,tuple(x+y for x,y in zip(EXP[a],EXP[b])))
        coarse[a,b]=shifted(COARSE,profile((a,b)))
    groups=defaultdict(list)
    for a,b in product(range(10),repeat=2):
        v=tuple(x-y for x,y in zip(EXP[a],EXP[b]))
        groups[v[2],v[3],v[0]%3].append((a,b))
    blocks=[]
    for ids in groups.values():
        block=[]
        for a,b in ids:
            row=[]
            for c,d in ids:
                f=inner(fine[a,d],fine[c,b])
                g=inner(coarse[a,d],coarse[c,b])
                degree = sum(EXP[a][2:])+sum(EXP[d][2:])
                row.append(tuple(weights[degree]*ratio.denominator*x-100*ratio.numerator*y for x,y in zip(f,g)))
            block.append(row)
        blocks.append(block)
    return blocks


def coefficients(lo,hi,n):
    # Polarize h^k over n slots; i slots have value hi and n-i have value lo.
    from math import lcm
    for i in range(n+1):
        row=[sum(Q(comb(i,j)*comb(n-i,k-j),comb(n,k))*hi**j*lo**(k-j)
                 for j in range(max(0,k+i-n),min(i,k)+1)) for k in range(n+1)]
        den=lcm(*(v.denominator for v in row))
        yield [int(den*v) for v in row]


def semidefinite(m):
    # Fraction-free Schur complements, dropping a zero pivot only if its row is zero.
    assert all(m[i][j]==m[j][i] for i in range(len(m)) for j in range(i))
    data=[row[:] for row in m]
    previous=1
    for k,row in enumerate(data):
        pivot=row[k]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(row[k+1:]):
                return False
            continue
        for i in range(k+1,len(data)):
            for j in range(k+1,len(data)):
                data[i][j],rem=divmod(pivot*data[i][j]-data[i][k]*row[j],previous)
                assert rem==0
        previous=pivot
    return True


def multiply(p,q):
    result=[0]*(len(p)+len(q)-1)
    for i,v in enumerate(p):
        for j,w in enumerate(q):
            result[i+j]+=v*w
    return result


# The full fine and outer norms for the first three packets alone.
FN=(36,0,-216,0,324,0,1440)
CN=(6,0,0,0,36,0,96)
KEEP=(62,50,61,69,100)


def variable_blocks():
    fine=matrices(Q(0),KEEP)
    negative_coarse=matrices(Q(1),(0,)*5)
    return [[[[x+y for x,y in zip(multiply(f,CN),multiply(g,FN))]
               for f,g in zip(r,s)] for r,s in zip(b,c)]
            for b,c in zip(fine,negative_coarse)]


def cover(blocks,interval,strict):
    todo=[(*interval,0)]
    leaves=0
    while todo:
        lo,hi,depth=todo.pop()
        ok=True
        for weight in coefficients(lo,hi,len(blocks[0][0][0])-1):
            for block in blocks:
                mat=[[sum(x*y for x,y in zip(entry,weight)) for entry in row] for row in block]
                if not (positive if strict else semidefinite)(mat):
                    ok=False
                    break
            if not ok:
                break
        if ok:
            leaves+=1
        elif depth<16:
            mid=(lo+hi)/2
            todo.extend(((lo,mid,depth+1),(mid,hi,depth+1)))
        else:
            raise AssertionError((lo,hi))
    return leaves


def sharpness():
    # Coefficients in Q[sqrt(3)], represented by pairs of rationals.
    def mul(x,y):
        a,b=x; c,d=y
        return a*c+3*b*d,a*d+b*c
    def add(x,y):
        return x[0]+y[0],x[1]+y[1]
    root=(Q(-1,4),Q(1,4))
    target=(9,-4)
    sq=[mul(root,root),mul((-2,0),root),(1,0)]
    linear=[(288,240),(576,384)]
    rhs=[(0,0)]*4
    for i,x in enumerate(sq):
        for j,y in enumerate(linear):
            rhs[i+j]=add(rhs[i+j],mul(x,y))
    assert rhs==[add((f,0),mul((-g,0),target)) for f,g in zip(FN[::2],CN[::2])]
    # The two possible deletion ratios are <5 at the minimizer. The two-plane
    # two-packet ratio is <5 on the entire range, coefficient by coefficient.
    assert all(f < 5*g for f,g in zip((4,4,52),(2,4,20)))
    assert (9-5)**2<16*3 and (9-2)**2>16*3


def run():
    sharpness()
    check_blocks()
    n=cover(variable_blocks(),(Q(0),Q(1,2)),False)
    assert n==1
    print('all 13 Bernstein coefficients positive semidefinite on [0,1/2];',
          'sharp ratio 9-4*sqrt(3) verified')


if __name__=='__main__':
    run()
