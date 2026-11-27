"""Exact permanents and rational logarithmic intervals for two HK examples."""
from fractions import Fraction as Q
from math import factorial, prod

from codex_rank3_certificate import log_bounds


def permanent(matrix):
    """Subset dynamic programming, valid for integer or rational entries."""
    n = len(matrix)
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(1, 1 << n):
        row = matrix[mask.bit_count() - 1]
        choices = mask
        while choices:
            bit = choices & -choices
            dp[mask] += row[bit.bit_length() - 1] * dp[mask ^ bit]
            choices ^= bit
    return dp[-1]


def ryser(matrix):
    """Independent permanent check by inclusion-exclusion."""
    n = len(matrix)
    return sum(
        (-1)**(n - len(columns)) * prod(sum(row[j] for j in columns) for row in matrix)
        for mask in range(1, 1 << n)
        if (columns := [j for j in range(n) if (mask >> j) & 1])
    )


def kronecker(matrix):
    return [[a*b for a in ra for b in rb] for ra in matrix for rb in matrix]


def subtract(x, y):
    return x[0] - y[1], x[1] - y[0]


def times(k, interval):
    assert k >= 0
    return tuple(k*x for x in interval)


def translate(interval, value):
    return tuple(x+value for x in interval)


def report(name, interval):
    scale = 10**8
    lower, upper = interval[0]*scale // 1, -(-interval[1]*scale // 1)

    def decimal_string(n):
        integer, fraction = divmod(abs(n), scale)
        sign = "-" if n < 0 else ""
        return f"{sign}{integer}.{fraction:08d}"

    print(f"  {name}: [{decimal_string(lower)}, {decimal_string(upper)}]")


def hk_bound(p):
    purity_upper = times(4, log_bounds(24*p))
    lower = translate(
        log_bounds(Q(factorial(24), factorial(8))),
        -16*sum(Q(1,j) for j in range(1,9)) + Q(151,10)*(p-Q(1,9)),
    )
    return lower, purity_upper


def check(example, integers, denominator):
    tensor = kronecker(integers)
    hadamard = [[v*v for v in row] for row in integers]
    tensor_int, hadamard_int = permanent(tensor), permanent(hadamard)
    assert (tensor_int, hadamard_int) == (ryser(tensor), ryser(hadamard))
    tensor_per = Q(tensor_int, denominator**32)
    hadamard_per = Q(hadamard_int, denominator**8)
    a = Q(sum(v*v for row in integers for v in row), 16*denominator**2)
    p = a*a
    c = Q(sum(v*v for row in hadamard for v in row), 16*denominator**4)
    lower, upper = hk_bound(p)
    true_lower, true_upper = log_bounds(tensor_per), times(4, log_bounds(hadamard_per))
    cll_actual_purity = times(4, log_bounds(24*c*c))
    lower_slack = subtract(true_lower, lower)
    cll_slack = subtract(cll_actual_purity, true_upper)
    purity_slack = subtract(upper, cll_actual_purity)
    entropy_slack_hi = (9*p-1)/10
    jensen_slack = lower_slack[0]-entropy_slack_hi, lower_slack[1]
    assert jensen_slack[0] > max(cll_slack[1], purity_slack[1], entropy_slack_hi)
    print(f"{example}: {p=}, per(K)={tensor_per}, per(C)={hadamard_per}")
    report("true log margin", subtract(true_lower, true_upper))
    report("old log bound", subtract(lower, upper))
    report("old tensor lower against exact Hadamard side", subtract(lower, true_upper))
    report("exact tensor side against old Hadamard upper", subtract(true_lower, upper))
    report("sphere Jensen slack", jensen_slack)
    report("entropy estimate slack", (Q(0), entropy_slack_hi))
    report("Hadamard CLL slack", cll_slack)
    report("Hadamard purity relaxation slack", purity_slack)
    report("Lieb row-block lower bound with exact per(C)", times(
        4, log_bounds(Q(permanent(integers), denominator**4)/hadamard_per)
    ))


if __name__ == "__main__":
    minimum = Q(40,151)
    report(f"minimum old log bound at p={minimum}", subtract(*hk_bound(minimum)))
    check("rank-three pair near analytic minimum",
          [[4,4,0,3], [4,4,0,3], [0,0,4,0], [3,3,0,4]], 4)
    check("rank-three regular simplex pair",
          [[3 if i == j else -1 for j in range(4)] for i in range(4)], 3)
