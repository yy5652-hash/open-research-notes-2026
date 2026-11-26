"""Integrated Bernstein majorant on radial shells and circular arcs."""
from array import array
from functools import lru_cache
from math import comb, factorial, isfinite
import ctypes as ct
from flint import arb as A, acb as C
from round2_verify import DP, ptr, pairs, moments, endpoints, exact_float, odd_tail


def coefficients(d, shift, step, powers):
    # Convert ordinary powers in r=shift+step*x to Bernstein degree d.
    mon=[sum(v*comb(j,k)*shift**(j-k) for j,v in powers if j>=k)*step**k
         for k in range(d+1)]
    return [sum(mon[k]*comb(i,k)/comb(d,k) for k in range(i+1)) for i in range(d+1)]


def weights(N,a,b,m):
    # Integrate B_{i,N}((r-a)/(b-a)) against r exp(-r^2/2) dr.
    u=[sum(comb(j,k)*(-a)**(j-k)*m[k] for k in range(j+1))/(b-a)**j
       for j in range(N+1)]
    v=[comb(N,i)*sum((-1)**k*comb(N-i,k)*u[i+k] for k in range(N-i+1))
       for i in range(N+1)]
    if not all(x>0 for x in v): raise ArithmeticError("radial Bernstein mass")
    return v


class Bernstein:
    def __init__(self,native,d,nr,na):
        self.native,self.d=native,d
        native.bern_negative.argtypes=[ct.c_int,ct.c_int,DP,DP]
        native.bern_negative.restype=ct.c_double
        native.bern_box.argtypes=[ct.c_int,ct.c_int,DP,DP,DP]
        native.bern_box.restype=ct.c_double
        N=2*d
        angle=A.pi()/na
        T=angle.tan()
        # For t=tan((theta-theta_start)/2) in [0,T], the polynomial
        # numerator of exp(ik theta) after multiplication by (1+t^2)^d.
        harm=[]
        for k in range(d+1):
            pol=[sum(comb(d+k,l)*comb(d-k,j-l)*C(0,1)**l*C(0,-1)**(j-l)
                     for l in range(j+1) if l<=d+k and j-l<=d-k)
                 for j in range(N+1)]
            local=coefficients(N,C(0),T,list(enumerate(pol)))
            harm.append([[v*C(0,2*h*k*angle).exp() for v in local] for h in range(na)])
        # Upper integral weight for each angular Bernstein basis function,
        # with common denominator (1+t^2)^(d+1) discarded after taking [-.]_+.
        aw=T/(A.pi()*(N+1))
        columns=[(array('d'),array('d')) for _ in range((d+1)**2)]
        for j in range(nr):
            a,b=A(8*j)/nr,A(8*(j+1))/nr
            rw=weights(N,a,b,moments(a,b,d))
            col=0
            for i,k in pairs(d):
                pol=[(i+k-2*l,(-1)**l*factorial(l)*comb(i,l)*comb(k,l))
                     for l in range(i+1)]
                rb=coefficients(N,a,b-a,pol)
                for imag in range(1+(i!=k)):
                    lower,upper=columns[col]
                    for h in range(na):
                        for v,ww in zip(rb,rw):
                            ar=v*ww*aw
                            for u in harm[k-i][h]:
                                lo,hi=endpoints(ar*(u.imag if imag else u.real))
                                lower.append(lo)
                                upper.append(hi)
                    col+=1
        self.rows=len(columns[0][0])
        self.table=array('d')
        for col in columns:
            for side in col:self.table.extend(side)
        self.neg=lru_cache(maxsize=65536)(self._neg)

    def _neg(self,p):
        c=[C(p[j],p[j+1]) for j in range(0,len(p),2)]
        co=[]
        for i,j in pairs(self.d):
            u=c[i].conjugate()*c[j]
            co.extend((exact_float(2*u.real),exact_float(-2*u.imag)) if i!=j
                      else (exact_float(u.real),))
        up=self.native.bern_negative(self.rows,len(co),ptr(self.table),(ct.c_double*len(co))(*co))
        if not isfinite(up) or up<0: raise ArithmeticError("invalid Bernstein upper")
        return A(up)+odd_tail(c,A(32))

    def box_upper(self,p):
        coeff=[]
        for i,j in pairs(self.d):
            z=p[i].conjugate()*p[j]
            coeff.extend([2*z.real,-2*z.imag] if i<j else [abs(p[i])**2])
        lh=[endpoints(x) for x in coeff]
        typ=ct.c_double*len(coeff)
        up=self.native.bern_box(self.rows,len(coeff),ptr(self.table),
                                typ(*(x for x,y in lh)),typ(*(y for x,y in lh)))
        if not isfinite(up) or up<0: raise ArithmeticError("invalid Bernstein box upper")
        return A(up)+odd_tail(p,A(32)).upper()
