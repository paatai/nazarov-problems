Curated by Paata Ivanisvili

# Blind statements G (level 1): the variance of the number of nodal components for regular Gaussian ensembles on the sphere

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- For L ≥ 1 let S²(L) = {x ∈ ℝ³ : |x| = L} with the geodesic distance d_L and the area measure.
- A family (f_L)_{L≥1} of centred Gaussian random functions on S²(L) is called a *regular ensemble* (F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302) if the law of f_L is invariant under the isometries of S²(L), 𝔼 f_L(x)² = 1, and the covariance K_L(x,y) = 𝔼 f_L(x)f_L(y) = k_L(d_L(x,y)) satisfies
  (1) K_L ∈ C^{3+ν,3+ν} with bounds uniform in L, for some ν > 0 (in local coordinates given by the exponential maps, on discs of radius 1);
  (2) |k_L(d)| ≤ C₀(1+d)^{−γ} for 0 ≤ d ≤ πL, for some γ > 0 and C₀ independent of L.
- Almost surely f_L ∈ C³ and 0 is a regular value of f_L. N(f_L) is the number of connected components of {f_L = 0}.
- Q_L = ∫_{S²(L)} K_L(x₀,y)² dy (this does not depend on x₀).

## 2. Claims

**Theorem I.** Let (f_L) be a regular ensemble. There are c > 0 and L₀ such that for all L ≥ L₀

  Var N(f_L) ≥ c L² / (1 + Q_L).

In particular Var N(f_L) ≥ c L^{2γ} if 0 < γ < 1, Var N(f_L) ≥ c L²/log L if γ = 1, and Var N(f_L) ≥ c L² if γ > 1.

## 3. Published results that may be used as black boxes

1. Standard facts on Gaussian measures: conditional laws, Cameron–Martin space and support theorem, equivalence of Gaussian measures, Fernique's theorem.
2. The Kac–Rice formulas for first and second moments, also with marks, and Bulinskaya's lemma; the Morse lemma.
3. The Arzelà–Ascoli theorem; Bochner's theorem.

None of these has to be used.

## 4. Not claimed

- Optimality of the exponents. (For long-range ensembles the true order can be larger; for the related ensemble of spherical harmonics, where Q_L ≍ L, the conjectured order is L^{2+o(1)}.)
- Spherical harmonics themselves: they are not a regular ensemble because of the antipodal symmetry.
- Values of c and L₀; upper bounds; levels other than 0.
