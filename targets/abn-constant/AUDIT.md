# AUDIT — target abn-constant (P005-Q1)

Claims (constructor_A.md): (AB1) for intervals E, Σ with L = |E||Σ| ≥ 4/π: e^{πL}/(5πL) ≤ C(E,Σ) ≤ 39(1+πL/2)e^{πL}; hence Nazarov's
conjectured C ≤ A_δ e^{(π/2+δ)|E||Σ|} is false (also for C′). (AB3, unconditional) if one of the sets is an interval, C ≤ A_δ e^{(2π+δ)|E||Σ|}.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 00:12 PT. File: `blind_reconstruction.md`.
- Phase 1 (independent): C ≥ e^{πT}/(18T) for intervals (refutes π/2); C′ ≤ e^{πT} hence C ≤ 2e^{πT} + 3/2 for intervals (no (1+T)
  factor); one-interval case with exponent π²/2 + δ by a citation-free proof (better than 2π).
- Phase 2: constructor's constants checked line by line (1/(5π) below, 39(1+πT/2)e^{πT} above), consistent with numerics; the 2π+η proof
  is correct, and its citation (Erdélyi, arXiv:1809.07466, Thm 2.3) matches the source.
- Verdict: **VALID** for C1 (refutation), C2 (interval bounds), C3 (one-interval 2π+η). The reconstructor's own improvements
  (C ≤ 2e^{πT}+3/2; exponent π²/2+δ) are NOT yet audited.

## Hostile audit
- Pending (`audit_hostile.md`).
