# AUDIT — factory-moments (P047-Q2 / N186)

## Claims under audit (constructor A, finished 2026-12-08 07:37 PT; `constructor_A.md`)
Uniform version (U_α) in HNP's model vs the Besov condition (B_α) Σ k^{2α−1}E_k(f) < ∞ (the openness block's suggested characterisation). Theorem A:
(B_α) ⇒ (U_α) with an explicit uniform tail (modest; in Taylor's convention it follows from his construction). Theorem B: for every α > 0 a sum of separated
bumps has (U_α) and E_k ≍ k^{−2α}, so (B_α) is not necessary. Proposition C (0 < α < 1): the cusp ½ + c|x−½|^{2α} has E_k ≍ k^{−2α} but is not in (U_α)
(via Lorentz's inequality). Corollary C1: (U_α) is not characterised by any monotone or ≍-invariant condition on (E_k(f)). Conjecture D (a local
characterisation) open; the cusp for α ≥ 1 open.

## Launched (2026-12-08 07:38 PT)
- Hostile audit (all claims + literature): bc-9d4779be… → `audit_hostile.md`.
- Blind reconstruction, level 1 (I1 = Thm A, I2 = Thm B, I3 = Prop. C, I4 = Cor. C1): bc-f48238bb… → `blind_reconstruction.md`.
