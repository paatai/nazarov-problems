# AUDIT — target exp-sum-zeros (P004-Q1 / P005-Q2; problem N125)

Claims (constructor_A.md, unaudited; Problem 1 itself is not settled): A1 (n = 2: N ≤ ⌈2r/π⌉, (P) iff δ ≤ π/2); A2 (collinear spectra, Langer;
classical); A3 (path-length bound, Khovanskii–Yakovenko; known); A4 (N ≤ (1+ε)(n−1) + C(ε)r, re-optimisation of Nazarov's Lemma 4.2; (P) for
l ≥ εn); A5 (HCIZ criterion: x_1..x_n lie in one zero set iff E exp(iΣ x_j d_j) = 0, d = diag(UΛU*)); A6′ (an (n−1)-fold zero at a: N(D(a,R)) ≤
(n−1) + eR; no other zero in D(a, 0.29√n) for n ≥ 64); A6s (n ≥ 120: no other zero in D(a, n/40)); A6u (ℓ¹ criterion); A6 (every disc of radius
0.26 contains ≤ n−1 zeros; Hayman 1973 has 0.025; uses the Meckes–Meckes concentration inequality on U(n)); A7 (repulsion near a tight cluster of
n−1 zeros; (P′) with δ ≈ 0.15 for discs near the cluster). Numerics: smallest disc with n zeros has radius π/2, ≤ 1.850, ≤ π/√2 for n = 2, 3, 4.

## Hostile audit (+ literature)
- Launched 2026-12-06 18:05 PT (bc-92675e14…, `audit_hostile.md`): all [proved] claims, citations (Langer, Khovanskii–Yakovenko, Nazarov's Lemma 4.2,
  HCIZ, Meckes–Meckes, Hayman, Tijdeman), novelty. Pending.

## Blind reconstructions (level 1)
- Blind A, launched 18:05 PT (bc-f8d21dea…, `blind_A.md`): A1, A4, A5, A6′. Pending.
- Blind B, launched 18:05 PT (bc-b5f6f7ca…, `blind_B.md`): B1 = A6 (radius 0.26, RMS form), B2 = A6s (n/40), B3 = A7 (optional).  Finished by 18:48 PT: **all VALID (level 1)**; constants checked by interval arithmetic in `code_blindB/`.
  B1 VALID with a better radius: by HCIZ, n points are common zeros only if G = E_U exp(i·tr(XUΛU*)) = 0; averaging over SU(n) instead of U(n)
  (same law of UΛU*), with log-Sobolev/Poincaré constant 2/n for the HS metric, gives |G − 1| ≤ (10/3)s²√(1 + e^{16s²}) < 1 for s ≤ 0.3358, so every
  disc of radius 0.3358 (hence 0.26) contains ≤ n − 1 zeros. (With the Meckes–Meckes U(n) constant this crude bound reaches only 0.224; the
  constructor's 0.26 via Meckes–Meckes uses a finer tail integration — the hostile audit checks that computation.) B2 VALID for n ≥ 120 with radius
  n/40 (saddle point; comparison error ≤ 0.002 < 1), and the same bounds give radius 0.15n for n ≥ 120. B3 VALID with constant 0.0904 in place of
  0.28 (divide out the n − 1 zeros, then Jensen in D(ā, eR)).
