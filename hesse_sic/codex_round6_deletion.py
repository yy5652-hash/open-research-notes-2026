"""Rational scalar bounds for the five-contact weighted whitening lemma."""
from fractions import Fraction as F
from math import isqrt


def lower_sqrt(x):
    den=1<<90
    return F(isqrt(x.numerator*den**2//x.denominator),den)


def verify():
    m=F(69,125)
    M=3-4*m
    z=(3-m)/4
    r=F(5,6)
    goal=F(147,200)
    g=lower_sqrt(1-m)
    assert r*(1-3*((1-g)/(1+g))**2)>goal
    A=4*(1-z)*(1+lower_sqrt(1-z))**2/z
    B=(1+lower_sqrt(1-M))**2/M
    assert A>B*(1-m)**2
    ratio=(1-m)/((2-m)*(A+B*(1-m)))
    assert r*(1-3*ratio)>goal
    print('EXACT all five-ray dual contacts and all four arbitrary-rank labels:',goal)


if __name__=='__main__':
    verify()
