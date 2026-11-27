"""Bound the order-five permanent for a prescribed upper bound on the total sum."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from codex_round2_binary import binary_maxima

MESH=256
MAXIMA=binary_maxima()


@lru_cache(maxsize=60000)
def interp(rows):
    for j,x in enumerate(rows):
        rem=x%MESH
        if rem:
            low=tuple(sorted(rows[:j]+(x-rem,)+rows[j+1:]))
            high=tuple(sorted(rows[:j]+(x-rem+MESH,)+rows[j+1:]))
            value,remainder=divmod((MESH-rem)*interp(low)+rem*interp(high),MESH)
            assert remainder==0
            return value
    return MESH**5*MAXIMA.get(tuple(x//MESH for x in rows),0)


def verify(total,upper):
    # On an integer row box, U is multiaffine. Bound it by the affine
    # function upper + slope*(sum rows-total) on the entire box.
    total_scaled=total*MESH
    cap=upper*MESH**5
    stack=[(tuple(x*MESH for x in base),tuple((x+1)*MESH for x in base))
           for base in combinations_with_replacement(range(5),5)]
    leaves=0
    while stack:
        lo,hi=stack.pop()
        if sum(lo)>total_scaled:
            continue
        if interp(hi)<=cap:
            leaves+=1
            continue
        lower_slope=Q(0); upper_slope=None
        ok=True
        for corner in product(*zip(lo,hi)):
            dx=sum(corner)-total_scaled
            dy=interp(tuple(sorted(corner)))-cap
            if dx>0:
                lower_slope=max(lower_slope,dy/dx)
            elif dx<0:
                val=dy/dx
                upper_slope=val if upper_slope is None else min(upper_slope,val)
            elif dy>0:
                ok=False
                break
            if upper_slope is not None and lower_slope>upper_slope:
                ok=False
                break
        if ok:
            leaves+=1
            continue
        j=max(range(5),key=lambda i:hi[i]-lo[i])
        assert hi[j]-lo[j]>=2,(lo,hi)
        mid=(lo[j]+hi[j])//2
        left=tuple(min(v,mid) if i<=j else v for i,v in enumerate(hi))
        right=tuple(max(v,mid) if i>=j else v for i,v in enumerate(lo))
        stack.extend(((lo,left),(right,hi)))
    print(f'total <= {total}: permanent <= {upper}, {leaves} leaves')
    return upper


if __name__=='__main__':
    verify(Q(19,2),Q(21,5))
