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
