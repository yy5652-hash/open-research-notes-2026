# Referee report (Sonnet 5.5) on the two-qubit REE obstruction theorem

## Verdict: VALID WITH FIXES. Only minor fixes are needed; I found no fatal step.

## 1. Line-by-line check of PROOF.md

**Lemma A (KKT).** Correct.
- Slater point I/4. f_rho is convex and differentiable at sigma > 0, so the KKT conditions are necessary.
- The Lagrangian is f - Tr(Z sigma^Gamma) + lambda(Tr sigma - 1). This gives D ln(sigma)[rho] = lambda I - Z^Gamma, with Z >= 0 and Z sigma^Gamma = 0. The signs agree with the proof.
- Pairing with sigma gives lambda = Tr rho = 1, using D ln(sigma)[sigma] = I and Tr(Z sigma^Gamma) = 0.
- dim ker sigma^Gamma <= 1 is correct. Any 2-dim subspace of C^2 x C^2 contains a product vector, since the 2x2 determinant is a binary quadratic and has a complex root. Then <a b|sigma^Gamma|a b> = <a bbar|sigma|a bbar> > 0 contradicts the kernel.
- mu > 0 is correct: mu = 0 gives rho = sigma, which contradicts entanglement.
- mu > 0 forces Z != 0, so the kernel is non-empty. This is implicit in the text, but fine.
- Uniqueness of the CSS is not used in Theorem 1. It is used only in Corollary 3, and only to speak of "the" CSS.

**Daleckii-Krein.** The divided-difference form g(x,y) = (ln x - ln y)/(x - y), with g(x,x) = 1/x, is the standard one for a Hermitian argument. It is also the form implemented in certify.py. It is correct.

**Theorem 1.** Correct.
- Algebraicity of the objects:
  - The eigenvalues of an algebraic Hermitian matrix are algebraic.
  - Algebraic orthonormal eigenvectors exist. Gram-Schmidt and normalisation use only square roots, and Qbar is closed under conjugation. Degenerate eigenspaces are handled this way.
  - phi is algebraic (kernel plus normalisation) and H is algebraic.
  - mu is algebraic from a nonzero diagonal entry of H'; one exists because Tr H = 1.
- Hermite-Lindemann is used in exactly the right form. beta = -mu H'_ij (s_i - s_j)/rho'_ij is algebraic and nonzero, and exp(beta) = s_i/s_j is algebraic. That contradicts the theorem that exp(beta) is transcendental for algebraic beta != 0.
  - beta is the real logarithm of a positive algebraic ratio, so there is no branch issue.
  - beta != 0 needs s_i != s_j, which is part of the case assumption.
  - Degenerate eigenvalues give g = 1/s, so no condition arises. The argument does not need non-degeneracy.
- The case rho'_ij = 0 gives mu H'_ij = 0, so H'_ij = 0. Correct.
- rho = sigma(I - mu H): once rho' is block diagonal in sigma's eigenspaces, D ln(sigma)[rho] = sigma^{-1} rho. Correct, and then [rho, H] = 0.

**Theorem 2.** Correct. I checked the following.
- The covariance of Gamma under local unitaries (U x Vbar).
- The Schmidt form of phi.
- b > 0.
- H = a^2|00><00| + b^2|11><11| + ab(|01><10| + |10><01|), with eigenvalues a^2, b^2, ab, -ab. These are distinct exactly when a != b, and b > 0 holds.
- Case a != b: this gives class (b). D != 0 is a necessary condition for entanglement and is sufficient for the claim.
- Case a = b: H = SWAP/2 and P_-^Gamma = I/2 - |Phi+><Phi+|.
  - The reduction to tau^Gamma Phi+ = Phi+/2 is right.
  - The magic-triplet computation is an exact sympy computation (classII.py).
  - The U x U action on the triplet {Phi+, iPhi-, ipsi+} is real orthogonal. The phases relative to the Cartesian basis are +-i, so they differ by real signs, and the action is still O(3). I verified this by hand.
  - After the SO(3) rotation, which is a local unitary, rho is Bell-diagonal. Rotating phi is irrelevant because the conclusion is about rho.

**Corollary 3 and its numbers.** Correct.
- Full rank of rho forces supp sigma to contain supp rho, so sigma > 0. The CSS is unique (Friedland-Gour; strict convexity of -Tr rho ln sigma for rho > 0).
- rho_ex: the {00,11} block of rho^Gamma has det = 1/200 - 1/16 = -23/400 < 0, so rho_ex is entangled. The eigenvalues (17 +- sqrt109)/40, 1/10 and 1/20 are distinct.
- Class (b) needs two maximally entangled eigenvectors, and rho_ex has none. Class (a) needs four, and it has none. So rho_ex is in neither class.
- Density: both images are compact (closed), of dimension at most 9 in a 15-dimensional space. So the complement is open and dense and contains rational points.
- The rho_0 = rho_ex/2 + I/8 counterexample to the original form is genuine, and the added entanglement hypothesis fixes it.
- The rho_GH claim (no maximally entangled vector in the range for P != 1/2) is correct: the off-diagonal of MM^dag is alpha*beta*sqrt(1-P) != 0 unless alpha = 0 or beta = 0.

## 2. Fixes and caveats (none fatal)

1. State the hypotheses of Theorem 1 as "sigma algebraic means all entries algebraic". Note that rho may be rank-deficient there; full rank of rho is needed only in Corollary 3.
2. The rho_GH full-rank CSS rests on a float/mp KKT point with min eigenvalue 1.15e-4. This is not rigorous. The text says so already; keep that wording and do not call rho_GH "proved transcendental".
3. "Exactly the two known classes" must stay "necessity only". The converse (that class (a) and (b) CSS are algebraic) is not proved here. For class (b), Chen et al. involve a nonlinear equation, but that does not break the necessity theorem.
4. certify.py writes certificate_*.json into the current directory. My re-run overwrote certificate_rho_ex.json. The content is deterministic, and SHA256SUMS still verifies.
5. Minor: say explicitly that Theorem 1 never uses uniqueness of the CSS. It holds for any full-rank CSS.
6. The consequence "no algebraic formula for the CSS" is true. A formula for E_R itself is not excluded, and the text already says this.

## 3. Numerical re-runs (Python 3)

- certify.py ex re-run gives max difference A vs B of 9.06e-72, KKT residual at most 2.7e-71, and ||[rho,sigma]|| = 0.0272 (nonzero).
- E_R(rho_ex) = 0.06625903762671683094040307268688429674284602050267680273 reproduces.
- lemma_checks.py reproduces: the Chen class (A2 = A3) has a commutator of about 1e-9, and generic X states (A2 != A3) have a commutator of 1e-2 to 8e-2.
- My independent check, in a different parametrisation with no X-structure assumption, in /private/tmp/claude-501/ind/ind.py:
  - SLSQP over all 10 real symmetric sigma entries with a PPT constraint on 4x4 gives E_R = 0.06625903762671959.
  - I then refined this generic KKT system with mpmath at 45 digits. The unknowns are sigma (10 entries), phi (4 components) and mu; the equations are D ln sigma[rho] = I - mu (phi phi^T)^Gamma, sigma^Gamma phi = 0 and |phi| = 1. The exact rational rho entries are used.
  - Result: E_R = 0.06625903762671683094040307268688429674285. It agrees with the claimed value to about 40 digits.
  - mu = 0.739077910543897664960. The kernel eigenvalue of sigma^Gamma is about 1e-45. The residual is about 1e-43.
  - The sigma entries found by SLSQP match the claimed X-shaped sigma. So the CSS found is X-shaped and non-commuting with rho.
- Caveat: my check shares the KKT-based refinement idea with the claim. It confirms a KKT point. Global optimality follows from convexity (a KKT point of a convex problem with Slater is a global minimiser), and the unconstrained SLSQP found the same point.

## 4. Novelty

- I searched (WebSearch, standard mode) for combinations of "relative entropy of entanglement", "closest separable state", transcendental, algebraic and Hermite-Lindemann.
- I found nothing connecting the CSS to algebraic or transcendental numbers. The related literature is Ishizaka 2003 (quant-ph/0301107), Miranowicz-Ishizaka 2008 (arXiv:0805.3134), Friedland-Gour (arXiv:1007.4544), Girard-Gour-Friedland (arXiv:1402.0034), Park (arXiv:1005.4777) and Chen et al. (quant-ph/0502036). All of these are inverse formulas or special-case closed forms.
- Miranowicz-Ishizaka say only that inversion "seems impossible" for the general case.
- I found no equivalent statement of Theorem 1 or Corollary 3. The search tool is limited, so this is "not found", not "does not exist".
- The result is a modest but genuinely new impossibility-type statement, and the trick (a transcendence argument on the logarithmic mean in the KKT equations) is simple. It does not give a closed formula for E_R, and it should not be sold as solving OQP 8.

## 10-line summary

1. Verdict: VALID WITH FIXES; no fatal step.
2. Lemma A (KKT with Slater point, kernel dimension at most 1, mu > 0, lambda = 1) is correct.
3. The Daleckii-Krein form is correct.
4. Hermite-Lindemann is used correctly: algebraic mu, H', rho' and s give an algebraic nonzero logarithm of an algebraic ratio, which is impossible. Degenerate eigenvalues are handled, and uniqueness of the CSS is not needed.
5. Theorem 2 is correct in both cases (a != b diagonal; a = b via the magic-triplet SO(3) computation, which I checked by hand).
6. The rho_ex facts (entangled, in neither class) and the density argument check out; the entanglement hypothesis in Corollary 3 is essential.
7. Re-ran certify.py and lemma_checks.py: all numbers reproduce; E_R(rho_ex) = 0.0662590376267168309404030726868842967428...
8. My independent generic 4x4 check (SLSQP, then a 45-digit KKT refinement, different parametrisation) agrees to about 40 digits.
9. Fixes: keep the rho_GH full-rank claim labelled numerical, keep "necessity only", note that certify.py overwrites its json, and state that Theorem 1 does not need uniqueness.
10. Novelty: nothing equivalent found in the literature; modest new obstruction result, not a closed formula for E_R.
