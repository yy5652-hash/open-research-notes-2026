# Relaxation: POVM on Sym^2(C^4) whose elements are degenerate quadrics (det=0), ignoring linear-optics joint structure.
# Look for 4 vectors phi_b = b_b + n_b (n_b in Bperp, Bombieri-orthonormal coords) with det=0, pairwise orthogonal n_b.
import numpy as np
from scipy.optimize import minimize
# coordinates: Bperp basis (Bombieri-normalised): x1^2/√2, x2^2/√2, x3^2/√2, x4^2/√2, x1x2, x3x4
c=1/(2*np.sqrt(2)); s2=np.sqrt(2)
bell=[(0,2,1,3,1),(0,2,1,3,-1),(0,3,1,2,1),(0,3,1,2,-1)]
def mat(b,z):
    i,j,k,l,sg=bell[b]; M=np.zeros((4,4),complex)
    M[i,j]=M[j,i]=c; M[k,l]=M[l,k]=sg*c
    for q in range(4): M[q,q]+=z[q]/s2
    M[0,1]+=z[4]/2; M[1,0]+=z[4]/2; M[2,3]+=z[5]/2; M[3,2]+=z[5]/2
    return M
def unpack(x): return [x[12*b:12*b+6]+1j*x[12*b+6:12*b+12] for b in range(4)]
def obj(x): return max(np.vdot(z,z).real for z in unpack(x))
def cons(x):
    Z=unpack(x); out=[]
    for b in range(4):
        d=np.linalg.det(mat(b,Z[b])); out+=[d.real,d.imag]
    for a in range(4):
        for b in range(a+1,4):
            ip=np.vdot(Z[a],Z[b]); out+=[ip.real,ip.imag]
    return np.array(out)
if __name__=='__main__':
  best=9
  for s in range(60):
      x0=np.random.default_rng(s).normal(size=48)*0.5
      r=minimize(lambda x:np.sum([np.vdot(z,z).real for z in unpack(x)]),x0,constraints=[{'type':'eq','fun':cons}],method='SLSQP',options={'maxiter':1000})
      if np.abs(cons(r.x)).max()<1e-9: best=min(best,obj(r.x))
  print("max ||n_b||^2 =",best,"-> relaxed P_succ >= 1/(1+that) =",1/(1+best),"(if remainder decomposes)")
