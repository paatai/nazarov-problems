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
- Agent: fresh subagent, 2026-12-06 00:12 PT. File: `audit_hostile.md`.
- AB1: **VALID** (two-projection identity, scaling c = (π/2)|E||Σ|, Kaiser–Bessel bound, harmonic-measure bound all re-derived;
  mpmath numerics confirm all constants for c ∈ [1, 50]; the refuted inequality also appears in the published 1993 paper).
  NOVELTY/FOLKLORE RISK: HIGH — follows from Nazarov's own angle formulas + Fuchs (1964); Kulikov (arXiv:2603.07407) already points out
  the factor-of-two gap. Present as a remark.
- AB3 (unconditional, exponent 2π+η when one set is an interval): **VALID WITH FIXES** (correct whichever set is the interval; Erdélyi's
  theorem quoted exactly). Main fix/observation: the exponent π+η (stated as conditional on an unrefereed preprint) is in fact
  unconditional by Tikhonov–Yuditskii (Constr. Approx. 2020) and sharp. Novelty: nothing below Nazarov's 10.59 found in the literature;
  folklore risk moderate-to-high for 2π, moderate for π.

## Conclusion
- AB1: hostile VALID + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 00:55 PT — to be presented
  as a remark (high folklore risk; cf. Kulikov 2026).
- AB3 (2π): hostile VALID WITH FIXES + blind VALID ⇒ **verified**, 2026-12-06 00:55 PT.
- AB3′ (sharp π when one set is an interval, via Tikhonov–Yuditskii 2020): **claimed, audit pending** (separate verification launched).
