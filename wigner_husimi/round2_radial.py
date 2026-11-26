"""All-Arb radial cover for cubic amplitudes, and exact local coefficient checks."""
from fractions import Fraction as Q
from math import factorial, comb
from flint import arb as A, ctx

ctx.prec = 224


def tail(j,y):
    return 2**j*factorial(j)*(-y).exp()*sum(y**i/factorial(i) for i in range(j+1))


def radial_kernel(i,j,m,h):
    coeff=[(i+j-2*k,(-1)**k*factorial(k)*comb(i,k)*comb(j,k)) for k in range(i+1)]
    v=[sum(c*comb(n,k)*m**(n-k) for n,c in coeff if n>=k) for k in range(i+j+1)]
    return v[0]+A(0,sum(abs(c)*h**k for k,c in enumerate(v) if k))


def shells(nr):
    cells=[]
    for t in range(nr):
        a,b=A(8*t)/nr,A(8*(t+1))/nr
        mass=(-(a*a)/2).exp()-(-(b*b)/2).exp()
        kern={(i,j):radial_kernel(i,j,(a+b)/2,(b-a)/2)
              for j in range(4) for i in range(j+1)}
        cells.append((a,mass,kern))
    return cells


def cover(cells,box):
    amps=[A(lo).union(A(hi)) for lo,hi in box]
    msq=[A(lo)**2 for lo,_ in box]
    for i,(_,hi) in enumerate(box):
        msq[i]=msq[i].union(A(hi)**2)
    gauss=[A(2)**(A(j)/2)*(1+A(j)/2).gamma() for j in range(4)]
    lower=max((A(box[j][0])*gauss[j]).lower() for j in range(4))
    neg,full,lower_integral=A(0),A(0),A(0)
    floors=[A(lo) for lo,hi in box]
    for a,mass,H in cells:
        coeff=[v*a**i for i,v in enumerate(floors)]
        g=max(v.lower() for v in coeff)
        for end in (0,3):
            base=coeff[end]
            other=max(v.lower() for i,v in enumerate(coeff) if i!=end)
            if base>0 and other<2*base:
                g=max(g,(base+other**2/(4*base)).lower())
        lower_integral+=mass*g
        mean=sum(msq[i]*H[i,i] for i in range(4))
        harms=[sum(amps[i].upper()*amps[i+k].upper()*H[i,i+k].abs_upper()
                   for i in range(4-k)) for k in range(1,4)]
        peak=mean.abs_upper()
        power=2*sum(v*v for v in harms)
        full+=mass*(peak if mean.abs_lower()>=2*sum(harms) else (peak**2+power).sqrt())
        low=mean.lower()
        if low>=2*sum(harms): continue
        if mean.upper()<=-2*sum(harms):
            neg+=mass*(-low)
        else:
            neg+=mass*((low**2+2*sum(v*v for v in harms)).sqrt()-low)/2
    # Outside the disk the negative terms are the odd derivative orders.
    neg+=sum(msq[i].upper()*factorial(i)**2*tail(i-k,A(32))/
             (factorial(k)*factorial(i-k)**2)
             for i in range(4) for k in range(1,i+1,2))
    total=sum(factorial(i)*msq[i].upper() for i in range(4))+2*neg
    full+=sum(msq[i].upper()*factorial(i)**2*tail(i-k,A(32))/
              (factorial(k)*factorial(i-k)**2) for i in range(4) for k in range(i+1))
    return (max(lower,lower_integral.lower())**2-min(total.upper(),full.upper())).lower()


def tangent(d):
    # Coefficients of the formal sqrt of the truncated exponential.
    m=d+1
    p=[Q(1,factorial(k)) if k<=d else Q(0) for k in range(m+1)]
    h=[Q(1)]
    for k in range(1,m+1):
        h.append((p[k]-sum(h[j]*h[k-j] for j in range(1,k)))/2)
    g=[2**k*factorial(k)*v*v for k,v in enumerate(h)]
    gap=[sum(g[i]*g[k-i] for i in range(k+1))-factorial(k)*p[k]**2 for k in range(m+1)]
    if any(gap[:-1]) or gap[m]!=Q(2**(m-1)-1,factorial(m)):
        raise ArithmeticError(gap)
    return gap[m]


def local():
    s=Q(1,16)
    h=Q(15,32)
    y=h*h/(2*s*s)
    norm=1+2*s*s+8*s**4+48*s**6
    w=(1-h-h*h-h**3)**2-s*s*(1+2*h+3*h*h)**2-6*s**6
    k=1+8*(s*s+h*h/2)+72*(s*s+h*h/2)**2+6*s**4
    if not (w>0 and norm<2 and k<3 and y>3 and 6144*(-A(str(y))).exp()<A(str(s**6))):
        raise ArithmeticError("vacuum endpoint")
    print("uniform cubic local endpoint",s,"y",y,"tangent",tangent(3))
    for d in range(1,17): tangent(d)


def main():
    local()
    cells=shells(1024)
    # Complex coefficient moduli, including arbitrary relative phases.
    for j,width in [(1,Q(1,16)),(2,Q(1,8)),(3,Q(3,8))]:
        box=[(0,str(width))]*4
        box[j]=(1,1)
        margin=cover(cells,box)
        print("fixed level",j,"other radii",width,"gap lower",margin,flush=True)
        if not margin>0: raise ArithmeticError("radial box unresolved")
    print("CERTIFIED three all-phase radial boxes")


if __name__=='__main__':
    main()
