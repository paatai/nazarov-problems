Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1)

## Definitions
- The plane is R² = C. B is the closed unit disc. For θ ∈ R put e_θ = (cos θ, sin θ) and L_θ = {x ∈ R² : ⟨x, e_θ⟩ = 1}, the line tangent to the unit circle at e_θ.
- A convex body is a compact convex set with non-empty interior. ρ_K(φ) = max{t ≥ 0 : t e_φ ∈ K} is its radial function (for bodies with 0 in the interior).
- For a convex body K with B ⊂ int K, the tangent-chord function is ℓ_K(θ) = length(K ∩ L_θ), θ ∈ R.
- Rot denotes the rotation of the plane by the angle π/2 about the origin.
- For a 2π-periodic function h ∈ C^k(R), ‖h‖_{C^k} = max_{0≤i≤k} sup |h^{(i)}|.

## The question
(J. A. Barker, D. G. Larman, Discrete Math. 241 (2001), 79–96; Problem 5 of M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open questions*, 2023.)
Do there exist two convex bodies K₁, K₂ ⊂ R² containing the disc of radius 1 in their interiors such that length(K₁ ∩ L_θ) = length(K₂ ∩ L_θ) for every θ, but K₁ ≠ K₂?

## Claim
**Theorem 1.** For every integer k ≥ 2 and every ε > 0 there is a convex body K ⊂ R² with the following properties.
1. K = −K; the boundary of K is a C^∞ curve with positive curvature.
2. ‖ρ_K − √2‖_{C^k} < ε; in particular B ⊂ int K (for ε < √2 − 1).
3. ℓ_K(θ + π/2) = ℓ_K(θ) for all θ ∈ R. Equivalently, ℓ_K = ℓ_{Rot K}.
4. Rot K ≠ K.

**Consequence.** The answer to the question is yes: K₁ = K and K₂ = Rot K. So the planar uniqueness statement of Barker and Larman is false, also if both bodies are required to be centrally symmetric, to have C^∞ boundaries of positive curvature, and to be as close as we like in C^k to the disc of radius √2.

## Black boxes
Only textbook facts may be used: the implicit function theorem, the contraction principle, Cauchy's estimates, the Schwarz lemma, the theorem of Arzelà and Ascoli, and the fact that a closed regular plane curve with positive curvature and total curvature 2π bounds a strictly convex body. If a stronger published theorem is used, it has to be quoted exactly, with a check of its hypotheses.

## Not claimed
- Nothing is claimed about bodies near discs of other radii, about real-analytic bodies, or about explicit bodies or explicit constants.
- Nothing is claimed in dimension n ≥ 3.
- It is not claimed that K differs from Rot K by a fixed amount as ε → 0; it cannot, by item 2.
