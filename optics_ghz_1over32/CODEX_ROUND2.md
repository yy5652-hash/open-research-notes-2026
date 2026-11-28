# Six-photon heralded GHZ, round 2

**FULL PROOF DRAFT — 26 November 2026.** For six single photons, six vacuum inputs, passive 12-mode optics, ideal number-resolving heralds and local Pauli feed-forward, the maximum total success probability for a three-qubit dual-rail GHZ state is **1/32**. Of the 129 support types left by round 1, 124 have no successful event. The other five share a complementary-minor identity that bounds the sum of all their herald probabilities. The exact construction at the end attains the bound.

## Model and prior bounds

The probability is the **sum** over all detection patterns leaving either sign and any complementary pair of computational basis states, up to the specified local Pauli corrections. We use the 12-mode model in STATEMENT.md, the support and collision reductions in THEORY.md, and the 244 previously bounded support types in CODEX_ROUND.md. Use the two repairs in REVIEW_codex_astra.md. At round 1 line 54, proportionality of x and y contradicts T(x,x,z)≠0 because the pure-sector equation gives T(y,y,z)=0. At line 192, four nonzero pairwise perpendicular vectors spanning a plane cannot have a nondegenerate restricted form: two independent perpendicular vectors already span the plane. The plane cannot be totally isotropic in the nondegenerate ambient three-space. The restriction thus has rank one, and at most one vector lies outside its radical. This supplies the stated 3+1 multiplicity. The attainable value 1/32 is from [Bartolucci et al.](https://arxiv.org/abs/2106.13825). The numerical optimality conjecture appears in [Hartnett et al., §V](https://arxiv.org/html/2508.16505v2), with a separate numerical benchmark in [Parellada, Table I](https://arxiv.org/abs/2609.07890v2). The smaller 1/54 construction already appears in [Gubarev et al., Eqs. 14–15](https://arxiv.org/abs/2004.02691). The November 26 literature check found no resolution of the global question. Priority is unassessed. The previous numerical screen is used only to order the cases below.

Write the occupied isometry as signal block A and detector block B. For any positive-probability successful pattern, M=A^(-T) exists, the three clicked detectors t are distinct, and Z=B[t,:] has rank three on all 129 remaining types. Every column z_i of Z is nonzero. These facts are proved in the earlier rounds. Use indices 0 through 5 and the symmetric trilinear permanent T(x,y,z). For each input triple I the matched coefficients are

    T(z_i,z_j,z_k) = α per M[O,Iᶜ] + β per M[E,Iᶜ].                    (1)

Here O,E are the complementary rail colors. Physically α=λ and β=±λ, with event probability 2|λ|². The earlier support theorem permits at most one row of each color in every input column. Each remaining support has exactly one admissible unordered split relative to the physical rail pairs. In fact the balanced graph bipartition itself is unique up to global exchange: a connected component fixes both colors up to exchange, and for shape (1,5) the singleton must fill the smaller color class of the five-component. The census also enumerates all balanced splits without imposing the rail-pair restriction. Consequently graph isomorphisms that permute the inputs and relabel the rails transport (1), allowing a color swap.

Multiply rows and columns of M by nonsingular diagonal matrices until all spanning-forest entries equal one. The possible extra entry is η; η≠0 and a root of det M is always excluded. Normalize α=1 and write β=ρ≠0 in the resulting complementary table. In detail, for M'=diag(r) M diag(c), put Z'=diag(u) Z diag(c)^(-1). If R_O is the product of r over O, C the product of all c, and U the product of all u, then α'=Uα/(C R_O), and likewise for β'. Therefore |αβ det M| and the magnitude of the product of two complementary determinants of Z transform by the same factor |U²/C|. The algebraic gauges used below impose no Hermitian assumption on the interferometer.

## Priority 342 and a sum over detectors

Here is the full classification needed for an accepted event on representative 342. It also gives the bound on its four isomorphic catalog entries. The sparse-pivot argument below, with k=z5 and U=(z0,z1,z2), forces η=−1, the radical column s=z4, and T(s,s,z0)=−ρ. Put x=z0 and d=z3. The normalized U-column scalings equal one in this case. The pivot identities and table give

    z1=x+s,  z2=x−s,  T(x,x,x)=0,  T(s,x,x)=1,
    T(d,x,x)=T(d,s,x)=0,   T(d,s,s)=−ρ.

Indeed the displacements follow from b1=−ρ,b2=ρ in the notation below, and expansion of T(z0,z1,z2)=ρ gives the pure contraction. After a coordinate permutation and product-one diagonal detector-row scaling, s=(1,1,0). Now x=(v,0,h), up to interchange of the first two coordinates, because T(s,s,x)≠0 and T(x,x,x)=0. The other entries give h=−ρ/2, 2vh=1. Since s is its radical, k is proportional to (−1,1,0); T(k,x,x)=1 fixes that multiplier to one. Solving the three displayed linear equations for d gives d=(−v,0,h). This forces

    det Z[:,034] det Z[:,125] = −2ρ,     |det M|=2.

The verifier inserts the columns into all twenty original permanent equations and evaluates the six-by-six signal determinant. In particular the identity is compatible with arbitrary complex ρ≠0. Transporting it back to physical coordinates gives for every accepted t with the same complementary cut I=034,J=125

    |λ_t|² = |det A| |det B[t,I] det B[t,J]|.                        (2)

The input cut is fixed across events and both signs. Cauchy–Schwarz and Cauchy–Binet, extending nonnegative sums to all three-row subsets, give

    P ≤ 2 |det A| sqrt(det D_I det D_J),    D=B†B=I−G,  G=A†A.

Subscripts here denote principal submatrices. Fischer's inequality gives det G≤det G_I det G_J. Each eigenvalue g of the two principal blocks satisfies g(1−g)≤1/4, so the square root of the product of these six factors is at most 1/64. Hence **P≤1/32**, including singular D. The five types are 309, 313, 341, 342 and 370.

## Priority 305, priority 278 and the general pivot obstruction

Write F_k(x,y)=T(k,x,y). Its matrix has zero diagonal and off-diagonal entries k3,k2,k1; its determinant is 2k1k2k3. A nonzero sparse k has rank two. Suppose the five other columns comprise U0,U1,U2 and v,w with F_k(U_i,v)=F_k(U_i,w)=F_k(v,w)=0. First take the case where the triangle on the U's has three nonzero edges. Rescale the U's so these three contractions equal τ≠0. For a candidate radical column s∈{v,w}, denote the other column by d and define p_ij=T(s,U_i,U_j), q_ij=T(d,U_i,U_j), h_i=T(s,d,U_i), C0=T(U0,U1,U2). All are read from (1).

Except for the parallel alternatives handled below, v,w are independent. Indeed, proportional columns would give proportional pair tables with the same nonzero multiplier. The scripts certify a nonzero minor, two incompatible minor values, or a zero table opposite a nonzero table. The U-span has dimension at least two: if it had dimension one the normalization and τ≠0 would give U0=U1=U2 and both tables constant. This also conflicts with the explicit checks (including the repeated-column alternatives). Thus F_k is degenerate by orthogonality in dimension three. In the two-dimensional nonsingular quotient by its radical the two spans project onto orthogonal lines. The U line is nonisotropic by τ≠0, hence so is the other. Since F_k(v,w)=0 at least one of v,w belongs to the radical. The table always has some nonzero h_i. A one-coordinate k would have radical span(k) and force every h_i=0. Therefore k has exactly two coordinates. Normalize k=(1,1,0), s=(a,−a,0), with a≠0, by a row permutation and product-one diagonal scaling.

The three U's have the same projection in the quotient, since all three off-diagonal values equal τ. Put x=U0. Then x3≠0 by F_k(x,x)=τ; write B0=T(s,s,x)≠0 and u=d3/x3. Since T(s,s,s)=0, expansion of the p's gives

    b1=p12−p02, b2=p12−p01, ℓ=p01+p02−p12,
    U_i=x+(b_i/B0)s  (b0=0),   ℓ=T(s,x,x).

Six necessary identities are

    B0(q01−q02)=(b1−b2)h0,  B0(q12−q02)=b1 h2,
    B0(q12−q01)=b2 h1,      h_i−h0=b_i u (i=1,2),
    3[B0 q01−(b1+ℓ)h0]+u[B0 C0−(b1+b2)ℓ−b1 b2]=0.                 (3)

For the last identity F_k(x,d)=0 gives d1+d2=−u(x1+x2). Substitution gives T(x,x,d)=−uT(x,x,x)/3+ℓ h0/B0. Expand C0 to eliminate T(x,x,x). The other five follow directly by multilinearity.

* On 305 take k=z5, U=(z0,z1,z4), and v,w=z2,z3. For both candidate radical columns b1=0 but h1−h0=η−1≠0.
* On 278 take k=z5, U=(z1,z3,z4), and v,w=z0,z2. Their pair tables consist of one zero and one nonzero table. The residuals in (3) include a nonzero unit for either choice, respectively ρ² and ηρ.
* On 342 the alternative s=z3 is impossible. For s=z4 two residuals are ρ(B0+ρ) and ρ(B0+η²ρ). Invertibility excludes η=1, hence η=−1. This gives the geometry used above.
* For each of the other pivots listed in codex_sparse_pivot.py the exact residuals contain either a nonzero Laurent monomial or a nonzero Laurent monomial times η−1 when this root is excluded, apart from the following specialization. On 310 a possible branch imposes B0η+1=0, B0+η=0 and (u−1)(η−1)=0; consequently η=−1, B0=u=1. The final residual is −3ρ.

For 264 and 306 the parallel alternative has equal nonzero pair tables, so v=w. In the normalized indexing the table reads p=q=(0,a,b) in order 01,02,12 and h=(a,b,0), with ab(a−b)≠0. If H=span(U0,U1,U2,v) has dimension three, T(k,v,H)=0, since F_k(v,v)=0 also. Thus k is in the radical of F_v. A one-coordinate v would give h=0. A two-coordinate v puts v,k in the same coordinate plane. Since h_i=T(v,v,U_i), U2 is in the plane and U0,U1 have unequal third coordinates. But F_k(U2,U0)=F_k(U2,U1)≠0 gives equal third coordinates. If H has dimension two, F_k on H has radical containing v, and the normalized U's agree modulo v. The different h_i force T(v,v,v)≠0. Take x=U2, with T(v,v,x)=0; then U_i=x+h_i v/T(v,v,v). This gives p02=p12, a contradiction.

Next take a triangle with exactly two nonzero edges. The restriction of F_k to the U-span has rank at least two: a rank-one symmetric form is a square, and its two nonzero edges meeting all three vertices force the third edge nonzero. If v,w are independent, nondegeneracy of F_k would force the U-span to have dimension at most one. With a one-dimensional radical the projected v,w span at least a line and its annihilator has dimension at most one in the quotient. Again the restriction has rank at most one. Thus v,w are parallel. The table rejects this except on 58 and 65, where v=w, the triangle is (ρ,ρ,0), p=q=(0,1,1), h=(1,1,0). If H has dimension two its restriction has radical v, a contradiction. Dimension three again puts k and v in the same two-coordinate plane, with U2 in the plane. Equal third coordinates of U0,U1 would imply F_k(U2,U0)=F_k(U2,U1), contrary to the triangle. These are the six missing-edge representatives in the verifier.

## Four-column obstructions and type 282

For representatives 67, 316, 349 and 352 choose the ordered quadruple (a,b,c,d) and pivots k,s as follows. Normalize the four nonzero cross values of F_k between ab and cd to one by column scalings; F_k(a,b)=F_k(c,d)=0. In every case T(k,s,j)=0 on the quadruple. In this table A,B,C,D,F,G are the F_s values on ab,cd,ac,ad,bc,bd.

| Rep. | k,s | a,b,c,d | (A,B,C,D,F,G) |
|---|---|---|---|
| 67 | 5,4 | 0,1,2,3 | (ρ,0,1+ρ,1,1,1) |
| 316 | 5,4 | 0,1,2,3 | (η,0,1+1/(ηρ),1,1+1/ρ,1) |
| 349 | 2,4 | 0,1,3,5 | (ηρ,ρ,0,ρ,ηρ,0) |
| 352 | 5,2 | 0,3,1,4 | (1,1/(ηρ²),1,1+1/ρ,1+1/(ηρ),1) |

Both pairs consist of independent columns, by the cross determinant CG−DF except possibly on 352. There the unscaled table has T(5,0,1)=T(5,3,1)≠0 but T(2,0,4)−T(2,3,4)=1, and T(0,3,1)≠0 while T(0,3,4)=0. The quadruple spans dimension three: in a plane its two ordered pairs would both be bases and the rank-one cross matrix of F_k would define a rank-one form, incompatible with zero on each pair and nonzero on all cross entries. Since A≠0 the pivots are independent. The vanishing of T(k,s,·) now forces k,s into the same two-coordinate plane with opposite sign on one coordinate (up to a scalar). This follows by taking the radical of F_k.

Write c_i for the remaining coordinate of each outside column. Both restricted forms have entries of the form c_i l_j+c_j l_i. If c_i=0 the within-pair zero of F_k forces its partner's remaining coordinate to vanish too, since the cross entries are nonzero. The first pair cannot both vanish by A≠0. The second cannot both vanish by B≠0, or, when B=0, because equal cross rows of F_k would force equal cross rows of F_s: both forms' columns on this pair are then proportional to the same vector of remaining coordinates on the first pair.

Hence take h_i=1/c_i and rescale the h's together so h_a=1. For either form, multiplying each ij entry by h_i h_j gives an additive pair table, whose three opposite matching sums agree. The F_k sums give h_b=ε, h_c=t, h_d=−ε t with ε=±1, t≠0. The F_s sums give C−G=ε(F−D). Exact substitution excludes 67,349,352 and forces η=−1 on 316.

In the **original** 316 column scales with η=−1, F5 has cross rows (−ρ,−ρ),(ρ,ρ). F4−F5 equals one on 01,02,12 and zero on the other pairs. The matching sums for the difference force h0=h1=h2 and those of F5 then give h3=h2. The remaining coordinates c_i are therefore constant. Write the F5 pair entries as m_i+m_j with m=(−ρ,ρ,0,0) and F4 entries as l_i+l_j with l=m+(1,1,1,−1)/2. These additive representations are unique. For fixed constants p,q the outside cubic must then satisfy

    T(i,j,k) = p(l_i l_j+l_i l_k+l_j l_k) + q(m_i m_j+m_i m_k+m_j m_k).

Indeed the two linear forms in the first two coordinates contributed by the pivots are proportional to their sum and difference after coordinate scaling. Expanding T with constant third coordinate pairs these two coordinates symmetrically, giving precisely the displayed difference of two squares after absorbing constants. The catalog values in order 012,013,023,123 are 0,1,1,1. Subtracting the first from the second forces p=−1, whereas the third would then equal 1/4.

On 282 the linear form T(2,5,·) is nonzero on 0 and vanishes on 1,3,4 (numbers denote columns). Columns 2,3,4 are independent by applying the functionals for pairs 01,05,15; the matrix of values has rows (0,ρ,0),(ρ,0,1),(0,0,1). Thus 1 lies in the span of 3,4. But T(0,5,·) is zero on 3,4 and nonzero on 1, a contradiction.

## The census up to the six-cycle

Of the 129 entries passed forward by round 1, the preceding arguments exclude 121 and bound 5. The last three, 360, 361 and 372, have the same alternating six-cycle. This count is obtained directly from railtypes.json after recomputing the unique legal split, component shapes and the explicit prior exclusions. No generic-parameter or probability-volume inference enters the count.

## Six-cycle 360, 361, 372: Gale equations and a split-cubic obstruction

Use representative 360. Write e=η, r=ρ; er≠0 and e≠1. Its normalized table has the following values on the 20 triples in lexicographic order starting at 012:

    0, er, 0, r, 0, 1, 1, 1+er, 1, r,
    er, 1, 1+r, 1, 1, 0, er, 0, r, 0.

For example the values on 034 and 125 are respectively L=1+er and 1+r. The two determinants of the mixed evaluation matrices on pairs from 034 versus singles from 125, and vice versa, are −(1+e²r³) and −(1+er³). These cannot both vanish. In particular at least one of Z[:,034], Z[:,125] is invertible. The graph relabeling of rails (1 3)(2 4) induces the input permutation (0 1)(2 4)(3 5) and interchanges the two triples. After possibly relabeling and returning to the spanning-tree gauge, assume Z[:,125] invertible.

Let K be a 3-by-6 basis matrix of the kernel of Z, so Z Kᵀ=0, with K[:,034] the identity. Put P_ijk=det K[:,(i,j,k)] using the indicated order and let m_ijk be the symmetric target value. For each pair i,j one necessarily has

    Σ_k P_ijk m_ijk = 0,                                              (4)

with repeated-index terms zero by alternation. In fact the vector with coordinates P_ijk belongs to the row space of K, so Σ_k P_ijk z_k=0. Contract with T(z_i,z_j,·). Equation (4) does not require nonvanishing of any target entry or any other minor. Write

    K = [ 1  a  b  0  0  x ]
        [ 0  y  c  1  0  d ]
        [ 0  h  z  0  1  i ] .

Here the scalar i denotes the bottom right entry. Expansion of (4) gives the following necessary system, retaining sufficient equations for exclusion:

    b=−(a+L)/(er),     d=−(c+L)/r,    h=−(i+L)/(er),
    iy=h(d+e),   dz=c(i+1),   by=a(c+1),
    az=b(h+1),   hx=i(a+1),   cx=d(b+1),
    L+(1+r) P125=0.                                                   (5)

For the last equation one can add the oriented boundary equations for pairs 12,14,34 and subtract the one for 23. The verifier codex_cycle_gale.py checks (5) from the actual catalog and expands the rational identities below.

**Case L≠0.** Define Δ(s,t)=(s+L)(t+L)+e²r³st. Eliminate x,y,z by cross-multiplication in (5), obtaining

    (a+1)Δ(c,i)=(c+1)Δ(a,i)=(i+1)Δ(a,c)=0.                           (6)

When none of a,c,i equals −1, all three Δ's vanish. None of their arguments can be zero: if one vanishes, the other two equal −L, contradicting Δ(−L,−L)≠0. None equals −L either, since that would force another argument to be zero. Dividing the three equations by their nonzero arguments shows the three numbers (s+L)/s agree; they are nonzero and all of their pair products are equal. Thus a=c=i since L≠0. Set t=b/a; then h=t i, d=e t c and t²=−r. In particular t≠0. The first equation in (5) yields

    a=c=i=−(1−e t²)/(1−e t³).

A zero denominator would force both et²=1 and et³=1, hence e=1. Substitute these expressions and x=i(a+1)/h, y=a(c+1)/b, z=b(h+1)/a in the last equation of (5). Its left side reduces to

    −t²(e−1)(et−1)/(et³−1).

It follows that t=1/e, r=−1/e² and e+1≠0. A basis of the row space of Z is

    [  1   1   1   0   0   0 ]
    [  e  e+1  0  −e   1   0 ]
    [ −e  −e   0   e   0   1 ] .                                   (7)

When exactly one of a,c,i equals −1, the other two equal k=−L/(1−er²) by Δ(−1,s)=er[L+(1−er²)s]. The denominator cannot vanish. Both possible values of s and of s+L are nonzero, so x,y,z are fixed as in the preceding substitution. For each of the three positions of −1, the left side of the last equation of (5) becomes −r(e−1)L/(er²−1), which is nonzero. When exactly two equal −1 the remaining equation Δ(−1,−1)=0 forces 1+r=0; the last equation of (5) would give L=0.

When all three equal −1 we have b=h=−1, d=−e and x=y=z=0. Then P125=−1−e forces r=−e. In particular e+1≠0 since L≠0. A row basis of Z is

    [   1    0   1   1   0   0 ]
    [   1    1   0   0   1   0 ]
    [ −e−1  −1  −e   0   0   1 ] .                                 (8)

**Case L=0.** Here er=−1, r≠−1 and a=b, c=−rd, i=h. If b=0 then z0=−x z5 by the first row of K; if d=0 then z3=−y z1; if h=0 then z4=−z z2. The multipliers must be nonzero. Each alternative contradicts m125=1+r≠0 by replacing respectively 5,1,2 with 0,3,4; the replacement triples 012,235,145 all have zero target. Thus bdh≠0. From (5) obtain

    y=d+e=1−rd,    z=−r(h+1)=h+1,    x=b+1=−(b+1)/r.

Consequently d=1/r, b=h=−1 and x=y=z=0. Here P125=1/r−1 and its required vanishing forces r=1, e=−1. Taking z1,z2,z5 as an abstract basis gives outside vectors z0=(1,1,0), z3=(0,1,−1), z4=(1,0,1).

**Testing the three possibilities.** If W is any chosen row basis for Z then Z=H W with H invertible. Consequently the symmetric tensor fitted to m on the columns w_j must be the polarization of the ternary cubic

    f(v)=T(Hv,Hv,Hv)=6(Hv)_1(Hv)_2(Hv)_3.

Every such cubic has det Hess(f) proportional to f. This follows immediately for XYZ by differentiation and for every invertible H by the chain rule. We evaluate the symmetric tensor on *distinct input triples* to recover its ten coefficients; this uses no diagonal permanent entries as data. Specifically a monomial of f has polarized values obtained by averaging its six ordered assignments to the three argument columns. Thus a nonsingular ten-by-ten evaluation minor fixes f uniquely.

For (7) the unique candidate is

    f=(3/e²)[e²X²Y+e²X²Z−eX²Y−2XYZ−XZ²+Y²Z+YZ²].

Its Y³ coefficient is zero while the Y³ coefficient of det Hess(f) is −216(e−1)/e⁵. For (8) the unique candidate is

    f=−3[e²X²Y+eX²Z−XY²+XZ²−Y²Z−YZ²].

Its Z³ coefficient is zero but that coefficient in det Hess(f) is 216(e−1). In the symmetric tensor entry basis (indexed by unordered coordinate triples), the ten-by-ten evaluation minors used in the verifier equal −e⁹ and −e⁴(e+1), respectively. For L=0 the ten entries of the symmetric trilinear tensor, in order 000,001,002,011,012,022,111,112,122,222, are

    (0, −1, −1, 1, 2, 1, 0, −1, −1, 0).

The evaluation matrix has rank ten; f(1,0,0)=0 but det Hess(f)(1,0,0)=432. Each possibility contradicts splitting. Hence this six-cycle admits no successful event for either sign. This conclusion also holds when a mixed target coefficient cancels. The Gale argument needs no assumption that individual detector entries are dense.

## Attainment and conclusion

There is a direct exact check of the lower bound in the same normalization and detection model. Number three qubits cyclically. In input block b let the two columns be indexed by σ∈{1,−1}. Their signal entries on the two rails of b are (1,σ)/2. Label the six detectors by (g,j) with g=0,1,2, j=0,1. In such a column put 1/(2√2) on both detectors of g=b+1, and σ(−1)^j/(2√2) on the detectors of g=b−1. All other entries vanish. The six columns are orthonormal and extend to a 12-mode unitary. Within a block the signal and detector Gram matrices are each I/2; across blocks the detector signs cancel.

For one click from each group, if two photons of an input block are both detected, their two distinct occupied groups have local rows proportional to (1,1) and (1,−1), whose two-by-two permanent vanishes. Thus each block must supply one signal and one detector photon. The two assignments of blocks to allowed detector groups are the two cyclic shifts. One leaves the first rail in every block and the other leaves the second. Their amplitudes have magnitude 1/(16√2) and real relative sign determined by the clicks. All eight patterns are correctable, each with probability 1/256. The verifier also expands the six creation polynomials with integer coefficients and checks the two surviving terms for each click choice.

The 129 previously open entries comprise **124 impossible types and five types with the summed bound (2)**. With the earlier 244 types this exhausts the 373-type enumeration. Isometries without a successful pattern have probability zero. Hence the upper bound holds throughout the stated model, and the exact 1/32 construction attains it. The result is a computer-assisted proof draft over the complex numbers. It uses the earlier collision certificate (including the 96 Gröbner bases for the repeated-detector case) and the prior type proofs. No Lean formalization or external peer review of the combined theorem is claimed.

## Reproducing the new certificates

Run in the target directory with assertions enabled. Each command is local and short.

```sh
python3 -B codex_sparse_pivot.py
python3 -B codex_round2_verify.py
python3 -B codex_cycle_gale.py
python3 -B codex_cycle360.py
python3 -B codex_collision_replay.py --groebner
shasum -a 256 -c SHA256SUMS_codex.txt
```

The first script checks exact Laurent identities and lists the support IDs for its twenty representative graphs. The second checks the remaining four-column tables, the 342 identity, the census and the exact attaining isometry. The third uses SymPy 1.14.0 over rational functions for the Gale and cubic identities. Its API was checked against the official version documentation after the Context7 quota was reached. [SymPy 1.14.0 documentation](https://docs.sympy.org/latest/index.html) The fourth verifies the exceptional Gale cubic over the rationals and additional constraints on individual detector rows. The first, second and fourth use the Python standard library and local helpers. The fifth independently reconstructs the inherited (2,1) collision prefilter. For each repeated-row zero set, it computes the rational row span of all forced-zero contractions by fraction-free elimination. A required nonzero functional lying in that span eliminates the case. This re-enumerated all 233,472 configurations and gave exactly the same 48 survivors. Rerunning the inherited polynomial solver on their 30 distinct supports gave the unit ideal for all 96 signed cases. The optional flag shown above performs the polynomial replay as well. The numerical searches in the earlier logs play no role in the upper or lower bound.

Prior dependencies are STATEMENT.md, THEORY.md (especially Theorems 1, 2, 2′, 6 and 7), CODEX_ROUND.md with the repairs stated above, the fixed railtypes.json catalog and the reproduced round-1 rank certificates. The original round-1 manifest recorded STATUS.md at SHA-256 `7ca2d8091567bf4da427fef31380c32df7fed864fe2dfa3b23f86673e8eadb16`; the current manifest tracks the appended status. All earlier proof and verifier files remain at their original digests.
