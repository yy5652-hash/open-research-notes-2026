"""Six-coordinate primal interpolation on the axis of a deleted ray."""
from fractions import Fraction as F
from math import sqrt
from scipy.optimize import linprog

def endpoint(y,r):
    a=(1-r)/3
    return (r,r*y,a,a*y*y,a,(r+a)*y*y)

def route(v,kind):
    u,k,a,b,c,d=v
    plane=1-u-2*a-b
    axis=1-2*c-d
    if kind=='axial':return (u,k,a,b+plane,c,d+axis)
    if kind=='planar':return (u,k,a+plane/2,b,c+axis/2,d)
    return v

def columns(refs):
    choices=[]
    def insert(name,row):
        for sign in (1,-1) if row[1] else (1,):
            for kind in ('tail','axial','planar'):
                v=route((row[0],sign*row[1],*row[2:]),kind)
                choices.append(((name,sign,kind),v))
    for y,r in refs:insert(('ref',y,r),endpoint(y,r))
    for plane in ('qubit','anti','tail','axial','planar'):
        q=F(81649,100000)
        if plane=='anti':q=-q
        u=q if plane in ('qubit','anti') else 0
        a=(1-u)/2 if u else F(1,2) if plane=='planar' else 0
        b=int(plane=='axial')
        for ax in ('tail','axial','planar'):
            c=F(1,2) if ax=='planar' else 0
            d=int(ax=='axial')
            insert((plane,ax),(u,0,a,b,c,d))
    return choices

def propose(y,refs):
    atoms=columns(refs)
    origin=endpoint(y,0);signal=[b-a for a,b in zip(origin,endpoint(y,1))]
    cols=[tuple(float(x) for x in v)+(1,) for _,v in atoms]
    cols.append(tuple(-float(x) for x in signal)+(0,))
    fit=linprog([0]*len(atoms)+[-1],A_eq=list(zip(*cols)),b_eq=list(origin)+[1],bounds=(0,1))
    assert fit.success
    return fit.x[-1],[(atoms[i][0],x) for i,x in enumerate(fit.x[:-1]) if x>1e-8]

if __name__=='__main__':
    for end in [False,True]:
        refs=[(1,.846),(sqrt(.77),.7932),(0,.7984)]
        if end:refs.append((sqrt(.4),67975/84006))
        for w in (.23,.27,.32,.39,.42,.45,.5,.555,.6):
            v,atoms=propose(sqrt(1-w),refs)
            print(end,w,round(v,7),atoms if w==.42 else '')

def functionals(xmax,base,grid):
    from math import pi,sin,cos
    # Six effect coefficients and a homogeneous mass coordinate.
    def add(a,b,k=1):return [v+k*w for v,w in zip(a,b)]
    rows=[]
    for j in range(grid+1):
        x=xmax*j/grid; z=1-x
        orth=[0,0,z,x,0,0,0]; pl=[z,0,z,x,0,0,0]; ax=[0,0,0,0,z,x,0]
        shift=[(base-1)*v/3 for v in add(add(orth,pl),ax)]
        rows.append(add(orth,shift))
        for k in range(2*grid):
            an=pi*k/(2*grid); co=cos(an); si=sin(an)
            vec=add([v*co**2 for v in pl],ax,si**2)
            vec[1]=2*si*co*sqrt(x*z)
            rows.append(add(vec,shift))
    plane=[-1,0,-2,-1,0,0,1]; axis=[0,0,0,0,-2,-1,1]
    shift=[(base-1)*(2*p+a)/3 for p,a in zip(plane,axis)]
    return rows+[add(plane,shift),add(axis,shift)]

def hybrid(y,refs,base=.7243,xmax=1.,grid=8):
    from numpy import asarray
    named=columns(refs)
    # Deduplicate identical reference columns before proposing weights.
    atoms={tuple(float(x) for x in v):name for name,v in named}
    vecs=list(atoms)
    origin=asarray(endpoint(y,0)+(1,)); signal=asarray(endpoint(y,1)+(1,))-origin
    rows=asarray(functionals(xmax,base,grid))
    matrix=asarray([v+(1,) for v in vecs]+[tuple(-signal)])
    system=(rows@matrix.T).tolist()+[[1]*len(vecs)+[0]]
    fit=linprog([0]*len(vecs)+[-1], A_ub=system,b_ub=list(rows@origin)+[1],bounds=(0,1))
    assert fit.success
    return fit.x[-1],[(atoms[v],x) for v,x in zip(vecs,fit.x) if x>1e-8]
