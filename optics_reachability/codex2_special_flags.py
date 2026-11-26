"""Verify the noncollision configurations for which every opposite orbit contains a flex."""
from itertools import combinations, product
from flint import acb_poly
from codex2_zero_herald import setup
from codex2_tangent_boxes import E, ONE, ZERO, cross, det, dot, herm, lin, polar, sqrt_pair, tri


def line(a,b):
    L=cross(a,b)
    c=max(L,key=lambda v:float(abs(v).lower()))
    assert not c.contains(0)
    return [u/c for u in L]


def weighted_rows(L):
    out=[]
    for i,side in enumerate(L):
        # Choose a point on this side away from its three intersections.
        for pole in E+[[ONE,ONE,ONE],[ONE,2*ONE,3*ONE]]:
            p=cross(side,pole)
            den=ONE
            for j,row in enumerate(L):
                if j!=i:
                    den*=dot(row,p)
            if not den.contains(0):
                c=tri(p,p,p)/den
                assert not c.contains(0)
                out.append([t/c for t in side])
                break
        else:
            raise ArithmeticError('need another evaluation point')
    return out


def exclude(rows):
    h=[[herm(r,s) for s in rows] for r in rows]
    for i,j,k in combinations(range(4),3):
        v,w,u=h[i][j],h[i][k],h[j][k]
        assert not ((v-w).contains(0) and (v-u).contains(0) and v.imag.contains(0) and not v.real>0)
    ab=[]
    for i,j in combinations(range(4),2):
        k,l=[k for k in range(4) if k not in (i,j)]
        ab.append((h[i][k]*h[j][l]-h[i][l]*h[j][k],h[i][k]+h[j][l]-h[i][l]-h[j][k]))
    assert any(not (a*d-b*c).contains(0) for (a,b),(c,d) in combinations(ab,2))


def main():
    for ti,(a,b,C) in enumerate(setup()):
        pts=[(C[1],C[2])]
        # Division polynomial psi_3 for y^2=x^3+a*x^2+b*x.
        for x in acb_poly([-b*b,0,6*b,4*a,3]).roots(tol=1e-24):
            y=sqrt_pair(x*(x*x+a*x+b))
            assert not y.contains(0)
            pts.extend((lin(C,[x,s*y,ONE]),lin(C,[b*x,-s*b*y,x*x])) for s in (1,-1))
        assert len(pts)==9
        # Independent direct check of the modular triple-collision obstruction.
        # The secant is tangent at the translate of the flex.
        for p,q in pts:
            D=line(p,q)
            fq=polar(q,q)
            assert all(z.contains(0) for z in cross(D,fq))
            assert not herm(D,polar(p,p)).contains(0)
        num=0
        for t in combinations(pts,3):
            if not det([p for p,q in t]).contains(0):
                continue
            lines=[]
            for i,j in product(range(2),repeat=2):
                L=line(t[0][i],t[1][j])
                assert dot(L,t[2][i^j]).contains(0)
                lines.append(L)
            exclude(weighted_rows(lines))
            num+=1
        assert num==12
        print('torsion type',ti,'all-flex triples checked',num,'ordinary and four routed choices excluded; 9 triple-side flags excluded')


if __name__=='__main__':
    main()
