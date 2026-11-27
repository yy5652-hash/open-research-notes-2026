# Brute-force check of inequality (7): over all 'compatible' configurations of the 7 non-null D,D-sector patterns
# (same label => proportional F; different labels => det-polar-orthogonal), max of sum |det F| over the simplex.
import numpy as np, itertools, math
from scipy.optimize import minimize
pats=[(0,0,1),(0,0,2),(1,1,0),(1,1,2),(2,2,0),(2,2,1),(0,1,2)]
def Fs(th):
    t=np.array([np.cos(th[0])*np.cos(th[1]),np.cos(th[0])*np.sin(th[1]),np.sin(th[0])])
    V=np.linalg.svd(t.reshape(1,3))[2][1:3]; out=[]
    for e in pats:
        F=np.zeros((2,2))
        for (p,q,m) in itertools.permutations(e): F+=t[m]*np.outer(V[:,p],V[:,q])
        fac=np.prod([math.factorial(c) for c in np.bincount(np.array(e),minlength=3)])
        out.append(F/np.sqrt(fac))   # = A_D^{-1} M B_D^{-T} convention (checked against verify_s3: det matches (9))
    return out
vec=lambda F:np.array([F[0,0],F[1,1],F[0,1]])
g=lambda F,G:(F[0,0]*G[1,1]+F[1,1]*G[0,0]-2*F[0,1]*G[0,1])/2
def partitions(seq):
    if not seq: yield []; return
    first,rest=seq[0],seq[1:]
    for p in partitions(rest):
        for i in range(len(p)): yield p[:i]+[[first]+p[i]]+p[i+1:]
        yield [[first]]+p
# sanity on (9)
th=np.array([0.4,0.7]); F=Fs(th); t=np.array([np.cos(.4)*np.cos(.7),np.cos(.4)*np.sin(.7),np.sin(.4)]); s=t**2
print("det F_001 vs -2 s0 s2:",np.linalg.det(F[0]),-2*s[0]*s[2]," det F_012 vs 1-2S:",np.linalg.det(F[6]),1-2*np.sum(s**2))
feas=[]; best=(0,None); rng=np.random.default_rng(0); count=0
for k in range(1,8):
    for sub in itertools.combinations(range(7),k):
        for part in partitions(list(sub)):
            if len(part)>3: continue   # signature (1,2): at most 3 mutually orthogonal non-null lines
            if k<=2 and len(part)==k: continue  # handled analytically (<=1 trivially); still include? keep small
            def res(th):
                F=Fs(th); r=[]
                for cl in part:
                    for a,b in itertools.combinations(cl,2): r+=list(np.cross(vec(F[a]),vec(F[b])))
                for c1,c2 in itertools.combinations(part,2): r.append(g(F[c1[0]],F[c2[0]]))
                return np.array(r) if r else np.zeros(1)
            w=lambda th:sum(abs(np.linalg.det(Fs(th)[i])) for i in sub)
            for st in range(6):
                x0=rng.uniform([0,0],[np.pi/2,np.pi/2]); count+=1
                for mu in [1e2,1e4,1e6]:
                    x0=minimize(lambda th:-w(th)+mu*np.sum(res(th)**2),x0,bounds=[(0,np.pi/2)]*2,method='L-BFGS-B').x
                xr=minimize(lambda th:np.sum(res(th)**2),x0,bounds=[(0,np.pi/2)]*2,method='L-BFGS-B',options={'ftol':1e-30,'gtol':1e-16}).x
                if np.abs(res(xr)).max()<1e-8 and min(abs(np.linalg.det(Fs(xr)[i])) for i in sub)>1e-6:
                    val=w(xr); feas.append((val,sub,part))
                    if val>best[0]+1e-9: best=(val,(sub,part,xr))
print("runs",count," feasible found",len(feas)," max compatible weight:",best[0]); print(best[1])
feas.sort(reverse=True); print(feas[:8])
