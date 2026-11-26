"""Four-slot tests for extrapolating the axial coefficient beyond a physical filter."""
from itertools import combinations,combinations_with_replacement
from functools import lru_cache
from codex_round7_conic import Cone
from codex_round3_four import Q,UPPER

def ordered_roots():
    # Coordinates of the erased axis in a fixed basis, up to phases and permutations.
    yield (Q(0),Q(0))
    yield (Q(1,3),Q(0))
    yield (Q(1,4),Q(1,4))
    yield (Q(3,10),Q(1,7))
    yield (Q(2,5),Q(1,7))

def rhs(x,y,Y,Z,r=Q(423,500),t=Q(1983,2500)):
    den=1+x*x+y*y
    u=(2*x/den,2*y/den,(2-den)/den)
    P=[[a*b for b in u] for a in u]
    out=[Q(1)]
    for k in range(3):
        p=P[k][k]
        tr=1+(Z-1)*p-(1-r)*(2+Z)/3
        for i,j in UPPER:
            a=int(i==j==k)+(Y-1)*(int(k==i)+int(k==j))*P[i][j]+(Z+1-2*Y)*p*P[i][j]
            a-=(1-r)*(int(i==j)+(Z-1)*P[i][j])/3
            out.append((t*a+(1-t)*tr*int(i==j)/3)/r)
    return out

if __name__=='__main__':
    cone=Cone()
    for m in ('0.67','0.70','0.73','0.76','0.80','0.84'):
        s=Q(int(m.replace('.','')),100)
        ok=[]
        for a in (88,90,92,94,96,98,100):
            Y=Q(a,100);Z=2*s*Y-s*s-Q(1,1000)
            if all(cone.certify(rhs(x,y,Y,Z)) for x,y in ordered_roots()):ok.append(a)
        print(m,ok,flush=True)
