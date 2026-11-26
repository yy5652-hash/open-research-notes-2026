# Hand proof: obstruction OBS[1] = `ICOedPKL?` (10 vertices, 15 edges) is not embeddable in R^3

Source: second line of `ext/MathCheck/embedability/min_nonembed_graph_10-12.txt` (LBG 2024 list). Own proof.

Edges: triangles {0,3,6}, {1,4,8}, {2,5,9}; vertex 7 adjacent to 0, 2, 4; and 1-6, 3-9, 5-8.

Suppose pairwise non-collinear nonzero real vectors v_0..v_9 realise all edges as orthogonalities.
Let n = v_7/|v_7| and Π = n^perp. Then v_0, v_2, v_4 ∈ Π; let û_i = v_i/|v_i| and p_i = n × û_i (i = 0,2,4), so
{n, p_i} is an orthonormal basis of û_i^perp, and p_i . p_j = û_i . û_j =: c_ij with |c_ij| < 1 (v_i, v_j
non-collinear). v_3, v_6 form an orthogonal pair in v_0^perp = span(n, p_0); up to nonzero scalars every such pair is
 v_3 ~ cosα n + sinα p_0,  v_6 ~ -sinα n + cosα p_0,
and likewise v_1 ~ cosβ n + sinβ p_4, v_8 ~ -sinβ n + cosβ p_4 (in v_4^perp), v_5 ~ cosγ n + sinγ p_2,
v_9 ~ -sinγ n + cosγ p_2 (in v_2^perp). The three remaining edges give
 (i)   6 ⊥ 1:  sinα cosβ = c_04 cosα sinβ
 (ii)  3 ⊥ 9:  cosα sinγ = c_02 sinα cosγ
 (iii) 8 ⊥ 5:  sinβ cosγ = c_42 cosβ sinγ.
Case sinα = 0: (ii) gives sinγ = 0, then (iii) gives sinβ = 0; so v_3 ∥ n ∥ v_1: contradiction.
Case cosα = 0: (i) gives cosβ = 0, then (iii) gives cosγ = 0; so v_6 ∥ n ∥ v_8: contradiction.
Case sinα cosα ≠ 0:
 - if c_04 = 0, (i) gives cosβ = 0, (iii) gives cosγ = 0, then (ii) gives sinγ = 0: impossible.
 - if c_04 ≠ 0, (i) gives tanβ = tanα / c_04 (finite, nonzero, so sinβ cosβ ≠ 0). If cosγ = 0, (ii) gives
   sinγ = 0: impossible; so tanγ is finite, (ii) gives tanγ = c_02 tanα and (iii) gives tanβ = c_42 tanγ.
   Hence tanα / c_04 = c_42 c_02 tanα, i.e. c_04 c_42 c_02 = 1, impossible since each |c| < 1.
No embedding exists. ∎ (Extra orthogonalities between non-adjacent vertices are allowed; never used.)
