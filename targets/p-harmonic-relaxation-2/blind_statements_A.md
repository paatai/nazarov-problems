Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1) — asynchronous ℓ^p-relaxation with boundary values (problem N218)

Task: prove or refute each statement from this file alone. No other file of the project should be read.

## Definitions

**Graph.** G = (V,E) is a finite connected simple graph (no loops, no multiple edges), V = I ⊔ B, I ≠ ∅, B ≠ ∅. The vertices of I are *interior*, those of B are *boundary* vertices. n := |I|. E_I := set of edges with both
endpoints in I; D := max{1, 2|E_I|/n}. There is no restriction on |B| or on the degrees. (Edges inside B play no role.) v ~ u means that v and u are neighbours in G; every neighbour counts, interior or boundary.

**One update.** Let 1 < p < ∞. For f: V → ℝ and u ∈ I let 𝓜f(u) := argmin_{y∈ℝ} Σ_{v~u} |y − f(v)|^p (the minimizer is unique). Updating f at u means: replace f(u) by 𝓜f(u), leave all other values unchanged. Values on B never change.

**Random dynamics.** f₀: V → [0,1] is given. For t = 1, 2, … let u_t be independent, uniformly distributed in I; f_t is obtained from f_{t−1} by updating it at u_t.

**Limit.** h = h_p is the p-harmonic extension of f₀|_B: the unique function on V with h = f₀ on B and h(u) = 𝓜h(u) for all u ∈ I. (It is the unique minimizer of Σ_{{u,v}∈E}|f(u)−f(v)|^p among functions with these boundary values.)

**Time.** τ_p(ε) := min{t ≥ 0 : max_V |f_t − h| ≤ ε}. 𝐄 is the expectation over the random choices u_1, u_2, ….

**Exponents.** β_p := max{3, 2p/(p−1)} for 1 < p < ∞ (so β_p = 2p/(p−1) for p ≤ 3 and β_p = 3 for p ≥ 3). For p ≥ 2: θ_p := max{0, (3−p)/(p−1)}. (Hence n³D^{θ_p} ≤ n^{β_p}.)

"C_p depends only on p" means: not on G, n, |B|, the degrees, f₀ or ε. log is the natural logarithm.

## Claims

**Theorem 1 (p ≥ 2, upper bound).** For every p ∈ [2,∞) there is C_p, depending only on p, such that for every G and f₀ as above and every ε ∈ (0, 1/2]

  𝐄 τ_p(ε) ≤ C_p n^{β_p} log(1/ε).

**Theorem 1′ (refinement).** Under the same hypotheses 𝐄 τ_p(ε) ≤ C_p n³ D^{θ_p} log(1/ε).

**Theorem 2 (1 < p < 2, upper bound).** For every p ∈ (1,2) there is C_p, depending only on p, such that for every G, f₀ as above and every ε ∈ (0,1/2]

  𝐄 τ_p(ε) ≤ C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)}.

**Theorem 3 (p ≥ 2, lower bound jointly in n and ε).** For every p ∈ [2,∞) there are c_p > 0 and n_p such that for every n ≥ n_p there is a graph G as above with |I| = n and |B| = 1 for which the initial profile f₀ = 1 on I, f₀ = 0 on B satisfies

  𝐄 τ_p(ε) ≥ c_p n^{β_p} log(1/ε) for every ε ∈ (0,1).

**Theorem 4 (p = 2, every graph).** Let t_B := max_{u∈I} E_u[H_B], where H_B is the hitting time of B by simple random walk on G (from a vertex the walk jumps to a uniformly chosen neighbour). There are absolute constants c, C > 0 such that for every G as above and every ε ∈ (0,1/2]:
 (a) for every f₀: V → [0,1]: 𝐄 τ_2(ε) ≤ C n (t_B log(1/ε) + log n);
 (b) for f₀ = 1 on I, f₀ = 0 on B: 𝐄 τ_2(ε) ≥ c n (t_B + log n).
Consequently, for fixed ε ∈ (0,1/2], sup_{f₀} 𝐄 τ_2(ε) is of the exact order n(t_B + log n) for every graph G.

**Theorem 5 (arbitrary order of updates, deterministic).** Let u_1, u_2, … be an arbitrary (deterministic) sequence in I. A *sweep* is a finite interval of consecutive times during which every interior vertex is updated at least once. For every p ∈ (1,∞) there is C_p, depending only on p, such that for all G, f₀ as above and ε ∈ (0,1/2]: after k consecutive disjoint sweeps one has max_V |f − h| ≤ ε, and this remains true at all later times, provided that
  k ≥ C_p n² D^{θ_p} log(1/ε) if p ≥ 2,  k ≥ C_p n^{(p+1)/(p−1)} ε^{−(2−p)/(p−1)} if 1 < p < 2.
In particular cyclic relaxation (all interior vertices updated one after the other in a fixed order, again and again) reaches accuracy ε after at most C_p n^{β_p} log(1/ε) single updates if p ≥ 2, and after at most C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)} single updates if 1 < p < 2.

**Theorem 6 (consensus, no boundary).** Let G = (V,E) be a finite connected simple graph with n = |V| ≥ 2 vertices, B = ∅; now u_1, u_2, … are independent and uniform in V, and every vertex can be updated. Let osc f := max_V f − min_V f and T_p(ε) := min{t ≥ 0 : osc f_t ≤ ε}. For every p ∈ (1,∞) there is C_p, depending only on p, such that for every such G, every f₀: V → [0,1] and every ε ∈ (0,1/2]

  𝐄 T_p(ε) ≤ C_p n^{β_p} log(1/ε).

## What may be used

Textbook facts (analysis, probability, Markov chains, finite networks), if stated with their hypotheses. No published theorem on these dynamics is needed. If a reconstructor wants to use one, it must be quoted exactly from
G. Amir, F. Nazarov, Y. Peres, arXiv:2508.19411 (v1, 2025), or C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424 (v2, 2026; unrefereed); note that in the second paper n denotes the number of *all* vertices, |I| + |B|.

## What is NOT claimed

- Nothing is claimed about the values of the constants; C_p may blow up as p → 2 from either side, as p → 1, or as p → 3.
- For 1 < p < 2 no lower bound is claimed here. (A lower bound of the same form as Theorem 2 is stated in Gan–Peres–Zuo.)
- For p = 2 it is not claimed that the ε-dependence in Theorem 4(a) is sharp for every graph.
- For p ≠ 2 no graph-dependent two-sided estimate is claimed.
- Theorems 1 and 2 are not claimed for ε ∈ (1/2, 1): there an inequality with the right side C_p n^{β_p} log(1/ε) is false in general (as ε ↑ 1 the right side tends to 0).
