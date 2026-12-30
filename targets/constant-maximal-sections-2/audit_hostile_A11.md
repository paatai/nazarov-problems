Curated by Paata Ivanisvili

# Hostile audit of N110, text A11 (Theorem 47, conditional; Proposition 48)

Auditor: hostile auditor no. 1 (also integrator of N110). 30 December 2026, report finished 02:28 PT.
Audited file: `n110_A11_audit_version.md` = `constructor_A11.md`, md5 cae29faf4551a1b61f0b9f7afa6aede6 (frozen 02:19 PT). No blind reconstruction was read.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem 47 (if osc V_p ≥ c₀L^{-C₀}(sup abs(p))² for all p ∈ 𝒪_L, then the ball is locally unique in C^k, k = k(C₀,d)) | **VALID as a conditional theorem.** The hypothesis (0.1) is open |
| Proposition 48 (κ_L → 0 for every d ≥ 3) | **VALID**, given (2.1) and Lemma 35 of A7 (both VALID in my audit of A7) |
| Remark 1 (bodies with a symmetry group) | **VALID** |
| Remark 2 (Gevrey classes) | marked as a sketch in the text; not checked; not for the sheet |
| Sentence for the sheet | **VALID** |

## What was checked

| Place | What I checked | Result |
|---|---|---|
| Normalization | dilation by 1 + O(ε) and translation by the Steiner point, both O(ε) in C^k; f ⟂ linear functions; s > 0 because K is not a ball | right |
| (1.1) | interpolation between C⁰ and C^k | right |
| Step 1 | osc V_f ≤ C‖f‖³_{C^{12}} because P_K − M_K is constant; f_e is quadratic in f because P_K ≡ κ_{d−1}; V_f = V_{f_o} + V_{f_e} by parity on C_u; exponents 3 − 36/k and 4 − 16/k ≥ 3 − 36/k | right |
| Step 2 | decay of components C l^{k₁−2−k}; choice of L as the smallest integer ≥ 3 with L^{k−k₁} ≥ s^{−3}; so L ≤ C s^{−3/(k−k₁)} also if L = 3; sup abs(p) ≥ s/4 | right |
| Step 3 | c′s^{2+3C₀/(k−k₁)} ≤ C s^{3−36/k}; first k (depending on C₀, d), then ε (depending on c₀, C₀, d, k) | right, no circle |
| Proposition 48, start | τ = R^{-1}(1 − V_{φ₀}) > 0 for small φ₀; V_{φ₀} + I_{τg} = 1 | right |
| Proposition 48, waves | partition Σχ_j² = 1 with even χ_j; √2 cos has mean square 1; all oscillating integrals are O(λ^{−(d−2)/2}) uniformly in u by (2.1) of A7; λ_α chosen one after the other, finitely many waves | right |
| Proposition 48, end | V does not change if the linear part is subtracted; sup abs(p) stays ≥ ½ sup abs(φ₀); κ_L is nonincreasing in L | right |

## Issues

1. **Improvement, not an error.** With the estimate of the paper `constant-maximal-sections-analytic`, Proposition 6.15 and (6.5), the C¹² and C⁴ norms in Step 1 can be replaced by the C² norm. Then (1.2) reads osc V_{f_o} ≤ C s^{3−6/k}, and the condition on k is 1 − 6/k − 3C₀/(k−k₁) ≥ ½.
2. **Cosmetic.** In Step 3 the letter k is fixed "at the end", but C and C′ depend on k. Add: "C′ depends on c₀, C₀, d and k; k is chosen first, and then ε."

## Relation to the source; novelty

Theorem 47 is a reduction, not a solution: near the ball, in C^k, Bonnesen's question follows from one inequality for odd spherical polynomials. The inequality is known with e^{−C_dL} (A6) and, for the component of the highest degree, with a power of L (A8). By Theorem 33 of A7 a proof of (0.1) cannot work for Lipschitz functions; this is no contradiction to (0.1), because (0.1) allows a loss of a power of L. New as far as I can tell.
