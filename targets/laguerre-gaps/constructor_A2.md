Curated by Paata Ivanisvili

# Constructor report A2 — N134: a path bound for the cost and a criterion with single distances (laguerre-gaps)

Tuesday 22 December 2026, Pacific time. Addendum to constructor_A.md (frozen, md5 b117950ad11ea557760e5fde55499992), written 13:35–14:00 PT. The notation is that of targets/semi-one-sided-5/constructor_A.md and constructor_A2.md.

**Status: PARTIAL (a reduction; N134 stays OPEN).** Proved: an upper bound for the cost by the largest integral of the diagonal terms G_ii(t) along a nondecreasing path i(t) (Theorem 5), and a criterion for N134 (Corollary 6). The criterion holds, for example, if along every ray of
measures the distance of one vector C_k from the span of other vectors C_j cannot drop at almost the maximal speed for a long time, uniformly in all data; the number of frequencies does not occur in this condition. **Not claimed:** that the condition holds, or any new case of N134.

---

## 1. Claims

**Notation.** μ̄ is a probability measure on 𝕋, and for t ≥ 0 let C_k(t) = Σ_{i≤k}conj(δ̂(k−i))z^i with δ = δ_{tμ̄}. For k ≥ 1 and J ⊂ {0,…,k−1} let λ_{J,k}(t) = log dist(C_k(t), span{C_j(t) : j ∈ J}) (distance in H²; also written log dist_t(C_k,span C_J)). For K = {k_1 < … < k_n} ⊂ {1,2,…} put
J_i = {0,k_1,…,k_{i−1}}, λ_i = λ_{J_i,k_i} for 1 ≤ i ≤ n, and λ_0 = 0. Let e_0,…,e_n be the orthonormalization of C_0,C_{k_1},…,C_{k_n} and G_{im} = ∫ē_ie_mdμ̄ (all depend on t); so G_{00} = 1. For M > 0 let

  (1.1)  𝒫 = 𝒫(μ̄,K,M) = sup ∫_0^MG_{i(t)i(t)}(t)dt over all nondecreasing step functions i : [0,M] → {0,1,…,n}.

> **Proposition 4.** (a) λ_{J,k}(0) = 0, λ_{J,k}(t) ≥ 0, and λ_i′ = 1−G_{ii} ≤ 1. Hence ∫_0^tG_{ii}(u)du ≤ t for all t ≥ 0, all μ̄ and all K, and
>   𝒫 = M + sup{Σ_{i=0}^n(λ_i(t_i) − λ_i(t_{i+1})) : 0 = t_0 ≤ t_1 ≤ … ≤ t_{n+1} = M}.
> (b) If μ̄ ≤ Γm (m = normalized Lebesgue measure), then 0 ⪯ G ⪯ Γ. In particular λ_i′ ≥ −(Γ−1), 𝒫 ≤ ΓM, and Σ_{m≠i}|G_{im}|² ≤ G_{ii}(Γ−G_{ii}).
>
> **Theorem 5.** Let M > 0 and 0 < ε ≤ 1. For every probability measure μ̄ and every K with |K| = n ≥ 1,
>   cost_{Mμ̄}(K) ≤ (n+1)^{1/2}(1+2/ε)^n exp((1+ε)𝒫(μ̄,K,M) − M).
>
> **Corollary 6.** Suppose there are β ∈ (0,½], C ∈ [1,1/β) and C′ ≥ 0 such that 𝒫(β^{−1}χ_Edm,K,M) ≤ CM + C′|K| for all measurable E ⊂ 𝕋 with |E| = β, all M > 0 and all finite nonempty K. Then N134 has an affirmative answer. In particular this holds if for all such E (μ̄ = β^{−1}χ_Edm),
> all k ≥ 1, all J ⊂ {0,…,k−1} with 0 ∈ J and all 0 ≤ s ≤ t
>
>   (1.2)  dist_s(C_k, span C_J) ≤ e^{C′+(C−1)(t−s)} dist_t(C_k, span C_J).

*Remarks.* 1. For μ̄ = β^{−1}χ_Edm the bound 𝒫 ≤ M/β, and (1.2) with C = 1/β, C′ = 0, are trivial (Proposition 4(b)). With them Theorem 5 gives cost ≤ c e^{Bn+AM} for every A > (1−β)/β, and the reduction theorem of constructor_A.md (semi-one-sided-5) needs A < (1−β)/β. So *any* improvement of the
trivial slope 1/β, uniform in E, K, M, is enough. 2. A loss of the form (2+M/n)^{C′n} is harmless, because n log(2+M/n) ≤ ηM + C(η)n for every η > 0; a loss n^{C′n} is not. In (1.2) a factor (1+t−s)^{C′} is harmless for the same reason.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Proposition 4, Theorem 5, Corollary 6 | [proved] §3 (uses Proposition 5 of constructor_A2.md and Theorem 1 of constructor_A.md of semi-one-sided-5) |
| (1.2) for one atom, with C = 1, C′ = 0 | [proved] Theorem 1 of the present constructor_A.md (a point mass is not of the form β^{−1}χ_Edm; it only illustrates (1.2)) |
| The hypothesis of Corollary 6, or (1.2), for some β and C < 1/β | [open]; numerical evidence for (1.2) in §4 |

## 3. Proofs

**Proposition 4.** (a) At t = 0, C_k = z^k. The coefficient of z^k in C_k(t) is conj(δ̂(0)) = 1, and span{C_j : j < k} consists of all polynomials of degree < k. So the distance to span C_J is at least 1. Let F(t) = C_k(t) − Σ_{j∈J}c_j(t)C_j(t) be the residual. For fixed coefficients
c_j, (d/dt)‖F‖² = −2Re⟨AF,F⟩ = 2(‖F‖² − ∫|F|²dμ̄), where dC_k/dt = −AC_k and Re⟨Af,f⟩ = ∫|f|²dμ̄ − ‖f‖² for polynomials f (constructor_A2.md, proof of Proposition 5(b)). The derivative with respect to the c_j vanishes at the minimum. With J = J_i, k = k_i, F is a multiple of e_i, so λ_i′ = 1 − ∫|e_i|²dμ̄.
Integration gives t − ∫_0^tG_{ii} = λ_i(t) ≥ 0, and ∫_s^tG_{ii} = t−s + λ_i(s) − λ_i(t). A nondecreasing step function is given by i on [t_i,t_{i+1}) (empty intervals allowed), which gives the formula for 𝒫.
(b) For f = Σξ_ie_i, ξ*Gξ = ∫|f|²dμ̄ ∈ [0,Γ‖f‖²]. So G² ⪯ ΓG, and the diagonal entries give Σ_m|G_{im}|² ≤ ΓG_{ii}. ∎

**Theorem 5.** By Proposition 5 of constructor_A2.md, cost_{Mμ̄}(K)² = Σ_{i=0}^n|α_i(M)|², where α(0) = (1,0,…,0) and

  (3.1)  α_i′ = (G_{ii}−1)α_i + 2Σ_{m<i}G_{im}α_m on [0,M].

For 0 ≤ i ≤ n and t ∈ [0,M] let 𝒱_i(t) = (1+ε)·sup∫_t^MG_{j(u)j(u)}(u)du over all nondecreasing step functions j : [t,M] → {i,i+1,…,n}. Then
 (i) 𝒱_i ≤ 𝒱_m for m < i (fewer paths); (ii) 𝒱_i(M) = 0 and 𝒱_0(0) = (1+ε)𝒫; (iii) 𝒱_i is Lipschitz, and 𝒱_i(t) ≥ (1+ε)∫_t^{t+h}G_{ii}du + 𝒱_i(t+h) for h > 0 (stay at i on [t,t+h), then follow a path for t+h), so 𝒱_i′ ≤ −(1+ε)G_{ii} almost everywhere.
Let ρ = ε/(2+ε), so ρ/(1−ρ) = ε/2, and β_i = w_iα_i with w_i(t) = ρ^ie^{𝒱_i(t)}. For m < i, w_i/w_m ≤ ρ^{i−m} by (i). Let Y = Σ_i|β_i|². Since |G_{im}| ≤ (G_{ii}G_{mm})^{1/2}, (3.1) gives

  Y′ ≤ 2Σ_i(G_{ii}−1+𝒱_i′)|β_i|² + 4Σ_{m<i}ρ^{i−m}(G_{ii}G_{mm})^{1/2}|β_i||β_m|,

and the last sum is at most 2Σ_{m<i}ρ^{i−m}(G_{ii}|β_i|²+G_{mm}|β_m|²) ≤ 4(ρ/(1−ρ))Σ_iG_{ii}|β_i|² = 2εΣ_iG_{ii}|β_i|². Hence Y′ ≤ 2Σ_i((1+ε)G_{ii}−1+𝒱_i′)|β_i|² ≤ −2Y by (iii). As Y(0) = w_0(0)² = e^{2(1+ε)𝒫}, we get Y(M) ≤ e^{2(1+ε)𝒫−2M}. By (ii), w_i(M) = ρ^i, so
|α_i(M)| ≤ ρ^{−n}e^{(1+ε)𝒫−M} for all i ≤ n. Here ρ^{−1} = 1+2/ε. Sum over i. ∎

**Corollary 6.** Choose ε ∈ (0,1] with (1+ε)C < 1/β and put A = (1+ε)C−1; then A ≥ 0 and Aβ < 1−β. For l > 0 and |E| = β, l·χ_Edm = Mμ̄ with M = lβ, μ̄ = β^{−1}χ_Edm. By Theorem 5, cost_{Mμ̄}(K) ≤ exp(B|K|+AM) with B = ½ + log(1+2/ε) + (1+ε)C′ (for K = ∅ the cost is 1). This is condition (1.1) of
Theorem 1 of constructor_A.md (semi-one-sided-5), which gives the affirmative answer. If (1.2) holds, then λ_i(t_i) − λ_i(t_{i+1}) ≤ C′ + (C−1)(t_{i+1}−t_i) for 1 ≤ i ≤ n, and λ_0 = 0; so 𝒫 ≤ CM + C′n by Proposition 4(a). ∎

## 4. What is known about (1.2)
1. *One atom:* λ_{J,k} is nondecreasing (Theorem 1 of constructor_A.md), so (1.2) holds with C = 1, C′ = 0, 𝒫 = M.
2. *Several atoms, numerically* (`code_A2/`; no proof uses it). Let D_ℓ be the largest value found for λ_{J,k}(τ) − λ_{J,k}(τ+ℓ). The largest values were found for two equal atoms and exactly one missing index, J = {0,…,k−1}∖{k−m}. In this family D_1 = 0.53, 0.91, 1.14, 1.27, 1.33 for m = 4, 8, 16, 32, 64, and for
   m = 8 (τ+ℓ ≤ 200) D_1, D_2, D_4, D_8, D_16 = 0.91, 1.48, 2.14, 2.84, 3.55, an increase of about log 2 for each doubling. Hill climbs with 2 to 6 atoms and few or many missing indices gave nothing larger. This suggests λ(τ)−λ(τ+ℓ) ≤ c+c′log(1+ℓ), which is much more than needed.
3. The pointwise bound G_{ii} ≤ 1 is false for several atoms (constructor_A2.md of semi-one-sided-5); in the family above max G_{ii} = 1.55, 2.06, 2.53, 2.88, 3.19 for m = 4,…,64. We do not know whether sup G_{ii} over all measures, times and sets is finite. If it is, (1.2) holds for small β.
4. *The soft information is not enough.* Let Γ > 1. The properties 0 ⪯ G(t) ⪯ Γ, G_{00} = 1, ∫_0^tG_{ii} ≤ t and the flow (3.1) alone allow |α(M)| ≥ c^{log M}e^{(Γ−1)M}, c = c(Γ) > 0, with n of size log M: fix 1 < q < Γ/(Γ−1), let index s be active (G_{ss} = Γ) on [t_s,t_{s+1}], t_{s+1} = qt_s, and G_{ss} = 0 at other
   times, and pass from s to s+1 during one unit of time with the block G = Γvv*, v = (cos θ, sin θ), θ from 0 to π/2; each passage costs a constant factor. So a proof must use how δ_{tμ̄} depends on t for fixed J and k. This is what (1.2) asks.
5. *A form without δ.* By duality (as in Section 3.2 of constructor_A.md), dist_t(C_k,span C_J)^{−1} = min{‖T_{φ̄_t}q‖ : q(0) = 1, spec q ⊂ {0}∪I}, I = {k−i : i < k, i ∉ J}, φ_t = 1/δ_{tμ̄}, T_{φ̄}z^m = Σ_{i≤m}conj(φ̂(m−i))z^i. For one missing index, I = {m} and dist_t² = 1 + |φ̂_t(m)|²/Σ_{j<m}|φ̂_t(j)|². Already for
   I = {m} and all μ̄ = β^{−1}χ_Edm we have no proof of (1.2) with C < 1/β.

## 5. Literature
Energy estimates with weights given by a value function are standard for triangular systems. We do not know a source for Theorem 5 or for condition (1.2) in this context. **Verdict: NEW AS FAR AS WE CAN TELL** (as a reduction for N134; no separate search was made).

## 6. Steps an auditor should attack
1. Proposition 4(a): dist ≥ 1, and the sign in λ_i′ = 1−G_{ii}. 2. Theorem 5: properties (i)–(iii) of 𝒱_i and the factor 4ρ/(1−ρ). 3. Corollary 6: the constants must not depend on E, l, K. 4. Section 4.4: the constraint ∫_0^tG_{ss} ≤ t at t = t_{s+1}, that is, Γ(q−1) ≤ q.
