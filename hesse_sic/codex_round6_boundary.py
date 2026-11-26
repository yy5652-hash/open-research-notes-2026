"""Exact constants in the sharp-effect cap and a rational noncommuting family."""
from fractions import Fraction as F
from math import isqrt
from codex_round3_protocol import I,Mat,Q,trace,sample

T=F(1983,2500)
FLAG=F(499,625)


def upper_sqrt(v):
    unit=1<<90
    return F(isqrt(v.numerator*unit**2//v.denominator)+1,unit)


def commutant_dimension(frame):
    basis=[]
    for i in range(3):
        for j in range(i,3):
            for imaginary in range(1+(i!=j)):
                x=Mat(6,6)
                if imaginary:
                    x[2*i,2*j+1],x[2*i+1,2*j]=-1,1
                else:
                    x[2*i,2*j],x[2*i+1,2*j+1]=1,1
                if i!=j:
                    x=x+x.transpose()
                basis.append(x)
    rows=[[v for e in frame for v in (x*e-e*x).entries()] for x in basis]
    return 9-Mat(rows).rank()


def lift_replay():
    # Two deleted tails and a rotated real basis. All square roots are rational.
    unit=Mat([[int(i==j) for j in range(3)] for i in range(3)])
    scales=(Q(399,400),Q(599,600),Q(1))
    root=Mat([[v*int(i==j) for j in range(3)] for i,v in enumerate(scales)])
    tails=[Mat([[(1-v*v)*int(i==j==k) for j in range(3)] for i in range(3)])
           for k,v in enumerate(scales[:2])]
    basis=Mat([[2,-2,1],[1,2,2],[-2,-1,2]])/3
    assert basis*basis.transpose()==unit
    cores=[]
    for i in range(3):
        v=root*Mat([[basis[j,i]] for j in range(3)])
        cores.append(v*v.transpose())
    tr=lambda e:sum(e[i,i] for i in range(3))
    phi=lambda e,s:s*e+(1-s)*tr(e)*unit/3
    delta=sum(map(tr,tails))
    assert sum(cores+tails,Mat(3,3))==unit and delta<Q(1,35)
    r,t=Q(5,6),Q(7936,10000)
    s=2*(1-delta)/(2+delta)
    b=t/s
    source=[phi(e,s) for e in cores+tails]
    want=[(phi(g,t)-(1-r)*phi(root*root,t)/3)/r for g in cores]+[phi(e,t) for e in tails]
    rows=[]
    for k,g in enumerate(cores):
        scalar=((1-b)*tr(g)-(1-r)*(1-(1-b)*delta/3))/(3*r)
        rows.append([scalar+int(j==k)*b/r+int(j>=3)*(1-r)*b/(3*r) for j in range(5)])
    for j,e in enumerate(tails,3):
        rows.append([(1-b)*tr(e)/3+int(i==j)*b for i in range(5)])
    assert min(min(row) for row in rows)>=0 and all(sum(col)==1 for col in zip(*rows))
    assert all(sum((p*e for p,e in zip(row,source)),Mat(3,3))==x for row,x in zip(rows,want))


def check():
    # cos(pi/9) is the large root of 8x^3-6x-1=0.
    x=(6*T-1)/4
    assert x>F(1,2) and 8*x**3-6*x-1>0
    free=1-T/FLAG
    cutoff=free/(3*T)
    delta=F(1,20_000_000)
    assert 2*T*upper_sqrt(2*delta)+T*delta/cutoff**2<free
    r,d,t=F(5,6),F(1,35),F(7936,10000)
    s=2*(1-d)/(2+d)
    b=t/s
    assert b<=r and (1-b)*(1-d+(1-r)*d/3)>1-r
    # Check the one-sharp-effect hypothesis on irreducible finite examples.
    for n in (5,6):
        frame=sample(n-2)
        # Mix a block measurement with a rational irreducible frame.
        p=Mat([[int(i==j and i<2) for j in range(6)] for i in range(6)])
        ref=[p]+[(I-p)*e*(I-p) for e in frame]
        # Split one nonzero label so that there are exactly n labels.
        ref=ref[:-1]+[ref[-1]/3,2*ref[-1]/3]
        assert len(ref)==n and sum(ref,Mat(6,6))==I
        mix=Q(1,30_000_000)
        noisy=[(1-mix)*e+mix*b for e,b in zip(ref,sample(n))]
        assert sum(noisy,Mat(6,6))==I and min(map(trace,noisy))>0
        # A Rayleigh quotient suffices for the largest-eigenvalue hypothesis.
        assert noisy[0][0,0]>1-Q(1,20_000_000)
        assert commutant_dimension(noisy)==1
    print('EXACT cap: eigenvalue at least 1 - 1/20000000; t =',T,'> h')


if __name__=='__main__':
    lift_replay()
    check()
