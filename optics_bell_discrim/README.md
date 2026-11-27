# Partial bounds for unambiguous linear-optical Bell discrimination with one ancillary photon

Yi Yu (New York University)

## Abstract

We consider four equiprobable dual-rail Bell states measured by a static passive interferometer with one ancillary photon.  
The $1/2$ success ceiling holds if that photon reaches at most three output modes, even with additional vacuum inputs.  
In five modes the three-output argument gives the sharper bound $\bigl(1-(|\det A_D|-|\det B_D|)^2\bigr)/2$.  
A bound for arbitrary interferometers gives $P_{\rm succ}\le 2/3$, and gives $P_{\rm succ}\le1/2$ when the two signal rail pairs have sufficiently little output overlap.  
A real three-port variant reproduces the exact $17/36$ success of an earlier Fourier circuit and gives an all-pattern determinant weight of $7/6$.  
The $1/2$ bound for arbitrary five-mode interferometers remains open in the literature checked here.

## Problem and original source

Use five input modes, with dual rails $(1,2)$ and $(3,4)$. The four Bell states are

$$
|\Phi^\pm\rangle=\frac{a_1^\dagger a_3^\dagger\pm a_2^\dagger a_4^\dagger}{\sqrt2}|0\rangle,\qquad
|\Psi^\pm\rangle=\frac{a_1^\dagger a_4^\dagger\pm a_2^\dagger a_3^\dagger}{\sqrt2}|0\rangle .
$$

An independent photon in mode 5 multiplies each input creation polynomial by $a_5^\dagger$. A fixed passive network $U=(u_{ij})\in U(5)$ acts by $a_i^\dagger\mapsto\sum_j u_{ij}c_j^\dagger$. Ideal photon-number-resolving detection on every output yields an occupation $e=(e_1,\ldots,e_5)$ with $\sum_j e_j=3$, giving 35 patterns. Write $p(e\mid\beta)$ for the probability of $e$ given label $\beta$. A conclusive pattern has $p(e\mid\beta)>0$ for exactly one label and probability zero for the other three. All other patterns contribute zero to success. With uniform priors, $P_{\rm succ}(U)=\tfrac14\sum_{e\ {\rm conclusive}}p(e\mid\beta(e))$.

Does $P_{\rm succ}(U)\le 1/2$ for every $U\in U(5)$? The value $1/2$ is attainable by routing the photon in mode 5 to a separate detector and applying the usual two-beam-splitter analyzer to the signal modes. The model and the numerical benchmark are from Olivo and Grosshans, Section III.A and Table II, row $|1\rangle$ with $n=5,\ k=1$ [1]. In claims about additional vacuum modes below, $U\in U(m)$ for $m\ge5$, modes 6 through $m$ start in vacuum, and all $m$ outputs are counted.

## Prior work and reproduced results

- Braunstein and Mann gave the standard analyzer attaining $1/2$, and Calsamiglia and Lütkenhaus proved the $1/2$ optimum for equiprobable Bell states in a fixed passive array with arbitrarily many vacuum auxiliary modes [2,3]. The benchmark here reproduces the analyzer with the ancillary photon routed to its own port, the construction already identified in [1]. The analytic input to Result A is the theorem of Calsamiglia and Lütkenhaus.
- Olivo and Grosshans proved the $1/2$ upper bound with one ancillary photon for polarization-preserving interferometers [1, Section II.B, Eq. (4)]. Their Table II reports $1/2$ from numerical optimization over generic five-mode interferometers. Both analytic upper-bound columns there apply to polarization-preserving networks. Here the $1/2$ benchmark is reproduced by an explicit unitary. The reported numerical optimization is prior evidence.
- The occupation-amplitude expansion, exact-zero criterion, and completeness identities below restate the standard measurement model in matrix and POVM form. The determinant identity is an elementary consequence of the Bell basis. Olivo and Grosshans give the count-polynomial model [1]. Calsamiglia and Lütkenhaus give a measurement-vector representation for the vacuum case [3]. Yamazaki, Ikuta, and Yamamoto give a stabilizer-based discrimination formalism and obtain $403/512$ at 28 ancillary photons in their scheme family [4].
- Carollo and Palma gave a no-go result for perfect discrimination [5]. Grice and Ewert and van Loock constructed $3/4$-success analyzers with multiphoton ancillae [6,7]. Bayerbach et al. measured $57.9\pm1.4\%$ success with a two-photon ancilla in a scheme with ideal success $5/8$, and cited evidence about the one-photon case [8]. Bianchi, Marconi, and Bacco summarize the polarization-preserving bound and numerical evidence [9]. Kumar et al. use tree tensor networks to analyze specified analyzers [10].
- Bartolucci et al. previously used balanced signal beam splitters followed by a three-port Fourier mixer on one signal arm and the ancillary photon [11, Sec. VII.3, Fig. 15]. For standard Bell discrimination, their single-photon circuit gives $(2/9+2/3+1)/4=17/36$ from three conclusive labels, as follows from their explicit formula and weights. Their $7/12$ for Type-II fusion includes additional maximally entangled projections that can be corrected on unmeasured qubits. The real mixer below reproduces the $17/36$ average with different label-specific probabilities.

The literature checked for this note did not yield the precise support-dependent bounds A–B, the port-dependent bound C, or a resolution of the unrestricted $1/2$ question. No priority claim is made for the bounds.

## Matrix formulation

Let $a_j,b_j\in\mathbb C^2$ be column $j$ restricted to input rows $(1,2)$ and $(3,4)$, and let $t_j=u_{5j}$. The labels $(\Phi^+,\Phi^-,\Psi^+,\Psi^-)$ correspond to the real matrices $K=I_2,Z,X,J$, where

$$
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

For an occupation $e$ write $e!=\prod_j e_j!$ and use its equivalent three-port multiset as the argument of the permutation sum. Then

$$
N_e=\sum_{(p,q,h)} t_h a_p b_q^T,\qquad
M_e=N_e/\sqrt{e!},\qquad
f_{eK}=\langle e|U|K,1_5\rangle
      =\operatorname{tr}(K^T M_e)/\sqrt{2}.
$$

Here $U$ in a Fock-space matrix element denotes its induced action. The sum uses all six permutations with their multiplicities. The polynomial coefficient is $\operatorname{tr}(K^TN_e)/(\sqrt2\,e!)$ because each distinct assignment is counted $e!$ times, and a normalized occupation amplitude multiplies that coefficient by $\sqrt{e!}$. In particular $p(e\mid K)=|\operatorname{tr}(K^TN_e)|^2/(2e!)$. Formulas with $4e!$ in that denominator or a factor $1/2$ in $N_e$ are withdrawn.

The $K$'s are an orthogonal basis of squared norm two, so $e$ is conclusive for $K$ exactly when $M_e=\lambda K$ for $\lambda\ne0$. Then $p(e\mid K)=2|\lambda|^2=2|\det M_e|$, and

$$
P_{\rm succ}=\tfrac12\sum_{e\ {\rm conclusive}}|\det M_e|. \tag{1}
$$

In particular, patterns of rank at most one, including triple bunches, cannot contribute. The input states are orthonormal, so $\sum_e\overline{f_e} f_e^T=I_4$ for the column $f_e=(f_{eK})_K$. See Lemma 0 in [PROOF.md](PROOF.md), T1–T3 in [THEORY.md](THEORY.md), and [scripts/check_public_exact.py](scripts/check_public_exact.py).

## A. Ancillary photon supported on at most two output modes

Let the support of $t$ lie in two ports. Within those ports choose the unit mode $g$ reached by the ancillary input and an orthogonal mode $h$. The four signal inputs and any vacuum inputs lie in $g^\perp$, by unitarity. Thus the interferometer factors into a network $W$ on $g^\perp$ with the ancilla in $g$, followed by a mixer of $h,g$ into the two ports. Let $r$ be the occupation outside those two ports. Before the mixer the occupation of $h$ is $n=2-|r|$. Consequently $p(e\mid\beta)=p_W(r,n\mid\beta)q(e_{\rm pair}\mid n)$, where $q$ is the output distribution of the mixer on $|n\rangle_h|1\rangle_g$, independent of $\beta$. Each refinement with $q>0$ has the same conclusiveness as $(r,n)$. Refinements with $q=0$ contribute zero. Since $\sum_{e_{\rm pair}}q=1$, $P_{\rm succ}(U)=P_{\rm succ}(W)\le1/2$ by [3]. This argument permits any number of extra vacuum modes. See T7 in [THEORY.md](THEORY.md) and [scripts/check_s2.py](scripts/check_s2.py).

## B. Ancillary photon supported on at most three output modes

Choose a three-port set $S$ containing the support and write $O$ for the other ports. Rephase the columns in $S$ so $t|_S$ is a real nonnegative unit vector, denoted $t$ in this section. Such phases give a common phase to the four amplitudes of each pattern. Let $V$ be a real $2\times3$ matrix whose rows are an orthonormal basis of $t^\perp$, and $v_i$ its columns. A basis change confined to $S$ separates the ancilla mode from two signal coordinates, denoted $D$. The four signal rows in these coordinates have the form $[C,U_{1:4,O}]$, with orthonormal rows and $U_{1:4,S}=CV$. Let $A_D,B_D$ be the two $2\times2$ row blocks of $C$, and define $x=|\det A_D|$ and $y=|\det B_D|$.

Split the determinant sum in (1) by the number of photons counted in $O$. Define $m_{A,r}$ and $m_{B,r}$ as the sums of squared moduli of the two-column minors of the respective signal row blocks of $[C,U_{1:4,O}]$, grouped by the number $r$ of columns in $O$. Cauchy–Binet gives $\sum_{r=0}^2 m_{A,r}=\sum_{r=0}^2 m_{B,r}=1$.

- **Two photons in $O$.** A repeated outside port has zero determinant. For distinct outside ports $o,p$ and one ancillary port $i\in S$, the determinant is $-t_i^2\det[a_o,a_p]\det[b_o,b_p]$. Summing its modulus over all $i,o<p$ gives the sum of products of outside minor moduli, bounded by $\sqrt{m_{A,2}m_{B,2}}$ by Cauchy–Schwarz. The conclusive sum is bounded by this all-pattern sum.
- **One photon in $O$.** The two-photon counts in $S$ induce vectors $z_{ii}=\sqrt{2}\,t_i v_i$ and $z_{ij}=t_i v_j+t_j v_i$ for $i<j$. Their outer products sum to $I_2$ using $VV^T=I_2$, $Vt=0$, and $t^Tt=1$. For outside port $o$ and vector $z$, the determinant is $-\det[a_o,A_D z]\det[b_o,B_D z]$. Cauchy–Schwarz over $(o,z)$ bounds the all-pattern sum by $\sqrt{m_{A,1}m_{B,1}}$, since completeness converts each squared determinant sum over $z$ into the sum over the two coordinate vectors of $D$.
- **Zero photons in $O$.** Write $M_e=A_D F_e B_D^T$, with

  $$
  F_e=\frac{1}{\sqrt{e!}}\sum_{(p,q,h)}t_h v_p v_q^T .
  $$

  If either block is singular this sector contributes zero. Otherwise its conclusive determinant sum is $xy\sum_{\rm conclusive}|\det F_e|$. The case analysis below bounds the latter sum by one, hence the sector contributes at most $xy=\sqrt{m_{A,0}m_{B,0}}$.

For the inside sector put $s_i=t_i^2$ and $Q=\sum_i s_i^2$. With $\{i,j,k\}=S$, the candidate determinants are $\det F_{iij}=-2s_i s_k$ and $\det F_{123}=1-2Q$ after numbering the three inside ports $1,2,3$. A triple bunch has determinant zero. To see the first identity, write $u^TF_{iij}u=\sqrt2(v_i^Tu)(w_{ij}^Tu)$, where $w_{ij}=t_jv_i+2t_iv_j$, and use $\det[v_i,v_j]^2=s_k$. For the second, write $F_{123}=VHV^T$ with $H_{ii}=0$ and $H_{ij}=t_k$ for distinct indices. In the orthonormal frame with last axis $t$, the determinant is $t^T\operatorname{adj}(H)t$, with $\operatorname{adj}(H)=tt^T-2\operatorname{diag}(s)$.

For $Q\ge 1/2$, the absolute determinants over the seven candidate patterns sum to $2(1-Q)+(2Q-1)=1$, including zero determinants on the boundary. For $Q<1/2$, all $t_i>0$. The polarization of the determinant is a bilinear form of signature $(1,2)$ on real symmetric $2\times2$ matrices. Its value on a pair scales by $\det A_D\det B_D$ under the map $F\mapsto A_D F B_D^T$. Distinct Bell matrices are pairwise orthogonal for this form. Thus conclusive $F_e$'s with the same label are real-proportional, while those with distinct labels are orthogonal. There are at most two contributing negative-determinant lines, and $123$ is the sole positive candidate.

The repeated-port forms factor into the two real lines of $v_i,w_{ij}$. The $v_i$'s are pairwise nonparallel because the complementary $t_k$'s are positive. Two patterns with the same doubled index $i$ share a line precisely when $s_i=1/3$. Indeed $t_j w_{ij}+t_k w_{ik}=(1-3s_i)v_i$, and neither $w$ is parallel to $v_i$. Their combined weight is $4/9$. If the doubled indices are $i,k$, both forms must have factor lines $v_i,v_k$. The only candidates are $iij,kkj$, since $w_{ik}$ has nonzero parts on both $v_i,v_k$. Using $\sum_i t_iv_i=0$, the matching conditions are $s_j=2s_i=2s_k$. The resulting point $(s_i,s_j,s_k)=(1/4,1/2,1/4)$ has pair weight $1/4$. This accounts for all multiple-pattern lines.

With $123$ absent, each negative line has weight at most $1/2$, giving a total at most one. With $123$ present, the singleton weights $2s_i s_k$ and the $1/4$ pair weight are at most $Q$, giving $2Q+(1-2Q)=1$. For the $4/9$ line at $s_i=1/3$, $v_i^Tw_{ij}=0$, so the line is purely off-diagonal in axes with first axis parallel to $v_i$. In these axes the off-diagonal of $F_{123}$ is $\pm(s_k-s_j)(1-2s_i)/(1-s_i)$, obtained from $v_i^Tv_j=\delta_{ij}-t_it_j$. Orthogonality to the $4/9$ line forces this entry to vanish and hence $s_i=s_j=s_k=1/3$. There the three negative lines are rotations of the same traceless form by angles $120^\circ$. Their pairwise polar products are proportional to $\cos(240^\circ)=-1/2$. At most one joins $123$, giving $4/9+1/3=7/9$. This establishes the inside-sector bound by exact case analysis.

Summing the sector bounds and applying Cauchy–Schwarz to the two lists of squared minor masses gives $\sum_{e\ {\rm conclusive}}|\det M_e|\le1$, hence $P_{\rm succ}\le1/2$ with any number of vacuum modes. With exactly five modes, $[C,U_{1:4,O}]$ is a $4\times4$ unitary and $O$ has two ports. Complementary minors have equal moduli, so the two pure minor masses of the first block are $x^2,y^2$, and those of the second block are $y^2,x^2$. The three sector bounds give

$$
P_{\rm succ}\le \tfrac12\bigl[xy+(1-x^2-y^2)+xy\bigr]
            = \frac{1-(x-y)^2}{2}.
$$

See Theorem B in [PROOF.md](PROOF.md) and the numerical cross-checks [scripts/verify_s3.py](scripts/verify_s3.py) and [scripts/verify_s3_comb.py](scripts/verify_s3_comb.py). The latter is a finite multistart penalty search with tolerance tests, which skips small partitions handled analytically. The proof of the inside-sector inequality is the case analysis above.

## C. Port-dependent bound for arbitrary interferometers

Set $s_j=|t_j|^2,\ x_j=\|a_j\|^2,\ y_j=\|b_j\|^2$, where $j$ now runs over all output ports. For the amplitude column $f_e$, let $G_j=\sum_e e_j\,\overline{f_e}f_e^T$ and let $D_j$ be the same sum restricted to conclusive $e$. The weights $e_j$ count occupations, including repeated clicks. Then $0\preceq D_j\preceq G_j$ and $D_j$ is Bell-diagonal.

$G_j$ is the matrix of the output number operator in the Bell input basis. In the two-qubit product coordinates it is

$$
G_j=s_jI_4+|\overline{a_j}\rangle\langle\overline{a_j}|\otimes I_2
              + I_2\otimes|\overline{b_j}\rangle\langle\overline{b_j}|.
$$

The conjugates follow from the stated input-row convention. Annihilating a photon from the first rail pair, second rail pair, or ancilla input leaves three mutually orthogonal number sectors, so their Gram contributions add.

If $x_j\ge y_j$, take $\Pi=2|u\rangle\langle u|\otimes I_2$ with $u$ a unit vector perpendicular to $\overline{a_j}$. Every Bell state has reduced density $I_2/2$, so $\Pi$ has unit Bell diagonal. Consequently $\operatorname{tr}D_j=\operatorname{tr}(\Pi D_j)\le\operatorname{tr}(\Pi G_j)=4s_j+2y_j$. Interchanging the rail pairs gives $4s_j+2x_j$ for $y_j>x_j$. Because every pattern contains three photons, $\sum_j\operatorname{tr}D_j=12 P_{\rm succ}$. Unitarity gives $\sum_j s_j=1$ and $\sum_j x_j=\sum_j y_j=2$, so

$$
P_{\rm succ}\le\frac{4+2\sum_j\min(x_j,y_j)}{12}\le\frac23 .
$$

The first upper bound is at most $1/2$ if $\sum_j\min(x_j,y_j)\le1$. The proof holds with extra vacuum modes. See Theorem C in [PROOF.md](PROOF.md) and the exact Gram checks on two specified inputs in [scripts/check_public_exact.py](scripts/check_public_exact.py).

## Exact real example

Use a balanced beam splitter on each corresponding pair of signal rails, then a real balanced three-port mixer on one signal arm and the photon. One matrix in the input-row convention is

$$
V=\begin{pmatrix}
\sqrt{2/3}&-1/\sqrt6&-1/\sqrt6\\
0&1/\sqrt2&-1/\sqrt2
\end{pmatrix},\qquad
U=\begin{pmatrix}
V/\sqrt2&I_2/\sqrt2\\
V/\sqrt2&-I_2/\sqrt2\\
(1,1,1)/\sqrt3&0_{1\times2}
\end{pmatrix}.
$$

The rows are orthonormal since $VV^T=I_2$ and $V(1,1,1)^T=0$. Output patterns with one outside photon are proportional to $J$ when nonzero and give conditional success one for $\Psi^-$. Patterns with two distinct outside photons give $1/2$ for $\Psi^+$. Among the inside patterns, $123$ gives $1/6$ for $\Phi^+$ and $112,113$ give $2/9$ together for $\Psi^+$. The other inside patterns contribute zero. Thus the conditional successes in label order are $(1/6,0,13/18,1)$, averaging to $17/36<1/2$.

The sum of $|\det M_e|$ over **all** patterns is $7/6$, with weights $1/4,1/2,5/12$ from the two-, one-, and zero-outside-photon sectors respectively. The same $7/6$ follows from the effective POVM of [11]. Its five maximally entangled outcomes have determinant modulus equal to half the outcome weight, and its product outcomes have zero determinant. In particular, the proposed inequality $\sum_{\rm all\ e}|\det M_e|\le1$ is false, and (1) requires its conclusive restriction. The real matrix and calculation are in [Astra's round notes, Section 3](astra/O1_ideas.txt). [scripts/check_public_exact.py](scripts/check_public_exact.py) enumerates the 35 patterns with exact permanents, checks both sums and tests the Gram convention after adding a complex input phase.

## Open problems

For $U(5)$, a violation of $1/2$ would require at least four nonzero entries of the ancillary row and $\sum_j\min(x_j,y_j)>1$. The same necessary conditions hold with additional vacuum inputs. The remaining question in each model is whether any such interferometer exceeds $1/2$.

A numerical observation concerns a relaxation of the physical measurement. Write $L_j(x)=\sum_i\overline{u_{ij}}x_i$ for the inverse image of output port $j$. Compressing the three-photon measurement to a fixed ancilla yields on $\operatorname{Sym}^2(\mathbb C^4)$ the elements $|\phi_e\rangle\langle\phi_e|$, where $\phi_e=\left.\partial_5\prod_j L_j^{e_j}\right|_{x_5=0}/\sqrt{e!}$. The map from two-photon input kets to three-photon kets with a fixed ancillary photon is an isometry, so these elements sum to the identity. Each $\phi_e$ is a quadratic in at most three linear forms and has rank at most three. A double bunch gives rank at most two and a triple bunch rank at most one, including the possibility of the zero vector. T5 drops the common-interferometer constraint and searches for a POVM made of such singular quadrics. Floating-point calculations give an approximate completion with score $0.6666666656$. In the rerun, the largest determinant modulus of a completion vector was below $7.1\times10^{-11}$ and the largest entry of the POVM residual was below $2.1\times10^{-10}$. These numerical residuals leave the existence of an exact feasible completion open. See T4–T5 in [THEORY.md](THEORY.md) and [scripts/relax_complete.py](scripts/relax_complete.py).

## Reproduction

Run from the directory containing this note. The exact script uses Python 3.12 and SymPy 1.14.0. The numerical checks in the command block were rerun with NumPy 2.5.5 and SciPy 1.18.1. [SymPy 1.14.0 source and documentation](https://github.com/sympy/sympy/tree/sympy-1.14.0).

~~~sh
python3 -B scripts/check_public_exact.py
python3 -B scripts/check_bm.py
python3 -B scripts/check_s2.py
python3 -B scripts/verify_s3.py
python3 -B scripts/relax_complete.py
~~~

The first script checks the exact average success $17/36$ and total determinant weight $7/6$, as well as normalization and Gram identities on the benchmark matrices. The second reproduces the $1/2$ standard analyzer and compares two amplitude implementations. The third and fourth spot-check the support-two refinement and support-three identities in floating point. A tolerance test for a vanishing amplitude does not certify a conclusive outcome. The fifth reruns the numerical relaxation experiment. The optional historical search can be rerun with <code>python3 -B scripts/verify_s3_comb.py</code>. It reports the largest compatible weight found by its local runs. Supporting modules are imported by these commands.

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol, and Anthropic Claude. The accompanying [Sonnet review](REVIEW_sonnet.md) is an AI referee report. The arguments are manuscript proofs and have not been formally verified or reviewed by a human expert.

## References

1. A. Olivo and F. Grosshans, “Ancilla-assisted linear optical Bell measurements and their optimality,” *Phys. Rev. A* **98**, 042323 (2018). [Journal article](https://doi.org/10.1103/PhysRevA.98.042323), [arXiv:1806.01243v2](https://arxiv.org/abs/1806.01243v2).
2. S. L. Braunstein and A. Mann, “Measurement of the Bell operator and quantum teleportation,” *Phys. Rev. A* **51**, R1727 (1995). [Journal article](https://doi.org/10.1103/PhysRevA.51.R1727).
3. J. Calsamiglia and N. Lütkenhaus, “Maximum efficiency of a linear-optical Bell-state analyzer,” *Appl. Phys. B* **72**, 67–71 (2001). [arXiv:quant-ph/0007058](https://arxiv.org/abs/quant-ph/0007058).
4. T. Yamazaki, R. Ikuta, and T. Yamamoto, “Stabilizer formalism in linear optics and application to Bell-state discrimination.” [arXiv:2301.06551](https://arxiv.org/abs/2301.06551).
5. A. Carollo and G. M. Palma, “The role of auxiliary states in state discrimination with linear optical devices.” [arXiv:quant-ph/0106041](https://arxiv.org/abs/quant-ph/0106041).
6. W. P. Grice, “Arbitrarily complete Bell-state measurement using only linear optical elements,” *Phys. Rev. A* **84**, 042331 (2011). [Journal article](https://doi.org/10.1103/PhysRevA.84.042331).
7. F. Ewert and P. van Loock, “3/4-efficient Bell measurement with passive linear optics and unentangled ancillae,” *Phys. Rev. Lett.* **113**, 140403 (2014). [arXiv:1403.4841](https://arxiv.org/abs/1403.4841).
8. M. J. Bayerbach, S. E. D’Aurelio, P. van Loock, and S. Barz, “Bell-state measurement exceeding 50% success probability with linear optics,” *Sci. Adv.* **9**, eadf4080 (2023). [Journal article](https://doi.org/10.1126/sciadv.adf4080).
9. L. Bianchi, C. Marconi, and D. Bacco, “Bell state measurements in quantum optics: a review of recent progress and open challenges.” [arXiv:2509.18756v2](https://arxiv.org/abs/2509.18756v2).
10. A. Kumar, W. Roga, D. K. Mishra, and M. Takeoka, “Symmetry-resolved tree tensor network analysis of Bell-state discrimination with ancilla-assisted passive linear optics.” [arXiv:2609.07319](https://arxiv.org/abs/2609.07319).
11. S. Bartolucci et al., “Creation of entangled photonic states using linear optics.” [arXiv:2106.13825](https://arxiv.org/abs/2106.13825), [full text](https://arxiv.org/html/2106.13825).
