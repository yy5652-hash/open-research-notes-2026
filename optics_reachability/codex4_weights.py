"""Quadratic inversion of the generic rank-one column correction."""
from collections import Counter
from itertools import product

from flint import acb, acb_mat, acb_poly, arb, ctx

from codex2_tangent_boxes import det, herm, sqrt_pair, weierstrass
from codex4_routed import charts

ctx.prec = 320
EDGES = ((0,1),(1,2),(2,0))


def adjoint(M):
    return M.conjugate().transpose()


def matrix_data(rows):
    basis = acb_mat(rows[:3])
    inverse = basis.inv()
    return adjoint(inverse)*inverse, list(acb_mat([rows[3]])*inverse)


def quadratic(J, r):
    cycle = acb_poly([1])
    for i,j in EDGES:
        cycle *= acb_poly([J[i,j],-r[i].conjugate()*r[j]])
    # Its cubic coefficient is exactly -prod |r_i|^2, hence real.
    return [cycle[i].imag for i in range(3)]


def real_roots(coeffs):
    c,b,a = coeffs
    if a.contains(0):
        return None
    disc = b*b-4*a*c
    if disc < 0:
        return []
    if not disc > 0:
        return None
    return [(s*disc.sqrt()-b)/(2*a) for s in (-1,1)]


def rank_one(J,r,t):
    u,v,w = [J[i,j]-t*r[i].conjugate()*r[j] for i,j in EDGES]
    if (u*v*w).real < 0:
        return 'negative cycle', None
    a,b,c = map(abs,(u,v,w))
    if any(x.contains(0) for x in (a,b,c)):
        return 'possible zero edge',None
    R = acb_mat([[a*c/b,u,w.conjugate()],
                 [u.conjugate(),a*b/c,v],
                 [w,v.conjugate(),b*c/a]])
    weights = [(J[i,i]-t*abs(r[i])**2-R[i,i]).real for i in range(3)]
    if any(k < 0 for k in weights):
        return 'negative weight', None
    e = acb_mat([[weights[i]+t*r[i] for i in range(3)]])
    length = sum(abs(x)**2 for x in e)
    if length.contains(0):
        return 'possible zero mean', None
    aligned = R*length-adjoint(e)*e*sum(R[i,i] for i in range(3))
    if any(not z.contains(0) for z in aligned):
        return 'wrong mean direction',None
    return 'possible', (weights,R)


def identity(n):
    return acb_mat([[int(i==j) for j in range(n)] for i in range(n)])


def control():
    def reflection(values):
        col = acb_mat([[acb(x)] for x in values])
        return identity(5)-(col*adjoint(col))*acb(2/sum(abs(z)**2 for z in col))
    # This is exactly unitary by the Householder identity.
    U=reflection([1+2j,3,2-1j,1-1j,2])*reflection([3,2+1j,1,1+3j,-1j])
    samples=[([[U[i,j]/U[i,3] for j in range(3)] for i in range(4)],
              [abs(U[i,3])**2 for i in range(4)])]
    rows=[[acb(i) for i in row] for row in ((1,1,1),(1,-1,-1),(-1,1,-1),(1+2j,2-3j,3+1j))]
    samples.append((rows,[arb(1)/4]*3+[arb(0)]))
    for label,(rows,expected) in zip(('ordinary','routed'),samples,strict=True):
        J,r=matrix_data(rows)
        coeffs=quadratic(J,r)
        roots=real_roots(coeffs)
        assert roots is not None
        match=[w for w in roots if (w-expected[3]).contains(0)]
        assert len(match)==1
        state,data=rank_one(J,r,match[0])
        assert state=='possible' and data is not None
        weights,R=data
        assert all((found-known).contains(0) for found,known in zip(weights,expected[:3],strict=True))
        assert max(w.rad() for w in weights)<arb('1e-65')
        assert (R[0,0]*R[1,1]-R[0,1]*R[1,0]).contains(0)
        print(label,'control matched exact weight',expected[3].str(12))


def frame(raw,p):
    D,A,B=[raw[i:i+3] for i in (0,3,6)]
    md,ma,mb,ca,cb=raw[9:]
    if any(z.contains(0) for z in (ca,cb,ma,mb,det([D,A,B]))):
        return None
    c=cb/ca
    q=(md/ca-2*p)/(2*c)
    H=sqrt_pair(p*p-ma/ca)
    J=sqrt_pair(q*q-mb/cb)
    if H.contains(0) or J.contains(0):
        return None
    return [[factor*(d+slope*a) for d,a in zip(D,U)] for factor,slope,U in
            ((-2*H/c,p+H,A),(2*H/c,p-H,A),(-2*J,q+J,B),(2*J,q-J,B))]


def classify(rows):
    J,r=matrix_data(rows)
    roots=real_roots(quadratic(J,r))
    if roots is None:
        return 'unresolved quadratic'
    if not roots:
        return 'negative discriminant'
    states=[]
    for t in roots:
        if t < 0 or t*herm(rows[3],rows[3]).real > 1:
            states.append('outside weight interval')
        else:
            states.append(rank_one(J,r,t)[0])
    if any(label.startswith('possible') for label in states):
        return 'unresolved root'
    return 'both roots excluded'


def inverse_boxes():
    cols,roots=weierstrass()
    # Dyadic component radii. These test the whole continuously varying box.
    half=arb(2)**-40
    for t in range(3):
        _,_,forms,g,_=next(charts(cols,roots,t))
        counts=Counter()
        for xr,xi in product((-3,1,5),(-2,3)):
            x=acb(arb(arb(xr)/16,half),arb(arb(xi)/16,half))
            y=sqrt_pair(g(x))
            for sheet in (1,-1):
                raw=[a(x)+sheet*y*b(x) for a,b in forms]
                for pr,pi in product((-2,1,4),(-3,2)):
                    p=acb(arb(arb(pr)/8,half),arb(arb(pi)/8,half))
                    try:
                        rows=frame(raw,p)
                        label=classify(rows) if rows is not None else 'unresolved frame'
                    except (ValueError,ZeroDivisionError):
                        label='unresolved pivot'
                    counts[label]+=1
        print('type',t, dict(counts))


if __name__=='__main__':
    control()
    inverse_boxes()
