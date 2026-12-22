Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the statements of semi-one-sided-maximizers (N134)

Started Tuesday 22 December 2026, 11:44 PT. Proofs written by 11:49 PT, numerical checks 11:49–11:56 PT, literature search 11:52–11:53 PT, final version 11:56 PT. Level 1 throughout.

**Sources used.** Only `blind_statements_A.md` (md5 b7a68af954c3d9a0072fd20a6dda79c5) and the common rules. (F1)–(F4) are used as the statements file allows; Section 8 contains short proofs of (F1)–(F3), so only (F4), the link to N134, remains a black box. No other file of the target folder was opened, and no hints. Disclosure: in earlier tasks I made editorial corrections in the paper `paper/semi-one-sided` and wrote the blind reconstruction of the second set of statements of `semi-one-sided-5`; the algebra of Section 1 is the one that I used there.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 1 (a), (b) | VALID | Section 2 |
| Proposition 2 | VALID | Section 3 |
| Corollary 3 (i), (ii), (iii) | VALID; the consequences for N134 depend on (F4) | Section 4 |
| Proposition 4 | VALID (also for real measures) | Section 5 |
| Corollary 5 (i), (ii), final bound | VALID | Section 6 |

No statement needs a correction.

## 1. Preliminaries

K_0 = K ∪ {0}, ⟨f,g⟩ = ∫f ḡ dm. S^* is the backward shift on polynomials: S^{*j}z^k = z^{k−j} for j ≤ k, and 0 for j > k. For a formal power series g and a polynomial p let T_ḡp = Σ_{j≥0}conj(ĝ(j))S^{*j}p (a finite sum). For polynomials p, v and u ∈ H²
**(1.1)** ⟨T_ḡp,u⟩ = Σ_qp̂(q)conj((gu)^(q)), T_f̄T_ḡ = T_{conj(fg)}
(for p = z^k both sides of the first formula are Σ_jconj(ĝ(j)û(k−j)); the second is S^{*i}S^{*j} = S^{*(i+j)}), and
**(1.2)** ⟨S^{*j}v,v⟩ = Σ_kv̂(k)conj(v̂(k−j)) = (|v|²)^(j), j ≥ 0.

*The minimizer.* Let C_k = T_{conj(δ_μ)}z^k; it has degree k and leading coefficient 1, and C_0 = 1. By (1.1) conj((δ_μv)^(k)) = ⟨C_k,v⟩. So v ∈ H² is admissible iff ⟨v,C_k⟩ = 1_{k=0} for all k ∈ K_0. These are finitely many linearly independent conditions; hence the element of minimal norm is unique, and it is the unique admissible element of span{C_k: k ∈ K_0}. In other words, v = v_{μ,K} is characterized by
**(1.3)** v = T_{conj(δ_μ)}p, p a polynomial with p̂(q) = 0 for q ∉ K_0, and (δ_μv)^(k) = 1_{k=0} for k ∈ K_0. In particular deg v ≤ N.

*Continuity.* The coefficients of the C_k, k ∈ K_0, are polynomials in the conjugates of μ̂(1),…,μ̂(N). The Gram matrix of the C_k is positive definite for all values of these N numbers, and the coefficients of p solve a linear system with this matrix. So the coefficients of v_{μ,K} and cost_μ(K)² = ‖v_{μ,K}‖² are C^∞ functions of (μ̂(1),…,μ̂(N)) ∈ ℂ^N ≅ ℝ^{2N}, and V(μ), U(μ) are continuous functions of it. For μ = 0: δ_μ = 1, v = 1, cost = V = U = 1.

Let 𝒫 be the set of the Borel probability measures λ on 𝕋 with the weak-* topology, a compact metrizable space on which the moments are continuous. For M ≥ 0, λ ∈ 𝒫 let g(M,λ) = e^{2M}cost_{Mλ}(K)² and J(M,λ) = ∫|v_{Mλ,K}|²dλ = Σ_{q,r≤N}v̂(q)conj(v̂(r))∫ζ^{q−r}dλ. By the last paragraph g and J are continuous on [0,∞)×𝒫, and g(·,λ) is C^∞. (F1) with μ = Mλ, ν = λ gives ∂_Mlog g = 2+2(J/cost²−1), that is,
**(1.4)** ∂_Mg(M,λ) = 2e^{2M}J(M,λ) ≥ 0, a continuous function on [0,∞)×𝒫.
We have m_K(M) = max_λg(M,λ). Let 𝒫(M) be the set of the λ with g(M,λ) = m_K(M); it is compact and not empty. For M > 0 the map λ ↦ Mλ is a homeomorphism of 𝒫(M) onto 𝓜_K(M), and by (F2) |v_{Mλ,K}| = V(Mλ) on supp λ. Hence
**(1.5)** J(M,λ) = V(Mλ)² for all λ ∈ 𝒫(M).
This is also true for M = 0, where 𝒫(0) = 𝒫, 𝓜_K(0) = {0} and both sides are 1. As V and U are continuous and 𝓜_K(M) is compact, V_K^±(M) and U_K^+(M) are attained.

## 2. Theorem 1

**(a)** m_K(0) = 1. Let 0 ≤ M < M′, λ ∈ 𝒫(M), λ′ ∈ 𝒫(M′). By the definition of the maximum
**(2.1)** g(M′,λ)−g(M,λ) ≤ m_K(M′)−m_K(M) ≤ g(M′,λ′)−g(M,λ′).
By (1.4) the left side is ≥ 0, so m_K is nondecreasing; and the right side is ≤ (M′−M)max_{[0,M_0]×𝒫}∂_Mg if M′ ≤ M_0, so m_K is locally Lipschitz.
*Right derivative at M ≥ 0.* Divide (2.1) by M′−M and let M′ ↓ M. The left inequality gives liminf ≥ ∂_Mg(M,λ) for every λ ∈ 𝒫(M). By the mean value theorem the right side is ∂_Mg(ξ,λ′) with M < ξ < M′. Choose a sequence M′ ↓ M along which the quotient tends to its limsup and λ′ → λ_* in 𝒫. Then g(M,λ_*) = lim g(M′,λ′) = lim m_K(M′) = m_K(M), so λ_* ∈ 𝒫(M), and limsup ≤ ∂_Mg(M,λ_*). So the right derivative exists and is max_{λ∈𝒫(M)}∂_Mg(M,λ) = 2e^{2M}V_K^+(M)², by (1.4), (1.5).
*Left derivative at M′ > 0.* Now let M ↑ M′ in (2.1). The right inequality gives limsup ≤ ∂_Mg(M′,λ′) for every λ′ ∈ 𝒫(M′). The left side divided by M′−M is ∂_Mg(ξ,λ), and along a sequence that realizes the liminf λ → λ_* ∈ 𝒫(M′) as before; so liminf ≥ ∂_Mg(M′,λ_*). The left derivative is min_{λ∈𝒫(M′)}∂_Mg(M′,λ) = 2e^{2M′}V_K^−(M′)². ∎

**(b)** A locally Lipschitz function is the integral of its derivative, which exists almost everywhere and is then equal to the right derivative. So m_K(M) = 1+2∫_0^Me^{2t}V_K^+(t)²dt. (V_K^+ is a Borel function, as a multiple of a right derivative of a continuous function.) All μ ∈ 𝓜_K(t) have the same ‖v_{μ,K}‖² = cost_μ(K)² = e^{−2t}m_K(t). Hence U_K^+(t) = e^{2t}V_K^+(t)²/m_K(t), and the right derivative of log m_K at t is 2U_K^+(t). As m_K ≥ 1, log m_K is locally Lipschitz too, and log m_K(M) = 2∫_0^MU_K^+(t)dt. Multiply by e^{−2M}. ∎

## 3. Proposition 2

*Lower bound.* Let k ∈ K and μ_k = (M/k)Σ_{ζ^k=1}δ_ζ. Then μ̂_k(q) = M if k | q and 0 otherwise, so δ_{μ_k}(z) = exp(−2Mz^k/(1−z^k)) = 1−2Mz^k+O(z^{2k}). If v(0) = 1 and (δ_{μ_k}v)^(k) = 0, then v̂(k) = 2M, hence ‖v‖² ≥ 1+4M². As k ∈ K, every v that is admissible for K satisfies this; so cost_{μ_k}(K)² ≥ 1+4M², and the maximum over the measures with mass M is not smaller.
*The trigonometric polynomial.* Let μ ∈ 𝓜_K(M), M > 0. Q = V²−|v|² is ≥ 0 on 𝕋 and has degree ≤ N, because deg v ≤ N. By (F2) Q = 0 on supp μ. Suppose Q ≡ 0. With v^#(z) = z^Nconj(v(1/z̄)), a polynomial, we have v v^# = V²z^N on 𝕋 and hence in ℂ; so v has no zeros off 0 and v = cz^j. As v(0) = 1, v = 1, which contradicts ‖v‖² ≥ 1+4M² > 1.
*Number of atoms.* z^NQ(z) is a polynomial of degree ≤ 2N, not identically 0. As Q ≥ 0 on 𝕋, its zeros on 𝕋 have even multiplicity. So Q has at most N different zeros on 𝕋, supp μ is a finite set with at most N points, and at each of them |v| = V. ∎

## 4. Corollary 3

**(i)** By (F3) (e^{2M}d)′ = 2e^{2M}Λ(M,n)², so e^{2M}D(M,n)² = 1+2∫_0^Me^{2t}Λ(t,n)²dt. By Theorem 1(b) the inequality cost_μ(K) ≤ D(M,n) for all μ of mass M is equivalent to ∫_0^Me^{2t}V_K^+(t)²dt ≤ ∫_0^Me^{2t}Λ(t,n)²dt. If V(μ) ≤ Λ(μ(𝕋),n) on ⋃𝓜_K(M), then V_K^+ ≤ Λ(·,n). ∎
**(ii)** With n = |K| Theorem 1(b) gives for μ(𝕋) = M
 cost_μ(K)² ≤ e^{−2M}+2c_1²e^{2Bn}e^{−2M}∫_0^Me^{(2+2A)t}dt ≤ 1+c_1²e^{2Bn+2AM}/(1+A) ≤ (1+c_1²)e^{2Bn+2AM}.
For K = ∅ the cost is 1. So the hypothesis of (F4) holds with c_0 = (1+c_1²)^{1/2} and β = 1/(2(1+A)) ∈ (0,½]: Aβ < ½ ≤ 1−β. ∎
**(iii)** For μ = 0 or K = ∅ the cost is 1. By Theorem 1(b), for M = μ(𝕋) > 0, n = |K|
 log cost_μ(K) ≤ ∫_0^M(C−1+C(n/t)^{1−ε})dt = (C−1)M+(C/ε)n^{1−ε}M^ε ≤ (C−1)M+(C/ε)((1−ε)n+εM) ≤ (C/ε)n+(2C−1)M,
by the weighted inequality between the arithmetic and the geometric mean. (F4) applies with c_0 = 1, B = C/ε, A = 2C−1 and β = 1/(2(1+A)). ∎

## 5. Proposition 4

Let Dz^k = kz^k on polynomials and on formal power series, h = Σ_{q≥1}μ̂(q)z^q, δ = δ_μ = e^{−2h}. D is a derivation, so Dδ = −2(Dh)δ. From DS^{*j}z^k = (k−j)z^{k−j} = S^{*j}Dz^k−jS^{*j}z^k (both sides are 0 if j > k) we get
**(5.1)** DT_ḡp = T_ḡDp−T_{conj(Dg)}p for every formal power series g and every polynomial p.
Let v = v_{μ,K} and p be as in (1.3). By (5.1) and (1.1)
 Dv = DT_δ̄p = T_δ̄Dp+2T_{conj((Dh)δ)}p = T_δ̄Dp+2T_{conj(Dh)}v.
We take the inner product with v. By (1.1), ⟨T_δ̄Dp,v⟩ = Σ_qq p̂(q)conj((δv)^(q)). Every term is 0: for q ∉ K_0 because p̂(q) = 0, for q ∈ K because (δv)^(q) = 0, and for q = 0 because of the factor q. So by (1.2)
 Σ_{q=1}^Nq|v̂(q)|² = ⟨Dv,v⟩ = 2⟨T_{conj(Dh)}v,v⟩ = 2S, S = Σ_{j=1}^Nj conj(μ̂(j))(|v|²)^(j).
The left side is real, so 2S = S+S̄. As μ is real, ∫ζ^jdμ = conj(μ̂(j)), and therefore
 ∫_𝕋|D|(|v|²)dμ = Σ_{|j|≤N}|j|(|v|²)^(j)conj(μ̂(j)) = S+S̄ = Σ_{q=1}^Nq|v̂(q)|². ∎
(The positivity of μ was not used.)

*Check:* K = {1}: v = 1+2μ̂(1)z, (|v|²)^(1) = 2μ̂(1), both sides are 4|μ̂(1)|².

## 6. Corollary 5

*A formula for |D|.* Let G be a real trigonometric polynomial with a maximum at the point e^{ix}. Then
**(6.1)** (|D|G)(e^{ix}) = ∫_{−π}^π(G(e^{ix})−G(e^{i(x+s)}))/(2sin²(s/2)) ds/2π.
Indeed ∫_{−π}^π(1−cos qs)/(2sin²(s/2)) ds/2π = ∫_{−π}^πsin²(qs/2)/sin²(s/2) ds/2π = |q|, since the last integrand is |Σ_{l<|q|}e^{ils}|². So (6.1) holds for every trigonometric polynomial and every x, if G(e^{i(x+s)}) is replaced by its even part in s. At a maximum the integrand of (6.1) is ≥ 0 and bounded, because the numerator is O(s²); then the replacement does not change the integral.

**(i)** By Proposition 2 μ = Σm_jδ_{e^{it_j}} is a finite sum and |v|² has its maximum V² at every e^{it_j}. (6.1) with G = |v|², summed with the weights m_j, gives ∫|D|(|v|²)dμ = ∫(V²−|v|²)W_μdm, and Proposition 4 gives the formula in (i). Since W_μ ≥ ½Σm_j = M/2,
 f‖v‖² ≥ (M/2)∫(V²−|v|²)dm = (M/2)(V²−‖v‖²), that is, f ≥ (M/2)(U−1). ∎
**(ii)** We show more:
**(6.2)** f ≥ (MU/π)cot(π/(2U)).
Let G = |v|²/‖v‖²; so 0 ≤ G ≤ U, ∫G dm = 1, U ≥ 1. By the formula in (i), f = Σ_jm_jI_j, I_j = ∫(U−G(e^{i(t_j+s)}))w(s) ds/2π with w(s) = 1/(2sin²(s/2)), an even function that decreases on (0,π]. Let r = π/U ∈ (0,π] and H_0(s) = U·1{|s| > r}. The function H(s) = U−G(e^{i(t_j+s)}) satisfies 0 ≤ H ≤ U and has the same mean U−1 as H_0. For |s| < r we have H−H_0 ≥ 0 and w ≥ w(r), for |s| > r we have H−H_0 ≤ 0 and w ≤ w(r). So
 I_j−∫H_0w ds/2π = ∫(H−H_0)(w−w(r)) ds/2π ≥ 0, I_j ≥ (U/π)∫_r^πds/(2sin²(s/2)) = (U/π)cot(r/2) = (U/π)cot(π/(2U)).
Sum over j with the weights m_j; this is (6.2).
If U ≤ 2, there is nothing to prove. Let U > 2 and x = π/(2U) < π/4. The function x cot x decreases on (0,π/4] (its derivative is (½sin 2x−x)/sin²x < 0) to the value π/4. So cot(π/(2U)) ≥ (π/4)(2U/π) = U/2, and (6.2) gives f ≥ MU²/(2π), that is, U ≤ (2πf/M)^{1/2}. ∎

**The final bound.** f ≤ N, because f is a mean value of the numbers q ≤ N with the weights |v̂(q)|²/‖v‖², 0 ≤ q ≤ N. So by (ii) U_K^+(t) ≤ 2+(2πN/t)^{1/2} for t > 0, and by Theorem 1(b)
 max_{μ(𝕋)=M}cost_μ(K)² ≤ exp(2∫_0^M(1+(2πN/t)^{1/2})dt) = exp(2M+4(2πNM)^{1/2}). ∎

## 7. Special cases (is something trivial, false or not sharp?)

(a) *M = 0 and K = {1,…,n}.* m_K′(0+) = 2 = 2e^0V_K^+(0)². For K = {1,…,n} the admissible v have (δ_μv)^(k) = 1_{k=0} for all k ≤ n, so v is the n-th partial sum of φ = 1/δ_μ, and |φ̂(q)| ≤ E_q(M) by |μ̂(q)| ≤ M, with equality for all q if μ = Mδ_ζ. Equality for q = 1 means |μ̂(1)| = M and forces μ = Mδ_ζ. So m_K(M) = e^{2M}D(M,n)², 𝓜_K(M) = {Mδ_ζ: ζ ∈ 𝕋}, V = Λ(M,n) on 𝓜_K(M), Theorem 1(a) is the same as (F3), and there is equality in Corollary 3(i).
(b) *K = {2}.* With c_q = μ̂(q)/M and x = |c_1|² one has δ̂_μ(1) = −2Mc_1, |δ̂_μ(2)| = 2M|c_2−Mc_1²| ≤ 2M(1−x+|1−M|x), because |c_2−c_1²| ≤ 1−|c_1|² (the 3×3 Toeplitz matrix of the moments is positive semidefinite), and cost_μ({2})² = 1+|δ̂_μ(2)|²/(1+|δ̂_μ(1)|²) ≤ 1+4M²(1−x+|1−M|x)²/(1+4M²x). For x > 0 this is < 1+4M²: if M ≤ 2 the bracket is ≤ 1; if M > 2, (1+x(M−2))² ≤ 1+x(2M+M²) ≤ 1+2M²x. For x = 0 the cost² is 1+4M²|c_2|², and |c_2| = 1, c_1 = 0 mean that μ = (M/2)(δ_ζ+δ_{−ζ}). So for M > 0 the set 𝓜_{{2}}(M) consists exactly of these measures. *Hence the number N of atoms in Proposition 2 is attained for N = 2, and the lower bound 1+4M² is attained.* Here v = 1+2Mη z², |η| = 1, V = 1+2M, and all formulas can be checked by hand: m_K = e^{2M}(1+4M²), m_K′ = 2e^{2M}(1+2M)²; for ζ = 1: V²−|v|² = 8M sin²t, W_μ = M/sin²t, ∫(V²−|v|²)W_μdm = 8M² = 2·|2M|².
(c) *Size of the final bound.* It depends on N = max K, not on |K|; so it gives nothing for N134, in agreement with the statements file, which does not claim this.

## 8. Short proofs of (F1)–(F3) (not required; they make the reconstruction independent of the earlier target)

**(F1)** Let ν be a finite real measure, μ_ε = μ+εν, δ_ε = δ_μe^{−2εh_ν}, h_ν = Σ_{q≥1}ν̂(q)z^q. Let v_ε = T_{conj(δ_ε)}p_ε be the minimizer in the form (1.3) (by Section 1 it is defined and smooth in ε for all small real ε, whether μ_ε ≥ 0 or not), c(ε) = ‖v_ε‖². By (1.1) and (1.3) c = ⟨T_{conj(δ_ε)}p_ε,v_ε⟩ = Σ_qp̂_ε(q)conj((δ_εv_ε)^(q)) = p̂_ε(0). Differentiate v_ε at ε = 0 (a dot is the derivative): v̇ = −2T_{conj(h_ν)}v+T_{conj(δ_μ)}ṗ. The spectrum of ṗ lies in K_0, so ⟨T_{conj(δ_μ)}ṗ,v⟩ = d/dε p̂_ε(0) = ċ. Hence ċ = 2Re⟨v̇,v⟩ = −4Re⟨T_{conj(h_ν)}v,v⟩+2ċ, and by (1.2)
 ċ = 4Re⟨T_{conj(h_ν)}v,v⟩ = 4ReΣ_{j≥1}conj(ν̂(j))(|v|²)^(j) = 2(∫|v|²dν−ν(𝕋)‖v‖²). ∎
**(F2)** The maximum is attained, because 𝒫 is compact and g(M,·) is continuous. Let μ ∈ 𝓜_K(M), M > 0, |v(η)| = V, and suppose |v(ζ)| < V for some ζ ∈ supp μ. There are a closed arc B with centre ζ and s > 0 with |v|² ≤ V²−s on B; μ(B) > 0. Let ν = μ(B)δ_η−1_Bμ. Then μ+εν ≥ 0 has mass M for 0 ≤ ε ≤ 1, and by (F1) the right derivative of log cost_{μ+εν}(K)² at 0 is 2∫|v|²dν/‖v‖² ≥ 2sμ(B)/‖v‖² > 0, a contradiction. ∎
**(F3)** ∂_Mexp(2Mz/(1−z)) = 2(z+z²+…)exp(2Mz/(1−z)), so E_i′ = 2Σ_{q<i}E_q, and d′ = 2Σ_{i≤n}E_iE_i′ = 4Σ_{q<i≤n}E_qE_i = 2(Λ²−d); d(0) = 1. ∎

## 9. Numerical checks (not used)

`code_blind_A/check_maximizers.py`, output in `check_maximizers.txt`; double precision.
*Proposition 4:* 200 random cases (1–5 atoms, K ⊂ {1,…,8}, |K| ≤ 4), largest relative error 10^{−14}.
*Theorem 1, Proposition 2, Corollary 5:* for K = {2}, {2,3}, {1,3}, {3,4}, {2,5} and M = 0.5, 1.5, 3 the cost was maximized over sums of N+1 atoms (random starts; so these are candidates for maximizers, not certified ones). In all 15 cases: central differences of log m_K agree with 2U to 5 digits; |v| = V at all atoms; at most N atoms (1, 2 or 3 in these examples, although N+1 were allowed); cost² ≥ 1+4M²; the integral in (i) agrees with Σq|v̂(q)|²; both bounds for U, (6.2) and the final bound hold. (In the first run a plain grid sum for the integral in (i) was wrong by up to 15 %, because an atom was very close to a node of the grid; with a quadrature that is symmetric about each atom the two sides agree to all printed digits.)
*The one-sided derivatives seem to differ for some M [numerical, `check_kink.py`]:* for K = {2,5} the best measure found has three atoms and V ≈ 2.108 at M = 0.627, but two atoms of equal mass at the angle ≈ 3.01 and V ≈ 2.242 at M = 0.628; the costs of these two branches cross in between. If these measures are the maximizers, then V_K^− < V_K^+ at the crossing. So one should not expect ordinary derivatives in Theorem 1(a).

## 10. Literature (searched only after the proofs were written, 11:52 PT)

arXiv abstracts ("singular inner" with "extremal" and "atoms", "Krzyż conjecture", "extremal measures" with "unit circle" and "point masses", "Danskin" with "Hardy space", and others) and one web search. No result came from a copy of this repository.
*Known principles:* the one-sided derivatives of a maximum of a family of functions (Danskin's theorem, the envelope theorem), used in Theorem 1(a); formula (6.1). *Known phenomenon:* maximizers of functionals of measures on the circle are finite sums of point masses: L. Brickman, *Extremal problems for certain classes of analytic functions*, Proc. Amer. Math. Soc. 35 (1972), 67–73 (functionals Re F(∫φdμ) with F analytic); for the coefficient problem of Krzyż, where exp of a Herglotz integral occurs as here, J. A. Hummel, S. Scheinberg, L. Zalcman, J. Analyse Math. 31 (1977), 169–190 (quoted from the next paper), and recently S. F. MacDonald, arXiv:2605.08411, and X. Xie, arXiv:2611.00397, Section 2 (at most n atoms for the n-th coefficient, by the same count of zeros of a nonnegative trigonometric polynomial, and also a variation of the total mass). The cost of the present problem is not of the form treated there.
*Not found:* the formulas of Theorem 1 for the cost, Proposition 4, the two bounds of Corollary 5 and the resulting bound exp(2M+4(2πNM)^{1/2}). They are new as far as this short search can tell.
