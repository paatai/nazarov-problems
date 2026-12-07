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

## Blind reconstruction, level 1 (bc-8eb161f7…, `blind_reconstruction.md`), finished 2026-12-07 15:01 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3, NNS (read in full) and Hanson–Wright only, own proofs. **R1–R4 VALID**:
- R1 (dimension lemma): Hanson–Wright gives a lower tail e^{−cd} for Σ_j|g_j|² over a basis of a d-dimensional bad subspace; a trace bound then gives
  d < c_0^{−1} log(6/ν).
- R2 (sharpness): E = {ξ_{2j} = ξ_{2j+1}, j < d} × [−¼, ¼] and span{φ_{2j} − φ_{2j+1}}: ∫_E|g|² = (1 − 2/π)ν‖g‖² exactly, so the dimension is ≥ log_2(1/ν) − 1.
- R3 (κ* ≤ 4): VALID with exponent 4; NNS's bad subspace involving the random constant b is controlled by R1 at the cost of one extra dimension. The
  naive substitution (as phrased in the blind statement) is false in two places, fixed in the blind's §3.9: the bad subspace must be redefined through
  T_E, and the long-sections step must be redone, which needs n ≥ C log(2/μ).
- R4 (few frequencies): the L² Turán lemma on each section plus Jensen gives (C/μ)^{2N+1}, i.e. exponent 2.
Status: R1–R4 blind-verified; hostile audit (bc-15efb54e…) running — it should confirm that constructor A's proof contains (or needs) the two
repairs of the blind's §3.9.

