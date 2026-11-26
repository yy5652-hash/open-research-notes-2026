"""Exact rational enclosures of the matching flagged-SIC support witness."""
from fractions import Fraction as F
from math import isqrt

UNIT = 10**24


def bracket_sqrt(x):
    lower = F(isqrt(x.numerator*UNIT**2//x.denominator),UNIT)
    upper = lower+F(1,UNIT)
    assert lower**2<=x<upper**2
    return lower,upper


def check():
    # The increasing function (1+3 sqrt(3)) t-1-sqrt(6+12t) vanishes at t0.
    low,high=F(798452204471363,10**15),F(798452204471365,10**15)
    a,b=bracket_sqrt(F(3))
    assert (1+3*b)*low-1 < bracket_sqrt(6+12*low)[0]
    assert (1+3*a)*high-1 > bracket_sqrt(6+12*high)[1]
    gl,gh=(1-high)/(2+high),(1-low)/(2+low)
    rl=bracket_sqrt(F(2,3)/(1-gl**2))[0]
    rh=bracket_sqrt(F(2,3)/(1-gh**2))[1]
    yl,yh=1/b-gh*rh,1/a-gl*rl
    d=-F(7,25)
    cl,ch=d+yl-rh,d+yh-rl
    hlow=2*(yl+d)
    assert 0<gh<1/b and yl>0 and -1<cl<=ch<1 and hlow>0
    assert 1+ch<hlow
    assert 2*ch+d+2*bracket_sqrt(F(8,9))[1]<hlow
    assert 1+(cl-d)/3>0
    print('EXACT balanced flagged minimum root in',low,high,
          '; one-label and no-flag support checks passed')


def replay():
    from decimal import Decimal as D, localcontext
    from itertools import combinations
    with localcontext() as ctx:
        ctx.prec=85
        one=D(1)
        root3=D(3).sqrt()
        a=1+3*root3
        t=(a+6+((a+6)**2+5*a*a).sqrt())/(a*a)
        eps=(1-t)/3
        lam=1-eps
        gamma=eps/lam
        length=(1-gamma**2).sqrt()
        r=(D(2)/3).sqrt()/length
        y=1/root3-gamma*r
        d=-D(7)/25
        c=d+y-r
        ns=[tuple(D(sign)/root3 for sign in signs) for signs in
            ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
        # Tuples are the coefficient of I_2, the three Pauli coefficients, and flag-axis entry.
        output=[[D(0)]*5 for _ in range(5)]
        ident=(one,D(0),D(0),D(0),one)
        for i,j in combinations(range(4),2):
            e=[(x+z)*root3/2 for x,z in zip(ns[i],ns[j])]
            m=[(x-z)/(2*(D(2)/3).sqrt()) for x,z in zip(ns[i],ns[j])]
            plus=[gamma*x+length*z for x,z in zip(e,m)]
            minus=[gamma*x-length*z for x,z in zip(e,m)]
            row1=[lam/2,*[lam*v/2 for v in plus],eps]
            row2=[lam/2,*[lam*v/2 for v in minus],eps]
            flag=[z-v-w for z,v,w in zip(ident,row1,row2)]
            for label,row in ((i,row1),(j,row2),(4,flag)):
                assert abs(2*row[0]+row[4]-1)<D('1e-78')
                assert row[0]**2-sum(x*x for x in row[1:4])>-D('1e-78') and row[4]>=0
                for h,val in enumerate(row):
                    output[label][h]+=val/6
        target=[[t/4+(1-t)/6,*[t*x/4 for x in ray],(1-t)/6] for ray in ns]
        target.append([(1-t)/3,D(0),D(0),D(0),t+(1-t)/3])
        error=max(abs(x-z) for row,ref in zip(output,target) for x,z in zip(row,ref))
        score=sum(2*c*row[0]+2*sum(x*z for x,z in zip(row[1:4],ray))+d*row[4]
                  for row,ray in zip(output,ns))
        assert error<D('1e-78') and abs(score-2*(y+d))<D('1e-78')
        print('85-digit independent six-edge reconstruction; maximum marginal error',error)


if __name__=='__main__':
    check()
    replay()
