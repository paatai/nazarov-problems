Curated by Paata Ivanisvili

# Statements for a blind reconstruction: target busemann-petty-8-dim-n (N113, a short common proof for n = 3, 4, 5)

Definitions, hypotheses and conclusions only. Do not read `constructor_A.md`, `NOTE.md`, `NOTES_shared.md` or `code_A/` of this target.

*Notation.* K ⊂ ℝⁿ is an origin-symmetric convex body, n ≥ 3; |·| is the volume in the respective dimension, κ_m the volume of the unit ball of ℝ^m, S = S^{n−1}, σ the uniform probability measure on S, E the mean with respect to σ, du = nκ_nσ the Lebesgue measure on S; ρ and h are the radial and the support function of K, S_K the surface area measure on S, A_K(u) = |K∩u^⊥|, ∇ the gradient on S. K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S. K is *normalised* if Eρ^{n−1} = 1. For a normalised K put a = A_K/κ_{n−1} (so E a = 1), N = |K|/κ_n, θ = (n−2)/n,

V₂ = Eρ^{n−2} + (4/(n−2)²)·E|∇ρ^{(n−2)/2}|²,

and for a, x > 0

Γ(a,x) = sup_{y≥x} [ a^{n+1}(1/y − y) + (2/n)(1 − y^{−n}) ].

**Statement 1 (all n ≥ 3).** Let K be normalised and dS_K = C·A_K^{n+1}du with a constant C > 0. Then V₂/N^θ − 1 ≤ E Γ(a, h/N^{1/n}).

**Statement 2 (n = 3, 4, 5).** Let K ⊂ ℝⁿ be isotropic and normalised, and not a ball. Then V₂/N^θ − 1 > E Γ(a, h/N^{1/n}).

**Statement 3 (n = 3, 4, 5).** Let K ⊂ ℝⁿ be an origin-symmetric convex body whose surface area measure is absolutely continuous with the density C·A_K(u)^{n+1} for almost every u, C > 0 a constant. Then K is an ellipsoid.

A computer-assisted proof of finitely many explicit inequalities in one real variable is acceptable in Statement 2, if it is made rigorous (interval or ball arithmetic, or exact arithmetic). It is enough to do n = 3; n = 4 and n = 5 use the same reduction.
