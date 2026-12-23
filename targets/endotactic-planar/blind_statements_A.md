Curated by Paata Ivanisvili

# Statements only — endotactic systems with a two-dimensional stoichiometric subspace, and a siphon criterion (problems N199, N200, N201)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- A **network** 𝒩 in ℝ^d is a finite nonempty set of *reactions* r = (P_r, v_r) with *source* P_r ∈ ℝ^d and *reaction vector* v_r ∈ ℝ^d∖{0}; we also write P_r → P′_r with P′_r = P_r + v_r. The exponents are arbitrary real numbers. Its *stoichiometric subspace* is S = span{v_r}.
- **Variable rates.** Fix η ∈ (0,1). An admissible rate function is a measurable map κ = (κ_r): [0,∞) → [η, 1/η]^𝒩. The corresponding system on ℝ^d_{>0} is
  (∗) x′(t) = Σ_r κ_r(t) x(t)^{P_r} v_r, where x^P = ∏_i x_i^{P_i}.
  Solutions are locally absolutely continuous functions with values in ℝ^d_{>0} that satisfy (∗) for almost every t. For P_r, P′_r ∈ ℤ^d_{≥0} this is variable-rate mass-action kinetics, and constant κ gives mass-action kinetics.
- **Endotactic.** For w ∈ ℝ^d let 𝒩_w = {r : ⟨w, v_r⟩ ≠ 0} and, if 𝒩_w ≠ ∅, m_w = min{⟨w, P_r⟩ : r ∈ 𝒩_w}. 𝒩 is endotactic if for every w with 𝒩_w ≠ ∅ every reaction r ∈ 𝒩_w with ⟨w, P_r⟩ = m_w satisfies ⟨w, v_r⟩ > 0.
- 𝒩 is **weakly reversible** if in the directed graph with vertices P_r, P′_r (the *complexes*) and arrows P_r → P′_r every arrow lies on a directed cycle. The connected components of the undirected graph are the *linkage classes*. Weakly reversible networks are endotactic.
- A **positive class** is a set 𝒫 = (x⁰ + S) ∩ ℝ^d_{>0} with x⁰ ∈ ℝ^d_{>0}. Solutions stay in their class.
- The system is **permanent** on 𝒫 if there is a compact set K ⊂ 𝒫 such that every solution with x(0) ∈ 𝒫 exists for all t ≥ 0 and satisfies x(t) ∈ K for all sufficiently large t.
- For Theorem 3 all complexes lie in ℝ^d_{≥0}. For Z ⊂ {1,…,d}, Z ≠ ∅, let π_Z: ℝ^d → ℝ^Z be the coordinate projection. The projected network π_Z(𝒩) consists of the reactions π_Z(P_r) → π_Z(P′_r) with π_Z(P_r) ≠ π_Z(P′_r); its complexes and linkage classes are formed from these reactions only. Z is a **siphon** if every reaction P → P′ with P′_i > 0 for some i ∈ Z has P_j > 0 for some j ∈ Z. A siphon Z is **critical** if there is no vector c ∈ ℝ^d_{≥0}, c ≠ 0, with c ⊥ S and c_i = 0 for all i ∉ Z.

## Claims

**Theorem 1.** Let 𝒩 be an endotactic network in ℝ^d (any d ≥ 2, real exponents) with dim S = 2, let η ∈ (0,1), and let 𝒫 be a positive class. Then:
- (a) every compact subset of 𝒫 is contained in a compact convex polygon Q ⊂ 𝒫 that is forward invariant under (∗) for every admissible rate function;
- (b) there is a compact set K ⊂ 𝒫, depending only on 𝒩, η and 𝒫, such that for every admissible rate function every solution with x(0) ∈ 𝒫 exists for all t ≥ 0 and is in K for all t ≥ T, where T depends only on 𝒩, η, 𝒫 and on a compact subset of 𝒫 containing x(0).

In particular the system is permanent on every positive class, all its solutions are bounded, and lim inf_{t→∞} x_i(t) > 0 for all i.

**Theorem 2.** The same statements hold for endotactic networks with dim S = 1 (Q is then a compact segment).

**Theorem 3 (siphon criterion).** Let 𝒩 be a weakly reversible network with complexes in ℝ^d_{≥0}, η ∈ (0,1), κ an admissible rate function, and x: [0,∞) → ℝ^d_{>0} a **bounded** solution of (∗). Assume that for every critical siphon Z with dim π_Z(S) ≥ 3 and every w ∈ ℝ^Z with all coordinates positive, the set of complexes Q of π_Z(𝒩) at which ⟨w, Q⟩ is minimal is **not** a union of linkage classes of π_Z(𝒩). Then lim inf_{t→∞} x_i(t) > 0 for every i.

**Consequences.** For networks with dim S ≤ 2 (any number of species) Theorems 1 and 2 give the Persistence Conjecture for weakly reversible mass-action systems, and the Extended Persistence and Extended Permanence Conjectures of G. Craciun, F. Nazarov, C. Pantea (SIAM J. Appl. Math. 73 (2013) 305–329) for endotactic variable-rate mass-action and power-law systems.

## Published theorems that may be used as black boxes

(None of them has to be used.)

1. Carathéodory's existence and uniqueness theorem for ordinary differential equations with right-hand side measurable in t and locally Lipschitz in x.
2. Any theorem of the paper of Craciun, Nazarov and Pantea cited above on networks with **two species** (d = 2), and of C. Pantea, SIAM J. Math. Anal. 44 (2012) 1636–1673, quoted with number and exact hypotheses. (Pantea's Theorem 5.1 concerns *bounded* trajectories; it does not state boundedness or permanence.)

## Not claimed

- Nothing for dim S ≥ 3 except Theorem 3, which assumes that the solution is bounded.
- No statement about networks that are only lower-endotactic, and no rate of convergence.
- The Global Attractor Conjecture is not claimed beyond what the statements above imply.
