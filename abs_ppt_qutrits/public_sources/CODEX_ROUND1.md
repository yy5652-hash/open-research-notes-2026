# Candidate 5 · Codex round 1 · PARTIAL RESULT

On the entire two-qutrit APPT spectral set, the trace-one Sacchi endpoint has minimum expectation $0.053721344496\ldots$ (exact value below), and its optimal refinement has minimum $1/21$. The endpoint also minimizes over the entire published two-parameter Sacchi square. For the alternative indecomposable family of two-sided, invertible diagonal filters of the Choi witness, every APPT orbit has strictly positive expectation. The full APPT versus absolute separability problem remains open in this round. See [the statement](../PUBLIC_NOTE.md#problem-and-notation) and [the fresh literature check](../PUBLIC_NOTE.md#prior-work-and-reproductions).

## Screening and published exclusions

The experiment used both Hildebrand LMIs from [Hildebrand, arXiv:quant-ph/0502170](https://arxiv.org/abs/quant-ph/0502170), in the two-qutrit form in [Wang–Chen–Song, eqs. (7)–(10)](https://arxiv.org/html/2603.20717v1#S2). Both passed exact principal-minor checks on four two-level boundary spectra and two three-level extremes. The three-level test vectors were $(11,6,6,4^{[6]})/47$ and $(13,11,5^{[7]})/59$, from Table 1. The latter has gaps $8/59$ and $6/59$ above the low eigenvalue, whose doubled value is $10/59$. The control $(21,8,7^{[7]})/78$ gives a negative determinant for $L_1$.

For the Sacchi endpoint the trace-one eigenvalues in increasing order are $(-1,-1,1^{[5]},3,3)/9$. For the refinement they are $(-1,-1,1^{[6]},3)/7$. They follow by diagonalizing the disjoint $(1,9)$ and $(2,4)$ blocks of eq. (12) and subtracting $(e_2+e_4)(e_2+e_4)^*/3$ for the refinement. Proposition 1 and Proposition 5 certify block positivity on all complex products, respectively. The endpoint has negative sum $-2/9$ and largest eigenvalue $1/3$, and the refinement has $-2/7$ and $3/7$. Both satisfy the sufficient exclusion of Arunachalam–Johnston–Russo (AJR), Lemma 2, using $f\ge 1/2$. [Sacchi, arXiv:2607.12470](https://arxiv.org/html/2607.12470v1) · [AJR, arXiv:1405.5853v3](https://arxiv.org/html/1405.5853v3)

After the boundary tests the SDP let all nine coordinates vary, subject to ordering, normalization and both LMIs. Numerical minima for the two endpoints and unfiltered Choi were about $0.05372134$, $0.04761905$ and $0.05268185$. The lowest numerical value on the 36-point Sacchi grid was at the endpoint. An 81-point Choi grid with two varied weights on each side had a lowest trace-one numerical value of about $0.02032276$. Some grid solves emitted an inaccuracy warning. Only the certificates below are used for the conclusions. Context7 reported a quota limit, so the numerical script uses the [official CVXPY constraints](https://www.cvxpy.org/tutorial/constraints/index.html) and [solver documentation](https://www.cvxpy.org/tutorial/solvers/index.html) with installed CVXPY 1.9.3 and Clarabel 0.11.1.

## Exact SDP certificates

For a trace-one witness let $w_i$ be its ordered eigenvalues. By the Hermitian trace rearrangement inequality the least pairing on an orbit is $\sum_i w_i\lambda_i$. For $z=(1,u,v)^T$, let $h_i$ be the coefficients of $z^TL_1(\lambda)z$ in order,

$$h=(-2u,-2v,-2uv,2v^2,2uv,2v,2u^2,2u,2).$$

Given $\gamma,\alpha,u,v$, put $\beta_k=\sum_{i=1}^k(w_i-\gamma-\alpha h_i)$. Since $\sum_i\lambda_i=1$, telescoping gives the exact identity

$$w\cdot\lambda-\gamma=\alpha z^TL_1(\lambda)z+\sum_{k=1}^9\beta_k(\lambda_k-\lambda_{k+1}),\qquad \lambda_{10}=0.$$

Nonnegative $\alpha$ and $\beta_k$ thus certify a lower bound on the full feasible set. The checker tests all coefficient signs and the principal minors of **both** LMIs on each proposed primal spectrum.

- **Sacchi endpoint.** Put $y=(-18+2\sqrt{483})/201$, $c=(19-83y)/161$, $a=c+y$, and $b=(1-2a-2c)/5$. A feasible spectrum attaining $\gamma=(1-4y)/9$ is $(a,a,b^{[5]},c,c)$. Use $u=(a-c)/(2b)$, $v=(a-b)/(2b)$, and $\alpha=(\gamma+1/9)/(u+v)$. All coefficients and minors are checked in $\mathbb Q(\sqrt{483})$, with signs decided by rational comparison of squares.
- **Sacchi refinement.** The feasible spectrum $(4,4,2^{[6]},1)/21$ attains $\gamma=1/21$. Use $(u,v)=(1/2,1/2)$ and $\alpha=4/21$. The only nonzero $\beta_k$ are $\beta_3=\beta_4=\beta_5=4/21$, $\beta_6=\beta_7=2/21$.
- **Unfiltered Choi.** For $w=(-1,0,0,0,1,1,1,2,2)/6$ use $\gamma=52681/10^6$, $\alpha=83369/500000$, $u=68319/10^5$, and $v=33191/10^5$. The rational APPT spectrum $(311348^{[4]},188558^{[3]},94467^{[2]})/2000000$ gives the upper bound $316097/6000000$. The entire minimum is therefore in $[0.052681,0.052682834]$ (upper decimal rounded outward).

For the entire unrefined Sacchi square $0\le w,z\le2/3$, the least pairing at fixed $\lambda$ is $1/9-[\max(w,z)(\lambda_1-\lambda_9)+\min(w,z)(\lambda_2-\lambda_8)]/3$. Both differences are nonnegative. The common sharp lower bound is the endpoint optimum. On the segment from the endpoint to its optimal refinement, trace-normalized witnesses are convex combinations of the trace-normalized ends, so the sharp common lower bound is $1/21$.

## Strict exclusion for all two-sided positive diagonal Choi filters

Let $W_0$ be the unnormalized Choi witness with block $2I_3-J_3$ on $\{|ii\rangle\}$, ones on $|i,i+1\rangle$ (indices cyclic) and zeros in the other three sectors. This is the standard Choi witness up to normalization and reversal of the cyclic orientation. AJR Theorem 2 already excludes the unfiltered Choi map, including the witness variations obtainable by varying its input vector, which cover one-sided local filtering. The bound here allows independent positive diagonal filters on both factors. The published Choi map is positive and indecomposable, and an invertible local congruence preserves both properties of its witness. For indecomposability, take a PPT state detected before the filter and apply the inverse local congruence, then renormalize. [AJR, §§5.2–5.3](https://arxiv.org/html/1405.5853v3)

For $F=\operatorname{diag}(\sqrt{a_i})\otimes\operatorname{diag}(\sqrt{b_i})$ with $a_i,b_i>0$, set $W=FW_0F$, $x_i=a_i b_i$, $q_i=a_i b_{i+1}$, $S=\sum_i x_i$, $Q=\sum_i q_i$, and $P=\prod_i x_i=\prod_i q_i$. The nontrivial block is $M=2\operatorname{diag}(x_i)-vv^T$, $v_i=\sqrt{x_i}$. The scalar blocks are the three $q_i$ and three zeros. The trace is $T=S+Q$.

The block $M$ is congruent to $2I_3-J_3$ and has exactly one negative eigenvalue, $-r$. Its $2\times2$ principal minors vanish and its determinant is $-4P$. Therefore $r^2(r+S)=4P$, with a unique positive root. AM–GM gives $S,Q\ge3P^{1/3}$, and the increasing cubic at $P^{1/3}$ gives $r\le P^{1/3}$. Also $SI-M=\sum_{i<j}(\sqrt{x_j}e_i+\sqrt{x_i}e_j)(\sqrt{x_j}e_i+\sqrt{x_i}e_j)^T\succeq0$. Hence

$$T\ge6r,\qquad T-\lambda_{\max}(W)\ge\min(S,Q)\ge3r.$$

Set $\delta=r/49$. The largest eigenvalue of $W-\delta I$ is positive, since $\lambda_{\max}(W)\ge T/9$. The sum of the magnitudes of negative eigenvalues of $W-\delta I$ is at most $r+8\delta$, and the gap between its trace and largest eigenvalue is at least $3r-8\delta\ge r+8\delta$. Upon normalizing by the new trace $T-9\delta>0$, the negative sum is $-t$ with $0\le t\le(r+8\delta)/(6r-9\delta)=1/5$, and the maximum eigenvalue is $\mu\le1-t$. In this branch of AJR Lemma 2,

$$f(-t)=\frac{\sqrt{1-4t-4t^2}+2t+3}{4}\ge1-t,$$

because $1-4t-4t^2-(1-6t)^2=8t(1-5t)\ge0$. Applying AJR to the shifted witness proves **$\operatorname{Tr}(W\rho)\ge r/49>0$ for every two-qutrit APPT $\rho$**. In trace-one units the bound is $r/(49T)$. The analytic proof is uniform in the six positive diagonal weights. The interval script separately checks numerical instances with exact rational endpoints of relative width below $10^{-55}$, including an ill-conditioned pair of filters.

## Replay

Run from this folder using `python3 -B` with each script below. The runs took seconds or less, without a `nice` wrapper.

- [`scripts/screen_appt.py`](../scripts/screen_appt.py) builds the matrices from their blocks and runs the all-nine-variable SDP.
- [`scripts/certify_appt.py`](../scripts/certify_appt.py) replays the exact boundary, primal and dual checks without the numerical solver.
- [`scripts/verify_filtered_choi.py`](../scripts/verify_filtered_choi.py) independently checks the cubic and the shift inequalities on rational filters. The preceding derivation establishes the continuum result.

Certificate replays and cross-checks were performed locally. External Astra review was skipped under the no-upload instruction.

The next candidate experiment would use a different indecomposable witness whose trace-normalized spectrum falls outside AJR Lemma 2, and test it with the same SDP and strict certificate criteria.
