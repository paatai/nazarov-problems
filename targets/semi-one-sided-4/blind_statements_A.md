Curated by Paata Ivanisvili

# Blind statements A — semi-one-sided uniqueness, sparse heads at lacunary distances (problem N134), level 1

Written 22 December 2026 (PT). The task: prove or refute each statement below, with your own proof. Please do not read the other files
in this folder.

## Conventions
* 𝕋 = ℝ/ℤ with normalized Lebesgue measure |·|; e(x) = e^{2πix}. H² is the Hardy space of functions of z = e(x) on 𝕋,
  h(x) = Σ_{k≥0}ĥ(k)e(kx), and ‖h‖² = Σ_k|ĥ(k)|² = ∫_𝕋|h|². For f ∈ L²(𝕋), f̂(m), m ∈ ℤ, are the Fourier coefficients.
* For f ∈ L²(ℝ): f̂(ξ) = ∫f(x)e(−ξx)dx, ℝ_− = (−∞,0), and α_f(a) = inf{∫_{ℝ∖E}|f|² : E ⊂ ℝ measurable, |E| ≤ a} for a > 0.
* log is the natural logarithm. For θ > 1 let R(θ) = min{r ∈ {1,2,…} : (θ−1)θ^{r−1} > 1}.

## Setting (S)
0 < ν < 1; F ⊂ 𝕋 is measurable with |F| ≥ ν; 0 < ρ ≤ 1; h ∈ H², ‖h‖ ≤ 1 and ∫_F|h|² ≤ ρ². N ≥ 1 and 0 ≤ L ≤ N are integers, and
L < k_1 < k_2 < … < k_n ≤ N are integers (n ≥ 0) such that ĥ(p) = 0 for every integer 0 ≤ p < N−L with N−p ∉ {k_1,…,k_n}.
(So below N, h may have non-zero coefficients only at N−k_1, …, N−k_n and in the block N−L, …, N−1.)

## Statements

**T1 (separated heads).** In setting (S) let r ≥ 1 be an integer such that k_i − k_{i−1} > κ_{i−r} for all 1 ≤ i ≤ n, where k_0 = L,
κ_j = k_j for 1 ≤ j ≤ n, κ_0 = L and κ_j = 0 for j < 0. Then
|ĥ(N)| ≤ √2·ρ^{ν−r(1−ν)} if L = 0, and |ĥ(N)| ≤ √2·2^L·ρ^{ν−(r+2)(1−ν)} if L ≥ 1. The bounds do not depend on n.

**T2 (lacunary heads).** In setting (S) let L = 0, let θ > 1, and let k_{i+1} ≥ θk_i for 1 ≤ i < n. Then
|ĥ(N)| ≤ √2·ρ^{ν−R(θ)(1−ν)}. If instead k_i = ⌊(3/2)^i⌋ for 1 ≤ i ≤ n, then |ĥ(N)| ≤ √2·ρ^{ν−4(1−ν)}.

**T3 (uniqueness on the line).** Let θ > 1. There are c > 0 and C* < ∞ depending only on θ such that the following holds. Let
f ∈ L²(ℝ), let a_k → ∞ and Λ_k → ∞ be sequences of positive numbers, and for each k let
Σ_k = [−Λ_k, 0) ∪ ⋃_i[−t_{k,i}−ℓ_{k,i}, −t_{k,i}], a union over finitely or infinitely many i ≥ 1 with 0 ≤ ℓ_{k,i} ≤ c/a_k,
t_{k,1} ≥ 0 and t_{k,i+1} ≥ θ(t_{k,i}+ℓ_{k,i}) for all i. If for some C > C*

    lim_{k→∞} e^{Ca_kΛ_k}(α_f(a_k) + ∫_{ℝ_−∖Σ_k}|f̂(ξ)|²dξ) = 0,

then f = 0 almost everywhere. (Explicit values: with θ′ = (1+θ)/2 and r = min{r ≥ 2 : (θ′−1)θ′^{r−1} > 2} one can take
c = 1/(8(r+3)) and C* = 16(r+3)θ′ log 2. Any values depending only on θ are enough.)

**T4 (uniqueness on the circle).** Let θ > 1 and let Q = {q_1 < q_2 < …} be a finite or infinite set of positive integers with
q_{j+1} ≥ θq_j for all j. Let f ∈ L²(𝕋) with f̂(−m) = 0 for every integer m ≥ 1 with m ∉ Q, and let
|{x ∈ 𝕋 : f(x) = 0}| > R(θ)/(R(θ)+1). Then f = 0 almost everywhere.

## What may be used
Standard facts on H² (Jensen's inequality, outer functions, F. and M. Riesz), linear algebra, and the following reduction lemma, which is
proved in `paper/semi-one-sided/main.tex` (Lemmas 2.1, 2.3 and 2.6 there; you may read that paper).

*Lemma R.* (i) For f ∈ L²(ℝ) and a > 0 there is E ⊂ ℝ with |E| ≤ a and ∫_{ℝ∖E}|f|² = α_f(a). (ii) If E_k ⊂ ℝ, ‖f−fχ_{E_k}‖_{L²(ℝ)} → 0
and ∫_{E_k}f(x)e(−λx)dx → 0 for every λ ∈ ℝ, then f = 0 a.e. (iii) Let ‖f‖_{L²(ℝ)} = 1, a > 0, |E| ≤ a, Λ ≥ 0, let
Σ_far ⊂ (−∞,−Λ) be measurable with |Σ_far| < ∞, and ∫_{ℝ∖E}|f|²+∫_{(−∞,−Λ)∖Σ_far}|f̂|² ≤ δ with 0 < δ ≤ ½. Let L = ⌊4aΛ⌋. Then there
are ω ∈ [1/(4a), 1/(2a)], a measurable set F ⊂ 𝕋 with |F| ≥ 1−ω|E|, a finite set ℳ ⊂ {m ∈ ℤ : m ≤ −L−1, mω ∈ Σ_far} and h ∈ H² with
‖h‖ ≤ 1 and ∫_F|h|² ≤ (5/3)δ, such that, with D = max({L} ∪ {|m| : m ∈ ℳ}), h = Σ_{m∈ℳ}c_mz^{D+m}+z^{D−L}B for some c_m ∈ ℂ and
B ∈ H², and |∫_Ef| ≤ 2(9.6a)^{1/2}|B̂(L)|.

## What is not claimed
No statement is made about heads with several terms per scale at unboundedly many scales, or about the question of the sheet in general.
