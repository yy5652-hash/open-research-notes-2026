PARTIAL RESULT
For a fixed regular quadrilateral, ordinary feasibility reduces to at most two explicit column-weight candidates. Positive-scale routed frames at B project into a certified proper real-analytic zero set on each elliptic curve.
Exhaustive checks of the ordinary quadrilaterals and the exceptional routed sets remain open. The certified global infidelity interval is [0, 8.7508e-7].

## Scope and rank premise

The instance is Conjecture 2 of Francalanci et al. for input `(1,1,1,1,0)`, herald `(1,0)`, and three data modes. Its premise is maximal generic HLO rank \(19=2D-1\), with \(D=10\). The paper reports rank 19 numerically. The rational calculation in `exact_rank2.py`, run with its writing tail omitted, gives rank 19 and minor determinant \(102\pmod{1009}\). For the unnormalised vector \(\Phi\), multiplying the normalised derivative by \(P^{3/2}\), where \(P=\|\Phi\|^2\), gives the analytic numerator \(P\partial\Phi-\Phi\operatorname{Re}\langle\Phi,\partial\Phi\rangle\). Its nonzero minor at the rational unitary is analytic on connected \(U(5)\), so its exceptional set has measure zero. An occupied input row phase supplies any common output phase. Density on the sphere is therefore equivalent to density of the projective rays. [Original Conjecture 2 and Table I](https://arxiv.org/html/2606.19470v1)

The exact decimal and stored binary64 readings of B are treated separately. The previous certificates exclude coincident sides and zero common herald scale at B. They bound the infidelity of the closed projectively real locus, including all singular cubics and the \(U_{54}=0\) output class, below by \(1.52587\times10^{-5}\). Rounds 2 and 3 mostly expanded local covers and certified signed inverse boxes. This round switches to algebraic elimination in the two outstanding branches. Section 2 drops the four independent weight searches. Section 3 projects the routed slope out before attempting a base search.

## Column weights via one real quadratic

Fix a distinct-side quadrilateral in general position giving \(F\sim e_3(m_1,m_2,m_3,m_4)\). The four complex rows \(m_i\) are in the common-herald gauge of Round 2. Put \(v=\sum_i t_i m_i\), for nonnegative real weights \(t_i\), and let \(*\) mean conjugate transpose. Column orthogonality gives the Round 3 criterion

\[
I_3=\sum_{i=1}^4 t_i m_i^*m_i +\tau v^*v.\tag{1}
\]

For an ordinary frame all \(t_i>0\) and \(\tau>0\). To see sufficiency, take \(k^2=\tau/(1+\tau\sum t_i)\), \(c_5=(1+\tau\sum t_i)^{-1/2}\), and put the first four visible rows equal to \((\sqrt{t_i}m_i,k\sqrt{t_i})\) and the fifth equal to \((-\sqrt\tau v,c_5)\). The data and occupied-herald columns are orthonormal by (1) and the definition of \(v\). Complete them to a unitary. The heralded cubic equals \(k\prod_i\sqrt{t_i}\ e_3(m)\). With exactly one zero weight, the other four visible rows form a square isometry. The three surviving occupied rows thus have \(m_i m_j^*=-k^2\) for distinct survivors. Round 2's routed approximation then gives the limiting lift. Conversely those three orthogonal visible rows, after normalisation and completion in four dimensions, yield (1) with the routed weight zero, unless \(c_5=0\). That exception forces a nonzero real relation among the four \(m_i\), as does \(v=0\) for any nonzero nonnegative weights. A real relation expresses one row as a real combination of an independent triple, making \(e_3(m)\) projectively real. B excludes it. Thus both directions apply to B.

Choose \(S\) with rows \(m_1,m_2,m_3\), write \(m_4=rS\), and set \(J=(SS^*)^{-1}\). General position makes \(S\) invertible and each \(r_i\ne0\). Congruence transforms (1) into

\[
J=\operatorname{diag}(t_1,t_2,t_3)+t_4r^*r+\tau e^*e,
\qquad e=(t_1,t_2,t_3)+t_4r.\tag{2}
\]

For \(t=t_4\), write \(R_{ij}(t)=J_{ij}-t\bar r_i r_j\) off the diagonal. Define the real polynomial

\[
q(t)=\operatorname{Im}\big(R_{12}(t)R_{23}(t)R_{31}(t)\big).\tag{3}
\]

For physical weights \(R=\tau e^*e\), so this cyclic product is real and nonnegative. Its cubic coefficient is \(-|r_1r_2r_3|^2\). Hence \(q\) has degree at most two. Physical \(t\) lies in \([0,\|m_4\|^{-2}]\) since \(t m_4^*m_4\preceq I\). If \(q\) is nonzero, only its real roots in this interval are candidates.

For a candidate with three nonzero edges \(x=R_{12},y=R_{23},z=R_{31}\), require \(xyz>0\) real. The unique positive semidefinite rank-one completion has diagonal \((|xz/y|,|xy/z|,|yz/x|)\). Indeed if \(d=|xz/y|\), the row \((\sqrt d,x/\sqrt d,\bar z/\sqrt d)\) gives exactly these edges and diagonal. Recover \(t_i=J_{ii}-t|r_i|^2-R_{ii}\) for \(i=1,2,3\). Require nonnegative weights, \(e\ne0\), and

\[
\|e\|^2 R=\operatorname{tr}(R)e^*e.\tag{4}
\]

These tests are sufficient by (2), with \(\tau=\operatorname{tr}(R)/\|e\|^2>0\). Their positive-weight case is ordinary and their one-zero-weight case is routed. At a root with exactly two nonzero edges no rank-one completion exists. With one edge, a supported two-by-two rank-one block has one positive diagonal parameter with the product of its two diagonal entries equal to the squared edge modulus. With no edges, a rank-one diagonal completion has exactly one positive entry. These sparse cases still require (4) and the weight signs. An identically zero \(q\) leaves the full interval for \(t\). The verifier retains these exceptional cases as unresolved whenever it cannot exclude them by a rigorous sign.

### Compact weight test including exceptional pivots

For each fixed nondegenerate frame at B take \(a_i=t_i\|m_i\|^2\), \(S_a=\sum_i a_i\). Then an equivalent closed-domain test is

\[
0\le a_i\le 1,\quad 2\le S_a\le3,\qquad
\|v\|^2\Big(I_3-\sum_i t_i m_i^*m_i\Big)=(3-S_a)v^*v,
\qquad t_i=a_i/\|m_i\|^2.\tag{5}
\]

For necessity, each rank-one summand in (1) is bounded by \(I_3\). The fifth visible row in the column construction has squared norm \(\tau\|v\|^2+c_5^2\le1\), so \(3-S_a=\tau\|v\|^2<1\). For sufficiency, \(S_a\ge2\) gives a nonzero weight and the real-locus result excludes \(v=0\). Equation (5) therefore gives (1) with \(\tau=(3-S_a)/\|v\|^2\ge0\). The column construction makes \(S_a=2\) impossible by its fifth-row bound. At \(S_a=3\), the construction has \(k=0\) and the occupied data rows with nonzero weights are orthogonal in the common-herald Gram sense after completion. More explicitly, if all four weights are positive, the four data rows \(\sqrt{t_i}m_i\) are the upper part of an isometry and can be completed with one vacuum column to an orthogonal four-row frame at \(s=0\). If only three weights are positive they are a square isometry, giving the zero-scale routed case. Both were excluded in Round 2. Two or fewer nonzero weights cannot give rank three in (1), since \(v\) is in their span. Thus (5) applies to the two remaining distinct-side sheets. This is compactness of the weight domain at fixed rows. It is also a uniform closed test on compact charts of continuous, nonvanishing row representatives, with no division by a potentially zero weighted mean. Coverage of chart boundaries in the base still requires the separate geometric limit analysis.

`codex4_weights.py` verifies the quadratic on exact positive controls: an ordinary unitary given by two Gaussian-rational Householder reflections and a routed configuration with three signed real rows and a complex fourth row. It recovers the known weights with radii below \(10^{-65}\). For B it tests both sheets on deterministic four-real-dimensional dyadic squares with component half-width \(2^{-40}\). The centers are \(x=(j+ik)/16\), \(j\in\{-3,1,5\}, k\in\{-2,3\}\), and \(p=(l+in)/8\), \(l\in\{-2,1,4\}, n\in\{-3,2\}\), in the gauges of `charts` and `frame`. At each box a leading coefficient separated from zero and a negative discriminant exclude all real roots, or a positive discriminant bounds both roots and each is rigorously rejected. Both input conventions give these counts.

| Torsion type | Negative discriminant | Both candidates rejected | Unresolved |
|---|---:|---:|---:|
| 0 | 16 | 54 | 2 |
| 1 | 25 | 40 | 7 |
| 2 | 36 | 36 | 0 |

## Projecting the routed test to the elliptic base

Fix a torsion type. Use the opposite pair \(P,Q=P+T_2\) and lines \(D,A,B'\) of Round 2. Scale the target in this gauge to \(c_a=1\). Let \(a=m_A/c_a\), \(b=m_B/c_b\), \(c=c_b/c_a\), \(m=m_D/c_a\). The surviving sides are \(D+(p+H)A,D+(p-H)A,L=D+v B'\); the routed side has fourth slope \(b/v\). Here

\[
p=N_p(v)/D_p(v),\quad N_p(v)=-cv^2+mv-cb,\quad D_p(v)=2v,
\quad H^2=p^2-a,\quad J_0=(v-b/v)/2.
\]

Use the inner product linear in the first slot. Set \(d=\|D\|^2\), \(a_d=\langle A,D\rangle\), \(d_b=\langle D,B'\rangle\), \(a_a=\|A\|^2\), \(a_b=\langle A,B'\rangle\). The equality \(h_{13}=h_{23}\) forces \(\langle D+pA,L\rangle=0\), hence \(w=\bar v=N(v)/D_r(v)\), where

\[
N=-dD_p-a_dN_p,\qquad D_r=d_bD_p+a_bN_p.\tag{6}
\]

At a distinct-side frame \(v,H,J_0,c\ne0\). The cross Gram determinant is nonzero away from a perpendicular opposite pair, so (6) has no common numerator and denominator root there. The physical \(v\) is finite and \(D_r(v)\ne0\). Write \(\overline{W}\) for conjugating the coefficients of a polynomial and \(W^{[k]}(s,t)=t^k W(s/t)\). The fixed-point quintic of Round 2 is

\[
f(v)=\bar N^{[2]}(N,D_r)-v\bar D_r^{[2]}(N,D_r).
\]

The new elimination uses two further univariate polynomials. Define \(h=N_p^2-aD_p^2\), \(u=\bar a_dD_p+a_aN_p\), \(k=\bar a_d+\bar a_bv\). The reality of \(h_{12}\) requires \(H\langle A,D+pA\rangle\in\mathbb R\), hence \(H^2\langle A,D+pA\rangle^2\in\mathbb R\). Under (6), subtract its conjugate and clear denominators. This gives \(g_{12}\) below. For \(h_{13}=4H^2\bar J_0\langle A,L\rangle/c\), the same procedure applied to its reality gives \(g_{13}\).

\[
\begin{aligned}
g_{12}&=h\big(\bar u^{[2]}(N,D_r)\big)^2-\bar h^{[4]}(N,D_r)u^2,\\
g_{13}&=\bar c\,hN(N^2-\bar bD_r^2)(a_dD_r+a_b N)
       -cv\,\bar h^{[4]}(N,D_r)(v^2-b)k .
\end{aligned}
\]

Both have degree at most 12. Every physical routed slope is a common root of \(f,g_{12},g_{13}\). In particular both resultants vanish. A stronger complex-root test is to take the six resultants of \(f\) with \(g_{12}+j g_{13}\) for \(j=0,\ldots,5\), using homogeneous degrees \((5,12)\). With five finite roots, the root product shows their resultant as a polynomial in \(j\) has degree at most five and vanishes identically exactly when some root satisfies both reality polynomials. The analogous product in projective root coordinates handles a root at infinity when \(f\) is a nonzero binary form. Even this joint complex test leaves conjugacy, the actual equality of the real Gram entries, their sign, and any cleared denominators to check.

For B the resultant of \(f\) and \(g_{12}\), and separately that of \(f\) and \(g_{13}\), is nonzero at \(x=5/16+7i/32\) on both elliptic sheets for each torsion type. The verifier encloses all five quintic roots in disjoint disks by Rouché's theorem. On each disk boundary the linear Taylor term strictly dominates the sum of the constant and higher terms. The hypotheses hold for every polynomial whose coefficients are in the stated balls. Multiplying the five lower modulus bounds for each \(g\) over these disks by \(|f_5|^{12}\) certifies nonvanishing of the resultant. In the printed gauge the minima over the six points exceed \(0.22\) and \(10^{-7}\), respectively, under both conventions. A routed control with exact survivor orthogonality satisfies all three polynomial equations in the same implementation.

**Global consequence for the routed branch.** In the affine elliptic model the line gauges and the target coefficients in (6) are rational in \(x,y\). Their poles, flex exceptions, and the zeros of their required nonzero meromorphic divisors are finite. They are genuine restrictions on the chosen gauge, with nonvanishing at the certified regular sample. Away from this finite set the resultants are real analytic in \((x,y,\bar x,\bar y)\), obtained by restriction to the connected punctured elliptic curve. One can equivalently clear the base denominators locally. The squares of the resultants' moduli are real analytic and nonzero at the certified point. Each resultant zero set has empty interior and surface measure zero. Perpendicular pairs were separately excluded by the earlier finite certificate, and an all-flex configuration was excluded in Round 2. Any remaining positive-scale routed configuration at B must therefore project into an explicit proper real-analytic subset on its regular elliptic chart, with the finite gauge exceptions retained when needed. This theorem excludes an open dense set of opposite vertices. It leaves the common resultant zeros themselves, possibly positive-dimensional, to be checked. [Real-analytic zero-set theorem](https://arxiv.org/abs/1512.07276)

For an interval pilot I used the quintic disks with the original orthogonality, phase, magnitude, and sign tests. At dyadic component radius \(2^{-24}\) on the 25 centers \(x=(3j+1+i(3k+1))/4\), \(j,k=-2,\ldots,2\), per torsion type, both input conventions exclude all routed slopes on both sheets of 51 base squares, one sheet on another 11, and neither on 13. This certifies 113 individual sheets. A separate 300-second breadth-first run over the 15 full base charts, capped at depth 9, found zero excluded boxes and left pending or unresolved boxes in every chart. Coefficient dependency made the Rouché disks too broad on coarse boxes. This pilot gives no additional global exclusion. The explicit resultant projection offers a lower-dimensional next step without uniform subdivision at the depth needed for root transport.

## Round 3 referee corrections

- The rank premise and phase argument are in the first section. The upper endpoint of the global bound is witnessed at **positive success**, as checked anew for each convention by `codex4_boundary_replay.py`.
- The seven Taylor boxes around low-residual candidates use the **exact Arb midpoints of the parsed decimals** as centers. This is the center construction in the replay, with no claim about the boundary of equally wide literal-decimal squares.
- The old boundary projection used the exact-decimal stored dyadics in both modes. The new script independently refines and Krawczyk-certifies the true 31-dimensional boundary root in each mode, each with component radius \(10^{-65}\), and projects each of six vertices into each of three original chart models. All 18 projections per mode lie in the original \(2^{-26}\)-half-width squares. Maximum component displacement is below \(5.820\times10^{-30}\) in decimal and \(5.720\times10^{-16}\) in binary64. The certified binary64 stationary infidelity is enclosed around \(8.750798555180293522364174920161297540001722885724464395096\times10^{-7}\), with radius below \(3.33\times10^{-65}\). The positive-success witness in binary64 gives \(8.75079855529840029\times10^{-7}\); in decimal it gives \(8.75079855529815720\times10^{-7}\).
- Round 3's weights lie **in** \([0,1]^4\). The physical inequalities \(2<\sum a_i<3\) and \(v\ne0\) describe an open restriction. Equation (5) above establishes the separate closed-domain test at B.
- The three shortlist counts \(36,36,43\) are attempts. The searches found zero **certified physical roots**. Skipped Newton or Krawczyk attempts furnish no exclusion of their neighborhoods. The seven separately interval-covered candidates retain their stated exclusions.
- The native residual selector is `argv[3]`, the third argument after the executable. The referee's replay recorded inherited niceness 15 after `setpriority` was denied. Round 4 did not invoke `nice` and used one long process with a timeout.

## Novelty and replay

On 2026-11-26 I searched the original title, `2606.19470`, `heralded linear optics global reachability`, `ternary cubic complete quadrilateral Hermitian orthogonality`, and `rank-one diagonal completion quadratic`, including 2024–2026 arXiv results and author pages. I checked indexed results restricted to Zenodo, GitHub including `openai/math`, Preprints.org, OpenReview, hexagonmath.org, and ResearchGate. Direct Google Scholar lookup did not return a usable page. I found the authors' Jacobian-rank code, Parellada's numerical optimisation, Aralov et al.'s wider resource construction, and Singh et al.'s polynomial infeasibility for other target settings. The classical matrix-completion literature treats the rank-one PSD edge test. The round-specific contributions are use of that rank-one test to recover the optical column weights by a quadratic, and the target-specific projected routed obstruction. I found no earlier instance of either reduction for this exact architecture in the sources checked. This is a provisional novelty assessment. [Authors' rank code](https://github.com/TommasoFrancalanci/hlo_jacobian_rank) · [Parellada](https://arxiv.org/abs/2609.07890) · [Aralov et al.](https://arxiv.org/abs/2507.19397) · [Singh et al.](https://arxiv.org/abs/2602.09495) · [Rank-one completion](https://math.mit.edu/icg/papers/rank-one-completion.pdf)

The read-only, ephemeral Astra review command failed at app-server initialization with `Operation not permitted`. The formula derivations and exact controls above ran locally. Context7 returned a monthly-quota error; the installed python-flint 0.9.0 and NumPy 2.5.5 operations were checked against their official documentation. NumPy is used only to seed disk centers. [python-flint](https://python-flint.readthedocs.io/en/latest/acb_poly.html) · [NumPy 2.5](https://numpy.org/doc/2.5/reference/generated/numpy.roots.html)

```zsh
set -e -o pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=python3
for mode in decimal binary64; do
  export CODEX_B_STORAGE=$mode
  timeout 40 "$py" -B codex4_routed.py --patches | head -25
  timeout 40 "$py" -B codex4_weights.py | head -15
  timeout 40 "$py" -B codex4_boundary_replay.py | head -12
done
export CODEX_B_STORAGE=decimal
timeout 330 "$py" -B codex4_routed.py --cover --seconds 300 --depth 9 | head -35
```

The next proof step is to isolate the common routed resultant zeros in the physical real slice, retain only conjugate-slope roots, and check the remaining Gram equality there. For the ordinary branch, the two quadratic candidates and their alignment residual offer a direct interval test on the four-real-dimensional quadrilateral family. Degree drops, zero-edge cases, and charts approaching collisions need (5) or separate handling. The global decision at B remains open.
