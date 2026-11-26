"""A posteriori operator interpolation bound; no new simulation nodes."""
from fractions import Fraction as F
from itertools import product
from codex_round10_interval import I, Jet, ONE, ZERO, UNIT
from codex_round10_profile import fields


def spectral_bound(entries):
    # Compare a Hermitian matrix entrywise with a nonnegative symmetric one.
    a,b,c,x,y,z=entries
    rows=((a,x,y),(x,b,z),(y,z,c))
    shift=max(sum(row) for row in rows)
    if not shift:
        return F(0)
    vec=[1,1,1]
    upper=F(shift)
    for _ in range(4):
        nxt=[sum(m*v for m,v in zip(row,vec)) for row in rows]
        upper=min(upper,max(F(v,w) for v,w in zip(nxt,vec)))
        vec=[v+shift*w for v,w in zip(nxt,vec)]
    return upper


def cell_bound(box,pieces):
    widths=[b-a for a,b in box]
    sections=[[(a+(b-a)*j/pieces,a+(b-a)*(j+1)/pieces) for j in range(pieces)]
              for a,b in box]
    total=[[F(0)]*6 for _ in range(3)]
    for axis,width in enumerate(widths):
        maxima=[[0]*6 for _ in range(3)]
        for small in product(*sections):
            jets=[Jet(I.hull(a,b),ONE if j==axis else ZERO) for j,(a,b) in enumerate(small)]
            A,K,B,C,H,G=[[v.e.bound() for v in group] for group in fields(*jets)]
            groups=[A,[k+max(b,c) for k,b,c in zip(K,B,C)],
                    [h+g for h,g in zip(H,G)]]
            for i,group in enumerate(groups):
                maxima[i]=list(map(max,maxima[i],group))
        for i,group in enumerate(maxima):
            total[i]=[old+val*width**2/(4*UNIT) for old,val in zip(total[i],group)]
    weights=(box[2][0],box[2][0],3*(1-box[2][1])/2)
    return max(spectral_bound(group)/w for group,w in zip(total,weights))+F(1,10**6)
