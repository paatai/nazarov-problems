# AUDIT — target nonsmooth-decay (P134-Q1)

Claims (constructor_A.md; Lipschitz version, any γ > 0): Thm 1 (A = diag(2^{−n}): bounded exponentially decaying solution not differentiable /
not Lipschitz / not C¹ at t = 1, via forcing bumps on dyadic intervals and Kirszbraun); Thm 2 (every A with non-closed range and some positive
spectrum); Thm 3 (non-differentiable on a dense set); Prop 5 / Cor 6 (closed range ⇒ Lipschitz solutions; A ≤ 0 ⇒ x = 0; characterisation);
Thm 7 (x′ ∈ L^p_loc for γ ≤ γ_p ~ 1/p, via Benedek–Calderón–Panzone); Thm 9 (blow-up |t−1|^{−cγ²}; c/p ≤ γ_p^opt ≤ C/√p). Open: C¹ 𝒢 with small
derivative (missing dimension-free C¹ Kirszbraun–Whitney extension).

## Hostile audit (+ literature)
- Launched 2026-12-06 09:45 PT; finished 10:39 PT (`audit_hostile.md`). **No fatal error; every claim survives.**
- VALID: Lemma R, Thm 1, Thm 2, Prop 5, Lemma 5.2, Examples 5.1, Lemma 6.1 (KNOWN), Thm 7 (modulo the Benedek–Calderón–Panzone theorem, hypotheses
  checked), Remark 8, Thm 9. VALID WITH FIXES: Thm 3 (F5, dropped 1/√3, cosmetic), Cor 6 (F2, proof placement), Cor 10 (F1: add γ_p^opt ≤ 1 via
  A = 0, 𝒢 = Id, so C = c_*^{-1/2} ≈ 388 works for all p > 2). F3 (Whitney-jet proof supplied in §3.9), F4 (c_* ≈ 6.6·10^{-6}), F6 (citations:
  PZ1 Example 4.7 as linear prototype; Lemma 6.1 as known; Johanis–Zajíček for Lemma M; O3 settled by the blind's Baire argument).
- Literature: "Missing Lemma M" is a published theorem (Johanis–Zajíček, J. Funct. Anal. 289 (2025), 111061, Thm 34). The auditor derives
  (§3.10) that **Theorem 1 holds with 𝒢 ∈ C¹, sup‖D𝒢‖ ≤ γ** — auditor's own claim, needs an independent blind check before it is claimed.
- Novelty: Thms 1–3, Cor 6, Thm 9 NEW AS FAR AS WE CAN TELL; Lemma R, Prop 5, Lemma 5.2, Lemma 6.1 KNOWN in substance.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening target files).
- (N1) **VALID** (same mechanism as constructor A; no errors).
- (N2) **VALID, stated precisely**: non-closed range plus some positive spectrum gives counterexamples for every γ > 0, decaying like Ce^{−ct}
  (not literally e^{−t} for every A); closed range with γ < 1: bounded solutions are Lipschitz (false at γ = 1); A ≤ 0 with γ < 1: every bounded
  solution is 0 (no decay assumption needed).
- (N3) **VALID**; by Baire the singular set is a dense G_δ, hence uncountable (settles constructor A's open item O3).
- Cosmetic slip in constructor A's Theorem 3: a dropped factor 1/√3.

## Verdict (2026-12-06 10:50 PT)
- **VERIFIED (hostile + blind):** Thm 1 (N1), Thm 2 in the precise form (N2), Thm 3 with the dense-G_δ strengthening (N3, D1), Prop 5, Lemma 5.2,
  Cor 6 (closed range ⇒ Lipschitz for γ < 1; A ≤ 0 ⇒ x = 0).
- **Hostile only (blind out of scope):** Thm 7 (x′ ∈ L^p_loc for γ ≤ γ_p), Remark 8, Thm 9 and Cor 10 (c/p ≤ γ_p^opt ≤ C/√p), and the C¹ extension
  of Thm 1 (§3.10). Extra blind check (level 2) launched 10:50 PT.
- Fixes F1–F6 to be applied by constructor A.
