import sympy as sp
# basis |00>,|01>,|10>,|11>
def PT(X):
    Y=sp.zeros(4,4)
    for a in range(2):
     for b in range(2):
      for c in range(2):
       for d in range(2):
        Y[2*a+b,2*c+d]=X[2*a+d,2*c+b]
    return Y
s2=sp.sqrt(2)
e00=sp.Matrix([1,0,0,0]);e11=sp.Matrix([0,0,0,1]);psp=sp.Matrix([0,1,1,0])/s2;psm=sp.Matrix([0,1,-1,0])/s2
Phi=sp.Matrix([1,0,0,1])/s2
B=sp.Matrix.hstack(e00,e11,psp)
# general hermitian 3x3 on sym subspace
t=sp.symbols('t0:9',real=True)
T3=sp.Matrix([[t[0],t[3]+sp.I*t[4],t[5]+sp.I*t[6]],[t[3]-sp.I*t[4],t[1],t[7]+sp.I*t[8]],[t[5]-sp.I*t[6],t[7]-sp.I*t[8],t[2]]])
tau=B*T3*B.H
eqs=list(PT(tau)*Phi-Phi/2)
eqs=[sp.expand(e) for e in eqs]
re=[sp.re(e) for e in eqs]+[sp.im(e) for e in eqs]+[t[0]+t[1]+t[2]-1]
sol=sp.solve(re,t,dict=True)
print(sol)
# magic basis vectors spanning sym subspace
m1=Phi; m2=sp.I*(e00-e11)/s2; m3=sp.I*psp
Mg=sp.Matrix.hstack(m1,m2,m3)
q=sp.symbols('q0:6',real=True); v=sp.symbols('v0:3',real=True)
S=sp.Matrix([[q[0],q[3],q[4]],[q[3],q[1],q[5]],[q[4],q[5],q[2]]])
A=sp.Matrix([[0,v[0],v[1]],[-v[0],0,v[2]],[-v[1],-v[2],0]])
tau2=Mg*(S+sp.I*A)*Mg.H
e2=[sp.simplify(x) for x in (PT(tau2)*Phi-Phi*(q[0]+q[1]+q[2])/2)]
print(e2)
