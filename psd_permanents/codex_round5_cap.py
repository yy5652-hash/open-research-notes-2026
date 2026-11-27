"""Exact two-angle certificate for the unrestricted-rank frame bound 3/2."""
from fractions import Fraction as Q
from math import isqrt

MU = Q(1,6)
K = Q(9,2)
L = Q(3,2)


def sqrt_bounds(x):
    scale = 10**8
    n = isqrt(x.numerator * scale**2 // x.denominator)
    return Q(n,scale), Q(n+1,scale)


def sufficient(a,b,c,d):
    # Inputs are the two closed intervals [a,b] and [c,d].
    sa=sqrt_bounds(1+a*a)[0]
    sc=sqrt_bounds(1+c*c)[0]
    k=2*(1-b)*(1-d)/sqrt_bounds((1+b*b)*(1+d*d))[1]
    m=min(MU,k/K)
    x=(L-1-a*a)/sa-m*sc
    y=(L-1-c*c)/sc-m*sa
    return min(x,y)<0 or k*m > x*x+y*y+2*m*x*y+x*x*y*y


def run():
    stack=[(Q(0),Q(1,2),Q(0),Q(1,2),0)]
    leaves=depth=0
    while stack:
        a,b,c,d,h=stack.pop()
        if sufficient(a,b,c,d):
            leaves+=1
            depth=max(depth,h)
            continue
        assert h<26,(a,b,c,d)
        if b-a>=d-c:
            m=(a+b)/2
            stack.extend([(a,m,c,d,h+1),(m,b,c,d,h+1)])
        else:
            m=(c+d)/2
            stack.extend([(a,b,c,m,h+1),(a,b,m,d,h+1)])
    g=1+2*MU+Q(9,2)*MU**2+Q(22,5)*MU**3
    zmax=(5*g-1)*Q(5,4)*MU
    assert zmax/200<Q(41,500)**2
    assert (Q(1,5)+K*(Q(2,5)-Q(1,30)-Q(41,500)))>g
    print('frame upper 3/2, angle leaves/depth',leaves,depth,'outer coefficient',g)
    return leaves,depth


def insertion():
    c=Q(12,25)
    end=(1-c)**2/(2*(1+c*c))
    t=Q(311,200)
    a=t*t-1
    def good(lo,hi):
        y=sqrt_bounds(1+hi*a/(a-1+hi))[1]
        for n in range(1,9):
            for parity in (0,1):
                prev=None
                for i in range(parity,n+1,2):
                    j=n-i
                    pivot=1+((1-hi)*i*(i+3)+lo*j*(j+3))/2-t**i*y**j
                    if prev is not None:
                        pivot-=hi*(1-lo)*i*(i-1)*(j+1)*(j+2)/(4*prev)
                    if pivot<=0:return False
                    prev=pivot
        return True
    stack=[(Q(1,10),end,0)]
    leaves=0
    while stack:
        lo,hi,depth=stack.pop()
        if good(lo,hi):
            leaves+=1
            continue
        assert depth<20,(lo,hi)
        mid=(lo+hi)/2
        stack.extend([(lo,mid,depth+1),(mid,hi,depth+1)])
    print('marked cosine 12/25 to 1/2, angle leaves',leaves)


if __name__=='__main__':
    run()
    insertion()
