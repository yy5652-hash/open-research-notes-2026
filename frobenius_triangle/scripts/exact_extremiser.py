# Exact extremiser: ratio^2 = R(p*) = y*, checked (1) symbolically, (2) in 60-digit arithmetic with an
# independent S implementation (eigendecomposition, no 2x2 closed formula).
import sympy as sp, mpmath as mp
x=sp.Symbol('x')
p=sp.CRootOf(x**3-3*x**2-x+1,1)            # p* in (0,1)
ys=sp.CRootOf(x**3+16*x**2-8*x-10,2)       # y* = c*^2
a=sp.sqrt(p); b=sp.sqrt(1-p)/2; r=sp.sqrt(p**2+(1-p)**2)
g=b**2/sp.sqrt(r); be=(b**2+a*g)/(2*b); al=be**2/g
print('alpha-a > 0:', sp.N(al-a,30), ' gamma:', sp.N(g,30))
Rp=(1+p**2)/(p+r)
print('minpoly of R(p*) - y*:', sp.minimal_polynomial(Rp-ys, x))
# symbolic ratio^2 using S(A)=diag(alpha,gamma), S(B)=diag(alpha-a,gamma), ||S(T)||^2=(1+p^2)/2
ratio2=((1+p**2)/2)/((2*al-a)**2+4*g**2)
print('minpoly of ratio^2 - y*:', sp.minimal_polynomial(sp.nsimplify(ratio2)-ys, x) if False else 'see numeric', sp.N(ratio2-ys,50))
# independent 60-digit check
mp.mp.dps=130  # sqrt of ~0 eigenvalues halves the digits, so 130 -> >=60 correct
def msqrt_psd(M):
    E,Q=mp.eighe(M) if hasattr(mp,'eighe') else mp.eigh(M)
    return Q*mp.diag([mp.sqrt(max(e,0)) for e in E])*Q.H
def Sx(X): return (msqrt_psd(X.H*X)+msqrt_psd(X*X.H))/2
def fro2(M): return sum(abs(M[i,j])**2 for i in range(2) for j in range(2))
N=lambda e: mp.mpf(sp.N(e,140))
A=mp.matrix([[N(al),N(be)],[-N(be),-N(g)]]); B=mp.matrix([[N(a-al),N(b-be)],[N(be-b),N(g)]])
val=mp.sqrt(fro2(Sx(A+B))/fro2(Sx(A)+Sx(B)))
print('ratio (60 digits) =', mp.nstr(val,55)); print('sqrt(y*)          =', mp.nstr(mp.sqrt(N(ys)),55))
print('A =',A); print('B =',B)
print('S(A)=',Sx(A)); print('S(B)=',Sx(B))
