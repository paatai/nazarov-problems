Curated by Paata Ivanisvili

# Statements for a blind check (laguerre-gaps, part A2)

**Allowed input.** (P) For 0 ≤ k_1 < … < k_n and a ≥ 0 let q_1,…,q_n be the Gram–Schmidt orthonormalization of the Laguerre polynomials L_{k_1},…,L_{k_n} in L²([a,∞),e^{−(s−a)}ds). Then |q_i(a)| ≤ 1 for all i. (This is Statement 1 of blind_statements_A.md.)

**Definitions.** ‖f‖_a² = ∫_a^∞|f(s)|²e^{−(s−a)}ds. E_j(c) is the coefficient of w^j in exp(cw/(1−w)); 𝒯_n(c) is the n×n matrix with entries E_{i−m}(c) for 1 ≤ m ≤ i ≤ n and 0 for m > i; ‖𝒯‖ is the operator norm. 𝕋 is the unit circle, m normalized Lebesgue measure. For a finite positive measure μ on 𝕋, μ̂(q) = ∫z̄^qdμ,
δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q), and cost_μ(K), for a finite set K of positive integers, is the least norm (Σ|v_i|²)^{1/2} of a power series v with v_0 = 1 such that the coefficient of z^k in δ_μv is 0 for all k ∈ K.

**Statement 4.** Let 0 ≤ k_1 < … < k_n, Q = Σq_iL_{k_i}, q_i ∈ ℂ. (a) |Q(a)|² ≤ n‖Q‖_a² for a ≥ 0. (b) For 0 ≤ a < b, ‖Q‖_a ≤ ‖𝒯_n(b−a)‖‖Q‖_b ≤ L_{n−1}(a−b)‖Q‖_b. For {k_i} = {0,…,n−1} the constants n and ‖𝒯_n(b−a)‖ cannot be improved.

**Statement 5.** Let μ = M/N times the sum of the unit point masses at the N solutions of z^N = ζ, |ζ| = 1, M ≥ 0. Then cost_μ(K)² ≤ Σ_{q=0}^{|K|}E_q(2M)² for every K.

**Statement 7.** Let μ̄ be a probability measure on 𝕋, K = {k_1 < … < k_n}, k_0 = 0, and for t ≥ 0 let C_k(t) = Σ_{i≤k}conj(δ̂(k−i))z^i, δ = δ_{tμ̄}. Let e_0,…,e_n be the orthonormalization in H² of C_{k_0}(t),…,C_{k_n}(t), G_{ii}(t) = ∫|e_i|²dμ̄, and let 𝒫 be the supremum of ∫_0^MG_{i(t)i(t)}(t)dt over nondecreasing step functions
i : [0,M] → {0,…,n}. Then for 0 < ε ≤ 1, cost_{Mμ̄}(K) ≤ (n+1)^{1/2}(1+2/ε)^n exp((1+ε)𝒫−M). Moreover ∫_0^tG_{ii} ≤ t for all i and t ≥ 0.
(Allowed input: cost_{Mμ̄}(K)² = Σ_{i≤n}|α_i(M)|² with α(0) = (1,0,…,0), α_i′ = (G_{ii}−1)α_i + 2Σ_{m<i}G_{im}α_m, G_{im} = ∫ē_ie_mdμ̄.)

**Statement 9.** Let 0 < β ≤ ½, 0 ≤ A < 1/β−1, B ≥ 0, c ≥ 1. For μ̄ = β^{−1}χ_Edm, |E| = β, let T_t be the linear map on polynomials with T_tz^k = C_k(t). If ‖T_tg‖ ≤ ce^{Bn+AM}‖T_Mg‖ for all such E, all 0 ≤ t ≤ M, n ≥ 1 and all polynomials g with at most n nonzero coefficients, then for every A_1 ∈ (A,1/β−1) there is c_1, depending only on β,c,A,A_1,
with cost_{Mμ̄}(K) ≤ c_1e^{B|K|+A_1M} for all E, M > 0 and all finite nonempty K.
