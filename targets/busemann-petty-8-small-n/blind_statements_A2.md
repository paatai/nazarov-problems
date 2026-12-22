Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): Problem 8 of Busemann and Petty in ℝ⁵

Only definitions, hypotheses and claims. Please prove or refute from this file alone. (The case n = 4 is `blind_statements_A.md`; its statements may be used.)

## Definitions

* A *body* is an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3; |·| is the volume in the respective dimension, κ_n = |Bⁿ|.
* σ is the uniform probability measure on S^{n−1}, E the mean with respect to σ, du the Lebesgue measure on S^{n−1}.
* ρ and h are the radial function and the support function of K. A_K(u) = |K∩u^⊥|.
* S_K is the surface area measure of K, S(K) = S_K(S^{n−1}).
* K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S^{n−1}. Every body has an isotropic linear image.
* K is *normalised* if Eρ^{n−1} = 1 (every body has a dilate with this property). Then a = A_K/κ_{n−1} has mean 1. Put V = S(K)/(nκ_n), N = |K|/κ_n, v = N^{(n−1)/n}.
* For a, x > 0: Γ(a,x) = max_{y≥x} [a^{n+1}(1−y) + (1−y^{−n})/n].

## Claims

**Proposition 2 (all n ≥ 3).** Let K be a normalised body such that S_K is absolutely continuous with respect to du with the density C·A_K^{n+1}, C > 0 a constant. Then
V/v − 1 ≤ E Γ(a, h/N^{1/n}).

**Theorem B₅ (n = 5).** Let K ⊂ ℝ⁵ be an isotropic normalised body. Then
V/v − 1 ≥ E Γ(a, h/N^{1/5}), with equality only for the unit ball.

**Theorem A₅ (n = 5).** Let K ⊂ ℝ⁵ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁶ for almost every u ∈ S⁴, C > 0 a constant. Then K is an ellipsoid.

(The hypothesis of Proposition 2 and of Theorem A₅ is invariant under linear maps, with another constant C; see `blind_statements_A.md`, Proposition 1.)

## Black boxes

The Blaschke–Santaló inequality for origin-symmetric bodies; the isoperimetric inequality; the Brunn–Minkowski theorem; the spectrum of the Laplacian on S^{n−1}; the Funk–Hecke formula; the Faber–Krahn inequality on the sphere (among open sets of given measure a geodesic ball has the smallest first Dirichlet eigenvalue).

## Remarks

* The constructor's proof of Theorem B₅ ends with a finite computation in interval arithmetic (inequalities between explicit functions of one real variable). A blind reader may use rigorous interval arithmetic, own code.
* A numerical attempt to refute Theorem B₅ is also useful.

## Not claimed

Anything for n ≥ 6. Anything on the fifth Busemann–Petty problem.
