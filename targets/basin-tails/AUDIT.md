# AUDIT — target basin-tails (P037-Q4)

Claims (constructor_A.md): lower bound P(N_0 ≥ N) ≥ exp(−½N² log N − 4N²) for N ≥ 100 (flower configuration f ≈ z(z^N − 2^{−N}), robust
under perturbations of size 2^{−N−1}/(100N)); upper bound P(N_0 ≥ N) ≤ C exp(−c√N (log N)^{3/2}) via the NSV long-gradient-curve theorem;
optimality of ½N² log N among configurations keeping the sinks in a bounded disc (conditional on Krishnapur's overcrowding theorem).

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- Lower bound (Theorem L) **VALID**: every constant re-derived; margins checked on a grid up to N = 10⁶; Lemma 4.1 evaluated exactly; an
  independent separatrix tracer kept all N connections under 43 adversarial perturbation families (they break only at perturbations as large
  as the flower itself).
- Upper bound (Theorem U) **VALID WITH FIXES**: the long gradient curve result is NSV Theorem 1.4, not 1.3 (the NOTE's NSV numbering is off by
  one throughout); "0 lies in a basin" is not part of P₀. The hypotheses of the NSV theorem are met.
- Krishnapur optimality **VALID WITH FIXES**: holds as an upper bound for discs of fixed radius; the two-sided form needs radius ≥ 0.51.
- Novelty: NEW AS FAR AS WE CAN TELL, but modest. NSV Question 12.4 remains open.

## Blind reconstruction (level 1)
- Launched 2026-12-06 07:11 PT (`blind_reconstruction.md`). Pending.
