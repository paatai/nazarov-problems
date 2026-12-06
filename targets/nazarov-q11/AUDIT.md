# AUDIT — target nazarov-q11 (W001-Q11, Nazarov's "Unsolved problems" page, problem 11)

Claims (constructor_A.md): (1) negative answer on the circle — Φ = (1+e^{2it})^{−1/2}, f = Φ + e^{−it}\bar Φ, g = e^{it}Φ + e^{−2it}\bar Φ:
complementary spectra, f, g ∈ L^p for all p < 2, f\bar g = 1 + sgn cos t, ∫ f\bar g = 1 ≠ 0; (2) family with f\bar g ≡ 1 (Theorem G);
(3) negative answer on R (spectra at distance ≥ 1/2); (4) equivalence with hereditary completeness of exponentials in L²(w);
(5) positive results for eventually periodic spectra with nested end patterns.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:53 PT. File: `blind_reconstruction.md`.
- Phase 1: same counterexample found independently (key fact: e^{it}Φ² = 1/(2cos t) is real; f = 2Φ·1_{cos t>0}; spec f =
  {0,2,4,…} ∪ {−1,−3,…}, spec g the complement; f, g ∈ L^p iff p < 2; f\bar g = 2·1_{cos t>0}; ∫ f\bar g dm = 1); line case by
  multiplying with a Schwartz function with Fourier support in (−1/2, 1/2).
- Phase 2: constructor's Theorem 1 is this pair; its line theorem uses the same transfer; Theorem G checked by hand and numerically.
- Verdict: **VALID** for claims (1), (2), (3). Claims (4), (5) not covered.

## Hostile audit (+ literature)
- Pending (`audit_hostile.md`).
