Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6): statements for a blind reconstruction (setting and claims only)

**Setting.** 0 < a, b < 1/2, d_a = log 2/log(1/a), d_b = log 2/log(1/b), s = d_a + d_b, θ = log(1/a)/log(1/b), λ > 0. A *configuration* c is
a pair of finite strings of digits in {-1,0,1}, (δ_i)_{i≥1} and (δ'_i)_{i≥1}; t(c) is its number of non-zero digits;
U_c = (1-a)(1 + Σ_i δ_i a^i), V_c = (1-b)(1 + Σ_i δ'_i b^i). An *exact coincidence* is a triple (J, K, c), J, K ∈ Z, with a^J U_c = λ b^K V_c.
For the remaining notation (λ_{JK}, near-coincidence of depth m, φ_m, ξ_J, J_λ, c_1, Non(J,m), Theorem P, Lemma 5) see
targets/packing-cantor-sums-5/constructor_A.md, Sections 0, 1 and 8.

**Claim 1.** If log a/log b ∉ Q, then for every λ > 0 and every N ≥ 2 the number of exact coincidences with t(c) = N - 2 is at most a number
B(N) that depends only on N (not on a, b, λ). Consequently, for every T, the levels J carrying an exact coincidence with t(c) ≤ T are at most
C(T) in number, and the sum of 2^{-t(c)} over these coincidences is at most C(T), with C(T) depending only on T.

**Claim 2.** If a^P = b^Q for some integers P, Q ≥ 1 and λ = 1, the configuration with δ_1 = … = δ_{P-1} = 1, δ'_1 = … = δ'_{Q-1} = 1 and all
other digits 0 is an exact coincidence at (J,K) = (iP, iQ) for every i ≥ 0.

**Claim 3.** Let a = 1/β, b = 1/γ with integers β, γ ≥ 3 and log β/log γ ∉ Q, and λ = 1. Then there is no exact coincidence with J ≥ 0.

**Claim 4.** Let θ ∉ Q and let q be a convergent denominator of θ. For every y ∈ R, M ∈ Z and every arc I ⊂ R/Z,
|#{M ≤ J < M+q : frac(Jθ + y) ∈ I} - q|I|| ≤ 3.

**Claim 5.** Let θ ∉ Q (no further assumption), λ > 0 and m_q = ⌊log q/(2s log(1/a))⌋. There is C = C(a,b,λ) such that for every large
convergent denominator q of θ: Σ_{q<n≤2q} Σ_{J<n-c_1, n-J≤m_q} φ_{n-J}(ξ_J) ≤ Cq.

**Claim 6.** Let 0 < a, b < 1/3, s < 1, θ ∉ Q, λ > 0, ρ > 0, and let q_k be the convergent denominators of θ. If
liminf_{k→∞} q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J_λ≤J<n-m_{q_k}} Non(J, n-J) < ∞, then P^s(C_a + λC_b) > 0.

**Claim 6'.** Under the assumptions of Claim 6 let M ≥ 1 and let I_M be the set of levels J carrying an exact coincidence with t(c) ≤ M.
Then |I_M| is bounded by a number depending only on M, and if liminf_{k→∞} q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J_λ≤J<n-m_{q_k}, J∉I_M} Non(J, n-J) < ∞,
then P^s(C_a + λC_b) > 0.

**Claim 7.** For every pair, with μ* = (1-a)/(1-b): for every i ≥ 1 and δ = ±1, at λ = μ*(1 + δa^i) the configuration with the single non-zero
digit δ_i = δ is an exact coincidence at (J,K) = (0,0). These λ are pairwise different and accumulate at μ*.
