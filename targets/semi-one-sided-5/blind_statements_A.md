Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): N134, one extremal inequality for heads (semi-one-sided-5)

This file contains definitions, hypotheses and conclusions only. A reader should be able to prove or refute each statement from this file alone.

## Notation
m is normalized Lebesgue measure on 𝕋 = {|z| = 1}. For a function or a finite measure on 𝕋, μ̂(q) = ∫ζ̄^q dμ(ζ). H² is the Hardy space of the unit
disc 𝔻, f̂(k) (k ≥ 0) are Taylor coefficients, ‖·‖ is the norm of L²(𝕋,m), and f_{≤n} = Σ_{k≤n}f̂(k)z^k. |A| is the normalized measure of A ⊂ 𝕋,
|K| the number of elements of a finite set K of integers.

For a finite positive Borel measure μ on 𝕋 let δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q), z ∈ 𝔻. For a finite set K ⊂ {1,2,3,…} let

    cost_μ(K) = min{ ‖v‖ : v ∈ H², v(0) = 1, (δ_μ v)^(k) = 0 for all k ∈ K },

and let v_{μ,K} be the minimizer (δ_μ is bounded in 𝔻, so (δ_μv)^(k) is a continuous linear functional of v).

For M ≥ 0 and q ≥ 0 let E_q(M) be the coefficient of z^q in exp(2Mz/(1−z)), and D(M,n) = (Σ_{q=0}^nE_q(M)²)^{1/2} for n ≥ 0.
For n ≥ 1 let Ψ_n be the function on [1,∞) with Ψ_n(Σ_{q=0}^nE_q(t)²) = (Σ_{q=0}^nE_q(t))² for all t ≥ 0.

**Conjecture X** (not claimed). cost_μ(K) ≤ D(μ(𝕋),|K|) for every finite positive measure μ on 𝕋 and every finite K ⊂ {1,2,3,…}.

## Given fact (may be used without proof)
Statement (L*_ν), for ½ ≤ ν < 1 and constants C ≥ 1, ϑ > 0: if n ≥ 1 and N ≥ 0 are integers, h ∈ H², ‖h‖ ≤ 1, at most n of the numbers ĥ(k), 0 ≤ k < N,
are nonzero, F ⊂ 𝕋 is measurable with |F| ≥ ν, 0 < ρ ≤ 1 and ∫_F|h|²dm ≤ ρ², then |ĥ(N)| ≤ C^nρ^ϑ.
Problem Q: is there an absolute constant C_Q such that every f ∈ L²(ℝ) with liminf_{a,b→∞} e^{C_Qab}(α_f(a)+β_f(b)) = 0 vanishes identically?
(α_f(a) = inf_{|A|≤a}∫_{ℝ∖A}|f|², β_f(b) = inf{∫_{ℝ_−∖S}|f̂|² : S ⊂ ℝ_−, |S| ≤ b}, with the Fourier transform f̂(ξ) = ∫f(x)e^{−2πiξx}dx and ℝ_− = (−∞,0).)
Known: if (L*_ν) holds with constants C, ϑ, then Problem Q has an affirmative answer with every C_Q > 4 log C/((1−ν)ϑ).

## Theorem 1
Let 0 < β ≤ ½, A ≥ 0 with Aβ < 1−β, B ≥ 0, c_0 ≥ 1, and suppose that cost_μ(K) ≤ c_0 exp(B|K|+Aμ(𝕋)) for all measures μ = l·χ_E dm, l > 0,
E ⊂ 𝕋 measurable with |E| = β, and all finite K ⊂ {1,2,3,…}. Then: if n ≥ 1, N ≥ 0, h ∈ H², ‖h‖ ≤ 1, at most n of the numbers ĥ(k), 0 ≤ k < N, are
nonzero, |F| ≥ 1−β, 0 < ρ ≤ 1 and ∫_F|h|²dm ≤ ρ², then |ĥ(N)| ≤ √2c_0e^{Bn}ρ^{1−β−Aβ}. Consequently Problem Q has an affirmative answer with every
C_Q > 4 log(√2c_0e^B)/(β(1−β−Aβ)).

## Corollary 1.1
If Conjecture X holds, then (L*_{1/2}) holds with C = 4√2 and ϑ = 1/6, and Problem Q has an affirmative answer with every C_Q > 48 log(4√2).

## Theorem 2
For every finite positive measure μ and n ≥ 0: |(1/δ_μ)^(q)| ≤ E_q(μ(𝕋)) for all q ≥ 0, and cost_μ({1,…,n}) = ‖(1/δ_μ)_{≤n}‖ ≤ D(μ(𝕋),n). If μ is
a point mass, equality holds everywhere.

## Proposition 3
Let μ be a finite positive measure, δ = δ_μ, K ⊂ {1,2,3,…} finite and nonempty, and B_{jk} = Σ_{i=0}^{min(j,k)}δ̂(j−i)·conj(δ̂(k−i)) for j,k ≥ 0. For a finite
set J ⊂ {0,1,2,…} let B[J] = (B_{jk})_{j,k∈J}; K−1 = {k−1 : k ∈ K} and K+i = {k+i : k ∈ K}.
(a) B[J] is positive definite, det B[J] ≥ 1, and cost_μ(K)² = det B[K]/det B[K−1].
(b) Σ_{i=0}^∞log cost_μ(K+i)² ≤ 2μ(𝕋)|K|; in particular cost_μ(K) ≤ e^{μ(𝕋)|K|}.
(c) If ν is a finite real measure and μ+εν ≥ 0 for 0 ≤ ε ≤ ε_0, ε_0 > 0, then the function ε ↦ log cost_{μ+εν}(K)² has the right derivative
2(∫|v|²dν/‖v‖² − ν(𝕋)) at ε = 0, with v = v_{μ,K}. In particular, for a probability measure μ̄ and c(M) = cost_{Mμ̄}(K)², c′(M) = 2(∫|v|²dμ̄ − c(M)) for M ≥ 0,
with v = v_{Mμ̄,K}.
(d) For every M > 0 the supremum of cost_μ(K) over the measures of mass M is attained, and if μ is a maximizer and v = v_{μ,K}, then |v(ζ)| = max_𝕋|v| for
every ζ in the support of μ.

## Proposition 4 (conditional)
If ∫|v|²dμ̄ ≤ Ψ_{|K|}(‖v‖²) for every probability measure μ̄ on 𝕋, every M ≥ 0 and every finite nonempty K ⊂ {1,2,3,…}, where v = v_{Mμ̄,K}, then
Conjecture X holds. Equality holds in this inequality if μ̄ is a point mass and K = {1,…,n}.

## Not claimed
Conjecture X; the inequality in the hypothesis of Proposition 4; an answer to Problem Q.
