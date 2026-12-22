Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): almost all eigenfunctions of a cluster have few nodal domains

First version, 21 December 2026, Pacific time (skeleton; the complete write-up follows). Read for this work: the common rules file, `blind_statements_A.md`, `blind_statements_B.md` and my own report `blind_reconstruction_A.md` ("report A"); no other file of the repository.

## Verdict table (preliminary)

| Claim | Verdict | Status |
|---|---|---|
| Theorem B | VALID (preliminary) | route complete, details being written |
| Corollary | VALID (preliminary) | follows from Theorem B and Lemma L9 of report A |
| Addition (uniformity in t ∈ (0,1]) | VALID (preliminary) | all constants in L1–L5, Proposition P of report A are uniform in t ∈ (0,1] |

## Route

1. K_N(ζ) := (ζ₁²−ζ₂²)(1+ζ₃²+…+ζ₃^{2N−2}) = (1−ζ₃^{2N})cos2φ, φ = longitude about the axis e₃. There is a polynomial V₀ with K_{V₀} = K_N (great-circle mean), because the mean acts on spherical harmonics of even degree l as multiplication by P_l(0) ≠ 0.
2. For every E ∈ (−1,1), E ≠ 0, {K_N = E} is a pair of antipodal closed curves (rounded boundaries of lunes with corners at ±e₃). Stable under C¹-small perturbations, uniformly for E in a compact set W.
3. For |x₃| ≥ r the great circle x^⊥ stays away from ±e₃, where K_N ≈ cos2φ. It meets {K_N = E} in exactly four points ±ζ₁, ±ζ₂, transversally, and in the limit N → ∞ the two derivatives satisfy J₁−J₂ = 4(1−E²)x₁x₂/|x₃|. So all x outside a set of small area are good points, for all E ∈ W.
4. The set of E near 0 and ±1 carries a small proportion of the eigenvalues (Lemma L2 of report A). Proposition P of report A finishes the proof.
5. Uniformity in t: divide the equation Π_n(tV−tE)ψ = 0 and the commutator identity by t.
