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

## Hostile audit A (2026-12-21 02:20 PT)
`audit_hostile_A.md` (md5 a325f907…, 317 lines) and `code_audit_A/`, by bc-b4be13c2, on `constructor_A.md` (md5 69012350…,
unchanged). It did not open the blind files or this AUDIT.md.

**Verdicts:**
- Theorem 9: VALID. Lemmas 0–5, Propositions 6–7, Lemma 8 and the assembly were redone by hand. The imports (I0), (I1), the
  lemmas "moments", "continuity" and "thickening", and Theorem E(a) are used within their hypotheses. Lemma 2 holds with
  unbounded supp ν, and the harmonic endpoint s = m−1 is correct.
- Corollary 10: VALID. s = 1 is Theorem D. For 0 < s < 1 it uses EN18 Thm 2.3, checked in the arXiv text, with a legitimate
  transfer by thickening.
- Proposition 11: VALID (both halves).
- Remark 12 (sharpness): VALID WITH FIXES, status only. Its lower bound imports the sphere-carried variant of
  riesz-max-principle constructor_A Thm 4.7, which had passed hostile audits only (that target's blind used a tangent-plane
  variant). Without knowledge of this target's blind, the auditor asked to record the upper bound only. Its own re-check of
  that variant found no error.
- Remark 13: VALID.

**Novelty:** NEW AS FAR AS WE CAN TELL.
- Searches: the 38 works citing ENV14, those citing EN18 (none), the 34 citing Brauchart–Dragnev–Saff 2014, the arXiv API,
  and the web. Eiderman's seminar abstract of 7 Dec 2026 still calls the general case open.
- To credit: BDS 2014 Thm 5 (which contains the scalar half of Prop. 11), M. Riesz / BDS for the Kelvin and stereographic
  transform, and ENV14 §§5 and 17.

**Numerics:** independent of code_A. All checks pass. In 28 cases sup_S|R^sμ|/Λ = 1.000000, which is evidence only.

**The terminal incident:** checked. The foreign command was echoed but never executed, and two meridian cases re-run
directly reproduce the output digit for digit.

## Coordinator verdict on N047 (round spheres) (2026-12-21 02:20 PT)
**VERIFIED: Theorem 9, Corollary 10, Proposition 11 and Remark 13 — recorded on the N047 sheet as item (F); N047 stays half.**
- Hostile audit A and blind reconstruction A (B1–B5, B7 VALID; B3 even with √2) both pass.
- Recorded: on round m-spheres in ℝ^d (m ≥ 2, m−1 ≤ s < m, s > 1), the maximum principle holds for μ = fσ with constant
  O((m−s)^{−1}), and sup_S|R^sμ| ≤ √3Λ. In ℝ³ this covers every 0 < s < 2, with (D) and EN18. The reduction for
  1 < s < m−1 is recorded too.
- Remark 12 (the matching lower bound (1+ρ_m(s)²)^{1/2} within the sphere class) is pending. This target's blind proved it
  independently (B6, Theorem 7.1). The hostile auditor, who could not see the blind, has been asked to adjudicate B6;
  the lower bound will be recorded only if it confirms.

## Adjudication of blind A on B6 by the hostile auditor (2026-12-21 02:29 PT)
`audit_hostile_A.md` now has md5 0cdabd6c… (365 lines), with the section "Adjudication of blind A on B6 (2026-12-21
02:28 PT)" appended by bc-b4be13c2 at the coordinator's request.
- The blind's Theorem 7.1 (B6) is a CORRECT AND COMPLETE proof of C_sph(m,d,s) ≥ (1+ρ_m(s)²)^{1/2} for m ≥ 2,
  d ≥ m+1, 1 < s < m, inside the sphere class. No gap and no fix are required.
- The imports [H](c),(d), [Tr] and [Sh](a) are used within their hypotheses. The reflection symmetry H∘J = J∘H is proved
  inline. The auditor re-derived the blind's Lemmas 2.4(d), 2.5, (★), (T) and 1.1(c), and checked Steps 1–5.
- The auditor reproduced four rows of the §8.3 table by its own nested quadrature.
- **Doubly verified:** the lower bound now has hostile-audited proofs (the sphere-carried variant of riesz-max-principle
  Thm 4.7, audited there and here) and an independent blind proof (Theorem 7.1). The earlier "record the upper bound only"
  is withdrawn. Remark 12's remaining fixes concern provenance only.

## Coordinator verdict, updated (2026-12-21 02:29 PT)
**VERIFIED, including Remark 12 (sharpness).** Added to item (F) of the N047 sheet: for every 1 < s < m the best constant
for fσ on round m-spheres is at least (1+ρ_m(s)²)^{1/2}. So for m−1 ≤ s < m, s > 1, it is of exact order (m−s)^{−1} as
s ↑ m. N047 stays half; disks unchanged.
