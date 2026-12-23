Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1) — dissipative SQG with a force (problem N164)

Task: prove or refute each statement from this file alone. No other file of this folder should be read. If you do not get through with level 1, ask for `roadmap_A.md` (level 2), which contains intermediate statements without proofs.

## Definitions

𝕋² = (ℝ/2πℤ)². Λ = (−Δ)^{1/2} is the Fourier multiplier |k|, ∇^⊥ = (−∂₂,∂₁), and 𝒰 = ∇^⊥Λ^{−1} is the multiplier i(−k₂,k₁)|k|^{−1} for k ≠ 0, with the value 0 at k = 0. Λ^{2α} is the multiplier |k|^{2α}. C^{1,ϵ}(𝕋²), 0 < ϵ < 1, is the usual Hölder space with the norm ‖g‖_∞+‖∇g‖_∞+sup_{x≠y}|∇g(x)−∇g(y)|/|x−y|^ϵ. All functions are real.

## Claims

**Theorem 1.** There are α₀, ϵ ∈ (0,1/4) such that for every α ∈ (0,α₀) and every κ > 0 there are T ∈ (0,1] and functions θ, f, even in x, with

- θ ∈ C^∞([0,T)×𝕋²), f ∈ C^∞([0,T)×𝕋²) ∩ C([0,T]; C^{1,ϵ}(𝕋²)), sup_{0≤t≤T}‖f(t)‖_{C^{1,ϵ}} ≤ κ;
- θ_t + 𝒰θ·∇θ + Λ^{2α}θ = f on [0,T)×𝕋²;
- ∫₀^T‖∇θ(t)‖_{L^∞}dt = ∞.

If the condition with κ is dropped, one can have θ(0,·) = 0 in addition.

**Lemma R.** Let 0 < α < 1/2 and let m ≥ 3 be an integer. Suppose that for every θ₀ ∈ C^∞(𝕋²) with mean value 0 the equation θ_t + 𝒰θ·∇θ + Λ^{2α}θ = 0, θ(0) = θ₀, has a solution in C^∞([0,∞)×𝕋²). Then for all A, T > 0

sup{‖θ(t)‖_{H^m} : 0 ≤ t ≤ T, θ₀ ∈ C^∞(𝕋²) with mean value 0, ‖θ₀‖_{H^m} ≤ A} < ∞.

## What may be used as a black box

1. Standard facts on singular integrals, Sobolev and Hölder spaces, commutator and product estimates, and the local theory of the equation in H^s, s > 2.
2. The following part of the manuscript L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026: Section 6 (equation for the level sets, Lemmas 6.1 and 6.2), Section 7 up to and including Corollary 7.3 and (7.18) (linearization at a shear flow), Section 8 (a slowly growing perturbation, Lemma 8.1). The manuscript is not refereed. Its main theorem (blow-up without force and without dissipation) may not be used as a black box.

## What is NOT claimed

Nothing is claimed about the equation without force (f = 0) for α > 0, about α that is not small, about explicit values of α₀ and ϵ, or about forces that are smoother than C^{1,ϵ} up to the time T.
