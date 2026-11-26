"""Two exact binary-branch certificates and the rational nine-label induction."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

import numpy as np
from codex_round4_certificate import I, PARAMETERS, choi_samples, pt, pd

WITNESSES = (
 (36082,0,0,0,0,0,0,0,0,131770153,0,-318952845,0,0,0,0,0,131770153,0,0,0,-318952845,0,0,772280258,0,0,0,0,0,36027,0,0,0,0,822244843,0,-822208816,0,772280258,0,0,822244843,0,36027),
 (1949883,0,0,0,16,0,0,0,0,3290323758,0,-3288373859,0,0,0,0,0,1651254962,0,0,0,-3674652256,0,0,3290323758,0,0,0,0,0,1949883,0,0,0,0,1651254962,0,-3674652256,0,8189076114,0,0,8189076114,0,1949849),
)
STEPS = ((21312,677603),(8874,665476),(4883,662348),
         (2730,661441),(2135,660897),(1740,660540))


def check():
    samples=choi_samples()
    for k,(delta,row) in enumerate(zip((F(44,1000),F(20,1000)),WITNESSES)):
        c=sum(a*(F(1,18)*b) for a,b in zip(PARAMETERS,samples[k]))
        complement=c.copy()
        for i,j in product(range(3),repeat=2):
            f=c[3*i:3*i+3,3*j:3*j+3]
            trace_shift=int(i==j)*delta*(1+k*k)**2
            complement[3*i:3*i+3,3*j:3*j+3]=I*(f.trace()-trace_shift)-f
        assert len(row)==45
        y=np.empty((9,9),dtype=object)
        for (i,j),v in zip(((i,j) for i in range(9) for j in range(i,9)),row):
            y[i,j]=y[j,i]=F(v,2**30)
        assert pd(y) and pd(complement-pt(y))
    u,v,w=PARAMETERS[:3]
    assert u+3*v+w>=F(1,4) and -3*v-F(3,2)*w>=0 and w>=0
    r=F(5,6)
    for n,(num,out) in enumerate(STEPS,4):
        m=F(num,100000)
        target=F(out,1000000)
        delta=F(32 if n<=6 else 44,1000)
        saved=m*m/4+3*delta*m*(1-m)
        assert 0<m<=F(1,n) and F(659,1000)/(1-saved)>target+F(1,10**9)
        unit=10**14
        s=F(isqrt(int((1-3*m)*unit**2)),unit)
        assert s*s<=1-3*m
        assert r*(1-3*((1-s)/(1+s))**2)>target+F(1,10**9)
        r=target
    print('EXACT repeated-label bounds and deletion induction. Universal visibility',r)


if __name__=='__main__':
    check()
