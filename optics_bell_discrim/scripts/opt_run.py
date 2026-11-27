"""Multistart local optimisation of Olivo-Grosshans figure of merit f(U)=sum_e(sum_b p - 2 max p)/4 over U(5).
Vectorised implementation 1. Logs to ../runs/opt_<seed>.log, saves best U."""
import numpy as np, itertools, math, sys, time, json, os
from scipy.linalg import expm
from scipy.optimize import minimize
sys.path.insert(0,os.path.dirname(__file__)); import bsm1
PATS=bsm1.PATS
J=np.array([p[0] for p in PATS]);K=np.array([p[1] for p in PATS]);L=np.array([p[2] for p in PATS])
FAC=np.array([np.prod([math.factorial(c) for c in np.bincount(p,minlength=5)]) for p in PATS],float)
MULT=6.0/FAC
def probs(U):
    t=U[4]; G=np.einsum('ij,bik,kl->bjl',U,bsm1.MS,U)  # G[b,j,k]
    T=(G[:,J,K]*t[L]+G[:,J,L]*t[K]+G[:,K,L]*t[J])/3.0
    coef=T*MULT/np.sqrt(2)
    return (np.abs(coef)**2*FAC).T
iu=np.triu_indices(5,1)
def U_from(x):
    H=np.zeros((5,5),complex); H[np.diag_indices(5)]=x[:5]; H[iu]=x[5:15]+1j*x[15:25]
    H=H+np.triu(H,1).conj().T; return expm(1j*H)
def fom(x):
    P=probs(U_from(x)); return np.sum(P.sum(1)-2*P.max(1))/4
def psucc(P,tol):
    s=0
    for r in P:
        m=r.argmax()
        if np.all(np.delete(r,m)<tol): s+=r[m]
    return s/4
if __name__=="__main__":
    seed=int(sys.argv[1]); nstart=int(sys.argv[2]); tmax=float(sys.argv[3])
    rng=np.random.default_rng(seed); os.makedirs('../runs',exist_ok=True)
    log=open(f'../runs/opt_{seed}.log','a'); best=-1; t0=time.time(); hist=[]
    for it in range(nstart):
        if time.time()-t0>tmax: break
        x0=rng.normal(size=25)*np.pi
        r=minimize(fom,x0,method='BFGS',options={'gtol':1e-10,'maxiter':4000})
        U=U_from(r.x); P=probs(U); ps=psucc(P,1e-8); hist.append((-r.fun,ps))
        log.write(json.dumps({'it':it,'fom':-r.fun,'ps1e-8':ps,'ps1e-5':psucc(P,1e-5)})+'\n'); log.flush()
        if -r.fun>best:
            best=-r.fun; np.save(f'../runs/bestU_{seed}.npy',U)
    hist=np.array(hist)
    log.write(json.dumps({'done':len(hist),'max_fom':float(hist[:,0].max()),'max_ps':float(hist[:,1].max())})+'\n')
