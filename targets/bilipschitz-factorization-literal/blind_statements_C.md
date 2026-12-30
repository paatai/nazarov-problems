Curated by Paata Ivanisvili

# N082, literal question: statements for a blind reconstruction (constructor C)

Setting and claims only.

𝔻 = {|z| < 1}. q ∈ L^∞(𝔻) is real, ‖q‖ = ess sup|q|. A solution of ΔF+qF = 0 in 𝔻 is a real function F ∈ W^{2,p}_loc(𝔻) for all p < ∞ (for smooth q: a classical solution). Dh is the differential of a map h: 𝔻 → ℝ², I the identity matrix, ‖·‖ the operator norm.

Source: F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005), Section 7.1. There: for any solution F of ΔF+qF = 0 in 𝔻 with small smooth potential q there exist a harmonic function U: 𝔻 → ℝ, a positive function φ and a quasiconformal homeomorphism h of 𝔻 such that F = φ·(U∘h); it is asked whether h can be chosen to be C¹-smooth (or Lipschitz) with ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖). (First arXiv version: C^{-1} ≤ φ ≤ C.)

**Statement 1.** There are absolute constants ε₀ > 0 and C such that the following holds. If ‖q‖ ≤ ε₀ and F ≢ 0 is a solution of ΔF+qF = 0 in 𝔻, then there are a harmonic function U: 𝔻 → ℝ, a C¹ diffeomorphism h of 𝔻 onto 𝔻 with h(0) = 0, and a continuous function φ: 𝔻 → (0,∞) such that
 F = φ·(U∘h) in 𝔻, |φ−1| ≤ C‖q‖ in 𝔻, ‖Dh−I‖ ≤ C‖q‖ in 𝔻.
(So ‖dh‖, ‖dh^{-1}‖ ≤ 1+C'‖q‖, and h is (1+C'‖q‖)-bi-Lipschitz.)

**Statement 1' (weaker form, the literal question).** There are absolute constants ε₀ > 0 and L such that for ‖q‖ ≤ ε₀ and every solution F ≢ 0 in 𝔻 there are a harmonic function U: 𝔻 → ℝ and an L-bi-Lipschitz homeomorphism h of 𝔻 onto 𝔻 such that U∘h and F have the same sign at every point and L^{-1}|F| ≤ |U∘h| ≤ L|F|.

*Remarks.* (a) It is not claimed that φ solves the equation. (b) The constants do not depend on F: there is no assumption on the growth, the doubling index or the number of zeros of F.

Questions for the reader: Is Statement 1 (or at least Statement 1') correct as formulated? Give a proof or a counterexample. Does Statement 1 answer the question of the source as it is printed?
