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
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before reading the target files).
- (L) **VALID**: reconstructed independently with the same ring witness and a different perturbation scheme (ball cost ≈ ½N² log N + 1.14N²),
  so exp(−½N² log N − 4N²) holds for N ≥ 100 and the form with C = 22735 for all N ≥ 2; the constructor's construction and Gaussian bound
  (½N² log N + 3.85N²) checked line by line. No global control of the flow is needed: our paper's Lemma NS reduces neighbourship to where the
  saddles' descending separatrices end.
- (U) **VALID** given NSV Theorem 1.4 (long gradient curves) and Theorem 1.2 (basin area π): area argument plus a union bound over translated
  squares.
- Cosmetic discrepancies: NSV theorem numbering (1.4, not 1.3); "0 in a basin" wrongly added to the full-measure set; one corollary writes
  'basin' for 'basin closure'. The Krishnapur optimality remark was not assessed.

## Conclusion, 2026-12-06 08:02 PT
Lower bound P(N_0 ≥ N) ≥ exp(−½N² log N − 4N²) (N ≥ 100; C-form for all N ≥ 2) and upper bound P(N_0 ≥ N) ≤ C exp(−c√N (log N)^{3/2}) (using
NSV Theorems 1.2 and 1.4): hostile + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, with the cosmetic fixes.
The Krishnapur optimality remark (hostile VALID WITH FIXES only; upper bound for discs of fixed radius, two-sided form needs radius ≥ 0.51) is
not verified and may appear only as a clearly labelled remark. NSV Question 12.4 (the exact order) remains open.
