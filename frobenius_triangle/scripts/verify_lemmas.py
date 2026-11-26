# Numerical tests of every lemma in PROOF.md (random complex 2x2 data, m = 2..4 summands).
import numpy as np
rng=np.random.default_rng(2026)
def psd_sqrt(M):
    w,U=np.linalg.eigh(M); return (U*np.sqrt(np.clip(w,0,None)))@U.conj().T
def absm(X): return psd_sqrt(X.conj().T@X)
def S(X): return (absm(X)+absm(X.conj().T))/2       # independent of the closed formula
def tn(X): return np.linalg.svd(X,compute_uv=False).sum()
def rc(*s): return rng.standard_normal(s)+1j*rng.standard_normal(s)
def randpsd():
    X=rc(2,2); W=X@X.conj().T; return W/np.linalg.norm(W)
def Phi(T,W): return (T@W@T.conj().T+T.conj().T@W@T)/2+abs(np.linalg.det(T))*(np.trace(W)*np.eye(2)-W)
ys=max(np.roots([1,16,-8,-10]).real); c2=ys
R=lambda P:(1+P**2)/(P+np.sqrt(1-2*P+2*P**2))
worst={k:-np.inf for k in ['L1','L2','L3','L4','L5','chain','final']}
for it in range(20000):
    A=rc(2,2)*np.exp(rng.normal()); W=randpsd(); Wh=psd_sqrt(W)
    # L1: tr(S(A)W) >= ||W^1/2 A W^1/2||_1
    worst['L1']=max(worst['L1'], tn(Wh@A@Wh)-np.trace(S(A)@W).real)
    # L2: ||W^1/2 T W^1/2||_1^2 = <W,Phi_T(W)>
    T=rc(2,2); worst['L2']=max(worst['L2'], abs(tn(Wh@T@Wh)**2-np.trace(W@Phi(T,W)).real))
    # L3: Phi_T positive map: Phi(W) PSD
    worst['L3']=max(worst['L3'], -np.linalg.eigvalsh(Phi(T,W)).min())
    # L4: Gram matrix of Phi_T on {I/sqrt2, E} in H-eigenbasis equals [[tau^2/2,|Delta|/2],[|Delta|/2, D2 - tau^2/2]]
    H=T.conj().T@T+T@T.conj().T; w,U=np.linalg.eigh(H); U=U[:,::-1]; Tt=U.conj().T@T@U
    tau=tn(T); Dl=abs(abs(Tt[0,0])**2-abs(Tt[1,1])**2); D2=abs(Tt[0,0])**2+abs(Tt[1,1])**2
    B=[np.eye(2)/np.sqrt(2), np.diag([1,-1])/np.sqrt(2)]
    G=np.array([[np.trace(X@Phi(Tt,Y)).real for Y in B] for X in B])
    Gf=np.array([[tau**2/2,Dl/2],[Dl/2,D2-tau**2/2]]); 
    worst['L4']=max(worst['L4'], np.abs(G-Gf).max()/tau**2)
    # L5: ||S(T)||_F^2 = tau^2/2 + Delta^2/(2 tau^2), and P = Delta/tau^2 equals (l1-l2)/(l1+l2) of S(T)
    l=np.linalg.eigvalsh(S(T)); worst['L5']=max(worst['L5'], abs(np.linalg.norm(S(T))**2-(tau**2/2+Dl**2/(2*tau**2)))/tau**2, abs(Dl/tau**2-(l[1]-l[0])/(l[1]+l[0])))
    # chain + final: for m summands, ||S(T)||^2/||sum S||^2 <= R(P) <= c*^2
    m=rng.integers(2,5); As=[rc(2,2)*np.exp(rng.normal()) for _ in range(m)]
    if rng.random()<0.5:  # rank-one summands, where extremisers live
        As=[np.outer(rc(2),rc(2).conj()) for _ in range(m)]
    T=sum(As); Dm=sum(S(X) for X in As); l=np.linalg.eigvalsh(S(T)); P=(l[1]-l[0])/(l[1]+l[0])
    r2=np.linalg.norm(S(T))**2/np.linalg.norm(Dm)**2
    worst['chain']=max(worst['chain'], r2-R(P)); worst['final']=max(worst['final'], r2-c2)
Ps=np.linspace(0,1,200001); print('max_[0,1] R - y* =', (R(Ps)-c2).max())
for k,v in worst.items(): print(k,'worst violation',v)
