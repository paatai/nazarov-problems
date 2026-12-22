Curated by Paata Ivanisvili

# Statements for a blind check (target `leja-complex-5`, problem N162)

**Definitions.** K ⊂ ℂ is compact and infinite. Ω is the unbounded component of ℂ∖K, Γ = ∂Ω (the outer boundary), μ the equilibrium measure of K, a probability measure on Γ (all sets below have positive capacity), D(z,r) = {|ζ − z| < r}, ‖f‖_K = max_K|f|.
Assumptions on K, with constants c_0 ∈ (0,1) and B ≥ 1:
- **(U)** for every a ∈ Γ and 0 < r ≤ diam Γ there is z ∈ Γ with c_0 r ≤ |z − a| ≤ r;
- **(D)** μ(D(a,2r)) ≤ B μ(D(a,r)) for every a ∈ Γ and 0 < r ≤ diam Γ.

For x_0, x_1, … ∈ K let w_0 = 1 and w_n(z) = ∏_{j<n}(z − x_j). The sequence is *τ-Leja* (0 < τ ≤ 1) if |w_n(x_n)| ≥ τ‖w_n‖_K for all n ≥ 1. For distinct points, L_{k,n}(z) = ∏_{j<n, j≠k}(z − x_j)/(x_k − x_j) for 0 ≤ k < n, and Λ_n = max_{z∈K}Σ_{k<n}|L_{k,n}(z)| is the Lebesgue constant of interpolation at x_0, …, x_{n−1}.

**Theorem A.** Let K satisfy (U) and (D), let 0 < τ ≤ 1, and let (x_j) be a τ-Leja sequence of K with x_j ∈ Γ for all j ≥ 0. For every κ ≥ 1 there is C ≥ 1, depending only on K, τ and κ, such that for all n ≥ 2, with E_n = exp(C(log n)^C):
1. |w_n(z)| ≥ ‖w_n‖_K/E_n for every z ∈ K with |z − x_j| ≥ n^{−κ} for all j < n;
2. |w_n′(x_k)| ≥ ‖w_n‖_K/E_n for 0 ≤ k < n;
3. Λ_n ≤ E_n;
4. for all 0 ≤ s < t ≤ n, z ∈ ℂ and r ≥ n^{−κ}: the number of indices i with s ≤ i < t and x_i ∈ D(z,r) is at most (t − s)μ(D(z,3r)) + C(log n)^C, and the number of indices i with s ≤ i < t and x_i ∈ D(z,3r) is at least (t − s)μ(D(z,r)) − C(log n)^C.

**Corollary B.** Theorem A applies to every compact K whose outer boundary Γ is a Jordan polygon (a simple closed polygonal curve). In particular, for the boundary of a square and for the closed square, every Leja sequence (τ = 1) with starting point x_0 on the boundary satisfies Λ_n ≤ exp(C(log n)^C) for all n ≥ 2, with C depending only on the square.

**Remarks.** (a) If τ = 1, then x_j ∈ Γ for j ≥ 1 by the maximum principle, so for τ = 1 the assumption on the nodes only concerns x_0. (b) The value of the constant C in the exponents may depend on K. (c) Known before: Λ_n^{1/n} → 1 for every K of positive capacity, and Λ_n ≤ exp(C√n log n) for sets with a Hölder continuous Green function.
