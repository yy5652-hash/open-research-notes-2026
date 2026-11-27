# Check: d/dt C_t at t=0 equals -(logA-logB)(A-B) (finite difference), and
# Re tr(P (logA-logB)(A-B)) = 4 int_0^inf tr(P T_u^2 (I-T_u^2)^{-1}) du >= 0 for spectral projections P of A+B.
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(0)
def mf(M,f):
    w,V=np.linalg.eigh(M); return (V*f(w))@V.conj().T
for trial in range(5):
    X=rng.standard_normal((3,3))+1j*rng.standard_normal((3,3)); Y=rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    A=X@X.conj().T+0.05*np.eye(3); B=Y@Y.conj().T+0.05*np.eye(3)
    G=-(mf(A,np.log)-mf(B,np.log))@(A-B)
    h=1e-6; Ct=mf(A,lambda w:w**h)@mf(B,lambda w:w**(1-h))+mf(B,lambda w:w**h)@mf(A,lambda w:w**(1-h))
    fd=(Ct-(A+B))/h
    S=(A+B)/2; D=(A-B)/2; w,V=np.linalg.eigh(S); P=V[:,1:]@V[:,1:].conj().T
    def integrand(u):
        Wi=mf(S+u*np.eye(3),lambda x:x**-0.5); T=Wi@D@Wi; T2=T@T
        return np.trace(P@T2@np.linalg.inv(np.eye(3)-T2)).real
    I=4*quad(integrand,0,np.inf,limit=200)[0]
    print(f'fd err {np.abs(fd-G).max():.1e}  -Re tr(P2 G)={-np.trace(P@G).real:.10f}  integral={I:.10f}')
