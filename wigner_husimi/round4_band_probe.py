"""Numerical illustration of the fixed-band limit, not a continuum certificate."""
from cmath import exp as cexp
from math import exp, lgamma, log, pi, sin, cos, sqrt


def radial_laguerre(m, d, v):
    # Orthonormal associated Laguerre function, including the Wigner sign.
    prev = 0.
    curr = exp((d*log(v)-v-lgamma(d+1))/2)
    for j in range(m):
        nxt = ((2*j+d+1-v)*curr - sqrt(j*(j+d))*prev)/sqrt((j+1)*(j+d+1))
        prev,curr = curr,nxt
    return (-1)**m*curr


def probe(N, c, nr=2000, na=64):
    angles = [2*pi*i/na for i in range(na)]
    rot = [[cexp(1j*j*t) for j in range(len(c))] for t in angles]
    # v for the Wigner integral; x for the independent Husimi integral.
    dv = (4*N+18*sqrt(N)+40)/nr
    dx = (N/2+12*sqrt(N/2+1)+25)/nr
    W = G = 0.
    for q in range(nr):
        v,x=(q+.5)*dv,(q+.5)*dx
        harmonics = [0j]*len(c)
        for j in range(len(c)):
            for i in range(j+1):
                harmonics[j-i] += (1 if j==i else 2)*c[j]*c[i].conjugate()*radial_laguerre(N+i,j-i,v)
        W += sum(abs(sum(a*b for a,b in zip(z,harmonics)).real) for z in rot)*dv/(2*na)
        h = [a*exp(-x+(N+j)*log(2*x)/2-lgamma(N+j+1)/2) for j,a in enumerate(c)]
        G += sum(abs(sum(a*b for a,b in zip(z,h))) for z in rot)*dx/na
    return W/G**2


def prediction(c, nodes=192):
    def modulus(t):
        return abs(sum(a*cexp(1j*j*t) for j,a in enumerate(c)))
    angles = [2*pi*k/nodes for k in range(nodes)]
    mean = sum(map(modulus,angles))/nodes
    integral = 0.
    for j in range(nodes):
        t = (j+.5)*pi/(2*nodes)
        corr = sum(modulus(u-t)*modulus(u+t) for u in angles)/nodes
        integral += sqrt(sin(t)*cos(t))*corr*pi/(2*nodes)
    return 8*integral/(pi**2*mean**2)


if __name__ == "__main__":
    c = [1, .4+.6j, -.8+.1j]
    print("predicted limiting ratio", prediction(c))
    for n in (20,60,120):
        print("N and finite-grid ratio", n, probe(n,c))
