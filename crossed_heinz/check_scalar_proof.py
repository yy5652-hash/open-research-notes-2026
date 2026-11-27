# Check -<v,Ev> = 2<v,(f_s(A)+f_s(B))v>, f_s(x)=(x-s)(log x-log s), for eigenpairs (s,v) of S=(A+B)/2.
import numpy as np
rng=np.random.default_rng(1)
def mf(M,f):
    w,V=np.linalg.eigh(M); return (V*f(w))@V.conj().T
for _ in range(3):
    X=rng.standard_normal((3,3))+1j*rng.standard_normal((3,3)); Y=rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    A=X@X.conj().T+.1*np.eye(3); B=Y@Y.conj().T+.1*np.eye(3)
    E=-(mf(A,np.log)-mf(B,np.log))@(A-B); w,V=np.linalg.eigh((A+B)/2)
    for s,v in zip(w,V.T):
        f=lambda x:(x-s)*(np.log(x)-np.log(s))
        print(f'{(-v.conj()@E@v).real:.10f} {(2*v.conj()@(mf(A,f)+mf(B,f))@v).real:.10f}')
