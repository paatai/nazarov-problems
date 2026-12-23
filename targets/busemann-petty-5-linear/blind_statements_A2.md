Curated by Paata Ivanisvili

# Statements only: Problem 5 of Busemann and Petty in dimension six (problem N112, part A2)

Level 1: definitions, hypotheses, conclusions. (Level 2: `blind_hints_A2.md`; if you open it, say so in the report.)

**Definitions.** K ⊂ ℝⁿ is an origin-symmetric convex body (compact, convex, K = −K, with interior points). h(u) = max_{x∈K}⟨x,u⟩ and ρ(u) = max{t > 0: tu ∈ K}, u ∈ S^{n−1}. |K∩u^⊥| is the (n−1)-dimensional volume. An ellipsoid is a linear image of the unit ball. E is the mean over S^{n−1} with the normalized measure, ∇ the gradient on S^{n−1}, x₊ = max(x,0).

**Theorem 1 (computer-assisted proof).** Let K ⊂ ℝ⁶ be an origin-symmetric convex body such that h(u)·|K∩u^⊥| does not depend on u ∈ S⁵. Then K is an ellipsoid. (No smoothness, no further symmetry, no closeness to a ball is assumed.)

**Proposition 2.** Let n ≥ 2, let K ⊂ ℝⁿ be a convex body with 0 in its interior (symmetry is not needed). For every t > 0
 (n−1)·E[(t−ρ)₊/ρ] ≥ E[|∇log ρ|²·1_{ρ<t}].

**Published results may be used** (with exact hypotheses): the classical inequalities for convex bodies (Brunn–Minkowski, Blaschke–Santaló), spherical harmonics and the multipliers of the spherical Radon transform. Computations are allowed if they are rigorous (exact or interval arithmetic).

**Not claimed:** any other dimension; Problem 8; bodies that are not symmetric.
