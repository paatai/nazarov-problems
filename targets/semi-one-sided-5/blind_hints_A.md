Curated by Paata Ivanisvili

# Hints for a reader who is stuck (statements: blind_statements_A.md)

Main idea and order of the steps; no proofs.

**Theorem 1.** 1. Shrink F to measure exactly 1−β. 2. Take the outer function Ω with |Ω| = 1/ρ on F and |Ω| = 1 on E = 𝕋∖F; show Ω/Ω(0) = δ_μ for
μ = log(1/ρ)·χ_E dm. 3. For K = {k ∈ {1,…,N} : ĥ(N−k) ≠ 0} and an admissible v for cost_μ(K), look at the coefficient of h·δ_μv at N. 4. Cauchy–Schwarz with
‖hΩ‖ ≤ √2.

**Corollary 1.1.** Parseval on |z| = r for exp(2Mz/(1−z)), r = ¼.

**Theorem 2.** The conditions at k = 1,…,n are a triangular system that fixes v_{≤n}. For the bound compare exponentials of power series coefficient by
coefficient.

**Proposition 3.** Use the vectors C_k = P_+(conj(δ_μ)z^k): (δ_μv)^(k) = ⟨v,C_k⟩ and ⟨C_k,C_j⟩ = B_{jk}. The minimizer is x/‖x‖², x the component of C_0
orthogonal to span{C_k : k ∈ K}. (a) Gram determinants; relate B_{jk} and B_{j−1,k−1}. (b) A telescoping sum over the translates and |δ_μ| ≤ e^{μ(𝕋)}.
(c) Envelope principle for the minimum over p in ‖C_0+Σ_{k∈K}p_kC_k‖²; compute with smooth densities first, split conj(δ)·(polynomial) into its analytic
and antianalytic parts, then approximate. (d) Move a little mass from a small arc to a point where |v| is maximal.

**Proposition 4.** From (c) and the hypothesis, c(M) = cost_{Mμ̄}(K)² satisfies c′ ≤ 2(Ψ_n(c)−c); D(M,n)² satisfies the same with equality. The right-hand side
is not Lipschitz at c = 1; compare through the inverse function of M ↦ D(M,n)².
