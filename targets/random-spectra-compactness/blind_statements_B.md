Curated by Paata Ivanisvili

# Statements for the blind reconstruction (polynomials with random sparse spectrum)

For each claim: prove it completely on your own, or refute it, or repair it. No proof and no hint is given here. Published papers may be used (quote theorem numbers and check the hypotheses); files of this repository about these claims may not be opened (see your instructions).

## Setting
𝕋 = ℝ/ℤ with Lebesgue measure μ (μ(𝕋) = 1), e_r(x) = e^{2πirx}, [n] = {1,…,n}, #S = number of elements of S. For a finite set A ⊂ ℤ let L²_A be the space of all trigonometric polynomials P = Σ_{a∈A}c_ae_a, c_a ∈ ℂ, with P̂(a) = c_a and ‖P‖_q the norm in L^q(𝕋,μ).

*Random sets.* Fix p ∈ (0,1). For each n ∈ ℕ let A_n be a random subset of [n] such that

(R) P(S ⊂ A_n) ≤ n^{−(1−p)#S} for every S ⊂ [n].

Two examples: A_n uniformly distributed among all subsets of [n] with ⌊n^p⌋ elements; or the events {a ∈ A_n}, a ∈ [n], independent with probability n^{p−1}. "With probability tending to 1" means: the probability of the event is at least 1−o(1) as n → ∞, where o(1) depends only on n, p and the parameters named in the claim (not on the distribution of A_n, as long as (R) holds).

## Claims

**B1 (main claim).** For every p ∈ (0,1) there is a function F: (0,1] → (0,1], depending only on p, such that with probability tending to 1 as n → ∞ the following holds: for all P ∈ L²_{A_n} and all measurable E ⊂ 𝕋 with μ(E) > 0 (E may depend on A_n and on P)
∫_E|P|²dμ ≥ F(μ(E))·∫_𝕋|P|²dμ.

**B2 (consequence).** For every p ∈ (0,1) there is a function F_p: (0,2π] → (0,∞) such that for every n ∈ ℕ, if A_n is uniformly distributed among the subsets of {1,…,n} with ⌊n^p⌋ elements, then with probability at least 0.99: ∫_E|P(t)|²dt ≥ F_p(|E|)∫_0^{2π}|P(t)|²dt for all P(t) = Σ_{a∈A_n}c_ae^{iat} and all measurable E ⊂ [0,2π] with |E| > 0.

**B3 (dimension bound).** Let p ∈ (0,1), m ∈ (0,1], q > 2, B ≥ 1. There are M ∈ ℕ and ϵ > 0, depending only on p, m, q, B, such that with probability tending to 1 as n → ∞ the following holds: if ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_{A_n}, then there is no pair (Z,U) of a measurable set Z ⊂ 𝕋 with μ(Z) ≥ m and a linear subspace U ⊂ L²_{A_n} with dim U = M such that ∫_Z|f|²dμ ≤ ϵ‖f‖_2² for all f ∈ U.

**B4 (families of low complexity).** Let p ∈ (0,1), m ∈ (0,1]. There are c > 0 and C ≥ 1, depending only on p and m, such that the following holds. For each n and each integer s with 1 ≤ s ≤ n let Φ_{n,s} be a deterministic family of at most n^s measurable functions φ: 𝕋 → [0,1] with ∫φdμ ≥ m. With probability tending to 1 as n → ∞: for all s ∈ [n], all φ ∈ Φ_{n,s} and all f ∈ L²_{A_n} with max_a|f̂(a)|² ≤ ‖f‖_2²/(Cs)
∫φ|f|²dμ ≥ c‖f‖_2².

**B5 (known in a stronger form for uniformly distributed sets).** For every p ∈ (0,1) there are q > 2 and B ≥ 1, depending only on p, such that with probability tending to 1 as n → ∞: ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_{A_n}.

Remarks on the logical order: B2 is a formal consequence of B1. B3 and B4 are of independent interest; B1 is the claim that matters. If B1 is proved without B3–B5, say so.
