Curated by Paata Ivanisvili

# Blind statements A — target `rademacher-exponent-2` (problem N080)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting and normalizations
- ξ_k (k ∈ ℤ) are independent Rademacher signs, P(ξ_k = 1) = P(ξ_k = −1) = ½, on a probability space (Ω, P); 𝕋 = ℝ/ℤ with normalized Lebesgue measure m; Q = Ω × 𝕋, μ = P × m; e(θ) = e^{2πiθ}.
- L²_RF is the space of Rademacher Fourier series f(ω,θ) = Σ_{k∈ℤ} ξ_k(ω) a_k e(kθ), (a_k) ∈ ℓ²(ℤ), a_k ∈ ℂ, a closed subspace of L²(Q); ‖f‖ = (∫_Q|f|²dμ)^{1/2} = (Σ|a_k|²)^{1/2}.
- A *random constant* is a function b ∈ L^∞(Ω) (complex valued), regarded as the function b(ω,θ) = b(ω) on Q; ‖b‖_∞ is its L^∞ norm.
- κ* is the infimum of the κ > 0 for which there is C_κ < ∞ such that ∫_Q|f|²dμ ≤ exp(C_κ log^κ(2/μ(E))) ∫_E|f|²dμ for all f ∈ L²_RF and all measurable E ⊂ Q with μ(E) > 0.

## Claims
**Theorem 1.** There is an absolute constant C such that for every f ∈ L²_RF, every random constant b with ‖b‖_∞ < ‖f‖/20, and every measurable E ⊂ Q with μ(E) > 0,

  ∫_Q |f|² dμ ≤ exp( C · log²(2/μ(E)) · max{1, log log(2/μ(E))} ) · ∫_E |f − b|² dμ.

**Corollary 2.** κ* = 2.

**Corollary 3 (log-integrability).** There is an absolute constant C such that for every f ∈ L²_RF with ‖f‖ = 1 and every p ≥ 1

  ∫_Q |log|f||^p dμ ≤ (Cp)^{2p} (log(e+p))^p.

## What may be used
- F. Nazarov, A. Nishry, M. Sodin, *Log-integrability of Rademacher Fourier series, with applications to random analytic functions*, Algebra i Analiz 25 (2013), no. 3, 147–184 = St. Petersburg Math. J. 25 (2014) 467–494, arXiv:1301.0529: any numbered statement, with its exact hypotheses. There the inequality of Theorem 1 is proved with log⁶(2/μ(E)) in the exponent (Theorems 1.1 and 2.1), and Section 4 contains the example showing κ* ≥ 2.
- F. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, St. Petersburg Math. J. 5 (1994) 663–717 (Turán-type lemma for exponential polynomials on measurable sets).
- Standard textbook inequalities for Rademacher sums and chaoses (Khinchine, hypercontractivity, Hanson–Wright).

## Not claimed
The inequality with exponent exactly 2, i.e. without the factor max{1, log log(2/μ(E))}, is not claimed; no numerical value of C; nothing about improvements after discarding an event of small probability; nothing for other random coefficients.

## Question on the sheet (for the match)
Nazarov–Nishry–Sodin, Section 1.2, after Theorem 1.1 (exponent 6): "The power 6 on the RHS is not the best possible, but we will show that it cannot be replaced by any number less than 2." The sheet asks for κ*. Say whether Theorem 1 and Corollary 2 answer this, and whether an exponent smaller than 6 is in print.
