# AUDIT — target smooth-backward-uniqueness (P134-Q2)

Claims (constructor_A.md): Theorem A (real-analyticity in time of bounded weak solutions for analytic 𝒢, any bounded self-adjoint A);
Corollaries B, B′, C (backward uniqueness for such 𝒢, incl. the Boltzmann form B(x,x) for small solutions, indefinite A, non-symmetric B);
Theorem L (linear 𝒢, ‖L‖ < 1, any bounded self-adjoint A); structure of any smooth counterexample. General C^∞ case open (ML∞).

## Hostile audit (+ literature)
- Launched 2026-12-06 05:41 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 independent proofs before reading constructor_A.md).
- (TA) **VALID** (same method: energy estimates on derivatives of x without inverting A, so Q is independent of A; constants re-derived,
  the script confirms them). (CB) **VALID** (identity theorem). (CC) **VALID** (threshold 1/(48‖B‖)). (TL) **VALID** (the transform
  proof is correct and needs no boundedness: only compactly supported pieces are transformed; growth conditions hold).
- Optional: say that the case 1/4 < γ < 1 relies on NZ Remark 1.2 (a footnote sketch in NZ); allow any ball containing the values of the
  solution; a 1-Lipschitz radial cut-off improves (CC) to 1/(8‖B‖) (not audited, not used).
- Launched 2026-12-06 05:41 PT (`blind_reconstruction.md`). Pending.
