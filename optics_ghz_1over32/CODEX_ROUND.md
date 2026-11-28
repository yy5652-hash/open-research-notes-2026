# Six-photon dual-rail GHZ, two- and three-photon component groups

**PARTIAL RESULT.** In the model of STATEMENT.md, the maximum over shape (3,3) is exactly **1/54**. The proof uses the two nonzero mixed-permanent matrices. It also excludes shapes (1,2,3) and (1,1,1,3). Shape (2,4) obeys **1/32**. The balanced (1,1,4) types vanish and the unbalanced ones obey **1/144**. The four-private-input argument covers thirteen further types. A sparse bilinear form excludes eight additional connected types (§VI). This settles 197 of the previously open 326 types, bringing coverage to 244 of 373. Of the 129 types still open, 80 have shape (6) and 49 have shape (1,5). Every successful detector triple on these types must have rank three (§V). All statements are about arbitrary complex isometries, including singular detector Gram matrices and zeros on selected detector rows.

## Setting and literature

Use the six occupied input columns of a twelve-mode passive interferometer. Its signal and detector blocks satisfy $A^\dagger A+B^\dagger B=I$. Each of the three qubits has two signal rails. An accepted herald leaves the cubic $\lambda G$, where $G$ is the sum or difference of the two complementary dual-rail monomials. Its probability is $2|\lambda|^2$. We use Theorems 1, 2 and 2′ of THEORY.md: whenever a herald is accepted, $M=A^{-T}$ exists, its columns have at most one entry of either branch color, and the herald uses three distinct detectors. In the independent variables $\zeta=A^T x$, the coefficient of the signal triple $J$ is the permanent of the three selected detector rows on the complementary input triple. It equals $\lambda$ times the coefficient in $G(M\zeta)$. All permanent contractions below are bilinear. Norms and isometry constraints are Hermitian.

The achievable six-photon circuit and the numerical conjecture are described in [Bartolucci et al.](https://arxiv.org/abs/2106.13825), [Hartnett et al., Table I and §V](https://arxiv.org/abs/2508.16505v2) and [Parellada, Table I](https://arxiv.org/abs/2609.07890v2). The minimal input-photon count is a separate result in [Beyond Fidelity, Appendix H](https://arxiv.org/abs/2610.26603). A November 26, 2026 follow-up search for six-photon heralded GHZ optimality and the rail-graph bound did not identify a global proof. The earlier search record is in NOVELTY.md. No literature-priority claim is made here.

Write $T(a,b,c)=\operatorname{per}[a,b,c]$ for three detector columns (or three equally indexed vectors), and
$$
 \mu(x,y)_i=x_jy_k+x_ky_j,\qquad \{i,j,k\}=\{1,2,3\}.
$$
Thus $T(x,y,z)=\mu(x,y)^Tz$. In any accepted triple every input column restricted to the three detectors is nonzero: otherwise the signal polynomial is divisible by that input's $\zeta_i$. The target has no linear factor. For example, treating it as linear in one rail, its coefficient and constant term are coprime monomials in the other rails, so it is irreducible by Gauss's lemma.

## I. Two groups of three inputs

Assume $M$ is block diagonal on two triples of rails and photons, with a 2:1 rail coloring in each and opposite majorities. The triples themselves may be disconnected. In each group the two majority rail rows have disjoint, nonempty supports. One has a single entry. Relabel inputs and rails locally and write the three rows as
$$
 c=(c_1,c_2,c_3),\quad (0,L,0),\quad(m_1,0,m_3),\qquad L(c_1m_3-c_3m_1)\ne0.
$$
The complementary coefficients for detecting one local photon when both majority rails survive are the vector $l=L(m_3,0,m_1)$. When just the minority rail survives, the complementary coefficients for detecting two photons, indexed by the omitted photon, are $c$. A local obstruction used below is
$$
 c\notin\operatorname{im}\mu(l,\cdot).
$$
Indeed, the first and third entries of $\mu(l,v)$ are $Lv_2(m_1,m_3)$.

### Leakage and the ranks of the detector blocks

Let $C,D$ be the two $3\times3$ selected detector blocks. Define $F(C)$ by taking for its row $i$ the vector $\mu(C_j,C_k)$ of the complementary two **rows**. Prime the second group's data. Matching both mixed sectors, and then both pure sectors, gives
$$
 F(C)^T D\propto c(l')^T,\qquad F(D)^T C\propto c'l^T,\qquad
 \operatorname{per}C=\operatorname{per}D=0.                         \tag{1}
$$
Both constants are nonzero, including for the minus variant. This keeps the mixed sectors that the three-pair leakage argument could not annihilate.

Neither block has a zero row. For example, if row 3 of $D$ vanishes then the second equation singles out row 3 of $C$, which must be proportional to $l$. Every column on the left of the first equation then belongs to $\operatorname{im}\mu(l,\cdot)$, contradicting the obstruction. Both ranks are at least two: the row space of $C$ contains $l$, which has a zero entry, and $C$ has no zero column. The argument for $D$ is identical.

If columns $j,i$ of $C$ are proportional with $C_{:j}=t C_{:i}$, (1) gives $l_j=t l_i, c_i=t c_j$. Indices 1 and 3 cannot be the pair, by the local determinant. A pair involving 2 forces the other corresponding entry of $l$ to vanish. Thus both majority rails have singleton supports on the paired indices. Reorder these two private inputs first, and write $C=[x,t x,u]$. The minority entry on the remaining input is nonzero by invertibility; hence $T(x,x,D_k)\ne0$ for some $k$.

We show ${\rm rank}\,F(C)\ge2$, and likewise for $D$.

- If $C$ has rank three and $F(C)=a b^T$ has rank one, expanding the zero permanent on each row gives $a_i(Cb)_i=0$ for each $i$. Some $a_i=0$. The other two independent rows $r,s$ satisfy $\mu(r,s)=0$. They have the same two-coordinate support: a dense $r$ makes $\mu(r,\cdot)$ invertible, and a one-coordinate $r$ would force $s\parallel r$. The third row has a nonzero entry outside that support. Its two products with $r,s$, restricted to the two occupied coordinates, are independent. This contradicts rank one. Rank zero is excluded by (1).
- If $C$ has rank two and its three column lines are distinct, their three pair products form a basis of the symmetric square of their two-dimensional span. To see this, take two of the lines as coordinate vectors; the third has both coordinates nonzero. The three nonzero coordinate functionals on this span (the three detector rows) span its dual. Their three pair products span at least two dimensions, including when two are proportional. Pairing these two families is precisely $F(C)$, up to transposition, ordering and the common normalization of symmetric tensors.
- For $C=[x,t x,u]$ with $x,u$ independent, columns of $F(C)$ include nonzero multiples of $\mu(x,x)$ and $\mu(x,u)$. The first is nonzero by $T(x,x,D_k)\ne0$. If $x$ is dense the map $\mu(x,\cdot)$ is invertible. If exactly two entries of $x$ are nonzero, proportionality of the two products forces $u$ onto the same support, giving a zero detector row. Both alternatives exclude rank one.

If $C$ were invertible then $F(D)^T C$ would have rank at least two. Hence **both selected blocks have rank exactly two**.

### Ruling out proportional columns

Suppose $C=[x,t x,u]$ and the columns of $D$ are pairwise nonparallel. Since the first private input has zero one-detector coefficient, $T(x,D_j,D_k)=0$ for all $j\ne k$. The three pair products span the symmetric square of the column plane of $D$. The symmetric form $T(x,\cdot,\cdot)$ therefore vanishes on that plane. Its determinant is $2x_1x_2x_3$; a nondegenerate form in dimension three has no totally isotropic plane. Thus $x$ has exactly two nonzero coordinates. But $T(x,x,u)=0$ now forces $u$ to miss the third coordinate too, a forbidden zero row.

If both pairs are parallel, write $D=[y,s y,z]$. The functional $T(x,y,\cdot)$ vanishes on $x,y,u,z$ by (1), since private inputs have zero one-detector coefficient. Also $T(x,x,z)$ and $T(y,y,u)$ are nonzero by the nonzero minority entry on the remaining input of each block. If these four vectors span dimension three, $\mu(x,y)=0$. Both have support at least two; a dense $x$ is impossible, and support two again contradicts $T(x,x,u)=0$. If they span dimension two, $x,y$ are independent by the two nonzero contractions. Write $u,z$ in that basis. The mixed contractions with both $x,y$ vanish. Then $T(x,x,z)\ne0$ and $T(x,x,u)=0$ force $u\parallel y$; similarly $z\parallel x$. In particular $T(x,u,z)=T(u,y,z)=0$. By (1) the minority entries on the private inputs in **both** groups vanish (the paired columns are proportional). Both groups then consist of three singleton components. This case is already excluded by Theorem 7. This proves that in all the present cases of interest the three column lines in each group are distinct.

### Detector directions forced by the mixed sectors

If the three row lines of $C$ were distinct, both families of symmetric pair products in the rank-two argument would be bases. Then $F(C)$ would be invertible, contradicting rank one in (1). Exactly two rows are parallel in each block. The paired indices must be the same. For instance, if the pairs differ, write the three pairs of local row directions as $(x,y),(x,v),(u,y)$, with nonzero multipliers and independent $x,u$ and $y,v$. The first mixed matrix contains a nonzero $\mu(x,x)\otimes y$ term and a $\mu(x,u)\otimes(\alpha y+\beta v)$ term with $\beta\ne0$. The two first factors are independent because the three input column lines are distinct (pair evaluation on binary quadratics is injective). The matrix would have rank two.

For the common paired indices write the rows as $(a_i x,b_i y)$, $(a_j x,b_j y)$, and the remaining row as $(d,e)$. Expanding the mixed sectors in the independent products $\mu(x,x),\mu(x,d)$ and in the independent rows $y,e$ forces
$$
 a_i b_j+a_j b_i=0,\qquad d\parallel l,\quad e\parallel l',\qquad
 x_j x_k=h c_i\quad(\{i,j,k\}=\{1,2,3\}).
$$
In the last relation the indices are local photon indices and $h\ne0$; the analogous relation holds for $y$. Write $d=k l$, $k\ne0$. Pure leakage gives $c_1m_3+c_3m_1=0$. Together with invertibility this gives $c_1m_3=-c_3m_1\ne0$; the pair-product equation then makes $x$ dense and $c_2\ne0$. Consequently only types with **both** groups connected and local row support sizes (3,1,2) can herald. The line of $x$ is fixed by $M$, since $x_i\propto 1/c_i$; the exceptional line is $l$. The unbalanced coloring in the two connected groups fixes the unordered global split. The two signs are both covered. For shape (1,2,3) group the singleton and the pair together opposite the connected triple. For (1,1,1,3) group the three singletons together. The connected triple has a 2:1 coloring and the complementary group has the opposite majority. In each case the complementary group is disconnected, so no herald can be accepted.

### Summing over heralds

Let the common detectors have rows $(a_i x,b_i y)$ and the exceptional detectors have rows $(s_i d,t_i e)$ on the two groups. Only detectors occurring in an accepted triple need be included. The groups of detectors are disjoint by their different row lines. Scale the four fixed vectors separately so that each coefficient sequence $a,b,s,t$ has unit Euclidean norm. The local vectors $x,d$ are then physical detector-row combinations with unit coefficient vectors on disjoint sets (sum the appropriate rows weighted by the conjugate coefficients). Together with the local signal rows they form a contraction. This also holds for $y,e$. No inverse of a detector Gram matrix is required.

In the first group, detecting once in $d=k l$ leaves the signal monomial $k\,x_{\rm leaf1}x_{\rm leaf2}$ in physical rail coordinates. Two distinct rows proportional to $x$ give the minority rail with coefficient $2h$ before their multipliers. These statements follow directly from the complementary coefficient formulas. For an accepted triple $i,j,f$, the two surviving branch amplitudes thus have magnitudes $2|h_L k_R a_i a_j t_f|$ and $2|h_R k_L b_i b_j s_f|$, which are equal. Multiplying them gives
$$
 P_{\rm acc}\le 8|h_L k_L h_R k_R|
   \sum_{\{i,j\}} |a_i b_i a_j b_j|\sum_f|s_f t_f|
 \le 2|h_Lk_L h_Rk_R|.                                            \tag{2}
$$
The pair sum is only over compatible ordinary pairs. The nonzero ratios $b_i/a_i$ are opposites at the two ends, so the graph of allowed pairs is bipartite. For weights $w_i=|a_i b_i|$, its edge sum is at most $(\sum_i w_i)^2/4\le1/4$; the other sum is at most one. This counts all accepted sign variants together.

### Sharp local contraction bound

We prove $|hk|\le1/\sqrt{108}$ in either group. Write $R,S,N$ for the minority, singleton-leaf and other-leaf signal rows, respectively. Directly from $AM^T=I$, with $\Delta=c_1m_3-c_3m_1$,
$$
 R=(m_3,0,-m_1)/\Delta,\qquad N=(-c_3,0,c_1)/\Delta,
 \qquad S=(0,1/L,0)-(c_2/L)R.
$$
Choose input phases to make $R_1=r_1,R_3=r_3$ positive. All ratios below transform consistently under such rephasing (the local global phase of the three input photons is immaterial). On columns 1,3 the ratios of $S,x$ to $R$ agree across the two columns, and those of $N,d$ to $R$ have opposite signs. This follows from $c_1m_3=-c_3m_1$, $d=k l$ and $x_i\propto1/c_i$. Column 2 vanishes on $R,N,d$.

In the five-row contraction $(R,S,N,x,d)$ the outer columns are therefore $r_1 v,r_3 Jv$, where $J$ flips the signs of rows $N,d$ and fixes the middle column. Swapping outer columns and applying $J$ gives another contraction. Averaging the two **row Grams** proves that the matrix with balanced outer lengths $r=\sqrt{(r_1^2+r_3^2)/2}$ is also a contraction. The original amplitude magnitudes satisfy
$$
 |h|=|x_2(R_1 x_3+R_3 x_1)|,\qquad |k|=|S_2(N_1 d_3+N_3 d_1)|.
$$
The first is the one-minority amplitude for two equal detector forms divided by two; the second follows since photon 2 goes solely to the singleton signal rail when $d_2=0$. Under balancing the product of these expressions scales by $r^4/(r_1r_3)^2\ge1$.

In the balanced matrix change the two outer input columns to their normalized sum and difference. The antisymmetric column has entries $m,d_0$ in rows $N,d$; hence $|m d_0|\le1/2$. On the symmetric and middle columns the remaining part is
$$
 \begin{pmatrix}a&0\\v&s\\b&u\end{pmatrix},\qquad vu=-sb/2.
$$
Indeed two $x$ detections have zero singleton-rail amplitude, giving $S_1x_2x_3+S_2x_1x_3+S_3x_1x_2=0$, a relation preserved by balancing. The balanced product is $|md_0|\,|s u a b|$.

Set $X=|s|^2,Y=|u|^2,Z=1-X-Y\ge0$. Here $Y>0$. When $Z>0$, positivity of the two-column Gram deficit and $vu=-sb/2$ give
$$
 |a|^2+K|b|^2\le1,\qquad K=1+X/(4Y)+(2Y-X)^2/(4YZ)
        =(X+4Y-9XY)/(4YZ).
$$
Thus $|s u a b|^2\le XY/(4K)\le1/27$, the last step following from the exact polynomial identity
$$
 X+4Y-9XY-27XY^2 Z
 =(3Y-1)^2[1+(3Y-1)Z]+27Y^2Z^2\ge0.
$$
At $Z=0$ the columns must be orthogonal; since $b\ne0$ this gives $X=2Y, Y=1/3$, and the first column norm gives $|a|^2+3|b|^2/2\le1$. The same bound follows. Combining with (2) gives **$P_{\rm acc}\le1/54$**.

The exact isometry in codex_verify.py attains the bound. In the script's row convention the balanced columns have $a=m=d_0=1/\sqrt2,\ v=1/\sqrt6,\ b=1/\sqrt3,\ s=\sqrt{2/3},\ u=-1/\sqrt3$. Mix the two groups' ordinary rows by a balanced sum and difference, and likewise for their exceptional rows. Two further detector modes are empty. The direct exact Fock calculation checks all 56 signal patterns against all 56 detector patterns, the isometry, and the two successful probabilities $1/108+1/108=1/54$.

## II. A two-input group and a connected four-input group, balanced coloring

Take a connected two-rail group or two grouped singleton rails, split 1:1 by the accepted variant. The four-rail group is connected and split 2:2. Write $x,y$ for the two small detector columns and $z_i$ for the four large columns on an accepted triple. Both branches contain one small signal photon. Across the grouping, their target tensor has rank two. In particular $x,y$ are independent: the small signal factors all lie in the image of the selected small rows under the invertible small signal matrix times the two-column swap. The two small target factors are independent even after the signal coordinate change. The two large signal targets in local $\zeta$ coordinates are quadratics $Q,Q'$, each a product of two distinct rail forms with disjoint nonempty supports. Comparing mixed coefficients with one small detector column gives both quadratics independently. Pure leakage gives
$$
 T(x,y,z_i)=0,\qquad T(z_i,z_j,z_k)=0\quad(i,j,k\text{ distinct}). \tag{3}
$$

Here is a useful obstruction for a connected balanced four-block. If for both large quadratics $Q_{ih}=t Q_{jh}$ for all $h\notin\{i,j\}$, $t\ne0$, an invertible connected block is impossible. To see this for one quadratic, inspect the two disjoint row supports. If the two indices belong to different rows, all entries of those rows outside $i,j$ must vanish. Then only columns $i,j$ can carry edges between the two colors, too few to connect four rails. If both indices belong to one row, evaluating at a nonzero entry of the opposite row gives that same ratio between their entries. If only one belongs to either row the relation fails. The remaining case is that both indices miss both rows. Applying this to both colors gives proportional columns of $M$ unless the graph was already disconnected.

In particular, two large detector columns cannot be parallel: mixed permanents with either of them and any other large input would give precisely this ratio in the complementary signal coefficients, for both quadratics. Their span cannot be a plane $H$ either. For four distinct column lines in a plane the four complementary products of three columns span $\mathrm{Sym}^3 H$ (in binary-form coordinates evaluate each product at the root of its omitted factor). Equation (3) implies that $v_1v_2v_3$ vanishes identically on $H$; the plane must be coordinate. Its omitted row can then draw only from the small group. Since exactly one small photon is detected, its small signal factor is fixed, violating rank two. Thus the four columns span three dimensions, and (3) forces $\mu(x,y)=0$. The small columns are independent and have exactly the same two-coordinate support, with zero two-row permanent as in §I.

### Classification on the four inputs

Write $r$ for the large row of the detector that misses the small group. Write $w_1,w_2$ for the other two large detector rows. For each of $Q,Q'$ there is an independent choice $w\in\operatorname{span}(w_1,w_2)$ for which
$$
 Q_{ij}=r_k w_l+r_l w_k,\qquad\{i,j,k,l\}=\{1,2,3,4\}.              \tag{4}
$$
Indeed the two small factors supplied by the two nonzero rows are independent, so matching the rank-two mixed tensor gives the equality after an invertible change of basis and nonzero scalings.

The row $r$ is dense. If only entry $i$ is missing, the restriction of $Q$ to the other three indices has a triangle of nonzero coefficients unless $w_i=0$. Disjoint rail supports forbid a triangle, so both independent $w$'s vanish there, giving a zero input column. If exactly two entries $i,j$ are nonzero then (4) gives precisely the forbidden two-column ratio $Q_{ih}/Q_{jh}=r_j/r_i$ (in cross-multiplied form). If only one is nonzero, the three columns outside it are distinct lines in the plane supported on the other two detector coordinates; (3) makes them pairwise orthogonal for the nondegenerate symmetric off-diagonal form on that plane. This is impossible. Rank three rules out an entirely zero row.

Divide the detector columns by $r_i$ and multiply the signal $M$ columns by $r_i$. The complementary coefficient equation changes by one overall scalar, which can be absorbed into $w$. In these coordinates $r=(1,1,1,1)$. By (4), the sums of the two coefficients on each of the three perfect matchings of four indices are equal. Thus both rail supports of each quadratic together cover all four indices: a single occupied edge or two adjacent occupied edges give incompatible matching sums. In a 1+3 partition, with a singleton first, (4) forces $w\parallel p=(-1,1,1,1)$. Its rail rows are multiples of the singleton indicator and the other three's indicator. In a 2+2 partition, say $12|34$, the two missing edges force $w=(u,-u,v,-v)$. The cross-coefficient matrix has determinant $\pm4uv$, hence $w$ is a difference $q=e_i-e_j$ on one of the two pairs. The corresponding rail forms have rows proportional to $q$ and to the indicator of the complementary pair.

There are just ten lines on this list. Choose two for the two colors. Two 1+3 choices have row spaces containing the all-ones vector. For two 2+2 choices with distinct pair partitions, each gives two coordinate identifications, one with a plus sign and one with a minus sign. The two matchings form a four-cycle of sign product $+1$, so the row spaces share a nonzero sign vector. With identical partitions, the large graph is disconnected or the rows dependent. With one line of each kind, if $q$ involves the exceptional index of $p$, there is again a common vector, constant on the three-index support and opposite on the exceptional index. Invertibility and connectivity therefore leave just one case up to permutation,
$$
 p=(-1,1,1,1),\qquad q=(0,1,-1,0),\qquad
 M_0=\begin{pmatrix}1&0&0&0\\0&1&1&1\\0&1&-1&0\\1&0&0&1\end{pmatrix}.
$$
For completeness, on the triples (123,124,134,234) the squarefree pure leakage vectors obtained by polarizing the three factors $1,p,p$, $1,p,q$, $1,q,q$ are respectively $(-2,-2,-2,6),0,(-2,0,0,-2)$. The first and last are independent. For the actual independent rows $w_1,w_2\in\operatorname{span}(p,q)$, (3) therefore forces one to lie on the $p$-line and one on the $q$-line. Each occurs with a distinct small signal rail: this follows by comparing coefficients of the independent large quadratics. The active small detector rows have both entries nonzero. Since each is sent to a different small coordinate rail by $A_s\sigma_x$, the two columns of $(A_s\sigma_x)^{-1}$ are dense. Thus the small block of $M$ is dense. In particular **the balanced (1,1,4) cases vanish**.

### Bound for the surviving (2,4) types

The direction of $r$ before normalization is fixed by $M$: the three entries of the degree-three rail row times $r_i$ must be equal, and the entries of the indicator row on (1,4) times $r_i$ must be equal. Those equations determine all ratios. The sign-difference pair is the unique degree-two row supported entirely inside the three-index support. This description is intrinsic to the two color classes and is unchanged by exchanging branch labels. Every accepted triple uses disjoint row groups $Z,P,Q$ with large local directions $r,p\odot r,q\odot r$, respectively. Only the first misses the small block. As in §I, normalize the within-group coefficient sequences $z_i,p_j,q_k$ in Euclidean norm. Their respective physically compressed local detector rows are $e r, f(p\odot r),g(q\odot r)$, with $e,f,g>0$. Phases may be kept in the sequences. Write the physical four-block as
$$
 M=\operatorname{diag}(a^{-1},b^{-1},c^{-1},d^{-1})M_0
      \operatorname{diag}(r_j^{-1}).
$$
The two-detector signal coefficients for the pairs $Z,P$ and $Z,Q$ have magnitudes $2ef|ab\prod r_j|$ and $eg|cd\prod r_j|$, respectively. To check, substitute the two rows in (4). The raw coefficients on the complementary pairs are exactly twice the $1+3$ quadratic and, up to sign, once the $2+2$ quadratic. Denote the product of the magnitudes by $H$.

In the following inequalities $a,b,c,d$ stand for their absolute values. Removing the factors $r_j$ from the columns of the stacked signal and compressed detector matrix gives squared column norms
$$
 G_1=a^2+E,\quad G_4=a^2+d^2+E,\quad
 G_2=G_3=(a^2+b^2+c^2+d^2)/4+E+g^2,\qquad E=e^2+f^2.
$$
Here the signal matrix before column factors is $\operatorname{diag}(a,b,c,d)M_0^{-T}$, with the phases restored if needed. The three detector combinations are orthonormal in physical detector space, so $|r_j|^2G_j\le1$. AM–GM gives
$$
 G_1G_4\ge4ad E\ge8ad ef,\qquad G_2^2\ge4bc\sqrt E\,g\ge4bc eg.
$$
For the second inequality apply AM–GM to $b^2/4,c^2/4,E,g^2$. Thus $H=2e^2fg\,abcd\prod|r_j|^2\le1/16$.

Let $X_s=A_s\sigma_x B_s^T$. For a successful triple $i\in Z,j\in P,k\in Q$ the two small column factors $X_s[:,j],X_s[:,k]$ point along opposite rail axes. Taking the product of the two equal branch magnitudes gives the exact probability
$$
 2H |z_i|^2 |p_j q_k|\,|\det X_s[:,\{j,k\}]|.
$$
Summing, applying Cauchy–Schwarz in $j,k$ and Cauchy–Binet as in Theorem 6 of THEORY.md yields
$$
 P_{\rm acc}\le2H\sqrt{\det X_sX_s^\dagger}\le2(1/16)(1/4)=1/32 .
$$
Indeed $\det X_sX_s^\dagger=\det(A_s^\dagger A_s)\det(I-A_s^\dagger A_s)\le1/16$. This bound includes all sign and rail variants. It applies even if only one of the two pairings of small axes with large quadratics occurs. Attainment of this bound in shape (2,4) is not established.

## III. Two singleton rails on the same side of the target

This is the remaining coloring of (1,1,4). The large block has three majority leaf rows with disjoint supports, and one minority row $c$. Each branch detects either both singleton photons or neither. Let $l_i$ be the coefficient for all three majority leaves on the complementary three inputs of the four-block. Its support has size one or two (three disjoint nonempty subsets of four columns). With $x,y,z_i$ as in §II, coefficient matching gives
$$
 T(x,z_i,z_j)=T(y,z_i,z_j)=0\ (i\ne j),\quad
 T(x,y,z_i)\propto l_i,\quad
 T(z_i,z_j,z_k)\propto c_h\quad (h\text{ omitted}),
$$
with nonzero proportionality constants independent of the large indices.

First $x,y$ are proportional. Otherwise all $\mu(z_i,z_j)$ belong to a common line $L_0$ (or are zero). If three $z_i$ are a basis, express the fourth in that basis. For each basis vector $z_i$, $\mu(z_i,z_i)\notin L_0$: otherwise $\mu(z_i,\cdot)$ would have rank at most one on a basis, whereas it has rank at least two for every nonzero vector. Therefore $\mu(z_i,z_4)\in L_0$ forces each expansion coefficient zero, impossible. If the span has dimension one, $l$ would be identically zero or dense, also impossible. In dimension two, unless three columns share one line and the fourth is independent, pair products of distinct inputs span the symmetric square of the plane $H$ (three distinct directions or two each of two directions suffice). Then $T(u,H,H)=0$ for all $u\in\operatorname{span}(x,y)$. None of those $u$ can be dense since its form would be nondegenerate. The two-dimensional span is contained in a coordinate plane (a linear space cannot be covered by finitely many proper subspaces). Taking its two coordinate basis vectors shows $H$ must be that same coordinate plane: e.g. $v_2v_3=v_1v_3=0$ identically on $H$ gives $v_3=0$. All six columns would miss one detector. In the remaining 3+1 case write the repeated direction $v$ and fourth $w$. The three repeated indices must have zero $l_i$, so the leaves are three private singletons, and the minority entry on the fourth input is nonzero by invertibility. Thus $T(v,v,v)\ne0$, making $v$ dense. Now $\mu(v,v),\mu(v,w)$ are independent, contradicting the common line.

Write $x,y\parallel u$. Support one for $u$ gives $l=0$. For support two take $u_3=0$. The support of $l$ consists precisely of $i$ with $z_{i3}\ne0$. Every other column is proportional to $v=(u_1,-u_2,0)$, by leakage against a column with nonzero third coordinate. If $l$ has support one, the same three-private-leaf argument requires $T(v,v,v)\ne0$, impossible. If its support is $i,j$, the repeated leaf row has entries $m_i,m_j\ne0$; the other two leaves are private. Then $l_j/l_i=m_i/m_j$, while pure matching gives
$$
 c_i/c_j=T(v,v,z_j)/T(v,v,z_i)=z_{j3}/z_{i3}=l_j/l_i .
$$
This makes the four-block determinant zero. Thus $u$ is dense.

For dense $u$, the four nonzero large columns are pairwise orthogonal for the nondegenerate symmetric form $T(u,\cdot,\cdot)$. They cannot span dimension three, as a fourth column perpendicular to a basis would vanish. They cannot span a line by the earlier $l$-support argument. A two-plane cannot be totally isotropic, hence the only possibility is again 3+1. The three repeated columns are dense multiples of $v$, the leaves each have a private input, and the remaining input has nonzero minority entry. Both $T(u,v,v)$ and $T(u,u,v)$ vanish. The three nonzero ratios $u_i/v_i$ therefore have zero first and second elementary symmetric functions. They are the three distinct cube roots of the same nonzero number. The last column $w$ belongs to $\operatorname{span}(u,v)$, since $T(u,v,\cdot)$ is a nonzero functional annihilating $u,v,w$.

It follows that the **entire** selected detector matrix has rank two, with every pair of detector rows independent. The five private inputs (the two small inputs and the three leaf inputs) have signal columns along distinct rails by $AM^T=I$. Their five global detector columns are nonzero and mutually Hermitian orthogonal by the isometry, so the full six-row detector matrix has left nullity at most one. An accepted triple supplies a left relation supported on exactly its three detectors. Hence at most one triple can be accepted for this isometry.

For this triple one can use a single complementary coefficient for each branch. Select the three private leaf inputs as the detected photons for the minority-plus-two-singletons branch; select the two small inputs and the fourth large input for the three-leaf branch. In each case multiplying the permanent by the three complementary diagonal signal entries gives $|\lambda|$. This follows directly by comparing the complementary coefficient: its $M$-coefficient is the product of the corresponding reciprocal signal entries (the minority reciprocal is on the fourth input). Each detected group consists of three mutually orthogonal global detector columns, by the isometry and block diagonality. Its selected permanent is bounded by the product of their norms by taking the Fock overlap of three normalized orthogonal input columns with a normalized collision-free output. For the three private leaf columns the normalized selected submatrix is moreover a rank-one contraction. Writing it as $ab^T$ gives $|\operatorname{per}|=6|\prod a_i b_i|\le6/27=2/9$ by AM–GM and $\|a\|\|b\|\le1$. Multiplication of the two branch bounds now yields
$$
 P_{\rm acc}=2|\lambda|^2\le 2(2/9)\prod_{j=1}^6\|A_j\|\|B_j\|\le1/144 .
$$
Here the equality on the left is for a nonempty accepted set; the empty case is immediate. Thus **all (1,1,4) types are covered**. The connected large blocks whose three majority leaves are not all private are excluded altogether.

## IV. Four private inputs of opposite colors

In a split with two degree-one rows of each color, call their four distinct private inputs $X_1,X_2,Y_1,Y_2$, and call the last two inputs $Z_1,Z_2$. Distinctness also follows from invertibility. The two remaining, or central, rows of $M$ have an invertible submatrix on the $Z$ inputs. Each central row can meet only the opposite pair of private inputs, by admissibility. The proof below applies to the still-open shapes (6) and (1,5) having this configuration. Their component coloring as an unordered partition is unique: a connected component fixes its two colors up to exchange, and a lone singleton in (1,5) must complete the 3:3 split.

Use the same letters for the selected three-detector columns. No accepted coefficient can involve a detected $X_i$ and a detected $Y_j$ together; each signal branch requires its entire private pair. Moreover the two functionals $\mu(X_1,X_2)$ and $\mu(Y_1,Y_2)$ have independent restrictions to $H_Z=\operatorname{span}(Z_1,Z_2)$. Their values are the two central $M$-rows on $Z$, with the two columns swapped and nonzero row multipliers coming from the private signal coefficients. Thus $H_Z$ has dimension two, and every $\mu(X_i,Y_j)$ lies in its one-dimensional annihilator.

Both private pairs must have rank one. If both spans were planes, neither could contain a dense vector: multiplication by a dense vector via $\mu$ is invertible on the other plane. Thus both would be coordinate planes. Two different coordinate planes have mixed products spanning at least two dimensions. For equal coordinate planes both same-pair functionals would lie on the same line, violating independence on $H_Z$. If just one span is a plane, let the opposite pair be multiples of $v$. Again $v$ cannot be dense; it cannot have support one, since $\mu(v,v)\ne0$. If it has support two, vanishing of $T(v,v,X_i)$ for the opposite plane forces that plane onto those same two coordinates. This gives the same contradiction.

Write $X_i=f_i u,\ Y_j=g_j v$. From $T(u,u,v)=T(u,v,v)=0$ and the independent same-pair functionals, both $u,v$ are dense (a two-coordinate $u$ forces $v$ onto the same two coordinates). Their coordinate ratios are the three distinct cube roots of a common nonzero number as in §III. The nonzero functional $T(u,v,\cdot)$ annihilates $H_Z$ and $u,v$. Hence $Z_k=f_k u+g_k v$. Extend $f$ by zero on $Y$ and $g$ by zero on $X$.

All cubic coefficients on triples in $X\cup Z$ containing at least one $X$ are $6(\prod_i u_i)$ times the product of the three selected entries of $f$. In this four-element set every triple contains at least one $X$. Matching the four complementary coefficients gives the corresponding central $M$-row $D$, up to an overall nonzero scalar:
$$
 D_j\ \propto\ \prod_{k\in (X\cup Z)\setminus\{j\}} f_k .
$$
There is an identical assertion for the other central row $C$ on $Y\cup Z$. Since $f_{X_1},f_{X_2}\ne0$ and at least one $f_Z\ne0$, the support of $D$ on its four inputs is either all four, or a single $Z$ entry. The same alternatives hold for $C$. If a central row misses its whole private pair then the two private rails are both singleton components. This is impossible for the two residual shapes considered here. Hence **all four entries in both rows are forced**, and the only possible supports have two central columns each joining both centers, plus four private columns each attached to the opposite center. Of the thirteen candidate types this excludes eleven, including type 7, the first screen priority left by §§I–III. The two surviving fixed-split types are 303 and 333.

For these two types the two directions $f,g$ in the six-input space are fixed over all successful triples by the reciprocals of their respective central entries. On the union $G$ of all participating detector rows,
$$
 B[G,:]=u f^T+v g^T .
$$
Here $u,v$ now denote vectors indexed by $G$: the coefficients at each detector are fixed uniquely by the private columns. Normalize them to unit norm by rescaling $f,g$. The cube-root ratio property still holds on each accepted triple. Set $w_i=|u_i v_i|$, $\sum w_i\le1$, and $\delta=\|u\wedge v\|>0$. For any pair $i,j$ occurring together in a successful triple,
$$
 |u_i v_j-u_j v_i|^2=3w_iw_j .
$$
Consequently, counting each triple at its three pairs and using Cauchy–Binet,
$$
 \sum_{t\ {\rm accepted}}\prod_{i\in t}w_i
 \le \tfrac13\sum_{\text{used pairs}}w_iw_j\sum_k w_k
 \le \delta^2/9 .                                                     \tag{5}
$$

Let $s_j$ be the private photon-to-rail signal entry for each of the four private columns; write $A_0$ for the two central signal rows on $Z$, with rows ordered to match $D,C$. These rows vanish on private columns, and $A_0 M_{\rm central,Z}^T=I$. In the branch detected on $X_1,X_2,Z_k$, the matching equation is $6(\prod_{i\in t}u_i)f_{X_1} f_{X_2}f_{Z_k}=\pm\lambda D_{Z_{3-k}}/(s_{Y_1}s_{Y_2})$, with the same sign for both $k$. Multiply the two equations by the matching entries of the first row of $A_0$ and add. This recovers the branch amplitude using the factor $A_0[1,:]\,(f_{Z_2},f_{Z_1})^T$. Analogously the other branch uses the second row and the swapped $g_Z$. The cross entries vanish because the swapped vectors are proportional to $D_Z,C_Z$, respectively. The product of these two factors in absolute value is therefore $|\det A_0|\,|\det[f_Z;g_Z]|$. We have the exact per-triple identity
$$
 2|\lambda|^2=72\left(\prod_{i\in t}w_i\right)
   \left|\prod_{\rm private}s_j\right|
   |f_{X_1}f_{X_2}g_{Y_1}g_{Y_2}|\,|\det A_0|\,|\det[f_Z;g_Z]| .
$$
For each private pair, its two full detector columns are orthogonal because the corresponding signal columns are single-rail and mutually orthogonal. Their restrictions to $G$ are $f_{X_j}u$. Applying Bessel to $u$ (zero-extended off $G$) and the two normalized full columns gives
$\sum_{j=1,2}|f_{X_j}|^2/\|B_{X_j}\|^2\le1$. Hence
$|s_{X_1}s_{X_2} f_{X_1}f_{X_2}|\le1/8$, using $|s_j|\|B_j\|\le1/2$ for each input. The same bound holds on $Y$. Finally $\delta\,|\det[f_Z;g_Z]|=\sqrt{\det(B[G,Z]^\dagger B[G,Z])}$. This Gram matrix is at most $I-A_0^\dagger A_0$, by contraction on the two central columns. Multiplying its determinant square root by $|\det A_0|$ gives at most $1/4$. Summing the identity using (5) gives
$$
 P_{\rm acc}\le\frac{72}{8^2\cdot4}\frac{\delta}{9}\le\frac1{32}.
$$
The selection rule and the bound allow rank deficiency of the full detector matrix.

## V. A rank obstruction on the 137 types left by §§I–IV

For any accepted herald let $U$ be its three detector rows on the six inputs. Let $m_{ijk}$ be the coefficient of the GHZ signal polynomial on the complementary three inputs, omitting the common herald amplitude. On a cut $S|S^c$ of size $3+3$, form a three-by-three matrix with row $i\in S$, column the pair $jk\subset S^c$, and entry $m_{ijk}$. Up to a nonzero scalar its factorization is
$$
  U_{:,S}^{T}\,[\mu(U_{:j},U_{:k})]_{jk\subset S^c}.
$$
A nonzero determinant therefore forces the **three specific columns** indexed by $S$ to be independent. Cuts need not be rail components.

Here is a finite exact check over all nonzero complex edge weights. In the row–input incidence bipartite graph, scale rows and columns to set the entries along a spanning forest to one. Independent vertex scalings can always do this by walking outwards from a root. There is at most one unused edge in the 137 supports, verified by the forest construction. Denote its nonzero entry by $\eta$. Row scalings alter the two branch coefficients by two nonzero scalars, whose relative weight is denoted $\rho\ne0$. Column scaling of $M$ by $c_j$ is accompanied by scaling the detector column by $1/c_j$. Complementary triples then acquire the same factors up to the single common product of the six scalings. These invertible changes suffice for the rank test; a representative after scaling need not be an isometry.

The script codex_rank_filter.py enumerates every admissible split, computes the target coefficients and all needed cut determinants as integer polynomials in $(\eta,\rho)$, and computes $\det M$ independently by its signed permutation sum. For 134 types, one chosen minor is a nonzero scalar times a monomial, possibly times a power of a factor excluded by $\det M\ne0$. For example, on types 307, 332 and 342 the respective minors are $-\eta\rho^3$, $\eta\rho^3$ and $(1-\eta)\rho$. The cut for 307 is $\{0,2,3\}$ in the stored input ordering. For each of 360, 361 and 372 one minor forces $\rho=-1$ if it vanishes. After this substitution a second minor is a nonzero multiple of $1-\eta$ times a unit monomial. In all three cases $\eta=1$ would make $M$ singular. Thus **every accepted triple in every residual type has rank three**. This is a necessary condition; it supplies no bound on the total probability.

## VI. A sparse bilinear form excludes the connected orbits of 307 and 59

Let $z_0,\ldots,z_5$ be the selected detector columns after the gauge in §V. Write $T_{ijk}=T(z_i,z_j,z_k)$ and suppress the common nonzero herald amplitude. The following are all nonzero-polynomial entries of the two complementary coefficient tables. Unlisted triples vanish, and $1+\rho$ and $1+\eta\rho$ may vanish at particular parameter values.

| Indices | Type 307 | Type 59 |
|---|---|---|
| 012, 013 | $1$ | $\rho$ |
| 023 | $1+\eta\rho$ | $1+\rho$ |
| 123 | $1+\rho$ | $1$ |
| 025, 034, 045 | $\eta\rho$ | $1$ |
| 125, 134, 145 | $\rho$ | $1$ |

Here $\rho\ne0$ and on 307 also $\eta\ne0,1$. The tables follow by expanding the two rail products, as independently computed in codex_rank_filter.py. On 307 put $w=z_0-\eta z_1$. On 59 put $w=z_0-z_1$. For distinct $i,j\in\{2,3,4,5\}$ the form $F=T(w,\cdot,\cdot)$ has zero $F(z_i,z_j)$ except on the pair 23, where its value is $1-\eta$ or $\rho$ respectively. The planes $H=\operatorname{span}(z_2,z_3)$ and $K=\operatorname{span}(z_4,z_5)$ both have dimension two. Indeed $T_{024}=T_{035}=0$ while $T_{025},T_{034}\ne0$.

The two planes are perpendicular for $F$, so $F$ is degenerate in three dimensions. Since $w\ne0$, its matrix has rank two: its determinant is $2w_1w_2w_3$ (here the subscripts are detector coordinates), and any nonzero coordinate yields a nonzero two-by-two minor. In the quotient by the radical line both planes have nonzero images. Orthogonality in the nondegenerate two-dimensional quotient makes those images lines. The image of $H$ is nonisotropic since $F(z_2,z_3)\ne0$, and its orthogonal line is likewise nonisotropic. Since $F(z_4,z_5)=0$, one of those two columns lies in the radical. The table is invariant under simultaneously exchanging 2 with 3 and 4 with 5. Take $n=z_4$ spanning the radical.

The vector $w$ is sparse. When $w$ has one nonzero coordinate its radical vector has the same support. When it has two, the radical is represented, up to permutation, by $(w_1,-w_2,0)$. Hence $n$ is sparse as well, and the rank-two form $T(n,\cdot,\cdot)$ has radical spanned by $w$, by symmetry. For this latter form $z_0$ is isotropic: $T(n,w,z_0)=0$ and $T_{014}=0$. Since $T_{034}\ne0$, $z_0,z_3$ span its nondegenerate quotient. The column $z_2$ is perpendicular to both, by $T_{024}=T_{234}=0$, so $z_2\parallel w$. If $w$ has one nonzero coordinate this already contradicts $F(z_2,z_3)\ne0$. Otherwise $w,n$ span a coordinate plane. The plane $H$ contains $w$ and also $n$ because its image modulo the radical of $F$ is one-dimensional. Thus $w,z_2,z_3$ all belong to that coordinate plane, again contradicting $F(z_2,z_3)\ne0$.

The proof uses only the two branch colors and the incidence graph. In a connected support the unordered pair of color classes is unique. Enumerating all rail permutations and sorting the input columns gives exactly the catalog orbits $\{307,308,330,332\}$ and $\{59,62,212,236\}$. The contradiction therefore excludes eight types even with arbitrary nonzero relative branch coefficient. It does not require an isometry.

## Coverage and numerical priorities

Type numbers are zero-based entries in railtypes.json, classified relative to the reference GHZ variant as in THEORY.md. The checks test all admissible physical branch choices within each type and the probability bounds include the sum over all accepted heralds. The following counts cover the 326 types open at the start of this round. A type in the zero column has no successful herald on its stated support. A positive bound does not assert that every listed type attains it.

| Shape | Previously open | Proved zero | Further types with upper bound | Open |
|---|---:|---:|---|---:|
| (3,3) | 24 | 19 | 5 at most 1/54 | 0 |
| (1,2,3) | 45 | 45 | 0 | 0 |
| (1,1,1,3) | 8 | 8 | 0 | 0 |
| (2,4) | 69 | 63 | 6 at most 1/32 | 0 |
| (1,1,4) | 30 | 29 | 1 at most 1/144 | 0 |
| (6) | 92 | 10 | 2 at most 1/32 | 80 |
| (1,5) | 58 | 9 | 0 | 49 |
| **Total** | **326** | **183** | **14** | **129** |

For (3,3) the five permitted support IDs are 320, 322, 347, 364 and 366. For (2,4) the six are 318, 319, 324, 344, 363 and 369. For (1,1,4) the one is 5. Section IV gives the bound on 303 and 333 and excludes 0, 2, 4, 6, 7, 12, 44, 130, 257, 286 and 293. Section VI excludes eight additional connected types. The fraction 244/373, including the earlier 47, counts types and assigns no measure to sets of interferometers.

The queue2.sh support screen (logs/type_screen.jsonl) has exactly one record per catalog ID. Rank the best recorded admissible split of each type in three tiers. First take infidelity at most $10^{-10}$ and normalized determinant above $10^{-3}$, in descending determinant order. Next take the remaining cases above that determinant cutoff, in increasing infidelity order. Finally sort the rest by descending determinant. The original tier counts are 32, 33 and 261. After proven types are removed they are 7, 12 and 110.

| Residual priority | Type | Screen infidelity | Normalized determinant |
|---:|---:|---:|---:|
| 1 | 342 | 1.96e-12 | 0.0522 |
| 2 | 305 | 3.66e-15 | 0.0508 |
| 3 | 278 | 5.46e-12 | 0.0506 |
| 4 | 306 | 1.01e-12 | 0.0504 |
| 5 | 58 | 1.52e-14 | 0.0501 |
| 6 | 304 | 6.71e-11 | 0.0500 |

Among all 326 types, 105 ranked first and 7 second. After the component arguments the first remaining priority was 7, and after §IV it was 307. Small screen infidelity and a finite determinant allow support entries to approach zero and do not impose the full isometry. None of these numbers is a success probability. The earlier full-isometry search (150 starts, 40 completed) reported a maximum consistent with 1/32. This round used its records and the completed support screen. The 1/54 attainment check uses exact rational arithmetic throughout.

### Reproduction and remaining gap

From the target folder, run the two commands below. The first prints the full priority ordering, verifies the shape census, checks the local polynomial identity and the ten four-block lines, and evaluates the representative's complete signal–detector amplitudes. The second prints the cuts and integer polynomial coefficients that certify rank three for each remaining type and split. Neither script writes files in this invocation.

```sh
python3" -B codex_verify.py --rank
python3" -B codex_rank_filter.py --all
```

The queue input SHA-256 is `a1b6425e18c9c61c9141aedbf90cc8128e737916efd39c40bba1fbdadca4b633` and the support catalog SHA-256 is `0f911fad5b4ee1ef83806f6ef25c11a2a8819594c1bd7e1db2d28f518c1c7b34`. The scripts verify the finite computations. The analytic arguments in §§I–IV and VI are written proofs and have not been formalized in Lean. The requested Astra review failed to initialize its local app server under the sandbox. A separate reviewing agent examined the leakage and contraction arguments, including the four-private-input extension and the sparse-form contradiction for 307.

**Remaining gap.** The next screen priority is 342. In the gauge of §V, take $C=[z_0,z_3,z_5]$ and $D=[z_1,z_2,z_4]$. On rows $(0,3,5)$ and pairs $(12,14,24)$ the mixed coefficient matrix is
$$
 K=\begin{pmatrix}\rho&1+\eta\rho&1+\rho\\
                   \rho&\eta\rho&\rho\\1&0&0\end{pmatrix}.
$$
Its determinant is $\rho(1-\eta)$. Absorb the common nonzero herald amplitude into the detector rows for this algebraic calculation. Then $\operatorname{per} C=0$, $\operatorname{per}D=1$, and the three mixed columns $[\mu(z_1,z_2),\mu(z_1,z_4),\mu(z_2,z_4)]$ equal $C^{-T}K$. An invertible $C$ with zero permanent still admits many detector directions. The next step is to combine the reverse mixed equations with this formula and the common isometry across heralds. The current argument bounds neither the sum of their success probabilities on the remaining 129 types nor the global optimum.
