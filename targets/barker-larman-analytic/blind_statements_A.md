Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): real-analytic planar bodies with equal tangent chords

Target `barker-larman-analytic` (problem N116). Tuesday 22 December 2026. This file contains definitions and claims only. Prove or refute each claim from this file alone.

## Definitions
- The plane is R² = C. B is the closed unit disc. For θ ∈ R put e_θ = (cos θ, sin θ) and L_θ = {x ∈ R² : ⟨x, e_θ⟩ = 1}, the line tangent to the unit circle at e_θ.
- A convex body is a compact convex set with non-empty interior. For a convex body K with 0 in its interior, ρ_K(φ) = max{t ≥ 0 : t e_φ ∈ K} is its radial function.
- **The tangent-chord map** assigns to a convex body K with B ⊂ int K the function ℓ_K(θ) = length(K ∩ L_θ), θ ∈ R. (The line L_θ contains the interior point e_θ of K, so ℓ_K(θ) > 0. The function ℓ_K has period 2π.)
- For a 2π-periodic function h ∈ C^k(R), ‖h‖_{C^k} = max_{0≤i≤k} sup |h^{(i)}|.
- "∂K is a real-analytic curve with positive curvature" means: ∂K has a parametrization by a 2π-periodic real-analytic function R → R² with non-vanishing derivative, and its curvature is positive everywhere.
- For an integer N ≥ 4, Rot = Rot_N denotes the rotation of the plane by the angle 2π/N about the origin. Always ℓ_{Rot K}(θ) = ℓ_K(θ − 2π/N).

## The question
(J. A. Barker, D. G. Larman, Discrete Math. 241 (2001), 79–96, Conjecture 2; Problem 5 of M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open questions*, 2023.) Is a convex body K ⊂ R² with B ⊂ int K determined by the function ℓ_K? The claims below say: no, not even among bodies with real-analytic boundaries that are as close as we like to a given disc.

## Claims

**Theorem A.** Let N ≥ 4 be an even integer, let p be an integer with 1 ≤ p < N/2 that is coprime to N, and put β = πp/N. For every integer k ≥ 2 and every ε > 0 there is a convex body K ⊂ R² with the following properties.
1. ∂K is a real-analytic curve with positive curvature, and Rot(Rot K) = K. If N is divisible by 4, then K = −K.
2. ‖ρ_K − sec β‖_{C^k} < ε, and B ⊂ int K.
3. ℓ_K(θ + 2π/N) = ℓ_K(θ) for all θ ∈ R. Equivalently, ℓ_K = ℓ_{Rot K}.
4. Rot K ≠ K.

**Corollary B.** Let r ≥ 1. For every integer k ≥ 2 and every ε > 0 there are two different convex bodies K₁, K₂ ⊂ R² with ℓ_{K₁} = ℓ_{K₂} such that, for i = 1, 2: K_i = −K_i, ∂K_i is a real-analytic curve with positive curvature, B ⊂ int K_i, and ‖ρ_{K_i} − r‖_{C^k} < ε. One can take for K₂ a rotation of K₁ about the origin.

**Addendum C (second priority).** Let N, p, β be as in Theorem A. There are numbers ρ₁ > 0, δ₀ > 0, c > 0, C > 0, depending only on N and p, and convex bodies K_δ, 0 < δ ≤ δ₀, with the properties 1, 3, 4 of Theorem A and with B ⊂ int K_δ, such that ρ_{K_δ} extends to a holomorphic function in the strip |Im φ| < ρ₁ with |ρ_{K_δ} − sec β| ≤ Cδ in this strip, and max_{φ∈R} |ρ_{K_δ}(φ) − ρ_{Rot K_δ}(φ)| ≥ cδ.

## Rules for black boxes
- Only textbook facts may be used without proof. If a published theorem beyond a textbook is used, quote it exactly, with a check of all its hypotheses.
- The statement of Theorem A with C^∞ in place of "real-analytic" has been proved elsewhere in this project. It must not be used as a black box, and it does not imply the claims above. If you know a proof of it, say so in your report, and say which parts of your proof come from it.
- Do not open: any other file of this folder, any folder or file whose name contains `barker-larman`, the problem sheet of N116, the catalogue entries on this problem, and public copies of this repository.

## Not claimed
- Nothing is claimed about pairs of bodies that are not rotations of each other, about explicit bodies, explicit constants, or algebraic curves.
- For N ≡ 2 modulo 4 it is not claimed that K is centrally symmetric.
- Nothing is claimed in dimension n ≥ 3, and nothing for an inner body that is not a disc.
- It is not claimed that K and Rot K differ by a fixed amount as ε → 0; by property 2 they cannot.
- No uniformity in N and p is claimed.

## What to deliver
For each claim: VALID (with your own complete proof), VALID WITH FIXES, INVALID (with a counterexample or the exact step that fails), or NOT RECONSTRUCTED (name the smallest missing step). Order of priority: Theorem A for N = 4, p = 1; Theorem A in general; Corollary B; Addendum C. Numerical computations are evidence only.
