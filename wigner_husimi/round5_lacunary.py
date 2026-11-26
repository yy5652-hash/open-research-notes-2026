"""Exact rational scalar checks for the vacuum plus geometric Fock support theorem."""

from fractions import Fraction as Q
from math import comb


def require(condition, name):
    if not condition:
        raise ArithmeticError(name)


def main():
    minimum_level = 1024
    # log(2)=2 atanh(1/3); positive terms bounded above by a geometric sum.
    x = Q(1, 3)
    log_lower = 2 * x
    log_upper = 2 * x / (1 - x*x)
    require(log_lower / 2 - Q(1, 4) >= Q(1, 12), "lower gamma tail")
    require(1 - log_upper >= Q(1, 4), "upper gamma tail")
    require(2 * (minimum_level + 1) < 9 * Q(minimum_level, 4), "disjoint shells")

    # e^(-1/12) <= 12/13 by e^x >= 1+x. Sum even over unoccupied levels.
    ratio = Q(12, 13)
    orphan_sum = 2 * ratio**minimum_level / (1 - ratio)
    square_root_bound = Q(1, 10**15)
    require(orphan_sum < square_root_bound**2, "sum of normalized missing masses")

    # Divide all modular masses by D0=sum E min(t_j^2,t_j).
    angular_margin = (1-orphan_sum)/32 - 16*(square_root_bound+orphan_sum)
    require(angular_margin > (1+square_root_bound)**2/64, "signed angular remainder")
    self_bound = Q(971, 1000)
    require(Q(97, 100)/(1-orphan_sum)**2 < self_bound, "excited self term")

    # For R=X^32/32!, E sqrt(R)=1/sqrt(binomial(32,16)).
    require(24000**2 < comb(32, 16), "half moment at reference level 64")
    half_moment_bound = Q(1, 24000)
    epsilon = Q(1, 128)
    require(2/epsilon == 16**2, "large amplitude square root constant")
    require(1/(4*epsilon) <= 8**2, "small amplitude square root constant")
    strong_margin = (1-16*half_moment_bound)**2 - self_bound
    weak_margin = 2 * Q(1, 64) / epsilon * (1-8*half_moment_bound) - self_bound
    require(min(weak_margin, strong_margin) > Q(1, 40), "uniform normalized deficit")
    require(2 + Q(19, 10)/(1-orphan_sum) < 4, "perturbation cross coefficient")
    require(Q(1, 40)-Q(4, 200)-Q(1, 200**2) > 0, "full-support tail budget")
    print("CERTIFIED geometric support, first level >= 1024, ratio >= 9")
    print("orphan sum < 10^-30; EC >= ET/64; L(f) < 971 U^2/1000")
    print("D(1+f) > U^2/40 for 0 < U < infinity")
    print("full-support perturbation budget 1/200 verified")


if __name__ == "__main__":
    main()
