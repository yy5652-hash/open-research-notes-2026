"""Rational Bernsteins for trace-adaptive five-to-four Naimark erasures."""
from fractions import Fraction as F
from codex_round5_repair import add,mul,bernstein


def test_interval(t,k,n_bad,lo,hi):
    # Here the variable is the mean trace w among the deficient labels.
    L=5+2*k
    r=F(5,6)
    c=L*r/(L+1)
    if c<=t:
        return False
    b=[F(1,2)/(L+1),((1-r)*L/3-F(1,2))/(L+1)]
    # (1-t/c)*b - n_bad*t*w*b + n_bad*(1-t)*c*w^2/3
    poly=add(mul([1-t/c,-n_bad*t],b),[0,0,n_bad*(1-t)*c/3])
    return min(bernstein(poly,lo,hi))>0


def verify(t,wmin):
    for n_bad in range(1,5):
        lower=max(wmin,F(3-(5-n_bad),n_bad))
        for i in range(128):
            lo=lower+(1-lower)*i/128
            hi=lower+(1-lower)*(i+1)/128
            def allowed(k):
                # A random kernel basis in the Bloch picture; five union bounds.
                if k*k*(1-wmin)*F(9,10)<1:
                    return True
                # For the three smallest traces choose the normal to the plane
                # of their three complement Bloch vectors.
                return (n_bad==3 and k*k*(1-wmin)<3-3*hi and
                        k*k*(3*hi-1)<1)
            candidates=[F(j,100) for j in range(100,175) if allowed(F(j,100))]
            assert candidates and test_interval(t,max(candidates),n_bad,lo,hi),(n_bad,lo,hi)
    print('EXACT five rays at',t,'when every trace >=',wmin)


if __name__=='__main__':
    verify(F(139,200),F(47,100))
    verify(F(7,10),F(467,1000))
