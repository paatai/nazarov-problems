# AUDIT — target respectable-interior (P045-Q1; problem N152)

Claims (constructor_A.md, unaudited): **full answer NO to both questions of BNP's closing Remark.** Theorem A / 4.1: for a weird W and any Φ,
Φ + εV_rW is weird for r close to 1, where V_rF = F∘φ_r · (φ_r′)^{1/p} is a Möbius concentration that preserves the L^p norm, H^p, the Hankel norm and
the distance to H^p (Proposition 2.3); as r → 1 the p-th powers of the distance and of the Hankel norm add (Propositions 3.5–3.7). Corollary B / 4.3:
weird functions are dense; the respectable set has empty interior; Φ₀ = diag(z̄, 0) + εV_r(U ⊕ 0) (BNP's weird U) is weird at L^p-distance exactly ε.
Proposition 5.1: a p-badly approximable weird function is at L^p-distance ≥ 1/2 from Φ₀ (BNP's relative claim with an explicit radius).
Propositions 6.1 (higher orders), 7.1 (partial result for the L^∞ topology; that version stays open). Numerics: transport identities to ~1e−13.

## Hostile audit (+ literature)
- Launched 2026-12-06 19:21 PT (bc-3730bb5a…, `audit_hostile.md`).
- Finished 20:05 PT (`audit_hostile.md`): **no fatal error.** VALID: Theorem A (= Theorem 4.1, as written), Lemmas 2.1–2.2, 3.1–3.4, 4.2, 5.0,
  Propositions 2.3 (including q = ∞), 3.5, 3.6, 3.6′, 3.7, 5.1, 6.1, 7.1; BNP Theorem 5.4 holds for every p ∈ [2, ∞) (with the constructor's two patches
  to BNP's proof). VALID WITH FIXES: Corollary B (= Corollary 4.3; Fix 2: nowhere density via R_p ∪ H^p = {Φ: ‖H_Φ‖ = d_Φ}, the complement of the open
  dense weird set). Presentational fixes: Fix 1 (C1 for φ_r, general automorphisms via rotations — applied to NOTE.md 20:06 PT), Fix 3 (end of §4: any
  best approximant Q, no uniqueness citation). Numerics (p = 4, evidence only): Φ₀ + V_sU is respectable up to s ≈ 0.976 and numerically weird beyond,
  the gap growing toward the predicted limit.
- Novelty: NEW AS FAR AS WE CAN TELL; the question was open in the literature (searches listed in the report).

## Blind reconstruction (level 1)
- Launched 2026-12-06 19:21 PT (bc-bc0e7fbc…, `blind_reconstruction.md`): R1 (Möbius covariance), R2 (= Theorem A + Corollary B), R3 (= Proposition 5.1).
- Finished by 21:41 PT: **all VALID (level 1)**, p = 2 included. R1 VALID (a Möbius change of variables makes V_r an isometry of L^p onto itself mapping H^p
  onto H^p; H_{V_rΦ}S_r = T_rH_Φ with the exponents 1/q, 1/2 preserves ‖H_Φ‖). R2 VALID (conjugating by V_{−r} gives a spike at −1 plus εW; dual test
  functions give dist → (d_Φ^p + ε^p d_W^p)^{1/p}; compactness of H_W and a three-term Hölder give limsup ‖H‖ ≤ (d_Φ^p + ε^p‖H_W‖^p)^{1/p}, strictly
  smaller since ‖H_W‖ < d_W). R3 VALID (for a weird p.b.a. Φ every dual extremal function has rank ≥ 2, so s₁ = s₂ a.e. and ‖Φ(ζ) − Φ₀(ζ)‖ ≥ 1/2).
  Numerics (evidence only): a 3×3 block case turns weird between r = 0.98 and 0.985.

## Verdict (21:41 PT)
- **VERIFIED (hostile + blind): Theorem A — for weird W and any Φ in L^p(M_{m,n}), Φ + εV_rW is weird for r close to 1; Corollary B — weird functions
  are dense in L^p(M_{m,n}) for every 2 ≤ p < ∞ and m, n ≥ 2, so the respectable set has empty interior and diag(z̄, 0) is not an interior point
  (both questions of BNP's closing Remark answered NO) — N152 SOLVED; Proposition 5.1 — a p-badly approximable weird function is at L^p-distance ≥ 1/2
  from diag(z̄, 0) (BNP's relative statement with an explicit radius).** Fixes 1–3 apply. Open: the same question for the L^∞ topology.
