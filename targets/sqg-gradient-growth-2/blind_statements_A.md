Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1) — growth of the gradient for the critical SQG equation (problem N165)

Task: prove or refute each statement from this file alone. No other file of the project should be read.

## Definitions

**Equation.** On 𝕋² = (ℝ/2πℤ)² or on ℝ² consider the critical dissipative surface quasi-geostrophic equation

  θ_t + u·∇θ + Λθ = 0, u = ∇^⊥Λ^{−1}θ, Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂₂, ∂₁), θ(·,0) = θ₀.

In Fourier variables Λ has the symbol |k| and u has the symbol i(−k₂,k₁)|k|^{−1} (and û(0) = 0 on 𝕋²).

**Data.** (T) θ₀ ∈ C^∞(𝕋²); (R) θ₀ ∈ 𝒮(ℝ²) (Schwartz class). In both cases there is a unique global smooth solution θ, and ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞.

**The quantity.** For M > 0

  G_𝕋(M) := sup { sup_{t≥0} ‖∇θ(t)‖_∞ / ‖∇θ₀‖_∞ : θ₀ ∈ C^∞(𝕋²) not constant, ‖θ₀‖_∞ ≤ M },

and G_ℝ(M) is the same supremum over θ₀ ∈ 𝒮(ℝ²), θ₀ ≢ 0. Both functions are non-decreasing in M and ≥ 1. The ratio is invariant under θ(x,t) ↦ θ(μx, μt).

## Claims

**Theorem A (upper bound).** There is an absolute constant C such that for all M > 0

  G_𝕋(M) ≤ C e^{CM} and G_ℝ(M) ≤ C e^{CM}.

**Theorem B (lower bound).** There are absolute constants c > 0, a > 0 and M₀ such that for all M ≥ M₀

  G_𝕋(M) ≥ c (log M)^a and G_ℝ(M) ≥ c (log M)^a.

In particular G_𝕋(M) → ∞ and G_ℝ(M) → ∞ as M → ∞.

## Published theorems that may be used as black boxes

1. Global existence, uniqueness and smoothness of solutions of the equation above for the data (T): A. Kiselev, F. Nazarov, A. Volberg, *Global well-posedness for the critical 2D dissipative quasi-geostrophic equation*, Invent. Math. 167 (2007), 445–453, Theorem on p. 445; for the data (R): H. Choi, *Global well-posedness of slightly supercritical SQG equations and gradient estimate*, Nonlinearity 36 (2023), 2166–2192, Main Theorem 2. (Only existence, uniqueness and smoothness; not their gradient bounds.) By the change of variables θ(x,t) = MΘ(x,Mt) the same holds with Λ replaced by κΛ, κ > 0.
2. The maximum principle ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞: A. Córdoba, D. Córdoba, *A maximum principle applied to quasi-geostrophic equations*, Comm. Math. Phys. 249 (2004), 511–528.
3. For the inviscid equation θ_t + u·∇θ = 0 (same u): local existence and uniqueness in H^s, s > 2, and the continuation criterion "a smooth solution on [0,T) can be continued beyond T if ∫_0^T ‖∇θ(t)‖_∞ dt < ∞": P. Constantin, A. Majda, E. Tabak, *Formation of strong fronts in the 2-D quasigeostrophic thermal active scalar*, Nonlinearity 7 (1994), 1495–1533.
4. Textbook facts of harmonic analysis (Calderón–Zygmund theory, Sobolev and interpolation inequalities, commutator and product estimates in H^s), if stated with their hypotheses.

## What is NOT claimed

- The true order of growth of G is not determined; there is a large gap between Theorems A and B.
- No value of C, c, a, M₀ is claimed (a may be very small).
- No polynomial or exponential lower bound is claimed.
- Nothing is claimed about finite-time singularities of the inviscid equation.
- Nothing is claimed about the supercritical equation.

## What is known (for orientation only)

G_𝕋(M) ≤ C exp exp(CM) (Kiselev–Nazarov–Volberg, estimate (1.2)); G_ℝ(M) ≤ C_γ exp(C_γM^γ) for every γ > 1 (Choi, Main Theorem 2).
