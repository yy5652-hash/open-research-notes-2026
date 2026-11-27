"""Check Astra's claim: a PSD two-qubit sigma with kernel |00> and (sigma^Gamma)_{00,00}=0 -> sigma_{01,10}=0 needed for PPT,
and then sigma^Gamma has the same spectrum as sigma (rank 3, kernel |00>)."""
import numpy as np
rng=np.random.default_rng(5)
def PT(X):
    Y=np.zeros_like(X)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2): Y[2*a+b,2*c+d]=X[2*a+d,2*c+b]
    return Y
worst=0
for _ in range(1000):
    G=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); S3=G@G.conj().T
    S3[0,1]=S3[1,0]=0   # sigma_{01,10}=0 (basis 01,10,11)
    w=np.linalg.eigvalsh(S3)
    if w.min()<=0: continue
    S=np.zeros((4,4),complex); S[1:,1:]=S3
    worst=max(worst,np.abs(np.sort(np.linalg.eigvalsh(S))-np.sort(np.linalg.eigvalsh(PT(S)))).max())
print('max spectrum difference sigma vs sigma^Gamma:',worst)
