# OQP 8: Qubit formula for the relative entropy of entanglement

Source: Open Quantum Problems (IQOQI Vienna), problem page
https://oqp.iqoqi.oeaw.ac.at/qubit-formula-for-relative-entropy-of-entanglement
(originally J. Eisert, "Problem 8", in Krueger–Werner, *Some open problems in quantum information theory*, quant-ph/0504166).

## Problem (paraphrased closely from the OQP page; the page quote is)

> "The problem is to find a closed formula for this quantity for systems consisting of two qubits."

where "this quantity" is

    E_R(rho) = inf_{sigma in D} S(rho || sigma),   S(rho||sigma) = Tr rho (log rho - log sigma),

and D is the convex set of separable states (or PPT states; for 2 qubits the two sets coincide, Horodecki 1996).
The page motivates "closed formula" by analogy with Wootters' formula for the entanglement of formation (an
explicit expression in the matrix elements / spectra of rho). OQP lists the problem as open; partial results on the
page: Ishizaka PRA 67, 060301(R) (2003); Miranowicz–Ishizaka PRA 78, 032310 (2008); Friedland–Gour (2010).

## What "closed formula" means (our working definition)

The problem does not define it. We use: an expression for E_R(rho) built from the matrix elements of rho by finitely many
arithmetic operations, radicals, log/exp (and, if stated explicitly, the principal branch of named special functions
such as Lambert W). An answer that requires solving a system of transcendental equations numerically is NOT a closed
formula; reducing to the root of ONE explicit scalar equation is recorded as "semi-closed" (partial).

## Known results (checked in the sources, refs/*.txt)

* Pure states: E_R = entanglement entropy (Vedral–Plenio, PRA 57, 1619 (1998)).
* Bell-diagonal states: E_R = ln 2 - h(lambda_max) for lambda_max >= 1/2 (Vedral–Plenio 1998).
* Vedral–Plenio, Horodecki states rho_H = p|psi+><psi+| + (1-p)|00><00|, Gisin states (Vedral–Plenio 1998; Miranowicz–Ishizaka 2008).
* Maximally correlated states (support in span{|01>,|10>} or {|00>,|11>}): E_R = S(diag rho) - S(rho) (Rains 1999; Hiroshima–Hayashi 2004); "generalized VP" and "VP-type Sigma_1" of Kim–Hwang–Jung–Park arXiv:1002.4695 and Jung–Park arXiv:1404.7708 are of this type.
* "Generalized Horodecki" in the sense of Kim et al.: Bell state + diagonal separable part orthogonal to it (arXiv:1002.4695).
* Single-coherence X states (six non-zero elements) with EQUAL diagonal entries in the coherent block: Chen–Meng–Jiang–Li quant-ph/0502036 (closed form, Eqs. 12–14); for unequal entries they state the stationarity equations "can not be analytically solved".
* Inverse problem: given a boundary separable full-rank sigma, all rho with CSS sigma are rho = sigma - x G(sigma) (Ishizaka 2003; Miranowicz–Ishizaka 2008, arXiv:0805.3134; Friedland–Gour arXiv:1007.4544, all dimensions; Girard–Gour–Friedland J. Phys. A 47, 505302 (2014), arXiv:1402.0034, general convex-optimisation converse method). Full-rank rho has a unique CSS (Friedland–Gour).
* z-directional Bloch vectors (single-coherence X states): Park arXiv:1005.4777 gives coupled equations ("method"), not a closed formula; CSS has the same structure "with few exceptions".
* Miranowicz–Ishizaka (Sec. VI, Eq. 44) explicitly name the generalized Horodecki state
  rho_GH = p|psi_P><psi_P| + (1-p)|00><00|, psi_P = sqrt(P)|01> + sqrt(1-P)|10>,
  as a case where they can only give a formal solution: "it seems impossible to invert (36) ... even for the generalized
  Horodecki state with P,p != 0, 1/2, 1."

## Literature re-check 2024–2026 (done 2026-11-26)

arXiv export API: all:"relative entropy of entanglement" (newest 80), abs:"relative entropy" AND "two-qubit" AND entanglement (newest 40),
abs:"closest separable state", abs:REE AND "X states"; Semantic Scholar citations (2018+) of 0805.3134, 1007.4544, 1005.4777.
No paper claims a closed formula for general two-qubit states or for rho_GH. The problem is open as of 2026-11-26.

## Target sub-question for this worker

Exact (closed or certified) REE for a subclass not covered above; first candidate: rho_GH (rank 2, amplitude-damping type).
