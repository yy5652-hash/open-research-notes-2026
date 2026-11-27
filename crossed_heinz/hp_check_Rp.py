# 50-digit check of Astra Lemma-2 candidate violation: ||R_p||_op > ||A+B||_op, R_p = X_p(A,B)+X_p(B,A),
# (1-p) A X + p X B = A B. Implementation 1: mpmath, vectorised Kronecker solve. Implementation 2: eigenbasis
# multiplier formula X = sum_ij ab/((1-p)a+pb) P_i A? (see below). Also evaluates C_t for the same pair (Tian-Xu check).
import numpy as np, mpmath as mp
mp.mp.dps=50
x=np.load('lemma2_best_k1.npy')
X=(x[:9]+1j*x[9:18]).reshape(3,3); Y=(x[18:27]+1j*x[27:36]).reshape(3,3)
# exact rationalisation of the data (rounded to 1e-15) so both implementations use the same matrices
def rat(z): return mp.mpc(mp.mpf(round(z.real*10**15))/10**15, mp.mpf(round(z.imag*10**15))/10**15)
Xm=mp.matrix([[rat(X[i,j]) for j in range(3)] for i in range(3)]); Ym=mp.matrix([[rat(Y[i,j]) for j in range(3)] for i in range(3)])
A=Xm*Xm.H+mp.mpf('1e-8')*mp.eye(3); B=Ym*Ym.H+mp.mpf('1e-8')*mp.eye(3)
s=sum(A[i,i]+B[i,i] for i in range(3)).real; A=A/s; B=B/s
p=mp.mpf(0.5)/(1+mp.exp(-mp.mpf(x[36])))
def kron(M,N):
    K=mp.matrix(9,9)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for l in range(3): K[3*i+k,3*j+l]=M[i,j]*N[k,l]
    return K
def sylv1(A,B,p):  # (1-p)AX + pXB = AB ; vec row-major: (A (x) I) + (I (x) B^T)
    I=mp.eye(3); K=(1-p)*kron(A,I)+p*kron(I,B.T); rhs=A*B
    v=mp.lu_solve(K,mp.matrix([rhs[i,j] for i in range(3) for j in range(3)]))
    return mp.matrix([[v[3*i+j] for j in range(3)] for i in range(3)])
def sylv2(A,B,p):  # eigen-multiplier: A=U a U*, B=V b V*; X = U [ (U*ABV)_ij /((1-p)a_i+p b_j) ] V*
    a,U=mp.eighe(A) if hasattr(mp,'eighe') else mp.eigh(A); b,V=mp.eigh(B)
    M=U.H*A*B*V
    Z=mp.matrix(3,3)
    for i in range(3):
        for j in range(3): Z[i,j]=M[i,j]/((1-p)*a[i]+p*b[j])
    return U*Z*V.H
def opn(M): return max(mp.svd_c(M,compute_uv=False))
def lmax(H): return max(mp.eigh(H)[0])
H=A+B
for name,f in [('kron',sylv1),('eigen',sylv2)]:
    R=f(A,B,p)+f(B,A,p)
    print(name,'p=',mp.nstr(p,6),'||R_p||/||A+B|| =',mp.nstr(opn(R)/lmax(H),30))
def mpow(M,e):
    w,V=mp.eigh(M); return V*mp.diag([wi**e for wi in w])*V.H
for t in ['1e-7','0.001','0.01','0.1']:
    t=mp.mpf(t); C=mpow(A,t)*mpow(B,1-t)+mpow(B,t)*mpow(A,1-t)
    print('C_t check t=',mp.nstr(t,3),'||C_t||/||A+B|| =',mp.nstr(opn(C)/lmax(H),25))
print('eig A',[mp.nstr(v,5) for v in mp.eigh(A)[0]],'eig B',[mp.nstr(v,5) for v in mp.eigh(B)[0]])
