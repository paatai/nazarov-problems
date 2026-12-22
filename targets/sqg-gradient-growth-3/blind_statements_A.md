Curated by Paata Ivanisvili

# Blind statements — N165, target sqg-gradient-growth-3

Definitions, hypotheses and conclusions only.

**Definitions.** 𝕋² = (ℝ/2πℤ)². On 𝕋² or ℝ² let Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂_y, ∂_x), u = ∇^⊥Λ^{-1}θ. For κ > 0 consider
 (E_κ) θ_t + u·∇θ + κΛθ = 0, θ(·,0) = θ₀.
It is known that (E_κ) has a unique global smooth solution for θ₀ ∈ C^∞(𝕋²) and for θ₀ in the Schwartz class of ℝ².
For M > 0 let G_𝕋(M) be the supremum of sup_{t≥0}‖∇θ(t)‖_∞/‖∇θ₀‖_∞ over all solutions θ of (E_1) on 𝕋² with non-constant θ₀ ∈ C^∞(𝕋²), ‖θ₀‖_∞ ≤ M. Let G_ℝ(M) be the same supremum over all non-zero Schwartz functions θ₀ on ℝ² with ‖θ₀‖_∞ ≤ M.

**Known facts that may be used.** (1) c(M/log M)^{1/2} ≤ G(M) ≤ Ce^{CM} for large M, for G = G_𝕋 and G = G_ℝ. (2) If θ₀ ∈ C^∞(𝕋²) is non-zero, has mean zero and ‖θ₀‖_∞ ≤ M, then the solution of (E_1) on 𝕋² satisfies sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞.

**Statement A.** For every a < 4/7 there are c_a > 0 and M_a such that G_𝕋(M) ≥ c_aM^a and G_ℝ(M) ≥ c_aM^a for all M ≥ M_a.

**Statement B.** For every η ∈ (0,1/14) there are κ₀, c, C > 0 such that for every κ ∈ (0,κ₀] there is θ₀ ∈ C^∞(𝕋²) with mean zero, ‖θ₀‖_∞ ≤ C and ‖∇θ₀‖_∞ ≤ C, for which the solution of (E_κ) satisfies
 sup_{0≤t≤log(1/κ)}‖∇θ(t)‖_∞ ≥ cκ^{−1/2−η}.

**Optional.** Which exponent is the natural limit of your method in Statement A, and why?
