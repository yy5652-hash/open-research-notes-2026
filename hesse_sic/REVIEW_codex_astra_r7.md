# Independent referee report on CODEX_ROUND7.md

**26 November 2026 · Overall verdict — VALID WITH FIXES.** Every finite qutrit POVM admits a projective simulation at visibility **2769/4000 = 0.69225**. I found an error in the exact certificate for the last trace bands. The supplied verifier rounds the upper bound on the smallest of nine probabilities *inward*, excluding the equal-weight point and a neighborhood of it. A separate rational interval calculation below covers the entire domain and recovers the claimed bound. The five- and six-label bounds **0.7243** and **0.71084** survive without this repair. The global Hesse equality is open.

I reviewed the highest numbered manuscript present at intake, SHA-256 `138a57d2e1dd5f0bc6bc09d4fe65824b3e793a76041a85e163256f78739497da`. Line references below are to that file unless a script is named. `STATUS.md` described round 8 as in progress.

## The defect and its repair

**INVALID — “only rational inequalities accept a band” (line 155), as a description of the supplied program.** In `codex_round7_profile.py:17` and `:19`, both sums can be empty. Python then evaluates the integer expression `1 / n` as a float. I inspected the returned endpoints of every non-deletion band.

| Number of labels | Band index | Endpoint that enters the certificate |
|---:|---:|---|
| 8 | 37 | The lower endpoint for the largest probability is the float `0.125`. Its value is exact, but it sends subsequent interval calculations through floating-point arithmetic. |
| 9 | 33 | Both the lower endpoint for the largest probability and the upper endpoint for the smallest become the float `0.1111111111111111`. Its exact value is $1/9-1/162129586585337856$. |

The fatal step for the **original certificate** is using the second row as an upper bound on $p_{\min}$. The valid profile $p_i=1/9$ already violates it. Positivity of all tested controls, a zero exit code, and the matching counts printed by the script do not certify the omitted interval. The same equal-weight kernel also gives $1858713/2567566$ at nine rays. Its value at that point alone leaves the adjacent omitted profiles uncertified by this argument.

**VALID WITH FIXES — the refined eight- and nine-label theorems (lines 3, 155–166).** Replacing the leading `1` by `F(1)` in *both* numerators, in memory, gave rational endpoints in every band and returned `(True, (19, 0))` and `(True, (17, 0))` respectively. The independent checker at the end of this review uses directly derived rank intervals, exact bisection and rational comparisons throughout acceptance. Its smallest certified budget margins are $215133/10^9$ for eight and $477470/10^9$ for nine. These bounds also cover the equal-weight limits. The unrefined **0.69217** proof closes before the faulty routine is called.

## Verdicts on the derivation

| Manuscript lines | Claim and verdict | Referee check |
|---|---|---|
| 3–7 | **VALID** for the problem statement, Hesse comparison and six pilot estimates. | `STATEMENT.md` and the original TeX use the same trace-preserving depolarization and allow classical assignments after the basis measurement. `PROOF_SIC.md` treats the SIC family. At $h=(1+4\cos(\pi/9))/6=0.793128413857\ldots$, Hesse supplies an upper bound on the global minimum. With seeds 7115 and 7116 the six SDP outputs reproduced to all eight quoted decimals. Those six observations supply no uniform bound. |
| 11–23 | **VALID** for reciprocal subtraction. | Substituting the kernel words from round 4 into the two singleton effects and taking their difference gives $b(x)(P_i-P_j)$. The three possible positions of the singleton give $3p_ip_j\min(p_i,p_j)$ in each direction. Summing $3p_ip_j(P_i-P_j)$ over $j$ gives $E_i-p_iI$. In the matched-mass construction take $0\le z\le\min p_i$. Each retained pair sums to a scalar identity across its two labels, so positivity suffices by diagonalization. |
| 25–29 | **VALID** for the repair budget (1). | Normalized target mass is obtained by dividing by $1-\ell=c'/t$. Thinning and a binary success $c'(1-f_i)E_i$ restore the full $c'E_i$ at label $i$, at branch cost $3c'p_i(1-f_i)$. The unused mass is nonnegative exactly under (1). Together with rejected outcomes and test failures it sums to the missing scalar marginals, each nonnegative by the definition of $f_i$. All applications have $0<c'<t<1$ and positive denominators. |
| 31–43 | **VALID** for the new kernel and the equal-weight bounds. | The quartic Choi chart for a pair of rays exhausts their possible overlap. The 25 distinct controls from six intervals include the shared endpoints. The reconstructed positive matrix and positive partial-transpose partner imply nonnegative expectations for every complex product vector. Separate affinity and completeness give $c=236962/369837$. I obtain $b=91315/123279$. For five rays the retained mass is $48106/79025$ and signal $182173/369837$, giving $67975/84006$. For six these are $493823/739674$ and $382609/739674$, giving $382609/493823$. Both ratios are achievable lower bounds. |
| 45–58 | **VALID** for the unmatched reserve and all five floor tests. | In a basis adapted to the two rays, the off-diagonal square is $(B+K)^2x(1-x)$. The scalar $s$ along the perpendicular direction must also be tested. All three complement diagonals and the plane determinant passed on the full closed interval. The repeated label has remaining coefficient $3p_ip_j(p_i-z)$. Summing yields the displayed reserve using $\sum_{j\ne i}p_jx_{ij}=1/3-p_i$. The positive-denominator tests and the two polynomial supports yield all four table rows and $0.80$ at minimum trace $0.588$. The three rational-frame marginal replays agreed. |
| 62–72 | **VALID** for lifting, chart coverage and cone reconstruction. | The inverse depolarization sends a unit basis slot to $[U_k-(1-r)I/3]/r$. Applying the filter and $\Phi_t$ gives the displayed core slot, and the three cores plus the tail sum to $I$. The one-dimensional null vector determines the complex four-frame up to a common unitary and column phases. For a specified erased label, choose its null coordinate nonnegative, sort the first three magnitudes and use $q\le 1$. The map $4q/(1+q)^2$ increases there. For unrestricted four-frames, putting the largest null coordinate last gives $x_1\le 1/2$. The maximum-trace and two-sharp tests exclude only strict violations. |
| 70–87 | **VALID** for all twelve continuum covers. | Each accepted polarized control has positive mass. The last diagonal of each free triple matrix fixes its trace, the third matrix completes the triple, and the star pairs take the remaining three marginals. Their complementary matrices are checked, which fixes the fourth marginal as well. Reusing a stored decomposition changes only those star effects. Exact leading principal minors suffice for these symmetric positive-definite matrices. The 35 quartic controls generate each tetrahedron by nonnegative Bernstein weights. Closed edge bisection covers the parent. On analytic leaves the two round-6 small-tail inequalities are monotone in the trace upper bound used by the code. Counts are listed below. |
| 89 | **VALID** for the five-ray and conditional six-ray conclusions. | The low-weight lift and high-weight reserve meet at $0.405$, giving $0.747$ for every five-ray frame. At $0.7932$ they cover the two closed outer ranges $[0,0.23]$ and $[0.555,0.6]$, with zero handled by the four-ray case. For any chosen deletion, $F^{-1}=I+wP/(1-w)$ gives the stated whitened traces. The conditional maxima $0.86,0.81$, and the two-sharp cutoffs $0.95,0.97$, refer to the **survivors after whitening**. The six-ray case combines a $0.025$ deletion with the five-ray $0.588$ floor. The example's five rational traces all matched, with survivor traces $0.99,0.99,0.51,0.51$, positive Gram determinant and commutator-map rank eight. These strict conditions persist under small frame perturbations. |
| 91–97 | **VALID** for five clusters and the open six-ray family. | Total trace three gives $\lVert S-I\rVert\le 3e$, and each normalized group trace is at least $0.59/(1+3e)>0.588$. Inverting $\Phi_s$ in the difference leaves the matrix error $(t/s)(E_i-G_i)$ and scalar trace error $a(r/s-1)(\operatorname{tr}G_i-w_i)/3$, in addition to $(1-a)w_i I/3$. The asserted sufficient inequality has exact slack $21073541/19970000000>0$. The residual sums to identity, so the inherited $s=2/3$ theorem applies. Halving one equal-weight ray gives traces $0.3,0.3,0.6,0.6,0.6,0.6$ before perturbation. Openness here is relative to the six-ray Parseval frames. |
| 101–119 | **VALID** for the shifted kernel and reserve (2). | The spectral cost after the shift is $\lvert  B_s\rvert \,\lvert  x-1/4\rvert \sqrt{1-x}\le\lvert  B_s\rvert /4$, by the displayed square identity. This gives the same scalar lower line at either label. On the remainder use the round-6 matched bound $D+A-B'x$ and the repeated-label bound $D$. The coefficient $B'\ge 0$ justifies replacing $\min(p,p_j)$ by $p$ in the negative overlap term. Direct expansion gives (2). |
| 121–134 | **VALID** for all six primal trace-floor rows. | Sorting gives $S_i=p(1-p)-\sum_{j<k}p_j(p-p_j)$. Maximizing the lost quadratic on the allowable partner interval yields the stated two pieces. A chosen line is a lower reserve throughout the cell even if a different line becomes larger inside it. The sign-dependent denominator division is in the lower-bound direction. The six original 16-subdivision checks passed. Their smallest printed margin, rounded down, was $337101/10^9$. All six rows also passed the independent verifier. |
| 136–146 | **VALID** for score separation and deletion, including a deleted spectral component. | For a simulable tuple $M$, its score minus the optimum over depolarized POVMs is $-\sum_i[\operatorname{tr}Z_iM_i-(1-t)\operatorname{tr}Z_i\operatorname{tr}M_i/3]/t$. Strict feasibility gives the common dual and complementary slacks. For a unit contact $v$, put $a=\langle K\rangle_v$, $b=(1-d)^{-1/2}$. Then $\cos^2\angle(v,Kv)\ge a^2/[(1+b)a-b]\ge 4b/(1+b)^2$. Only the component perpendicular to $v$ can see the slack. Applying this to each survivor eigenvector yields $t\le rL(d)$. Repeated scores after splitting and zero mass on a deleted label are allowed. This is a support argument quantified over every score. |
| 148–150 | **VALID** for at most five arbitrary-rank labels at $0.7243$. | Intersecting positive ranges admit opposite small projector perturbations. Injectivity of the supported-sum map at a vertex gives $\sum r_i^2\le9$. There are at most six pure components here. For a six-contact optimizer, deletion at $0.33$ uses the pure-five bound $0.747$. Its complementary branch uses the six-ray floor $0.7243$. Smaller pure frames are already covered. |
| 151 | **VALID** for at most six arbitrary-rank labels at $0.71084$. | The remaining rank pattern is $2,1,1,1,1,1$. Removing a pure trace at most $0.27$ leaves five arbitrary labels. Removing the whole rank-two effect of norm at most $0.40$ leaves five pure labels. If the smaller eigenvalue is at most $0.135$ and the larger exceeds $0.40$, the six surviving pure traces after whitening exceed or equal $0.27$. In the remaining case the two equal components each exceed $0.2675$. These are exhaustive alternatives. The exact deletion comparisons and $0.7110\ge 0.71084$ check the worst case. |
| 152–155 | **VALID** for $0.70263,0.69670,0.69217$ and the finite-outcome reduction. **VALID WITH FIXES** for the stronger $0.69679,0.69225$. | Seven or more positive extreme labels force rank one, since a rank-two effect costs three extra supported dimensions. A smallest trace at the cutoff uses the preceding arbitrary-label theorem, and larger minimum traces use the direct floor. After spectral refinement the fixed-ray weight polytope is compact, and a vertex has at most nine positive weights by real linear dependence. Convexity and coarse-graining extend the nine-label result to every finite measurement. The defect and the separate stronger certificates are given above. |
| 157–162 | **VALID** for the auxiliary $0.67600$ nine-ray theorem and its matrix checks. | If $z>m_{ij}$, the additional signed operator costs at most $B(z-m_{ij})$. The bracket's $x$ coefficient is nonpositive, so subtracting the constant shortfall as printed is conservative. For $p\ge z$ each smaller partner contributes at most $z^2/4$. For $p<z$, expanding around $p$ adds $(z-p)(1-p)$ and at most $(k-1)p^2/4$. A negative reserve adds scalar mass before the global budget is imposed. The five direct bounds reproduced as $0.69398,0.68665,0.68147,0.67838,0.67600$ for 5–9 rays. All five final marginal tests and all three shifted residual tests passed. |
| 164–195 | **VALID** for the explicit obstruction and the stated mathematical limits. | With $w=1/3$ and one slot along the erased ray I obtain the perpendicular eigenvalue $-141691/28552500$ at the quoted $r,t$. This rules out that uniform lift. The central five-ray region at $h$, the general six-effect question at $h$, and the global equality remain unresolved here. The reported timeouts, solver searches and external-client history are provenance only. |

## Replay record

I ran all seven named round-7 scripts (`weights`, `surplus`, `clusters`, `exchange`, `induct`, `profile`, `replay`) and all twelve listed `lift` invocations from the project directory. All returned zero. Every invocation used `nice -n 10 python3 -Bu`, with assertions enabled and numerical thread limits of one. macOS denied the priority change inside the sandbox, printed `nice: setpriority: Operation not permitted`, and ran the interpreter at inherited niceness **15**, verified inside a child. Versions were CVXPY 1.9.3, CLARABEL 0.11.1, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1. The round-7 manuscript and scripts matched their recorded SHA-256 digests.

| Four-frame test or lift | Target | Nodes | Distinct accepted controls | Verdict |
|---|---:|---:|---:|---|
| Every four-ray frame | 0.846 | 175 | 1,356 | VALID |
| Maximum trace ≤ 0.86 | 0.865 | 147 | 666 | VALID |
| Maximum trace ≤ 0.81 | 0.875 | 255 | 1,029 | VALID |
| Two traces ≥ 0.95 | 0.90 | 607 | 2,836 | VALID |
| Two traces ≥ 0.97 | 0.94 | 2,385 | 12,175 | VALID |
| Base 0.90, deleted trace ≤ 0.50 | 0.7932 | 257 | 1,733 | VALID |
| Base 0.94, deleted trace ≤ 0.60 | 0.7932 | 51 | 450 | VALID |
| Base 0.846, deleted trace ≤ 0.23 | 0.7932 | 2,781 | 16,982 | VALID |
| Base 0.865, deleted trace ≤ 0.30 | 0.7932 | 341 | 2,085 | VALID |
| Base 0.875, deleted trace ≤ 0.35 | 0.7932 | 415 | 2,638 | VALID |
| Base 0.846, deleted trace ≤ 0.405 | 0.747 | 1,217 | 7,749 | VALID |
| Base 0.80, deleted trace ≤ 0.025 | 0.7932 | 123 | 461 | VALID |

I also reran `exact_sic_check.py`, `codex_round4_certificate.py`, `codex_round4_marginals.py`, `codex_round4_gain.py`, `codex_round5_repair.py`, `codex_round6_reserve.py` and `codex_round6_overlap.py`. These check the SIC benchmark, the older kernel, its repeated-label bounds, the repair and the earlier $0.67027$ scalar bound. Each passed. Reproducing the six pilot SDPs gave $0.86544726,0.86019249,0.89902807$ and $0.86765950,0.83997265,0.88358426$.

## Novelty

**No matching public proof found in this brief search, 26 November 2026.** The candidate contribution relative to the earlier local rounds is the improved dimension-three constant, the stated five- and six-outcome guarantees, and their certificates. The simulation model, qutrit SDP, unit-trace lemma and Hesse benchmark have published antecedents. The local $0.67027$ is the preceding project result. I could not establish independent publication priority for $2769/4000$.

- **arXiv.** Oszmaniec et al. give the qutrit SDP, trace-one lemma and general $1/d$ guarantee. Cobucci et al. give the Hesse value and present global equality as a conjecture after Eq. $9$. Brinster et al. bound particular POVMs with a hierarchy. Their rounded $0.7932$ entry for Hesse does not certify a lower bound of $0.7932$ for Hesse. Kotowski and Oszmaniec give a dimension-independent visibility $0.02$ in Result 2. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Cobucci et al.](https://arxiv.org/abs/2508.03652) · [Brinster et al.](https://arxiv.org/abs/2511.04446) · [Kotowski and Oszmaniec](https://arxiv.org/html/2501.09339v1)
- **Zenodo.** The public records API returned zero hits for `qutrit AND "projective simulation"` and one for `"Hesse SIC"`, about discrimination across complementary measurements. The DOI cited by `STATUS.md` resolves to *Technical note YY-2026-08 (restricted priority record)*. Its public metadata lists hashes and restricted files, without specifying the theorem inside. [Discrimination record](https://zenodo.org/records/23933731) · [Project record metadata](https://zenodo.org/api/records/24548670)
- **GitHub.** The authors' public repository contained only `README.md` at the root. Public repository searches for `"Hesse SIC" POVM` and `"projective simulability" qutrit` returned zero repositories. Repository search does not cover all code or private material. [Authors' repository](https://github.com/GabrieleCobucci/POVM_simulation)

## Independent exact check from scratch

The following runnable Python block has no project imports and reads no witness files. Its inputs are (1), (2), the five printed/inherited scalar lower lines, and the previously verified five-ray bound. It independently checks all six trace floors, seven deletion comparisons and both improved profiles. The matrix positivity and lifting dependencies are addressed in the preceding audit and replays.

For a smallest-probability band $[z,H]$, take sorted probabilities $p_0,\ldots,p_{n-1}$. If $p_k=x$, normalization gives $1\ge kz+(n-k)x$ and $1\le(k+1)x+(n-1-k)/3$. For $k>0$ one also has $1\le H+kx+(n-1-k)/3$. These yield the rational intervals in `rank_boxes`. On a tile $[l,u]$, each partner loss $y(p-y)$ is at most $y(u-y)$ at $y=\operatorname{clamp}(u/2)$ in its partner interval. Since $p(1-p)$ increases up to $1/3$, this gives a direct lower bound for $S_i$. The remaining terms in (2) are bounded by their signs. For positive denominator, $a-\ell+3c'\min(0,a-\ell)/(1-c'-a)$ increases with $a$. Thus `budget_lower` bounds the full summand minus $mp$ throughout each tile. Floats propose a slope and per-rank targets. Every tile must clear its target by an exact rational comparison and $m+\sum\text{targets}>0$. The deletion test squares two positive sides, eliminating square-root rounding entirely.

| Independent calculation | Exact budget checks | Result |
|---|---:|---|
| Six floor rows, in manuscript order | 423, 676, 615, 863, 718, 973 terminal intervals | All positive |
| 8 labels at 0.69679 | 19 deletion bands, 19 budget bands, 1,597 terminal intervals | Minimum certified margin 0.000215133 |
| 9 labels at 0.69225 | 17 deletion bands, 17 budget bands, 1,198 terminal intervals | Minimum certified margin 0.000477470 |

```python
from fractions import Fraction as F
from math import floor
from functools import partial

one = F(1)
third = F(1, 3)
D = F(44, 1000)
C = F(659, 1000)
slope_b = -F(4383, 50000)
B = F(322523, 450000) + slope_b/4
Q = F(728839, 900000) + slope_b/4
Qs = -F(55969, 100000)
lines = [(F(a,100000), F(b,100)) for a,b in
         [(953,0),(2967,4),(3780,6),(4416,8),(4818,10)]]

def rank_boxes(n, z, cap):
    boxes = []
    for k in range(n):
        required = one - (n-1-k)*third
        low = max(z, required/(k+1))
        if k:
            low = max(low, (required-cap)/k)
        high = min(third, (one-k*z)/(n-k))
        boxes.append((low, min(high,cap) if k==0 else high))
    return boxes

def budget_lower(left, right, partners, z, cc, lam, step, constants):
    unit, third_, d, q, qs, ab = constants
    # Maximize u*(right-u) exactly on each partner's closed interval.
    loss = 0
    for lo,hi in partners:
        u = min(max(right/2,lo),hi)
        loss += u*(right-u)
    pair_sum = left*(unit-left)-loss
    base = left**2/4+3*d*left*(unit-left)
    # Every direction below uses p<=1/3 and -qs>=slope>=0.
    a = base+3*max(A*pair_sum-b*right*(third_-left)
                   +z*((q-d-A)*(unit-right)+(qs+b)*(third_-left))
                   for A,b in ab)
    den = unit-cc-a
    assert den>0 and cc>0 and 0<lam<unit-cc
    short = min(0,a-lam)
    value = a-lam+3*cc*short/den-step
    return min(left*value,right*value)

exact_constants = (one, third,D,Q,Qs,lines)
proposal_constants = (1.,1/3,float(D),float(Q),float(Qs),
                      [(float(a),float(b)) for a,b in lines])
assert all(Q-D-a>0 and Qs+b<=0 for a,b in lines)

def verify(n,t,z,cap):
    boxes=rank_boxes(n,z,cap)
    cc=C-B*z
    lam=one-cc/t
    samples=[]
    for k,(lo,hi) in enumerate(boxes):
        partners=[(float(a),float(b)) for a,b in boxes[:k]]
        fn=partial(budget_lower, partners=partners,z=float(z),cc=float(cc),
                   lam=float(lam),step=0.,constants=proposal_constants)
        p=[float(lo+(hi-lo)*i/128) for i in range(129)]
        samples.append([(x,fn(x,x)) for x in p])
    def floors(m):
        return [min(y-m*x for x,y in row) for row in samples]
    def score(m):
        return m+sum(floors(m))
    lower,upper=-1.,1.
    for _ in range(45):
        a=(2*lower+upper)/3
        b=(lower+2*upper)/3
        if score(a)>score(b): upper=b
        else: lower=a
    m=F(round(10**7*(lower+upper)/2),10**7)
    room=score(float(m))
    assert room>0
    targets=[F(floor(10**9*(v-room/(2*n))),10**9) for v in floors(float(m))]
    gap=m+sum(targets)
    assert gap>0
    leaves=0
    for k,target in enumerate(targets):
        stack=[(*boxes[k],0)]
        while stack:
            l,h,depth=stack.pop()
            val=budget_lower(l,h,boxes[:k],z,cc,lam,m,exact_constants)
            if val>=target:
                leaves+=1
            else:
                assert depth<28 and l<h,(n,z,k,depth)
                mid=(l+h)/2
                stack.extend([(l,mid,depth+1),(mid,h,depth+1)])
    return gap,leaves

def deletion(r,d,t):
    # r L(d)>=t iff g*(1+s^2+2s)>=3r*(1+s^2-2s).
    # Here g=r-t, s=sqrt(1-d). All factors of both sides are positive.
    g=r-t
    return g>=0 and 4*(3*r+g)**2*(1-d)>=(3*r-g)**2*(2-d)**2

for n,w,t in [(6,'.33','.7243'),(6,'.27','.7137'),(7,'.2675','.7110'),
              (7,'.22','.7032'),(8,'.19','.6967'),(9,'.17','.6924')]:
    gap,leaves=verify(n,F(t),F(w)/3,one/n)
    print('floor',n,w,t,'margin x 10^9',floor(gap*10**9),'leaves',leaves)

assert all(deletion(F(r),F(d),F(t)) for r,d,t in
           [('.747','.33','.7243'),('.7243','.27','.71084'),('.747','.40','.71084'),
            ('.7137','.135','.71084'),('.71084','.22','.70263'),
            ('.70263','.19','.69670'),('.69670','.17','.69217')])

for n,r,t in [(8,F('.70263'),F('.69679')),(9,F('.69679'),F('.69225'))]:
    gaps=[]
    leaves=deleted=0
    for j in range((300+n-1)//n):
        z=F(j,300)
        cap=min(F(j+1,300),one/n)
        if deletion(r,3*cap,t):
            deleted+=1
            continue
        gap,count=verify(n,t,z,cap)
        gaps.append(gap)
        leaves+=count
    print('profile',n,'deletion/budget',deleted,len(gaps),'min margin x 10^9',
          floor(min(gaps)*10**9),'leaves',leaves)
```

---

# Independent referee report on CODEX_ROUND6.md

**VALID — both main theorems.** Every finite qubit POVM with an orthogonal qutrit flag is projectively simulable at **499/625 = 0.7984**. Every finite qutrit POVM is projectively simulable at **67027/100000 = 0.67027**. I checked the first by exact minimization over the flag certificate’s continuous patches and the second by an independent rational enclosure of the entire repair budget. The flagged SIC bounds the first class from above at **0.798452204471364…**. The unrestricted Hesse equality remains open.

**Local correction.** The last sentence of line 177 needs a common positive visibility. At zero visibility every complementary-trace chord gives exactly the mixture that the sentence would exclude. Line 189 also overstates the coverage of the checksum manifest inspected in this review.

Reviewed manuscript SHA-256 `0999cc395463d6979c593152ae89022524ff291e331b51ff1c35f8a189e841da`. The round-6 manuscript appeared while the round-5 dependencies were being replayed. Earlier reports are preserved below for the proof references that cite them.

## Claim-by-claim audit

Line numbers refer to the round-6 manuscript identified above. A visibility guarantee uses the trace-weighted qutrit depolarization of `STATEMENT.md`, lines 5–25. A simulator may randomly choose a basis and postprocess its outputs. All mixtures below have weights independent of the input state.

| Lines | Claim | Verdict and check |
|---|---|---|
| 3–7 | Scope and benchmarks | **VALID.** The unrestricted quantifier is over finite outcome sets. The Hesse value is \(h=0.793128413857272\ldots\). `PROOF_SIC.md` proves a SIC-family theorem. The round-5 flagged-SIC upper witness gives a single flagged input at \(0.798452204471364\ldots\). This brackets the flagged infimum to width \(0.000052205\) rounded up. The minimizer over all flags is undetermined. |
| 11–16 | Pair-and-flag simulation | **VALID.** Each endpoint has trace \(\lambda+\epsilon=1\). The third effect has plane eigenvalues \(\epsilon\pm\lambda\lVert U+V\rVert/2\) and axial entry \(1-2\epsilon\). Thus the three effects satisfy the qutrit unit-trace lemma. Endpoint mass \(w_i\) and endpoint vector \(sw_i n_i\) yield exactly the two blocks of the noisy qubit label, since \(\lambda s=t\) and \(\lambda/2=t/2+(1-t)/3\). Spectral refinement and classical merging handle mixed effects and repeated labels. |
| 18–24 | Weighted-center duality and contact reduction | **VALID.** For a center \(B\), the centered moment makes every target score at most \(2\max_i(a_i+s\lVert b_i-B\rVert)\). Coercivity gives an optimum. A zero-radius active label attains it by a constant qubit measurement. Otherwise zero is a convex combination of active unit directions by the subgradient condition, and at most four positive weights suffice in \(\mathbb R^3\). For an edge certificate with incident masses \(m_i\) and vector sums \(z_i\), its normalized score above \(2K\) is \(\sum_i r_i(n_i\cdot z_i-sm_i)/\sum_e m_e\) when \(\sum_i z_i=0\). This proves support domination even when the certificate uses different frequencies from the target. Compact convex separation then restores the specified target. |
| 26–34 | Reduction to the chart, including boundary cases | **VALID.** Opposite endpoints on a normalized chord have both projections \(\sin(\theta/2)\). The largest weight in a centered set of at most three gives a partner of dot product at most \(-1/2\), and for four the bound is \(-1/3\). The only uncovered farthest angles therefore obey \(\sqrt{2/3}\le\sin(\theta/2)<s<\sqrt3/2\). The stated \(k\) endpoints enclose them. Put the bisector along positive \(z\). Positive centering weights force one remaining \(z\le0\) and opposite weak \(y\) signs. Ordering the remaining \(z\)'s, reflecting \(y\) and exchanging the first pair to reflect \(x\) produce the asserted chart even with ties. A zero-weight contact can be dropped. Every geometric exclusion uses a strict inequality. |
| 34–46 | Full cover at \(499/625\) | **VALID.** Both the stored-data replay and my independent quadratic-minimum verifier closed all 417 leaves. There were 113 farthest-pair exclusions, 57 hemisphere exclusions, 4 disk exclusions, 26 ordering exclusions and 217 edge acceptances using 212 stored kernels. I checked branch norms, the common zero sum and each occupied label on its entire patch. The binary tree has 416 splits and 833 nodes. These facts establish the bound for every finite flagged qubit measurement, including flat configurations. |
| 50–61 | Weights and reciprocal-branch operator identity | **VALID.** Ordered triples of the two singleton types have available total weights \(3p_ip_j^2\) and \(3p_i^2p_j\). In the round-4 formula the singleton effect for \(P;R,R\) is \(qI/3+\frac23D[(d_0+d_2)P+(d_1-d_0+(d_3-d_2)x)R-(d_1+d_3)(PR+RP)/2]\), where \(D\) subtracts one third of the trace. Exchanging \(P,R\) cancels the symmetric product and leaves precisely \(b(P-R)\) in the difference. Adding the opposite repeated-label effect supplies \(qI\). Both eigenvalue bounds follow for all complex rays, including \(x=0,1\). Subtracting separate constants leaves a positive binary pair summing to a scalar identity. |
| 63–78 | Linear overlap bounds and order statistics | **VALID.** I checked all five lines on the entire overlap interval with the substitution \(y=\sqrt{1-x}\). At rank \(k\), \(\sum_{j\ne i}p_j\min(p,p_j)\ge p(1-p)-(k-1)p^2/4\). The overlap penalty uses the opposite bound \(\sum p_j\min(p,p_j)x_{ij}\le p(1/3-p)\). Each matched label had already received its \(0.044\) once, so only the increment enters (76). The \(B=0\) line gives a nonnegative increment through \(k=9,p=1/3\). |
| 80–101 | Repair, five tabulated bounds, and arbitrary ranks | **VALID.** The weight \(3cp_i(1-f_i)\) of a binary test restores the signal lost at label \(i\). Subtracting the restored signals leaves a scalar pool by completeness. The order bounds use \(1\le kp+(N-k)/3\) and \(1\ge(N-k+1)p\). For a fixed line the rational verifier lower-bounds both pieces of the repair budget and uses the appropriate denominator endpoint according to the numerator sign. My separate endpoint-enclosure proof certifies all five rows, including zero weights. It gives a nine-ray budget gap greater than \(99938\cdot10^{-9}\). The fixed-ray weight polytope has vertex supports of size at most nine by real linear independence. In an extreme labelled POVM two rank-two ranges would intersect and permit a two-sided projector transfer. A rank-three effect stands alone. These facts give \(0.67729\) and \(0.67416\) for five and six arbitrary-rank labels, respectively. The weaker constant-line construction reproduces \(0.66871\). |
| 105–113 | Five-ray contacts and small-label deletion at \(147/200\) | **VALID.** Strong duality of the normalized-POVM optimization gives a common upper matrix \(Y\) and PSD slacks supported orthogonally to their contact effects. The inverse depolarizing map turns the sum of (109) into the desired bound on the original score. When one trace is at most \(69/125\), whitening the other four increases transverse leakage by at most the round-4 squared-angle bound. The resulting guaranteed visibility exceeds \(0.7352373\). A deleted label can have zero effect in the comparison measurement. |
| 115–127 | Weighted whitening and the four-outcome theorem | **VALID.** In branch \(j\), \(\langle v,K_j u\rangle\) has squared modulus \(d_j^2x_jy_j\) for \(v\perp u\). The common branch factors cancel, yielding (122)–(123). Since \(x_j+y_j\le1\), each \(x_jy_j\le x_jy_j/(x_j+y_j)\). Homogeneity and concavity bound the weighted sum by \((1-w_i)/(2-w_i)\). Jensen gives the lower bound \(4F((3-m)/4)\), and the coefficient of each \(w_jx_j\) is at least \(B\). For the rational lower estimates \(A',B'\), the derivative of \(x/[(1+x)(A'+B'x)]\) has the sign of \(A'-B'x^2>0\). The second visibility bound exceeds \(0.7351563\). Spectral decomposition covers arbitrary PSD slacks. The rank count applies to an *extreme score optimizer*. It yields all four arbitrary-rank outcomes and the conditional five- and six-label statement exactly as worded. |
| 131–136 | Block measurements and the almost-sharp effect | **VALID.** Postprocessing the flag with probabilities \(z_i\) recovers a block POVM and commutes with depolarization. For the pinched simulator, retaining a label leaves a PSD deficit with spectral diameter \(2td_i\). Rejecting it leaves a PSD deficit with diameter at most \(t w_i\). Each deficit splits into its least eigenvalue times \(I\) and the success effect of a binary test of mass its diameter. For rejected labels \(\kappa^2w_i^2<d_i^2\le\operatorname{tr}(PE_i)w_i\), so their traces sum to at most \(\delta/\kappa^2\). Cauchy–Schwarz supplies \(\sum d_i\le\sqrt{2\delta}\). The budget has slack above \(0.0007172\). The exact replay gives commutant dimension one in both examples. One can make an existing tail arbitrarily small while retaining that dimension by scaling it by \(\eta>0\) and adding the balance to a different tail. This change preserves the linear span of effects and the sharp eigenlabel. |
| 138–152 | Four-ray core with total tail trace \(\delta\le1/35\) | **VALID.** \(F\succeq(1-\delta)I\) permits whitening. Apply the round-3 four-ray theorem to the whitened core. Each sampled basis gives three rank-one core slots summing to \(F\), to which round-3 Eq. (3) applies with the original tail. On each basis projector, the linear lift in line 146 gives exactly (144). Summing the three core slots and the tail gives \(I\), including branches with repeated output labels. The stated constant rows turn the map from \(\Phi_s\) into a stochastic matrix. At \(\delta=1/35\) the two slacks \(r-b\) and \((1-b)(1-\delta+(1-r)\delta/3)-(1-r)\) are respectively \(301/63750\) and \(36/371875\). Both remain nonnegative on the interval. |
| 156–167 | Trace-adaptive five-ray erasure and \(0.70\) at minimum trace \(0.467\) | **VALID.** The round-5 erasure needs only the phase-mean bound in the selected kernel basis. A union bound at cutoffs strictly above \(4/5\), followed by compactness, yields the common cap including equality. For the three smallest traces the second axis makes their projections equal. Centering bounds that projection by \((2-D)/D\), and the last two kernel weights are at most \(d_4\). Choose the larger attainable \(k\) for the *frame* first. The table may then use a smaller lower bound on \(k\) for the actual deficiency count, since both the costs and the unspent mass change in the favorable direction. This resolves the potential dependence of the deficient set on \(k\). The deficient labels are the smallest traces, at most four. The function \(w^2/b(w)\) is convex for positive affine \(b\), so the raw cost satisfies the stated Jensen bound, also when some individual terms at a larger \(k\) become zero upon taking the positive part. The exact replay passes both tables. |
| 169–177 | Complementary traces, endpoints and extremality | **VALID** for the segment reduction. A null perturbation has zero sum, hence both signs. In either direction its endpoint has \(d_i=0\), leaving a qutrit projector orthogonal to the other effects. The rows of \(VD^{-1}\) are orthogonal to those of \(WD\), and their positive Gram matrix is \(VD^{-2}V^*\). This proves the interior formula. The harmonic example is extreme because its effect entries expose all five independent discrete Fourier modes. The parameter describes a *chosen segment*. For the harmonic example itself the complementary qubit rays form an equatorial pentagon, so their real Hermitian span has dimension three and the trace fibre has dimension two. |
| 177, last sentence | Applying the extremality obstruction after depolarization | **VALID WITH FIXES.** Specify a common \(t>0\). Inversion on the traceless subspace divides by \(t\). At \(t=0\) that step is invalid, and there is an explicit opposite conclusion on every chord. Each label is \((1-d_i)I/3\), affine in the complementary traces \(d_i\), so the completely depolarized interior POVM *is* the corresponding mixture of its completely depolarized endpoints. All positive-visibility arguments survive. |
| 179–183 | Limitation of lifting every basis slot | **VALID.** Substitution of the aligned slot \(G_k=(1-w)P\) into (144), evaluated on \(P^\perp\), gives (181). At \(r=5/6,t=79/100\) it equals \(-67/3000\) at \(w=1/2\) and \(-227/7500\) at \(w=3/5\). Its derivative has sign \(-1+(2+r)w/3<0\) at both. This excludes that uniform lift at \(h\). The calculation gives no upper bound on the actual frame visibility. |
| 185 | Numerical SDP probes | **VALID** as floating-point observations. With `random_rank1(n, np.random.default_rng(607+n))` using the same generator for three successive draws at each \(n\), I reproduced all six numbers to the eight quoted decimals. The historical CLI initialization report is provenance only. |
| 187–203 | Reproduction, end-to-end marginals and scope | **VALID** for the eight listed executions. Each exited 0 with assertions enabled. The separate marginal implementation checks exact reserve extraction and the final labelled matrices for each size from five through nine. The six floating-point estimates and the exploratory lifting code contribute no step of these certificates. |
| 189, checksum manifest | Round-6 files are listed in `SHA256SUMS_codex.txt` | **INVALID** in the manifest inspected at 12:29 UTC. Its SHA-256 was `fb6bc5bc9310acf84ebc1ecf7f7e517c6be310fb84cddd74d23a58f344ecc5bf`. It lacked 10 of the 10 manuscript, data and executable entries I checked, including `CODEX_ROUND6.md`. This is a packaging error. The actual manuscript and flag-data hashes are recorded in this report. |

## Novelty

**Partly prior work.** Hirsch et al., Appendix D, Lemma 4 already prove the \(-1/3\) farthest-pair statement for four centered qubit directions. Their projective simulator acts on a qubit. Oszmaniec et al. give the qutrit unit-trace lemma, a general \(1/d\) construction and a qutrit feasibility formulation. Kotowski and Oszmaniec give a dimension-independent visibility bound. These are antecedents for the constructions in this round. [Hirsch et al.](https://arxiv.org/html/1609.06114) · [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339)

Cobucci et al. already give the Hesse benchmark and the single flagged-SIC simulation in their supplement. Its \(d=3\) expression gives \(0.79845220447\ldots\), consistent with Brinster et al.'s \(0.7985\) table entry. The value for that example and the round-5 upper witness must be distinguished from the round-6 uniform lower bound over *all* flags. I found no matching public proof of the \(0.7984\) all-flag guarantee or the unrestricted \(0.67027\) qutrit guarantee in this brief search. [Cobucci et al.](https://arxiv.org/html/2508.03652v2) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

The authors' GitHub repository lists projective-simulability SDPs and a search routine. Its explicit-decomposition branch contains SIC4/SIC5 arrays and a checker. A Zenodo record query for `("projective simulability" OR "projective simulation") AND (qutrit OR Hesse)` returned zero hits. Direct lookup found the restricted deposit listed in the project history, dated 26 November 2026. Its public metadata give file hashes without identifying the theorems inside. These searches leave priority undetermined. [GitHub repository](https://github.com/GabrieleCobucci/POVM_simulation) · [Zenodo metadata](https://zenodo.org/records/24548670)

## Exact replays and independent checks

I invoked the requested interpreter with `nice -n 10`, `-B`, assertions enabled and one thread per numerical backend. The system printed `nice: setpriority: Operation not permitted`. Python continued, and a probe through the same invocation returned actual niceness **+15**. The executions below use that inherited process priority.

| Exact replay | Observed result |
|---|---|
| `codex_round6_flag.py` and `codex_round6_replay.py` | Both exited 0 at \(499/625\). Regenerating the tree and reading the supplied integer data yielded the same counts. Stored data SHA-256 `fb7c5008f5d91686eb1b01cb37e48b2907b7bf12e54920a9fce85e2b7a7a23ed`. |
| `codex_round6_reserve.py` and `codex_round6_overlap.py` | All ten scalar rows passed. Every reciprocal identity on the three sample frames passed. The overlap check gave lower budget margins, in \(10^{-9}\) units, of 49542, 21328, 29039, 62192 and 78705. |
| `codex_round6_deletion.py`, `codex_round6_boundary.py`, `codex_round6_balanced_erasure.py` | The \(147/200\) dual bound, almost-sharp cap, four-core constants, two irreducibility examples and both trace-restricted erasure rows passed. |
| `codex_round6_marginals.py` | Exact scalar extraction, repair budgets and all labelled effects passed on each of the five input sizes, 5 through 9. |
| Inherited inputs | `codex_round4_certificate.py` passed 65 positivity controls at \(659/1000\). `codex_round4_marginals.py` passed on five frames. `codex_round3_four.py` passed 707 distinct controls at \(5/6\). All eight round-5 reproduction scripts exited 0, including the flagged-SIC witness and repair construction. `exact_sic_check.py` passed the supplied exact SIC identities. |

The separate `codex_round6_lift.py` search was under revision and is outside lines 194–198. One intermediate version (SHA-256 `499c694851b23ca2378e0207936fa9eaf19ec1cc8060817d85e61d7ce84f386c`) stopped at depth 31 after 786 nodes. I checked its reported tetrahedron separately. Taking the first vertex as the normal puts every point above the trace cutoff already, with minimum trace (11243136143589376/24074532814409401>0.467). This failure provides no physical counterexample. I stopped two other exploratory lift runs after checking the manuscript’s reproduction list. All eight listed executions completed.

The earlier `STATUS.md` entry with 231 flag leaves refers to a preliminary \(0.7932\) computation. The current theorem uses the 417-leaf certificate.

### Independent flag certificate

I wrote the following verifier from scratch. Its only project input is the literal packed data. For an edge or hemisphere inequality it clears the stereographic denominator and analytically minimizes the resulting sum of univariate quadratics on the closed coordinate intervals, including interior stationary points. For a two-ray comparison it encloses only the first ray and applies the same exact minimization to the second. The recursion visits both children of every split and rejects trailing records. I ran this and the next verifier through standard input.

```python
import ast, base64, json, zlib
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

# The sole project input is a literal byte-string encoding of the proof data.
tree=ast.parse(Path("codex_round6_flag_data.py").read_text())
blob=next(ast.literal_eval(s.value) for s in tree.body if isinstance(s,ast.Assign)
          and any(isinstance(t,ast.Name) and t.id=="DATA" for t in s.targets))
records,kernels=json.loads(zlib.decompress(base64.b85decode(blob)))
s,g=Q(1497,1749),Q(126,1749)
pairs=list(combinations(range(4),2))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def least(a,b,span):
    l,h=span
    pts=[l,h]
    if a>0 and l < -b/(2*a) < h: pts.append(-b/(2*a))
    return min(a*p*p+b*p for p in pts)
def cap(box,i,normal,cut):
    # Minimum numerator of normal.n - cut, including every edge and stationary point.
    x,y,z=map(Q,normal)
    if i<2:
        return z-cut+least(-z-cut,2*x*(1-2*i),box[0])
    sign=1 if i==2 else -1
    j=2*i-3
    a=-sign*y-cut
    return sign*y-cut+least(a,2*x,box[j])+least(a,2*z,box[j+1])
def moments(span):
    l,h=span
    return [(l,l*l),((h+l)/2,h*l),(h,h*h)]
def outer(box,i):
    # After substituting x=(l+h*u)/(1+u), numerator/denominator
    # coefficients give a convex enclosure for just the first ray in a pair.
    if i<2:
        for k,kk in moments(box[0]):
            yield ((1-2*i)*2*k/(1+kk),0,(1-kk)/(1+kk))
    else:
        j=2*i-3
        for (x,xx),(z,zz) in product(moments(box[j]),moments(box[j+1])):
            d=1+xx+zz
            assert d>0
            yield (2*x/d,(1 if i==2 else -1)*(1-xx-zz)/d,2*z/d)
def squared(v): return dot(v,v)
certs=[]
for mass,z in kernels:
    assert len(mass)==6 and len(z)==12 and all(type(m) is int and m>0 for m in mass)
    weights=[0]*4
    means=[[0]*3 for _ in weights]
    for e,(i,j) in enumerate(pairs):
        m=mass[e]
        a,b=z[2*e:2*e+2]
        assert max(squared(a),squared(b))<=m*m
        assert squared([u+v for u,v in zip(a,b)]) <= (2*g*m)**2
        for lab,v in [(i,a),(j,b)]:
            assert len(v)==3 and all(type(u) is int for u in v)
            weights[lab]+=m
            means[lab]=[h+k for h,k in zip(means[lab],v)]
    assert all(sum(v)==0 for v in zip(*means))
    certs.append((weights,means))
root=[(Q(a),Q(b)) for a,b in [(Q(1,2),Q(37,64)),(0,1),(-1,0),(-1,1),(-1,1)]]
counts=Counter()
it=iter(records)
def visit(box):
    record=next(it)
    tag=record if isinstance(record,str) else record[0]
    counts[tag]+=1
    if tag=="split":
        widths=[h-l for l,h in box]
        j=widths.index(max(widths))
        l,h=box[j]
        mid=(l+h)/2
        return sum(visit(box[:j]+[child]+box[j+1:]) for child in [(mid,h),(l,mid)])
    if tag=="disk":
        assert any(sum(max(l,-h,0)**2 for l,h in box[j:j+2])>1 for j in (1,3))
    elif tag=="hemisphere":
        assert all(cap(box,i,record[1],0)>0 for i in range(4))
    elif tag=="order":
        assert cap(box,2,(0,0,1),max(v[2] for v in outer(box,3)))>0
    elif tag=="longest":
        k=box[0][1]
        floor=1-2*(2*k/(1+k*k))**2
        assert any(all(cap(box,j,[-u for u in v],-floor)>0
                       for v in outer(box,i)) for i,j in pairs[1:])
    else:
        assert tag in ("edge","cached") and 0<=record[1]<len(certs)
        weights,means=certs[record[1]]
        assert all(cap(box,i,means[i],s*weights[i])>=0 for i in range(4))
    return 1
assert s==3*Q(499,625)/(2+Q(499,625)) and g==(1-Q(499,625))/(2+Q(499,625))
assert 3*s*s< Q(9,4) and (2*root[0][0]/(1+root[0][0]**2))**2<Q(2,3)
assert 2*root[0][1]/(1+root[0][1]**2)>s
print(visit(root),len(certs),counts)
assert next(it,None) is None
```

### Independent unrestricted bound

This standard-library check uses no project code or certificate files. It reads the seven rational coefficients and five proposed lower lines directly from the printed formulas. For each overlap line it bounds the affine factors on dyadic intervals in \(y=\sqrt{1-x}\). For each ordered weight it uses the *maximum* of the five reserve lines at a left endpoint and the exact sign of the remaining factor to bound the full nonsmooth cost. Every candidate reserve is increasing on the interval, as checked by its linear derivative, and \(a-\ell-3c(\ell-a)_+/(1-c-a)\) is increasing for \(a<1-c\). Thus the endpoint products certify each full cell. The final lower margins in \(10^{-9}\) units, rounded down, were **70307, 88107, 77297, 104827 and 99938** for \(N=5,\ldots,9\).

```python
from fractions import Fraction as Q

c, base = Q(659,1000), Q(44,1000)
u,v,w,d,e,f,g = map(Q, ("437731/225000","-22713/20000","171161/100000",
    "567127/300000","1960223/1000000","-745547/1000000","-614057/1000000"))
lines = [(Q(a,100000),Q(b,100)) for a,b in
         [(953,0),(2967,4),(3780,6),(4416,8),(4818,10)]]
def q(x): return u+v+(2*v+w)*x
def b(x): return Q(2,3)*(2*d+f-e+(f-g)*x)
for A,B in lines:
    # y = sqrt(1-x). Each bracketed expression is affine in x.
    cells = [(Q(0),Q(1),0)]
    while cells:
        lo,hi,depth = cells.pop()
        xs = [1-hi**2,1-lo**2]
        if min(q(x)-base-A+B*x for x in xs) > hi*max(abs(b(x)) for x in xs):
            continue
        assert depth<32
        mid=(lo+hi)/2
        cells.extend([(lo,mid,depth+1),(mid,hi,depth+1)])

rows=[(5,68205,105847),(6,67729,80433),(7,67416,65057),
      (8,67193,54029),(9,67027,46805)]
for n,tint,mint in rows:
    ell=1-c/Q(tint,100000)
    m=Q(mint,1000000)
    gap=m
    for rank in range(1,n+1):
        low=max(0,(1-Q(n-rank,3))/rank)
        high=min(Q(1,3),Q(1,n-rank+1))
        coeff=[(3*(base+A)-B, Q(1,4)-3*base-3*A*(1+Q(rank-1,4))+3*B)
               for A,B in lines]
        assert all(min(h,h+2*j/3)>0 for h,j in coeff)
        def reserve(p): return max(p*(h+j*p) for h,j in coeff)
        assert reserve(high)<1-c
        bounds=[]
        for z in range(8192):
            lo=low+(high-low)*z/8192
            hi=low+(high-low)*(z+1)/8192
            a=reserve(lo)
            factor=a-ell-3*c*max(ell-a,0)/(1-c-a)-m
            bounds.append(min(lo*factor,hi*factor))
        gap+=min(bounds)
    print(n,(gap*10**9).__floor__())
    assert gap>0
```

---

<details>
<summary>Earlier referee reports on rounds 5 and 3</summary>

# Independent referee report on CODEX_ROUND5.md

**Main theorem — VALID.** Every finite-outcome qutrit POVM admits a projective simulation at visibility \(13351/20000\). This exceeds \(2/3\) by exactly \(53/60000\). I independently certified the repeated-label reserve and the repair budget on the entire probability interval. The Hesse conjecture remains open. The two frontier counts and the exact minimum for the balanced flagged family reproduce.

**Two corrections.** Line 239's claim that the implemented edge solver accepts arbitrary rational controls is **INVALID**. A nondegenerate, feasible rational input triggers an assertion before the conic solver is called. The erasure theorem is **VALID WITH FIXES** at line 87. A branch can have fewer than \(n-1\) nonzero effects. Both corrections are localized below.

The highest numbered manuscript at intake was round 5, SHA-256 **7fea4df6dcf444d6be33358af4b33cf3cd2ec122b27685014a0bcde6e4688922**. Line numbers refer to that text. The earlier report in this file concerned round 3. Its original text is preserved at the end because the manuscripts refer to it by filename. The round-6 progress entries in `STATUS.md` were outside this manuscript.

## The universal bound

| Lines | Verdict | Referee check |
|---|---|---|
| 3–17 | **VALID** for the bounds, definitions and stated scope. | `STATEMENT.md` gives the trace-dependent white noise and the convex hull of labelled projective measurements. `PROOF_SIC.md` concerns SICs. Its Hesse endpoint also has a matching witness in `ROUND2.md`. I reran both the exact SIC check and the endpoint witness. The prior report's heading supports the provenance at line 17 despite the round-4 review heading in `STATUS.md`. |
| 21–25 | **VALID** | Round 4 samples an ordered tuple with product weight times its branch mass \(q\). The reserves \(1/4\) and \(0.044\) are in product-weight units, explaining why there is no second factor of \(q\). The disjoint events give \(s_i=p_i^3/4+3(0.044)p_i^2(1-p_i)\). The residual binary effect and its complement are positive after the subtraction. The all-equal branch stays constant. For \(0<p_i\le1/3\), \(1-c-a(p_i)>0\). The appendix independently checks the binary reserve for every overlap, including both endpoints. |
| 27–38 | **VALID** | A rejected label loses \(c(1-f_i)E_i\) of signal. A test of \(P_i\) with mass \(3cp_i(1-f_i)\) restores that operator exactly. After successes, the retained contribution at \(i\) is \(cE_i+f_i b_i I\). Its sum has scalar complement in the available mass \((1-\lambda)I\), since \(\sum E_i=I\). That complement is \((\sum_i\beta_i)I\). All \(\beta_i\) and all branch masses are nonnegative under (1). Distributing the complement and dividing by \(1-\lambda\) gives signal coefficient \(c/(1-\lambda)=t\) and noise coefficient \((1-t)p_i\). The default can be sampled before the measurement, including in the binary branches. A zero pool needs no draw. |
| 40–55 | **VALID** for all five rows | On the active-cost branch, multiplication by the positive denominator gives the second polynomial with the printed plus sign. On the zero-cost branch the first polynomial suffices. The supplied script passed all 128 intervals for each polynomial in each row. My direct rational interval test below proves the original inequality without forming either polynomial. Padding to exactly \(N\) gives \(\sum_i(p_i-1/N)=0\), including boundary cases. The three supplied matrix replays each thinned two labels. |
| 57 | **VALID** | The fixed-ray weight polytope is compact since its weights sum to three. A real dependence on its positive support gives perturbations in both directions, so every vertex has at most nine rays. Depolarization commutes with mixing and coarse-graining. At an extreme labelled POVM two rank-two ranges would share a vector along which a projector can be transferred, and a rank-three range excludes every other label. The total ranks at five and six labels are therefore at most six and seven. The certified values are \(0.67560,0.67246\) for pure rays and \(0.67246,0.67030\) for arbitrary ranks, respectively. |
| 59 | **VALID** | For equal weights, \(S=a(1/N)\) and a nonnegative binary budget requires \(\lambda\le S\). Substitution gives \(c/(1-S)<0.69\) for both indicated \(N\). This limit is specific to the prescribed reserve and normalization. |
| 61–65 | **VALID** for the alternative \(0.663401\) proof | Put \(\delta_i=s_i-\ell p_i\). The binary tests add \((S-\ell)E_i/2\) through success and \(\delta_i I\) through the default, using \(\sum_d p_d P_d=I/3\). The masses sum to \(1+(S-\ell)/2-\ell\). For distinct labels, removing \(\epsilon I\) from each slot lowers its trace and the tuple mass by the same \(3\epsilon\). The 65 strict Choi controls allow \(\epsilon=10^{-6}\) after the divisor \((1+x^2)^2\le4\). For the induction, convexity of \(G\) gives the stated Jensen lower bound. Its derivative is bounded below by \(-G'(1/(N-1))\), while \(\ell'\ge b\). The displayed derivative test therefore has the correct sign. The starting \(5/6\) for three arbitrary labels follows from the round-3 four-ray cover and extreme-point refinement. All six deletion cutoffs reproduced. The three examples at \(\ell=0\) exercise the joint marginals. The induction establishes the universal alternative value. |

## Cyclic measurements and erasure

| Lines | Verdict | Referee check |
|---|---|---|
| 69–73 | **VALID** | The chosen root of \(D^n\) commutes with \(D\) and the effects, so rescaling preserves the cycle. The enumeration covers all distinct-character triples under the stated equivalences. In the six-label \(012\) and \(024\) cases, each parity class of columns is an orthogonal basis, with column norm squared \(1/2\). For the other orbits the Gram–Schmidt projectors sum to \(I\). Uniform translation gives the displayed seed, conjugation with label reflection takes its real part, and the four sign patterns give the required three attenuation factors. The rational root enclosures and power error suffice for strict positivity of all four probabilities. |
| 75–79 | **VALID** for mixed effects, transitivity and neighborhoods | For three distinct characters, normalization fixes the diagonal to one. An extreme complex correlation matrix of rank \(r\) has \(r^2\le3\), by perturbing the Gram metric, so phase-diagonal conjugations of the pure protocol suffice. In a repeated-character block, rotating the coupling vector leaves a fixed axis and an equatorial polygon of radius at most one. Its two appearances at the ends of chords give the stated sine factor, including repeated directions and period two. A unitary implementing a 5-cycle follows from Cauchy's theorem on the permutation image. The two perturbation radii are bounded by \(3/430\) and \(1/492\) respectively in the all-witness argument. |
| 83–87 | **VALID WITH FIXES** | The transformation is unitary and sends \(e_j\) to \(\bar u g\). Write “at most \(n-1\) nonzero rays.” For an explicit positive-mass exception to exact cardinality take \(V=[e_1/\sqrt2,e_1/2,e_1/2,e_2,e_3]\), \(g=(0,1/\sqrt2,-1/\sqrt2,0,0)\) as a kernel basis vector, \(k=0\), and equiprobable phases \(\pm1\). For \(j=1,u=1\) (one-based labels), columns 1 and 3 both vanish and the other three form a basis. The four-ray theorem already allows padding with zeros. |
| 89–97 | **VALID** | At fixed \(g\), summing the phase weights gives \(n+1+2k=L+1\). The two cross terms sum to \(2kE_i\) by \(Vg=0\), and the quadratic part contributes \(E_i+\lvert g_i\rvert^2I\) by \(VV^*=I\). Averaging the kernel projection gives \(h_i=(1-w_i)/(n-3)\). At visibility \(s\), the averaged effect has scalar numerator \(h_i+(1-s)Lp_i\). Subtracting the scaled effect from the target yields exactly (95). With equal five-ray weights and \(k=79/50\) the bound is \(170/229>0.742\). The supplied real-frame checks use \(k=1\). The complex case follows from the conjugated algebra above. |

## Flagged families

| Lines | Verdict | Referee check |
|---|---|---|
| 101–117 | **VALID** | The qubit traces sum to two and their weighted Bloch vectors sum to zero. Conditional pair inclusion gives each ring label its specified trace. Inside a pair the complement is positive exactly under the stated norm bound on \(U+V\), with positive flag-axis entry. The choice of \(u,v,z\) bounds the horizontal and vertical parts of the pair sum by \(2\gamma\sqrt{1-q^2}\) and \(2\gamma q\). The mean for the pole has no horizontal component. |
| 118–128 | **VALID** at \(399/500\) | On trine pairs the reflected partners give the claimed bisector and difference projections. The vertical marginal is \(sa\). The verifier bounds \(z_B\) at the upper interval endpoint and bounds the target horizontal component at the lower endpoint. The remaining lower bound is affine, so the two endpoint tests cover the closed interval. All 92 leaves passed, depth at most nine. The choices for \(a=0,1\) avoid division by zero. Concavity gives the extension to every \(m\ge3\), since \(y\ge(x+\sqrt3y)/2\). The perpendicular component at an antipodal pair cancels in the mean. |
| 130–152 | **VALID** for the balanced lower bound and rigidity | Squaring \(\lvert n_0+n_i+n_j\rvert=1\) gives orthogonality of the half-sums, also when some vanish. The union of the three ball slabs is implementable by pairs. The support of its convex hull is largest for the smallest \(\lvert b_k\rvert\). Its minimum on the unit sphere occurs exactly at equal absolute components. At the positive root of (135) the radius is \(s\). Contact at \(sn_0\) would force the exposing unit vector to equal \(n_0\). Otherwise compactness gives a positive uniform gap that persists for slightly larger \(t\). Equality of the three absolute components characterizes a regular tetrahedron up to unitary rotation and relabelling. |
| 154–165 | **VALID** for the matching upper bound | With two distinct qubit labels and the flag, \((Y+dI)-W_i\) is positive because \(\lvert n_i-ye\rvert=R\). Dropping the nonnegative flag contribution of \(Y\) bounds the score by \(2y+2d\). With just one qubit label and a flag, the positive spectral part has trace \(1+c\). Without a flag, subtracting the common traceless score for a missing vertex leaves qubit radius \(\sqrt{8/9}\), with compressed traces summing to two. These cases exhaust all deterministic assignments, including repeats. In a saturating edge the qubit support vectors align with \(n_i-ye\) and the flag support lies in \(\ker Y\). The target score has strictly positive slope. The exact root bracket and the \(10^{-85}\) marginal replay both reproduced. The minimum is \(0.79845220447136400886\ldots\). |
| 169–185 | **VALID** for the full five-parameter box at \(159/200\) | Each endpoint vector divided by its positive edge mass gives a valid pair branch. The raw cofactor-weighted tuples and the common mass are separately linear in the four ray tuples. Their tensor Bernstein controls therefore interpolate the raw targets, including the flag. The determinant of the normalized control solve has the sign of the raw determinant because all denominators are positive. The common determinant sign, together with positive control weights, makes normalization legitimate throughout. All \(3^5=243\) controls passed exact squared-norm tests after reconstruction of the equalities. CVXPY supplies only proposals. |
| 239, sentence about arbitrary rational controls | **INVALID** as an implementation claim | The fatal step is `codex_round5_asymmetric.py:27`, which requires `len(set(w)) == 4`. Take the four even sign changes of \((1,2,2)/3\). These are rational unit vectors. The augmented matrix has determinant \(-64/27\), and its unique weights are all \(1/2\). This input is feasible at \(0.795\) by the balanced theorem. Calling `weights` produced `AssertionError` before proposal generation. A correct description is that the solver handled all 243 listed controls. Assertions for an invertible solve, positive distinct weights and strict conic slack limit its generality. |

## Global chart at the Hesse threshold

| Lines | Verdict | Referee check |
|---|---|---|
| 189–193 | **VALID** | The maximal-minor chart gives \(\lvert Z_{ij}\rvert\le1\) and \(\|Z\|_F\le\sqrt{18}\). The singular-value map is increasing, taking \(4/5\) to \(40/9\). Multiplication by the positive \(20(1-x^2)\) gives both factorizations. Thus \(\|X-9Z/40\|\le1/5\). The row and column squared-norm bounds are \(1/25\), and the total is bounded by \(3/25\) since the rank is at most three. Flooring the modulus lower bound and using strict rejection preserves boundary points. |
| 195–201 | **VALID** | The scalar masses add to \(1-M\). The tail gets its exact signal because \(Ms/W=t\). The difference added to core 1 is traceless. Its norm obeys (199) by the projector distance formula and Cauchy–Schwarz applied with weights \(w_j/W\), even for coincident rays. The verified strict bound leaves both corrected slots positive. Core 2 follows by completeness. Two rows below the \(1/1000\) cutoff give two core traces at least \(1-4/1000=249/250\). |
| 203–209 | **VALID** | The inherited pilot has six axial coordinates in \([1/8,3/8]\) and a real scan of magnitude at most \(1/64\). These give the printed bounds on \(K\), core lengths and extra-column lengths. The \(2\times2\) inverse bounds the minor component on each planar ray. The contracted real Bloch vectors lie in the rectangle spanned by the two signed measurement axes. Summing the trace-weighted vector coefficients gives zero in each independent axis, so its two signs have equal masses. Taking \(r=23/26\) gives planar visibility \(3r/(2+r)=23/25\). The remaining orthogonal coordinate can receive its classical distribution in every basis. |
| 211–213 | **VALID** | The optimal binary comparison averaged over \(i,j\sim p\) gives at least \(B+\frac12\sum_{ij}p_i p_j\|Y_i-Y_j\|_1\). Convexity gives the claimed \(B+D_Y/2\). For a normalized perturbation, subtracting \(\bar Y\) leaves its score unchanged. Operator/trace norm duality then bounds the change by \(\eta D_Y\). The Cayley column error \(2\sqrt{21}/8192\) and the least reference column length pass the required strict inequality. This proves support domination for every witness throughout the full pilot. |
| 9, 215–220 | **VALID** for both partitions | The coarse count is \(4795-3440-72=1283\). The subdivided count is \(5053-3440-72-42=1499\). Those last 42 pieces fill the remaining \(117/128\) of the pilot. The Hesse cell is inherited in both counts. The separate round-4 nine-ray box was carved out in the subdivided accounting. The whole-box tests leave a coordinate-volume fraction \(0.7255679504\ldots\). Intersecting with the outward-rounded \(17/40\) cube gives \(1.15090917249\times10^{-10}\) to the displayed precision in each partition. The exact integer volume in the second is strictly smaller. Neither fraction measures how often physical POVMs are unresolved. |
| 224–239, reproduction and open cases | **VALID** for the numerical values and partial-result scope | The four SDP probes in line 237 reproduced to the quoted precision. They are estimates, and the solver emitted an accuracy warning. The proven \(h\)-level families and exclusions leave the general five- and six-effect questions open in this manuscript. The implementation error on line 239 is isolated above. |

## Reproduction

I invoked every round-5 checker with `nice -n 10 'python3' -B`, assertions enabled and BLAS thread counts set to one. All eight exited zero. The host printed `nice: setpriority: Operation not permitted`. A probe through the identical invocation reported effective niceness **15** and Python optimization level **0**. The requested command ran under the inherited scheduling priority.

| `codex_round5_*.py` | Observed output |
|---|---|
| `repair` | Five certified slopes. The smallest printed Bernstein control for \(N=9\) was \(4.4683445436\times10^{-6}\). Five-, six- and nine-label matrix identities passed. |
| `joint` | 65 strict controls, both repeated-ray endpoint certificates and six deletion cutoffs passed. The three example frames had 20, 60 and 504 branches with four distinct labels. |
| `cyclic`, `erasure` | Cyclic kernels passed at \(43/50\) and \(41/50\). Normalized erasures passed from five to four and six to five slots. |
| `flag`, `balanced`, `asymmetric` | 92 interval leaves. Balanced root in \((0.798452204471363,0.798452204471365)\). All 243 asymmetric controls passed. |
| `frontier` | Residual integer-volume SHA-256 `831f00db484cf58b7ab065222251da6ed1c82b9b5e1d156ede98f94b5a6d8214` for round 3 and `ec0bfcad4d8de4dabcc47f626d8280ceb6c291307730901a836e43a90a5460a8` for round 4. These hash the volume integer. |

I also reran the five round-4 reproduction commands (certificate, marginals, ceiling, gain, cover), all three round-3 reproduction commands (four, protocol, general), `exact_sic_check.py` and `validity_check.py` through the same interpreter and `nice` invocation. The four-ray proof closed with 707 distinct successful controls. The Hesse upper witness checked 72 tight and 12 collinear triples. The four SDP outputs from `vstar_fast` were \(0.8792781134,0.8286190112\) for the two harmonic frames and \(0.9309100710,0.9053739622\) for the corresponding unequal-trace frames.

## Independent exact check from scratch

I executed the following standalone exact check through standard input. It uses only Python's rational arithmetic and imports no project code. The inherited positivity of the round-4 three-slot protocol was checked separately above.

For the repeated-slot test write \(P=\operatorname{diag}(1,0,0)\) and let the singleton projector have vector \((\sqrt z,\sqrt{1-z},0)\). Unitary invariance and rephasing allow every complex ray overlap \(0\le z\le1\). Substitution into the round-4 words gives \(qI-F_{\rm singleton}-0.044I\) as a scalar third entry and a real \(2\times2\) block. `minors` returns the scalar, the leading block entry and the block determinant. The first two are affine and the determinant is quadratic. Its exact minimum is \(74862056140758773/1860917240246625000000>0\).

For the repair budget, put \(B(a)=a-\lambda-3c(\lambda-a)_+/(1-c-a)\). This is increasing on the required interval because \(a(p)\) increases, \(1-c-a>0\), and the ratio decreases up to \(a=\lambda\) and then vanishes. On \([l,u]\), \(H(p)-m(p-1/N)\) is therefore bounded below by \(m/N+\min(lg,ug)\), where \(g=B(a(l))-m\). Recursive bisection proved strict positivity on **240, 255, 209, 204 and 189** closed leaves for \(N=5,\ldots,9\), with maximum depths **11, 12, 11, 11 and 11**. This directly checks the nonsmooth repair inequality over the continuum.

~~~python
from fractions import Fraction as F

c = F(659, 1000)
u0, u1, u2, d0, d1, d2, d3 = map(F, (
    '437731/225000', '-22713/20000', '171161/100000', '567127/300000',
    '1960223/1000000', '-745547/1000000', '-614057/1000000'))
assert u0 + u1 + u2/9 == 1 and (6*d0-2*d1+2*d2)/9 == c
assert u0 + 3*u1 + u2 >= F(1, 4)
reserve = F(44, 1000)

def minors(z):
    q = u0 + u1*(1+2*z) + u2*z
    shift = 2*q/3 + 2*(d1+d2)*(1-z)/9 - reserve
    first = shift - 2*(d1-d0)*(1-z)/3
    second = shift - 2*(d0+d2)*(1-z)/3
    off = (2*(d0+d2)-d1-d3)/3
    return shift, first, first*second - off**2*z*(1-z)

left, mid, right = (minors(z) for z in (F(0), F(1,2), F(1)))
assert min(left + right) > 0
a = 2*(left[2]+right[2]-2*mid[2])
b = right[2]-left[2]-a
points = [F(0), F(1)]
if a > 0 and 0 < -b/(2*a) < 1:
    points.append(-b/(2*a))
print("minimum determinant", min(minors(z)[2] for z in points))
assert all(minors(z)[2] > 0 for z in points)

def available(p):
    return p**2/4 + 3*reserve*p*(1-p)

for n, tnum, mnum in [(5,67560,7558), (6,67246,6012), (7,67030,4979),
                      (8,66874,4242), (9,66755,3692)]:
    t, m = F(tnum,100000), F(mnum,100000)
    lam = 1-c/t
    assert 0 < lam < 1-c and available(F(1,3)) < 1-c
    pending = [(F(0), F(1,3), 0)]
    leaves = []
    while pending:
        lo, hi, depth = pending.pop()
        a = available(lo)
        cost = 3*c*max(0, lam-a)/(1-c-a)
        g = a-lam-cost-m
        margin = m/n + min(lo*g, hi*g)
        if margin > 0:
            leaves.append((hi-lo, margin, depth))
        else:
            assert depth < 40
            mid = (lo+hi)/2
            pending.extend([(lo,mid,depth+1), (mid,hi,depth+1)])
    assert sum(width for width,_,_ in leaves) == F(1,3)
    assert t > F(2,3)
    print(n, len(leaves), max(d for _,_,d in leaves),
          min(v for _,v,_ in leaves) > 0)
~~~

<details>
<summary>Independent end-to-end numerical check on a complex nine-ray frame</summary>

I also constructed a fresh complex row isometry with unequal column norms. For each of nine Hermitian-tomography probes, the code evaluates the round-4 matrix words directly on all 729 ordered triples. It removes reserves inside each tuple, accumulates the rejected outputs and binary failures, distributes the pool, and compares all nine repaired effects with the target. Three labels were thinned. The largest absolute probe error was \(4.44\times10^{-16}\). This finite calculation exercises the operator identities that complement the exact continuum budget check.

~~~python
from cmath import exp
from itertools import combinations, product
from math import sqrt

def inner(x, y):
    return sum(a.conjugate()*b for a, b in zip(x, y))

n = 9
rows = [[complex(i == j) for j in range(n)] for i in range(3)]
for sweep in range(3):
    for j in range(n):
        k = (j + 1 + 2*sweep) % n
        phase = exp(1j*(1+j+4*sweep)/5)
        for row in rows:
            u, v = row[j], row[k]
            row[j] = (3*u+4*phase*v)/5
            row[k] = (-4*phase.conjugate()*u+3*v)/5
assert max(abs(inner(x,y)-(i==j)) for i,x in enumerate(rows)
           for j,y in enumerate(rows)) < 1e-13
cols = list(zip(*rows))
w = [inner(v,v).real for v in cols]
rays = [[a/sqrt(h) for a in v] for v,h in zip(cols,w)]
gram = [[inner(x,y) for y in rays] for x in rays]
p = [h/3 for h in w]
c, t = 0.659, 0.66755
lam = 1-c/t
reserve = [h**3/4+3*0.044*h*h*(1-h) for h in p]
keep = [min(1,(1-c-lam)*h/((1-c)*h-r)) for h,r in zip(p,reserve)]
cost = [c*h*(1-f) for h,f in zip(w,keep)]
spare = sum(reserve)-lam-sum(cost)
beta = [(1-c-lam)*h-f*((1-c)*h-r) for h,f,r in zip(p,keep,reserve)]
assert spare >= 0 and min(beta) >= -1e-14 and sum(beta)>0 and min(keep)<1

probes = [[complex(i==j) for i in range(3)] for j in range(3)]
for j,k in combinations(range(3),2):
    for phase in (1,1j):
        probes.append([complex(i==j)+phase*(i==k) for i in range(3)])
u0,u1,u2 = 437731/225000,-22713/20000,171161/100000
d0,d1,d2,d3 = 567127/300000,1960223/1000000,-745547/1000000,-614057/1000000
err = 0
for probe in probes:
    length = inner(probe,probe).real
    overlap = [inner(ray,probe) for ray in rays]
    success = [b*abs(h)**2 for b,h in zip(cost,overlap)]
    pool = spare*length+sum(b*(length-abs(h)**2) for b,h in zip(cost,overlap))
    for labels in product(range(n),repeat=3):
        i,j,k = labels
        law = p[i]*p[j]*p[k]
        triple = (gram[i][j]*gram[j][k]*gram[k][i]).real
        q = u0+u1*(abs(gram[i][j])**2+abs(gram[j][k])**2+abs(gram[k][i])**2)+u2*triple
        centered = []
        for a,b,d in ((i,j,k),(j,k,i),(k,i,j)):
            x = abs(gram[b][d])**2
            pair = overlap[b].conjugate()*overlap[d]
            value = ((d0+d2*x)*abs(overlap[a])**2
                     +d1*(pair*gram[b][d]).real
                     +d3*(pair*gram[b][a]*gram[a][d]).real)
            centered.append(value-length*(d0+(d1+d2)*x+d3*triple)/3)
        for a in set(labels):
            residue = sum(q*length/3+centered[h]-sum(centered)/3
                          for h in range(3) if labels[h]==a)
            mult = labels.count(a)
            residue -= length*({3:0.25,2:0.044,1:0}[mult])
            assert residue >= -1e-12
            success[a] += law*keep[a]*residue
            pool += law*(1-keep[a])*residue
    assert abs(pool-length*sum(beta)) < 1e-12
    for a in range(n):
        result = (success[a]+pool*beta[a]/sum(beta))/(1-lam)
        target = t*w[a]*abs(overlap[a])**2+(1-t)*p[a]*length
        err = max(err,abs(result-target))
assert err < 1e-12
print("thinned labels",sum(f<1 for f in keep),"maximum error",err)
~~~

</details>

## Novelty

**Partly known.** Oszmaniec et al. gave the general \(1/d\) construction and the qutrit unit-trace characterization. Their \(0.5559\) is a covariant qutrit bound in Eq. (70). Kotowski and Oszmaniec proved a dimension-independent \(0.02\) result. I found no earlier unrestricted \(13351/20000\) bound or these particular cyclic or balanced-family guarantees in the brief primary-source search. This search does not establish priority. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339)

Cobucci et al. already give a closed-form simulation for the individual flagged SIC. At dimension three their formula is \(A/(A+3)\), \(A=4+\sqrt3+2\sqrt{6+2\sqrt3}\), the positive root in line 135. Their supplement compares it to a numerical SDP upper bound, and their table gives \(0.7985\). This resolves the discrepancy with the \(79.6\%\) in the main text and `STATEMENT.md`. The analytic upper witness, the guarantee for every balanced frame and the uniqueness argument are the distinct contributions I could identify here. Brinster et al. also tabulate \(0.7985\). The correlation-matrix extremality argument used for mixed cyclic seeds is classical. [Cobucci et al., paper and supplement](https://arxiv.org/abs/2508.03652) · [Brinster et al.](https://arxiv.org/abs/2511.04446) · [Li and Tam](https://doi.org/10.1137/S0895479892240683)

The authors' public GitHub repository lists depolarizing-noise primal and dual SDP implementations, a search routine and explicit-decomposition examples on separate branches. Zenodo's public API search for `("projective simulability" OR "projective simulation") AND (qutrit OR Hesse)` returned zero records. Direct lookup of the DOI listed in `STATUS.md` did return a restricted technical note created on 26 November 2026 at 03:49 UTC. Its public description gives file hashes and does not identify the round-5 theorems. I could verify the deposit metadata only. [Authors’ GitHub repository](https://github.com/GabrieleCobucci/POVM_simulation) · [Zenodo deposit](https://zenodo.org/records/24548670)


<details>
<summary>Archived independent report on round 3, including its original verification code</summary>

# Independent referee report on CODEX_ROUND3.md

**Verdict on the headline bounds: VALID.** Every finite qutrit POVM admits a projective simulation at visibility $1/2$. Every rank-one qutrit POVM with at most four nonzero effects admits one at $5/6$. The unrestricted result is $1/2\le v_3\le h=(1+4\cos(\pi/9))/6$. Equality at the upper endpoint remains open. The general search leaves **4,795 unresolved boxes**.

I reviewed the highest numbered manuscript present, SHA-256 `245ee94a7a711137d3413082369d72eba7ab35032de4caa87d2730f5866b208f`. Line references below are to that version. The round-four entry in `STATUS.md` describes work in progress. The pre-existing review file contained a separate cube verifier for round three. I replayed it and retain its source in Appendix C. Appendices A and B are new checks written from scratch for this review.

## Verdicts by claim

| Lines | Claim and verdict | Referee check |
|---|---|---|
| 3–13 | **VALID** for the bounds and measurement model. **VALID WITH FIXES** for two descriptions. | Deterministic assignments form a finite union of compact images of $U(3)$; their convex hull is compact. Random assignments decompose into deterministic ones. Dilution gives every lower visibility. On line 7 specify **absolute tail trace** $\delta\le1/384$, equivalently a fraction at most $1/1152$ of total trace three. On line 13 cite the fixed earlier manuscript or its hash. The named review file is mutable and already addressed round three when I opened it. The WH theorem supplies context for the twirl discussion. |
| 15–21 | **VALID** — reduction to nine rays. | Spectral refinement commutes with depolarization, and a simulation survives coarse-graining. Fixed-ray weights are nonnegative and sum to three. A real dependence on positive support permits two opposite perturbations inside the weight polytope. Its vertices therefore have at most $\dim_{\mathbb R}\mathrm{Herm}(3)=9$ active rays. Mix vertex simulations at the same $t$, then restore the original labels. Inclusion of the restricted family gives the other infimum inequality. |
| 23–25 | **VALID** — continuity, including zero labels, and attainment. | The binary kernel is an effect because $\|X_i-X_j\|\le1$. Summing both orders gives $p_a(I+X_a)$ using $\sum_jp_jX_j=0$, including coincident labels. Mixing gives a relative neighborhood on positive labels. For an appearing label, $0\preceq\Phi_v(E'_j)\preceq w'_jI$ where $w'_j=\operatorname{tr}E'_j$. Subtract the $p_a$ shares of the total failure operator $\delta I-\sum_j\Phi_v(E'_j)$ and divide by $1-\delta$. The resulting tuple sums to $I$ and converges to the interior point. This proves lower semicontinuity for every $v<v^*(E)$. Closedness gives upper semicontinuity. The padded rank-at-most-one set is compact. |
| 27 | **VALID** — extension to standard Borel outcomes with shared randomness. | Assign a representative to each nonempty mesh cell. Continuous test functions give weak convergence of the discretized matrix measures. Compactness of the basis-and-three-label space gives a subsequential limiting simulation. The trace is the expected sum of three unit label masses, so almost surely every selected label belongs to the embedded outcome space. |
| 29–36 | **VALID** — twirl direction and strict inequality. | Convexity and invariance of each superlevel set give the inequality. For fixed $p$, $a\mapsto-p+2a$ runs through all nine labels, producing $I/9$. The relabelled Hesse input has visibility $h$ and the trivial output has visibility one. Thus the WH bound cannot be pulled back by twirling. |
| 38–46 | **VALID** — support criterion (1). | Each basis column can choose its score-maximizing label independently. The POVM primal maximizes $\sum_a\operatorname{tr}(\Phi_t(W_a)G_a)$ with $\sum_aG_a=I$. The tuple $I/9$ and a large scalar dual $Y$ give strict feasibility. Support domination in every direction is equivalent to inclusion by separation. |
| 48–53 | **VALID** — contact formulation (2) for $t>0$. | Each nonnegative trace product $\operatorname{tr}(Z_aG_a)$ vanishes at an optimum, giving $Z_aG_a=0$. Inverting the channel gives $W_a=\Phi_t^{-1}(Y)-L_a/t$. The common term has basis sum $\operatorname{tr}Y$. Conversely $W_a=-L_a/t$ has optimum $Y=0$ by the contact POVM. Normalizing the sum of slack traces makes the set of nonzero normalized slacks and contacts compact. The zero tuple is automatic. |
| 55–68 | **VALID** — universal half-visibility protocol. | Conditionally on $i$, the second column contributes $Q_iE_aQ_i/2$. Its expected projector is $Q_i/2$, giving $b_{ia}Q_i/2$ for the third column. Using $\sum_iw_i=3$, $\sum_iw_iP_i=I$ and $P_iE_aP_i=b_{ia}P_i$, the last two columns sum unconditionally to $(E_a+w_aI)/6$. The first adds $E_a/3$. Every branch of positive mass is a single orthonormal basis. Coarse-graining handles arbitrary ranks. |
| 70–72 | **VALID** — three trace-one effects. | If all ranks are at least two, $\sum_i(r_i^2-1)\ge9$ whereas the traceless sum constraint has dimension eight. A nonzero supported kernel perturbation rules out extremality. At an extreme point a rank-one trace-one effect is a projector. On its complementary plane the other effect has eigenvalues $\lambda,1-\lambda$. Mixing the two assignments of its eigenbasis gives both effects. Finite-dimensional convexity proves the claim for all such tuples. |
| 74–82 | **VALID** — near-three estimate (3). | Tail branches have total mass $\delta$. Their contribution to core label $i$ has trace $\delta-d_i$, leaving $1-\delta$. The eigenvalue lower bound is $[2(1-t)-(2+t)\delta]/6+t d_i/2\ge0$. The normalized residual therefore has three trace-one effects. When $\delta=0$ the frame is projective. |
| 84–90 | **VALID** — complex four-ray chart, including boundaries. | The Naimark complement is one-dimensional. Column phases put its coordinates in the stated real sign convention, including zeros. The largest coordinate gives $x_1\le z_4/(1+z_4)\le1/2$. Substitution verifies the row isometry, null vector and cap inequality. Two isometries with the same Gram matrix differ by a common left unitary. This justifies the real basis library for complex inputs. |
| 92–99 | **VALID** — quartic controls and exact membership. | At coincident arguments the paired numerators give $s^2 V_jV_j^T$. Averaging the three pairings and symmetrizing the outer product gives a symmetric, separately affine control. Independent barycentric sampling reconstructs the target on the closed tetrahedron. `codex_round3_four.py` 35–50 checks completeness on all six symmetric entries, 53–85 checks the bases and assignments, and 90–118 checks nonnegative rational weights and **all 19** represented equations. Completeness fixes all six entries of the fourth effect. The LP can miss a support, but the final equality prevents false acceptance. |
| 101–107 | **VALID** — complete four-ray cover at $5/6$. | The lower-coordinate exclusion is safe on the nonnegative tetrahedron. Convexity of $\|x\|^2$ bounds the fourth trace by $4\max_{\rm vertices}\|x\|^2$ for (3). Bisection covers both closed halves. The 46 splits give 47 leaves, partitioned as $10+3+34$. The count of 707 distinct accepted controls includes successes before subsequent subdivision. The final libraries and both historical smaller-library tests reproduced. |
| 109 | **VALID** — at most three labels of arbitrary ranks. | A vector in two positive ranges gives a two-sided opposite projector perturbation. Two rank-two subspaces in dimension three intersect. A rank-three extreme effect must stand alone. At three labels the largest remaining total rank is $2+1+1=4$, so spectral refinement and mixing suffice. Four arbitrary-rank labels would allow $2+1+1+1=5$. |
| 111–123 | **VALID** — $4/5$ for absolute tail trace at most $1/384$. | $C\succeq(1-\delta)I$ gives invertible whitening and $f_i=\operatorname{tr}(C^{-1}E_i)\ge\operatorname{tr}E_i$. The binary interior radius is $(1-t/s)f_i/6=f_i/150$. Removing $p_iB$ leaves total mass $(1-\delta)I$. The whitening, rescaling and failure contributions cost at most $f_i\delta/(1-\delta),\, f_i\delta,\, f_i\delta/3$ before final division. At the endpoint the ratio is $2684/440067<1/150$, independent of individual core weights. At $y=19/5$ the cubic is $159/125>0$ and it is increasing on $y>2$, proving $4/5>h$. |
| 125–133 | **VALID** — 28-coordinate chart and pruning bounds. | Full row rank guarantees an invertible maximal minor. Left polar normalization gives $K=(I-A)(I+A)^{-1}$ with spectrum in $[0,1)$ and the displayed inverse chart. The eight first-row/first-column phase constraints form a forest, including at zeros. Cramer's rule bounds every entry of $Z$ by one. The SVD gives both identities for $f$, including its value at zero. Scalar Jensen and monotonicity give the row tests, and $f(1/3)=3$ gives the column cutoff. At five rays the generic count is $12-(3+2-1)=8$. |
| 135–143 | **VALID** as a partial covering result. | Every excluded box violates a necessary bound. The accepted near-four boxes satisfy $4\sum_{\rm tail}\max\lvert X_{ij,\rm part}\rvert^2\le1/384$. Intersection and slicing in `codex_round3_general.py` 73–112 preserve the box and give pieces with disjoint interiors. Replacing one unresolved box by 56 surrounding rectangles and the Hesse cell gives $4740-1+56=4795$. I parsed every frontier box and verified its 28 integer intervals and root containment. Positive volume refers to chart coordinates. A purported global equality inferred from this traversal would be **INVALID** at line 143 because the frontier lacks a certificate at $h$. The manuscript leaves that step open. |
| 145–154 | **VALID** — quantitative right inverse. | The map and the sign of its visibility column agree with `CODEX_ROUND.md` 43–75, and $LR=I$. Triangle permutations and phase changes act orthogonally on the six generators. The interval shifts give $H_t>2^{-10}I$, $M>2^{-20}I$, hence $D>2^{-18}I$. From $R^TDR=M^{-1}$ one gets $\|R\|_2<2^{19}$. Passing to the input infinity norm costs at most $\sqrt{72}$, including on the complexification. |
| 156–162 | **VALID** — analytic extension, contraction and cubic remainder. | The conjugated frame coefficients stay fixed when the real coordinates are complexified. The denominator has modulus at least $1-4\rho^2$. The nine projector perturbations cost at most $3(20\rho)$ in the synthesis operator, below the base least singular value $\sqrt{3/4}$. This gives the inverse bound two. Both exponentials have norm below two. The branch weights and analytic target weights give the claimed bound 32 for $F$. The holomorphic output coordinates use symmetric and antisymmetric entries for the real and imaginary parts. The Cauchy bounds make $G$ a contraction on the closed $b$-ball, uniformly in $t$. The earlier shifted LDL gives quadratic coefficient at least $1/10$ on the slice. The cubic error divided by $\lvert t\rvert^2$ is at most $2\cdot2^{-460}/(2^{-150})^3=1/512<1/20$. |
| 164–168 | **VALID** — gauge slice and closed Hesse cell. | The overlap product on the compact unitary group has a positive maximum. Stationarity of its negative log gives $N^Tx=0$. The product of the nine factors $1+\|u_p\|^2$ controls their sum of squared norms as claimed. The weighted triple singular values are those of the unnormalized columns in `PROOF_SIC.md` 27–29 divided by $\sqrt6$. The Acb code encloses every phase divisor away from zero and verifies the strict dyadic error. The skew-Hermitian Cayley resolvent gives Lipschitz constant two. Column error $d=4\sqrt{28}\,2^{-480}$ gives local ray error $d/(1/\sqrt3-d)\le2d$. The combined error $6d<2^{-461}$ covers the boundary and supplies an explicit radius absent from `ROUND2.md` 16–18. |
| 170–181 | **VALID** for reproducibility. | The three displayed checks, the standalone local-cell check and their mathematical outputs reproduced with assertions enabled. The remarks about the original run and its unavailable reviewer describe that run. |

**An invalid background formula.** `STATEMENT.md` 54–58, read as an unconditional minimum of witness quotients, fails at the simulable endpoint. Take $E_a=I/9$. Then $A=B$ for every witness, the denominator vanishes, and $v^*(E)=1$. One repair is $\min\{1,\inf_{Y\ {\rm valid},\,A<0}B/(B-A)\}$ with empty infimum $+\infty$. Round three uses fixed-visibility support domination and primal simulations, so the error does not propagate. `LEMMAS.md` 6–30 supplies the coarse-graining and convexity facts. The positive-label and zero-label arguments above justify the minimum in `STATEMENT.md` 48–52. `PROOF_SIC.md` 46–64 concerns the SIC subfamily. `STATUS.md` 85–92 gives the correct scope of this round.

## Replays

All project checks ran with `nice -n 10 python3 -B` and assertions enabled. The sandbox reported `nice: setpriority: Operation not permitted`. A probe inside the same invocation measured **inherited niceness 15**. Python was 3.12.15, SciPy 1.18.1 and python-flint 0.9.0. The round-three manuscript and scripts matched `SHA256SUMS_codex.txt`. The optional WH progress writer was off. For the old fold checker only the final JSON receipt was redirected to the null device. Its mathematical checks ran to completion.

| Check | Observed result |
|---|---|
| `codex_round3_protocol.py`, `codex_round3_four.py` | All five protocol tests passed. At $5/6$ the cover visited 93 tetrahedra, reached depth 10 and used libraries of 940, 3,484 and 9,724 labelled atoms. |
| In-memory smaller-library runs | At $4/5$ one library closed 51 visited nodes with 461 distinct successful controls. At $5/6$ two libraries reached the depth limit as reported. Failure of a support search alone does not refute a visibility. |
| `codex_round3_hesse.py`, `codex_round3_general.py` and `--frontier` | Both shifted interval tests passed and all 28 centre coordinates were enclosed. The cover gave 3,116 exclusions, 113 boxes at $4/5$, one Hesse box and 4,795 unresolved. Exact total volume passed. SHA-256 of the 4,795 emitted JSON lines, including line feeds, was `91932062341fbbe50368d231653c616d15637407ba8a5fd4db0a1f43c5fdff53`. |
| `exact_sic_check.py`, `validity_check.py` | The 216-branch identities passed at five cyclotomic nodes. The degree-four interpolation and separate positivity argument in `PROOF_SIC.md` extend these to the physical interval. The upper witness passed for 72 tight and 12 collinear triples. Repeated labels have score at most two. |
| `exact_second_order.py`, `codex_local_certificate.py` | Fold rank 71, gauge rank 17, gauge-plus-slice rank 45. All 28 tangent lifts passed. The interval Cholesky minimum pivot was $0.00944200492687229$. The other local checker gave a full shifted LDL minimum pivot $0.0742188545299799$. These are pivots. Section 8 uses the latter local certificate. |
| `codex_wh_membership.py`, `codex_wh_cover.py` | Both caps and all 16 WH root boxes passed. Counts were 4,427 pruned, 44 primary-cap, 65 secondary-cap, 2,410 interpolated, 463 splits and 7,752 corner queries. The standalone oracle emitted a solver-accuracy warning and returned zero radius at Hesse at $h$. Positive acceptances undergo separate exact/interval verification. |
| Pre-existing cube verifier, Appendix C | Its 25-coordinate tensor Bernstein calculation closed eight leaves in 15 boxes at maximum depth five. It checked 837 distinct normalized controls and used 222 of 12,820 atoms. This supplies a second exact proof over the entire four-ray domain. |

## Checks written from scratch

**Universal $1/2$.** Appendix A constructs Parseval frames from products of Gaussian-integer reflections in ambient dimensions 3, 4, 5, 8, 9 and 11. It also splits a ray in a $9:16$ weight ratio and appends a zero effect. Given integer columns $u,v$ with common denominator $D$, the ordered pair receives mass $(\|u\|^2\|v\|^2-\lvert\langle u,v\rangle\rvert^2)/(6D^4)$. The program constructs the last basis vector as $\overline{u\times v}$ and evaluates Born probabilities on nine tomographically complete input rays. All **423 outcome probabilities** equalled the depolarized predictions exactly. Lines 63–68 supply the universal identity.

**Four-ray $5/6$.** For the sign vectors $s\in\{-1,1\}^3$ with product one, set $E_s=ss^T/4$. Omit one label uniformly. When $+++$ is omitted, use the columns of $I-2\mathbf1\mathbf1^T/3$ and assign each to the remaining sign vector whose positive entry is in the corresponding position. Diagonal sign changes give the other branches. Their exact average is $\Phi_{8/9}(E)$. Mixing with the trivial POVM at weight $1/16$ yields $5/6$. Appendix A checks each matrix entry. This example also has a matching upper bound. For score projectors $ss^T/3$, every distinct triple is equivalent to the one omitting $+++$. The matrix $Y=(5/9)(2I-\mathbf1\mathbf1^T/3)$ dominates its three score projectors because $s^TY^{-1}s/3=1$ for each. It has trace $25/9$. Repetitions score at most two. The target has score $1+2t$, so this frame has exactly $v^*=8/9$.

Appendix B separately tests ten frames, including unequal weights, formed from the first three rows of rational four-dimensional reflections. An LP proposes a mixture at $s=167/200$ from 10,660 atoms. The code rounds its weights to nonnegative integers, normalizes exactly, and checks **all four physical matrices** over the rationals. If $A$ is this genuine simulation and $Y=\Phi_s(E)$, the remaining tuple after using $A$ with probability $t/s$ is $\Phi_0(E)+[t/(s-t)](Y-A)$ at $t=5/6$. The perturbation fits inside the binary construction's radius $\operatorname{tr}E_j/6$ for every label. The worst ratio was below $9.706\times10^{-8}$. The initial dictionary missed the higher trial visibility $17/20$ for the frame with normal $(1,1,1,2)$. No upper bound follows from that LP failure. These ten exact feasibility checks complement the two complete covers. The LP uses the equality-constraint and nonnegative-variable convention of installed SciPy 1.18.1. [SciPy 1.18.1 optimization tutorial](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst)

## Novelty

**The brief search on 26 November 2026 did not identify an earlier public proof of the unrestricted $1/2$ bound or the uniform four-ray $5/6$ bound. Priority remains unestablished.** Oszmaniec et al. already prove universal $1/d$, the qutrit trace-one lemma and a fixed-measurement SDP. Their Appendix D, Eqs. (69)–(70), gives $0.5559\le t_{\rm cov}(3)\le0.7934$ for the **WH-covariant** qutrit subfamily. Kotowski and Oszmaniec prove dimension-independent $0.02$. Brinster et al. give an upper-bound hierarchy and summarize the earlier unrestricted guarantee as $\max(1/d,0.02)$. The Hesse value, the 72-basis construction and numerical evidence for the global conjecture appear in Cobucci et al. The extremality reduction has an established antecedent in the classification of discrete POVMs. [Oszmaniec et al.](https://arxiv.org/html/1609.06139v2) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Brinster et al.](https://arxiv.org/abs/2511.04446) · [Cobucci et al.](https://arxiv.org/abs/2508.03652) · [D’Ariano et al.](https://arxiv.org/abs/quant-ph/0408115)

The Zenodo API returned zero records for `qutrit AND ("projective simulation" OR "projective simulability" OR "projectively simulable")` and for `"Hesse SIC" AND "simulation"`. The project-linked record exposes a restricted-file notice and bundle hashes. The public metadata cannot date a particular theorem inside that bundle. A GitHub repository search for `"Hesse SIC" POVM simulability` returned zero. I also checked the authors’ repository directly. The depolarising-noise branch contains primal, dual and optimization code. This qualifies the README-only description in `STATUS.md` line 6. These searches have limited recall for proofs embedded inside files. [Zenodo search](https://zenodo.org/search?q=qutrit%20AND%20%28%22projective%20simulation%22%20OR%20%22projective%20simulability%22%20OR%20%22projectively%20simulable%22%29) · [Zenodo priority record](https://zenodo.org/records/24548670) · [Authors’ GitHub branch](https://github.com/GabrieleCobucci/POVM_simulation/tree/Depolarising_noise)

## Appendix A. Exact tomography and the tetrahedral benchmark

<details>
<summary>Executable Python source</summary>

```python
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

# Gaussian integers as (real, imaginary). No rounding at any step.
def add(z, w): return (z[0]+w[0], z[1]+w[1])
def neg(z): return (-z[0], -z[1])
def conj(z): return (z[0], -z[1])
def scale(n,z): return (n*z[0], n*z[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def ip(x,y):
    parts = [mul(conj(a),b) for a,b in zip(x,y)]
    return tuple(map(sum,zip(*parts)))
def sq(z): return z[0]**2 + z[1]**2
def norm(x): return ip(x,x)[0]

def frame(n):
    rng = Random(833 + n)
    rows = [[(int(i==j),0) for j in range(n)] for i in range(3)]
    denom = 1
    for _ in range(3):
        v = [(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(n)]
        d = norm(v)
        for i,row in enumerate(rows):
            # row times d I - 2 v v*. ip(conj(row),v) = row times v.
            coeff = scale(-2,ip(list(map(conj,row)),v))
            rows[i] = [add(scale(d,b),mul(coeff,conj(c))) for b,c in zip(row,v)]
        denom *= d
    return list(zip(*rows)), denom

def check(cols,denom):
    rows = list(zip(*cols))
    assert all(ip(u,v)==(denom**2*int(i==j),0)
               for i,u in enumerate(rows) for j,v in enumerate(rows))
    tests = [[(int(i==j),0) for j in range(3)] for i in range(3)]
    for i,j in combinations(range(3),2):
        for phase in ((1,0),(0,1)):
            ray = tests[i].copy()
            ray[j] = phase
            tests.append(ray)
    tr = [norm(u) for u in cols]
    out = [[F(0) for _ in cols] for _ in tests]
    total = F(0)
    for i,u in enumerate(cols):
        if tr[i]==0: continue
        labels = [F(sq(ip(u,v)),tr[i]*denom**2) for v in cols]
        assert sum(labels)==1
        for j,v in enumerate(cols):
            overlap = ip(u,v)
            g = tr[i]*tr[j]-sq(overlap)
            if not g: continue
            assert g>0
            y = [add(scale(tr[i],b),neg(mul(overlap,a))) for a,b in zip(u,v)]
            z = [conj(add(mul(u[k],v[l]),neg(mul(u[l],v[k]))))
                 for k,l in ((1,2),(2,0),(0,1))]
            assert norm(z)==g and norm(y)==tr[i]*g
            assert all(ip(a,b)==(0,0) for a,b in ((u,y),(u,z),(y,z)))
            prob = F(g,6*denom**4)
            total += prob
            for row,test in zip(out,tests):
                born = [F(sq(ip(ray,test)),norm(ray)) for ray in (u,y,z)]
                assert sum(born)==norm(test)
                row[i] += prob*born[0]
                row[j] += prob*born[1]
                for k,lbl in enumerate(labels):
                    row[k] += prob*born[2]*lbl
    assert total==1
    for test,row in zip(tests,out):
        assert row==[F(3*sq(ip(v,test))+w*norm(test),6*denom**2)
                     for v,w in zip(cols,tr)]
    return len(cols)*len(tests)

entries = sum(check(*frame(n)) for n in (3,4,5,8,9,11))
v,d = frame(5)
split = [[scale(s,a) for a in v[0]] for s in (3,4)]
split += [[scale(5,a) for a in col] for col in v[1:]] + [[(0,0)]*3]
entries += check(split,5*d)
print("half visibility: 7 frames,",entries,"exact tomographic probabilities")

# Four tetrahedral outcomes. D_s is sign change by the omitted ray s.
tet = [s for s in product((-1,1),repeat=3) if s[0]*s[1]*s[2]==1]
out = {s:[[F(0) for _ in range(3)] for _ in range(3)] for s in tet}
for omit in tet:
    basis = []
    for j in range(3):
        lab = tuple(omit[k]*(1 if k==j else -1) for k in range(3))
        u = [omit[k]*(3*int(k==j)-2) for k in range(3)]   # denominator 3
        basis.append(u)
        for k,l in product(range(3),repeat=2):
            out[lab][k][l] += F(u[k]*u[l],36)
    assert all(sum(a*b for a,b in zip(u,v))==9*int(i==j)
               for i,u in enumerate(basis) for j,v in enumerate(basis))
for s in tet:
    for i,j in product(range(3),repeat=2):
        # visibility 8/9; mix with the trivial measurement with weight 1/16
        expected = F(8*s[i]*s[j]+int(i==j),36)
        assert out[s][i][j]==expected
        assert F(15,16)*expected+F(int(i==j),64)==F(5*s[i]*s[j]+int(i==j),24)
print("tetrahedron: all 36 matrix entries at 8/9 and 5/6 exact")
```

</details>

## Appendix B. Exact feasibility checks on asymmetric four-ray frames

<details>
<summary>Executable Python source</summary>

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from random import Random
from scipy.optimize import linprog

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i,j in ((1,2),(2,0),(0,1)))
ij = list(combinations_with_replacement(range(3),2))
eye = tuple(int(i==j) for i,j in ij)
zero = (0,)*6

def atoms(grid):
    rng = Random(901)
    found = set()
    bases = []
    for _ in range(400):
        u,v = [tuple(rng.randint(-5,5) for _ in range(3)) for _ in range(2)]
        v = cross(u,v)
        if not dot(v,v): continue
        bases.append((u,v,cross(u,v)))
    for n in grid:
        d = dot(n,n)
        c = [tuple(d*int(i==j)-2*n[i]*n[j] for i in range(4)) for j in range(4)]
        for k in range(4):
            for sign in (-1,1):
                basis = [tuple((d+sign*c[k][3])*v[i]-sign*v[3]*c[k][i]
                               for i in range(3)) for j,v in enumerate(c) if j!=k]
                if all(dot(a,a)>0 for a in basis):
                    bases.append(basis)
    for basis in bases:
        assert all(dot(basis[i],basis[j])==0 for i in range(3) for j in range(i))
        projs = [tuple(F(a[i]*a[j],dot(a,a)) for i,j in ij) for a in basis]
        for perm in permutations((*projs,zero)):
            found.add(tuple(sum(perm,())))
    # These PVMs assign all three basis vectors to the same label.
    for k in range(4):
        found.add(sum((eye if j==k else zero for j in range(4)), ()))
    return sorted(found)

def target(n,t):
    d = dot(n,n)
    cols = [[d*int(i==j)-2*n[i]*n[j] for i in range(3)] for j in range(4)]
    assert all(sum(v[i]*v[j] for v in cols)==d*d*int(i==j) for i,j in ij)
    w = [F(dot(v,v),d*d) for v in cols]
    effects = [t*F(v[i]*v[j],d*d)+(1-t)*z*w[k]/3
               for k,v in enumerate(cols) for (i,j),z in zip(ij,eye)]
    return w,effects

grid = [(1,1,1,1),(1,1,1,2),(1,2,3,4),(4,3,2,5),(3,7,1,6),
        (5,6,7,1),(3,1,8,9),(7,5,2,8),(7,8,9,13),(5,9,8,2)]
menu = atoms(grid)
matrix = [[1.0]*len(menu)]+[list(map(float,r)) for r in zip(*menu)]
high,low = F(167,200),F(5,6)
worst = F(0)
for n in grid:
    weights,Y = target(n,high)
    assert min(weights)>0
    lp = linprog([0.]*len(menu),A_eq=matrix,b_eq=[1.]+list(map(float,Y)),
                 bounds=(0,None),method="highs-ds")
    assert lp.success, n
    ww = [(a,round(10**12*c)) for a,c in zip(menu,lp.x) if c>0]
    mass = sum(m for _,m in ww)
    assert mass>0 and all(m>=0 for _,m in ww)
    err = [abs(y-sum(F(m,mass)*a[k] for a,m in ww)) for k,y in enumerate(Y)]
    for j,w in enumerate(weights):
        # Six unique entries. Three times max is an operator-norm upper bound.
        norm_bound = 3*max(err[6*j:6*j+6])
        repair_ratio = (low/(high-low))*norm_bound/(w/6)
        assert repair_ratio<1, (n,j)
        worst = max(worst,repair_ratio)
print("four rays: exact residual absorption for",len(grid),"frames using",
      len(menu),"atoms; maximum fraction of available radius",format(float(worst),".6g"))
```

</details>

## Appendix C. Previously written independent continuum verifier

This is the separate verifier present in the review file before this audit. It parameterizes the ordered chart by $x=(a/2,ab/2,abc/2)$ on the unit cube. A degree-four Bernstein basis in each variable reconstructs the mass and all four matrix numerators exactly from five rational nodes per axis. Positive scaling in interpolation and midpoint subdivision preserves cone membership. On each leaf all 125 tensor coefficients have nonnegative rational PVM representations. The replay reproduced the eight leaf paths $00,01,10,1100,11010,11011,1110,1111$.

<details>
<summary>Replayed cube verifier</summary>

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import comb, gcd, lcm
from functools import reduce
import numpy as np
from scipy.optimize import linprog

if not __debug__:
    raise RuntimeError("run with assertions enabled")

pairs = list(combinations_with_replacement(range(3), 2))
I = tuple(F(i == j) for i, j in pairs)
Z = (F(0),) * 6

def projector(v):
    return tuple(v[i] * v[j] for i, j in pairs)

def pvm_columns():
    found = {}
    for n in product(range(-3, 4), repeat=3):
        if gcd(*n) != 1 or next(k for k in n if k) < 0:
            continue
        sq = sum(k*k for k in n)
        basis = [[F(i == j) - F(2*n[i]*n[j], sq) for i in range(3)] for j in range(3)]
        assert all(sum(u*v for u,v in zip(basis[i],basis[j])) == (i == j)
                   for i,j in pairs)
        for normal in [None,(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1),(1,2,3),(3,1,2),(2,3,1)]:
            if normal is None:
                rotated = basis
            else:
                n2 = sum(k*k for k in normal)
                rotated = [[v[i]-2*normal[i]*sum(p*q for p,q in zip(normal,v))/n2
                            for i in range(3)] for v in basis]
            assert all(sum(u*v for u,v in zip(rotated[i],rotated[j])) == (i == j)
                       for i,j in pairs)
            for labels in permutations(range(4), 3):
                effects = [Z] * 4
                for j, v in zip(labels, rotated):
                    effects[j] = projector(v)
                found[(F(1),) + sum(effects, ())] = None
    for j in range(4):
        found[(F(1),) + sum((I if k == j else Z for k in range(4)), ())] = None
    return list(found)

def target(a, b, c):
    x = (a/2, a*b/2, a*b*c/2)
    s = 1 + sum(t*t for t in x)
    columns = [[s*int(i == j) - 2*x[i]*x[j] for i in range(3)] for j in range(3)]
    columns.append([2*t for t in x])
    out = [s*s]
    for v in columns:
        tr = sum(t*t for t in v)
        out.extend((15*z + tr*d)/18 for z,d in zip(projector(v),I))
    return out

def exact_weights(selected, rhs):
    # Solve all 25 equations by row operations and check every original equation.
    rows = [list(r) + [v] for r,v in zip(zip(*selected),rhs)]
    for j in range(len(selected)):
        i = next(i for i in range(j,len(rows)) if rows[i][j])
        rows[j],rows[i] = rows[i],rows[j]
        pivot = rows[j][j]
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(len(rows)):
            if i != j and rows[i][j]:
                factor = rows[i][j]
                rows[i] = [x-factor*y for x,y in zip(rows[i],rows[j])]
    w = [r[-1] for r in rows[:len(selected)]]
    assert min(w) >= 0 and sum(w) == 1
    assert all(sum(q*z for q,z in zip(w,r)) == v for r,v in zip(zip(*selected),rhs))

nodes = [F(k,4) for k in range(5)]
eval_matrix = np.array([[comb(4,k)*t**k*(1-t)**(4-k) for k in range(5)] for t in nodes])
inv = np.array([[36,0,0,0,0],[-39,144,-108,48,-9],[26,-128,240,-128,26],
                [-9,48,-108,144,-39],[0,0,0,0,36]], dtype=object)
assert np.array_equal(inv @ eval_matrix, 36*np.eye(5,dtype=int))
atoms = pvm_columns()
numeric = np.array(atoms,dtype=float).T
done, used = set(), set()
lo = np.array([[2**(4-i)*comb(i,j) if j<=i else 0 for j in range(5)] for i in range(5)],dtype=object)
hi = lo[::-1,::-1]
def apply(table,op,axis):
    return np.moveaxis(np.tensordot(op,table,axes=(1,axis)),0,axis)
def integers(values):
    scale = reduce(lcm, (x.denominator for x in values),1)
    return [int(z*scale) for z in values]
values = [z for abc in product(nodes,repeat=3) for z in target(*abc)]
cube = np.array(integers(values),dtype=object).reshape(5,5,5,25)
for axis in range(3):
    cube = apply(cube,inv,axis)
def certificate(row):
    assert row[0] > 0
    div = gcd(*row)
    key = tuple(int(x//div) for x in row)
    if key in done:
        return True
    rhs = tuple(F(x,key[0]) for x in key)
    for subset in ([sorted(used), None] if used else [None]):
        matrix = numeric if subset is None else numeric[:,subset]
        lp = linprog(np.zeros(matrix.shape[1]), A_eq=matrix, b_eq=np.array(rhs,float),method="highs-ds")
        if not lp.success:
            continue
        ids = [int(j) if subset is None else subset[j] for j in np.flatnonzero(lp.x>1e-10)]
        try:
            exact_weights([atoms[j] for j in ids], rhs)
        except (AssertionError,StopIteration):
            continue
        done.add(key)
        used.update(ids)
        return True
    return False
counts=[0,0,0]
def visit(box,depth,path):
    counts[0]+=1
    counts[2]=max(counts[2],depth)
    if all(certificate(row) for row in box.reshape(125,25)):
        counts[1]+=1
        paths.append(path)
        return
    if depth>=15:
        raise ArithmeticError(("unverified region",path,counts,len(done)))
    for i,op in enumerate((lo,hi)):
        visit(apply(box,op,depth%3),depth+1,path+str(i))
paths=[]
visit(cube,0,"")
assert counts[0] == 2*counts[1]-1
print("leaf paths",paths)
print("visited, leaves, max depth", counts, "distinct controls", len(done),
      "PVM columns", len(atoms), "used", len(used))
```

</details>

</details>

</details>
