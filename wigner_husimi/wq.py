"""Fast polar-grid evaluator of ||W||_1 and M=int sqrt(Q) dx dp for pure states sum c_n |n>.
Conventions: hbar=1, [x,p]=i, alpha=(x+ip)/sqrt2, Q=(1/2pi)<alpha|rho|alpha>, int W = int Q = 1.
W_{|m><n|}(x,p) = ((-1)^n/pi) sqrt(n!/m!) (sqrt2 zbar)^{m-n} e^{-r^2} L_n^{(m-n)}(2 r^2), z=x+ip, m>=n
(verified against Q = W * (1/pi)e^{-r^2} in selftest()).
"""
import numpy as np
from scipy.special import eval_genlaguerre, gammaln
from numpy.polynomial.legendre import leggauss


class Grid:
    def __init__(self, N, R=None, nr=500, nth=256):
        self.N = N
        R = R or (np.sqrt(2 * N + 1) + 9.0)
        x, w = leggauss(nr)
        self.r = 0.5 * R * (x + 1); self.wr = 0.5 * R * w * self.r  # includes Jacobian r
        self.nth = nth; self.th = 2 * np.pi * np.arange(nth) / nth
        r = self.r
        # radial parts of W_{mn}, m>=n, as function of k=m-n
        self.Rmn = {}
        for m in range(N):
            for n in range(m + 1):
                k = m - n
                lf = 0.5 * (gammaln(n + 1) - gammaln(m + 1))
                self.Rmn[(m, n)] = ((-1) ** n / np.pi) * np.exp(lf + k * np.log(np.sqrt(2) * r + 1e-300) - r ** 2) \
                    * eval_genlaguerre(n, k, 2 * r ** 2)
        rho = r / np.sqrt(2)
        self.qr = np.array([np.exp(n * np.log(rho + 1e-300) - 0.5 * gammaln(n + 1) - rho ** 2 / 2) for n in range(N)])

    def W(self, c):
        N = self.N
        wk = np.zeros((N, len(self.r)), complex)
        for (m, n), R in self.Rmn.items():
            wk[m - n] += c[m] * np.conj(c[n]) * R
        # W(r,th) = sum_k wk e^{-ik th} + cc for k>0  (zbar^k = r^k e^{-ik th})
        F = np.zeros((self.nth, len(self.r)), complex)
        F[0] = wk[0]
        for k in range(1, N):
            F[k] = wk[k]; F[-k] = np.conj(wk[k])
        # sum_k F[k] e^{-ik th_j}  = fft
        return np.real(np.fft.fft(F, axis=0))

    def sqrtQ(self, c):
        # <alpha|psi> = e^{-|a|^2/2} sum c_n abar^n/sqrt n!, abar^n = rho^n e^{-i n th}
        F = np.zeros((self.nth, len(self.r)), complex)
        for n in range(self.N):
            F[n % self.nth] += c[n] * self.qr[n]
        amp = np.fft.fft(F, axis=0)
        return np.abs(amp) / np.sqrt(2 * np.pi)

    def integ(self, f):
        return (2 * np.pi / self.nth) * np.sum(f * self.wr[None, :])

    def stats(self, c):
        c = np.asarray(c, complex); c = c / np.linalg.norm(c)
        W = self.W(c); sQ = self.sqrtQ(c)
        L1 = self.integ(np.abs(W)); M = self.integ(sQ)
        return dict(L1=L1, M=M, rhs=M * M / (8 * np.pi), ratio=L1 / (M * M / (8 * np.pi)),
                    intW=self.integ(W), intQ=self.integ(sQ ** 2), purity=2 * np.pi * self.integ(W ** 2))


def selftest():
    rng = np.random.default_rng(1)
    N = 5
    c = rng.normal(size=N) + 1j * rng.normal(size=N); c /= np.linalg.norm(c)
    g = Grid(N, nr=300, nth=128)
    s = g.stats(c); print("norms", s['intW'], s['intQ'], s['purity'])
    # convolution check at a point: Q(r0) = int W(s) (1/pi) e^{-|r0-s|^2}
    W = g.W(c); X = g.r[None, :] * np.cos(g.th[:, None]); P = g.r[None, :] * np.sin(g.th[:, None])
    for (x0, p0) in [(0.3, -0.7), (1.2, 0.4)]:
        conv = g.integ(W * np.exp(-((X - x0) ** 2 + (P - p0) ** 2)) / np.pi)
        a = (x0 + 1j * p0) / np.sqrt(2)
        amp = sum(c[n] * np.conj(a) ** n / np.sqrt(float(__import__("math").factorial(n))) for n in range(N)) * np.exp(-abs(a) ** 2 / 2)
        print("conv check", conv, abs(amp) ** 2 / (2 * np.pi))
    # coherent state equality
    beta = 1.1 + 0.6j; Nc = 25; gc = Grid(Nc, nr=500, nth=256)
    cc = np.array([np.exp(-abs(beta) ** 2 / 2) * beta ** n / np.sqrt(float(__import__("math").factorial(n))) for n in range(Nc)])
    print("coherent", gc.stats(cc))
    print("fock1", Grid(2).stats([0, 1]), "expected L1=1.42612, rhs=pi/2=", np.pi / 2)


if __name__ == "__main__":
    selftest()
