# Complete the T5 relaxation: given phi_b (4 conclusive degenerate quadrics, orthonormal after scaling),
# find an orthonormal basis of the 6-dim complement made of degenerate quadrics. Full 10-dim Bombieri coords.
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm, null_space
import relax_joint as R
# 10-dim Bombieri-orthonormal coords: [Bell b0..b3, Bperp z0..z5]; quadric matrix from coords
c=R.c; s2=R.s2
def qmat(v):
    M=sum(v[b]*R.mat(b,np.zeros(6)) for b in range(4))/1.0
    z=v[4:]; Mz=R.mat(0,z)-R.mat(0,np.zeros(6)); return M+Mz
best=None
for s in range(40):
    x0=np.random.default_rng(s).normal(size=48)*0.5
    r=R.minimize(lambda x:np.sum([np.vdot(z,z).real for z in R.unpack(x)]),x0,constraints=[{'type':'eq','fun':R.cons}],method='SLSQP',options={'maxiter':1000})
    if np.abs(R.cons(r.x)).max()<1e-9: best=r.x; break
Z=R.unpack(best); phis=[]
for b in range(4):
    v=np.zeros(10,complex); v[b]=1; v[4:]=Z[b]; phis.append(v/np.linalg.norm(v))
Phi=np.array(phis).T
print("phi orthonormal err",np.abs(Phi.conj().T@Phi-np.eye(4)).max(),"Bell fractions",[abs(p[i])**2 for i,p in enumerate(phis)])
S=null_space(Phi.conj().T)  # 10x6
iu=np.triu_indices(6,1)
def Ufrom(x):
    H=np.zeros((6,6),complex);H[np.diag_indices(6)]=x[:6];H[iu]=x[6:21]+1j*x[21:36];H=H+np.triu(H,1).conj().T;return expm(1j*H)
def cons(x):
    V=S@Ufrom(x); out=[]
    for k in range(6):
        d=np.linalg.det(qmat(V[:,k])); out+=[d.real,d.imag]
    return np.array(out)
ok=False
for s in range(50):
    x0=np.random.default_rng(100+s).normal(size=36)
    r=minimize(lambda x:np.sum(cons(x)**2),x0,method='BFGS',options={'gtol':1e-14,'maxiter':5000})
    if np.abs(cons(r.x)).max()<1e-9: ok=True; break
print("orthonormal degenerate completion found:",ok, "max|det|",np.abs(cons(r.x)).max())
if ok:
    V=S@Ufrom(r.x); POVM=Phi@Phi.conj().T+V@V.conj().T
    print("POVM sum = I err",np.abs(POVM-np.eye(10)).max(),"; relaxed Psucc =",np.mean([abs(p[i])**2 for i,p in enumerate(phis)]))
