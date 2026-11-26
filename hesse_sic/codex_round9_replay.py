"""Independent exact checks of the geometry, the complex minors and a clipping example."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from codex_round9_axis import core, heavy, rotation_controls
from codex_round9_cone import EYE, positive
from codex_round9_pair import controls, target
from codex_round9_planes import Polytope, dot


def determinant(matrix):
    a=[row[:] for row in matrix]
    prev=sign=1
    for i in range(len(a)-1):
        pivot=next((j for j in range(i,len(a)) if a[j][i]),None)
        if pivot is None:
            return 0
        if pivot!=i:
            a[pivot],a[i]=a[i],a[pivot]
            sign=-sign
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                n=a[j][k]*a[i][i]-a[j][i]*a[i][k]
                assert n%prev==0
                a[j][k]=n//prev
        prev=a[i][i]
    return sign*a[-1][-1]


def independent_positive(h):
    a,b,c,x,y,u,v,s,t=h
    re=[[a,x,u],[x,b,s],[u,s,c]]
    im=[[0,y,v],[-y,0,t],[-v,-t,0]]
    real=[[re[i][j] for j in range(3)]+[-3*im[i][j] for j in range(3)] for i in range(3)]
    real += [[3*im[i][j] for j in range(3)]+[3*re[i][j] for j in range(3)] for i in range(3)]
    return all(determinant([r[:k] for r in real[:k]])>0 for k in range(1,7))


def weighted_controls(l,r,s):
    weights=[comb(4,k)*s**k*(1-s)**(4-k) for k in range(5)]
    # Independently multiply four affine endpoint arguments to obtain polar monomials.
    masses=[]
    for k in range(5):
        args=[l]*(4-k)+[r]*k
        from itertools import combinations
        m2=sum(i*j for i,j in combinations(args,2))/6
        prod=args[0]*args[1]*args[2]*args[3]
        masses.append(1+2*m2+prod)
    total=sum(w*m for w,m in zip(weights,masses))
    x=l+(r-l)*s
    assert total==(1+x*x)**2
    return x,[w*m/total for w,m in zip(weights,masses)]


def check():
    rng=Random(9009)
    rows=[tuple(rng.randrange(-6,7) for _ in range(9)) for _ in range(128)]
    rows += [tuple(x+(20 if j<3 else 0) for j,x in enumerate(h)) for h in rows]
    rows.extend([EYE,(1,1,1,1,0,0,0,0,0)])
    assert all(positive(h)==independent_positive(h) for h in rows)
    iv=(F(1,11),F(3,7))
    x,ws=weighted_controls(*iv,F(3,8))
    a,b=2*x/(1+x*x),(1-x*x)/(1+x*x)
    fc=controls(*iv)
    assert [sum(w*k[i] for w,k in zip(ws,fc)) for i in range(3)]==[a,a*a,b]
    rc=rotation_controls(*iv)
    for i,j in rc[0]:
        assert sum(w*k[i,j] for w,k in zip(ws,rc))==a**i*b**j
    # Separately form real Euler columns, their filtered outer products and the white admixture.
    z=F(1,6)
    d,e=2*z/(1+z*z),(1-z*z)/(1+z*z)
    cols=((b,0,a),(-a*d,e,b*d),(-a*e,-d,b*e))
    y,t=F(2,5),F(1983,2500)
    got=core(rotation_controls(x,x)[0],rotation_controls(z,z)[0],y,y*y,t)
    for col,h in zip(cols,got):
        f=(y*col[0],y*col[1],col[2])
        g=[t*i*i+(1-t)*sum(j*j for j in f)/3 for i in f]
        g += [t*f[0]*f[1],0,t*f[0]*f[2],0,t*f[1]*f[2],0]
        assert tuple(g)==h
    pair=heavy(1-y*y,(F(0),F(1,2),F(1,2)),t)
    assert tuple(map(sum,zip(*(got+pair))))==EYE
    fourier=target((a,a*a,b),(d,d*d,e),(F(0),1,0),F(1))
    assert tuple(map(sum,zip(*fourier)))==EYE
    assert fourier[3][3]==b*e/2 and fourier[4][3]==-b*e/2
    assert fourier[2][4]==-fourier[1][4] and fourier[1][4]==-a*d/6
    poly=Polytope([(F(0),F(1))]*3)
    poly.clip((-1,1,1,1))
    poly.clip((3,-2,-2,-2))
    expected={(1,1,0,0),(1,0,1,0),(1,0,0,1)}
    expected.update((2,)+p for p in product((0,1,2),repeat=3) if sorted(p)==[0,1,2])
    assert set(poly.vertices)==expected
    assert all(dot(v,h)>=0 for v in expected for h in poly.facets)
    print('258 realification comparisons; rational polar, Euler, Fourier and clipping checks passed')


if __name__=='__main__':
    check()
