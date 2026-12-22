Curated by Paata Ivanisvili

# Blind statements G (level 1): the variance of the number of nodal components for regular Gaussian ensembles on the sphere

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- For L ≥ 1 let S²(L) = {x ∈ ℝ³ : |x| = L} with the geodesic distance d_L and the area measure. L runs through an unbounded subset of [1, ∞).
- f_L is a centred Gaussian random function on S²(L) whose law is invariant under the isometries of S²(L), with 𝔼 f_L(x)² = 1. Let K_L(x,y) = 𝔼 f_L(x)f_L(y) = k_L(d_L(x,y)). Assume
  (1) K_L ∈ C^{3+ν,3+ν} with bounds uniform in L, for some ν > 0 (in local coordinates given by the exponential maps, on discs of radius 1).
- Case (A), *regular ensembles* (F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302): in addition
  (2A) |k_L(d)| ≤ C₀(1+d)^{−γ} for 0 ≤ d ≤ πL, for some γ > 0 and C₀ independent of L.
- Case (B), *symmetric regular ensembles*: in addition f_L(−x) = σ_L f_L(x) for all x, with σ_L ∈ {1, −1}, and
  (2B) |k_L(d)| ≤ C₀(1+min(d, πL−d))^{−γ} for 0 ≤ d ≤ πL, for some γ > 0 and C₀ independent of L.
- Almost surely f_L ∈ C³ and 0 is a regular value of f_L. N(f_L) is the number of connected components of {f_L = 0}.
- Q_L = ∫_{S²(L)} K_L(x₀,y)² dy (this does not depend on x₀).

## 2. Claims

**Theorem I.** In case (A) and in case (B) there are c > 0 and L₀ such that for all L ≥ L₀

  Var N(f_L) ≥ c L² / (1 + Q_L).

In particular Var N(f_L) ≥ c L^{2γ} if 0 < γ < 1, Var N(f_L) ≥ c L²/log L if γ = 1, and Var N(f_L) ≥ c L² if γ > 1.

Examples of case (B): random spherical harmonics of degree n (L² = n(n+1), K_L = P_n(cos(d/L)), γ = 1/2, Q_L of the order n), where the claim is Var N ≥ cn; Kostlan's ensemble of degree n (L² = n, K_L = cosⁿ(d/L), Q_L bounded), where the claim is Var N ≥ cn.

## 3. Published results that may be used as black boxes

1. Standard facts on Gaussian measures: conditional laws, Cameron–Martin space and support theorem, equivalence of Gaussian measures, Fernique's theorem and the Borell–TIS inequality.
2. The Kac–Rice formulas for first and second moments, also with marks, and Bulinskaya's lemma; the Morse lemma.
3. The Arzelà–Ascoli theorem; Bochner's theorem.

None of these has to be used.

## 4. Not claimed

- Optimality of the exponents. (For long-range ensembles the true order can be larger; for spherical harmonics the conjectured order is n^{2+o(1)}.)
- Values of c and L₀; upper bounds; levels other than 0.
