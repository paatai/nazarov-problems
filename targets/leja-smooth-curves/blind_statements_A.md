Curated by Paata Ivanisvili

# Statement for a blind check: Leja sequences on compact sets with smooth outer boundary

Problem N162 (Lebesgue constants of Leja points in the complex plane; source: V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), Art. 105699, arXiv:2111.04607).

## Definitions

- K ⊂ ℂ is compact. ‖p‖_K = max_K |p| for a polynomial p. K̂ is the polynomial hull of K, Ω the unbounded component of ℂ∖K, and Γ = ∂Ω the outer boundary of K. cap(K) is the logarithmic capacity.
- A **C^∞ Jordan curve** is the image of ℝ/2πℤ under an injective C^∞ map whose derivative never vanishes. A **C^∞ Jordan arc** is the image of [0,1] under an injective map that is C^∞ up to the endpoints and whose derivative (one-sided at the endpoints) never vanishes.
- **Hypothesis (S).** Γ is the union of finitely many pairwise disjoint sets Γ_1, …, Γ_N, each of which is a C^∞ Jordan curve or a C^∞ Jordan arc.
  Examples: closed Jordan domains with C^∞ boundary (for instance ellipses and their interiors), such domains with holes, the lemniscate sets {|P| ≤ 1} for a polynomial P without critical points on {|P| = 1}, finite unions of disjoint closed discs, C^∞ arcs, finite unions of disjoint intervals.
- For 0 < τ ≤ 1, a sequence (x_j)_{j≥0} in K is a **τ-Leja sequence** of K if x_0 ∈ K is arbitrary and, for every j ≥ 1, |w_j(x_j)| ≥ τ‖w_j‖_K, where w_0 = 1 and w_j(z) = ∏_{i<j}(z − x_i). It is a **Leja sequence** if τ = 1.
- For n ≥ 1, if x_0, …, x_{n−1} are distinct, L_{k,n}(z) = ∏_{0≤j<n, j≠k} (z − x_j)/(x_k − x_j) and Λ_n = max_{z∈K} Σ_{k=0}^{n−1} |L_{k,n}(z)| is the Lebesgue constant of interpolation at x_0, …, x_{n−1} on C(K).

## Theorem 1

Let K satisfy (S) and let 0 < τ ≤ 1. There is a constant C = C(K, τ) such that the following holds for every τ-Leja sequence (x_j) of K with x_j ∈ Γ for all j ≥ 1. (For τ = 1 the condition x_j ∈ Γ, j ≥ 1, is automatic by the maximum principle. The starting point x_0 is an arbitrary point of K, and C does not depend on it.) The points x_j are pairwise distinct, and for all n ≥ 1:

1. ‖w_n‖_K ≤ C n^C cap(K)^n;
2. |w_n′(x_k)| ≥ C^{−1} n^{−C} cap(K)^n for 0 ≤ k ≤ n−1;
3. Λ_n ≤ C n^C.

In particular, every Leja sequence of a compact set with C^∞ outer boundary (in the sense of (S)) has polynomially growing Lebesgue constants.

## What may be used without proof

Standard potential theory in the plane (Green functions, equilibrium measures, harmonic measure, Bernstein–Walsh inequality, positivity of the logarithmic energy of neutral measures; e.g. Ransford, *Potential Theory in the Complex Plane*, and Saff–Totik, *Logarithmic Potentials with External Fields*), elliptic regularity up to smooth boundaries, the Hopf boundary lemma, standard facts about pseudodifferential operators or Fourier series on the circle, and the Separation Lemma of the source paper (Lemma 1 there; valid for every regular compact K ⊂ ℂ): if g is the Green function of Ω with pole at ∞ (extended by 0), G(δ) = max{g(z) : dist(z, K) ≤ 2δ}, and (x_j)_{j<n} is τ-Leja in K, then |x_i − x_j| ≥ τδ e^{−nG(δ)} for all i ≠ j < n and every δ > 0.

## Not claimed

- Nothing about general uniformly perfect K ⊂ ℂ, about corners or cusps of the outer boundary, or about curves of finite smoothness.
- Nothing about τ-Leja sequences with τ < 1 whose points x_j (j ≥ 1) leave the outer boundary.
- No value of the exponent.
