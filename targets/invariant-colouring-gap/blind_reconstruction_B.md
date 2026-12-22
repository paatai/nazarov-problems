Curated by Paata Ivanisvili

# Blind reconstruction B (level 1) — target `invariant-colouring-gap`, claims D1, D2, D3

Monday 21 December 2026, final version 15:55 PT. Read: the brief, `targets/ROLES.md`, the paper `paper/invariant-colouring-gap/main.tex` ("the paper"), and the literature listed in Section 3. Nothing else in the target folder was opened.

## 0. Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| **D1** periodic colourings of Cayley graphs | **VALID** | complete own proof (Theorem 1), self-contained. Γ is a free group of finite rank, Aut(G) = Γ, and the least number of colours of a periodic proper colouring is exactly K |
| **D2** paradoxical colouring rules | **VALID** | complete own proof (Theorem 2); the definitions were checked in both sources. Question 1 of arXiv:1805.10225 and Question 3 of arXiv:2211.05126 have a positive answer |
| **D3** literature | **VALID as far as a search can show** | no source for D1 or D2 found; the qualitative part of D2 follows from [Fer] with k = 3 |

**Corrections to the statements: none is necessary.** Useful precisions:

1. D1 holds with Aut(G) = Γ, with "exactly K" instead of "at least K", and for all pairs 3 ≤ k ≤ K in place of (3, K) (Remark 1.8).
2. In D2 the invariance of the algebra (measurability of the maps x ↦ sx for the extended measure) is essential and must stay in the statement. If one only asks ν(sA) = ν(A) when A and sA both happen to lie in the domain of ν, the rule is *not* paradoxical (Remark 2.5).
3. On standard probability spaces D2 is sharp for every action: the rule with k colours is paradoxical if and only if χ(Γ,S) ≤ k < χ_inv(Γ,S) (Theorem 3). So for almost everywhere free actions on standard spaces the question of Simon and Tomkowicz is equivalent to the question of Lyons and Schramm.
4. D2 says nothing about colourings from lists that vary from point to point, and nothing about the other questions in the two papers (Section 2.4).

Conventions as in the paper: g ~ gs, Γ acts by left multiplication, [k] = {1,…,k}, (γ·f)(g) = f(γ^{-1}g).

---

## 1. Claim D1

**Theorem 1.** For every K ≥ 3 there are a free group Γ of finite rank and a finite symmetric generating set S ∌ 1 of Γ such that G = Cay(Γ, S) has the following properties.
(i) Every automorphism of the graph G is a left multiplication, so Aut(G) = Γ.
(ii) χ(G) = 3.
(iii) G has a periodic proper colouring with K colours, and every periodic proper colouring of G uses at least K colours.

### 1.1 The base set S_0
Let F_2 be free on a, b and
s_{δ,j} = a^{-δ²} b^{Kj} a^{δ²+δ} (2 ≤ δ ≤ K−1, 1 ≤ j ≤ K³), S_0 = {a^{±1}} ∪ {s_{δ,j}^{±1}}, Γ_0 = ⟨S_0⟩ ≤ F_2.
This is the set S_{3,K} of the paper without b^{±1}, b^{±2}. Γ_0 is free (it is ⟨a, b^K⟩).

**(B1)** S_0 consists of 2d different elements s_1^{±1},…,s_d^{±1}, d = 1 + (K−2)K³, by uniqueness of reduced words. None of them is 1 or an involution.

**(B2)** χ(Γ_0, S_0) ≤ 3. This follows from χ(F_2, S_{3,K}) = 3 (Theorem 3.1 of the paper) by restriction to Γ_0. Here is a direct proof. Put β = b^K. Then Γ_0 is free on a, β, and s_{δ,j} = a^{-δ²}β^j a^{δ²+δ}. A map f is a proper colouring if (1) f(g) ≠ f(ga) for all g, and (2) f(hβ^i a^{δ²}) ≠ f(hβ^{i'} a^{δ²+δ}) for all h ∈ Γ_0, 2 ≤ δ ≤ K−1 and i ≠ i'. (For the edges g ~ gs_{δ,j} write g = hβ^i a^{δ²}, i' = i+j.) Colour ⟨a⟩ alternately with two colours. Every other left coset of ⟨a⟩ is uβ^i⟨a⟩ for exactly one i ≠ 0 and one u that is 1 or whose reduced word ends with a^{±1}. Colour these cosets by induction on the number of β-syllables. When u⟨a⟩ has been coloured, let x_δ = f(ua^{δ²}), y_δ = f(ua^{δ²+δ}), and choose colours p_δ ≠ q_δ with p_δ ≠ y_δ and q_δ ≠ x_δ: if x_δ ≠ y_δ take p_δ = x_δ, q_δ = y_δ, otherwise two colours different from x_δ. For all i ≠ 0 put f(uβ^i a^{δ²}) = p_δ and f(uβ^i a^{δ²+δ}) = q_δ, and extend f to uβ^i⟨a⟩ such that (1) holds. This is possible: the places 4 < 6 < 9 < 12 < 16 < … have distances at least 2, and a path with coloured ends and at least one inner vertex can be completed with three colours. Every h is uβ^e with such a u, so (2) for h follows from (2) for u, and there it says q_δ ≠ x_δ (i = 0), p_δ ≠ y_δ (i' = 0) or p_δ ≠ q_δ (otherwise).

**(B3)** χ_inv(Γ_0, S_0) ≥ K. Suppose that f is an invariant random proper colouring with K−1 colours. Let 2 ≤ δ ≤ K−1, β = a^{-δ²}b^K a^{δ²}, v = a^δ. Then β^j v = s_{δ,j} ∈ S_0 for 1 ≤ j ≤ K³. Fix g and let I be the set of all i ∈ {0,…,K³} with f(gβ^i) = f(gβ^i v). If i < i' are in I, then f(gβ^i) ≠ f(gβ^i·β^{i'−i}v) = f(gβ^{i'}v) = f(gβ^{i'}). So |I| ≤ K−1. By invariance all events i ∈ I have the same probability, so P(f(g) = f(ga^δ)) ≤ (K−1)/(K³+1) < 1/K². For δ = 1 this probability is 0. Hence two of the K points 1, a, …, a^{K−1} have the same colour with probability less than (K(K−1)/2)/K² < 1/2. With K−1 colours this probability is 1, a contradiction.

**(B4)** Let π_0 : Γ_0 → Z/K be the restriction of the homomorphism F_2 → Z/K with a, b ↦ 1. Then π_0(a) = 1 and π_0(s_{δ,j}) = −δ² + Kj + δ² + δ = δ ≠ 0. So 0 ∉ π_0(S_0).

**(B5)** *Cay(Γ_0, S_0) has no triangles*, that is, xyz ≠ 1 for all x, y, z ∈ S_0. Every element of S_0 ∖ {a^{±1}} has the form a^p b^n a^q with n ≠ 0 and either (p,q) = (−δ², δ²+δ), n > 0 ("type +") or (p,q) = (−δ²−δ, δ²), n < 0 ("type −"). The numbers δ² and δ²+δ, δ ≥ 2, are pairwise different (4 < 6 < 9 < 12 < 16 < …). Let xyz = 1 and let N be the number of factors different from a^{±1}.
- N = 0: xyz is an odd power of a. N = 1: xyz has exactly one b-syllable. Both are impossible.
- N = 2: after a cyclic permutation x = a^e, e = ±1, and y = a^{−e}z^{-1}. Both y and z^{-1} are of the form above, with the same n and q, but with values of p that differ by 1. The sign of n gives the type, and then q gives δ. So p is determined by n and q, a contradiction.
- N = 3: xy = z^{-1} has exactly one b-syllable. With x = a^p b^n a^q and y = a^{p'} b^{n'} a^{q'} this forces q = −p'. As q ∈ {δ²+δ (type +), δ² (type −)} and −p' ∈ {δ'² (type +), δ'²+δ' (type −)}, the elements x and y have different types and δ = δ', so q' = −p. Hence xy = a^p b^{n+n'} a^{−p}. But z^{-1} = a^{p''}b^{n''}a^{q''} has p''+q'' = ±δ'' ≠ 0, a contradiction.

### 1.2 The gadgets
For n ≥ 5 let R_n be the graph with the vertices v_0,…,v_n, w and the edges v_iv_{i+1} (0 ≤ i < n), v_iv_{i+2} (0 ≤ i ≤ n−2), wv_0, wv_2.

- *Triangles.* They are {v_i, v_{i+1}, v_{i+2}} for 0 ≤ i ≤ n−2 and {w, v_0, v_2}. Consecutive ones share an edge, and the last one shares v_0v_2 with the first one. So any two triangles are joined by a chain of triangles in which neighbours share an edge. Every edge of R_n lies in a triangle.
- *Colours.* v_i ↦ i mod 3, w ↦ 1 is a proper 3-colouring.
- *No automorphisms.* The degrees are w: 2, v_0: 3, v_1: 3, v_2: 5, v_i: 4 (3 ≤ i ≤ n−2), v_{n−1}: 3, v_n: 2. An automorphism fixes v_2, the only vertex of degree 5. It fixes w, the only vertex of degree 2 adjacent to v_2 (v_n is not adjacent to v_2, because n ≥ 5). It fixes v_0, the other neighbour of w, then v_1, the third neighbour of v_0. If v_0,…,v_i, w are fixed and 2 ≤ i < n, then v_{i+1} is the only remaining neighbour of v_{i−1}, so it is fixed. So the automorphism is the identity.
- R_n has n+2 vertices, so R_n and R_{n'} are not isomorphic for n ≠ n'.

Let P_i = R_{i+4} for i = 1,…,d, with vertex set V_i. Let p_i, q_i be its vertices v_0, v_1 and W_i = V_i ∖ {p_i, q_i}. We use only: P_i is finite and 3-colourable, has no automorphism except the identity, P_1,…,P_d are pairwise non-isomorphic, p_iq_i is an edge, every edge lies in a triangle, there are no isolated vertices, and the triangles are connected through common edges.

### 1.3 The group and the generating set
Let W = W_1 ⊔ … ⊔ W_d, let F be the free group with basis {x_v : v ∈ W}, and Γ = Γ_0 * F, a free group of finite rank. Define ρ_i : V_i → Γ by ρ_i(p_i) = 1, ρ_i(q_i) = s_i, ρ_i(v) = x_v for v ∈ W_i, and
S = { ρ_i(v)^{-1} ρ_i(w) : 1 ≤ i ≤ d, vw an edge of P_i }.
S is finite and symmetric, S ⊃ S_0 (edge p_iq_i), and 1 ∉ S since ρ_i is injective. Since P_i is connected and ρ_i(p_i) = 1, ⟨S⟩ contains all ρ_i(v), so S generates Γ. Let G = Cay(Γ, S).

For h ∈ Γ and 1 ≤ i ≤ d the *piece* (h,i) is the copy of P_i in G given by the injective map v ↦ hρ_i(v). Every edge {g, gs} of G is an edge of a piece: if s = ρ_i(v)^{-1}ρ_i(w), take h = gρ_i(v)^{-1}.

### 1.4 Structure of G
**(S1)** *Two different points g, g' of Γ lie together in at most one piece.* If g = hρ_i(v), g' = hρ_i(w), then g^{-1}g' = ρ_i(v)^{-1}ρ_i(w) is one of
s_i, s_i^{-1}, x_w, x_v^{-1}, s_i^{-1}x_w, x_v^{-1}s_i, x_v^{-1}x_w (v ≠ w in W_i).
These are normal forms in the free product Γ_0 * F, and different triples (i,v,w) give different elements; here we use that s_1^{±1},…,s_d^{±1} are 2d different elements and that v ∈ W determines i. So g^{-1}g' determines (i,v,w), and then h = gρ_i(v)^{-1}.

**(S2)** *The tree.* Let T_0 be the graph whose vertices are the cosets gΓ_0, with one edge e(h,v) between hΓ_0 and hx_vΓ_0 for each (h,v) ∈ Γ × W. **T_0 is a tree.** It is connected, because Γ_0 and the x_v generate Γ. Consider a walk with n ≥ 1 edges in which consecutive edges are different, starting at g_0Γ_0. If e(h,v) is traversed from hΓ_0 to hx_vΓ_0 and the current representative is g_{j−1} ∈ hΓ_0, write h = g_{j−1}a_j and g_j = hx_v = g_{j−1}a_jx_v; in the other direction hx_v = g_{j−1}a_j and g_j = h = g_{j−1}a_jx_v^{-1}, always with a_j ∈ Γ_0. So the walk ends in g_nΓ_0 with g_0^{-1}g_n = a_1x_{v_1}^{ε_1}a_2x_{v_2}^{ε_2}⋯a_nx_{v_n}^{ε_n}. If a_{j+1} = 1, v_{j+1} = v_j and ε_{j+1} = −ε_j, then the (j+1)-st edge is the j-th edge, which is excluded. So this word is reduced and contains a letter x^{±1}; by the normal form theorem for free products it is not in Γ_0. So the walk is not closed.

The piece (h,i) has its vertices h, hs_i in hΓ_0 and the vertex hx_v in hx_vΓ_0, v ∈ W_i. These cosets are pairwise different and form a star in T_0 with centre hΓ_0 and with the edges e(h,v), v ∈ W_i. Different pieces have stars without common edges, and the stars cover all edges of T_0.

**(S3)** *Every triangle of G is a triangle of a piece.* Let g_1, g_2, g_3 be pairwise adjacent. If they lie in one coset gΓ_0, then g_1^{-1}g_2, g_2^{-1}g_3, g_3^{-1}g_1 ∈ S ∩ Γ_0 = S_0 (see the list in (S1)), which contradicts (B5). Otherwise some edge e of T_0 separates two of the three cosets g_jΓ_0. It then separates exactly two of the three pairs, so e lies on the T_0-geodesics that belong to two sides of the triangle. A side that is an edge of the piece (h,i) has its two cosets in the star of (h,i), so its geodesic uses only edges of this star. Since e is in only one star, two sides of the triangle are edges of the same piece (h,i). So g_1, g_2, g_3 are vertices of (h,i). The third side is an edge of some piece, and by (S1) this piece is (h,i).

### 1.5 The automorphism group is Γ
Call two triangles of G equivalent if they are joined by a chain of triangles in which neighbours share an edge. Triangles that share an edge lie in the same piece by (S3) and (S1), and all triangles of one piece are equivalent by 1.2. So the equivalence classes correspond to the pieces, and the union of the triangles in the class of (h,i) is the graph hρ_i(P_i).

Let θ ∈ Aut(G). It permutes the equivalence classes. So for every (h,i) there is (h',i') such that θ maps the graph hρ_i(P_i) isomorphically onto h'ρ_{i'}(P_{i'}). As P_1,…,P_d are pairwise non-isomorphic and have no non-trivial automorphisms, i' = i and θ(hρ_i(v)) = h'ρ_i(v) for all v ∈ V_i. With v = p_i we get h' = θ(h). Hence
θ(h y) = θ(h) y for all h ∈ Γ and all y in Y = {ρ_i(v) : 1 ≤ i ≤ d, v ∈ V_i}.
Replacing h by hy^{-1} we get the same for y^{-1}. Since Y generates Γ, θ(h) = θ(1)h for all h. This proves (i).

### 1.6 The chromatic number is 3
G contains triangles, so χ(G) ≥ 3. For the upper bound fix a proper 3-colouring c_0 of Cay(Γ_0, S_0) and proper 3-colourings κ_i of P_i.

Let T be the bipartite graph whose vertices are the cosets gΓ_0 and the pieces, where a piece is joined to the cosets that it meets. T is connected, because T_0 is. T has no cycle: in a cycle C_1,(h_1,i_1),C_2,…,(h_n,i_n),C_1, n ≥ 2, replace every step C_j,(h_j,i_j),C_{j+1} by the path (one or two edges) from C_j to C_{j+1} in the star of (h_j,i_j). The stars have no common edges, so we get a closed walk of positive length in T_0 that uses no edge twice; this is impossible in a tree. So T is a tree.

Define f : Γ → [3] first on the coset Γ_0 by f = c_0, and then on the cosets in the order of their distance from Γ_0 in T, such that f(g) ≠ f(gs) for s ∈ S_0 on every coset and such that f is a proper colouring on every piece. Let (h,i) be a piece whose parent C in T has been coloured. The coloured vertices of the piece are h and hs_i, which have different colours, if C = hΓ_0, and one vertex hx_v if C = hx_vΓ_0. So there is a permutation τ of [3] such that τκ_i(v) is the given colour of hρ_i(v) for these vertices. Put f(hρ_i(v)) = τκ_i(v) for all v ∈ V_i. Now let C' be another coset that meets the piece. Either C' = hx_wΓ_0, and exactly one vertex g = hx_w of C' has got a colour, or C' = hΓ_0, and exactly the vertices g = h and gs_i have got colours, which are different because p_iq_i is an edge of P_i. In both cases there is a permutation τ' of [3] such that f(gγ) = τ'c_0(γ), γ ∈ Γ_0, extends these colours. Since T is a tree, every coset different from Γ_0 has exactly one parent piece, and there are no conflicts. Every edge of G lies in a piece, so f is a proper 3-colouring of G. This proves (ii).

### 1.7 Periodic colourings
*A periodic proper colouring with K colours.* Since P_i is 3-colourable, K ≥ 3 and π_0(s_i) ≠ 0, there is a proper colouring κ'_i : V_i → Z/K of P_i with κ'_i(p_i) = 0 and κ'_i(q_i) = π_0(s_i) (use these two colours and one more). Let π : Γ → Z/K be the homomorphism with π = π_0 on Γ_0 and π(x_v) = κ'_i(v) for v ∈ W_i. Then π(ρ_i(v)) = κ'_i(v) for all v ∈ V_i, so π(ρ_i(v)^{-1}ρ_i(w)) = κ'_i(w) − κ'_i(v) ≠ 0 for every edge vw of P_i. So 0 ∉ π(S), and g ↦ π(g) is a proper colouring of G with K colours. It is preserved by left multiplication by ker π, which has index at most K. So it is periodic.

*Lower bound.* Let c be a periodic proper colouring of G with r colours, and let H be the group of all automorphisms of G that preserve c. By (i) H is a subgroup of Γ acting by left multiplication, and its orbits are the cosets Hg. There are finitely many, so H has finite index. Let Hu be a uniformly distributed random element of H\Γ and f(g) = c(ug); this is well defined, since c(hug) = c(ug) for h ∈ H. Since ug ~ ugs, f is a proper colouring. For γ ∈ Γ we have f(γ^{-1}g) = c(uγ^{-1}g), and Huγ^{-1} is uniformly distributed, so f is invariant. Its restriction to Γ_0 is an invariant random proper colouring of Cay(Γ_0, S_0), as S_0 ⊂ S. By (B3) r ≥ K. This proves (iii) and Theorem 1. ∎

So Theorem 1.6 of the paper holds with Cayley graphs, and question (4) in Section 10 of the paper has a positive answer.

### 1.8 Remarks
**Degenerate cases.** For K = 3 the lower bound is trivial, and the construction still works (S_0 = {a^{±1}} ∪ {s_{2,j}^{±1}}). Γ is torsion-free, so there are no elements of order 2. There are no extra automorphisms. The control of Aut(G) is needed: a cocompact closed subgroup H of a non-discrete group Aut(G) can be non-unimodular (for a regular tree, the stabilizer of an end), and then the averaging in 1.7 is not available. The condition n ≥ 5 in 1.2 is needed, since R_4 has a non-trivial automorphism.

**All pairs.** *For all integers 3 ≤ k ≤ K there are a free group Γ of finite rank and a finite symmetric generating set S ∌ 1 such that Aut(G) = Γ, χ(G) = k, and the least number of colours of a periodic proper colouring of G is K.* For k = 3 this is Theorem 1. For k ≥ 4 replace P_i by the graph R^k_n, n = 2k+i: vertices v_0,…,v_n, w; v_i ~ v_j if 0 < |i−j| ≤ k−1; w ~ v_0, v_2. Every edge lies in a triangle. The triangles are connected through common edges, because every triangle without w lies in a clique Q_j = {v_j,…,v_{j+k−1}}, Q_j ∩ Q_{j+1} contains an edge, and the triangle {w, v_0, v_2} shares the edge v_0v_2 with Q_0. χ(R^k_n) = k (colours i mod k, and w ↦ 1). An automorphism fixes w, the only vertex of degree 2. In R^k_n − w the vertices of degree k−1 are v_0 and v_n, and only v_0 is adjacent to w, so v_0 is fixed. Its neighbours v_1,…,v_{k−1} have the different degrees k,…,2k−2 in R^k_n − w, so they are fixed. Then v_{j+1}, j ≥ k−1, is the only neighbour of v_{j−k+2} that is not among v_0,…,v_j, so it is fixed by induction. So the properties listed at the end of 1.2 hold with "k-colourable" instead of "3-colourable". In 1.6 use [k] instead of [3], and in 1.7 a k-subset of Z/K that contains 0 and π_0(s_i). Then χ(G) = k, since P_1 contains a k-clique, and the rest does not change.

**More general statement.** Sections 1.2–1.6 prove: if d ≥ 1, S_0 = {s_1^{±1},…,s_d^{±1}} generates Γ_0, has 2d different elements, 1 ∉ S_0, and Cay(Γ_0, S_0) is triangle-free, then there are a free group F of finite rank and a finite symmetric generating set S ⊃ S_0 of Γ_0 * F with Aut(Cay(Γ_0*F, S)) = Γ_0 * F and χ(Γ_0*F, S) = max(3, χ(Γ_0, S_0)).

---

## 2. Claim D2

### 2.1 Definitions of Simon and Tomkowicz (checked in the sources)
(X, 𝓕, m) is a probability space. arXiv:2211.05126, Section 2 (and arXiv:1805.10225, Section 2, with small differences):

- An *admissible relation* R ⊂ X × X: every x has finitely many descendants x_1,…,x_n, and R is irreflexive for almost all x.
- A *colouring rule* with colour set A is F : X × A^n → 2^A with measurable graph, such that x ↦ x_i are measure preserving. It has *rank one* if all sets F(x,b) are non-empty; it is *stationary* if F(x,b) depends only on b. (In the 2018 paper a rule of rank n is a collection of n rules of rank one.)
- c : X → A *satisfies* F if c(x) ∈ F(x, c(x_1),…,c(x_n)) for m-almost all x. F is *non-contradictory* if some c satisfies it.
- F is *paradoxical* if it is non-contradictory "and for every finitely additive extension μ of m for which the descendants are still measure preserving there is no colouring c of the space satisfying the colouring rule almost everywhere such that c is a μ measurable function".
- 1805.10225, Question 1: "Given any probability space X and a finitely generated measure preserving group G acting on X, let P be the colouring rule that requires only that the colouring must be proper. Is there such an X and G such that the rule P is paradoxical?"
- 2211.05126, Question 3: the same for "the *stationary* colouring rule that requires only that the colouring must be proper, where adjacency is defined through the Cayley graph using the finitely many generators", "with finitely many colours". The authors add that their first instinct is that such a rule cannot be paradoxical.

The domain of μ is not named in the definition. "Measure preserving" includes that T^{-1}A is in the domain of μ for every A in it. This agrees with their text: in both introductions the extensions are called G-invariant, and in Section 3 of the 2022 paper they live on the G-invariant σ-algebra generated by the Borel sets and the colour classes. If S is symmetric and generates Γ, the condition for the descendants sx, s ∈ S, says exactly: the domain is a Γ-invariant algebra 𝒜 ⊃ 𝓕 and μ is Γ-invariant. This is the form used in D2.

The proper colouring rule with k colours is F(x,b) = [k] ∖ {b_s : s ∈ S}, with the descendants sx, s ∈ S. It does not depend on x, so it is stationary and its graph is measurable. The relation is admissible if the action is free almost everywhere, because 1 ∉ S. As k ≥ χ(Γ,S) ≥ 2, it is the intersection of the rank one rules [k] ∖ {b_s}, s ∈ S. The rule has rank one only for k > |S|. On a free orbit x ~ sx is the graph gx₀ ~ sgx₀, which is isomorphic to Cay(Γ,S) by gx₀ ↦ g^{-1}.

### 2.2 Theorem and proof
**Theorem 2.** Let S ∌ 1 be a finite symmetric generating set of Γ, let χ(Γ,S) ≤ k < χ_inv(Γ,S), and let Γ act on a probability space (X, 𝓕, μ) by measure preserving maps, freely almost everywhere.
(a) There is c : X → [k] with c(sx) ≠ c(x) for almost all x and all s ∈ S.
(b) Let ν be a finitely additive Γ-invariant probability measure on a Γ-invariant algebra 𝒜 ⊃ 𝓕 with ν = μ on 𝓕. Then no c as in (a) has all its colour classes in 𝒜.
So the proper colouring rule with k colours is stationary and paradoxical.

*Proof.* (a) Γ is countable. So there is a Γ-invariant null set N_0 ∈ 𝓕 such that Γ acts freely on X_0 = X ∖ N_0. Choose a point z in every orbit in X_0 (axiom of choice), and let f : Γ → [k] be a proper colouring of Cay(Γ,S). Put c(gz) = f(g^{-1}) and c = 1 on N_0. For s ∈ S we have c(sgz) = f(g^{-1}s^{-1}) ≠ f(g^{-1}) = c(gz), because g^{-1} and g^{-1}s^{-1} are adjacent.

(b) Suppose that all c^{-1}(i) belong to 𝒜. For a finite set E ⊂ Γ and p : E → [k] put
B_p = {x : c(g^{-1}x) = p(g) for all g ∈ E} = ⋂_{g∈E} g·c^{-1}(p(g)) ∈ 𝒜.
For E ⊂ E' the set B_p is the disjoint union of the sets B_{p'}, p' : E' → [k], p'|_E = p. So the numbers ν(B_p) are consistent, and by Kolmogorov's extension theorem there is a random map f : Γ → [k] with P(f|_E = p) = ν(B_p) for all E, p. (Only finite additivity of ν is used.)

*Invariance.* For γ ∈ Γ, P(f(γ^{-1}g) = p(g) for g ∈ E) = ν({x : c(g^{-1}γx) = p(g) for g ∈ E}) = ν(γ^{-1}B_p) = ν(B_p). So γ·f and f have the same finite-dimensional distributions.

*Properness.* Let s ∈ S. The set E_s = {x : c(s^{-1}x) = c(x)} = ⋃_i (c^{-1}(i) ∩ s·c^{-1}(i)) belongs to 𝒜, and it is contained in a set N ∈ 𝓕 with μ(N) = 0. So P(f(1) = f(s)) = ν(E_s) ≤ ν(N) = μ(N) = 0. By invariance P(f(g) = f(gs)) = 0 for all g ∈ Γ, s ∈ S, and these are countably many events.

So f is an invariant random proper k-colouring, in contradiction to k < χ_inv(Γ,S). By (a) the rule is non-contradictory, by (b) and 2.1 it is paradoxical. ∎

### 2.3 The answer to their question
Take Γ = F_2, S = S_{3,K} (Theorem 3.1 of the paper: χ = 3, χ_inv = K), any k with 3 ≤ k < K, and any measure preserving action of F_2 that is free almost everywhere, for example X = {0,1}^{F_2} with the product measure. For the shift, {x : γx = x}, γ ≠ 1, is a null set, because infinitely many disjoint pairs of coordinates {g, γ^{-1}g} have to agree. By Theorem 2 the rule is paradoxical. So **the answer to Question 1 (2018) and to Question 3 (2022) is yes**, for the group F_2, for every measure preserving action that is free almost everywhere, and for arbitrarily long intervals of numbers of colours. With 3 colours one can take 16 generators of F_2 (Theorem 8.2 of the paper) or the 7 generators of the group in [Fer]. On a standard space the rule with k ≥ χ_inv(Γ,S) colours, in particular with |S|+1 colours, is not paradoxical (Theorem 3). So in Question 1 the number of colours has to be a part of the rule.

### 2.4 What is and what is not answered
- Answered: Question 1 of arXiv:1805.10225 and Question 3 of arXiv:2211.05126. The numbering changed between the two papers: Question 1 of the 2022 paper is a different question.
- *Lists.* Section 5.2 of the 2022 paper treats "proper list colouring": the list of allowed colours depends measurably on x. The authors prove that some list rule and some non-stationary proper colouring rule are paradoxical; neither paper asks a question about lists. D2 is the case of the constant list [k], which is the stationary case asked for in Question 3. D2 does not extend to variable lists of k colours without further conditions: if the lists L(x) and L(sx) are disjoint for all s ∈ S (on a standard space such measurable lists exist, by a Borel proper colouring of the free part with |S|+1 colours), then every measurable choice c(x) ∈ L(x) is a proper list colouring.
- Not answered: Questions 2–8 of the 2018 paper and Questions 1, 2 and 4–9 of the 2022 paper. For Question 2 (2022: is one single colour class non-measurable for all extensions?) Theorem 2 shows only that for every extension some class is non-measurable. For Question 7 (2022: positive deficiency?) the answer is yes for the rules of Theorem 2, but this is not the general question: if colourings c_n, measurable for invariant extensions ν_n, satisfy the rule on X_n ∈ 𝓕 with μ(X_n) → 1, then the laws of 2.2 satisfy P_n(f(1) = f(s)) ≤ 1 − μ(X_n), and a weak-* limit is the law of an invariant random proper k-colouring.
- D2 does not claim the stronger property "superparadoxical" of the 2022 paper (no invariant finitely additive measure at all, extending m or not). It fails on the shift {0,1}^Γ: another product measure lives on an invariant m-null Borel set (different ergodic invariant measures are mutually singular), and on this set c may be constant, because the rule has to hold only m-almost everywhere.

### 2.5 The invariance of the algebra is essential
*Remark.* Let Γ be infinite, (X,𝓕,m) standard, the action free almost everywhere and k ≥ max(3, χ(Γ,S)). Then there are c as in Theorem 2(a), an algebra 𝒜' ⊃ 𝓕 with all c^{-1}(i) ∈ 𝒜', and a finitely additive probability measure ν' on 𝒜' that extends m, such that ν'(sA) = ν'(A) whenever s ∈ S and A, sA ∈ 𝒜'. So D2 would be false for this weaker notion of extension.
*Proof.* Let 𝓕 be the Borel σ-algebra. m has no atoms on the free part X_0 (an atom would have infinitely many translates of the same mass), so Borel sets Y ⊂ X_0 with m(Y) > 0 have the cardinality 𝔠 of the continuum. There are at most 𝔠 quadruples (Y,s,i,j) with such Y, s ∈ S and i ≠ j in [k]. By transfinite recursion of length at most 𝔠 choose for each of them a point x ∈ Y in a new orbit (at every step fewer than 𝔠 points lie in the orbits used before) and colour its orbit properly with c(x) = i and c(sx) = j; this is possible after a permutation of the colours, because x and sx are adjacent. Colour the other orbits properly. Let 𝒜' be the algebra of all sets A = ⋃_i (B_i ∩ c^{-1}(i)), B_i ∈ 𝓕, and ν'(A) = (1/k) Σ_i m(B_i). This is well defined, additive and extends m, because every c^{-1}(i) meets every set of positive measure. Let A and sA = ⋃_j (B'_j ∩ c^{-1}(j)) be in 𝒜'. For i ≠ j the Borel set {x : not (x ∈ B_i ⇔ sx ∈ B'_j)} contains no x with c(x) = i, c(sx) = j, so it is a null set. As k ≥ 3, all B_i and all s^{-1}B'_j are equal up to null sets, so ν'(sA) = ν'(A). ∎

### 2.6 A converse on standard spaces
**Theorem 3.** Let Γ be infinite, let S ∌ 1 be a finite symmetric generating set, and let Γ act on a standard probability space (X,𝓕,m) by measure preserving maps, freely almost everywhere. The proper colouring rule with k colours is contradictory for k < χ(Γ,S), paradoxical for χ(Γ,S) ≤ k < χ_inv(Γ,S), and for k ≥ χ_inv(Γ,S) it is satisfied by a colouring that is measurable with respect to a countably additive Γ-invariant extension of m. In particular it does not depend on the action whether the rule is paradoxical.

*Proof.* If c satisfies the rule almost everywhere, then it is proper on almost every orbit, and an orbit in the free part is isomorphic to Cay(Γ,S). This gives the first statement; the second one is Theorem 2. Let k ≥ χ_inv(Γ,S), let λ be the law of an invariant random proper k-colouring on Ω = [k]^Γ, and let X_0 be the free part, an invariant Borel set of measure 1. An atom of m in X_0 would have infinitely many translates of the same mass, so there are none. Let (B_α)_{α<𝔠} be an enumeration of the Borel sets B ⊂ X_0 × Ω with (m×λ)(B) > 0. By transfinite recursion choose (x_α, f_α) ∈ B_α such that f_α is a proper colouring and the orbits Γx_α are pairwise different. This is possible: by Fubini the Borel set of all x with λ({f : (x,f) ∈ B_α}) > 0 has positive measure, hence cardinality 𝔠, while fewer than 𝔠 points lie in the orbits used before; and λ-almost every f is proper. Put c(g^{-1}x_α) = f_α(g), colour the other orbits in X_0 properly, and let c = 1 on X ∖ X_0. For x ∈ X_0 let f_x(g) = c(g^{-1}x) and Φ(x) = (x, f_x) ∈ X_0 × Ω. Then f_{x_α} = f_α, so Φ(X_0) meets every Borel set of positive measure. Moreover Φ(γx) = γΦ(x), because f_{γx}(g) = c(g^{-1}γx) = f_x(γ^{-1}g). On the Γ-invariant σ-algebra of the sets Φ^{-1}(B), B ⊂ X_0 × Ω Borel, put ν(Φ^{-1}(B)) = (m×λ)(B). This is well defined and countably additive: if Φ^{-1}(B) and Φ^{-1}(B') are equal (disjoint), then B Δ B' (B ∩ B') does not meet Φ(X_0), so it is a null set. ν is Γ-invariant, since m×λ is. It extends m (take B = A × Ω), and c^{-1}(i) ∩ X_0 = Φ^{-1}({(x,f) : f(1) = i}). Extend ν by 0 to subsets of X ∖ X_0. ∎

So on standard spaces the interval χ(Γ,S) ≤ k < χ_inv(Γ,S) in D2 cannot be enlarged. For example, if S consists of a basis of a free group and its inverses, then χ = χ_inv = 2 and the rule is not paradoxical for any k. The choice of the generating set matters.

---

## 3. Claim D3 (literature)
Searches on 21 December 2026: arXiv (by author, by title and abstract), OpenAlex (works citing arXiv:2411.01951, 1805.10225, 2211.05126, the 2023 paper of Simon and Tomkowicz, and [Fer]), and web searches for the statements. A search cannot prove that a result is new.

**D1.** *Not found in print.*
- arXiv:2411.01951v3 (Combin. Theory 5 (2025), no. 4, #5): Problem 4.6 (χ(G) colours for periodic colourings?) is answered negatively there by a quasi-transitive graph with χ = 3 that needs 4 colours. Remark 4.7 gives χ = 3k and at least 4k colours. Problem 4.9 (is there any function f?) is stated as open "even for f(x) = (4/3)x + 1". The graphs of Section 4 are not presented as Cayley graphs. Cayley graphs occur in Section 3 as examples without any periodic proper colouring, by graphical regular representations (Leemann and de la Salle); this is a different statement. Lemma 2.5 there (for a graphical regular representation, periodic = finite index) is the easy fact used in 1.7.
- The theorems on graphical regular representations of infinite groups (Leemann–de la Salle; arXiv:2610.01049) give Aut = Γ for some S, but no control of χ, so they do not imply D1.
- arXiv:2604.22705 (periodic colourings of planar one-ended graphs) constructs colourings and asks for a uniform number of colours (its Problem 6.2). It has no lower bounds of this kind. OpenAlex lists one citing work of 2411.01951, on tilings, not related.

**D2.** *Not found in print.* arXiv lists no later paper of Simon and Tomkowicz on this question. OpenAlex lists only two works citing arXiv:2211.05126 (both by the same authors, on continuous rules) and none citing arXiv:1805.10225. Abstracts of talks from 2023–2025 announce proper colouring with 17 colours for a graph defined by a Borel equivalence relation; this is the non-stationary example of the 2022 paper. The proof of D2 from "χ < χ_inv" is short and of a known kind (compare Section 6.7 of the Kechris–Marks survey for countably additive measures); the new input is a Cayley graph with χ < χ_inv.

**[Fer].** The preprint (12 October 2026, unrefereed) states χ = 3 and χ_inv = 4 for Γ = (⟨a⟩ * V) × ⟨t⟩, a^5 = t² = 1, V = {1,b,c,bc} ≅ C_2 × C_2, and S = {a^{±1}, a^{±1}t, bt, ct, bct}. I checked χ = 3 < χ_inv: with q = P(f(g) = f(gt)), an invariant random proper 3-colouring would have 5q ≥ 4, because the colour sets of the pairs {a^i, a^it} are disjoint for consecutive i, so each colour is in at most two of these five sets; and 4q ≤ 1, because f(v) ≠ f(wt) for v ≠ w in V, so f(v) = f(vt) for at most one v. A 3-colouring exists: every colouring of a pair {g, gt} extends to the two finite cosets that contain it, namely (x,x) to the pairs x,y,x,y,z and (x,y) to the pairs (x,y),z,x,y,z on ⟨a,t⟩, and (x,x) to (x,x),(y,z),(y,z),(y,z) and (x,y) to (x,y) four times on V × ⟨t⟩; then one follows the tree of cosets. By Theorem 2 with k = 3 the proper colouring rule with three colours is paradoxical for this group. So the bare positive answer to the question does follow from [Fer], for one group with torsion and only for k = 3. The preprint mentions neither paradoxical colouring rules nor periodic colourings. Not contained in it: torsion-free groups, more than one admissible k, arbitrarily large k.

**Suggested wording.** "As far as we know" for both D1 and D2, and credit to [Fer] for the qualitative answer in D2, as in the brief.

---

## 4. Checks by computer (sanity checks, not part of the proofs)
Folder `code_blind_B/`. In the code S_0 is written in the basis a, β = b^K of Γ_0 (β is called b there).
- `check_D1.py` (output in `output_check_D1.txt`): R_n has only the trivial automorphism for 5 ≤ n ≤ 40. For K = 3 with the full set S_0 (28 generator pairs, rank of Γ 520, |S| = 2128) and for a truncated set with K = 4: S_0 has no triangle, the elements in (S1) are pairwise different, and the triangles of G at the vertex 1 are exactly those of the pieces. For K = 3 the triangle classes at 1, computed from the graph alone, are 574 rigid and pairwise non-isomorphic rooted graphs, so an automorphism that fixes 1 fixes all neighbours of 1. The recursive 3-colouring of 1.6 had no violated edge among 40000 random edges.
- `check_pairs.py` (output in `output_check_pairs.txt`): the gadgets R^k_n for 4 ≤ k ≤ 7 and small instances of the remark on all pairs.
