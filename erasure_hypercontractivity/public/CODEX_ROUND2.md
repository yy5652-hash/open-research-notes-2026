PARTIAL RESULT
Proved all-\(n\) sufficient retention bounds on both sides of \(2\), and local validity at the sharp classical boundary for \(1<p<q\le 2p+2\).
Global classical-to-quantum tensorization at the remaining parameters is open here, including \((n,p,q,r)=(3,3,6,2/5)\).

# Codex round 2 · Qubit erasure hypercontractivity · 2026-11-26

The universal proposal in [the problem statement](../PUBLIC_NOTE.md#problem) remains refuted by the one-bit witnesses. The remaining question is whether the actual classical one-bit admissible region tensorizes on arbitrary quantum inputs. The [referee's requested fix](REVIEW_of_CODEX_ROUND1.md) concerns only the final sentence of round 1. A matrix-valued bound would be needed for that proposed induction. Other routes to an \(n\ge3\) theorem remain possible. This round uses moment comparison and trace duality for a global bound, then expands about a product of one-qubit factors for the sharp boundary.

## 1 · All-\(n\) bounds from the crossing range

For \(Q>2\), define the exact classical threshold for \(2\to Q\) by
\[
 R_2(Q)=\inf_{0<t\le1}
 \frac{(1+t^2)^{Q/2}-1}{\tfrac12[(1+t)^Q+(1-t)^Q]-1}.
\]
Writing a nonzero nonnegative bit as \(m(1+t,1-t)\) with \(0\le t\le1\) proves this formula. By the Nair–Wang boundary criterion and the quadratic expansion at \(t=0\), \(R_2(Q)=1/(Q-1)\) for \(2<Q\le6\). Use the corrected Appendix D theorem from round 1, with actual one-bit contraction as its base case. [Nair–Wang, Theorem 3](https://staff.ie.cuhk.edu.hk/~cnair/pub/papers/HC/BEC.pdf) · [Bao et al., Appendix D](https://arxiv.org/html/2311.14321v2#App4) · [Round 1, §5](CODEX_ROUND1.md#5--correction-of-the-crossing-range-base-case)

For every \(n\) and every complex input, the erasure inequality holds under either condition:

- \(2<p<q\) and \(r\le R_2(2q/p)\). In particular, \(r\le p/(2q-p)\) suffices when \(q\le3p\). This gives \(r\le1/3\) for \(p=3,\ q=6\).
- \(1<p<q<2\) and \(r\le q(p-1)/(pq+q-2p)\). At \(p=4/3,\ q=3/2\) this gives \(r\le3/5\), compared with \(4/9\) from Case 2 of Bao et al. and the classical upper bound \(2/3\). [Bao et al., Theorem 3.2](https://arxiv.org/html/2311.14321v2#S3)

**Tracial model.** Index the direct-sum output blocks by retained subsets \(R\subseteq[n]\). Put \(w_R=r^{|R|}(1-r)^{n-|R|}\), \(T(X)_R=\tau_{[n]\setminus R}X\), and give the output the trace \(\omega_r(Y)=\sum_R w_R\tau_R^{\rm norm}(Y_R)\), where \(\tau_R^{\rm norm}\) denotes the normalized full trace on the retained subsystem. Use the normalized full trace \(\tau=2^{-n}\operatorname{Tr}\) on the input. This makes \(T\) a unital completely positive trace-preserving map between the two tracial algebras, and \(\|T(X)\|_{q,\omega_r}^q=F_{n,q,r}(X)\). Its trace adjoint is
\[
 T^\dagger(Y)=\sum_R w_R(Y_R\otimes I_{R^c}),
\]
with factors placed in their original site order. This follows by normalized partial-trace duality. The adjoint is also unital and completely positive. Work with \(0<r<1\) so the output trace is faithful. The \(r=0\) estimate follows from \(|\tau X|\le\|X\|_p\).

**Moment comparison.** Let \(L\) be a unital completely positive map between finite-dimensional algebras with tracial states. If \(\|L\|_{a\to b}\le1\) for \(1\le a\le b\), then \(\|L\|_{sa\to sb}\le1\) for \(s\ge1\). For \(Z\succeq0\) diagonalize \(LZ\) on each output block. For each eigenvector \(v\) with eigenvalue \(\lambda\), apply scalar Jensen first to the state \(Z\mapsto\langle v,LZ\,v\rangle\), then to the spectral measure of \(L(Z^s)\) at \(v\). This gives
\[
 \lambda^{sb}\le \langle v,L(Z^s)v\rangle^b\le\langle v,(L(Z^s))^b v\rangle.
\]
Summing with the tracial weights gives \(\|LZ\|_{sb}^s\le\|L(Z^s)\|_b\le\|Z^s\|_a=\|Z\|_{sa}^s\). For arbitrary \(Z\), apply \(L\) blockwise to the positive polar block with diagonal \(|Z^*|,|Z|\) and off-diagonal \(Z,Z^*\). An off-diagonal block of a positive block matrix has \(sb\)-norm bounded by the geometric mean of the diagonal \(sb\)-norms, by contraction factorization and Schatten Hölder in each weighted tracial algebra. This proves the all-input estimate. The spectral Jensen argument is an instance of standard majorization for unital positive maps. [Antezana–Massey–Stojanoff](https://arxiv.org/abs/math/0411442) · [Round 1, §3](CODEX_ROUND1.md#3--exact-certificate-for-all-two-qubit-inputs)

For \(p>2\), apply the comparison to \(T\) with \((a,b,s)=(2,2q/p,p/2)\). The anchor is exactly the corrected crossing-range estimate under \(r\le R_2(2q/p)\).

For \(q<2\), let \(p'=p/(p-1)\), \(q'=q/(q-1)\), and \(b=2p'/q'>2\). The crossing-range anchor is \(T:L^{b'}\to L^2\), where \(b'=b/(b-1)\). Its one-bit classical criterion at the correlation boundary holds for every \(b'>1\), since the output exponent is \(2\). Thus the anchor holds for \(r\le b'-1\). Equivalently, its squared output \(2\)-norm is exactly the squared \(2\)-norm of the product depolarizing map with Pauli retention amplitude \(\sqrt r\), by orthogonality and retention probability \(r^{|U|}\) on Pauli support \(U\). King's depolarizing bound gives the same anchor. Dualize to \(T^\dagger:L^2\to L^b\), apply the comparison with \(s=q'/2\), and dualize again to \(T:L^p\to L^q\). Here \(b'-1=q(p-1)/(pq+q-2p)\). [King, qubit depolarizing hypercontractivity](https://arxiv.org/abs/1210.8412)

For the subquadratic case let \(v=q-1\) and \(h=(p-1)/(q-1)\). The bound is \(h(1+v)/(2+hv-h)\). Its strict improvement over \(h^2\) follows from \(1+v-h(2+hv-h)=(1-h)^2+v(1-h^2)>0\). Its difference from \(h\) has the sign of \(-(1-v)(1-h)\), so the sharp boundary is still higher. As a cross-check, the same exponents arise by reciprocally interpolating the forward \(2\to2q/p\) anchor with \(\infty\to\infty\), and the adjoint \(2\to b\) anchor with \(\infty\to\infty\). Both \(\infty\)-norm contractions follow from unital complete positivity.

## 2 · Local validity at the classical boundary, including \(q=2p+2\)

Fix \(n\), \(1<p<q\le2p+2\), and \(r=(p-1)/(q-1)\). There is a neighborhood of \(I\) in the positive definite slice \(\tau X=1\) on which \(G(X)=\|X\|_p^q-F_{n,q,r}(X)\ge0\), with equality only at \(I\). The radius here may depend on \(n,p,q\). By homogeneity and the polar-block argument this also bounds every complex \(X\) whose singular values, divided by their mean, are sufficiently close to \(1\).

Write \(E_R\) for normalized partial trace with the identity reinserted and use \(\|\cdot\|_2\) for the normalized Hilbert–Schmidt norm. Decompose \(X-I\) into its mutually orthogonal Pauli support components. Let \(A_i\) be its single-site component on \(i\), with eigenvalues \(\pm a_i\) on that qubit. Put
\[
 P=\prod_i(I+A_i),\qquad W=X-P,\qquad a=\Big(\sum_i a_i^2\Big)^{1/2}.
\]
The second and higher site-support subspace \(\mathcal V\) contains \(W\), since \(P\) has the same scalar and single-site components as \(X\). For \(V=\sum_{|U|\ge2}V_U\in\mathcal V\) Hermitian, Taylor expansion at \(I\) yields
\[
 \tfrac12 D^2 G(I)[V,V]
 =\tfrac{q(p-1)}2\sum_{|U|\ge2}(1-r^{|U|-1})\|V_U\|_2^2 .
\]
Indeed \(E_R\) fixes exactly the components supported in \(R\), with probability \(r^{|U|}\), and the trace-zero condition removes the square of the linear term on the input side. Since \(r<1\), continuity of the Hessian on the finite-dimensional positive definite cone gives \(\tfrac12D^2G(Y)[V,V]\ge c\|V\|_2^2\) throughout a sufficiently small neighborhood of \(I\), for some \(c>0\). Both \(P\) and \(X\) approach \(I\) there, so the whole segment between them lies in a ball with that bound.

For the bit \(I+tZ\), with \(Z=\operatorname{diag}(1,-1)\), write its gap as \(g(t)\). The linear and quadratic coefficients vanish and the function is even. The quartic coefficient is \(q(p-1)(q-p)(2p+2-q)/24\). At \(q=2p+2\), the sixth coefficient is \(p(p-1)(p+1)^2(p+2)/90>0\). To obtain it, put \(m_s(t)=((1+t)^s+(1-t)^s)/2\), expand \(m_p(t)^{q/p}-r m_q(t)-(1-r)\), and use
\[
 [t^6]g(t)=\tfrac qp\binom p6+2\binom{q/p}2\binom p2\binom p4+
              \binom{q/p}3\binom p2^3-r\binom q6.
\]
Thus \(g(t)=d\,t^{2k}+O(t^{2k+2})\) with \(d>0\) and \(k=2\) in the strict parameter range or \(k=3\) at the endpoint. Both moments factor on \(P\). Telescoping their products yields \(G(P)\ge c_1\sum_i a_i^{2k}\ge c_2 a^{2k}\) for small \(a\). The other factors in each telescoping term are positive and tend to one.

To control the gradient on the whole matrix algebra, let \(Z_i=A_i/a_i\) on qubit \(i\) when \(a_i>0\), and take an arbitrary traceless qubit involution when \(a_i=0\). Define local factors
\[
 U_i=m_p(a_i)^{q/p-1}(I+A_i)^{p-1},\qquad
 V_i=r(I+A_i)^{q-1}+(1-r)I.
\]
Differentiating the two global moments gives \(D G(P)[W]=q\tau[(\bigotimes_i U_i-\bigotimes_i V_i)W]\). This follows from \(D\tau(Y^s)[B]=s\tau(Y^{s-1}B)\), self-adjointness of \(E_R\) in the trace pairing, and independence of the flags. On each qubit the \(Z_i\) coefficient of \(U_i-V_i\) is \(g'(a_i)/q\), by differentiating the bit gap in the \(Z_i\) direction. The identity coefficient is \(g(a_i)-a_i g'(a_i)/q\), by pairing with \(I+A_i\). Hence \(\|U_i-V_i\|_\infty=O(a_i^{2k-1})\), and telescoping the tensor products gives \(|D G(P)[W]|\le C a^{2k-1}\|W\|_2\) for fixed \(n\). Integrate the Hessian along \(P+tW\) and absorb the mixed term to obtain
\[
 G(X)\ge c_2 a^{2k}-C'a^{4k-2}+\tfrac c2\|W\|_2^2.
\]
Shrinking the neighborhood makes this positive unless \(a=0\) and \(W=0\). This controls noncommuting transverse directions, even at the endpoint where the one-site quartic vanishes.

## 3 · Verification and remaining global step

The [exact script](../scripts/round2_exact.py) expands powers by direct rational matrix-polynomial multiplication on three qubits. For its noncommuting paths \(P(t)+t^kW\), the first nonzero gap coefficients are \(936/5\) at \((p,q,r)=(3,6,2/5)\), and \(162760/147\) at \((3,8,2/7)\). It also checked 48 forward and 16 adjoint three-qubit inequalities on seeded positive inputs, including forward tests at both sharp boundary points. Those checks cover finite samples. The all-input claims follow from the proofs above. The exact matrix checks and independent reciprocal interpolation calculation ran locally.

For a global attack, any PSD maximizer of \(F\) on \(\tau(X^p)=1\) is positive definite when \(0<r<1\). If \(X\) has a kernel, adding \(t\) times its kernel projector incurs an \(O(t^p)\) normalization cost, increases the fully erased moment at order \(t\), and weakly increases every other moment by PSD monotonicity of the trace of powers. The finite-dimensional maximum exists by compactness, and its stationarity condition is
\[
 \sum_R w_R(E_R X)^{q-1}=F_{n,q,r}(X)\,X^{p-1}.
\]
This follows by differentiating and pairing with \(X\) to fix the Lagrange multiplier. The next test is the nonconstant positive definite solutions of this equation away from the proved neighborhood, starting at \((n,p,q,r)=(3,3,6,2/5)\). The global boundary for \(n\ge3\) outside the crossing range and the rest of the one-bit admissible interior beyond §1 remain unresolved here.

## 4 · Short literature re-check · 2026-11-26

- Queries included “quantum erasure hypercontractivity tensorization p>2,” “erasure hypercontractivity Jensen power scaling,” and “quantum erasure hypercontractivity fourth order identity perturbation.” Bao et al. give the crossing induction and square retention condition. The nearby 2026 tensorization paper studies depolarizing semigroups and discusses erasure as an extension. The 2026 noisy-entanglement paper cites the erasure theorem in an application. The Jensen and interpolation tools used above are standard. [Bao et al.](https://arxiv.org/abs/2311.14321) · [CWI manuscript](https://ir.cwi.nl/pub/35176/) · [Dong et al., 2026](https://arxiv.org/html/2606.17729) · [Noisy-entanglement application, 2026](https://arxiv.org/html/2609.05122#S3.SS5)
- The same terms were searched with site restrictions for Zenodo, GitHub including OpenAI Math, Preprints.org, OpenReview, HexagonMath, ResearchGate and Google Scholar. Searches on author names returned the original paper and publication listings. The closest GitHub hit was a quantum boolean analysis seminar. No matching statement of the explicit retention bounds or the local product-perturbation result surfaced in the accessible results. These searches leave priority undetermined. [GitHub seminar](https://github.com/hongseok-yang/quantum-boolean-analysis) · [OpenAI Math](https://github.com/openai/math)
