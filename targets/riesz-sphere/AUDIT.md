# AUDIT — target riesz-sphere (N047, the maximum principle on round spheres for 1 < s < 2)

Curated by Paata Ivanisvili

## Constructor A (2026-12-21 01:05 PT)
`constructor_A.md` (md5 69012350…, 454 lines) and `code_A/`, by bc-5bbed882 (sixth pass, rank 3). STATUS: PROVED (first pass).

**Claims:**
- **Theorem 9:** for surface measures μ = fσ (f ≥ 0 continuous, f ≢ 0) on round m-spheres in ℝ^d, with m ≥ 2, d ≥ m+1,
  m−1 ≤ s < m and s > 1: θ_μ ≤ C_θΛ and sup_{ℝ^d}|R^sμ| ≤ (1 + C_1C_θ)Λ, where Λ = sup_{supp μ}|R^sμ|. The case m = 2,
  d = 3 is the open item "round spheres, 1 < s < 2" of the sheet.
- **Corollary 10:** in ℝ³, every 0 < s < 2.
- **Proposition 11:** sup_S|R^sμ| ≤ √3Λ.
- **Remark 12:** the order (m−s)^{−1} is sharp. It imports riesz-max-principle constructor_A Theorem 4.7, sphere-carried.
- **Remark 13:** a reduction for 1 < s < m−1 to C*(m,s) < ∞.

**Route:**
- the normal component of the field is −U/2;
- stereographic projection gives a planar measure whose field is at most 2√2 times the field on the sphere;
- the in-plane maximum principle (without compact support) and a growth lemma from the extension identity follow;
- pull-back from two antipodal poles, then the density form (E).

**Checks launched:**
- hostile audit A (bc-b4be13c2), writing `audit_hostile_A.md`;
- blind reconstruction A (bc-fc189656), from `blind_statements_A.md` (claims B1–B7), writing `blind_reconstruction_A.md`.
