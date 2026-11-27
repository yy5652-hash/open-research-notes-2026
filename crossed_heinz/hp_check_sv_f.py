# (f_s variant, t plays the role of s) 50-digit check of the s_j(C_t) <= lambda_j(A+B) search optimum (sv_entry_f_j*.npy); data rationalised.
import numpy as np, mpmath as mp, sys, json
mp.mp.dps=50
j=int(sys.argv[1]); x=np.load(f'sv_entry_f_j{j}.npy')
from scipy.linalg import expm
def herm(v):
    H=np.zeros((3,3),complex); iu=np.triu_indices(3,1)
    H[iu]=v[:3]+1j*v[3:6]; H=H+H.conj().T; H[np.diag_indices(3)]=v[6:9]; return H
U=expm(1j*herm(x[0:9])); V=expm(1j*herm(x[9:18]))
a=np.exp(np.clip(x[18:21],-60,5)); b=np.exp(np.clip(x[21:24],-60,5)); a[x[18:21]<=-60]=0; b[x[21:24]<=-60]=0
t=0.25/(1+np.exp(-x[24]))
print('t',t,'a',a,'b',b)
# rational data: A = Xa Xa^*, with Xa = U diag(sqrt a) rounded to 1e-20 relative is too crude for tiny eigenvalues,
# so build A, B in mp from U, V rounded entries re-orthonormalised by mp QR, and exact eigenvalues a, b.
def mpU(W):
    M=mp.matrix([[mp.mpc(mp.mpf(float(W[i,k].real)),mp.mpf(float(W[i,k].imag))) for k in range(3)] for i in range(3)])
    Q,R=mp.qr(M); return Q
Um,Vm=mpU(U),mpU(V); am=[mp.mpf(float(v)) for v in a]; bm=[mp.mpf(float(v)) for v in b]
def P(W,w,p): return W*mp.diag([wi**p if wi>0 else mp.mpf(0) for wi in w])*W.H
A=P(Um,am,1); B=P(Vm,bm,1); tm=mp.mpf(float(t))
C=P(Vm,bm,tm)*P(Um,am,1-2*tm)*P(Vm,bm,tm)+P(Um,am,tm)*P(Vm,bm,1-2*tm)*P(Um,am,tm)
sv=sorted(mp.svd_c(C,compute_uv=False),reverse=True); lam=sorted(mp.eigh(A+B)[0],reverse=True)
print('s(C)=',[mp.nstr(v,12) for v in sv]); print('lam(H)=',[mp.nstr(v,12) for v in lam])
print('ratio s_j/lam_j =',mp.nstr(sv[j-1]/lam[j-1],15),' KF2 ratio',mp.nstr((sv[0]+sv[1])/(lam[0]+lam[1]),15))
# Independent second route: singular values from eigenvalues of C^H C; lambda(H) from char. polynomial roots.
G=C.H*C; ev2=sorted([mp.sqrt(abs(v)) for v in mp.eig(G)[0]],reverse=True)
Hm=A+B; c2=-(Hm[0,0]+Hm[1,1]+Hm[2,2]); 
def det3(M): return M[0,0]*(M[1,1]*M[2,2]-M[1,2]*M[2,1])-M[0,1]*(M[1,0]*M[2,2]-M[1,2]*M[2,0])+M[0,2]*(M[1,0]*M[2,1]-M[1,1]*M[2,0])
c1=sum(Hm[i,i]*Hm[k,k]-Hm[i,k]*Hm[k,i] for i in range(3) for k in range(i+1,3)); c0=-det3(Hm)
roots=sorted([mp.re(r) for r in mp.polyroots([1,c2,c1,c0],maxsteps=200,extraprec=400)],reverse=True)
print('route2: s(C)=',[mp.nstr(v,12) for v in ev2],' lam(H)=',[mp.nstr(v,12) for v in roots])
