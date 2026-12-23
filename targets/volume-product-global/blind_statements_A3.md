Curated by Paata Ivanisvili

# Statement only: one inequality for all convex bodies that contains the fifth and the eighth Busemann–Petty problem

Level 1. Prove or refute the statement below from this file alone. No proof and no method is indicated here.

## 1. Definitions

K ⊂ ℝⁿ is an origin-symmetric convex body (compact, with interior points), |·| the volume in the respective dimension, κ_n the volume of the unit ball of ℝⁿ, S the unit sphere. h_L is the support function of a convex body L, L° its polar body, S_L its surface area measure. The intersection body IK is the star body with the radial function u ↦ |K∩u^⊥| on S; it is convex (Busemann). For origin-symmetric convex bodies K, L put
 D(L) = −log(|L||L°|/κ_n²), δ(K,L) = log( V₁(K,L)ⁿ / (|K|^{n−1}|L|) ), V₁(K,L) = (1/n)∫_S h_L dS_K.
By the Blaschke–Santaló inequality D(L) ≥ 0, by Minkowski's inequality δ(K,L) ≥ 0.

## 2. Claims

**Theorem 4.** There are absolute constants C, n₀ such that for n ≥ n₀ and every origin-symmetric convex body K ⊂ ℝⁿ, with M = (IK)°,
 D(M) ≤ (C(log n)⁵/n)·δ(K,M), with equality only for ellipsoids.

**Corollary 5.** Let n ≥ n₀, K ⊂ ℝⁿ an origin-symmetric convex body, A(u) = |K∩u^⊥|. (a) If h_K·A is constant on S, then K is an ellipsoid. (b) If S_K has the density c·A^{n+1} with respect to the Lebesgue measure of S, c > 0 a constant, then K is an ellipsoid. (c) If C₁ ≤ h_K·A ≤ C₂ on S, then D((IK)°) ≤ C(log n)⁵·log(C₂/C₁).

*For information* (may be quoted; proved separately, `blind_statements_A.md`): D((IK)°) ≤ C(log n)⁴/n for every origin-symmetric convex body K ⊂ ℝⁿ, n ≥ n₁.

## 3. What may be used as black boxes

- Busemann's theorem; the Blaschke–Santaló, Minkowski and Brunn–Minkowski inequalities with their equality cases; standard facts on log-concave measures (Borell's lemma, bounds for densities in fixed dimension).
- Klartag's theorem (2023): the isoperimetric (Cheeger) constant of an isotropic log-concave probability measure on ℝⁿ is at least c(log n)^{−1/2}; in particular its Poincaré constant is at most C log n.
- The Carbery–Wright inequality for polynomials and log-concave measures; Gaussian hypercontractivity; the Funk–Hecke formula.
- Existence and regularity of the Brenier map between uniform measures on smooth uniformly convex bodies (Caffarelli); gradient bounds for the Neumann heat equation in convex domains (Andrews–Clutterbuck).

## 4. Not claimed

- No value of n₀, nothing for a specific dimension, and no optimal factor in front of δ(K,M).
