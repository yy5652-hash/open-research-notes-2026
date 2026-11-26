"""Independent Cartesian necessary checks on signed and complex polar/Bernstein bounds."""
from math import comb, factorial
from tempfile import TemporaryDirectory
from flint import arb as A, acb as C, ctx
from round2_verify import Grid, ROOT, dll
from round2_bernstein import Bernstein
from round2_carrier import CarrierGrid
ctx.prec=224


def moments(l,r,d):
    f=lambda x:(-x*x/2).exp()/(2*A.pi()).sqrt()
    g,h=f(l),f(r); s=A(2).sqrt()
    v=[((r/s).erf()-(l/s).erf())/2,g-h]
    for j in range(2,2*d+1):
        v.append(l**(j-1)*g-r**(j-1)*h+(j-1)*v[-2])
    return v


def cartesian(p,d):
    c=[C(*p[i:i+2]) for i in range(0,len(p),2)]
    # Coefficients of x^a y^b in both observables. Generate the Wigner
    # matrix unit at indices i>=j using its associated Laguerre polynomial.
    power={}; wigner={}
    def add(dic,e,x): dic[e]=dic.get(e,0)+x
    for i in range(d+1):
        for j in range(i+1):
            t=c[i]*c[j].conjugate()*(1+(i!=j))
            h=i-j
            for k in range(h+1):
                coeff=(t*C(0,1)**k*comb(h,k)).real
                for ell in range(j+1):
                    # (-1)^j j! z^(i-j) L_j^(i-j)(|z|^2)
                    lag=(-1)**(j+ell)*factorial(j)*comb(i,j-ell)//factorial(ell)
                    for u in range(ell+1):
                        e=(h-k+2*(ell-u),k+2*u)
                        add(wigner,e,coeff*lag*comb(ell,u))
                for u in range(j+1):
                    add(power,(h-k+2*(j-u),k+2*u),coeff*comb(j,u))
    cells=[moments(A(j)/4,A(j+1)/4,d) for j in range(-32,32)]
    G,K=A(0),A(0)
    for x in cells:
        for y in cells:
            f=sum(v*x[a]*y[b] for (a,b),v in wigner.items())
            m=sum(v*x[a]*y[b] for (a,b),v in power.items())
            K+=(-f).nonnegative_part()
            G+=(m*x[0]*y[0]).nonnegative_part().sqrt()
    U=sum(abs(v)**2*factorial(j)*2**j for j,v in enumerate(c))
    return G+(-A(16)).exp()*U.sqrt(),K


def main():
    with TemporaryDirectory(dir=ROOT) as tmp:
        native=dll(tmp)
        for d,p in [(2,(1.,0.,.625,0.,-.25,.5)),
                    (3,(1.,0.,.75,0.,.25,-.5,-.375,-.25)),
                    (3,(.375,0.,-.5,.25,.5,-.25,1.,0.))]:
            G,K=cartesian(p,d)
            polar=Grid(native,d,24,48); bb=Bernstein(native,d,7,12)
            for g in (polar,CarrierGrid(native,2,d)):
                h=sum(x*y for x,y in zip(g.support(p),p))
                if not h.upper()<G.lower(): raise ArithmeticError("Cartesian G check")
            for up in (polar.neg(p),bb.neg(p)):
                if not up.lower()>K.upper(): raise ArithmeticError("Cartesian K check")
            cp=[C(*p[i:i+2]) for i in range(0,len(p),2)]
            if not bb.box_upper(cp)>K: raise ArithmeticError("interval coefficient check")
            print("cross-check",p,"Cartesian G upper",G.upper(),"K lower",K.lower())
    print("PASS complex Cartesian controls")


if __name__=='__main__': main()
