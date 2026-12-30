Curated by Paata Ivanisvili

# N082: Theorem 1 of constructor_C.md compared with the question in Section 7.1 of the source (Tuesday 29 December 2026, 19:30 PT)

Texts read: arXiv v1 (25 February 2004, p. 31) and arXiv v2 (June 2004, p. 30, the last arXiv version). The printed journal text (Amer. J. Math. 127 (2005)) was not accessible; the sheet quotes v2.

| Source, Section 7.1 | Theorem 1 |
|---|---|
| "for any solution F to the Schrödinger equation ΔF+qF = 0 in the disc 𝔻" | every real solution F ≢ 0 in 𝔻; no assumption on growth or zeros |
| "with small smooth potential q" (Section 3: ‖q‖ = max\|q\| < ε₀, ε₀ a small numerical constant; v1: ‖q‖ ≤ ϵ) | q ∈ L^∞ real, ‖q‖ ≤ ε₀ absolute; smooth q included |
| "there exist a harmonic function U: 𝔻 → ℝ" | the same |
| "a positive function φ"; v1: "0 < C⁻¹(ϵ) ≤ φ ≤ C(ϵ)" | φ continuous, \|φ−1\| ≤ C₀‖q‖ |
| "a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h)" | h maps 𝔻 onto 𝔻, h(0) = 0 (as in Lemma 3.4), dilatation ≤ 1+C‖q‖, same identity |
| "whether h can be chosen to be C¹-smooth (or Lipschitz)"; v1: only "C¹-smooth" | h is a C¹ diffeomorphism of 𝔻 |
| "with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)"; v1: C(ϵ) | ‖dh‖, ‖dh⁻¹‖ ≤ 1+2C₀‖q‖, even ‖dh−I‖ ≤ C₀‖q‖ |

*Quantifiers.* In the source F comes first, then U, φ, h exist; Theorem 1 has the same order. **So the printed question is answered: yes,** in both versions of the text and for the stronger alternative C¹.

*The intended use.* "Such a result would immediately remove the double logarithm in the area estimates presented in Theorems 1.4 and 3.2." This works: let F(0) = 0. Then U(0) = 0, {F > 0} = h⁻¹({U > 0}), and the Jacobian of h⁻¹ is ≥ c, so Theorem 2.2 of the source gives Area{F > 0} ≥ c·Area{U > 0} ≥ c'/log β*(𝔻,U). Since |h(z)| ≤ 2|z| and ½|F| ≤ |U∘h| ≤ 2|F|, β(𝔻,U) ≤ log 4+β(𝔻,F)+β(½𝔻,F) ≤ C β*(F). So Area{F > 0} ≥ c/log β*(F), which is Theorem 3.2 without √loglog; Section 5 of the source then gives Theorem 1.4 with a/log λ. (N081 had already been settled by another method. Here only bounds for dh⁻¹, φ and h(0) = 0 are used, not that φ is a solution.)

*One difference, to be stated openly.* In Lemmas 3.3, 3.4 the function φ is a positive **solution** of the same equation, constructed from q alone. Section 7.1 recalls it only as "a positive function φ". The φ of Theorem 1 is not a solution in general.

*Stronger versions.*
- φ = the function of Lemma 3.3, or any positive solution that is fixed before F (not constant in ½𝔻): **false** for every constant ((A1), (A2) of the sheet).
- φ a positive solution chosen after F: **open** for an arbitrary constant C(‖q‖); **false** with constants 1+M‖q‖ ((A3) of the sheet). This version is the restatement of this project, not the printed sentence.
