# Target B — a certified one-sided local minimum

**Outcome: PARTIAL RESULT.** On the chart described below, the previously fitted routed-row limit is a strict local minimum relative to the physical side. Its infidelity is in the interval

$$
[8.7507985551800504310970693246688341149280976513722326724032
 \mathbin{\pm} 4.13\cdot10^{-59}]\cdot10^{-7}.
$$

The infimum over all physical circuits is at most this value. No positive lower bound on that global infimum has been established. A positive value below the proposed threshold would lower the experimental upper bound. To exclude B as a witness to failure of density requires infimum zero.

## Source and target

The original conjecture concerns density of the normalized map on the set of positive heralding probability. The compact-submersion argument in the appendix assumes additional hypotheses. I checked the local TeX, the previous novelty review, and searched for the arXiv identifier and for work from 2024–2026 on maximal rank and dense heralded reachability. I found no resolution of this instance in those sources. [Original paper, Conjecture 2 and Appendix E](https://arxiv.org/abs/2606.19470)

Both implementations read B's ten complex amplitudes in the basis order in `candidate_targets.json`. The decimal strings denote exact decimal rationals, and the objective divides by the actual squared norm of B. The Julia polynomial system encodes decimals in base $10^9$ using the equation $10^9d=1$, and adds $w_2^2=2,w_6^2=6$. The signs of both radicals are checked at the reported real roots. All constants in the equations are integers small enough for exact binary64 representation. Tracking uses approximate arithmetic. Root validation is separate.

The `np.float64(...)` wrappers also permit a nearest-binary64 reading. With `CODEX_B_STORAGE=binary64` all three independent interval checks pass. For that target the boundary value is $8.75079855518029352236417492016129754000172288572446\ldots\times10^{-7}$, and the signed inverse has $r^2=-0.04030220548213558728134892225200991662834417034310\ldots$. The threshold conclusions agree under both interpretations.

## Physical chart and stationarity

Use three nonzero visible rows $q_1,q_2,q_3\in\mathbb C^4$ and a fourth visible direction $a\in\mathbb C^4$. The first three columns are data modes and the fourth is the occupied herald. Write $v_i=q_i a^*$. For a real $s>0$, four unnormalized five-mode rows are

$$
 (q_i,-\sqrt{s}\,v_i)\quad(i=1,2,3),\qquad (\sqrt{s}\,a,1).
$$

The fourth row is orthogonal to the first three. Mutual orthogonality of the first three is exactly the following six real equations, taking real and imaginary parts for the three pairs $i<j$.

$$
 C_{ij}=q_iq_j^*+s v_i\overline{v_j}=0.
$$

Normalizing each row and completing an orthonormal frame to a unitary preserves the cubic ray because the heralded polynomial is multilinear in its rows. Conversely, for a physical frame whose fourth occupied row has nonzero vacuum entry, rescale that row projectively and solve its three orthogonality equations for the other vacuum entries to recover this parametrization. The three data pivots $q_{12}=q_{22}=q_{31}=1$ fix row scalings, and $q_{14}>0$ real fixes the relative herald phase locally. Every pivot is nonzero at the enclosed boundary point. At $s=0$ the undivided physical output vanishes. Dividing its common factor $\sqrt{s}$ gives the cubic of the four rows $(q_1,q_2,q_3,a)$. Denote its Fock vector by $A$. The chart extends smoothly wherever this vector is nonzero.

A complex rescaling $a\mapsto z a$, $s\mapsto s/|z|^2$ fixes feasibility and scales $A$ by $z$. Hence minimizing $\|A-B\|^2/\|B\|^2$ over that scale gives the projective infidelity. Near this fit the optimum scale is unique and nonzero. A strict local minimum in the scale-augmented variables therefore gives a strict local minimum in the local quotient by these scale and phase freedoms. This conclusion is local in parameter space. The same output can have other preimages.

Set $e=A-B$ in real coordinates. The lifted stationarity equations consist of this residual equation, the six constraints, and

$$
 (D_x A)^T e+(D_x C)^T\lambda=0.
$$

For the boundary use 25 coordinates $x$ and set $s=0$. The signed interior system has 26 coordinates including $s$. The respective square polynomial systems have 54 and 55 variables after including the 20 residuals, six multipliers and three coefficient auxiliaries. They describe the regular constraint locus in this affine chart. For $s<0$ real roots of the extended polynomial system need a signature check and cannot be accepted as physical witnesses from that representation.

On the physical side of a valid chart, these six constraints have independent differentials. With $a,s$ fixed, the three nonzero $q_i$ are orthogonal for the positive metric $I+s a^*a$. Adding a multiple of $q_j$ to $q_i$ for each $i<j$ prescribes the three off-diagonal complex differentials independently. Subtracting a multiple of each row from its own variation restores its pivot and has zero effect on the off-diagonal differentials. A common infinitesimal rotation of the occupied-herald column restores the real-phase gauge because $q_{14}\ne0$. Thus a physical interior extremum of positive fidelity in this patch satisfies the KKT equations. To cover ordinary smooth rays one can vary the anchor and the three data pivots. If every occupied vacuum entry is zero, an arbitrarily small rotation of the two herald columns scales the whole cubic by a common nonzero factor and gives a representative with nonzero vacuum entry.

## Local certification and independent check

HomotopyContinuation.jl 2.24.1 tracked a path from the residual of the rounded boundary seed to zero. Its `certify()` returned one distinct nonsingular real root. The method follows the package's Krawczyk certification. [Certification method](https://arxiv.org/abs/2011.05000)

The separate Python implementation uses python-flint 0.9.0 at 320 bits. It constructs amplitudes from the 24 permanent permutations for each Fock coordinate, divides by the square root of the occupation factorial, and differentiates the products directly. Eliminating the 20 residuals and the three coefficient auxiliaries gives a 31-dimensional boundary KKT system. Five interval-Newton midpoint updates from the printed seed give its reproducible center. For the box constructed by outwardly rounding the coordinate radii $10^{-65}$ the script checks strict Krawczyk inclusion and an interval infinity-norm bound below $2.38\times10^{-58}$. This proves existence and uniqueness in that box. [Arb matrix arithmetic](https://python-flint.readthedocs.io/en/latest/arb_mat.html)

Let $J=D_x C$ and $H$ be the Hessian of $\|A-B\|^2/2+\lambda^TC$. Positive interval elimination pivots for $JJ^T$ establish constraint regularity. All pivots for $H+J^TJ$ exceed 0.04318, giving positive definiteness on $\ker J$. The normalized derivative into the physical side is enclosed by

$$
\frac{2\lambda^TC_s}{\|B\|^2}
=[1.18106767237344285758924616676866902879845836242348830035527
\mathbin{\pm}5.76\cdot10^{-60}]\cdot10^{-5}.
$$

Indeed $Jx'(s)=-C_s$ along any feasible curve parametrized by $s$. Stationarity gives the displayed derivative. Constraint regularity gives feasible curves for small positive $s$; continuity keeps $A\ne0$. Tangential second-order sufficiency together with the strictly positive one-sided derivative proves a constrained strict local minimum. It also shows that this boundary value can be approached with positive success probability. The explicit local inequalities use the chart's own scale coordinate $s$, which differs from $r^2$ in the prior optimizer.

## Global coverage

On any full-projective-rank patch, a positive-fidelity interior critical point has output ray B. To see this, vary an output representative along the component of B orthogonal to it, with a phase chosen so that the overlap increases. This gives a nonzero derivative whenever the fidelity is strictly between zero and one. A submersion lifts this variation. The orthogonal-output locus has fidelity zero throughout and cannot improve the threshold. Elsewhere an enumeration must cover critical outputs from the rank-deficient locus and all physically attainable limits.

The zero-fidelity critical set actually contains a continuous physical family. For example fix the first three occupied rows as $(e_1+e_5)/\sqrt2,e_2,(3e_3+4e_4)/5$. The two complementary directions $(e_1-e_5)/\sqrt2,(4e_3-3e_4)/5$ give nonzero outputs proportional to $x_1^2x_2$ and $x_1x_2x_3$, respectively. The map from the fourth-row plane has rank two, also for nearby triples. On each such plane a nonzero direction gives an output orthogonal to B. These points have infidelity one and can be excluded analytically from a search near the threshold.

The earlier `hc/hc_inverse.jl` solves a fixed-target inverse fibre. A list of its isolated roots does not by itself enumerate fidelity critical values. The signed KKT solve in the present chart certified one nonsingular real root at $s\in[-0.17388343649,-0.17388343647]$ with squared normalized residual below $1.5\times10^{-36}$. Its negative sign excludes that representation from the physical side.

The independent 320-bit inverse check encloses an exact solution of $A=B, C=0$ in the signed chart. It verifies that the first three completed rows have positive norm in signature $(4,1)$ and the distinguished row has negative norm. The signed parameter is $s=-0.17388343648373529915349775930211186496119370708186\ldots$, giving $r^2=s\|a\|^2/(1+s\|a\|^2)=-0.04030220548213506103347300887473723698746858854008\ldots$. This resolves the reality and signature of this one exact inverse.

The independent checker also evaluates the ray infidelity directly, allowing arbitrary scale, over the entire box of half-width $10^{-10}$ in all 25 visible real coordinates around its Newton center. An outward-rounded enclosure is $8.751\times10^{-7}\pm3.80\times10^{-11}$, above the proposed threshold throughout. This enclosure is independent of $s$ and applies to all feasible representatives in the box.

There is also an exclusion uniform in the entire fourth row. Box only the 17 real coordinates of the first three visible rows at half-width $10^{-12}$. Let $K(q)$ have as its four columns the permanent vectors with each successive coordinate vector as the fourth row. The interval solution of $(K^*K)w=K^*B$ gives a normalized squared residual enclosed by $8.7508\times10^{-7}\pm3.07\times10^{-12}$. This bounds the infidelity from below for **every** fourth-row direction and every compatible $s$ over that triple box.

A reproducible positive-success example uses the rounded Newton center and $s=10^{-12}$. Gram–Schmidt of the first three rows for the inner product $q r^*+s(q a^*)\overline{(r a^*)}$ enforces exact feasibility. Evaluating the permanent after completion and normalization gives infidelity $8.75079855529815719909036663720129513623906435762734\ldots\times10^{-7}$ and heralding probability $9.66010156672956130473810789272839082822815209638630\ldots\times10^{-14}$. The script prints rigorous balls for both.

### A global exclusion for singular outputs

Every singular ternary cubic, including every singular output in the closure, has infidelity with B greater than $6.78168\times10^{-6}$. This covers singular *output cubics*. A singularity of the circuit-to-state map or a circuit with vanishing success probability can still have a smooth limiting output.

For any Fock vector $b$, form $f_b=\sum_n b_n x^n/\sqrt{n!}$. Let $M_b:(S^2)^3\to S^4$ send a triple of quadratics to $\sum_i h_i\partial_i f_b$, using ordinary, unweighted monomial bases in these two coefficient spaces. If $f_b$ has a complex projective singular point, evaluation there is a nonzero functional annihilating the image. The matrix then has rank less than 15. The same rank bound holds for the zero polynomial.

Interval symmetric elimination on the realification of $M_BM_B^*-2^{-13}I$ proves it positive definite. For any coefficient difference $u$, the six quadratic shifts for each partial derivative give

$$
 \|M_u\|_F^2=6\sum_n |u_n|^2\sum_i n_i^2/n!\ \le 18\|u\|^2 .
$$

Indeed a fixed column has a distinct row index for each differentiated monomial that occurs. The three occupation partitions give weights $3/2,5/2,3$ before the factor of six. If $M_b$ loses rank, take a unit left null vector. It gives $2^{-13}<\|M_B-M_b\|_2^2\le 18\|B-b\|^2$. Minimize over complex multiples of the singular vector $b$ and divide by $\|B\|^2$. The resulting uniform infidelity bound is $2^{-13}/(18\|B\|^2)$.

In particular, at any ordinary circuit point near enough to challenge the fitted minimum, all four data lines must be nonzero and pairwise distinct, with no three concurrent, and all four occupied-herald coefficients must be nonzero. A zero line leaves at most a single product of three lines. A zero herald coefficient or repeated line gives a common factor, and at a triple concurrence every summand vanishes to order at least two. These observations apply at positive success. Dividing a vanishing output along a limiting path still requires analysis of the first nonzero term.

### Enumeration ledger

The degree product of the lifted 55-variable chart system is **3,637,978,807,091,712,951,660,156,250,000,000,000** classical start paths. This is the count for the particular unsaturated total-degree construction, not a count of critical points or a lower bound on what a sparse method must track. Four actual total-degree paths, zero-based indices 3,728,312,091 through 3,728,312,094, were reported at infinity by the endgame. Their status is numerical. The finite boundary and signed roots above were obtained by targeted parameter continuation.

Fixing the three coefficient auxiliaries and grouping the remaining variables by the four visible rows, the signed parameter and the KKT variables gives block sizes $(5,6,6,8,1,26)$. Multiplying the corresponding multidegree forms and taking the coefficient at those block sizes gives 749,732,305,049,464,214,858,124,564. This counts the generic multihomogeneous starts for this construction.

For the sparse system with all 55 variables, the mixed volume is **at least 7,378,619,323,328**. The script chooses one segment from each support using floating arithmetic, verifies the two endpoints of each difference against the actual integer exponent vectors, and computes the absolute determinant of the resulting 55 by 55 difference matrix over exact rationals. This determinant is the normalized mixed volume of the segments. Monotonicity under inclusion gives the stated lower bound for the Newton polytopes. Thus direct polyhedral tracking on this formulation still needs trillions of generic complex-torus starts. This says nothing about the minimum size of a saturated or geometrically reduced formulation.

Fixing the decimal radix and the two positive square roots still leaves a sparse lower bound of **1,844,654,830,832**. In the segment matrix, the last three rows are supported only in their respective auxiliary columns and their absolute entries are $1,2,2$. Projection to the first 52 coordinates therefore divides the determinant by four. No projected monomial used here disappears on specialization. In each residual equation all amplitude terms have the same nonzero Fock weight, all contain a fourth-row variable, and the radix terms combine to a single nonzero target component. In each stationarity equation a residual variable identifies the Fock weight of its terms, while multiplier terms carry no auxiliary coefficient. The six frame constraints already have integer coefficients. The projected segments are consequently contained in the Newton polytopes for the fixed target.

**An ordinary physical critical point.** At a block circuit $U=Q_3\oplus I_2$, the heralding probability is one. In the polynomial for the heralded output, $L_4=0$ and $c_1=c_2=c_3=0$. A first-order rotation between a data mode and the herald produces a term containing both a previously zero $c_i$ and the previously zero $L_4$. Rotations with the vacuum mode also leave the visible output unchanged to first order. The data block moves on the orbit of $|111\rangle$ and a herald phase has no projective effect. Consequently any stationary point on this orbit is stationary for the full physical fidelity. In the orbit chart the three data rows are mutually orthogonal, the first two data pivots are fixed, and the scale of the third data row fits the target. A 43-variable lifted solve and `certify()` isolate a nonsingular real orbit root with full-circuit infidelity $0.4294860874365\pm3.07\times10^{-14}$. Nonsingularity here refers to the orbit equations. The enclosing full system may have additional degeneracy. A broader 12-path attempt on $U(4)\oplus U(1)$ returned no endpoint: one accuracy termination, three ill-conditioning terminations and eight step-size terminations. These paths remain unresolved.

**Inverse-fibre search.** From 192 random physical starting frames, two-leg complex parameter homotopies gave 172 individually certified nonreal target endpoints. Thirteen first legs returned no simple endpoint and seven second legs terminated with a singular start Jacobian. These are per-path counts, with no deduplication across starts. None provided a real physical witness. The run peaked at 1,222,049,792 resident bytes. No path from this sample is used as evidence of exhaustive coverage.

## What remains undecided

The global critical-point solve is incomplete. No certified physical point in this round beats $8.75\times10^{-7}$. The local minimum and the singular-output bound leave other smooth ordinary outputs and smooth limiting rays untested. In particular, the box certificate covers one region of the routed-row sheet. Other parts of that sheet, the vanishing occupied-herald column, and points where even the divided cubic vanishes may yield different smooth rays. An exhaustive count of finite roots in a single affine chart would leave these limits open.

The next reduction I would use is the complete-quadrilateral incidence variety over a **varying smooth output cubic**, exploiting the uniform separation from the singular discriminant proved above. Apply the nondegeneracy conditions before specializing to B, retain its compactified exceptional fibres, and determine the saturated degree before tracking all branches and checking physical signs. This is the outstanding calculation. Neither alternative in the task has been established for physical B.

## Reproduction

Run from this directory. The Julia environment used Julia 1.13.4 and HomotopyContinuation.jl 2.24.1. Context7 exposed the upstream documentation without a version-specific index, so the certification interfaces were also checked against the installed source. The Python checks use the prescribed research environment. No additional package installation is needed.

The managed shell reported inherited niceness 15. Runs were invoked with `nice -n 10`; the sandbox denied an additional priority change and the commands continued at their inherited low priority. The heavy Julia runs used one thread, with a wall-time limit and one run at a time.

```sh
export JULIAUP_DEPOT_PATH="$PWD/jl/juliaup_depot"
export JULIA_DEPOT_PATH="$PWD/jl/julia_depot"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
jrun() { timeout 360 nice -n 10 jl/juliaup/bin/julia -t1 --heap-size-hint=1800M --project=jl/hcenv codex_critical.jl "$@"; }
jrun boundary
jrun interior
jrun orbit
jrun degrees
jrun all 3728312091 4
jrun vacuum 12
jrun sparse
jrun search 192
research_python="python3"
nice -n 10 "$research_python" codex_boundary_check.py
nice -n 10 "$research_python" codex_signed_check.py
nice -n 10 "$research_python" codex_singular_bound.py
```

The `all OFFSET COUNT` mode uses a BigInt offset into the classical start set and tracks just the requested batch. It certifies eligible endpoints individually. A complete enumeration would need path accounting including failures, singular endpoints, chart changes and positive-dimensional components. The mixed-volume calculation by itself would also omit coordinate strata unless they were handled explicitly. In particular, exact preimages have all fitted residuals equal to zero.


## Explicit interval centers

Each listed integer is divided by $2^{240}$. The outwardly rounded box radius is $10^{-65}$ in every coordinate. For the boundary, the first 25 entries are the free real coordinates in column-major row-matrix order (real part then imaginary part, omitting fixed entries), followed by the six multipliers. For the signed inverse the final coordinate after those 25 is $s$. Both lists use the exact-decimal reading. Passing `--from-report` to the corresponding Python checker verifies the displayed data directly, without Newton iteration.

<!-- dyadic boundary -->
```text
171439719667024686798808907195015002405349992843571348939347209394665793
103535787585002615762853909326923464273659728489691499851898577798215451
140021825329109290138839205060349552815495734257371024705901909355392706
378970299553885216375815985891278167612541223138613533315410078375914391
-255696024734266461695087614175344770958866200645748593965068119366715034
-89465568948291000979592228069293927590412750191478146845116579389797093
-487601134768423722452429881551088231101741360772013190132173696088137073
428859210982420017280514907635602209055815193584264634323882476666182035
-31740462705858891406331251089616562317564505998862825134797368189516473
-749034746857329078854323556295862227188537784866969304750182028371202196
-524242329545977122340053758936822452121550817870695471915707677232162887
247923205624416407667435062980006213143360779148637023310815953703569717
159312772795900357559945334795829102128169040539151693339046272533216715
1627353770577427736180236627000675164401058933832878225032962428474562752
117676962257041969239799585868398178218183359868877307463382496650636257
894281093244316496190242396686612475318596466601902202104402014979001133
8183391636605767192818030791298305545851302977432061436921739868019256
-573120602495524024673863579347891217972038389216776814134624740054082730
1303752025729092057149948208220720830508388354857946595517635795914456269
-2688341829131849078186831231428936036702311314770542183396626717993791751
645944747497020085696534107903828473104615224111515309942250103884746740
305723074528896015030021444024487831533019318886287258473066768795796660
-58908351370115736609834438727789799902973366635081530186000509513765067
162367312352028421627312204946694994608119236608604107863324885276089208
-116088322050132902707619796257152687654810946249340848151559880583715607
-40568449877508709972619061330964092275735946434005455960083890043148
7632451382145981397903134796579832385156019941964024222519029505451
-207582192183296052637143041561897791147400942735443165739048417875496
-10307104365638433635449189903763385119480207288319654250894946045769
59761326866603729200606092459409136298851766723521073407022801472721
-21465719183376948471129494678215980145657048588934271515772250424438
```

<!-- dyadic signed -->
```text
194742366644839759869522767748593145252322357071313638201535184295284968
99844640532219698575965655623480848304138050438488803902428645007246783
205516331299157671102599787872635551393026682825485888063403158008737454
442663327621913316261390820274333811273478061801241939099354644666227043
-211399389782098769029180206381843744024256610474796509246710336073771394
-84784642847700397267231048641786359104654851351137286653908914398032414
-496452264646723548847622680443539645814335225601462625524780776316443471
458809837885029599156190304271680640376551336816779400239331736352766753
24853668401569500774292462128943474593139449029940454533043030129858652
-616178962990552609914914784451382994809778245597897648149262126791294822
-520635630795556058428595158039776632067653894810368347219728352725222649
158840756742359661437713341283760398886812579530560117905151247440180179
432555510658828549644518529119574390910899499762689395758101031507642957
1791354164492965738874610138204589781331663859342913992157815202245070296
124528520011904029955071040813069052864045948330065840247942042725889090
913289588299353671492677242711225190009783058521009362412721773837446899
41103685883708585615249336032228073398205613229348219213482961999007583
-469810835518527391114475036084891585161358628733071620885759747911076944
1175871840543012068900525346979607473622674800411735608586472431208053309
-2730427824274479532261070721603493332021909563727155919441458932569329043
866709713327816709308066989921229277023029890617648964081966354204680038
378611170432817550700150076320854411433842259081531266182774085608762301
-72290581543121890966515327011089762722647117665841030850726642507060602
179941442947264626518476020509763626596675856634705969456029343867091697
-92498567823836176830129761605115341493446267586564669511276534001221708
-307225439364866339195551395520277474201093980564031797068914597617407052
```

