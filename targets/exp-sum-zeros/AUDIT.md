# AUDIT — target exp-sum-zeros (P004-Q1 / P005-Q2; problem N125)

Claims (constructor_A.md, unaudited; Problem 1 itself is not settled): A1 (n = 2: N ≤ ⌈2r/π⌉, (P) iff δ ≤ π/2); A2 (collinear spectra, Langer;
classical); A3 (path-length bound, Khovanskii–Yakovenko; known); A4 (N ≤ (1+ε)(n−1) + C(ε)r, re-optimisation of Nazarov's Lemma 4.2; (P) for
l ≥ εn); A5 (HCIZ criterion: x_1..x_n lie in one zero set iff E exp(iΣ x_j d_j) = 0, d = diag(UΛU*)); A6′ (an (n−1)-fold zero at a: N(D(a,R)) ≤
(n−1) + eR; no other zero in D(a, 0.29√n) for n ≥ 64); A6s (n ≥ 120: no other zero in D(a, n/40)); A6u (ℓ¹ criterion); A6 (every disc of radius
0.26 contains ≤ n−1 zeros; Hayman 1973 has 0.025; uses the Meckes–Meckes concentration inequality on U(n)); A7 (repulsion near a tight cluster of
n−1 zeros; (P′) with δ ≈ 0.15 for discs near the cluster). Numerics: smallest disc with n zeros has radius π/2, ≤ 1.850, ≤ π/√2 for n = 2, 3, 4.

## Hostile audit (+ literature)
- Launched 2026-12-06 18:05 PT (bc-92675e14…, `audit_hostile.md`): all [proved] claims, citations (Langer, Khovanskii–Yakovenko, Nazarov's Lemma 4.2,
  HCIZ, Meckes–Meckes, Hayman, Tijdeman), novelty.
- Finished 18:51 PT (`audit_hostile.md`): **no claim wrong.** VALID: A1, A2, A4, A5, A6 (radius 0.26: Meckes–Meckes Cor. 17 (k = 1) checked in the
  source — LSI constant 6/N, constant 12, HS metric; β(0.26) = 0.127422 recomputed, β > 0 up to s ≈ 0.267), A6′, A6u, A7 (C₁ = 0.276/0.121,
  δ = 0.1535 recomputed). VALID WITH FIXES: A3 (F1: cite Khovanskii–Yakovenko 1996, Theorem 1 / Corollary 2 for (V4)), A6s (F2: add the
  monotonicity-in-n argument; margin m(n) > 0 iff n ≥ 117 for c = 1/40). Wording/attribution: F3 (A4: sign typo in the draft; Voorhoeve 1976 gives
  2(n−1) + (4/π)r, better than the ε = 1 case), F4 (A6 extends to Hayman's quasi-polynomials by Hurwitz's theorem), F5 (A5: analytic continuation
  wording; McSwiggen 2021 eq. (1.2)), F6 (A6′(i) is Hermite–Genocchi / B-spline; Mazanti–Boussaada–Niculescu 2021 for the two-point confluent case),
  F7, F8 (NOTE §3: Voorhoeve 1976, Nazarov's Lemma 4.2, KY Theorem 2, Rahman–Stankiewicz 1974), F9 (A8 wording).
- Novelty: A1, A2 KNOWN (Langer; Nazarov 1993 Lemma 1.3; Voorhoeve 1976); A3 KNOWN (Khovanskii–Yakovenko 1996, Theorem 2); A4 method known
  (Nazarov's Lemma 4.2), the (1+ε)(n−1) + C(ε)r statement NEW AFAWCT but routine; A5 identity known (HCIZ), the zero-set criterion NEW AFAWCT
  (mathematically immediate); A6 NEW AFAWCT (factor > 10 over Hayman's 0.025; known refinements of Hayman's other constants gain ≤ 2);
  A6′ (i) known, (ii), (iii) NEW AFAWCT; A6s, A6u, A7 NEW AFAWCT. Hayman's Theorem 7 and Tijdeman 1971 quoted correctly. Nazarov's Problem 1
  still open as far as we can tell (Khovanskii–Yakovenko 1996 §3.4 leave the boundedness of the Chebyshev excess open).

## Blind reconstructions (level 1)
- Blind A, launched 18:05 PT (bc-f8d21dea…, `blind_A.md`): A1, A4, A5, A6′.
  Finished by 19:04 PT: **all VALID (level 1)**; numerical checks in `code_blindA/`. A1 VALID (zeros form an arithmetic progression with step ≥ π;
  sin z attains the bound; for closed discs the condition is δ < π/2). A4 VALID (Nazarov's Lemma 4.2 argument with R = Kr: Blaschke factors plus
  Turán's segment lemma, re-derived from the power-sum lemma; K → ∞ gives 1 + ε). A5 VALID (HCIZ extended to complex arguments makes Φ_Λ a non-zero
  multiple of an entire divided-difference determinant; Hermite interpolation for repeated points). A6′ VALID ((i) Hermite–Genocchi; (ii) Jensen in
  strict form; (iii) a contour integral about the mean frequency — the reconstructor's proof gives (iii) for every n, not only n ≥ 64; that
  extension is not hostile-checked).
- Blind B, launched 18:05 PT (bc-b5f6f7ca…, `blind_B.md`): B1 = A6 (radius 0.26, RMS form), B2 = A6s (n/40), B3 = A7 (optional).  Finished by 18:48 PT: **all VALID (level 1)**; constants checked by interval arithmetic in `code_blindB/`.
  B1 VALID with a better radius: by HCIZ, n points are common zeros only if G = E_U exp(i·tr(XUΛU*)) = 0; averaging over SU(n) instead of U(n)
  (same law of UΛU*), with log-Sobolev/Poincaré constant 2/n for the HS metric, gives |G − 1| ≤ (10/3)s²√(1 + e^{16s²}) < 1 for s ≤ 0.3358, so every
  disc of radius 0.3358 (hence 0.26) contains ≤ n − 1 zeros. (With the Meckes–Meckes U(n) constant this crude bound reaches only 0.224; the
  constructor's 0.26 via Meckes–Meckes uses a finer tail integration — the hostile audit checks that computation.) B2 VALID for n ≥ 120 with radius
  n/40 (saddle point; comparison error ≤ 0.002 < 1), and the same bounds give radius 0.15n for n ≥ 120. B3 VALID with constant 0.0904 in place of
  0.28 (divide out the n − 1 zeros, then Jensen in D(ā, eR)).

## Verdict, part 1 (2026-12-06 18:53 PT; A1, A4, A5, A6′ await blind A)
- **VERIFIED (hostile + blind B), partial — Problem 1 stays open:** (1) A6: every disc of radius 0.26 contains at most n − 1 zeros of any
  p = Σ_{k≤n} c_k e^{iλ_k z}, |λ_k| ≤ 1 (RMS form: no p vanishes on n points of RMS spread ≤ 0.26) — Hayman 1973 had 0.025 (the blind
  reconstruction proves radius 0.3358 by an SU(n) log-Sobolev argument; that improvement is not yet hostile-checked); (2) A6s: if p has a zero of
  order n − 1 at a and n ≥ 120 (n ≥ 117 with F2), p has no other zero in D(a, n/40) (blind: also 0.15n for n ≥ 120, not yet hostile-checked);
  (3) A7: if n − 1 zeros of p have RMS spread s_a ≤ 0.1 about their centroid ā, then N_p(D(ā, R)) ≤ (n−1) + eR + 0.28 for all R, hence (P′) with
  δ ≈ 0.15 for discs near such a cluster (blind: constant 0.0904).

## Verdict, part 2 (19:05 PT)
- **VERIFIED (hostile + blind A):** A1 (n = 2: N ≤ ⌈2r/π⌉, Problem 1 for n = 2 iff δ ≤ π/2 — KNOWN, elementary), A4 (N ≤ (1+ε)(n−1) + C(ε)r,
  hence Problem 1 for l ≥ εn — method known (Nazarov's Lemma 4.2), statement new but routine; Voorhoeve 1976 is better at ε = 1), A5 (HCIZ
  criterion: x_1..x_n are common zeros of some p with spectrum Λ iff E exp(iΣ x_j d_j) = 0, d = diag(UΛU*) — identity known, criterion new as a
  stated tool), A6′ (an (n−1)-fold zero at a: p(a+u) = Cu^{n−1}φ(u), φ the Fourier–Laplace transform of the B-spline (known); N(D(a,R)) ≤ (n−1) + eR;
  no other zero in D(a, 0.29√n) for n ≥ 64 — (ii), (iii) new).
- Together with part 1 (A6, A6s, A7): all main claims of constructor A are VERIFIED; A2, A3 are known (Langer; Khovanskii–Yakovenko 1996, Theorem 2);
  A6u is hostile-VALID only (no blind check). Not verified: the reconstructors' improvements (radius 0.3358, repulsion 0.15n, cluster constant 0.0904,
  A6′(iii) for all n) and the Hurwitz extension F4 — a paper may include them only with complete proofs, flagged for blind checks by the paper audits.
