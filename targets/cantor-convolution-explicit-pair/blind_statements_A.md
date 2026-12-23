Curated by Paata Ivanisvili

# Statements only: a computable contraction ratio outside Shmerkin's exceptional set (problem N189)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- For 0 < c < 1/2 let μ_c be the law of (1−c)Σ_{j≥0} ω_j c^j, where the ω_j ∈ {0,1} are independent fair bits; C_c = supp μ_c; d_c = log 2/log(1/c). S_r(x) = rx. ‖x‖ is the distance from x to the nearest integer. μ̂(ξ) = ∫ e^{−2πiξx} dμ(x).
- 𝒟 is the class of Borel probability measures μ on ℝ for which there are C, σ > 0 with |μ̂(ξ)| ≤ C|ξ|^{−σ} for all ξ ≠ 0.
- For ℓ ∈ ℕ, G_ℓ is the set of θ > 1 with liminf_{N→∞} (1/N)·min_{t∈[1,θ]} #{n ∈ {0,…,N−1} : ‖tθ^n‖ ≥ 1/ℓ} > 1/ℓ. Let Ẽ = {λ ∈ (0,1) : λ^{−1} ∉ ∪_{ℓ∈ℕ} G_ℓ} and E = {λ ∈ (0,1) : λ^k ∈ Ẽ for some integer k ≥ 1}. (This is the exceptional set in the proof of Theorem 1.3 of P. Shmerkin, Geom. Funct. Anal. 24 (2014) 946–958.)
- A real number x is computable if there is an algorithm which, on input m ∈ ℕ, outputs a rational q_m with |q_m − x| ≤ 2^{−m}.

## Claims

**Theorem A.** There is a computable real number a* with 0.4588 < a* < 0.4851 such that:
1. a* ∉ E;
2. for every integer k ≥ 1, μ_{a*^k} ∈ 𝒟; more generally every self-similar measure of an iterated function system {a*^k x + t_i}_{i=1}^m (distinct t_i, any positive probability vector) belongs to 𝒟;
3. for every integer k ≥ 1, a*^{−k} is not an integer; in particular log a*/log(1/M) ∉ ℚ for every integer M ≥ 2.

The algorithm must be described explicitly, and it must be proved that its output converges to a number with properties 1–3.

**Corollary A.** Let a* be as in Theorem A. If b ∈ (0, 1/2), log b/log a* ∉ ℚ and log 2/log(1/a*²) + d_b > 1, then for every real r ≠ 0 the measure μ_{a*} ∗ (μ_b ∘ S_r^{−1}) is absolutely continuous with a density in L²(ℝ). This applies to b = 1/3.

**Corollary B.** Let a* be as in Theorem A. If b ∈ (0, 1/2), log b/log a* ∉ ℚ and d_{a*} + d_b > 1, then for every real r ≠ 0 the measure μ_{a*} ∗ (μ_b ∘ S_r^{−1}) is absolutely continuous with an L² density, and C_{a*} + rC_b has positive Lebesgue measure. This applies to b = 1/M for every integer M with 3 ≤ M ≤ 536.

## Published results that may be used as black boxes

1. F. Nazarov, Y. Peres, P. Shmerkin, Israel J. Math. 187 (2012) 93–116 (arXiv:0905.3850), Theorem 1.1: for 0 < a, b < 1 with log b/log a ∉ ℚ and every λ ≠ 0, the lower correlation dimension of μ_a ∗ (μ_b ∘ S_λ^{−1}) equals min(d_a + d_b, 1); and (their (1.2)) the lower correlation dimension of ν equals sup{α : ∫∫|x−y|^{−α}dν(x)dν(y) < ∞}.
2. P. Shmerkin, Geom. Funct. Anal. 24 (2014) 946–958 (arXiv:1303.3992): Lemma 2.1 (if ν ∈ 𝒟 and μ has lower correlation dimension 1, then ν ∗ μ has an L² density); Proposition 2.3 (if λ ∉ Ẽ, every homogeneous self-similar measure with contraction ratio λ and distinct translations belongs to 𝒟); Theorem 1.3 (if λ_1 ∉ E, log λ_2/log λ_1 ∉ ℚ, F_i are homogeneous IFS with ratios λ_i satisfying the strong separation condition and s(F_1) + s(F_2) > 1, then μ_1 ∗ (μ_2 ∘ S_r^{−1}) is absolutely continuous with fractional derivatives in L² for every r ≠ 0, where μ_i is the uniform self-similar measure of F_i).
3. The energy formula I_s(μ) = c(s)∫|ξ|^{s−1}|μ̂(ξ)|² dξ for 0 < s < 1 (P. Mattila, Geometry of Sets and Measures in Euclidean Spaces, Lemma 12.12).

A computer-assisted step, if used, must be exact or use rigorous interval arithmetic, and it must be stated precisely what it verifies.

## Not claimed

- No closed formula for a*, no claim that a* is algebraic or that it differs from any particular explicit number; no bound on the running time of the algorithm.
- Nothing about pairs (a, b) with both a, b ∈ E, in particular nothing about μ_{1/3} ∗ μ_{1/4} or any pair of reciprocals of Pisot numbers.
