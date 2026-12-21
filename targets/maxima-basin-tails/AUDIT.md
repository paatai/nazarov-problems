# AUDIT — target maxima-basin-tails (N067(b), tails of the number M of basins at a typical local maximum)

Curated by Paata Ivanisvili

## Constructor A (2026-12-21 01:10 PT)
`constructor_A.md` (md5 62efa6c7…, 485 lines) and `code_A/`, by bc-c9c35db9 (sixth pass, rank 1). STATUS: PROVED (first pass).

**Claim:** absolute C, c > 0 with exp(−CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}) for all N ≥ 3. This contains the
planned lower bound exp(−½N² log N − CN²).

**Upper bound:**
- the area-π lemma (one basin has diameter > √N/2);
- N066 Lemma U2, which rests on NSV Theorem 1.4;
- the Palm conversion with Cauchy–Schwarz;
- E X² < ∞ by Gass–Stecconi (PTRF 2024).

**Lower bound:**
- a deterministic robust star (perturbations of z^N − R^N, ½ ≤ R ≤ √N/3, give a maximum with M ≥ N);
- small-ball costs ½N² log N + O(N²) at R = ½ and O(N²) at R = √N/3;
- the Palm formula.

**Checks launched:**
- hostile audit A (bc-9942a56a), writing `audit_hostile_A.md`;
- blind reconstruction A (bc-1392fc9b), from `blind_statements_A.md` (claims G1–G6), writing `blind_reconstruction_A.md`.

## Hostile audit A (2026-12-21 01:53 PT)
`audit_hostile_A.md` (md5 4e647dfe…, 403 lines) and `code_audit_A/` (8 scripts with outputs), by bc-9942a56a. It did not read
the blind files.

**Verdicts:** nothing INVALID.
- **Upper bound (Theorem 4.3): VALID WITH FIXES** (editorial: U-a, U-b). (P0), the measurable cover, Lemma 4.1, Lemma U2
  and Cauchy–Schwarz are correct. Lemma 4.2 holds: the Gass–Stecconi hypotheses hold pointwise, det A = 2√2 i, the
  translation identity checks symbolically, and det Cov J_x = 8e^{3|x|²}.
- **Robust star (Proposition 5.8): VALID WITH FIXES** (S-1, S-2, both cosmetic).
  - Lemmas 5.1–5.7 were checked by hand, at 60 digits, and on a grid of 14 values of N × 12 radii.
  - 156 concrete perturbed f (N = 100 and 128, three radii, 26 adversarial perturbation shapes) all pass.
  - The certificate fails only for perturbations 10⁵–10⁶ times the allowed size.
- **Small-ball bounds:** Lemma 6.2 is VALID as written; Lemma 6.3 is VALID WITH FIX L-1. The intermediate inequalities were
  checked for N ∈ [100, 2000] and at sparse N up to 10⁵.
- **Lower bound (Theorem 6.4): VALID.**
- **Main theorem: VALID with these fixes:** exp(−CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}) for N ≥ 3.

**Fixes (exact):**
- U-a: the section numbers of [P]: "Palm measure ([P] §5)" → §6, and "𝒫₀ ([P] §6)" → §7.
- U-b: cite Gass–Stecconi as arXiv:2305.17586v2, Theorem 1.1 (PTRF 190 (2024) 1167–1197).
- S-1: Lemma 5.6. "|z|² ≤ 1.0202R²" is false at N = 100 (e^{2/N} = 1.0202013). Replace it by
  "|z|² ≤ e^{2/N}R² ≤ 1.0203R² ≤ 0.1134N"; the conclusion is unchanged.
- S-2: the remark after Lemma 5.6 and §10 item 3. Upper bounds on R are also used in Lemmas 5.1 and 5.5; only the form
  R² ≤ N/9 is specific to Lemma 5.6.
- L-1: Lemma 6.3. "½(K+1)(log 0.049 + 1) ≤ −1.008(K+1)" fails in the 4th decimal. Use −1.0079 instead; the bound
  ≤ −3.02N still holds.

**Novelty:** independent searches (arXiv, the full OpenAlex citer lists of NSV and Abreu 2022 through 2026-12-21, the GAF
book) found no prior tail bound for M. The result is new and answers N067(b) partially; the order of decay stays open.
- The upper-bound method is routine (area π plus NSV Theorem 1.4); the Palm conversion via Gass–Stecconi is the new
  piece.
- The lower bound is a rigorous robust star. Taking R ≍ √N removes the ½N² log N term of the shape NSV suggest.

Awaiting blind reconstruction A (bc-1392fc9b) before the coordinator's verdict.
