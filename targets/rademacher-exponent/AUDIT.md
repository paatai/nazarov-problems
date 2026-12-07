# AUDIT — target rademacher-exponent (P090-Q2, problem N080)

## Claims under audit (constructor A, finished 2026-12-07 14:40 PT; `constructor_A.md`)
- Theorem A: κ* ≤ 4 (improving NNS's 6), also with random constants: ∫_Q|f|² ≤ exp(C log⁴(2/μ(E))) ∫_E|f − b|²; log-integrability corollaries.
- Lemma 2.1/2.2 (dimension lemma): the spectral subspace of T_E for [0, μ(E)/2) has dimension < c_0^{−1} log(6/μ(E)) (NNS: log²) — trace argument +
  Hanson–Wright lower tail; Lemma 2.5: sharp up to constants; Corollary 2.3 replaces NNS §2.10; Lemma 2.4: few frequencies obey exponent 2.
- Open: Lemma DL (doubling at cost e^{O(log²)}) ⇒ κ* ≤ 3; Lemma 4.3 proves it for single-scale sets; Cantor-type sets heuristically blocked.

## Launched (2026-12-07 14:40 PT)
- Hostile audit (all claims + literature): bc-15efb54e… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: R1 = dimension lemma, R2 = sharpness, R3 = Theorem A, R4 = Lemma 2.4): bc-8eb161f7… →
  `blind_reconstruction.md`.
