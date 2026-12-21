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

## Second blind reconstruction (level 2) — finished 2026-12-06 11:21 PT (`blind_reconstruction_2.md`)
- C7 (Theorem 7): VALID WITH FIXES — the vector-valued Calderón–Zygmund theorem needs the Hörmander kernel condition (not only the Mikhlin
  bounds); that condition holds; localisation by a cutoff and a Neumann series works.
- C9 (Theorem 9): VALID (independent construction gives c_* ≈ 1.2·10⁻⁴, so the stated 6.6·10⁻⁶ is admissible).
- C10 (Corollary 10): VALID (not sharp); for small p the upper bound uses the trivial example A = 0, 𝒢 = Id. The reconstructor's further
  claim C_p ≍ √p (hence γ_p^opt ≍ p^{−1/2}) is its own and is NOT verified.
- C1-ext (Theorem 1 with 𝒢 ∈ C¹, sup‖D𝒢‖ ≤ γ, via Johanis–Zajíček Theorem 34 — arXiv v2 numbering; the (LA1) constant is not explicit):
  VALID (the rank-one jet satisfies (W)).
- Also: the reduction lemma needs a variant for decaying curves on (0, ∞).
## Verdict update (2026-12-06 11:25 PT)
- **VERIFIED (hostile + blind):** additionally Theorem 7, Remark 8 (hostile), Theorem 9, Corollary 10 and the C¹ corollary of Theorem 1, with the
  fixes above (Hörmander condition; JZ numbering; reduction lemma for decaying curves). Nothing pending except the unverified C_p ≍ √p remark.

## Continuation run: constructor B, the C^{1,α} threshold (2026-12-21 01:27 PT)
`constructor_B.md` (md5 cd35febf…, 508 lines) and `code_B/`, by bc-778eef81 (sixth pass, rank 5). STATUS: PROVED,
direction (ii).

**Claims:** no commutation between A and D𝒢 is assumed.
- Lemma H: H¹_loc for Lip(𝒢) ≤ γ < 1.
- B1: x′ ∈ L^p_loc for all p < ∞ if 𝒢 ∈ C¹ with sup‖D𝒢‖ ≤ γ < 1.
- B2: x ∈ C¹, hence locally Lipschitz, if moreover D𝒢 is α-Hölder on bounded sets.
- B3: so non-Lipschitz examples with 𝒢 ∈ C^{1,α} do not exist, and the verified C¹ example (v) is sharp in the Hölder
  scale.

**Key lemmas:**
- the frozen symbol (iωA + I − P₀)^{−1} has Mikhlin bounds by accretivity alone;
- an operator-valued Calderón–Zygmund or Weis multiplier theorem on L^p(ℝ;H);
- a fixed point on short windows.

**Checks launched:**
- hostile audit B (bc-f579f63e), writing `audit_hostile_B.md`;
- blind reconstruction B (bc-47166326), from `blind_statements_B.md` (claims D1–D5), writing `blind_reconstruction_B.md`.
