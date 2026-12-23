Curated by Paata Ivanisvili

# Statement only: the eighth Busemann–Petty problem in high dimensions

Level 1. Prove or refute the statement below from this file alone. No proof and no method is indicated here.

## 1. Definitions

K ⊂ ℝⁿ is an origin-symmetric convex body (compact, with interior points), |·| the volume in the respective dimension, S the unit sphere of ℝⁿ with its rotation-invariant measure σ. For u ∈ S let A_K(u) = |K∩u^⊥|. S_K is the surface area measure of K: for a Borel set ω ⊂ S, S_K(ω) is the (n−1)-dimensional Hausdorff measure of the set of boundary points of K that have an outer unit normal in ω. No smoothness of K is assumed.

## 2. Claim

**Theorem 3.** There is an absolute constant n₀ with the following property. Let n ≥ n₀ and let K ⊂ ℝⁿ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to σ, with dS_K/dσ(u) = c·A_K(u)^{n+1} for σ-almost every u ∈ S, c > 0 a constant. Then K is an ellipsoid.

*For information* (may be quoted; proved separately, `blind_statements_A.md`): (a) for n ≥ n₀, if h_K(u)A_K(u) does not depend on u, then K is an ellipsoid; (b) |IK||(IK)°| ≥ (1−C(log n)⁴/n)κ_n² for every origin-symmetric convex body K ⊂ ℝⁿ, n ≥ n₁; IK is the intersection body, κ_n the volume of the unit ball.

## 3. What may be used as black boxes

- Busemann's theorem; the Blaschke–Santaló inequality; Minkowski's first inequality for mixed volumes; the Brunn–Minkowski theorem; Minkowski's uniqueness theorem; Alexandrov's theorem on second derivatives of convex functions; the linear invariance of the hypothesis (K can be replaced by TK, T ∈ GL(n), with another constant c).
- Standard facts on log-concave measures (Borell's lemma, bounds for densities of isotropic log-concave measures in fixed dimension); the theorem of Klartag (2023): the Poincaré constant of an isotropic log-concave probability measure on ℝⁿ is at most C log n; the inequality of Carbery and Wright for polynomials with respect to log-concave measures; hypercontractivity for Gaussian measures; the Funk–Hecke formula.

## 4. Not claimed

- No value of n₀; nothing for a specific dimension.
