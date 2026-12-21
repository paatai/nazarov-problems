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
