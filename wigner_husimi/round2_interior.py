"""All-Arb boxes in the five real coordinates of a cubic, well away from either end."""
from math import factorial, comb
from fractions import Fraction as Q
from flint import arb as A, acb as C, ctx
from round2_radial import radial_kernel, tail
from round2_verify import moments, harmonics

ctx.prec=224


def sector_data(nr,na):
    half=A.pi()/na
    arcs=[harmonics((2*k+1)*half,half,3) for k in range(na)]
    for t in range(nr):
        l,u=A(8*t)/nr,A(8*(t+1))/nr
        m=moments(l,u,3)
        w=m[0]/na
        h={}
        for j in range(4):
            for i in range(j+1):
                h[i,j]=(radial_kernel(i,j,(u+l)/2,(u-l)/2),
                        sum((-1)**k*factorial(k)*comb(i,k)*comb(j,k)*m[i+j-2*k]
                            for k in range(i+1))/m[0])
        for arc in arcs:
            phi=[m[j]/m[0]*C(*arc[j][:2]) for j in range(4)]
            bound=[]
            for j in range(4):
                for i in range(j+1):
                    ran,mean=h[i,j]
                    cs,sn,cbox,sbox=arc[j-i]
                    bound.append((ran*cbox,mean*cs))
                    if i!=j: bound.append((ran*sbox,mean*sn))
            yield w,phi,bound


def box(coeff,radius):
    def thick(q):
        return A(str(q)).union(A(str(q+radius))).union(A(str(q-radius)))
    b,u,v,x,y=coeff
    p=[C(1),C(thick(b)),C(thick(u),thick(v)),C(thick(x),thick(y))]
    form=[]
    for j in range(4):
        for i in range(j+1):
            z=p[i].conjugate()*p[j]
            form+=([z.real] if i==j else [2*z.real,-2*z.imag])
    return p,form


def verify(nr,na,tests):
    G=[A(0) for _ in tests]
    K=[A(0) for _ in tests]
    for w,phi,bounds in sector_data(nr,na):
        for idx,(p,form) in enumerate(tests):
            G[idx]+=w*abs(sum(v*z for v,z in zip(p,phi))).lower().nonnegative_part()
            ran=sum(q*a for q,(a,_) in zip(form,bounds))
            lo,hi=ran.lower(),ran.upper()
            if lo>=0: continue
            mean=sum(q*a for q,(_,a) in zip(form,bounds)).lower()
            upper=-mean if hi<=0 else min(-lo,((-lo)*(hi-mean)/(hi-lo)).upper())
            K[idx]+=w*upper.nonnegative_part()
    gaps=[]
    for g,k,(p,_) in zip(G,K,tests):
        n=sum(factorial(i)*abs(v).upper()**2 for i,v in enumerate(p))
        outside=sum(abs(p[j]).upper()**2*factorial(j)**2*tail(j-h,A(32))/
                    (factorial(h)*factorial(j-h)**2)
                    for h in (1,3) for j in range(h,4))
        gaps.append((g*g-n-2*(k+outside)).lower())
    return gaps


def main():
    # Coordinates are (b, Re c, Im c, Re d, Im d), p0=1.
    centers=[(Q(3,4),Q(-1,2),Q(1,2),Q(1,4),Q(1,4)),
             (Q(1),Q(1,2),Q(1,4),Q(-1,4),Q(1,4)),
             (Q(3,4),Q(1,2),Q(-1,4),Q(1,4),Q(-1,4))]
    radius=Q(1,1024)
    gaps=verify(144,240,[box(v,radius) for v in centers])
    for c,g in zip(centers,gaps): print(tuple(map(str,c)),str(radius),g,flush=True)
    if not all(g>0 for g in gaps): raise ArithmeticError("interior boxes unresolved")
    print("CERTIFIED all-Arb interior boxes")


if __name__=='__main__':
    main()
