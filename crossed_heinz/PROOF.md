# Partial result: pointwise small-t validity (NOT the open case in full)

**Proposition.** Let $A,B\in M_3$ be positive definite. Then there is $t_0=t_0(A,B)>0$ such that
$\|C_t\|\le\|A+B\|$ for every unitarily invariant norm and every $t\in(0,t_0)$; if $AB\ne BA$ the Ky Fan $k=2,3$
inequalities are strict there ($k=1$ can be an equality for all $t$, e.g. $A=2\oplus X$, $B=2\oplus Y$). ($t_0$ depends on the pair and the proof gives no uniform lower bound; this is **not** a uniform result and
does **not** settle the Ky Fan 2 case for $0<t<1/4$.)

Status: paper proof below; every step checked numerically (`check_deriv_identity.py`, `deriv0.py`).
Hostile review: see `astra_review_out.txt`.

## Proof
Notation: $H=A+B$, $S=H/2$, $D=(A-B)/2$, so $A=S+D$, $B=S-D$. For $u\ge0$ put $W_u=(S+uI)^{1/2}$ and
$T_u=W_u^{-1}DW_u^{-1}$ (Hermitian).

1. *Identity.* $(A^t-B^t)(A^{1-t}-B^{1-t})=A+B-C_t$, so $C_t=H-(A^t-B^t)(A^{1-t}-B^{1-t})$.
2. *Derivative at 0.* For PD $A,B$, $t\mapsto C_t$ is real-analytic near $t=0$ and $A^t-B^t=t(\log A-\log B)+O(t^2)$,
   $A^{1-t}-B^{1-t}\to A-B$. Hence $C_t=H+tE+O(t^2)$ with $E=-(\log A-\log B)(A-B)$.
3. *Resolvent formula.* $\log A-\log B=\int_0^\infty[(B+u)^{-1}-(A+u)^{-1}]du
   =\int_0^\infty (B+u)^{-1}(2D)(A+u)^{-1}du$. Since $A+u=W_u(I+T_u)W_u$, $B+u=W_u(I-T_u)W_u$ and both are PD,
   $I\pm T_u>0$, i.e. $\|T_u\|<1$. The integrand equals $2W_u^{-1}(I-T_u)^{-1}T_u(I+T_u)^{-1}W_u^{-1}
   =2W_u^{-1}T_u(I-T_u^2)^{-1}W_u^{-1}$. Multiplying by $A-B=2W_uT_uW_u$:
   $-E=4\int_0^\infty W_u^{-1}\,T_u(I-T_u^2)^{-1}T_u\,W_u\,du$.
4. *Projected trace.* If $P$ is an orthogonal projection commuting with $S$, it commutes with $W_u$, so
   $-\operatorname{tr}(PE)=4\int_0^\infty\operatorname{tr}\big(P\,T_u^2(I-T_u^2)^{-1}\big)du\ge0$ (real, since
   $T_u^2(I-T_u^2)^{-1}\succeq0$). Equality forces $T_uP=0$ for a.e. $u$, i.e. $DP=0$.
5. *Ky Fan derivative.* $N_k(X)=\sum_{i\le k}s_i(X)$ is convex and Lipschitz, so
   $N_k(C_t)=N_k(H)+t\,N_k'(H;E)+o(t)$. At the PD Hermitian $H$, $N_k'(H;E)=\max_P\operatorname{Re}\operatorname{tr}(PE)$
   over rank-$k$ projections $P$ that are the sum of the spectral projection of $H$ above $\lambda_k(H)$ and a
   subprojection of the $\lambda_k(H)$-eigenspace (standard: $N_k=$ sum of top-$k$ eigenvalues on a neighbourhood of
   $H$ in the Hermitian part, and $s_i(H+tE)$ vs eigenvalues of $H+t\,\mathrm{Re}E$ agree to first order because
   $H$ is PD; precisely: on a $\lambda$-eigenspace $Q$ of $H$ the first variation of $(H+tE)^*(H+tE)$ compresses to
   $\lambda Q(E+E^*)Q$, so the first-order singular-value shifts are the eigenvalues of $Q\,\mathrm{Re}E\,Q$). Every such $P$ commutes with $S$, so $N_k'(H;E)\le0$ by step 4.
6. *Strictness for n=3.* $k=3$: $P=I$, $DP=0\Rightarrow D=0$. $k=1,2$: if $DP=0$ for an admissible $P$, then
   $\operatorname{ran}P\subseteq\ker D$ and $\operatorname{ran}P$ is $S$-invariant; for $k=2$ the complement is a line
   $\mathbb Cv$, $v$ an eigenvector of $S$, and $D=d\,vv^*$, so $[S,D]=0$. ($k=1$ is not needed: the operator-norm
   case is a theorem of Tian–Xu for all $t$.) Since $[S,D]=0\iff AB=BA$, a non-commuting pair has $N_k'(H;E)<0$ for $k=2,3$, so
   $N_k(C_t)<N_k(H)$ on some $(0,t_0)$; with Tian–Xu for $k=1$ and Fan dominance this gives all UI norms.
   Commuting pairs: $C_t$ is diagonal with entries $a^tb^{1-t}+b^ta^{1-t}\le a+b$ (weighted AM–GM), done for all $t$.
   For the non-strict boundary of the strictness claim no second-order analysis is needed because commuting pairs
   are handled directly. ∎

## Remarks
- Shorter proof of step 4 (from the Astra review, checked): for $Sv=sv$, $f_s(x)=(x-s)(\log x-\log s)\ge0$ and
  $(A-s)v=-(B-s)v$ give $-\langle v,Ev\rangle=2\langle v,[f_s(A)+f_s(B)]v\rangle\ge0$, equality iff $Dv=0$.
- The derivative formula of step 4 holds for all $n$ and all Ky Fan $k$; it explains why every numerical search
  for small $t$ finds the supremum 1 only in the limit $A\to B$ (or $A,B$ commuting with matched top-$k$ eigenvalues).
- What is missing for the open case: a lower bound on $t_0$ uniform in $(A,B)$ (no such bound is claimed; the
  natural obstruction is near-singular pairs where $\log A$ is large) and the whole range $t$ up to $1/4$.
- Novelty: modest, elementary endpoint observation; priority unverified.
