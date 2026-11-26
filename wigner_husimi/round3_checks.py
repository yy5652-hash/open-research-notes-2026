"""Independent arithmetic controls for the five-level and untruncated arguments."""
from collections import Counter
from fractions import Fraction as Q
from math import comb,factorial
from random import Random
from flint import arb as A, ctx
from round3_radial import spatial_table
from round3_vacuum import local_constants
ctx.prec=256


def identities():
    # Gaussian integers represented by Python complex are exact in the ranges
    # below. Assert bounds below the exact-integer limit before each comparison.
    rows=spatial_table()
    rng=Random(762419)
    for _ in range(40):
        p=[complex(rng.randint(-2,2),rng.randint(-2,2)) for j in range(5)]
        for r in range(5):
            fft=Counter()
            for i in range(5):
                for j in range(5):
                    h=sum((-1)**k*factorial(k)*comb(i,k)*comb(j,k)*r**(i+j-2*k)
                          for k in range(min(i,j)+1))
                    fft[j-i]+=p[i].conjugate()*p[j]*h
            direct=sum(int(v.real)**2+int(v.imag)**2 for v in fft.values())
            formal=0
            for ((i,j),(k,l)),pol in rows.items():
                term=int((p[i]*p[j]*(p[k]*p[l]).conjugate()).real)
                formal+=term*sum(a*r**n for n,a in pol.items())
            if max(abs(v) for v in fft.values())>2**48 or formal!=direct:
                raise ArithmeticError('angular square')
    # Verify interpolation/deconvolution multipliers against explicit angle sums.
    for n in (20,32,48):
        m=n-5
        a=[(A.pi()*(i+1)/(m+2)).sin() for i in range(m+1)]
        norm=sum(v*v for v in a)
        coef=[sum(a[i]*a[i+k] for i in range(m+1-k))/norm for k in range(m+1)]
        x=A(1)/7
        for j in range(5):
            v=sum((1+2*sum(coef[k]*(k*(x-2*A.pi()*s/n)).cos() for k in range(1,m+1)))*
                  (2*A.pi()*s*j/n).cos()/coef[j] for s in range(n))/n
            if not (v-(j*x).cos()).contains(0):raise ArithmeticError('trigonometric inversion')


def wigner_filter():
    # Apply the polynomial operator after removing exp(-2|z|²).
    for i in range(13):
        for j in range(13):
            poly={(i-k,j-k):(-1)**k*factorial(k)*comb(i,k)*comb(j,k)*2**(i+j-2*k)
                  for k in range(min(i,j)+1)}
            applied=Counter()
            for (a,b),v in poly.items():
                applied[a,b]+=(a+b)*v
                if a and b:applied[a-1,b-1]-=Q(a*b*v,2)
            if any(applied[key]!=(i+j)*value for key,value in poly.items()):
                raise ArithmeticError('Wigner filtration generator')


def chords():
    rng=Random(1147)
    for _ in range(300):
        l=Q(rng.randint(-64,64),16)
        h=l+Q(rng.randint(0,64),16)
        t=Q(rng.randint(0,64),64)
        intercept=max(0,(1-t)*(-l),t*h)
        for j in range(17):
            y=l+(h-l)*j/16
            if max(0,-y)>intercept-t*y:raise ArithmeticError('signed-row chord')
    for _ in range(100):
        a,b,c,d,e=(Q(rng.randint(-64,64),16) for _ in range(5))
        def poly(x,y):
            return a*x*x+b*x*y+c*y*y+d*x+e*y
        vertices=[poly(x,y) for x in (0,1) for y in (0,1)]
        lower=min(vertices)-(max(a,0)+max(c,0))/4
        for j in range(9):
            for k in range(9):
                if poly(Q(j,8),Q(k,8))<lower:raise ArithmeticError('quadratic interpolation')


def local_and_cat():
    local_constants()
    delta=Q(1,500)
    if Q(1,4)-Q(72,300)-Q(36,5*300**2)!=Q(31,3125):raise ArithmeticError('local gain')
    x=4*delta
    if not (1+x/32)/(1-x/32)/32<Q(1,25):raise ArithmeticError('stationarity')
    x=delta**2/25
    if not Q(4,3)/(1-527*x/28)<Q(3,2):raise ArithmeticError('translation')
    if not (18*x<1 and 3*delta/2+18*x<Q(1,300)):raise ArithmeticError('centering')
    if not (16/A(33/8)**2+96/A(33/8)**6<1):raise ArithmeticError('root clearance')
    if not ((A(1)/2).exp()<2 and (A(1)/10).exp()<2):raise ArithmeticError('exponential estimates')
    d=3*A(2).sqrt()
    leak=(d/(2*A(2).sqrt())).erfc()/2
    chi=((1+(-2*d*d).exp())/2).sqrt()
    q=A(5)/18
    gap=(1-2*leak)**2-1+(1-chi)*q
    if not (gap>A('0.014') and leak< A(1)/50 and chi<A(71)/100):raise ArithmeticError(gap)
    moments=[A(2)**(A(j)/2)*(1+A(j)/2).gamma() for j in range(5)]
    if not (min(moments)>A(1)/2 and sum(moments)<17):raise ArithmeticError('tail moments')
    radii=[(Q(2,10**6),Q(404234,10**9)),(Q(2,10**8),Q(46929,10**10)),
           (Q(8,10**10),Q(160146,10**12)),(Q(5,10**11),Q(887808,10**14))]
    if any(170*b+b*b>=margin for b,margin in radii):raise ArithmeticError('tail radii')
    print('cat lower in units S^2',gap)
    # Formal coefficient on E4(bz): Parseval on a zero-free disk around 0.
    h=[Q(1)]
    for k in range(1,6):
        p=Q(1,factorial(k)) if k<=4 else Q(0)
        h.append((p-sum(h[i]*h[k-i] for i in range(1,k)))/2)
    g=[2**k*factorial(k)*v*v for k,v in enumerate(h)]
    c=[sum(g[i]*g[k-i] for i in range(k+1))-(Q(1,factorial(k)) if k<=4 else 0)
       for k in range(6)]
    if c!=[0,0,0,0,0,Q(1,8)]:raise ArithmeticError(c)
    print('centered coefficient floor 31/3125; coherent truncation coefficient 1/8')


if __name__=='__main__':
    identities()
    local_and_cat()
    wigner_filter()
    chords()
    print('PASS 169 Wigner generator identities, 5100 chord and 8100 quadratic interpolation inequalities; 200 angular identities, 15 trigonometric identities and endpoint constants')
