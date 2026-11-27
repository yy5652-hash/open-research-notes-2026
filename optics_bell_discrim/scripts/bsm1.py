"""Implementation 1: amplitudes from the trilinear formula.
A_beta(e) for pattern e={j,k,l}: sum over which output photon came from the ancilla.
prob = |coef|^2 * e! where coef = coefficient of monomial c^e in B_beta(l)*l5/sqrt2."""
import numpy as np, itertools, math
from scipy.linalg import expm
from scipy.optimize import minimize

# Bell quadrics as symmetric matrices M (q(x)=x^T M x), normalised state q(a^dag)|0>/sqrt2
def bell_mats():
    Ms=[]
    for (i,j,k,l,s) in [(0,2,1,3,1),(0,2,1,3,-1),(0,3,1,2,1),(0,3,1,2,-1)]:
        M=np.zeros((5,5)); M[i,j]=M[j,i]=0.5; M[k,l]=M[l,k]=0.5*s; Ms.append(M)
    return np.array(Ms)
MS=bell_mats()
PATS=list(itertools.combinations_with_replacement(range(5),3))  # 35

def probs(U):
    """U[i,j]: a_i^dag = sum_j U[i,j] c_j^dag. returns P[e,beta]."""
    W=U  # column j = input-coordinate vector of output mode j
    t=U[4,:]
    out=np.zeros((len(PATS),4))
    for b in range(4):
        G=W.T@MS[b]@W   # G[j,k]=m_b(w_j,w_k)
        for n,(j,k,l) in enumerate(PATS):
            # coefficient of c_j c_k c_l in q(l)*l5/sqrt2 : symmetric tensor T_jkl * multinomial
            T=(G[j,k]*t[l]+G[j,l]*t[k]+G[k,l]*t[j])/3.0
            cnt=np.bincount([j,k,l],minlength=5)
            mult=math.factorial(3)/np.prod([math.factorial(c) for c in cnt])
            coef=T*mult/np.sqrt(2)
            out[n,b]=abs(coef)**2*np.prod([math.factorial(c) for c in cnt])
    return out

def psucc(U,tol=1e-9):
    P=probs(U); s=0.0
    for row in P:
        m=row.argmax()
        if np.all(np.delete(row,m)<tol): s+=row[m]
    return s/4

def U_from(x):
    H=np.zeros((5,5),complex); iu=np.triu_indices(5,1)
    H[np.diag_indices(5)]=x[:5]
    H[iu]=x[5:15]+1j*x[15:25]; H=H+np.triu(H,1).conj().T
    return expm(1j*H)

def fom(x):
    P=probs(U_from(x))
    return np.sum(P.sum(1)-2*P.max(1))/4   # = -Psucc when exact

if __name__=="__main__":
    # sanity: total prob per Bell state = 1
    rng=np.random.default_rng(0)
    U=U_from(rng.normal(size=25)); print("norm check",probs(U).sum(0))
    # BM scheme: 50:50 between modes(1,3)? test identity-ish known 1/2 scheme
