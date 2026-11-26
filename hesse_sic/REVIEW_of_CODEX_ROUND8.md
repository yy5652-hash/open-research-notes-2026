# Independent referee report on CODEX_ROUND8.md

**26 November 2026 · Overall verdict: VALID WITH FIXES.** The proof supports the unrestricted lower bound \(v_3\ge 438/625=0.7008\), every visibility in the summary table, and both outer five-ray intervals at \(1983/2500=0.7932\). I found no fatal step in those claims. The fixes below make the use of the earlier certificates, attenuation of recursive anchors, and numerical reporting explicit. The Hesse upper bound remains \(h=(1+4\cos(\pi/9))/6\approx0.793128413857\), so the global equality remains open.

Line references are to the 115-line manuscript, SHA-256 `8ad96b0d5027a006724d9aabe48383e07abfb8d01f8cc34ac1a16b79ab0b9456`. I checked it against `STATEMENT.md`, `STATUS.md`, `PROOF_SIC.md`, the cited earlier derivations and the certificate code.

## Line-by-line verdicts

| Lines | Verdict | Referee finding |
|---|---|---|
| 1–14 | **VALID** | The definition agrees with `STATEMENT.md:5–25`. The left column matches the earlier bounds, using the repaired round-7 source. The proof below recovers every number in the right column, including \(0.72033\) for six arbitrary labels by inclusion in the seven-label class. |
| 16 | **VALID WITH FIXES** | Specify five rays for seed 8105 and six for seed 8106. The local `vstar` replay gives \(0.85627423987\) and \(0.90676602685\), with minimum traces \(0.52281998039\) and \(0.40244535052\). The second visibility rounds to \(0.90676603\) at eight decimal places on this run. The solver warns about accuracy. Both values are diagnostic. The Hesse endpoint comes from Cobucci et al., Eq. (9) and App. C, consistent with `PROOF_SIC.md:7,69–70`. |
| 18–36 | **VALID** | Whitening and filtering produce a POVM since \(\sum_i G_i=I\) and \((Q+vP)^2=Q+v^2P\). The six coefficients follow by expanding the filtered effect and its trace. The virtual tuple is verified through the basis-slot cone test, which also proves positivity of its fourth output. At \(w=1\) the surviving effects lie in \(Q\). The unconditional proofs select a smallest trace at most \(3/n<1\) for \(n=5,6\). |
| 38–40 | **VALID** | Refine each labelled projective branch into basis slots and use the same sampled assignment after the lift. Linearity and \(\sum_l U_l=I\) give the stated marginal and complementary output. Rephasing each slot makes the axis real and nonnegative. If its largest coordinate is \(c\), every other coordinate \(b\) obeys \(b/(1+c)\le 1/2\) since \(b\le c\le1\). The largest projector denominator before clearing is the fourth power of \(1+x^2+z^2\), from products such as \(PU_lP\). The exact grid therefore recovers the degree-eight tensor polynomial. The split routine alternates the axes by transposition and covers both closed children. The inherited cone verifier normalizes by positive mass and checks the reconstructed binary and trace-equal triple operations by exact leading minors and marginal sums. |
| 42 | **VALID** | \(\sum_i d_i=1\) and \(\sum_i e_i=1\). The restricted distribution also sums to one, and its affine coefficients can include a negative endpoint coefficient because its value is checked on \(x_i\le X\). Hirsch et al.'s four-outcome qubit lemma extends by extremal decomposition and padding, with the exact limiting threshold available by compactness. Swapping basis slots changes \(+q\) to \(-q\). The axial slot remains a projective output in every qubit branch. |
| 44–48 | **VALID** | In a basis adapted to \(P\) and the planar projection of the core ray, the inverse-depolarization numerator is a scalar block plus a \(2\times2\) Hermitian block. The square of its off-diagonal is \(k^2x(1-x)\), so the sign of the determinant is exactly the quadratic test in `codex_round8_certify.py:34–55`. The complementary effect has the two stated eigenvalues with multiplicities two and one. The caller enforces strictly positive residual mass and nonnegative rational atom masses before accepting. The three endpoint polarizations are the degree-two Bernstein controls on each amplitude interval. |
| 50 | **VALID WITH FIXES** | Make the termination estimate explicit. Each accepted control has mass at least \(\epsilon>0\) in its known residual. Averaging the controls preserves that bound and all remaining known atoms further reduce the unresolved mass. Replacing the unresolved depth-\(d\) branches by any same-label projective protocol changes each target effect by at most \(2(1-\epsilon)^d\) in operator norm. The convex hull of finite-label projective tuples in finite dimension is compact. Also state the exact attenuation used by `choices`: when the code replaces \(\sqrt Z\) by a rational \(Y_0\in[0,\sqrt Z]\), mix the two reflection signs with weights \((1\pm Y_0/\sqrt Z)/2\) for \(Z>0\). This applies to every such radial anchor, including recursive ones, and leaves the diagonal terms and mass unchanged. |
| 52–58 | **VALID** | With source mass \(2/5\) the residual is normalized by \(3/5\). Averaging the three certified controls yields the full closed amplitude interval. At \(y=171/200\) the erased trace is exactly \(0.268975\). At \(439/500\) its trace is \(0.229116\), so the new interval overlaps the inherited deletion region. The upper end uses the distinct surplus certificate at \(0.5545\) with exact slope \(13233/10^6\). The mean trace \(3/5\) bounds the possible minimum from above. |
| 60 | **VALID** | The three source bounds apply to the same fixed \(P,G\) at amplitudes \(1,\,0.64,\,\sqrt{0.77}\), with rounding of the last source handled by reflection. The four-cell atlas covers the stated interval. The tetrahedral columns sum as outer products to \(I\). The core traces are \(3/4\) before filtering and \((3-w)/4\) after it. At \(w=0.5904\) the core traces are \(0.6024\), so the anchor floor and survivor cap have strict slack. For \(w\le0.6\) the erased trace is a minimum. This supplies all the middle minimum traces and persists under small Parseval perturbations. |
| 62 | **VALID** | At the equal-weight anchor, \(g_i(1-0.6x_i)=0.6\) and \(g_i\le1\) give \(x_i\le2/3\). The source visibility \(67975/84006\) and cap \(0.96\) are both justified by the reproduced earlier-kernel and new four-ray checks. The sign mixture and restricted routing leave all anchor conditions intact. |
| 64, 115 | **VALID WITH FIXES** | Schur–Horn realizes \((0.45,0.45,0.45,0.825,0.825)\) as the diagonal of a rank-three projection, hence as traces of a Parseval frame. If a heavy effect is changed to \(0.5904\), the total survivor gain is \(0.2346\), below the required \(0.405\). Raising a light effect only reduces the others. The profile also cannot reach the equal-weight anchor by changing a single erased axis. Erasing a heavy label leaves another trace \(0.825\) that can only increase at the anchor. Erasing a light label leaves two heavy traces sharing at most \(0.15\) of total reduction. The two old depth-limit failures reproduced. Record parameters and unresolved cells for any claim about the unspecified extrapolation trials. The open interval describes a gap in the unconditional certificate. |
| 66–70 | **VALID** | The floor and one radial interval cover all five-ray frames, with overlap at the old \(0.23\) bound. If the rounded lower amplitude is below the exact floor amplitude, it enlarges the verified interval. The same-size call has a positive terminating remainder at the already-established arbitrary-five \(0.7243\). |
| 71 | **VALID** | Extremal rank counting gives at most six refined rays for five labels and a single rank-two effect plus five pure effects in the exceptional six-label case. A contact slack annihilates every refined component of its native effect. The angular estimate applies to deleting the whole rank-two effect by spectral norm, and when only the small eigencomponent is deleted its orthogonal partner is unchanged by whitening. The equal splitting vectors \((\sqrt{\lambda_1}u_1\pm\sqrt{\lambda_2}u_2)/\sqrt2\) give trace \((\lambda_1+\lambda_2)/2\) each. The four branches certify the intermediate arbitrary-six \(0.717\). The six-contact argument already certifies arbitrary-five \(0.737\). |
| 72 | **VALID** | The \(Y=1.03\) virtual source has its own certificate and needs no recursive hypothesis. The remaining same-size calls terminate with the now established arbitrary-five \(0.737\). I reproduced the exact residual mass \(17011/125000000\), the \(0.775\) floor and the \(0.387\) six-contact comparison for arbitrary-five \(0.7405\). |
| 73 | **VALID** | The \(0.771\) source is dilution of the previous \(0.775\) result. The \(0.737\) pure-six proof comes first, followed by arbitrary-seven \(0.71933\), followed by pure-six \(0.739\). This is acyclic outside the contractive same-size calls. The small-tail lift also covers the missing interval \(0\le w\le1-0.995^2\). The two factors in its second inequality are nonnegative at that endpoint and increase as \(w\) decreases. `CODEX_ROUND6.md:140–152` gives the actual stochastic rows. |
| 75–85 | **VALID** | The ordered reciprocal subtraction and the sign of the compensating term are correct. The ledger below derives the scalar correction from the unshifted pair formula. I reproduced the exact complex-frame matrix replay at 5, 6 and 9 labels. |
| 87–99 | **VALID** | Sorted profile bounds and both repair branches cover the whole closed simplex in each band. `codex_round8_exchange.py:16–25` fixes the round-7 inward rounding. An independent interval calculation below verifies the bands without that helper or the project Bernstein implementation. Deletion from seven refined contacts leaves at most six pure survivors. Deletion from eight or nine leaves at most seven or eight labels respectively. Only the resulting statements about all POVMs of the indicated label count use support separation. Holding the rays fixed, the weights of a vertex must have linearly independent active projections, so nine active rays suffice for the final mixing and coarse-graining. |
| 101–113 | **VALID WITH FIXES** | All three listed commands completed and the certificate counts reproduced. State explicitly that the main command uses inherited kernel positivity, scalar reserve lines and the repaired \(2769/4000\) theorem as inputs. The independent arithmetic below rechecks the repaired source's profile bands. The radial and pair exploration scripts carry no proof obligation. The reported Astra and Context7 statuses are historical diagnostics. |

## Independent derivation of the global step

Write \(X_i=E_i-p_iI\), \(k=-zB_1/3>0\), and let \(A_i\) be the full scalar reserve divided by \(p_i\), including the pooled matched contribution. Completeness gives
\(\sum_{j\ne i}3p_ip_j(P_i-P_j)=X_i\) and
\(\sum_{j\ne i}3p_ip_j x_{ij}(P_i-P_j)=(E_i-S_i)/3\).
After the subtraction the retained effect is
\[
c'E_i+(1-c+zB_0-A_i)p_iI-kS_i,\qquad c'=c-z(B_0+B_1/3).
\]
The transition from \(j\) to \(i\) is \(\operatorname{tr}(P_jE_i)\). These probabilities sum to one for fixed \(j\) and preserve the traces \(3p_i\). Adding \(k/s\) of \(\Phi_s(S)\) therefore leaves \(c'E_i+(1-c'-(A_i-k/s))p_iI\). The old shifted matched scalar was \(q(x)+B_1/4\). Restoring the full \(q(x)\) increases the reserve by \(-3zB_1(1-p_i)/4\), and the stochastic branch costs \(k/s\).

For the repair budget, put \(\ell=1-c'/t\). Reducing a certified reserve to a lower bound is implemented by adding an unnormalized constant-output branch. One can use distinct lower reserves at each profile. Thinning label \(i\) by \(\min(1,(1-c'-\ell)/(1-c'-a_i))\) and restoring the resulting signal loss uses \(3c'p_i(1-f_i)\) units of binary mass. Once the lost signals are restored, the unallocated pool is scalar. The budget in line 89 is exactly the condition that the usable mass fits within \(1-\ell\). Its summand is the smaller of its two analytic expressions when the checked denominator is positive. The support line may be chosen numerically because the final enclosing inequalities use rationals.

For contact deletion, maximize the noisy score over all POVMs of the given native label count. A dual optimizer gives \(Z_i=Y-\Phi_t(W_i)\succeq0\) supported off the optimal effect, and the same slack can be copied to its refined components. For a contact vector \(u\), put \(K=(I-D)^{-1/2}\) and \(b=1/\sqrt{1-d}\) with \(\|D\|\le d\). From \(K^2\preceq(1+b)K-bI\) one obtains
\(\langle u,Ku\rangle^2/\langle u,K^2u\rangle\ge4b/(1+b)^2\) for unit \(u\). Thus the squared sine loss is at most \(((1-\sqrt{1-d})/(1+\sqrt{1-d}))^2\). The noisy simulator at \(r\) for the surviving whitened contacts satisfies the slack score test whenever \(t\le rL(d)\). The reshaped simulator for each score proves inclusion by separation. This step requires a separate primal simulator for the whitened survivors, supplied in the dependency order above.

## Replay record

All replays used `python3` with `-Bu`, enabled assertions and one numerical worker. I invoked the commands through `nice -n 10`. The sandbox rejected `setpriority` with “Operation not permitted,” then `nice` launched the commands anyway. The successful exits therefore establish the results at the inherited scheduling priority. Installed versions were SciPy 1.18.1, CVXPY 1.9.3, CLARABEL 0.11.1 and python-flint 0.9.0.

- The three manuscript commands exited 0. The \(0.96\) cap gave 963 nodes and 4,420 exact controls. The virtual anchor closed in three leaves. The compensated lift gave \(8,1,4\) leaves. The two middle-family covers gave 4 cells with 9 controls, and 5 cells with 11 controls. All four induction runs reproduced their stated band counts.
- The inherited four-ray replays at \(0.846\) and \(0.865\) closed at 1,356 and 666 exact controls, and the \(0.23\) lift closed at 16,982. The kernel and reserve replays `codex_round4_certificate.py`, `codex_round4_gain.py`, `codex_round6_overlap.py`, `codex_round6_boundary.py`, `codex_round7_weights.py`, `codex_round7_surplus.py` and `codex_round7_induct.py` exited 0. `exact_sic_check.py` also exited 0, checking the five exact interpolation samples described in `PROOF_SIC.md`.
- For the old lift, `codex_round7_lift.py 423/500 1983/2500 233/1000 13/50` and the corresponding `6/25 27/100` run both reached the depth-32 assertion at line 52. These are limits of that particular cover.

## Novelty

The unrestricted \(0.7008\) result improves the local repaired \(0.69225\) bound by exactly \(0.00855\). The reciprocal overlap compensation and recursive radial certificates appear new relative to the sources checked. Cobucci et al. already provide the qutrit SDP, exact Hesse endpoint and numerical global search. Brinster et al. give a complete SDP hierarchy for certifying non-simulability. Their tabulated Hesse entry near \(0.7932\) concerns a particular POVM. The earlier qubit and qutrit decomposition tools are established results. [Cobucci et al., arXiv:2508.03652](https://arxiv.org/abs/2508.03652) · [Brinster et al., arXiv:2511.04446](https://arxiv.org/abs/2511.04446) · [Oszmaniec et al., arXiv:1609.06139](https://arxiv.org/abs/1609.06139) · [Hirsch et al., Lemma 2 and Appendix D](https://quantum-journal.org/papers/q-2017-04-25-3/pdf/)

A brief GitHub search found the authors' SDP and search code and no matching \(0.7008\) proof. The public Zenodo query for `(qutrit OR Hesse) AND "projective simulability"` returned zero records. The DOI listed in `STATUS.md` resolves via public metadata to *Technical note YY-2026-08 (restricted priority record)*. Its contents do not enter this review. Priority remains undetermined. [Authors' GitHub repository](https://github.com/GabrieleCobucci/POVM_simulation) · [Zenodo record metadata](https://zenodo.org/api/records/24548670)

## Independent executable check

The following standard-library checker was written from scratch and run from standard input. It imports no project code. Its inputs are the published kernel and reserve constants, the manuscript's induction targets and the previously reviewed primal input bounds. For sorted \(p\) with \(p_1\in[L,H]\), the \(j\)-th coordinate is bounded by counting the first \(j\) terms at most \(p_j\), optionally using \(p_1\le H\), and by counting the last \(n-j+1\) terms at least \(p_j\). Partner losses are maximized by clamping \(p/2\) to the resulting interval. The program builds the reserve directly with the unshifted \(q(x)\), uses centered monomial bounds with exact signed powers in place of Bernstein coefficients, and independently counts the deletion bands. The last two rows use the old shifted scalar formula to check the inherited source, including the full endpoint where \(p_i=1/9\). Floating-point slope proposals have no role in acceptance.

| Contacts | Target | Deletion bands | Certified repair bands | Smallest certified budget, rounded for display |
|---:|---:|---:|---:|---:|
| 7 | 0.71933 | 30 | 13 | \(1.65183433\cdot10^{-4}\) |
| 7 | 0.72033 | 61 | 25 | \(5.08748152\cdot10^{-5}\) |
| 8 | 0.70862 | 51 | 24 | \(3.66615475\cdot10^{-3}\) |
| 9 | 0.70080 | 43 | 24 | \(1.74712253\cdot10^{-3}\) |
| 8 | 0.69679 | 19 | 19 | \(2.99983052\cdot10^{-4}\) |
| 9 | 0.69225 | 17 | 17 | \(8.22119274\cdot10^{-4}\) |

~~~python
from fractions import Fraction as F
from math import comb, isqrt

third = F(1, 3)
base, c, source = F(".044"), F(".659"), F(2769, 4000)
q0, q1 = F(728839, 900000), F(-55969, 100000)
b0, b1 = F(322523, 450000), F(-4383, 50000)
lines = [(F(a, 100000), F(b, 100)) for a,b in
         [(953,0), (2967,4), (3780,6), (4416,8), (4818,10)]]

def eval_poly(poly, x):
    value = 0
    for coef in reversed(poly):
        value = x*value + coef
    return value

def product(f, g):
    result = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i+j] += a*b
    return result

def limits(poly, lo, hi):
    mid, rad = (lo+hi)/2, (hi-lo)/2
    lower = upper = eval_poly(poly, mid)
    for j in range(1, len(poly)):
        v = sum(poly[i]*comb(i,j)*mid**(i-j) for i in
                range(j,len(poly)))*rad**j
        lower += -abs(v) if j % 2 else min(0,v)
        upper += abs(v) if j % 2 else max(0,v)
    return lower, upper

def ranked_reserves(n, low, high, compensate=True):
    bounds = [(low, high)]
    for j in range(2,n+1):
        left = max(low, (1-(n-j)*third)/j, (1-(n-j)*third-high)/(j-1))
        right = min(third, (1-(j-1)*low)/(n-j+1))
        bounds.append((left,right))
    z = low
    intercept = q0 if compensate else q0+b1/4
    payment = z*b1/(3*source) if compensate else 0
    rows = []
    for k,(lo,hi) in enumerate(bounds):
        cuts = sorted({lo,hi} | {2*x for ab in bounds[:k] for x in ab if lo<2*x<hi})
        if len(cuts)==1:
            cuts *= 2
        row=[]
        for l,r in zip(cuts,cuts[1:]):
            loss = [0,0,0]
            midpoint = (l+r)/4
            for a,b in bounds[:k]:
                if a <= midpoint <= b:
                    loss[2] += F(1,4)
                else:
                    x = a if midpoint<a else b
                    loss[0] -= x*x
                    loss[1] += x
            polynomials = []
            for A,B in lines:
                # Matched scalar q(x); unmatched receives D + A - B*x.
                polynomials.append([
                    -3*A*loss[0]+3*z*(intercept-base-A+(q1+B)/3)+payment,
                    3*(base+A-A*loss[1])-B-3*z*(intercept-base-A+q1+B),
                    F(1,4)-3*(base+A+A*loss[2])+3*B])
            row.append((l,r,polynomials))
        rows.append(row)
    return rows

def repair(n, lo, hi, target, compensate):
    signal = c-lo*(b0+b1/(3 if compensate else 4))
    ell = 1-signal/target
    rows = ranked_reserves(n,lo,hi,compensate)
    data = []
    for row in rows:
        grid = []
        for l,r,opts in row:
            for j in range(33):
                p = float(l+(r-l)*j/32)
                a = max(eval_poly(list(map(float,op)),p) for op in opts)
                diff = a-float(ell)
                f = p*(diff+3*float(signal)*min(0,diff)/(1-float(signal)-a))
                grid.append((p,f))
        data.append(grid)
    def proposal(m):
        return m+sum(min(f-m*p for p,f in row) for row in data)
    a,b=-1.,1.
    for _ in range(45):
        u,v=(2*a+b)/3,(a+2*b)/3
        if proposal(u)<proposal(v):
            a=u
        else:
            b=v
    m=F(round((a+b)*500000),10**6)
    for bins in (8,32,128,512):
        budget=m
        for row in rows:
            floor=[]
            for l,r,opts in row:
                for j in range(bins):
                    x,y=l+(r-l)*j/bins,l+(r-l)*(j+1)/bins
                    a0,a1,a2=max(opts,key=lambda op:eval_poly(op,(x+y)/2))
                    den=[1-signal-a0,-a1,-a2]
                    dl,dh=limits(den,x,y)
                    assert dl>0
                    first=[0,a0-ell-m,a1,a2]
                    numerator=product(den,first)
                    for i,v in enumerate((a0-ell,a1,a2),1):
                        numerator[i]+=3*signal*v
                    nl,_=limits(numerator,x,y)
                    plain,_=limits(first,x,y)
                    floor.append(min(plain,nl/(dl if nl<0 else dh)))
            budget+=min(floor)
        if budget>0:
            return budget
    raise AssertionError((n,lo,hi,target,float(budget)))

def passes_deletion(d, target, prior):
    # L(d) is increasing in sqrt(1-d); use an independent rational bracket.
    scale=10**18
    a=1-d
    root=F(isqrt(a.numerator*scale**2//a.denominator),scale)
    return prior*(1-3*((1-root)/(1+root))**2)>=target

for n,t,r,N,comp in [
    (7,".71933",".737",300,True),
    (7,".72033",".739",600,True),
    (8,".70862",".72033",600,True),
    (9,".7008",".70862",600,True),
    (8,".69679",".70263",300,False),
    (9,".69225",".69679",300,False)]:
    budgets=[]
    count=(N+n-1)//n
    for j in range(count):
        lo,hi=F(j,N),min(F(j+1,N),F(1,n))
        if not passes_deletion(3*hi,F(t),F(r)):
            budgets.append(repair(n,lo,hi,F(t),comp))
    print(n,t,count-len(budgets),len(budgets),f"{min(budgets):.9g}",flush=True)
~~~
