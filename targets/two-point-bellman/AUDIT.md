# AUDIT — target two-point-bellman (P120-Q4; problem N209)

Claims (constructor_A.md, unaudited): **answer NO.** Lemmas 1–3 (structure of two-point supersolutions; Fourier structure; master upper bound for
φ(x) − y²); Theorem A (Õ = (5/4)x₊² − y²: E Õ(f, |∇f|) ≤ 3(Ef)₊² + ½(Ef)₋² on every cube, yet the dyadic value is +∞, so no real M ≥ Õ satisfies (29) or even (25));
Theorem B (Õ_K = x² − y² − K·dist(x, {0,1}): the sharp cube bound is attained at x = 1/4 by 1{x₁ = x₂ = 1}, yet every supersolution exceeds it by 1/16);
Theorem C (the least supersolution is the value function of a relaxed cube problem: gradients perturbed by anything orthogonal to the past); Theorem D (the
source's L¹-Poincaré obstacle Õ = |x| − Λy: (i) no real supersolution for any Λ > 0 — explicit finite tree with the split a = 0, b = y worth 13/4 − π > 0;
(ii) for Λ = π/2 the cube bound F = |x| holds by Ben-Efraim–Lust-Piquard, tight at constants); computer-assisted: (25) alone cannot certify an L¹ constant
above 0.78393 < √(2/π). Open: an intrinsic positive criterion; smallest open case |x|^p − Λy^p, 1 < p < 2.

## Hostile audit (+ literature)
- Launched 2026-12-06 22:43 PT (bc-05b070e1…, `audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 22:43 PT (bc-a5d9c3b1…, `blind_reconstruction.md`): T1 (= Theorem A), T2 (= Theorem D), T3 (= Theorem C).
- Finished by 23:04 PT: **all VALID (level 1)**; answer to N209: NO; numerics agree. T1 VALID: (i) even with the sharper bound 2(Ef)₊² (via E|∇f|² ≥ 2 Var f − W₁
  and W₁ ≤ ½(‖f₊‖₂ + ‖f₋‖₂)²); (ii) ∫S(g)² = Var g, so one tall narrow spike gives +∞; (iii) dyadic Bellman induction, (29) ⇒ (25). T2 VALID: (i) an explicit
  self-similar finite tree (one b = 0 step, k doublings, one transfer step) with values T_N = α + ρT_{N−1}, ρ > 1, α/(ρ − 1) > Λ, so they diverge; (ii) a
  self-contained semigroup proof gives E|f − Ef| ≤ (π/2)E|∇f| in the cube normalisation ∂_j f = ½(f − f∘S_j) (so Λ = π/2 is correct). T3 VALID:
  concatenation, plus the vector form of (29) along the coordinate filtration. Hostile audit pending.
