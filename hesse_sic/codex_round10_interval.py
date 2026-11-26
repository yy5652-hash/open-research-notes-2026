"""Outward dyadic intervals and order-two univariate Taylor arithmetic."""
from fractions import Fraction as F
from math import isqrt

UNIT = 1 << 42


class I:
    __slots__ = ('lo','hi')

    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    @staticmethod
    def hull(a,b):
        return I(int((F(a)*UNIT).__floor__()), int((F(b)*UNIT).__ceil__()))

    def __add__(self,b):
        return I(self.lo+b.lo, self.hi+b.hi)

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,b):
        return self+-b

    def __mul__(self,b):
        products = (self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return I(min(products)//UNIT, -(-max(products)//UNIT))

    def inv(self):
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError('interval contains zero')
        return I(UNIT**2//self.hi, -(-UNIT**2//self.lo))

    def sqrt(self):
        if self.lo <= 0:
            raise ArithmeticError('square root derivative needs a positive interval')
        return I(isqrt(self.lo*UNIT), isqrt(self.hi*UNIT)+1)

    def bound(self):
        return max(abs(self.lo),abs(self.hi))

    def mid(self):
        return F(self.lo+self.hi,2*UNIT)


ZERO, ONE, HALF = (I.hull(i,i) for i in (0,1,F(1,2)))


class Jet:
    """First derivative and half of second derivative in the active variable."""
    __slots__ = ('v','d','e')

    def __init__(self,v,d=ZERO,e=ZERO):
        self.v,self.d,self.e = v,d,e

    def __add__(self,b):
        return Jet(self.v+b.v,self.d+b.d,self.e+b.e)

    def __neg__(self):
        return Jet(-self.v,-self.d,-self.e)

    def __sub__(self,b):
        return self+-b

    def __mul__(self,b):
        return Jet(self.v*b.v,self.d*b.v+self.v*b.d,
                   self.e*b.v+self.d*b.d+self.v*b.e)

    def inv(self):
        u=self.v.inv()
        d=-(u*self.d*u)
        return Jet(u,d,-(self.e*u+self.d*d)*u)

    def __truediv__(self,b):
        return self*b.inv()

    def sqrt(self):
        u=self.v.sqrt()
        v=HALF*u.inv()
        d=self.d*v
        return Jet(u,d,(self.e-d*d)*v)


def const(a):
    return Jet(I.hull(a,a))
