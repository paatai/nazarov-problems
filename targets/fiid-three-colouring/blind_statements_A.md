Curated by Paata Ivanisvili

# Statements only — factor-of-IID colourings of regular trees (problem N193)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- T_d is the infinite d-regular tree (d ≥ 3), V = V(T_d), Aut(T_d) its automorphism group. (ω_v)_{v∈V} are independent and uniform on [0,1].
- Let Λ be a subgroup of Aut(T_d) that acts transitively on V. A **Λ-factor-of-IID proper k-colouring** of T_d is a measurable map φ: [0,1]^V → {1,…,k}^V, defined for almost every ω, that commutes with the natural actions of Λ on both sides and such that φ(ω) is almost surely a proper colouring (adjacent vertices have different colours).
- "FIID" without a group means Λ = Aut(T_d). χ_IID(T_d) is the least k for which an FIID proper k-colouring of T_d exists.
- Γ denotes any group that acts simply transitively on V by automorphisms of T_d, so that T_d is a Cayley graph of Γ (these groups are the free products of a copies of ℤ/2 and b copies of ℤ with a+2b = d; for d = 4 this includes the free group F₂ with its free generators). χ_IID^Γ(T_d) is the least k for which a Γ-factor-of-IID proper k-colouring exists. Since Γ ⊂ Aut(T_d), χ_IID^Γ(T_d) ≤ χ_IID(T_d).
- T_d has **approximate** Γ-factor-of-IID proper k-colourings if for every δ > 0 there is a measurable Γ-equivariant map φ_δ: [0,1]^V → {1,…,k}^V such that, for each edge uv of T_d, P(φ_δ(ω)_u = φ_δ(ω)_v) < δ.

## Claims

**Theorem 1.** χ_IID(T_4) = 3, and χ_IID^Γ(T_4) = 3 for every Γ as above. In other words: there is an Aut(T_4)-factor-of-IID proper 3-colouring of T_4, and there is no Γ-factor-of-IID proper 2-colouring. In particular the Schreier graph (with respect to the free generators) of the free part of the Bernoulli shift F₂ ↷ [0,1]^{F₂} with the product Lebesgue measure has a measurable proper 3-colouring almost everywhere. (This is Problem 4.1 of R. Thornton, *Factor of iid colorings of trees*, arXiv:2402.02575: "Does F2 have a measurable 3-coloring?")

**Theorem 2.** If T_d has approximate Γ-factor-of-IID proper k-colourings for some Γ as above, then
  k·(1 − 1/k)^{d/2} ≥ 1.
Consequently χ_IID^Γ(T_d) ≥ 4 for d ≥ 6, ≥ 5 for d ≥ 10, and ≥ 6 for d ≥ 15.

**Theorem 3.** χ_IID(T_6) = 4, and χ_IID(T_5) ≤ 4.

## Published theorems that may be used as black boxes

(None of them has to be used.)

1. Á. Backhausz, B. Gerencsér, V. Harangi, *Entropy inequalities for factors of IID*, Groups Geom. Dyn. 13 (2019) 389–414, inequality (1): for every Aut(T_d)-factor-of-IID process with finitely many states, (d/2)·H(edge) ≥ (d−1)·H(vertex), where H(vertex) and H(edge) are the Shannon entropies of the state of a vertex and of the pair of states of an edge.
2. Standard facts on branching processes, on ordinary differential equations (existence, uniqueness, Gronwall's inequality), and the mass-transport principle for Aut(T_d)-invariant random processes on T_d (R. Lyons, Y. Peres, *Probability on Trees and Networks*, Cambridge University Press 2016, Chapter 8).
3. Every factor-of-IID process is ergodic (indeed mixing) under every infinite closed non-compact subgroup.

Numerical statements needed for Theorem 1 or Theorem 3 must be proved (closed formulas, or exact or interval arithmetic); floating-point evidence is not a proof.

## Not claimed

- The value of χ_IID(T_5) is not claimed (only 3 ≤ χ_IID(T_5) ≤ 4), nor any upper bound for d ≥ 7 that would be new.
- No statement about Borel colourings defined at every point, about finitary factors, or about finitely dependent colourings.
- No claim that the inequality in Theorem 2 is sufficient.
