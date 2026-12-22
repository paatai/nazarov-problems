Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): Problem 8 of Busemann and Petty in ℝ⁶

Only definitions, hypotheses and claims. Please prove or refute from this file alone. The statements of `blind_statements_A.md` (n = 4) and `blind_statements_A2.md` (n = 5) may be used, in particular Proposition 2 there, which holds for all n ≥ 3.

## Definitions

* A *body* is an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3; |·| is the volume in the respective dimension, κ_n = |Bⁿ|.
* σ is the uniform probability measure on S^{n−1}, E the mean with respect to σ, du the Lebesgue measure on S^{n−1}.
* ρ and h are the radial function and the support function of K. A_K(u) = |K∩u^⊥|.
* S_K is the surface area measure of K, S(K) = S_K(S^{n−1}).
* K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S^{n−1}. Every body has an isotropic linear image.
* K is *normalised* if Eρ^{n−1} = 1 (every body has a dilate with this property). Then a = A_K/κ_{n−1} has mean 1. Put N = |K|/κ_n, v = N^{(n−1)/n}, s₀ = N^{1/n}, x = h/s₀ (a function on S^{n−1}).
* For almost every w ∈ S^{n−1}, α(w) ∈ [0,π/2) is the angle between w and the outer normal of K at the boundary point ρ(w)w; sec α = (1+|∇log ρ|²)^{1/2}.

## Claims

**Proposition 3 (master inequality, all n ≥ 3).** Let K be a normalised body such that S_K is absolutely continuous with respect to du with the density C·A_K^{n+1}, C > 0 a constant. Let M be a bounded function of a, and P ≥ 0 and γ bounded functions of x, such that for almost every u ∈ S^{n−1}, with a = a(u) and x = x(u),

 a^{n+1}(1−x+P(x)) + (1−x^{−n})/n ≤ M(a) − γ(x).

Then

 1 + E[ρ^{n−1}(sec α−1) + ρ^{n−1}sec α·P(ρ cos α/s₀)] ≤ v·(1 + E M(a) − E γ(x)).

**Theorem A₆ (n = 6).** Let K ⊂ ℝ⁶ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁷ for almost every u ∈ S⁵, C > 0 a constant. Then K is an ellipsoid.

(The hypothesis of both statements is invariant under linear maps, with another constant C; see `blind_statements_A.md`, Proposition 1.)

## Black boxes

The Blaschke–Santaló inequality for origin-symmetric bodies; the isoperimetric inequality; the Brunn–Minkowski theorem; Lévy's isoperimetric inequality on the sphere; the spectrum of the Laplacian on S^{n−1}; the Funk–Hecke formula; the Faber–Krahn inequality on the sphere.

## Remarks

* The constructor's proof of Theorem A₆ ends with a finite computation (inequalities between explicit functions of one real variable, checked in interval arithmetic). A blind reader may use rigorous interval arithmetic, own code.
* A numerical attempt to refute Proposition 3 is possible only for ellipsoids that are not in isotropic position (they satisfy the hypothesis); this is also a useful check of the constants.

## Not claimed

Anything for n ≥ 7. Anything on the fifth Busemann–Petty problem.
