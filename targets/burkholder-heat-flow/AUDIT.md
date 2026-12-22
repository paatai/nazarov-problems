Curated by Paata Ivanisvili

# AUDIT — target `burkholder-heat-flow` (remark on N016; 21 December 2026, PT)

## Files
- `constructor_A.md`: first proof, copied from the sheet N016. md5 at the audit fb90e8f61985905c58d2bd1f7043cf24; now d5097c15419e7a1c4994ca22f9cc584b (new last section "Errata after the audit").
- `blind_statements_A.md` (md5 0c64c856f6deac57f71dfaae5d8ee71c).
- `audit_hostile_A.md` (md5 85868f72bf064f48a6c3e01d336cb72c): hostile audit of the first proof.
- `blind_reconstruction_A.md` (md5 2e5982bd5d1ded4a1950189469f4d17e), `code_blind_A/`: reconstruction at level 1 (statement only), a second proof.
- `audit_hostile_B.md` (md5 c6706183c4de350ca4c92f261c7f82c0): hostile audit of the second proof.

## Verdict (21 December 2026, 23:22 PT): VERIFIED, recorded as a remark; the status of N016 is unchanged
- **Hostile audit A (22:56 PT): VALID WITH FIXES.** No gap. F1–F4 concern the presentation (order of the Mellin argument, use of the cited theorem, one wording) and the interpretation (a proof by monotonicity in t is excluded, not every Bellman function proof). They are listed in the errata. The audit was written before the auditor opened the reconstruction.
- **Blind reconstruction A (level 1, 22:43 PT): VALID**, by a different proof, with a stronger conclusion and without the black box: one explicit Lipschitz function f for all p, and I(t) > 0 for every t > 0.
- **Hostile audit B (23:20 PT): VALID**, no required fix. It contains the shorter form of the last step that is used on the sheet.

**What was checked how often.** Non-monotonicity of t ↦ ∫B_p(De^(tΔ)f)dA for every p ≠ 2: two independent proofs, both audited. The stronger form (every t > 0; one f for all p): one proof, audited once, and two independent computations of I(t) for p = 1.2, 1.5, 3, 4, 6 that agree.
The author of audit B has also shortened the last step of the proof for the sheet; this shortened text was read by its author only.

## What is recorded
Sheet N016, Section "Our progress": there is an explicit Lipschitz f: ℂ → ℂ such that for all 1 < p < ∞, p ≠ 2: Df ∈ L^p, and I(t) = ∫_ℂB_p(De^(tΔ)f)dA satisfies I(0) = 0, I(t) > 0 for every t > 0, I(t) → 0 as t → ∞. The complete proof is on the sheet (about one page).

## Known and new
- Known: the extremal functions (Baernstein–Montgomery-Smith, arXiv:math/9709215, §6, observation of Iwaniec); the passage from L to B_p by a Mellin transform (same paper); the counting formula for the local minima (Guerra, arXiv:2608.23388, Lemma 4.3).
- New as far as we can tell: the behaviour of ∫B_p along the heat flow. It is a remark. It shows that the method of Bruno–Pasqualotto (arXiv:2608.06367, quasiconvexity of quartic functions by monotonicity along the heat flow) cannot give the inequality ∫B_p(Df) ≥ 0.

## What stays open
A proof in which Burkholder's function, or the exact Bellman function of the problem, is composed with heat extensions and additional terms. It is not needed for the aim of the question, which is reached by arXiv:2609.28311 (Corollary 2).
