Curated by Paata Ivanisvili

# Blind statement for Theorem H⁺ — target sqg-gradient-growth-8 (N165)

Prove or refute the statement from the definitions. Allowed: global smooth solutions and the maximum principle for the critical SQG equation, standard facts on Λ and Riesz transforms; the statements 5, 7, 8 of `blind_inputs/n165_8_blind_statements.md` (8 also with |I'| ≥ 200Λ₀ρ/b in place of |I'| ≥ h₀/b); Lemmas 7.1, 7.2, 7.4, formula (7.6) and Key lemma 1 of `blind_inputs/n165_8_level2.md`.

## Notation
Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂_y,∂_x). (SQG_κ): Θ_t+u·∇Θ+κΛΘ = 0, u = ∇^⊥Λ^{-1}Θ, κ > 0, smooth solutions on a torus.

## Statement
**H⁺.** For every ε ∈ (0,1/40) there is κ₀(ε) > 0 such that for every κ ∈ (0,κ₀(ε)) there are a torus and a smooth Θ₀ on it with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−5ε}, whose solution of (SQG_κ) has one of the following properties.
(A) At some time t ≤ κ^{−ε} there is a point z with |∇Θ(z,t)| = ‖∇Θ(t)‖_∞ and −e·∂_eu(z,t) ≥ κ^{−1+6ε}, where e = ∇Θ(z,t)/|∇Θ(z,t)|.
(B) There are a straight line ℓ with unit normal e, on which Θ = 0 and u·e = 0 for all times, a number ρ ≤ κ^{1−5ε} and a time interval I' ⊂ [0,κ^{−ε}] of length ≥ log(1/κ)·ρκ^{−ε}, such that for every t ∈ I' there is a point z ∈ ℓ at which ∇u(z,t) is diagonal in the directions (ℓ,e) with the entries (a,−a), a ≥ κ^{−1+6ε}.

## Not claimed
Any new bound for the growth of ‖∇Θ‖_∞.
