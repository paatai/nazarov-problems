# AUDIT — target smooth-backward-uniqueness (P134-Q2)

Claims (constructor_A.md): Theorem A (real-analyticity in time of bounded weak solutions for analytic 𝒢, any bounded self-adjoint A);
Corollaries B, B′, C (backward uniqueness for such 𝒢, incl. the Boltzmann form B(x,x) for small solutions, indefinite A, non-symmetric B);
Theorem L (linear 𝒢, ‖L‖ < 1, any bounded self-adjoint A); structure of any smooth counterexample. General C^∞ case open (ML∞).

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- Theorem A **VALID** (x^{(k)} bounded without inverting A: the NZ energy inequality gets its coercivity from the equation; NZ Thm 1.3 used only
  qualitatively and within its hypotheses; constants script re-run: 0.4641 < 0.5625). Corollary B **VALID**; B′ **VALID** (a time translation
  would shorten the proof); Corollary C **VALID** (staying in the ball is a hypothesis; the cut-off makes (1.2) global; covers NZ's abstract
  bilinear model — NZ's reductions from the Boltzmann equation were not re-checked). Theorem L **VALID**. Remark (ii) **VALID WITH FIXES**:
  "optimal up to constants" → "optimal up to C^k k^{O(1)}". Counterexample structure and the reduction to ML∞ **VALID**; new observation: by
  Theorem L, any ML∞ counterexample needs a coupling that is non-constant on every interval just before t'.
- Novelty: Theorem A, Corollaries B, B′, C and Theorem L NEW AS FAR AS WE CAN TELL (NZ has zero citing works); Theorem L is elementary, with
  the special cases L = 0 (NZ) and A ≥ 0 injective (earlier project result) known.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 independent proofs before reading constructor_A.md).
- (TA) **VALID** (same method: energy estimates on derivatives of x without inverting A, so Q is independent of A; constants re-derived,
  the script confirms them). (CB) **VALID** (identity theorem). (CC) **VALID** (threshold 1/(48‖B‖)). (TL) **VALID** (the transform
  proof is correct and needs no boundedness: only compactly supported pieces are transformed; growth conditions hold).
- Optional: say that the case 1/4 < γ < 1 relies on NZ Remark 1.2 (a footnote sketch in NZ); allow any ball containing the values of the
  solution; a 1-Lipschitz radial cut-off improves (CC) to 1/(8‖B‖) (not audited, not used).
- Launched 2026-12-06 05:41 PT (`blind_reconstruction.md`). Pending.

## Conclusion, 2026-12-06 06:19 PT
Theorem A, Corollaries B, B′, C, Theorem L (and the counterexample-structure statements): hostile + blind VALID ⇒ **verified (passed hostile
audit and blind reconstruction)**, with the Remark (ii) wording fix. Backward uniqueness (P134-Q2) now holds for real-analytic 𝒢 (any bounded
self-adjoint A, incl. indefinite; NZ's bilinear Boltzmann-type model for solutions below 1/(48‖B‖)) and for linear 𝒢 with ‖L‖ < 1. Statements for
1/4 < γ < 1 rest on NZ Remark 1.2 (a sketch). The general C^∞ case remains open (ML∞).

## Novelty correction from paper audit 1 (2026-12-06 07:25 PT)
Paper audit 1 (`paper/smooth-backward-uniqueness/AUDIT_paper_1.md`) points out that Theorem L's method is classical (Lyubič 1960;
Agmon–Nirenberg, CPAM 1963, Ch. III §8), and that for injective A Theorem L follows from their theorem via v = Ae; the closed-range and A ≤ 0
cases are in the companion paper [Iv, Thm 1.3(a),(b)]. Theorem L is therefore to be presented as a (partly) known result with credit; the
novelty claim rests on Theorem A and Corollaries B, B′, C. The mathematics is unaffected.

## Second pass (constructor B, finished 2026-12-08 12:36 PT; `constructor_B.md`, md5 a45e60b8f0580a344c5169ecf099725f, commit 4415d4b)
Claims: Lemma W (weighted Faà di Bruno inequality); Theorem A_M (time regularity of bounded solutions for nonlinearities with ‖D^l𝒢‖ ≤ C M_l ρ^{−l},
M strongly log-convex, i.e. M_l/l! log-convex; no quasi-analyticity used; Gevrey bonus); Proposition 4.1, Lemma 4.3 (half-line identity theorem via
Rudin 19.11); Corollaries B_M, B′_M, C_M (backward uniqueness when C{M} is quasi-analytic); Proposition P_M; §5 classes covered (Denjoy's
l!∏log_i^l, l!(log l)^l, dominated sequences, Rainer–Schindl); §6 the limitation example M♯ and Lemma 6.4.
- Blind reconstruction B, level 1 (bc-a17b265e…, `blind_reconstruction_B.md`, md5 bdf610c3…), finished 12:58 PT: H1 (= Theorem A_M), H2 (= Corollary
  B_M), H3 (the class l!(log(l+e))^l) all **VALID** (H1 with Q = 40 + 6400ζ²K²M₂(ε/ρ)²(1+C/ρ)²; H2 via t = e^s and Rudin 19.11 on ℝ; H3 needs the
  rescaling M_l/M_1^l).
- Hostile audit B (bc-77a49f3c…, `audit_hostile_B.md`, md5 f594a2a6…), finished 13:12 PT: no mathematical gap, overall VALID WITH FIXES (wording and
  attribution only). VALID: Lemma 2.1, Lemma W, Theorem A_M (Lemmas R_M, Q_M, both induction steps, Q_M, (3.2)–(3.3)), the Gevrey remark,
  Proposition 4.1, Lemma 4.3, Corollaries B′_M, C_M, Proposition P_M, §§5–6 (M♯, Lemma 6.4). VALID WITH FIXES: Corollary B_M (exempt the normalization
  M_1 = 1 in the statement); the Rainer–Schindl paraphrase after Remark 5.2 (state their normalization and liminf m_k^{1/k} > 0). The reused paper lemmas
  do not use analyticity; C{N} is quasi-analytic exactly when C{M} is. "Strongly log-convex" is standard terminology (Rainer's survey, Def. 2.2); the
  remark claiming a new proof of lem:identity covers only the half-line case. Novelty: Theorem A_M, the backward-uniqueness corollaries, Lemma W, Lemma
  6.4 NEW AS FAR AS WE CAN TELL (no work cites Nazarov–Zumbrun); Lemmas 2.1 and 4.3 known; the case A = I is classical ODE theory.

## Coordinator's verdict, second pass (2026-12-08 13:12 PT)
**VERIFIED (hostile audit B + blind reconstruction B):** Theorem A_M (with Lemma W), Corollary B_M (backward uniqueness for nonlinearities in a
quasi-analytic Denjoy–Carleman class C{M} with M_l/l! log-convex), and the example class l!(log(l+e))^l (strictly larger than the analytic class).
Hostile only: Corollaries B′_M, C_M, Proposition P_M, the limitation example M♯ (Lemma 6.4), the Gevrey remark. Fixes: Corollary B_M normalization;
Rainer–Schindl paraphrase; terminology credit to Rainer's survey; the lem:identity remark restricted to half-lines.
**N181 stays PARTIAL**, now stronger (quasi-analytic nonlinearities with the composition condition). Open: every log-convex quasi-analytic M (the
method provably fails for M♯), and the C^∞ question. Next: version 2 of `paper/smooth-backward-uniqueness/` (v1 = commit 724d6d11).
