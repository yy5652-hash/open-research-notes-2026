# Independent referee report on CODEX_ROUND3

**Verdict — VALID WITH FIXES as a partial result.** The independent check certifies infidelity greater than $1.52587\times10^{-5}$ from $B$ for the closed projectively real locus under both input conventions. The perpendicular-pair and stated finite slope exclusions also survive. The global infidelity remains in $[0,8.7508\times10^{-7}]$. Two claims about what the replay certifies need the corrections below.

## Claim-by-claim review

Line numbers refer to [CODEX_ROUND3.md](CODEX_ROUND3.md). This folder contains no PROOF*.md. The earlier proof record is [CODEX_ROUND.md](CODEX_ROUND.md) and [CODEX_ROUND2.md](CODEX_ROUND2.md), checked against [STATEMENT.md](STATEMENT.md) and [STATUS.md](STATUS.md).

| Lines and claim | Verdict | Check or required correction |
|---|---|---|
| 3, 5–9. Setting, target and global interval | **VALID WITH FIXES** | Replace “dimension hypothesis” with generic rank $19=2D-1$. The source reports that rank numerically. The local rational check gives rank 19 and determinant $102\bmod1009$. A nonzero cleared analytic minor on connected $U(5)$ gives the generic-rank premise. Global phase can be supplied by an occupied input row phase, so the projective closure test agrees with density on the sphere. Round 1 reproduced its decimal boundary value and an actual positive-success example with infidelity $8.75079855529816\times10^{-7}<8.7508\times10^{-7}$. The binary64 replay also passes the upper bound. |
| 13–18. Invariants and projectively real gap | **VALID** | Fock-to-tensor conversion has the stated factor. Four brackets give weight $(\det C)^4$. Hessian covariance and directional differentiation give weight $(\det C)^6$ for $T$. Taking $\operatorname{Im}(S^3\overline{T}^2)$ extends the real-locus vanishing across zeros of $T$ and to the closure. For the one-point Weierstrass calibration, the scaling $(x,y,z)\mapsto(t^2x,t^3y,z)$ forces the restrictions to be proportional to the linear and constant Weierstrass coefficients, respectively. The cross-ratio enclosure agrees. The log-Hessian bounds and combined gradient keep the continuous phase off the real axis on the closed ball. Projection onto a complex output line converts this to the stated infidelity floor. The independent sestic calculation below also certifies the floor. |
| 19. All singular cubics | **VALID** | For an irreducible singular cubic the two tangent cases reduce to the nodal and cuspidal real forms given. A zero quadratic part is binary and hence reducible. A smooth conic with its tangent or secant and every arrangement of at most three lines admit real normal forms, including multiplicities. |
| 21–23. $U_{54}=0$, real Gram and real cofactor relation | **VALID** | The weighted dependence uses $\bar c_iL_i=\lvert c_i\rvert^2m_i$. At rank three, a nonzero real relation permits one row to be solved in a real-coordinate triple. Lower rank is binary, and vanishing herald entries give a line factor or the zero output. The row-cofactor sign cancels the complementary-minor sign, leaving the asserted $\lambda_i$ up to scale. The resulting projective exclusion persists under limits of nonzero output rays from this class. |
| 25–29. Leakage inequality | **VALID** | Left multiplication by the two-mode rotation acts on the input before optical propagation. Projection onto vacuum in the fifth input yields $(\cos\theta)^N$ in each occupation sector, and $\mathbb E N=1$. The distance estimate also holds for a vanishing rotated heralded vector. With $d=\sqrt\delta-\sqrt{8.7508\times10^{-7}}>0$, inversion gives $a/\sqrt P\ge d\sqrt{1-Pd^2/4}>0.00297$ since $P\le1$. |
| 33–45. Two-row dual and vertex caps | **VALID** | The undivided herald polynomial has zero value at $P$, with directional derivative proportional to $M(W)$. Differentiating the Fock kernel $(P\cdot\bar Q)^3/6$ gives the two squared norms and their orthogonality. The ten symmetric completions span the two-row product space, and all six interval floors and six distances clear their printed thresholds. The Fubini–Study calculation uses $\cos^6d$, hence $\sin d\ge\sqrt{1-(1-\eta^2)^{1/3}}$. |
| 49–51. Inverse chart, face tests and every perpendicular opposite pair | **VALID** | Polar expansion gives the stated slopes and heralds. For $s>0$, the $12\mid34$ cross determinant vanishes at perpendicularity by the Hermitian wedge identity, so the linear face forces $G=0$. Its rank-one cross Gram factors with $d>0$; both slopes are accounted for. Round 2's two divisors on $E\times\bar E$ have intersection number 18 per torsion type. The 18 disjoint transverse roots per type exhaust it even allowing common components initially. Conjugacy can only remove boxes disjoint from the physical slice. The 28 retained slope cases have nonzero pivots and eliminants. Equal vacuum entries force the relevant cross determinant to vanish after relabeling. The inherited routed perpendicular exclusion also replayed. |
| 53–67. Filled slope sphere, ordinary and routed tests | **VALID** | Expansion gives $a=4f^2H\bar J K,\ b=4fG$ with $f=4H\bar J/c_b$, and hence Eq. 55. The scaled edges, weak triangle signs and Pfaffian follow from the off-diagonal vacuum product. In the pair basis, the off-block ratios and equal within-block diagonals give both undivided norm equations, leaving zero-denominator cases intact. The within-pair reality test squares a real number. The routed tests follow by the actual approximants of Round 2, with every divided pivot separated at the tested limit. In the reciprocal chart $s$ scales by $\lvert t\rvert^4$ and the norm equations pick up $\lvert t\rvert^2$ on the $K$ terms. The two unit squares cover $p$ and $1/p$. The square-root model controls $\lvert g-y_0^2\rvert$ on a disk via $\inf\lvert y_0\rvert>0$, then bounds the numerator tails before division. Both physical controls survive both charts. |
| 69–77, 145. Specific base boxes and seven direct exclusions | **VALID WITH FIXES** | Both replays close all 116 slope charts over 29 base boxes, including 72 boundary and 28 candidate charts. Peak depths are 15 and 17 respectively. Both direct candidate runs return the listed seven widths, and the $2^{-17}$ rational-center trial stops at an unresolved box. State that the seven Taylor-cover centers are the exact Arb midpoints of the parsed decimals, or shrink literal-decimal half-widths by $2^{-300}$. The broader noncollision exclusion holds on the certified squares. |
| 75–77. The boundary projection script uses the actual binary64 boundary enclosure | **INVALID** | Fatal step for this assertion is [codex3_fibres.py:233](codex3_fibres.py#L233). It reads the same stored decimal dyadic rows with radius $10^{-65}$ in both modes. Visible coordinate 12 of the binary64 constrained minimum is separated from that center by $7.16183639488053\times10^{-17}$. Repair verified separately. I recomputed and Krawczyk-certified the binary64 center from the 31-dimensional system, projected the resulting row box with the dual elliptic basis, and checked strict inclusion in the original 18 squares. The maximum projected component displacement is below $5.720\times10^{-16}$, versus half-width $2^{-26}$. Thus the binary64 coverage conclusion survives. The decimal report center independently passes the original boundary checker. |
| 81–99. Ten signed inverse boxes | **VALID** | The first face solves for $s$. Nonzero $k_{23}$ and $u$ force $k_{13}\ne0$, so the same face determines the remaining edge from the signed completion. Each strict Krawczyk inclusion proves one zero in its own box. The six-edge and ten-amplitude comparisons are consistency checks for the derived exact identities. Both modes give six $(+,-)$, then $(-,+),(-,-),(-,+),(+,-)$, with exact-decimal contraction below $2.32\times10^{-58}$. Every certified representation fails a necessary physical sign. |
| 103–115. Column weights, routing and quantitative mean bound | **VALID WITH FIXES** | Reconstructing the four orthonormal columns proves sufficiency at positive weights. One zero weight gives three orthogonal surviving visible rows, to which the routed approximation applies. A zero weighted mean gives a real relation or rank at most two. The change to $e_3$ is exactly one linear form times $e_2$, with Fock multiplication norm $\sqrt3\,\lVert v\rVert$. The weights lie **in** the compact cube $[0,1]^4$. The physically constrained region additionally has the strict trace strip $2<\sum a_i<3$ and $v\ne0$, so compactness of the search domain or control of a boundary limit requires a separate argument. |
| 119. Metric continuation and discovery counts | **VALID** | Cauchy–Schwarz with the diagonal weights gives positive definite $A$. Subtracting the stated rank-one term leaves $H$ positive semidefinite with kernel $\mathbb Cq$, so it induces a positive definite data metric. The 288 Newton starts and both continuation counts replayed, with numerical endpoint totals $(1,3,0)$ and $(6,4,0)$. |
| 123–128. Real linear vacuum criterion | **VALID** | At rank two the pivot gives the decomposable skew form and fixes the sign of the imaginary part using the convention linear in the first argument. $U>0$ and $UW-V^2=d^2$ give the required positive real Gram matrix. The six linear equations then reconstruct the real edges. At coefficient rank drop the whole affine solution set is needed. The independent interval sign recovery agrees on all ten boxes. |
| 130–145. Search residuals and shortlist certification | **VALID** for the counts and the seven separate exclusions. **INVALID** if “certified no physical inverse” means exclusion on every shortlist neighborhood. | The native replay reproduces $1,2,4$ sub-threshold plane hits and minimum cost $1.975070488183077\times10^{-15}$, with no sub-threshold edge or column hits. The fatal step in a shortlist-wide exclusion is [codex3_inverse.py:395](codex3_inverse.py#L395). It skips failed Newton or failed Krawczyk attempts and counts successful physical roots only. The counts $36,36,43$ mean “attempted,” and a zero count means “found zero certified physical roots.” The column run recovers the already listed nonphysical signed root. The seven candidates have genuine neighborhood exclusions from the separate fibre tests. |
| 147–185. Replay and global scope | **VALID WITH FIXES** | Replace “fourth argument” by “third argument after the executable” for the native residual selector, or explicitly name argv[3]. Record the priority issue below. The tested base squares and their images under the torsion involution leave ordinary and positive-scale routed configurations unresolved elsewhere. The local minima and restricted exclusions furnish no positive global lower bound. |

## Replay and independent check

I ran all nine Round-3 interval invocations per storage mode at the requested Python path, with `-B` and `nice -n 10`. All 18 exited successfully. I also reran the exact rank calculation with its file-writing tail omitted, the Round-1 boundary, sign and singular checks, and the Round-2 zero-herald and special-flag checks. I used the prior double-side certificate as recorded in Round 2. The native searches and Python discovery runs replayed in decimal mode. The managed shell denied `setpriority` and continued at inherited niceness 15. Context7 reported quota exhaustion, so I checked the installed python-flint 0.9.0 operations against the [official 0.9.0 API](https://python-flint.readthedocs.io/en/latest/acb.html).

The independent check imports no project verifier. It builds the classical sestic directly from six alternating brackets, bypassing the submitted Hessian derivative. Every tensor label occurs three times, so its coefficients have the required covariance. With 256-bit ball arithmetic it gives $|\arg(S^3/T^2)|>0.0875845477369$ and phase swing below $0.074355970434$ in both modes. The certified floor is $1.52587890625000000263356\times10^{-5}$ in decimal and $1.52587890624999998883780\times10^{-5}$ in binary64, to the displayed precision. From the target folder, run the following on the requested Python with `CODEX_B_STORAGE=decimal` or `binary64`. [Classical bracket formulas, §9.3](https://people.dimai.unifi.it/ottaviani/tesi/tesidr_maurizio.pdf)

~~~python
import itertools as it, json, math, os
from collections import Counter
from pathlib import Path
from flint import acb, arb, ctx
ctx.prec = 256
perms = [(p, (-1)**sum(p[i]>p[j] for i,j in ((0,1),(0,2),(1,2))))
         for p in it.permutations(range(3))]

def invariant(brackets):
    counts = Counter()
    for factors in it.product(perms, repeat=len(brackets)):
        slots = [[] for _ in brackets]
        for names, (p, _) in zip(brackets, factors):
            for name, j in zip(names, p):
                slots[ord(name)-ord("a")].append(j)
        key = tuple(sorted(tuple(row.count(j) for j in range(3)) for row in slots))
        counts[key] += math.prod(s for _, s in factors)
    return [(m,c) for m,c in counts.items() if c]

def bounds(poly, center, weight, r):
    region = {n:z+acb(arb(0,weight[n]*r),arb(0,weight[n]*r))
              for n,z in center.items()}
    term = lambda m, point: math.prod(point[n] for n in m)
    grad, hess = {}, {}
    for m, c in poly:
        for n, k in Counter(m).items():
            rest = list(m)
            rest.remove(n)
            grad[n] = grad.get(n,0) + c*k*weight[n]*term(rest,center)
            for u, l in Counter(rest).items():
                tail = rest.copy()
                tail.remove(u)
                hess[n,u] = hess.get((n,u),0) + c*k*l*weight[n]*weight[u]*term(tail,region)
    f = sum(c*term(m,center) for m,c in poly)
    G = norm(grad.values())
    Q = norm(hess.values())
    floor = f.abs_lower()-r*G-r*r*Q/2
    assert floor > 0
    return f, [grad.get(n,0)/f for n in center], Q/floor+((G+r*Q)/floor)**2

def norm(zs):
    return sum(z.abs_upper()**2 for z in zs).sqrt()

data = json.loads(Path("candidate_targets.json").read_text())["B"]
mode = os.environ.get("CODEX_B_STORAGE","decimal")
def scalar(s):
    raw = s.split("(")[1][:-1]
    return arb(raw if mode == "decimal" else float(raw))
B = {tuple(n):acb(*map(scalar, a))
     for n,a in zip(data["fock_basis_order"],data["amplitudes"],strict=True)}
weight = {n:arb(math.prod(map(math.factorial,n))).sqrt()/6 for n in B}
center = {n:B[n]*weight[n] for n in B}
r = arb(1)/256
S = invariant(("abc","abd","acd","bcd"))
T = invariant(("abc","abd","ace","bcf","def","def"))
s, ds, hs = bounds(S,center,weight,r)
t, dt, ht = bounds(T,center,weight,r)
phase = abs((s**3/t**2).arg())
swing = r*norm(3*a-2*b for a,b in zip(ds,dt))+r*r*(3*hs+2*ht)/2
gap = r*r/sum(abs(z)**2 for z in B.values())
assert swing < phase and swing+phase < arb.pi() and gap > arb("1.52587e-5")
print(mode,len(S),len(T),phase.str(12),swing.upper().str(12),gap.str(24))

~~~

## Novelty

The invariant theory and the opposite-vertex involution are classical. Fisher treats the Hessian and invariants of genus-one models, and Halbeisen and Hungerbühler discuss complete-quadrilateral involutions on cubics. The plausible new contribution is the target-specific quantitative separation in the physical Fock metric and the finite optical feasibility exclusions. Treat that as a provisional literature assessment. [Fisher](https://arxiv.org/abs/math/0610403) · [Halbeisen and Hungerbühler](https://doi.org/10.1007/s13366-021-00593-0)

On arXiv, Francalanci et al. formulate the density conjecture, Parellada cites it as a possible application of numerical optimization, Aralov et al. use a larger resource construction, and Singh et al. provide polynomial infeasibility machinery for other specified targets. Zenodo and GitHub repository searches by the exact identifier and by “heralded linear optics” with “reachability” returned no matching records. The closest artifacts I found were QOptCraft on Zenodo and the NulLA photonic infeasibility implementation on GitHub. I found no previous certificate for this specific $B$ and resource instance in the sources checked. [Conjecture 2](https://arxiv.org/html/2606.19470v1) · [Parellada](https://arxiv.org/html/2609.07890v2) · [Aralov et al.](https://arxiv.org/abs/2507.19397) · [Singh et al.](https://arxiv.org/abs/2602.09495) · [Zenodo QOptCraft](https://zenodo.org/records/20561598) · [GitHub NulLA](https://github.com/NoraTischler/infeasibility_certificates_for_state_generation)
