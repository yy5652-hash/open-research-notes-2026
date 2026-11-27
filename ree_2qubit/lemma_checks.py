"""Numerical sanity checks of the lemmas in PROOF.md (float precision)."""
import numpy as np
from explore import ree_reduced
rng=np.random.default_rng(1)
def css(A1,A4,M):
    e,x=ree_reduced(A1,A4,M,starts=4)
    l1,a,b,c=x;r1=np.exp(l1);L=np.array([[np.exp(a),0],[c,np.exp(b)]]);N=L@L.T;y=N[0,1];r4=y*y/r1
    S=np.zeros((4,4));S[0,0]=r1;S[3,3]=r4;S[1:3,1:3]=N;return e,S/np.trace(S)
def rho(A1,A4,M):
    R=np.zeros((4,4));R[0,0]=A1;R[3,3]=A4;R[1:3,1:3]=M;return R
print("Chen class (A2=A3): commutator should be ~0")
for _ in range(3):
    A1,A4=rng.uniform(.02,.15,2);A=(1-A1-A4)/2;D=rng.uniform(np.sqrt(A1*A4)+.02,A*0.98)
    M=np.array([[A,D],[D,A]]);e,S=css(A1,A4,M);R=rho(A1,A4,M);print(' E_R=%.10f |[rho,sigma]|=%.2e'%(e,np.linalg.norm(R@S-S@R)))
print("generic single-coherence X (A2!=A3): commutator should be clearly nonzero")
for _ in range(3):
    A1,A4=rng.uniform(.02,.15,2);A2=rng.uniform(.2,.6)*(1-A1-A4);A3=1-A1-A4-A2;D=rng.uniform(np.sqrt(A1*A4)+.01,np.sqrt(A2*A3)*0.98)
    M=np.array([[A2,D],[D,A3]]);e,S=css(A1,A4,M);R=rho(A1,A4,M);print(' E_R=%.10f |[rho,sigma]|=%.2e'%(e,np.linalg.norm(R@S-S@R)))
print("Lemma: a 2-dim subspace of C^2xC^2 contains a product vector (random test)")
ok=True
for _ in range(200):
    v1,v2=rng.normal(size=(2,4))+1j*rng.normal(size=(2,4))
    # det of coefficient matrix of x v1 + v2 is quadratic in x
    A=v1.reshape(2,2);B=v2.reshape(2,2)
    c2=np.linalg.det(A);c0=np.linalg.det(B);c1=np.linalg.det(A+B)-c2-c0
    x=np.roots([c2,c1,c0])[0];ok&=abs(np.linalg.det(x*A+B))<1e-8
print(' all have product vector:',ok)
