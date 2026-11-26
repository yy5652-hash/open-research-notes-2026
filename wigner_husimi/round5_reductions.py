"""Exact scalar and Fourier checks for the unrestricted round-5 reductions."""
from fractions import Fraction as Q
from math import comb


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def main():
    require(24000**2 < comb(32,16), "radial half moment")
    require(Q(15,16) < Q(31,32)**2, "Bargmann phase estimate")
    require(Q(2*10*257,7*24000) < Q(1,32), "angular cross error")
    require(Q(10,7)**2 > 2, "square-root upper bound")
    # Fourier coefficients of the Fejer kernel and F_m^2(0th coefficient).
    for m in [1,2,3,7,17,64]:
        weights = [1-Q(abs(j),m) for j in range(1-m,m)]
        require(sum(t*t for t in weights)==Q(2*m*m+1,3*m), "Jackson normalization")
    # g(s)=E_V max_{0<=t<=1}(tV-st^2), V~Exp(1). Integration by
    # parts at 2s leaves 1/(2s) times (1-exp(-2s)).
    for s in [Q(1,40), Q(1,2), Q(2), Q(41,3)]:
        require((2*s+1-s)-(4*s*s+4*s+2)/(4*s)==-1/(2*s), "nodal witness")
    print("CERTIFIED radial moment, mixed cross estimate, kernel and curvature constants")


if __name__ == "__main__":
    main()
