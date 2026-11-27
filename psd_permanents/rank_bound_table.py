"""For which (m,k,d) does the rank-d bound prove per A >= per P?  log-ratio lower bound
L(b) = lgamma(N+d)-lgamma(d) - N H_{d-1} + (N - d/(d+1))(b-1/d) - log m! - m log k! - (m/2) log b, minimised over b in [1/d,1].
Prints min_b L and whether the case is open (not covered by Tubbenhauer 2611.22058 Thm 1A.1)."""
import numpy as np
from math import lgamma, log, floor
H = lambda r: sum(1/j for j in range(1, r+1))
def L(m, k, d):
    N = m*k; bs = np.linspace(1/d, 1, 20001)
    v = lgamma(N+d)-lgamma(d) - N*H(d-1) + (N - d/(d+1))*(bs-1/d) - lgamma(m+1) - m*lgamma(k+1) - (m/2)*np.log(bs)
    return v.min()
def tub_open(m, k):
    if k == 1 or m <= 4: return False
    if m == 5 and k >= 3: return False
    return not (2**k - 1 >= m*(m-1)*(2*m-1)/(6*floor(m/2)))  # Thm 1A.1: 2^k - 1 >= ...
for d in range(2, 9):
    covered_open = [(m, k) for m in range(5, 16) for k in range(2, 9) if tub_open(m, k) and L(m, k, d) > 0]
    notcov = [(m, k) for m in range(5, 16) for k in range(2, 9) if tub_open(m, k) and L(m, k, d) <= 0]
    print(f'd={d}: open cases proved at rank<=d: {len(covered_open)}; open not covered (first 12): {notcov[:12]}')
print('L(5,2,d):', [round(L(5,2,d),3) for d in range(2,11)])
print('L(6,2,d):', [round(L(6,2,d),3) for d in range(2,13)])
