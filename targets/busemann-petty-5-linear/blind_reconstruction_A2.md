Curated by Paata Ivanisvili

# Blind reconstruction A2: target `busemann-petty-5-linear`, part A2 (Problem 5 of Busemann and Petty in ℝ⁶)

**Log (Pacific time, 22 December 2026).** 14:17 start. 14:42:49: `blind_hints_A2.md` opened, so Theorem 1 is at level 2. 15:04: route complete, computations running (see below); Theorem 1 is not yet confirmed. *Status at 14:42, level 1 (hints not opened):* Proposition 2 proved. Theorem 1: route with the flux inequality and spherical harmonics set up; the flux inequality alone is not sufficient (numerical search), the energy inequality of Proposition 2 has to be combined with it.

## Proposition 2: PROVED (level 1)

Let g = 1/ρ = ‖·‖_K on S = S^{n−1}. The gauge ‖·‖_K is convex and homogeneous of degree 1 on ℝⁿ, so its distributional Laplacian is a nonnegative measure. For a function of degree 1 with restriction g to S this says Δg+(n−1)g ≥ 0 on S in the sense of distributions:
 (n−1)E[ψg] ≥ E⟨∇ψ,∇g⟩ for every Lipschitz function ψ ≥ 0 on S.
Take ψ = (t−ρ)₊ = (t−1/g)₊. It is Lipschitz, because g is Lipschitz and bounded from below by a positive constant. Almost everywhere ∇ψ = 1_{ρ<t}g^{−2}∇g, and g^{−2}|∇g|² = |∇log g|² = |∇log ρ|². As ψg = (t−ρ)₊/ρ, this is the assertion. ∎
