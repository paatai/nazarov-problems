# AUDIT — target sqg-gradient-growth (P039-Q2, problem N165)

## Claims under audit (constructor A, finished 2026-12-07 13:24 PT; `constructor_A.md`)
- Theorem 1 (with Proposition 2.1): on 𝕋², G_𝕋(M) → ∞ (no rate) — rescaling θ = MΘ(x, Mt) gives SQG with viscosity 1/M; vanishing viscosity transfers
  inviscid gradient growth (Drivas–Elgindi–Jeong, Invent. Math. 2024, Thm 3.10).
- Theorem 2: G ≡ 1 for M ≤ m_0 ≈ 0.0608 (𝕋² and ℝ²; probably known in substance).
- Theorem 3 (+3′): explicit datum (M/2)(f(x_1) − f(x_2)), f = sin x + ¼cos 2x: d⁺/dt log‖∇θ‖_∞ at 0 = M/8 − 4/3, so G > 1 for M > 32/3 (𝕋², ℝ²).
- Proposition 6.1, Corollary 6.3: explicit transfer G_𝕋(M) ≥ K for M ≥ C S_K P_K e^{L_K} H_K²/K³; a Type-I inviscid blow-up would make G polynomial.
- ℝ²: G_ℝ → ∞ conditional on an ℝ² inviscid growth example. Lemma 6.2 (saddle mechanism) failed as stated. Missing: Lemma Q (explicit inviscid growth).
- Numerics: G(M) ≳ M/25 for the saddle datum at M = 32–96 (evidence only).

## Launched (2026-12-07 13:24 PT)
- Hostile audit (all claims + literature): bc-7c50c2b1… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Prop. 2.1 + Thm 1, S2 = Thm 2, S3 = Thm 3, S4 = Prop. 6.1 + Cor. 6.3): bc-00bd80a8… →
  `blind_reconstruction.md`.
