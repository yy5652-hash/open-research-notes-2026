"""Exact Laguerre moments and 256-bit endpoints for separated Fock support."""
from fractions import Fraction
from math import comb, factorial
from flint import arb as A, ctx

ctx.prec = 256


def require(test, name):
    if not test:
        raise ArithmeticError(name)


def raw_moments(m, n):
    coeff = [Fraction((-1)**i * comb(n, m-i), factorial(i)) for i in range(m+1)]
    scale = Fraction(factorial(m), factorial(n))
    return [scale * sum(ai*aj*factorial(n-m+i+j+k)
                        for i,ai in enumerate(coeff) for j,aj in enumerate(coeff))
            for k in range(3)]


def main():
    for m,n in [(1,2),(3,9),(1,72),(9,31),(12,85)]:
        mass, mean, second = raw_moments(m, n)
        require(mass == 1 and mean == m+n+1, "Laguerre normalization")
        require(second-mean**2 == m*n+(m+1)*(n+1), "Laguerre variance")

    kappa = A(97)/100
    for n in (1,2):
        B = 2**n * (1 + A(n)/2).gamma()**2 / factorial(n)
        M = 70*n**4+140*n**3+170*n**2+100*n+24
        require(A.pi()**4*M < 1728*(kappa*B)**8, "base number norm")

    gamma = 4/A.pi() * (A.pi()/A(2).sqrt()).sqrt()
    p = 1 - 2*(-A(81)/16).exp()
    require(gamma < A(19)/10 and p**2 > kappa, "separated support constants")
    print("CERTIFIED 5 exact moment triples and coefficient bounds")
    print("uniform upper bound on L/G^2", kappa/p**2)
    # For two excited levels a tighter cross bound uses Wallis asymptotics.
    two_cross = 4/A.pi()*(2+A(2)/15).root(4)
    require(two_cross < A(31)/20, "pair cross coefficient")
    require((1-kappa)*(2*kappa-A(31)/20) > A(1)/100, "pair affinity")
    require(kappa + A(31)/(20*53) + A(1)/53**2 < 1, "dominant coefficient")
    require(p**2*27**2 > 26**2 + 4*26/A.pi() + kappa, "added vacuum")
    print("CERTIFIED pair affinity, dominant coefficient and added vacuum")
    band_limit = 8 * (A(3)/4).gamma()**2 / (A.pi()**2 * A.pi().sqrt())
    require(band_limit < A(687)/1000, "fixed-band limiting ratio")
    print("sharp fixed-band limiting ratio", band_limit)


if __name__ == "__main__":
    main()
