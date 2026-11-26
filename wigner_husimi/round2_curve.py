"""Scaled-coordinate certificate for the complete third-order coherent truncation."""
from math import factorial
from fractions import Fraction as Q
from flint import arb as A, acb as C, ctx
from round2_radial import tangent
ctx.prec=224


def poisson(y,j):
    return sum(y**k/factorial(k) for k in range(j+1))


# sqrt(1+w+w^2/2+w^3/6) and the radial mean of its squared modulus.
hs=[Q(1)]
for j in range(1,5):
    hs.append(((Q(1,factorial(j)) if j<=3 else 0)-sum(hs[i]*hs[j-i] for i in range(1,j)))/2)
power=[x*x for x in hs]
gc=[v*(2**k)*factorial(k) for k,v in enumerate(power)]
surplus=[sum(gc[j]*gc[k-j] for j in range(5) if 0<=k-j<5)-
         (Q(1,factorial(k)) if k<=3 else 0) for k in range(9)]
if surplus[:4]!=[0]*4 or surplus[4]!=tangent(3) or min(surplus)<0:
    raise ArithmeticError("bad coherent-curve formal expansion")


def e_at(z):
    return [C(1),1+z,1+z+z*z/2,1+z+z*z/2+z**3/6]


def data(nr,na,extent=16):
    # r=|bZ|. The omitted exterior uses the odd-derivative tail.
    # Split the upper half-circle; real coefficients make the integrals even.
    half=A.pi()/(2*na)
    units=[C(0,(2*i+1)*half).exp() for i in range(na)]
    sinc=[A(1)]+[(k*half).sin()/(k*half) for k in range(1,4)]
    result=[]
    for row in range(nr):
        r,R=A(extent*row)/nr,A(extent*(row+1))/nr
        err=(R-r)/2+R*half
        vals=[]
        low=A(0)
        plane=[A(0) for _ in range(4)]
        for unit in units:
            z=(r+R)/2*unit
            ez=e_at(z)
            E=[abs(v) for v in ez]
            phase=ez[3].conjugate()/E[3] if E[3]>0 else C(0)
            modes=[(unit**k*sinc[k]).real for k in range(4)]
            for k in range(4):
                plane[k]+=(phase*unit**k).real*sinc[k]/(na*factorial(k))
            edges=[]
            for j in (1,2,3):
                variation=sum(E[j-k]*err**k/factorial(k) for k in range(1,j+1))
                edges.extend(((E[j]-variation).lower().nonnegative_part()**2,
                              (E[j]+variation).upper()**2))
            vals.append((edges,modes))
            # Jensen on an angular arc at the left radius. Circular means of
            # analytic moduli increase with r by the sub-mean inequality.
            low+=abs(sum((r*unit)**k*sinc[k]/factorial(k) for k in range(4))).lower()
        low=max(A(1),(low/na).lower(),(r**3/6).lower())
        S=sum(A(str(h))*R**(2*j) for j,h in enumerate(power))
        # E3 has no zero up to 3/2 (verified by Schur in run()).
        loss=A(0) if R<=A(3)/2 else (S-low).nonnegative_part()
        result.append((r,R,low,loss,vals,plane))
    return result


def radius_test():
    # Monic reciprocal polynomial tested after scaling w -> (2/3)w;
    # the resulting leading-normalized coefficients are R^k/k!.
    c=[(Q(3,2)**k)/factorial(k) for k in range(4)]
    while len(c)>1:
        if abs(c[-1])>=abs(c[0]): raise ArithmeticError("root radius")
        c=[c[0]*a-c[-1]*b for a,b in zip(c[:-1],c[:0:-1])]


def radial_moments(r,R,b):
    # Unnormalized moments of a shell for the scaled radial Gaussian.
    x,y=r/b,R/b
    l=(-x*x/2).exp(); u=(-y*y/2).exp()
    root=A(2).sqrt()
    v=[(A.pi()/2).sqrt()*((x/root).erfc()-(y/root).erfc()),l-u]
    for k in range(1,7): v.append(x**k*l-y**k*u+k*v[-2])
    return [v[j+1]*b**j for j in range(7)]


def run(lo,hi,cells,na):
    a,b=A(str(lo)),A(str(hi)); a2,b2=a*a,b*b
    n=sum(b2**j/factorial(j) for j in range(4))
    full=sum(A(str(v))*b2**j for j,v in enumerate(gc))
    base=sum(A(str(v))*a2**j for j,v in enumerate(surplus))
    neg,loss,gl=A(0),A(0),A(0)
    for r,R,low,excess,table,plane in cells:
        mb=radial_moments(r,R,b)
        ma=mb if lo==hi else radial_moments(r,R,a)
        mass=mb[0]
        weight=(b/a)**2*mass
        loss+=weight*excess
        gl+=max((low*ma[0]).lower(),sum(plane[j]*ma[j] for j in range(4)).lower())
        # Angular mean of the conservative fixed polynomial F_low, conditional on shell.
        amps=[-b2**3/6,a2**2/2,-b2,A(1)]
        mu=[A(0) for _ in range(4)]
        moment=[v/mass for v in mb]
        for j in range(4):
            for i in range(j+1):
                mu[j-i]+=sum(amps[j:])*moment[i+j]*(1+(i!=j))/(factorial(i)*factorial(j))
        total=A(0)
        for edges,modes in table:
            l1,u1,l2,u2,l3,u3=edges
            L=(l3-b2*u2+a2**2*l1/2-b2**3/6).lower()
            if L>=0: continue
            U=(u3-b2*l2+a2**2*u1/2-b2**3/6).upper()
            mean=sum(v*t for v,t in zip(mu,modes)).lower()
            upper=-mean if U<=0 else min(-L,((-L)*(U-mean)/(U-L)).upper())
            total+=upper.nonnegative_part()
        neg+=weight*total/na
    R=cells[-1][1]
    y=R**2/(2*b2)
    tail=(-y).exp()*(b/a)**2
    odd=b2*sum((2*b2)**k*poisson(y,k)/factorial(k) for k in range(3))+b2**3/6
    neg+=tail*odd
    # Positive-part error for the series minorant outside the final shell.
    loss+=tail*sum(A(str(v))*(2*b2)**k*factorial(k)*poisson(y,k) for k,v in enumerate(power))
    # The angular mean globally dominates its outermost Fourier coefficient.
    # Include the outer contribution for the direct G lower bound at a.
    t=R**2/(2*a2)
    # Gamma(5/2,t) via the explicit half-integer recurrence.
    upper=(A(3)/4)*A.pi().sqrt()*t.sqrt().erfc()+(-t).exp()*t.sqrt()*(t+A(3)/2)
    gl+=(2*a2)**(A(3)/2)*upper/6
    return max((base-2*full*loss).lower(),(gl**2-n).lower())-2*neg


def subdivisions(l,h,test):
    todo=[(l,h,0)]
    count=0; worst=None
    while todo:
        l,h,d=todo.pop()
        gap=test(l,h)
        if gap>0:
            count+=1
            worst=gap.lower() if worst is None else min(worst,gap.lower())
        elif d>=24:
            raise ArithmeticError(f"uncovered b in [{l},{h}], lower {gap}")
        else:
            m=(l+h)/2
            todo.extend([(m,h,d+1),(l,m,d+1)])
    return count,worst


def normalized(b,chart):
    p=[b**i/factorial(i) for i in range(4)]
    return [v/p[chart] for v in p]


def large_bridge(grid,l,h,chart):
    # Each normalized coefficient is a monomial in b (possibly a negative power).
    # Enclose endpoints by dyadics, then prove the whole rectangular coefficient box.
    import math
    from itertools import product
    from round2_verify import norm
    scale=2**24
    def test(l,h):
        intervals=[]
        for a,b in zip(normalized(l,chart),normalized(h,chart)):
            low=math.floor(min(a,b)*scale)/scale
            hi=math.ceil(max(a,b)*scale)/scale
            intervals.append(tuple(sorted({low,hi})))
        center=tuple(v for a in intervals for v in ((a[0]+a[-1])/2,0.))
        plane=grid.support(center)
        def ell(p): return sum(v*x for v,x in zip(plane,p) if x)
        t=ell(center).mid()
        if not t>0: return A(-1)
        var=sum(cost[j]*(A(i[-1])-i[0])**2/4 for j,i in enumerate(intervals))
        worst=None
        for v in product(*intervals):
            p=tuple(y for x in v for y in (x,0.))
            g=2*t*ell(p)-t*t-norm(p)-var-2*grid.neg(p)
            if not g>0: return g
            worst=g.lower() if worst is None else min(worst,g.lower())
        return worst
    cost=[]
    for k in range(4):
        e=tuple(float(j==2*k) for j in range(8))
        cost.append(factorial(k)+2*grid.neg(e))
    return subdivisions(l,h,test)


def main():
    import tempfile
    from round2_verify import Grid,ROOT,dll
    radius_test()
    na=96; cells=data(288,na)
    end=Q(5,8)
    count,margin=subdivisions(Q(1,16),end,lambda a,b:run(a,b,cells,na))
    print("PASS scaled analytic/polar",count,margin,flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT) as f:
        from round2_bernstein import Bernstein
        code=dll(f)
        grid=Grid(code,3,96,192)
        grid.neg=Bernstein(code,3,18,32).neg
        for chart,l,h in [(0,end,Q(1)),(1,Q(1),Q(2)),(2,Q(2),Q(3))]:
            print("PASS coefficient chart",chart,*large_bridge(grid,l,h,chart),flush=True)
    print("CERTIFIED cubic coherent curve bridge [1/16,3]")


if __name__=='__main__': main()
