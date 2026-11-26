"""Exact continuous certificate for the one-pole, trine-latitude flagged qubit family."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt

T = F(399,500)
S = 3*T/(2+T)
G = (1-T)/(2+T)
UNIT = 1<<72


def lower(x):
    assert x>=0
    return F(isqrt(x.numerator*UNIT**2//x.denominator),UNIT)


def options():
    out=[]
    for i in range(65):
        q=F(i,64)
        z=S-2*G*q
        v=min(lower(1-z*z),lower(1-S*S)+2*G*lower(1-q*q))
        out.append((q,v))
    return out


def verify():
    counts = Counter()
    opts=options()
    yterm=lower(3*(1-G*G))
    def visit(lo,hi,depth):
        rhs=S*(lower(1-lo*lo)+F(1,UNIT))
        for q,v in opts:
            if q and hi==1:
                continue
            zb=2*G*q*hi/(1-hi) if q else 0
            if zb>G:
                continue
            h=(lower(G*G-zb*zb)+yterm)/2
            if min(lo*v+(1-lo)*h,hi*v+(1-hi)*h)>rhs:
                counts['leaves']+=1
                counts['depth']=max(depth,counts['depth'])
                counts['length']+=hi-lo
                return
        assert depth<22,(lo,hi)
        mid=(lo+hi)/2
        visit(lo,mid,depth+1)
        visit(mid,hi,depth+1)
    visit(F(0),F(1),0)
    assert counts['length']==1
    print('EXACT flagged family',T,'closed intervals',counts['leaves'],'max depth',counts['depth'])


if __name__=='__main__':
    verify()
