Curated by Paata Ivanisvili

# Statements only: convolutions of Cantor measures with integer ratios (problem N189; partial results)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here. The main question of problem N189 for these pairs (absolute continuity of μ_{1/3} ∗ μ_{1/4}) is **not** among the claims.

## Definitions

- For an integer p ≥ 2, μ_{1/p} is the law of (1 − 1/p)Σ_{j≥0} ω_j p^{−j}, with independent fair bits ω_j ∈ {0,1}; C_{1/p} = supp μ_{1/p}; d_p = log 2/log p. S_λ(x) = λx. For λ > 0, ν^λ = μ_{1/p} ∗ (μ_{1/q} ∘ S_λ^{−1}). μ̂(ξ) = ∫ e^{−2πiξx} dμ(x).
- 𝒟 is the class of Borel probability measures μ on ℝ with |μ̂(ξ)| ≤ C|ξ|^{−σ} for some C, σ > 0 and all ξ ≠ 0.
- A real number x is computable if some algorithm outputs, on input m, a rational q_m with |q_m − x| ≤ 2^{−m}.
- C_3 = {Σ_{i≥1} ε_i3^{−i}}, C_4 = {Σ_{i≥1} ε_i4^{−i}}, A_k = {Σ_{0≤j<k} ε_j3^j}, B_m = {Σ_{0≤j<m} ε_j4^j}, all with ε ∈ {0,1}.

## Claims

**Theorem C.** Let p, q ≥ 3 be multiplicatively independent integers with d_p + d_q > 1, and let λ_0 < λ_1 be positive rationals. There is a computable real number λ* ∈ [λ_0, λ_1] (computed by an explicitly described algorithm) such that ν^{λ*} is absolutely continuous with a density in L²(ℝ). In particular Leb(C_{1/p} + λ*C_{1/q}) > 0.

**Proposition 1.** For integers p, q ≥ 2, ν^1 has a density in L²(ℝ) if and only if Σ_{n≥1} F_p(n)F_q(n) < ∞, where F_b(n) = Π_{j≥1} cos²(π(b−1)n/(2b^j)).

**Proposition 2.** Let p ≥ 3 and q ≥ 2 be integers, λ > 0, S, T ⊂ {0,1,2,…}; let ρ_S be the law of (1−1/p)Σ_{j∈S} ω_jp^{−j} and ρ'_T the law of (1−1/q)Σ_{j∈T} ω_jq^{−j}. If ρ_S ∗ (ρ'_T ∘ S_λ^{−1}) ∈ 𝒟, then there are C, α > 0 with |μ̂_{1/q}(λp^n/(1 − 1/p))| ≤ Cp^{−αn} for all n ≥ 0.

**Proposition 2′.** Let ρ_2, ρ'_2 be the laws of (2/3)Σ_{i≥0} ω_i3^{−9i} and (3/4)Σ_{i≥0} ω_i4^{−9i}. If ρ_2 ∗ ρ'_2 ∈ 𝒟, then μ_{1/3} ∗ μ_{1/4} has a density in L²(ℝ).

**Proposition 4.** For all integers k, m ≥ 0: Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}·#(A_k + B_m)·Leb(C_3 + C_4).

## Published results that may be used as black boxes

1. P. Shmerkin, Geom. Funct. Anal. 24 (2014) 946–958: Lemma 2.1 (if ν ∈ 𝒟 and the lower correlation dimension of μ is 1, then ν ∗ μ has an L² density) and Theorem 3.2 (for homogeneous iterated function systems F_i with contraction ratios λ_i, log λ_2/log λ_1 ∉ ℚ, both satisfying the strong separation condition, with uniform self-similar measures μ_i: the lower correlation dimension of μ_1 ∗ (μ_2 ∘ S_r^{−1}) equals min(s(F_1) + s(F_2), 1) for every r ≠ 0, s = similarity dimension).
2. Standard facts on Fourier series of measures on the circle (Parseval, uniqueness of Fourier–Stieltjes coefficients).

## Not claimed

- Nothing about ν^λ at λ = 1 or at any algebraic λ; no claim that λ* differs from λ_0; no bound on the running time.
- No claim about the truth of any digit statement mentioned in connection with Proposition 2.
