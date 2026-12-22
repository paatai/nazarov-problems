Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), second set: N134, flows for the cost (semi-one-sided-5)

Definitions, hypotheses and conclusions only.

## Notation
m is normalized Lebesgue measure on 𝕋 = {|z| = 1}, μ̂(q) = ∫ζ̄^qdμ(ζ), H² the Hardy space of the disc, f̂(k) Taylor coefficients, ‖·‖ the norm of L²(𝕋,m).
For a finite positive measure μ on 𝕋: δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q), φ_μ = 1/δ_μ (a formal power series), and C_k = Σ_{i=0}^kconj(δ̂_μ(k−i))z^i (k ≥ 0).
For a finite set K ⊂ {1,2,3,…}: cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for all k ∈ K}, with minimizer v_{μ,K}.
E_q(M) is the coefficient of z^q in exp(2Mz/(1−z)), D(M,n) = (Σ_{q≤n}E_q(M)²)^{1/2}, and Λ(M,n) = Σ_{q≤n}E_q(M). L_n^{(α)} are the Laguerre polynomials, L_n = L_n^{(0)}.
Let K = {k_1 < … < k_n} and k_0 = 0. Let e_0,…,e_n be the Gram–Schmidt orthonormalization in H² of C_{k_0}, C_{k_1}, …, C_{k_n} (each e_i has positive leading
coefficient), α_i = Σ_qφ̂_μ(q)conj(ê_i(q)), and, for a probability measure μ̄, G_{im} = ∫conj(e_i)e_mdμ̄.

## Statement 1
E_q(M) = L_q^{(−1)}(−2M) and Λ(M,n) = L_n(−2M).

## Statement 2
cost_μ({k_1,…,k_j})² = Σ_{i=0}^j|α_i|² for 0 ≤ j ≤ n, and α_0 = 1.

## Statement 3
Let μ̄ be a probability measure and let e_i, α_i, G be formed for μ = Mμ̄. Then, as functions of M ≥ 0, dα_i/dM = (G_ii − 1)α_i + 2Σ_{m<i}G_{im}α_m for 0 ≤ i ≤ n,
and α_i = 0 for i ≥ 1 at M = 0.

## Statement 4
If, in Statement 3, G_ii ≤ 1 for all i ≤ n and all masses in [0,M], then |α_i| ≤ E_i(M) for all i ≤ n, and cost_{Mμ̄}({k_1,…,k_j}) ≤ D(M,j) for all j ≤ n.

## Statement 5 (one atom)
For μ = Mδ_1 (a point mass at 1) and a = 2M: e_i(1) = q_i(a), where q_0,…,q_n is the Gram–Schmidt orthonormalization of the polynomials L_0, L_{k_1}, …, L_{k_n}
in L²([a,∞), e^{−(s−a)}ds) (with the signs chosen accordingly). Consequently, if |q_i(a′)| ≤ 1 for all i ≤ n and all a′ ∈ [0,a], then
cost_{Mδ_1}(K) ≤ D(M,|K|).

## Statement 6
Suppose that ∫|v_{Mμ̄,K}|²dμ̄ ≤ Λ(M,|K|)² for every probability measure μ̄ on 𝕋, every M ≥ 0 and every finite nonempty K ⊂ {1,2,3,…}. Then
cost_μ(K) ≤ D(μ(𝕋),|K|) for every finite positive measure μ and every K, and e^{2M}(D(M,|K|)² − cost_{Mμ̄}(K)²) is nondecreasing in M.

## Statement 7 (counterexamples; verify or refute numerically)
(a) For K = {6}, μ̄ with atoms of weights proportional to 0.167, 0.673, 0.16 at e^{2πix}, x = 0.3556, 0.9791, 0.5985, and M = 11.934:
∫|e_1|²dμ̄ > 1.12, and ∫|v_{Mμ̄,K}|²dμ̄ > Ψ_1(‖v_{Mμ̄,K}‖²), where Ψ_1(1+4t²) = (1+2t)².
(b) For K = {3,6,9,12}, M = 1.0275 and μ̄ with atoms of weights proportional to 0.3513, 0.2839, 0.0185, 0.0429, 0.0106, 0.2929 at x = 0.62066, 0.95487,
0.96006, 0.96457, 0.75003, 0.2908: max_𝕋|v_{Mμ̄,K}| > 1.2·Λ(M,4).

## Not claimed
The hypotheses of Statements 4, 5 and 6 in general; Conjecture X (cost_μ(K) ≤ D(μ(𝕋),|K|)); an answer to N134.
