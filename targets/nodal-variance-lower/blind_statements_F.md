Curated by Paata Ivanisvili

# Blind statements F (level 1): volume-order variance for all stationary Gaussian fields with a non-singular spectral measure

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- d ≥ 2. F is a real centred stationary Gaussian random field on ℝ^d with C³ sample paths, not identically 0. Its covariance is 𝔼F(x)F(y) = K(x−y) = ∫ cos(ξ·(x−y)) dμ(ξ), where the spectral measure μ is a finite even positive measure on ℝ^d.
- D is the open unit ball {|x| < 1} or the open cube (−½,½)^d, and D_R = {Rx : x ∈ D}.
- For ℓ ∈ ℝ let N_LS(R) be the number of connected components of {F = ℓ} that are contained in D_R, and N_ES(R) the number of connected components of {F ≥ ℓ} that are contained in D_R.

## 2. Claims

**Theorem H.** Suppose that μ is not singular with respect to Lebesgue measure (i.e. its absolutely continuous part is not zero). Then for every ℓ ∈ ℝ and ⋆ ∈ {LS, ES} there are c > 0 and R₀ < ∞ such that Var N_⋆(R) ≥ c R^d for all R ≥ R₀. (If the variance is infinite, there is nothing to prove.)

**Corollary H1.** Suppose in addition that K ∈ L¹(ℝ^d) and that the limit σ² = lim_{R→∞} R^{−d} Var N_⋆(R) exists (for the cube D). Then σ² > 0, for every ℓ and ⋆.

## 3. Published results that may be used as black boxes

1. Standard facts on Gaussian measures: conditional laws, Cameron–Martin space and support theorem, equivalence of Gaussian measures, Fernique's theorem.
2. The Kac–Rice formulas for first and second moments, also with marks and for fields on submanifolds, and Bulinskaya's lemma.
3. The Morse lemma.
4. D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, Theorem 3: existence of the limit in Corollary H1 under their Assumption 1 and K ∈ L¹.

None of these has to be used.

## 4. Not claimed

- Any statement for fields with a singular spectral measure (for instance plane waves).
- That c R^d is the exact order: for long-range correlated fields the variance can be larger.
- Values of c and R₀; d = 1; upper bounds; limit theorems.
