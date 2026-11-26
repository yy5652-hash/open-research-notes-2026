# Hand proof: obstruction OBS[0] = `I?qa``eeO` (10 vertices, 16 edges) is not embeddable in R^3

Source of the graph: first line of `ext/MathCheck/embedability/min_nonembed_graph_10-12.txt` (LBG 2024 list of
minimal unembeddable graphs). This proof is our own and makes the use of OBS[0] independent of Z3/LBG.

Edges: triangles {0,4,9}, {3,7,9}, {1,6,8}, {2,5,8}, plus the four edges 0-5, 1-4, 2-7, 3-6.

Suppose v_0..v_9 are pairwise non-collinear nonzero real vectors with v_i . v_j = 0 on every edge.
Let a = v_8, b = v_9 (non-collinear). P = b^perp contains v_0, v_4, v_3, v_7; Q = a^perp contains v_1, v_6, v_2, v_5.
P != Q (else a, b collinear), so L = P ∩ Q is a line; let u be a unit vector on L, w ⊥ u a unit vector in P,
w' ⊥ u a unit vector in Q, and c = w . w'. Then |c| < 1 (|c| = 1 would give w' = ±w, P = Q).
Write a vector of P (up to scale) as x(θ) = cosθ u + sinθ w and of Q as y(ψ) = cosψ u + sinψ w'. Then
    x(θ) . y(ψ) = cosθ cosψ + c sinθ sinψ.                                            (*)
Use the projective coordinate t = tanθ ∈ R ∪ {∞} for lines of P (same for Q). Two vectors of the same plane are
orthogonal iff their coordinates satisfy t' = g(t) := -1/t (with -1/0 = ∞, -1/∞ = 0).

Case c = 0. (*) becomes cosθ cosψ = 0: a P-vector and a Q-vector are orthogonal iff the P-vector is ∥ w or
the Q-vector is ∥ w'.
 0 ⊥ 5: v_0 ∥ w or v_5 ∥ w'.
 If v_0 ∥ w then v_4 ∥ u (orthogonal to v_0 in P); 4 ⊥ 1 with v_4 ∦ w forces v_1 ∥ w', hence v_6 ∥ u (orthogonal
 to v_1 in Q), so v_6 ∥ v_4: collinear, contradiction.
 If v_5 ∥ w' then v_2 ∥ u; 2 ⊥ 7 with v_2 ∦ w' forces v_7 ∥ w, hence v_3 ∥ u ∥ v_2: contradiction.

Case c ≠ 0. For fixed θ the coefficient vector (cosθ, c sinθ) ≠ 0, so (*) = 0 determines ψ uniquely:
the orthogonal partner in Q of the P-line t is f(t) := -1/(c t) (extended reals), and conversely the P-partner of
the Q-line s is also -1/(c s). Chain around the graph, writing t_i for the coordinate of v_i:
 t_5 = f(t_0) = -1/(c t_0);  t_2 = g(t_5) = c t_0;  t_7 = f(t_2) = -1/(c^2 t_0);  t_3 = g(t_7) = c^2 t_0;
 t_6 = f(t_3) = -1/(c^3 t_0); t_1 = g(t_6) = c^3 t_0; t_4 = f(t_1) = -1/(c^4 t_0);  but also t_4 = g(t_0) = -1/t_0.
 - If t_0 = 0 (v_0 ∥ u): t_5 = ∞ and t_2 = 0, so v_2 ∥ u ∥ v_0: contradiction.
 - If t_0 = ∞ (v_0 ∥ w): t_5 = 0 (v_5 ∥ u), t_2 = ∞, t_7 = 0 (v_7 ∥ u ∥ v_5): contradiction.
 - Otherwise t_0 ∈ R \ {0} and -1/(c^4 t_0) = -1/t_0 gives c^4 = 1, contradicting |c| < 1.
Hence no embedding exists. ∎  (Non-edges may also be orthogonal; the proof never uses non-orthogonality.)
Any graph containing OBS[0] as a (not necessarily induced) subgraph is therefore not embeddable.
