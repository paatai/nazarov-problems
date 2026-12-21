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

## Blind reconstruction B (2026-12-21 02:02 PT)
`blind_reconstruction_B.md` (md5 c87dc455…, 393 lines) and `code_blind_B/`, by bc-47166326, from `blind_statements_B.md`. It
kept the reading restrictions (it saw only the 10-line summary above).

**Verdicts:** D1–D5 all VALID, each with its own proof.
- D1: an energy estimate on difference quotients. C(γ) = 2√2(1+γ)/(1−γ), independent of A and of the space H.
- D2: accretivity gives ‖m‖ ≤ 1/(1−γ). The exact identities ωm′ = −Qm and ω²m″ = 2Q²m, with Q = I − m(I−P₀), give the
  Mikhlin constants. The L^p bound comes from Benedek–Calderón–Panzone (hypotheses checked through a dyadic decomposition),
  uniformly in H, A and P₀. Weis's theorem is a cross-check.
- D3: freeze P(t) = D𝒢(x(t)), which is norm-continuous. A contraction on L² ∩ L^p plus uniqueness in L² gives x′ ∈ L^p_loc
  for all p < ∞ and every γ < 1.
- D4: valid for all α ∈ (0,1]. Difference quotients of y = x′ in L^p plus an averaging lemma give y ∈ C^θ for every θ < α,
  so x is C¹ and locally Lipschitz. For α > 1/2 there is a second, energy-only proof that uses neither D2 nor D3.
- D5: valid (direct check).

**Hypotheses:**
- D4 needs nothing beyond its Hölder hypothesis: strong α-Hölder continuity of D𝒢 on bounded sets is automatically
  operator-norm Hölder, by uniform boundedness.
- D3 uses norm continuity of t ↦ D𝒢(x(t)). With D𝒢 only strongly continuous, D3 is open in its analysis.

**Consistency:** no conflict with items (v), (vi) or any verified statement. D4 settles the sheet's open question: there are
no non-Lipschitz bounded solutions with 𝒢 ∈ C^{1,α} and sup‖D𝒢‖ < 1, for any bounded self-adjoint A.

**Wording in the paper** (not a theorem error): the remark after Theorem 7 (`paper/nonsmooth-decay/main.tex`, line 619) says
the same proof with 𝒢 ∈ C¹ "gives nothing more, since B(t) is then D𝒢(x(t)), still only a bounded measurable family". In
fact B(t) is norm-continuous, and freezing gives D3. Reword this if D3 and D4 are recorded.

**Literature:**
- D3 and D4 are not in NZ (Remark 1.4 there needs 𝒢 ∈ C² for C¹ solutions), PZ1, PZ2, Z1 or the paper.
- The P₀ = 0 case of D2 is in Z1, NZ §5 and the paper. The self-adjoint P₀ case is qualitatively in PZ1 §4, but not the
  non-normal P₀ that D3 and D4 need.

**Numerics (evidence only):** 324 multiplier instances and 42 kernel instances. Every bound holds.

**Weakest points, by its own account:**
- The operator-valued bookkeeping in D2's use of BCP is terse.
- D3 and D4 rely on D2; for α ≤ 1/2 there is no independent check.
- The standard facts F1–F5 are only sketched; its averaging lemma F6 should be checked.
- D3 is qualitative.
- The novelty search is limited.

Awaiting hostile audit B (bc-f579f63e).

## Hostile audit B (2026-12-21 02:13 PT)
`audit_hostile_B.md` (md5 921b3dd3…, 359 lines) and `code_audit_B/`, by bc-f579f63e, on `constructor_B.md` (md5
cd35febf…, unchanged). It did not open the blind files. **No mathematical error found.**

**Verdicts:**
- Lemma H: VALID WITH FIXES, attribution only (fix H1). NZ's steps 1–2 (proof of Theorem 1.3) work verbatim for every
  γ < 1, as the footnote to their Remark 1.2 says. So Lemma H and Remark H′ are known in substance, and the constructor's
  proof is an alternative one; cite NZ Remark 1.2 as the source.
- Lemma F, Lemma M′ (known in substance), B1, B2, B3: VALID, no fixes.
- Also checked and correct: §4.3, Lemma M (Weis route), Lemma C, Lemma E, B4, B4′, B5; consistency with sheet items
  (iv)–(vi).

**Strengthenings noted:**
- B1 holds locally for every weak L²_loc solution, bounded or not.
- In B2 a locally α-Hölder D𝒢 suffices.

**Optional edits:**
- Mention the talk abstract of K. Zumbrun (Princeton, 9 Feb 2023, joint with F. Nazarov). It announced "C¹ for t > 0"
  under |dG| ≤ γ < 1; read literally for G ∈ C¹ this is false by item (v).
- The paper's sentence after Theorem 7 (l. 619) gives a wrong reason.

**Novelty:** B1–B3 NEW AS FAR AS WE CAN TELL (standard methods: freezing as in Prüss–Schnaubelt 2001, operator-valued
multipliers, Besov-to-Hölder). NZ has 0 citing works. Paronetto 2004, Remark 3.14, calls time regularity for indefinite
operators out of reach.

**Numerics:** all consistent (Lemma F, kernel bounds for indefinite A, Lemma H pencil bound, frozen multiplier L^p norms).

**Incident:** the auditor typed one command into the N047 auditor's tmux session by mistake. It restored the pending
command, and the coordinator told the N047 auditor (bc-b4be13c2) to recheck that run.

## Coordinator verdict on N180 constructor B (2026-12-21 02:13 PT)
**VERIFIED (B1, B2, B3, B4′, B5) — recorded on the N180 sheet as item (vii); N180 stays half.**
- Hostile audit B (no mathematical error; attribution fix H1) and blind reconstruction B (D1–D5 VALID, with its own proofs)
  both pass.
- Recorded: for every bounded self-adjoint A, γ < 1 and 𝒢 ∈ C¹ with 𝒢(0) = 0 and sup‖D𝒢‖ ≤ γ, bounded weak solutions have
  x′ ∈ L^p_loc for every p < ∞. If D𝒢 is α-Hölder on bounded sets, they are C¹ with x′ locally θ-Hölder for θ < α. γ = 1
  fails.
- So example (v) is sharp in the Hölder scale. The sheet's "Also open" now asks for the weakest modulus of D𝒢.
- Credit: NZ Remark 1.2 (the H¹ step for γ < 1), NZ Remark 1.4, the 2023 talk abstract, Prüss–Schnaubelt, and
  Benedek–Calderón–Panzone.
- The paper (`paper/nonsmooth-decay/`) is unchanged for now. The sheet says that its remark after Theorem 7 is
  superseded by (vii).
