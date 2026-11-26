"""Exact checks of the prescribed-trace flow identities and the five-label tube."""
from fractions import Fraction as F
from itertools import combinations


def transpose(a):
    return list(map(list,zip(*a)))


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def run():
    # First three rows of a rational five-dimensional Householder matrix.
    v=[1,2,3,4,5]
    den=sum(a*a for a in v)
    x=[[F(int(i==j))-F(2*v[i]*v[j],den) for j in range(5)] for i in range(3)]
    p=matmul(transpose(x),x)
    assert matmul(p,p)==p
    lam=[-3,-2,0,1,4]
    dx=matmul([[z*l for z,l in zip(row,lam)] for row in x],
              [[int(i==j)-p[i][j] for j in range(5)] for i in range(5)])
    tangent=matmul(dx,transpose(x))
    assert all(tangent[i][j]+tangent[j][i]==0 for i in range(3) for j in range(3))
    diag=[2*sum(x[k][i]*dx[k][i] for k in range(3)) for i in range(5)]
    lap=[sum(p[i][j]**2*(lam[i]-lam[j]) for j in range(5)) for i in range(5)]
    assert diag==[2*z for z in lap]
    assert sum(z*z for row in dx for z in row)==sum(a*b for a,b in zip(lam,lap))
    for k in range(1,5):
        for subset in combinations(range(5),k):
            block=[[p[i][j] for j in subset] for i in subset]
            trace=sum(p[i][i] for i in subset)
            cut=sum(p[i][j]**2 for i in subset for j in range(5) if j not in subset)
            assert cut==trace-sum(z*z for row in block for z in row)
            frac=trace%1
            assert cut>=frac*(1-frac)

    # For a linear subset sum along the nominal segment, exclude every integer
    # by checking the whole interval against one pair of consecutive integers.
    for k in range(1,3):
        for lights in range(k+1):
            vals=[lights*a+(k-lights)*3*(1-a)/2 for a in [F(11,25),F(23,50)]]
            low,high=min(vals),max(vals)
            assert low-low.__floor__()>=F(2,25)
            assert low.__floor__()+1-high>=F(2,25)
    delta=F(1,10000)
    assert F(2,25)-2*delta >= F(3,40)
    assert F(3,40)*(1-F(3,40))/3 >= F(3,20)**2
    t,s,r=F(1983,2500),F(4,5),F(1481,2000)
    # ||dw||_2 <= sqrt(5)*delta < 9*delta/4.
    assert F(9,4)**2>5
    eta=F(20,3)*F(9,4)*delta
    assert F(23,50)+delta <= F(7,10)**2
    slacks=[]
    for norm_factor,wmin in [(F(7,10),F(11,25)),(F(1),F(81,100))]:
        lhs=t/r*eta*norm_factor+(t/r-1)*delta/3
        rhs=(1-t/s)*wmin/3
        assert lhs<rhs
        slacks.append(rhs-lhs)
    print('30 cut identities, all nominal cut intervals, light and heavy slack',*slacks)


if __name__=='__main__':
    run()
