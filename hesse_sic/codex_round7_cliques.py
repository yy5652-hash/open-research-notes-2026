"""Heavy-label binary exchange and classical redistribution from lighter outputs."""
from fractions import Fraction as F
from codex_round7_exchange import C,BASE,Q0,Q1,B0,C1,LINES
import numpy as np

def lower_hull(x,y,mean):
    if len(x)==1 or x[-1]-x[0]<1e-13:return float(min(y)),0.
    stack=[]
    for i in range(len(x)):
        while len(stack)>1:
            a,b=stack[-2:]
            if (y[b]-y[a])*(x[i]-x[b])<(y[i]-y[b])*(x[b]-x[a]):break
            stack.pop()
        stack.append(i)
    j=max(0,min(len(stack)-2,np.searchsorted(x[stack],mean)-1))
    a,b=stack[j:j+2]
    slope=(y[b]-y[a])/(x[b]-x[a])
    return y[a]+slope*(mean-x[a]),slope

def group_scores(t,n,l,L,z,heavy,p):
    # The paired amount can be chosen below the group cutoff in later certificates.
    c,b0,q0,c1,base=map(float,(C,B0,Q0,C1,BASE))
    H=1-L
    k=n-l
    if heavy:
        lightloss=p*L-L*L/l if l else 0.
        otherloss=(k-1)*np.where(p<2*z,z*(p-z),p*p/4)
        loss=lightloss+otherloss
    else:loss=(l-1)*p*p/4
    reserves=[]
    for A,B in LINES:
        a,b=float(A),float(B)
        reserve=p*p*float(Q0+Q1)+3*base*p*(1-p)+3*(a*(p*(1-p)-loss)-b*p*(1/3-p))
        if heavy:
            reserve+=3*z*((q0-base-a)*(H-p)-(q0-c1-b)*(1/3-p))
        reserves.append(reserve)
    A=np.max(reserves,axis=0)
    d=A-(1-c/t)
    if heavy:d-=z*b0*(L/c+H/t)
    else:d*=1-z*b0*H/c
    return p*(d+3*t/(1-t)*np.minimum(0.,d))

def float_cell(t,n,l,L,z,size=65):
    k=n-l
    total=0
    slopes=[]
    for m,S,lo,hi,heavy in ((l,L,0.,z,False),(k,1-L,z,1/3,True)):
        if not m:slopes.append(0);continue
        left=max(lo,S-(m-1)*hi)
        right=min(hi,S-(m-1)*lo)
        x=np.linspace(left,right,size) if right-left>1e-12 else np.array([S/m])
        y=group_scores(t,n,l,L,z,heavy,x)
        g,slope=lower_hull(x,y,S/m)
        total+=m*g
        slopes.append(slope)
    return total,slopes

def explore(n,z,t):
    worst=(10.,0,0)
    for l in range(n):
        k=n-l
        lo=max(0,1-k/3)
        hi=min(l*z,1-k*z)
        if lo>hi+1e-12:continue
        for L in np.linspace(lo,hi,17):
            gap,_=float_cell(t,n,l,L,z)
            worst=min(worst,(gap,l,L))
    return worst

if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):
        best=(0,0)
        for j in range(3, int(100/n)+1):
            u=j/100
            lo,hi=.65,.79
            for _ in range(12):
                t=(lo+hi)/2
                if explore(n,u,t)[0]>=0:lo=t
                else:hi=t
            best=max(best,(lo,u))
        print(n,best,flush=True)
