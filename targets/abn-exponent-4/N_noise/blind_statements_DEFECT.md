Curated by Paata Ivanisvili

# N131, blind statements for DEFECT_FINAL_D.md (Lemma 8δ, Theorem 1δ)

S is a finite union of disjoint bounded closed intervals of positive length. u_S: harmonic in ℂ∖(ℝ∖int S), 0 on ℝ∖int S, positive on int S, u_S(z) = |Im z|+O(1). m(S) = max_ℝu_S, d(S) = 1−2m(S)/|S|. θ_S = v+iu_S is holomorphic in the upper half-plane, X_S = θ_S′ (real and > 1 on ℝ∖S). For 0 ≤ δ < 1, c > 1: m = ½(1−δ), f(w) = |w|(w²−m²)^{−1/2}, w_c = mc(c²−1)^{−1/2}, and μ_δ(c) = 2w_1 with 2∫_{w_c}^{w_1}(2/π)arccos(f(w)/c)dw = δ.

**D1.** If |S| = 1 and d(S) = δ, then |S|+|{x ∈ ℝ∖S : X_S(x) ≥ c}| ≤ μ_δ(c) for every c > 1.

**D2.** μ_δ(c) is continuous, decreasing in c, increasing in δ; μ_0(c) = c(c²−1)^{−1/2}, μ_δ(c) → π/(2arccos(1/c)) for δ → 1, μ_δ(c) → 1 for c → ∞.

**D3.** Definitions of A_x(S,Σ), clusters, A*_+(K), h_1, σ_i, M, A(τ), X(τ), g(τ), V(τ) as in blind_statements_BOUND.md; Δ = h_1−M. Put
 E_δ(y;τ) = min{∫_0^{g(τ)+M}min{y,μ_δ(1+2(a+X(τ)−g(τ))/Δ)}da, V(τ)(g(τ)+M)}, ζ_δ(τ) = max{y : (g(τ)+τ)y ≤ E_δ(y;τ)},
 B_δ(τ) = (1/π)sup{e∫_0^e(E_δ(2q;τ)−2q(g(τ)+τ))q^{−1}(e²−q²)^{−1/2}dq : 0 < 2e ≤ ζ_δ(τ)}, B_δ(M) = 0.
Then for every S with d(S) ≤ δ and every τ_* ∈ [0,M]: A_η(Σ,S) ≤ ½|S|∫_0^{σ_i}ζ_δ(τ)dτ for η ∈ K_i, i ≥ 2; A_η(Σ,S) ≤ β|S| for η ∈ K_2∪…∪K_P and A_x(S,Σ) ≤ (h_1−M)u_S(x)+β|S| for x ∈ S, with β = ½∫_0^{τ_*}ζ_δ dτ+B_δ(τ_*); A_η(Σ,S) ≤ A*_+(K_i)ζ_δ(0)|S| for η ∈ K_i, all i.
You may use the proof of Theorem 1 of BOUND_FINAL_D.md (level scheme), in which the partner enters only through the function e(x) = ½Δ(X_S(x)−1).
