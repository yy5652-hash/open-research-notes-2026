"""Continuum certificate for vacuum plus any number state with n >= 6."""
from math import factorial
from flint import acb, arb as A, ctx

ctx.prec = 256
one = A(1)
kappa = A(19) / 20


def require(test, name):
    if not test:
        raise ArithmeticError(name)


def radial_cells():
    # Exact mass and first R moment on each cell for R=X^3/6, X exponential.
    def tail(x):
        return (-x).exp() * sum(x**j / factorial(j) for j in range(4))

    cells = []
    for i in range(256):
        lo, hi = A(i) / 8, A(i + 1) / 8
        mass = (-lo).exp() - (-hi).exp()
        mean = (tail(lo) - tail(hi)) / mass
        require(mass > 0 and mean > 0, "positive cell")
        cells.append((mass, mean))
    return cells


def lower(u, cells):
    g = A(0)
    c = A(0)
    for mass, mean in cells:
        t = u * mean
        g += mass * max(A(0), (t - 1).lower(), (t / 2 - one / 4).lower())
        c += mass * max((t*t / (32*(1+t))).lower(), (9*t/25 - one/2).lower())
    return g.lower(), c.lower()


def angular_obstruction():
    # Signed counterexample only to extending C >= 0 to every angular polynomial.
    count = 8192
    total = A(0)
    for k in range(count):
        angle = 2*A.pi()*k/count
        z = acb(angle.cos(), angle.sin())
        f = z*(1+z*(-A(1)/3+z*(-A(1)/6+z/3)))
        total += abs(1+f) - (1+abs(1+2*f.real))/2
    # The integrand is 7-Lipschitz; every point is within pi/count of a node.
    upper = (total/count + 7*A.pi()/count).upper()
    require(upper < -A(1)/400, "angular obstruction")
    print("upper bound for quartic angular surrogate", upper)


def main():
    require(one*7/12 - A(3).sqrt()/A.pi() > one/32, "uniform angle coefficient")
    require(1 - 2/A.pi() > one*9/25, "linear slope")
    for n in (6, 7):
        moment = 70*n**4 + 140*n**3 + 170*n*n + 100*n + 24
        B = 2**n * (1 + A(n)/2).gamma()**2 / factorial(n)
        require(A.pi()**4 * moment < 1728*(kappa*B)**8, "Fock base")
    require((20 - one*1680/512)/16 > kappa, "weak amplitude")
    require(1 + 4*32/A.pi() < (1-kappa)*32**2, "large amplitude")

    cells = radial_cells()
    todo = [(one/512, A(32))]
    leaves = 0
    floor = one
    while todo:
        l, h = todo.pop()
        g, c = lower(l, cells)
        # g(u)/u is increasing. C(u) is increasing.
        margin = (g/l)**2 + 2*c/h**2 - kappa
        if margin > 0:
            floor = min(floor, margin.lower())
            leaves += 1
        else:
            require(h-l > one/2**24, "unresolved amplitude")
            m = (l+h)/2
            todo.extend([(l, m), (m, h)])
    print("CERTIFIED n >= 6; bridge leaves", leaves)
    print("minimum certified bridge margin divided by u^2", floor)
    angular_obstruction()


if __name__ == "__main__":
    main()
