# AUDIT — target two-point-bellman (P120-Q4; problem N209)

Claims (constructor_A.md, unaudited): **answer NO.** Lemmas 1–3 (structure of two-point supersolutions; Fourier structure; master upper bound for
φ(x) − y²); Theorem A (Õ = (5/4)x₊² − y²: E Õ(f, |∇f|) ≤ 3(Ef)₊² + ½(Ef)₋² on every cube, yet the dyadic value is +∞, so no real M ≥ Õ satisfies (29) or even (25));
Theorem B (Õ_K = x² − y² − K·dist(x, {0,1}): the sharp cube bound is attained at x = 1/4 by 1{x₁ = x₂ = 1}, yet every supersolution exceeds it by 1/16);
Theorem C (the least supersolution is the value function of a relaxed cube problem: gradients perturbed by anything orthogonal to the past); Theorem D (the
source's L¹-Poincaré obstacle Õ = |x| − Λy: (i) no real supersolution for any Λ > 0 — explicit finite tree with the split a = 0, b = y worth 13/4 − π > 0;
(ii) for Λ = π/2 the cube bound F = |x| holds by Ben-Efraim–Lust-Piquard, tight at constants); computer-assisted: (25) alone cannot certify an L¹ constant
above 0.78393 < √(2/π). Open: an intrinsic positive criterion; smallest open case |x|^p − Λy^p, 1 < p < 2.

## Hostile audit (+ literature)
- Launched 2026-12-06 22:43 PT (bc-05b070e1…, `audit_hostile.md`).
- Finished by 23:13 PT (`audit_hostile.md`): **no fatal error; N209 is answered NO.** VALID: the interpretation, Lemmas 1–3, Theorems A, C, D(i), D(ii),
  Corollaries C1, D1. VALID WITH FIXES: Theorem B (wording: the obstacle is locally Lipschitz, not Lipschitz — F3), TP4 and §8(3b) (re-tag as known:
  Davis's constant s₁ ≈ 1.30693 is sharp for dyadic martingales — source line 191; Wang 1991; set C_D = s₁ instead of the numerical ≈ 1.303 — F1),
  TP6 (outdated context: σ(1) = 1 was proved in arXiv:2602.20462 by a method not of form (29) — F2).
- Novelty: Theorems A, B, C (relaxed-pair form), D(i) and the negative answer NEW AS FAR AS WE CAN TELL (none of the 7 OpenAlex citers or the 9 found in a
  second citation index addresses necessity; the question was called open in 2018 by one of the authors); D(ii) KNOWN (Ben-Efraim–Lust-Piquard); TP4's
  conclusion KNOWN (Davis; Wang 1991).

## Blind reconstruction (level 1)
- Launched 2026-12-06 22:43 PT (bc-a5d9c3b1…, `blind_reconstruction.md`): T1 (= Theorem A), T2 (= Theorem D), T3 (= Theorem C).
- Finished by 23:04 PT: **all VALID (level 1)**; answer to N209: NO; numerics agree. T1 VALID: (i) even with the sharper bound 2(Ef)₊² (via E|∇f|² ≥ 2 Var f − W₁
  and W₁ ≤ ½(‖f₊‖₂ + ‖f₋‖₂)²); (ii) ∫S(g)² = Var g, so one tall narrow spike gives +∞; (iii) dyadic Bellman induction, (29) ⇒ (25). T2 VALID: (i) an explicit
  self-similar finite tree (one b = 0 step, k doublings, one transfer step) with values T_N = α + ρT_{N−1}, ρ > 1, α/(ρ − 1) > Λ, so they diverge; (ii) a
  self-contained semigroup proof gives E|f − Ef| ≤ (π/2)E|∇f| in the cube normalisation ∂_j f = ½(f − f∘S_j) (so Λ = π/2 is correct). T3 VALID:
  concatenation, plus the vector form of (29) along the coordinate filtration. Hostile audit pending.

## Verdict (23:13 PT)
- **VERIFIED (hostile + blind): N209 answered NO.** Theorem A (Õ = (5/4)x₊² − y²: the cube inequality holds with F = 3x₊² + ½x₋² — the blind proof gives
  even 2x₊² — yet no real-valued two-point supersolution exists, not even one satisfying the dyadic condition (25)); Theorem D (the source's L¹-Poincaré
  obstacle |x| − Λy has no real supersolution for any Λ > 0, while for Λ = π/2 the cube bound F = |x| holds and is attained by constants; the π/2 normalisation
  confirmed by a self-contained semigroup proof in the blind reconstruction); Theorem C (the least supersolution above Õ is the value function of the
  relaxed cube problem — gradients perturbed by anything orthogonal to the past — answering 'which extremal problem the least M solves').
- Hostile-only (need a blind check before use as results): Theorem B (with F3), Corollaries C1, D1, the computer-assisted dyadic statement. Open: an intrinsic
  positive criterion; smallest open case |x|^p − Λy^p, 1 < p < 2.
