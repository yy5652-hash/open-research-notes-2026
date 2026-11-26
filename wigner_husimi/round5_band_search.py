"""Exploratory physical-state search in moving photon bands. No interval claims."""
import os
for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

from math import ceil, lgamma, sqrt
import numpy as np


def vectors(n, width):
    j = np.arange(max(0, n-width), n+width+1)
    rng = np.random.default_rng(5000+n+width)
    coherent = np.exp(-n/2 + j*np.log(n)/2 -
                      np.array([lgamma(k+1) for k in j])/2)
    window = 1-np.abs(j-n)/(width+1)
    scaled = (j-n)/sqrt(n)
    states = [("Fejer coherent", coherent*window),
              ("quadratic phase", coherent*window*np.exp(.5j*scaled**2))]
    for i in range(12):
        coeff = rng.normal(size=5)+1j*rng.normal(size=5)
        envelope = np.polynomial.polynomial.polyval(scaled, coeff)
        states.append((f"complex envelope {i}", coherent*window*envelope))
    for i in range(8):
        states.append((f"random {i}", rng.normal(size=len(j))+1j*rng.normal(size=len(j))))
    return j, [(name, c/np.linalg.norm(c)) for name,c in states]


def ratios(j, states, nr, na):
    low, high = int(j[0]), int(j[-1])
    if na <= 2*(high-low):
        raise ValueError("angular mesh cannot resolve the signed Wigner harmonics")
    radii = (np.arange(nr)+.5)/nr
    tmax = 2*sqrt(high+1)+10
    t = tmax*radii
    v = t*t
    rmax = sqrt(high+1)+11
    r = rmax*radii
    husimi = np.exp(-r[:,None]**2/2+np.log(r[:,None])*j -
                    np.array([lgamma(k+1) for k in j])/2)
    c = np.asarray([vector for _,vector in states])
    harmonics = np.zeros((len(states),nr,len(j)), dtype=np.complex128)
    for d in range(len(j)):
        cur = np.exp((d*np.log(v)-v-lgamma(d+1))/2)
        prev = np.zeros(nr)
        rows = []
        for m in range(high-d+1):
            if m >= low:
                rows.append((-1 if m%2 else 1)*cur)
            nxt = ((2*m+d+1-v)*cur-sqrt(m*(m+d))*prev)/sqrt((m+1)*(m+d+1))
            prev,cur = cur,nxt
        products = c[:,d:]*c[:,:len(j)-d].conj()
        harmonics[:,:,d] = (1 if d==0 else 2)*products@np.asarray(rows)
    result = []
    for i in range(len(states)):
        w = np.fft.fft(harmonics[i], n=na, axis=1).real
        h = np.fft.fft(husimi*c[i], n=na, axis=1)
        L = (np.abs(w).mean(axis=1)*t).sum()*tmax/nr
        G = (np.abs(h).mean(axis=1)*r).sum()*rmax/nr
        trace = (w.mean(axis=1)*t).sum()*tmax/nr
        if abs(trace-1) > .002:
            raise ArithmeticError("inadequate Wigner trace quadrature")
        result.append(float(L/G**2))
    return result


if __name__ == "__main__":
    for n in (36,81):
        for width in (ceil(sqrt(n)),ceil(3*sqrt(n)),ceil(6*sqrt(n))):
            j, states = vectors(n,width)
            coarse = ratios(j,states,480,256)
            best = int(np.argmax(coarse))
            fine, = ratios(j,[states[best]],1440,1024)
            print(n,width,len(states),states[best][0],f"coarse={coarse[best]:.9f}",
                  f"refined={fine:.9f}",flush=True)
