Curated by Paata Ivanisvili

# Constructor report A2 — N134: sparse Laguerre sums, a path bound for the cost, and a criterion with single distances (laguerre-gaps)

Tuesday 22 December 2026, Pacific time. Addendum to constructor_A.md of this folder (frozen, md5 b117950ad11ea557760e5fde55499992), written 13:30–13:55 PT. "[S5-A]" and "[S5-A2]" are targets/semi-one-sided-5/constructor_A.md and constructor_A2.md; their notation (δ_μ, cost_μ(K), D(M,n), C_k, G_{im}, α_i) is used.

**Status: PARTIAL (complete results in Part I; Part II is a reduction; N134 stays OPEN).** *Part I, proved from Theorem 1 of constructor_A.md:* sharp inequalities for sums of n Laguerre polynomials with arbitrary indices (Theorem 4), and Conjecture X for a few more measures (Corollary 5). *Part II, proved:* for every measure
the cost is bounded by the largest integral of the diagonal terms G_ii(t) along a nondecreasing path i(t) (Theorem 7). This gives a criterion for N134 (Corollary 8). It holds, for example, if along every ray of measures the distance of one vector C_k from the span of other vectors C_j cannot drop at almost the
maximal speed for a long time, uniformly in all data; the number of frequencies does not occur in this condition. Proposition 9 is a second criterion, with fixed polynomials. **Not claimed:** that the hypotheses of Corollary 8 or Proposition 9 hold, Conjecture X for general measures, or an answer to N134.

---

## 1. Claims

**Part I.** Notation of constructor_A.md: ‖f‖_a² = ∫_a^∞|f(s)|²e^{−(s−a)}ds, and E_j(c) ≥ 0 is the coefficient of w^j in exp(cw/(1−w)), so Σ_{j<n}E_j(c) = L_{n−1}(−c). Let 𝒯_n(c) be the n×n matrix with entries E_{i−m}(c) for m ≤ i and 0 for m > i.

> **Theorem 4.** Let n ≥ 1, let 0 ≤ k_1 < … < k_n be integers and Q = Σ_{i=1}^nq_iL_{k_i} with complex q_i.
> (a) |Q(a)|² ≤ n‖Q‖_a² for every a ≥ 0.
> (b) ‖Q‖_a ≤ ‖𝒯_n(b−a)‖·‖Q‖_b ≤ L_{n−1}(a−b)·‖Q‖_b for 0 ≤ a < b. In particular Σ|q_i|² ≤ L_{n−1}(−b)²∫_b^∞|Q(s)|²e^{−(s−b)}ds.
> For {k_1,…,k_n} = {0,…,n−1} the constants n and ‖𝒯_n(b−a)‖ are attained. So for n terms with any gaps the best constants are those of the polynomials of degree < n.
>
> **Corollary 5.** Let M,c ≥ 0, let N ≥ 1 be an integer and |w| ≤ 1. Let μ be the positive measure with μ(𝕋) = M+c and, for q ≥ 1, μ̂(q) = Mw^{q/N} if N | q, and μ̂(q) = 0 otherwise. (For |w| = 1: N equal atoms of mass M/N at the solutions of z^N = w̄, plus the constant density c; for |w| < 1: a Poisson kernel
> in the variable z^N times M, plus c.) Then cost_μ(K) ≤ D(M,|K|) ≤ D(μ(𝕋),|K|) for every finite K ⊂ {1,2,…}: Conjecture X holds for μ.

**Part II.** μ̄ is a probability measure on 𝕋, and for t ≥ 0 let C_k(t) = Σ_{i≤k}conj(δ̂(k−i))z^i with δ = δ_{tμ̄}. For k ≥ 1 and J ⊂ {0,…,k−1} let λ_{J,k}(t) = log dist_t(C_k,span C_J), the logarithm of the distance in H² of C_k(t) from span{C_j(t) : j ∈ J}. For K = {k_1 < … < k_n} ⊂ {1,2,…} put J_i = {0,k_1,…,k_{i−1}},
λ_i = λ_{J_i,k_i} for 1 ≤ i ≤ n, and λ_0 = 0. Let e_0,…,e_n be the orthonormalization of C_0,C_{k_1},…,C_{k_n} and G_{im} = ∫ē_ie_mdμ̄ (all depend on t); so G_{00} = 1. For M > 0 let

  (1.1)  𝒫 = 𝒫(μ̄,K,M) = sup ∫_0^MG_{i(t)i(t)}(t)dt over all nondecreasing step functions i : [0,M] → {0,1,…,n}.

> **Proposition 6.** (a) λ_{J,k}(0) = 0, λ_{J,k}(t) ≥ 0, and λ_i′ = 1−G_{ii} ≤ 1. Hence ∫_0^tG_{ii}(u)du ≤ t for all t ≥ 0, all μ̄ and all K, and
>   𝒫 = M + sup{Σ_{i=0}^n(λ_i(t_i) − λ_i(t_{i+1})) : 0 = t_0 ≤ t_1 ≤ … ≤ t_{n+1} = M}.
> (b) If μ̄ ≤ Γm (m = normalized Lebesgue measure), then 0 ⪯ G ⪯ Γ. In particular λ_i′ ≥ −(Γ−1), 𝒫 ≤ ΓM, and Σ_{m≠i}|G_{im}|² ≤ G_{ii}(Γ−G_{ii}).
>
> **Theorem 7.** Let M > 0 and 0 < ε ≤ 1. For every probability measure μ̄ and every K with |K| = n ≥ 1,
>   cost_{Mμ̄}(K) ≤ (n+1)^{1/2}(1+2/ε)^n exp((1+ε)𝒫(μ̄,K,M) − M).
>
> **Corollary 8.** Suppose there are β ∈ (0,½], C ∈ [1,1/β) and C′ ≥ 0 such that 𝒫(β^{−1}χ_Edm,K,M) ≤ CM + C′|K| for all measurable E ⊂ 𝕋 with |E| = β, all M > 0 and all finite nonempty K. Then N134 has an affirmative answer. In particular this holds if for all such E (μ̄ = β^{−1}χ_Edm), all k ≥ 1, all J ⊂ {0,…,k−1} with
> 0 ∈ J and all 0 ≤ s ≤ t
>
>   (1.2)  dist_s(C_k, span C_J) ≤ e^{C′+(C−1)(t−s)} dist_t(C_k, span C_J).

>
> **Proposition 9 (a criterion with fixed polynomials).** Let T_t = T_{δ̄}, δ = δ_{tμ̄}, be the operator T_tz^k = C_k(t) on polynomials. Suppose there are β ∈ (0,½], A ∈ [0,1/β−1), B ≥ 0 and c ≥ 1 such that for all measurable E with |E| = β, μ̄ = β^{−1}χ_Edm, all M > 0, all n ≥ 1 and all polynomials g with at most n nonzero coefficients
>
>   (1.3)  ‖T_tg‖ ≤ c e^{Bn+AM}‖T_Mg‖ for 0 ≤ t ≤ M.
>
> Then N134 has an affirmative answer. (With A = 1/β−1, B = 0, c = 1 the inequality (1.3) is trivial.)

*Remarks.* 1. For μ̄ = β^{−1}χ_Edm the bound 𝒫 ≤ M/β, and (1.2) with C = 1/β, C′ = 0, are trivial (Proposition 6(b)). With them Theorem 7 gives cost ≤ c e^{Bn+AM} for every A > (1−β)/β, and Theorem 1 of [S5-A] needs A < (1−β)/β. So *any* improvement of the trivial slope 1/β, uniform in E, K, M, is enough.
2. A loss of the form (2+M/n)^{C′n} is harmless, because n log(2+M/n) ≤ ηM + C(η)n for every η > 0; a loss n^{C′n} is not. In (1.2) a factor (1+t−s)^{C′} is harmless.
3. Theorem 7 holds, with the same proof, for every basis p_0 = 1, p_1,…,p_n of span{1,z^k : k ∈ K} with p_j(0) = 0 for j ≥ 1 in place of the monomials: e_0,…,e_n is then the orthonormalization of T_{δ̄}p_0,…,T_{δ̄}p_n, T_{δ̄}z^k = C_k. (One needs only ⟨φ,T_{δ̄}p_j⟩ = conj p_j(0) and p_0 ⊥ p_j.) So in Corollary 8 one good order, or
one good basis, for each (E,K,M) is enough.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 4, Corollary 5 | [proved] §3, from Theorem 1 and Corollary 3 of constructor_A.md (this folder) |
| Proposition 6, Theorem 7, Corollary 8, Proposition 9 | [proved] §4 (uses Proposition 5 of [S5-A2] and Theorem 1 of [S5-A]) |
| The hypotheses of Corollary 8 and of Proposition 9; (1.2) for some β and C < 1/β | [open]; numerical evidence for (1.2) in §5 |

## 3. Proofs for Part I

**Theorem 4.** Let X(a) be the system L_{k_1}(a+·),…,L_{k_n}(a+·) in L²((0,∞),e^{−u}du), X = 𝒬R with the orthonormalization 𝒬 = (q_1(a+·),…,q_n(a+·)) and R(a) upper triangular with positive diagonal. By Theorem 1 of constructor_A.md with J = {k_1,…,k_{i−1}}, k = k_i, |q_i(a)| ≤ 1 for all a ≥ 0 and all i. (We write q for the vector
(q_1,…,q_n) of coefficients of Q.) Put ξ(a) = R(a)q, the coordinates of Q in the orthonormal system; so |ξ(a)| = ‖Q‖_a.
(a) |Q(a)|² = |Σξ_i(a)q_i(a)|² ≤ |ξ(a)|²Σq_i(a)² ≤ n‖Q‖_a², where q_i(a) are the values of the orthonormal functions.
(b) From X′ = ∂_uX we get 𝒬*𝒬′ + R′R^{−1} = W, W_{mi} = ⟨∂_uq_i,q_m⟩. Here 𝒬*𝒬′ is antisymmetric and T = R′R^{−1} is upper triangular, so T_{mi} = W_{mi}+W_{im} for m < i and T_{ii} = W_{ii}. Integration by parts gives W_{mi}+W_{im} = ∫_0^∞∂_u(q_iq_m)e^{−u}du = δ_{im} − q_i(a)q_m(a). Since ξ′ = Tξ,

  ξ_m′ = ½(1−q_m(a)²)ξ_m − Σ_{i>m}q_m(a)q_i(a)ξ_i.

Fix b and put η_m(c) = |ξ_m(b−c)|, 0 ≤ c ≤ b. Since |q_i(·)| ≤ 1 at the end point, η_m′ ≤ Σ_{i>m}η_i. The functions y_m(c) = Σ_{i≥m}E_{i−m}(c)η_i(0) satisfy y_m(0) = η_m(0) and y_m′ = Σ_{i>m}y_i, because E_j′ = Σ_{l<j}E_l. By induction on m = n,n−1,…,1, η_m ≤ y_m. So |ξ(a)| ≤ ‖𝒯_n(b−a)‖|ξ(b)|. Moreover
𝒯_n(c) = Σ_{j<n}E_j(c)N^j with a nilpotent shift N, so ‖𝒯_n(c)‖ ≤ Σ_{j<n}E_j(c) = L_{n−1}(−c). For a = 0, ‖Q‖_0² = Σ|q_i|².
*Sharpness.* If k_i = i−1, then q_i(a+u) = L_{i−1}(u), R(a) = (L^{(−1)}_{i−m}(a))_{m≤i}, and R(a)R(b)^{−1} = 𝒯_n(b−a), because the generating functions are exp(−aw/(1−w)) and exp(bw/(1−w)). So the norm is attained in (b); in (a) take ξ(a) = (1,…,1). ∎

**Corollary 5.** Let δ_1 = exp(−2Mz/(1−z)), the function δ of the point mass M at 1. Then δ_μ(z) = exp(−2MΣ_{p≥1}w^pz^{Np}) = δ_1(wz^N). Let K_N = {k/N : k ∈ K, N | k}, and let u be the minimizer for Mδ_1 (the point mass at 1) and K_N (u = 1 if K_N = ∅). By Corollary 3 of constructor_A.md, ‖u‖ ≤ D(M,|K_N|). Put v(z) = u(wz^N). Then v(0) = 1, ‖v‖ ≤ ‖u‖, and
δ_μv = (δ_1u)(wz^N) has the coefficient 0 at k if N ∤ k, and w^{k/N}(δ_1u)^(k/N) = 0 if k ∈ K, N | k. So cost_μ(K) ≤ ‖v‖ ≤ D(M,|K_N|) ≤ D(M,|K|) ≤ D(M+c,|K|), as D increases in both variables. ∎

## 4. Proofs for Part II

**Proposition 6.** (a) At t = 0, C_k = z^k. The coefficient of z^k in C_k(t) is conj(δ̂(0)) = 1, and span{C_j : j < k} consists of all polynomials of degree < k. So the distance to span C_J is at least 1. Let F(t) = C_k(t) − Σ_{j∈J}c_j(t)C_j(t) be the residual. For fixed coefficients c_j,
(d/dt)‖F‖² = −2Re⟨AF,F⟩ = 2(‖F‖² − ∫|F|²dμ̄), where dC_k/dt = −AC_k and Re⟨Af,f⟩ = ∫|f|²dμ̄ − ‖f‖² for polynomials f ([S5-A2], proof of Proposition 5(b)). The derivative with respect to the c_j vanishes at the minimum. For J = J_i, k = k_i, F is a multiple of e_i, so λ_i′ = 1 − ∫|e_i|²dμ̄. Integration gives
t − ∫_0^tG_{ii} = λ_i(t) ≥ 0 and ∫_s^tG_{ii} = t−s + λ_i(s) − λ_i(t). A nondecreasing step function has the value i on [t_i,t_{i+1}) (empty intervals allowed), which gives the formula for 𝒫.
(b) For f = Σξ_ie_i, ξ*Gξ = ∫|f|²dμ̄ ∈ [0,Γ‖f‖²]. So G² ⪯ ΓG, and the diagonal entries give Σ_m|G_{im}|² ≤ ΓG_{ii}. ∎

**Theorem 7.** By Proposition 5 of [S5-A2], cost_{Mμ̄}(K)² = Σ_{i=0}^n|α_i(M)|², where α(0) = (1,0,…,0) and

  (4.1)  α_i′ = (G_{ii}−1)α_i + 2Σ_{m<i}G_{im}α_m on [0,M].

For 0 ≤ i ≤ n and t ∈ [0,M] let 𝒱_i(t) = (1+ε)·sup∫_t^MG_{j(u)j(u)}(u)du over all nondecreasing step functions j : [t,M] → {i,i+1,…,n}. Then
 (i) 𝒱_i ≤ 𝒱_m for m < i (fewer paths); (ii) 𝒱_i(M) = 0 and 𝒱_0(0) = (1+ε)𝒫; (iii) 𝒱_i is Lipschitz, and 𝒱_i(t) ≥ (1+ε)∫_t^{t+h}G_{ii}du + 𝒱_i(t+h) for h > 0 (stay at i on [t,t+h), then follow a path for t+h), so 𝒱_i′ ≤ −(1+ε)G_{ii} almost everywhere.
Let ρ = ε/(2+ε), so ρ/(1−ρ) = ε/2, and β_i = w_iα_i with w_i(t) = ρ^ie^{𝒱_i(t)}. For m < i, w_i/w_m ≤ ρ^{i−m} by (i). Let Y = Σ_i|β_i|². Since |G_{im}| ≤ (G_{ii}G_{mm})^{1/2}, (4.1) gives

  Y′ ≤ 2Σ_i(G_{ii}−1+𝒱_i′)|β_i|² + 4Σ_{m<i}ρ^{i−m}(G_{ii}G_{mm})^{1/2}|β_i||β_m|,

and the last sum is at most 2Σ_{m<i}ρ^{i−m}(G_{ii}|β_i|²+G_{mm}|β_m|²) ≤ 4(ρ/(1−ρ))Σ_iG_{ii}|β_i|² = 2εΣ_iG_{ii}|β_i|². Hence Y′ ≤ 2Σ_i((1+ε)G_{ii}−1+𝒱_i′)|β_i|² ≤ −2Y by (iii). As Y(0) = w_0(0)² = e^{2(1+ε)𝒫}, we get Y(M) ≤ e^{2(1+ε)𝒫−2M}. By (ii), w_i(M) = ρ^i, so |α_i(M)| ≤ ρ^{−n}e^{(1+ε)𝒫−M}
for all i ≤ n. Here ρ^{−1} = 1+2/ε. Sum over i. ∎

**Corollary 8.** Choose ε ∈ (0,1] with (1+ε)C < 1/β and put A = (1+ε)C−1; then A ≥ 0 and Aβ < 1−β. For l > 0 and |E| = β, l·χ_Edm = Mμ̄ with M = lβ, μ̄ = β^{−1}χ_Edm. By Theorem 7, cost_{Mμ̄}(K) ≤ exp(B|K|+AM) with B = ½ + log(1+2/ε) + (1+ε)C′ (for K = ∅ the cost is 1). This is condition (1.1) of Theorem 1 of [S5-A], which gives the
affirmative answer. If (1.2) holds, then λ_i(t_i) − λ_i(t_{i+1}) ≤ C′ + (C−1)(t_{i+1}−t_i) for 1 ≤ i ≤ n, and λ_0 = 0; so 𝒫 ≤ CM + C′n by Proposition 6(a). ∎

**Proposition 9.** Let K ≠ ∅, |K| = n, and let 1+p_1 be the element of 1+span{z^k : k ∈ K} for which ‖T_M(1+p_1)‖ is minimal. By the dual formula (5.1) of [S5-A], cost_{Mμ̄}(K)^{−1} = ‖T_M(1+p_1)‖. If p_1 = 0 the cost is 1. Otherwise 1+T_Mp_1 is orthogonal to T_Mp_1 (T_M1 = 1), so
cost_{Mμ̄}(K)^{−2} = 1 − |(T_Mp_1)(0)|²/‖T_Mp_1‖². Let S*f = (f−f(0))/z and g = S*p_1, a polynomial with at most n nonzero coefficients. Since T_t commutes with S*, ‖T_Mp_1‖² = |(T_Mp_1)(0)|² + ‖T_Mg‖², hence

  cost_{Mμ̄}(K)² = 1 + |(T_Mp_1)(0)|²/‖T_Mg‖².

Let y(t) = (T_tp_1)(0); y(0) = p_1(0) = 0. From dT_t/dt = −AT_t, (Af)(0) = 2Σ_{q≥1}f̂(q)conj(μ̄̂(q)) and Σ_{q≥1}|μ̄̂(q)|² ≤ 1/(2β) we get |y′(t)| ≤ (2/β)^{1/2}‖S*T_tp_1‖ = (2/β)^{1/2}‖T_tg‖. By (1.3), |y(M)| ≤ (2/β)^{1/2}Mc e^{Bn+AM}‖T_Mg‖, so cost_{Mμ̄}(K) ≤ 1 + (2/β)^{1/2}cM e^{Bn+AM} ≤ c_1e^{Bn+A_1M} with
A < A_1 < (1−β)/β and c_1 = c_1(β,c,A,A_1). This is (1.1) of Theorem 1 of [S5-A]. For the trivial case: T_tg = T_{φ̄}T_Mg with φ = 1/δ_{(M−t)μ̄}, and |φ| ≤ e^{(1/β−1)(M−t)}. ∎

## 5. What is known about (1.2)
1. *One atom:* λ_{J,k} is nondecreasing (Theorem 1 of constructor_A.md), so (1.2) holds with C = 1, C′ = 0, and 𝒫 = M. (A point mass is not of the form β^{−1}χ_Edm; it is a limit of such measures with β → 0.)
2. *Several atoms, numerically* (`code_A2/`; no proof uses it). Let D_ℓ be the largest value found for λ_{J,k}(τ) − λ_{J,k}(τ+ℓ). The largest values were found for two equal atoms and exactly one missing index, J = {0,…,k−1}∖{k−m}. In this family D_1 = 0.53, 0.91, 1.14, 1.27, 1.33 for m = 4, 8, 16, 32, 64, and for m = 8 (τ+ℓ ≤ 200)
   D_1, D_2, D_4, D_8, D_16 = 0.91, 1.48, 2.14, 2.84, 3.55, an increase of about log 2 for each doubling. Hill climbs with 2 to 6 atoms and few or many missing indices gave nothing larger. (`check_sparse_sums.py` checks Theorem 4, `check_part2.py` the formulas of Part II.) This suggests λ(τ)−λ(τ+ℓ) ≤ c+c′log(1+ℓ), which is much more than needed.
3. The pointwise bound G_{ii} ≤ 1 is false for several atoms ([S5-A2], Section 5); in the family above max G_{ii} = 1.55, 2.06, 2.53, 2.88, 3.19 for m = 4,…,64. We do not know whether sup G_{ii} over all measures, times and sets is finite. If it is, (1.2) holds for small β.
4. *The soft information is not enough.* Let Γ > 1. The properties 0 ⪯ G(t) ⪯ Γ, G_{00} = 1, ∫_0^tG_{ii} ≤ t and the flow (4.1) alone allow |α(M)| ≥ c^{log M}e^{(Γ−1)M}, c = c(Γ) > 0, with n of size log M: fix 1 < q < Γ/(Γ−1), let the index s be active (G_{ss} = Γ) on [t_s,t_{s+1}], t_{s+1} = qt_s, and G_{ss} = 0 at other times, and pass from s to s+1
   during one unit of time with the block G = Γvv*, v = (cos θ, sin θ), θ from 0 to π/2; each passage costs a constant factor. So a proof must use how δ_{tμ̄} depends on t for fixed J and k. This is what (1.2) asks.
5. *A form without δ.* By duality (as in Section 3.2 of constructor_A.md), dist_t(C_k,span C_J)^{−1} = min{‖T_{φ̄_t}q‖ : q(0) = 1, spec q ⊂ {0}∪I}, I = {k−i : i < k, i ∉ J}, φ_t = 1/δ_{tμ̄}, T_{φ̄}z^m = Σ_{i≤m}conj(φ̂(m−i))z^i. For one missing index, I = {m} and dist_t² = 1 + |φ̂_t(m)|²/Σ_{j<m}|φ̂_t(j)|². Already for I = {m} and all
   μ̄ = β^{−1}χ_Edm we have no proof of (1.2) with C < 1/β.

## 6. Literature
Theorem 4 is an analogue, for Laguerre sums with gaps on a tail [b,∞), of Turán's lemma for exponential sums, where the constants depend only on the number of terms and the size of the sets (P. Turán; F. Nazarov, 1993); for Müntz polynomials there are results of P. Borwein and T. Erdélyi. We found no source for Theorem 4, for Theorem 7, or for condition (1.2).
Energy estimates with weights given by a value function are standard for triangular systems. **Verdict: NEW AS FAR AS WE CAN TELL** (short search only).

## 7. Steps an auditor should attack
1. Theorem 4(b): the signs in T_{mi} and the direction of the comparison (from b down to a). 2. Corollary 5: that δ_μ(z) = δ_1(wz^N), and which measure this is (conjugation of w). 3. Proposition 6(a): dist ≥ 1, and the sign in λ_i′ = 1−G_{ii}. 4. Theorem 7: properties (i)–(iii) of 𝒱_i and the factor 4ρ/(1−ρ). 5. Corollary 8: the constants must not depend on
E, l, K. 6. Proposition 9: the formula for cost² and the use of S*. 7. Section 5.4: the constraint ∫_0^tG_{ss} ≤ t at t = t_{s+1}, that is, Γ(q−1) ≤ q.
