"""Gaussian support plane with a linear phase on each Cartesian cell."""
from array import array
from functools import lru_cache
from math import comb
import ctypes as ct
from flint import arb as A, acb as C
from round2_verify import endpoints,ptr


def line_moments(l,h,t,d):
    root=A(2).sqrt()
    g=lambda y:C(-y*y/2,-t*y).exp()/(2*A.pi()).sqrt()
    u,v=g(l),g(h)
    it=C(0,t)
    s=[(-t*t/2).exp()*(((h+it)/root).erf()-((l+it)/root).erf())/2]
    for k in range(1,d+1):
        s.append(l**(k-1)*u-h**(k-1)*v-it*s[k-1]+((k-1)*s[k-2] if k>1 else 0))
    return s


class CarrierGrid:
    def __init__(self,code,density,d):
        self.code,self.d=code,d
        self.slices=[(A(j)/density,A(j+1)/density) for j in range(-8*density,8*density)]
        self.x=[line_moments(l,h,A(0),d) for l,h in self.slices]
        self.table=lru_cache(maxsize=65)(self._table)

    def _table(self,tick):
        t=A(tick)/64
        y=[[C(0,1)**k*v for k,v in enumerate(line_moments(l,h,t,self.d))]
           for l,h in self.slices]
        tab=array('d')
        for x in self.x:
            for yy in y:
                for k in range(self.d+1):
                    z=sum(comb(k,j)*x[k-j]*yy[j] for j in range(k+1))
                    tab.extend(endpoints(z.real))
                    tab.extend(endpoints(z.imag))
        return tab

    def support(self,p):
        tick=min(64,max(0,round(64*p[2])))
        tab=self.table(tick)
        n=2*(self.d+1)
        out=(ct.c_double*(2*n))()
        if self.code.plane_cells(len(self.slices)**2,self.d,ptr(tab),
                                 (ct.c_double*n)(*p),out)!=1:
            raise ArithmeticError("invalid carrier witness")
        return [A(out[2*k]).union(A(out[2*k+1])) for k in range(n)]
