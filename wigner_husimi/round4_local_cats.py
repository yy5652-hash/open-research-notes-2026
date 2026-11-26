"""Arb endpoint checks for the weighted and two-coherent-state estimates."""
from fractions import Fraction as Q
from flint import arb as A, ctx

ctx.prec = 256
one = A(1)


def require(test, name):
    if not test:
        raise ArithmeticError(name)


def Phi(x):
    return (1 + (x / A(2).sqrt()).erf()) / 2


def N(t):
    return ((4*t*t-1).sqrt() - (one/(2*t)).acos()) / A.pi()


def main():
    delta = one / 200
    x0 = 4*delta
    require((1+x0/8)*(x0/8).exp()/8 < one/4, "center derivative")
    x = delta**2/4
    require((A(8)/7).sqrt()*(21*x).exp() < one*11/10, "displacement")
    require(one/4 - 41*(one*11/10*delta+7*x) > one/50, "weighted surplus")
    require(Q(3**3, 4) < 7 and Q(125, 32) < 7, "interpolation")
    d = A(3)
    s = (-d*d/2).exp()
    eta = 2*s/(1-s)
    C = one*7/12 - A(3).sqrt()/A.pi()

    def ratio(t):
        return 1-1/t+1/(4*t*t)-N(t)/t

    require(C-eta > one/250, "wrapped small")
    require(C-2*eta*((one*5/4).sqrt()-one/2) > one/250, "wrapped middle")
    require(ratio(A(2))-2*eta > one/250, "wrapped upper")
    require(ratio(A(4))-2*eta > one*204/1000, "wrapped tail")
    require(2*one/250*512*Phi(d/2-A(512).log()/d) > 1, "very weak")
    weak = [one/512, one/25, one/6, one/4]
    for l,h in zip(weak, weak[1:]):
        require(2*one*204/1000*Phi(d/2-(4/l).log()/d) > h, "weak")
    strong = [one/4, one*3/8, one*5/8, one]
    for l,h in zip(strong, strong[1:]):
        k = (1/l).log()/d
        leak = Phi(-d/2+k) + Phi(-d/2-k)/l
        require(2*(1+h)*(1+s)*leak + 4*(1+eta)/A.pi() < 2, "large")
        require((1+s)*leak < 1, "squaring a positive lower bound")
    print("CERTIFIED 256-bit weighted radius and all d >= 3 cat endpoints")


if __name__ == "__main__":
    main()
