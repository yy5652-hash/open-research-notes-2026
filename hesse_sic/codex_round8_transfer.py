"""Direct residual of a radial source and a four-ray simulator."""
from codex_round8_anchor import Q, UPPER, Cone, ordered_roots
from codex_round8_certify import atom
from codex_round8_box import halves
from flint import fmpq_mat as Mat
from functools import lru_cache
from math import comb

def lift(x,y,v,r):
    u,k,a,b,c,d=v
    den=1+x*x+y*y
    axis=(2*x/den,2*y/den,(2-den)/den)
    P=[[i*j for j in axis] for i in axis]
    out=[Q(1)]
    for l in range(3):
        p=P[l][l]
        planar=a*(1-p)+b*p-(1-r)*(u+2*a+b)/3
        axial=c*(1-p)+d*p-(1-r)*(2*c+d)/3
        for i,j in UPPER:
            h=u*int(i==j==l)+(k-u)*(int(i==l)+int(j==l))*P[i][j]+(u-2*k)*p*P[i][j]
            out.append((h+planar*int(i==j)+(axial-planar)*P[i][j])/r)
    return out

def residual(y1,y2,source,mass):
    target=atom((y1+y2)/2,y1*y2,Q(1983,2500))
    return tuple((a-mass*b)/(1-mass) for a,b in zip(target,source))

if __name__=='__main__':
    r=Q(423,500); cone=Cone()
    for yy in (87,85,83,81,79,77,75,72,69):
        y=Q(yy,100);found=None
        for sy in (65,70,75,60,55,80,50):
            if sy>=yy:continue
            src=atom(Q(sy,100),Q(sy,100)**2,Q(31,40))
            for mass in (Q(1,4),Q(1,2),Q(3,8),Q(5,8),Q(1,8),Q(3,4)):
                v=residual(y,y,src,mass)
                if all(cone.certify(lift(x,h,v,r)) for x,h in ordered_roots()):
                    found=(sy,mass);break
            if found:break
        print(yy,found,flush=True)

def interval(left,right,ref,mass,source_visibility=Q(31,40)):
    from codex_round8_box import verify
    r=Q(423,500)
    src=atom(ref,ref**2,source_visibility)
    for a,b in ((left,left),(left,right),(right,right)):
        v=residual(a,b,src,mass)
        verify(a,b,r,evaluator=lambda x,h:lift(x,h,v,r))
    print('EXACT full radial transfer',left,right,ref,mass,source_visibility,flush=True)
