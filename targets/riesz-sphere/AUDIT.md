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

## Blind reconstruction A (2026-12-21 01:49 PT)
`blind_reconstruction_A.md` (md5 29c99fd3…, 467 lines) and `code_blind_A/`, by bc-fc189656, from `blind_statements_A.md`.
The reading was limited to the brief, ROLES.md, the N047 sheet, `paper/riesz-max-principle/main.tex` and the literature.

**Verdicts:** B1–B7 all VALID. B3 holds with √2 in place of √3: sup_S|R^sμ| ≤ √2Λ.

**Method (independent):**
- Inversion with radius 2 about a point p ∈ S maps S∖{p} onto the tangent plane at −p. The measure is transferred to
  ν = |z−p|^{s−1}ι_#μ, which is finite, with a bounded continuous density and possibly unbounded support.
- Three transfer identities are proved and checked numerically to about 1e-13: (U) for the potential, (★) for the field,
  and (T) for the tangential part.
- B4 (the in-plane maximum principle without compact support) re-proves the paper's extension-kernel argument for finite
  measures with growth.
- B5 gives c(m,s) = 2^{(s+1)/2}ρ_m(s) for all 0 < s < m.
- B1 gives μ(S) ≤ 2^sΛ, θ_μ ≤ 2^{2s+1/2}ρ_m(s)Λ and C_sph ≤ 2^{s+1}ρ_m(s) + 2^s = O((m−s)^{−1}).
- B2 (ℝ³, all 0 < s < 2) uses the thickening lemma, then EN18 Thm 2.3 for 0 < s < 1, Theorem D for s = 1, and B1 for
  s > 1.
- B6 (sharpness): σ + bκ_ε with the paper's log-truncated planar profile inverted onto the sphere gives the limit ratio
  (1+ρ²)^{1/2}. Direct numerics on S² give 2.077, 2.756 and 5.418 at s = 1.2, 1.5 and 1.8, against limits 2.094, 2.806
  and 5.749.
- B7: the reduction for 1 < s < m−1 to C*(m,s), by truncating ν.

**Literature:** the potential half of B3 is known (Brauchart–Dragnev–Saff, Potential Anal. 41 (2014), arXiv:1310.2765,
Theorem 5, the sphere maximum principle, with exponent s−1). B1 and the field half of B3 are new as far as the blind found.

**Weakest points, by its own account:**
- B6 imports Lemma H, the log-scale truncation lemma and Prop. sharpness(a) from the paper; its ε-bookkeeping is checked by
  hand only.
- B2 uses EN18 Thm 2.3 as a black box.
- When p ∈ supp μ, B4 and B7 had to be re-proved for unboundedly supported measures.
- (★) needs C¹ potentials, which is why s > 1 is needed.

Awaiting hostile audit A (bc-b4be13c2) before the coordinator's verdict.
