Curated by Paata Ivanisvili

# Statement for a blind reconstruction (level 1): a power lower bound for the growth of the gradient in the critical SQG equation (problem N165)

Task: prove or refute the statement from this file alone. No other file of the project should be read.

## Definitions

On 𝕋² = (ℝ/2πℤ)² or on ℝ² consider the critical dissipative surface quasi-geostrophic equation

  θ_t + u·∇θ + Λθ = 0, u = ∇^⊥Λ^{−1}θ, Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂₂, ∂₁), θ(·,0) = θ₀,

with data θ₀ ∈ C^∞(𝕋²), respectively θ₀ ∈ 𝒮(ℝ²). There is a unique global smooth solution (Kiselev, Nazarov, Volberg, Invent. Math. 167 (2007); Choi, Nonlinearity 36 (2023) on the plane), and ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞ (A. Córdoba, D. Córdoba, CMP 249 (2004)). For M > 0 let

  G_𝕋(M) := sup { sup_{t≥0} ‖∇θ(t)‖_∞ / ‖∇θ₀‖_∞ : θ₀ ∈ C^∞(𝕋²) not constant, ‖θ₀‖_∞ ≤ M },

and let G_ℝ(M) be the same supremum over θ₀ ∈ 𝒮(ℝ²), θ₀ ≢ 0.

## Claim

**Theorem B⁺.** There are absolute constants c > 0 and M₀ such that for all M ≥ M₀

  G_𝕋(M) ≥ c (M/log M)^{1/2} and G_ℝ(M) ≥ c (M/log M)^{1/2}.

Remarks. (1) By θ(x,t) = MΘ(x,Mt) the question is about solutions with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ C and the small dissipation κΛ, κ = 1/M: the claim is that some such solution (the datum may depend on κ) reaches a gradient of size c(κ log(1/κ))^{−1/2}. (2) If you obtain a smaller positive exponent, or a larger one, say so exactly; a complete proof of any fixed power M^a, a > 0, is already of interest. (3) The case of the plane may be deduced from the case of the torus if this is justified.

## What may be used

The theorems quoted above; for the inviscid equation local existence and uniqueness in H^s, s > 2, and the continuation criterion ∫₀^T‖∇θ‖_∞dt < ∞ (Constantin, Majda, Tabak, Nonlinearity 7 (1994)); textbook harmonic analysis with exact hypotheses.

## What is not claimed

The true order of growth; anything on finite-time singularities; values of constants.
