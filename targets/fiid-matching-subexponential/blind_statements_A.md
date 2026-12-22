Curated by Paata Ivanisvili

# Statements only — perfect matchings in graphings of subexponential growth (problem N196)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- **Graphs** are simple (no loops, no multiple edges) and locally finite. G is *vertex-transitive* if its automorphism group acts transitively on the vertex set V(G). B_n(o) is the ball of radius n around o in the graph metric.
- An infinite connected graph G is *one-ended* if for every finite F ⊂ V(G) the graph G∖F has exactly one infinite connected component.
- An infinite connected vertex-transitive graph G has *subexponential growth* if |B_n(o)|^{1/n} → 1 as n → ∞.
- G is *bipartite* if it has no odd cycle.
- A **p.m.p. graphing** 𝒢 on a standard probability space (X, μ) is a Borel set 𝒢 ⊂ X×X that is symmetric and contains no pair (x,x), such that the degrees deg(x) = #{y : (x,y) ∈ 𝒢} are bounded, and such that for all Borel A, B ⊂ X
  ∫_A #{y ∈ B : (x,y) ∈ 𝒢} dμ(x) = ∫_B #{y ∈ A : (x,y) ∈ 𝒢} dμ(x).
  The *component* of x is the connected component of x in the graph (X, 𝒢), with the induced graph structure.
- A **measurable perfect matching** of 𝒢 is a symmetric Borel set M ⊂ 𝒢 such that for μ-almost every x ∈ X there is exactly one y with (x,y) ∈ M.
- Let Γ be an infinite finitely generated group and S a finite symmetric generating set, 1 ∉ S. Cay(Γ,S) has vertex set Γ and edges {g, gs}, g ∈ Γ, s ∈ S. Γ acts on it by left multiplication. Let (ω_g)_{g∈Γ} be independent and uniform on [0,1]. A **factor-of-IID (FIID) perfect matching** of Cay(Γ,S) is a measurable Γ-equivariant map ω ↦ M(ω) ⊂ E(Cay(Γ,S)), defined for almost every ω, such that M(ω) is almost surely a perfect matching.
- Γ is one-ended, or of subexponential growth, if Cay(Γ,S) is (this does not depend on S).

## Claims

**Theorem 1.** Let G be an infinite, connected, vertex-transitive graph which is one-ended, not bipartite, and of subexponential growth. Let 𝒢 be a p.m.p. graphing such that for μ-almost every x the component of x is isomorphic to G. Then 𝒢 has a measurable perfect matching.

**Corollary 2.** Let Γ be a finitely generated one-ended group of subexponential growth. Then for **every** finite symmetric generating set S (1 ∉ S) the Cayley graph Cay(Γ,S) has a factor-of-IID perfect matching. If Cay(Γ,S) is not bipartite, then moreover for every essentially free probability-measure-preserving action of Γ on a standard probability space the graph with edges {x, s·x}, s ∈ S, has a measurable perfect matching.

## Published theorems that may be used as black boxes

(None of them has to be used.)

1. The Gallai–Edmonds structure theorem for finite graphs: L. Lovász, M. D. Plummer, *Matching Theory*, North-Holland 1986, Theorem 3.2.1.
2. A Borel graph with all degrees at most Δ has a Borel proper colouring with Δ+1 colours: A. S. Kechris, S. Solecki, S. Todorcevic, *Borel chromatic numbers*, Adv. Math. 141 (1999) 1–44, Proposition 4.6.
3. E. Csóka, G. Lippner, *Invariant random matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017) 211–243, Section 2 (edge cuts of infinite vertex-transitive graphs).
4. W. Imrich, N. Seifter, *A note on the growth of transitive graphs*, Discrete Math. 73 (1989) 111–117: an infinite connected vertex-transitive graph has linearly bounded growth if and only if it has two ends.
5. For Corollary 2 only, in the bipartite case: M. Bowen, G. Kun, M. Sabok, *Perfect matchings in hyperfinite graphings*, arXiv:2106.01988, Theorem 1.4: a bipartite Cayley graph of an infinite finitely generated group Γ has an FIID perfect matching if and only if Γ is not a semidirect product ℤ⋉Δ with a finite normal subgroup Δ of odd order.

## Not claimed

- Nothing for graphs or groups of exponential growth, for two-ended graphs, or for graphs that are not vertex-transitive.
- No Borel perfect matching defined at every point, and no bound on the coding radius of the factor.
- Theorem 1 says nothing about bipartite G.
