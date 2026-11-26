"""Six exact product-vector inequalities bound the seven-parameter construction."""
from codex_round3_protocol import Mat, Q, I, trace

CUTS = (
    ((-600734,-185107,442229,-562820,-259140,159272),(-292021,-131135,-493873,155934,-719773,-333509),(-292021,-131135,-493873,155934,-719773,-333509),(716575,0,51117,-438757,-506881,185666)),
    ((918300,-300630,162616,199756,0,0),(537676,32693,829653,146669,0,0),(-492580,-566645,395748,528831,0,0),(-230535,0,428756,873511,0,0)),
    ((-442312,0,-602443,0,-664396,0),(176127,0,964715,0,-195716,0),(-887123,0,248743,0,388767,0),(-48084,0,-901538,0,430019,0)),
    ((-982395,0,-81566,0,-168070,0),(737406,0,-398840,0,-545123,0),(-705152,0,-485753,0,516532,0),(-558284,0,-34475,0,828933,0)),
    ((-364083,235343,-773229,462789,0,0),(-770241,-19979,59568,-634651,0,0),(467851,493961,281821,-676532,0,0),(-883523,0,468353,-5711,0,0)),
    ((-512990,0,333655,0,-790895,0),(817435,0,-575936,0,9868,0),(95929,0,-959171,0,266060,0),(418446,0,-894888,0,-155171,0)),
)


def projector(v):
    u=Mat([[v[i-i%2],-v[i+1]] if i%2==0 else [v[i],v[i-1]] for i in range(6)])
    return u*u.transpose()/sum(t*t for t in v)


def cut(a,b,c,test):
    rows=[]
    for u,v,w in ((a,b,c),(b,c,a),(c,a,b)):
        words=[u,(v*w+w*v)/2,trace(v*w)*u,(v*u*w+w*u*v)/2]
        rows.append([trace(test*x)-trace(x)/3 for x in words])
    return [Q(1,3),trace(a*b+b*c+c*a)/3,trace(a*(b*c+c*b))/6,
            *[(2*x-y-z)/3 for x,y,z in zip(*rows)]]


def bound(rows):
    normal=[1,1,Q(1,9),0,0,0,0]
    objective=Mat([[q] for q in [0,0,0,Q(2,3),-Q(2,9),Q(2,9),0]])
    equations=Mat([normal,*[[-x for x in row] for row in rows]]).transpose()
    sol=equations.solve(objective)
    assert equations*sol==objective and all(v>0 for v in sol.entries()[1:])
    return sol[0,0]


def eisenstein_ray(v):
    # a + i sqrt(3) b acts on the rational basis (1, i sqrt(3)).
    norm=sum(a*a+3*b*b for a,b in v)
    p=Mat(6,6)
    for i,(a,b) in enumerate(v):
        for j,(c,d) in enumerate(v):
            r,s=Q(a*c+3*b*d,norm),Q(b*c-a*d,norm)
            p[2*i,2*j],p[2*i,2*j+1]=r,-3*s
            p[2*i+1,2*j],p[2*i+1,2*j+1]=s,r
    assert p*p==p and trace(p)==1
    return p


def hesse_bound():
    rays=[]
    for shift in range(3):
        for last in ((-2,0),(1,-1),(1,1)):
            v=[(0,0),(2,0),last]
            rays.append(eisenstein_ray(v[-shift:]+v[:-shift]))
    points=[
      ((7,2,3),(4082483,0,-2041241,2041241,-8164966,0)),
      ((0,0,0),(10000000,0,0,0,0,0)),
      ((5,3,3),(0,0,-9278133,-2153775,0,0)),
      ((4,0,0),(1750020,0,3890876,3890876,-3015866,-3015866)),
      ((4,6,7),(-7823081,0,2692309,2692309,1565670,1565670)),
      ((7,4,5),(-7830520,0,1567710,-1567710,-5371414,0))]
    rows=[]
    for (i,j,k),coords in points:
        if i==j==k:
            rows.append([1,3,1,0,0,0,0]) # combined branch mass
        else:
            assert i!=j and i!=k
            test=eisenstein_ray(list(zip(coords[::2],coords[1::2])))
            rows.append(cut(rays[i],rays[j],rays[k],test))
    return bound(rows)


if __name__=='__main__':
    universal=bound([cut(*map(projector,values)) for values in CUTS])
    assert Q(659,1000)<universal<Q(65955,100000)
    assert hesse_bound()<Q(694,1000)
    print('EXACT seven-parameter ceiling < 0.65955; Hesse-only ceiling < 0.694')
