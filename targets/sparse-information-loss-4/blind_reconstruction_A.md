Curated by Paata Ivanisvili

# N028, fourth pass (m-linear sparse operators): blind reconstruction A (level 1)

Statements file: `blind_statements_A.md` (md5 3b9bfe836b7824b80e9a35f18c44354f), read 08:17 PT, 22 December 2026. Also known: the statements files of parts 2 and 3 and my own reconstruction of part 3. The hint file and all other files of the folder were not opened. No literature search was made before the proofs were on file. All times are Pacific time.

## Verdicts

| Statement | Verdict | Where | Method |
|---|---|---|---|
| 1 | **VALID** | Section 1 | random signs on f_2 and f_3; the diagonal terms have positive kernels |
| 2: [w]_* ≤ CN^p and the bound with (log)^{1/2} | **VALID** | Section 2 | random signs on f_2, square functions, levels of ⟨ν⟩⟨σ⟩^{p/p_1'} |
| 3 | **VALID** | Section 3 | weight w_0(x_2) from (E1); cancellation in x_1 |
| 4(a) | **VALID** | Section 5 | reduction to a linear operator, then as Statement 2; Buckley's theorem gives [w]^{1/(mp−1)} |
| 4(b) | **VALID** | Section 5 | explicit weights on L scales, ‖T_i‖ ≤ CL^m |
| 4(c) | **VALID** | Section 5 | two adjacent cubes |
| 5(a) | **VALID** | Section 4 | T1 = 0 or T^t1 = 0, (E2) |
| 5(b) | **VALID** | Section 4 | Statement 3 and gluing (E3) |
| 5(c) | **VALID** | Section 2 | the proof of Statement 2 |

No correction of the statements is needed.

**Used without proof** (besides (E1)–(E3)): the theorem of Grafakos and Torres on m-linear Calderón–Zygmund operators; Buckley's theorem ‖M‖_{L^P(w)} ≤ C[w]_{A_P}^{1/(P−1)}; the testing theorem for positive dyadic operators; the Carleson embedding theorem; Khintchine's inequality and the equivalence of all moments of polynomials of degree 2 in random signs; the vector-valued inequality for dyadic maximal functions of a measure; Kolmogorov's inequality.

## 0. Conventions and two lemmas

Families 𝒮 may be assumed finite (monotone convergence), functions nonnegative where only absolute values matter. For a Λ-Carleson 𝒮 the sets E_R ⊂ R are disjoint with |E_R| ≥ |R|/Λ. e_1 is the first unit vector, z_1 the first coordinate of z. For R ∈ 𝒟 let R⁺ = R+2l(R)e_1 ∈ 𝒟. If 𝒮 is Λ-Carleson, the family {R⁺ : R ∈ 𝒮} is 3Λ-Carleson (if R⁺ ⊂ Q, then R lies in Q, Q−l(Q)e_1 or Q−2l(Q)e_1), so there are disjoint sets E(R⁺) ⊂ R⁺ with |E(R⁺)| ≥ c|R|. ⟨φ⟩^μ_R = μ(R)^{−1}∫_Rφdμ, and M^μ is the dyadic maximal function for a measure μ; it is bounded on L^r(μ), 1 < r ≤ ∞, and ‖(Σ_k(M^μψ_k)²)^{1/2}‖_{L^r(μ)} ≤ C_r‖(Σ_kψ_k²)^{1/2}‖_{L^r(μ)} for 1 < r < ∞, with constants that do not depend on μ. (Lerner's short proof of Buckley's theorem works for every μ and gives M^μ: L²(ωdμ) → L²(ωdμ) for all dyadic A_2(μ) weights ω; extrapolation gives the inequality for sequences.)

**Kernels.** R_1^{(i)} has the kernel (x−y_i)_1/|(x−y_1,…,x−y_m)|^{mn+1} and D^{(i,k)} the kernel (y_i−y_k)_1/|(x−y_1,…,x−y_m)|^{mn+1}. The first has a sign that depends only on (x,y_i), the second a sign that depends only on (y_i,y_k). If all points lie in CR and the difference in the numerator is ≥ cl(R) in absolute value, the kernel has absolute value ≥ c|R|^{−m}.

**Testing theorem** (Lacey–Sawyer–Uriarte-Tuero, Treil). Let 1 < s < ∞, λ_R ≥ 0, σ, w locally finite measures. Then Σ_Rλ_R⟨φ⟩^σ_R⟨g⟩^w_R ≤ C(𝔗+𝔗*)‖φ‖_{L^s(σ)}‖g‖_{L^{s'}(w)}, where 𝔗, 𝔗* are the best constants in ‖Σ_{R⊂Q}λ_Rw(R)^{−1}1_R‖_{L^s(w)} ≤ 𝔗σ(Q)^{1/s}, ‖Σ_{R⊂Q}λ_Rσ(R)^{−1}1_R‖_{L^{s'}(σ)} ≤ 𝔗*w(Q)^{1/s'}, Q ∈ 𝒟.

**Lemma 1 (levels).** Let μ be a measure, 1 < r < ∞, let 𝒮 = 𝒮_1∪…∪𝒮_K, c_R, h_R ≥ 0, and suppose that for every k and every R ∈ 𝒮_k
 (0.1) Σ_{R'∈𝒮_k,R'⊂R}c_{R'}μ(R') ≤ h_Rμ(R).
Then ‖Σ_{R∈𝒮}c_R1_R‖_{L^r(μ)} ≤ C_rK^{1/2}‖(Σ_{R∈𝒮}h_R²1_R)^{1/2}‖_{L^r(μ)}.
*Proof.* Let F_k = Σ_{𝒮_k}c_R1_R and H_k = sup_{𝒮_k}h_R1_R. By the Cauchy–Schwarz inequality ΣF_k ≤ K^{1/2}(ΣF_k²)^{1/2}. Fix k. Starting with the maximal cubes of 𝒮_k, let the children of R be the maximal R' ∈ 𝒮_k, R' ⊊ R, with Σ_{R''∈𝒮_k,R'⊂R''⊂R}c_{R''} > 4h_R; by (0.1) and Chebyshev's inequality their union has measure ≤ ¼μ(R). Let 𝒢_k be the family obtained in this way. As c_{R'} ≤ h_{R'}, F_k ≤ 4Σ_{R∈𝒢_k}h_R1_R, and there are disjoint E^μ_R ⊂ R, R ∈ 𝒢_k, with μ(E^μ_R) ≥ ¾μ(R). For ψ_k ≥ 0, Σ_k∫F_kψ_kdμ ≤ 4Σ_kΣ_{𝒢_k}h_R⟨ψ_k⟩^μ_Rμ(R) ≤ C∫Σ_kH_kM^μψ_kdμ ≤ C‖(ΣH_k²)^{1/2}‖_{L^r(μ)}‖(Σ(M^μψ_k)²)^{1/2}‖_{L^{r'}(μ)}. By the vector-valued maximal inequality and duality ‖(ΣF_k²)^{1/2}‖_{L^r(μ)} ≤ C‖(ΣH_k²)^{1/2}‖_{L^r(μ)}, and ΣH_k² ≤ Σ_Rh_R²1_R. ∎

**Lemma 2 (domination in one level).** Let 𝒮' be Λ-Carleson, ϖ > 0, and a ≤ ⟨w⟩_R⟨σ⟩_R^ϖ < 2a for all R ∈ 𝒮'. Let α ≥ 1, 0 ≤ θ < 1, t_R ≥ 0, t̂ = Σ_{𝒮'}t_R1_{E_R}. Suppose that
 (0.2) there is u with 0 ≤ u ≤ 1, uϖ ≤ α and u(1+ϖ) > α+θ.
Then there is ϱ < 1/θ (ϱ < ∞ for θ = 0) with Σ_{R'⊂R}t_{R'}⟨σ⟩_{R'}^α⟨w⟩_{R'}|R'| ≤ C⟨t̂^ϱ⟩_R^{1/ϱ}⟨σ⟩_R^α⟨w⟩_R|R| for all R ∈ 𝒮'. If all t_R = 1 and (0.2) holds with θ = 0, this is Σ_{R'⊂R}⟨σ⟩_{R'}^α⟨w⟩_{R'}|R'| ≤ C⟨σ⟩_R^α⟨w⟩_R|R|.
*Proof.* ⟨σ⟩^α⟨w⟩ ≤ (2a)^u⟨w⟩^{1−u}⟨σ⟩^{α−uϖ}. So the sum is at most Ca^u∫_Rt̂·M(w1_R)^{1−u}M(σ1_R)^{α−uϖ}dx. The exponents are ≥ 0 and have a sum < 1−θ. By Hölder's inequality with an exponent ϱ < 1/θ for t̂ and by Kolmogorov's inequality for the other two factors this is ≤ Ca^u|R|⟨t̂^ϱ⟩_R^{1/ϱ}⟨w⟩_R^{1−u}⟨σ⟩_R^{α−uϖ} ≤ C|R|⟨t̂^ϱ⟩_R^{1/ϱ}⟨w⟩_R⟨σ⟩_R^α. ∎

## 1. Statement 1

Let E_R ⊂ R, R ∈ 𝒮, be disjoint, |E_R| ≥ |R|/Λ. Let E_R^−, E_R^+ be the parts of E_R of measure |E_R|/3 with the smallest and with the largest first coordinate. The middle part has measure |E_R|/3, so y_1−y'_1 ≥ l(R)/(3Λ) for y ∈ E_R^+, y' ∈ E_R^−. Put α_R = ⟨f_2⟩_R1_{E_R^+}, β_R = ⟨f_3⟩_R1_{E_R^−}. For signs ε = (ε_R) let F_2^ε = Σε_Rα_R, F_3^ε = Σε_Rβ_R. Since |F_2^ε| ≤ Mf_2, |F_3^ε| ≤ Mf_3 and p_2, p_3 > 1, ‖F_2^ε‖_{p_2} ≤ C‖f_2‖_{p_2}, ‖F_3^ε‖_{p_3} ≤ C‖f_3‖_{p_3}. For independent random signs and g_ε = D^{(2,3)}(φσ,F_2^ε,F_3^ε,f_4,…,f_m), φ, f_i ≥ 0,
 E g_ε = Σ_RD^{(2,3)}(φσ,α_R,β_R,f_4,…,f_m).
The kernel (y_2−y_3)_1|…|^{−mn−1} is positive on the support of α_R⊗β_R and ≥ c|R|^{−m} if all points are in R. So every term is ≥ 0, and on R it is ≥ c⟨φσ⟩_R⟨f_2⟩_R…⟨f_m⟩_R. Hence A_{𝒮,m}(φσ,f_2,…,f_m) ≤ C E g_ε pointwise. For fixed x, g_ε(x) is a polynomial of degree ≤ 2 in the signs, so E|g_ε(x)| ≤ C_p(E|g_ε(x)|^p)^{1/p} for every p > 0 (hypercontractivity). Therefore
 ∫A_{𝒮,m}(…)^pw ≤ C∫E|g_ε|^pw = C E‖g_ε‖^p_{L^p(w)} ≤ C(‖D^{(2,3)}‖_{σ→w}‖φ‖_{L^{p_1}(σ)}Π_{i≥2}‖f_i‖_{p_i})^p.
Only f_2 and f_3 were changed, so f_4,…,f_m may carry weights. ∎

## 2. Statement 2 and Statement 5(c)

Let σ, w, ν be as in Statement 2. If f_1 = φσ, then ‖f_1‖_{L^{p_1}(w)} = ‖φ‖_{L^{p_1}(σ)}, so we are in Setting I with the weights σ, ν. Let ϖ = p/p_1', a_R = ⟨ν⟩_R⟨σ⟩_R^ϖ, q = p_2' ∈ [1,∞), N = N(w). Note 1/p_1+1/p' = 1/q, and 1+ϖ = p(1+1/p_2).

**The bound for [w]_*.** On R the kernel of R_1^{(2)} for (σ1_R,1_{R⁺}) has one sign, so |R_1^{(2)}(σ1_R,1_{R⁺})| ≥ c⟨σ⟩_R on R, and ⟨σ⟩_Rν(R)^{1/p} ≤ CNσ(R)^{1/p_1}|R|^{1/p_2}, that is ⟨ν⟩_R^{1/p}⟨σ⟩_R^{1/p_1'} ≤ CN. So [w]_* ≤ CN^p. Also a_R ≥ 1: ν^{1/p}σ^{1/p_1'} = 1, and with θ_0 = 1/p+1/p_1' = 1+1/p_2, Hölder's inequality gives 1 = ⟨(ν^{1/p}σ^{1/p_1'})^{1/θ_0}⟩_R^{θ_0} ≤ ⟨ν⟩_R^{1/p}⟨σ⟩_R^{1/p_1'}.

**Square functions.** Let Q ∈ 𝒟, τ_R ≥ 0 for R ∈ 𝒮, R ⊂ Q, and ‖τ‖ = (Στ_R^{p_2}|R|)^{1/p_2} (sup τ_R if p_2 = ∞). Then
 (2.1) ‖(Σ_{R⊂Q}(τ_R⟨σ⟩_R)²1_R)^{1/2}‖_{L^p(ν)} ≤ CN‖τ‖σ(Q)^{1/p_1}, (2.2) ‖(Σ_{R⊂Q}(τ_R⟨ν⟩_R)²1_R)^{1/2}‖_{L^{p_1'}(σ)} ≤ CN‖τ‖ν(Q)^{1/p'}.
*Proof.* Let F^ε = Σε_Rτ_R1_{E(R⁺)}; ‖F^ε‖_{p_2} ≤ ‖τ‖. For x ∈ R the kernel of R_1^{(2)} has one sign for y_2 ∈ R⁺ and all y_1, so |R_1^{(2)}(σ1_Q,1_{E(R⁺)})| ≥ c⟨σ⟩_R on R. Khintchine's inequality for R_1^{(2)}(σ1_Q,F^ε) in L^p(ν) gives (2.1). For (2.2) use D^{(1,2)} = R_1^{(2)}−R_1^{(1)}, of norm ≤ 2N, and its adjoint in the first variable, which maps (gν,F) ∈ L^{p'}(ν)×L^{p_2} to L^{p_1'}(σ). Its kernel (y_1−y_2)_1|…|^{−2n−1} has one sign for y_1 ∈ R, y_2 ∈ R⁺ and all x, so the adjoint applied to (ν1_Q,1_{E(R⁺)}) has absolute value ≥ c⟨ν⟩_R on R. ∎ (This is where both operators are needed.)

**Linear sums.** Let 𝒮_k = {R ∈ 𝒮 : 2^k ≤ a_R < 2^{k+1}}. Only K ≤ 1+log_2[w]_* values k ≥ 0 occur. For t_R ≥ 0
 (2.3) ‖Σ_{R⊂Q}t_R⟨σ⟩_R1_R‖_{L^p(ν)} ≤ CK^{1/2}N‖t‖σ(Q)^{1/p_1}, (2.4) ‖Σ_{R⊂Q}t_R⟨ν⟩_R1_R‖_{L^{p_1'}(σ)} ≤ CK^{1/2}N‖t‖ν(Q)^{1/p'}.
*Proof.* Lemma 2 with ν in place of w, α = 1, θ = 1/p_2: (0.2) asks for u ≤ 1, u ≤ p_1'/p, u > 1/p, which is possible because p > 1 and p_1' > 1. So for R ∈ 𝒮_k, Σ_{R'∈𝒮_k,R'⊂R}t_{R'}⟨σ⟩_{R'}⟨ν⟩_{R'}|R'| ≤ Cτ_R⟨σ⟩_R⟨ν⟩_R|R| with τ_R = ⟨t̂^ϱ⟩_R^{1/ϱ}, ϱ < p_2 (t̂ = Σ_{𝒮,R⊂Q}t_R1_{E_R}). This is (0.1) for μ = ν, c_R = t_R⟨σ⟩_R, h_R = Cτ_R⟨σ⟩_R, and also for μ = σ, c_R = t_R⟨ν⟩_R, h_R = Cτ_R⟨ν⟩_R. By Lemma 1 and (2.1), (2.2) the left sides are ≤ CK^{1/2}N‖τ‖(…), and ‖τ‖^{p_2} ≤ C∫M(t̂^ϱ)^{p_2/ϱ} ≤ C∫t̂^{p_2} ≤ C‖t‖^{p_2} since p_2/ϱ > 1 (for p_2 = ∞ trivially τ_R ≤ sup t). ∎

**Conclusion.** By the Carleson embedding theorem and Hölder's inequality
 ∫A_{𝒮,2}(φσ,f_2)gν = Σ⟨φσ⟩_R⟨f_2⟩_R⟨gν⟩_R|R| ≤ C‖f_2‖_{p_2}(Σ_R(⟨φσ⟩_R⟨gν⟩_R)^q|R|)^{1/q}.
With λ_R = (⟨σ⟩_R⟨ν⟩_R)^q|R| the last sum is Σλ_R(⟨φ⟩^σ_R⟨g⟩^ν_R)^q ≤ Σλ_R⟨φ^q⟩^σ_R⟨g^q⟩^ν_R. Let s = p_1/q, so s' = p'/q. By the testing theorem it is ≤ C(𝔗+𝔗*)‖φ‖^q_{L^{p_1}(σ)}‖g‖^q_{L^{p'}(ν)}. For 𝔗 let G ≥ 0, ‖G‖_{L^{s'}(ν)} = 1, and g_0 = (M^νG)^{1/q}; then ‖g_0‖_{L^{p'}(ν)} ≤ C and ⟨G⟩^ν_R ≤ (⟨g_0⟩^ν_R)^q, so
 ∫Σ_{R⊂Q}λ_Rν(R)^{−1}1_RGdν = Σ_{R⊂Q}λ_R⟨G⟩^ν_R ≤ Σ_{R⊂Q}(⟨σ⟩_R⟨g_0ν⟩_R)^q|R| = sup_{‖t‖≤1}(Σ_{R⊂Q}t_R⟨σ⟩_R⟨g_0ν⟩_R|R|)^q ≤ C(K^{1/2}Nσ(Q)^{1/p_1})^q
by (2.3). As σ(Q)^{q/p_1} = σ(Q)^{1/s}, 𝔗 ≤ C(K^{1/2}N)^q. In the same way (2.4) gives 𝔗* ≤ C(K^{1/2}N)^q. So ‖A_{𝒮,2}‖ ≤ CK^{1/2}N ≤ C(log(e+[w]_*))^{1/2}N. ∎

**Statement 5(c).** The relation between σ and w was used only for a_R ≥ 1. For arbitrary weights σ, w, p_1 = p = 2, p_2 = ∞, ν = w, a_R = ⟨σ⟩_R⟨w⟩_R, the proof above holds with K ≤ 2+log_2(A/a) levels. ∎

## 3. Statement 3

**Proposition 3.** Let n ≥ 2, let w ∈ A_2(ℝⁿ) be bounded and bounded away from 0 and not depend on x_1, σ = 1/w, 𝓜 = ‖M‖_{L²(w)}+‖M‖_{L²(σ)}, K = 2+log_2[w]_{A_2}. Then ‖R_1^{(i)}‖_{L²(w)×L^∞→L²(w)} ≤ CK^{1/2}𝓜 for i = 1, 2 (m = 2).

*Proof.* We estimate ∫R_1^{(i)}(f,h)G with ‖h‖_∞ ≤ 1, f = φσ, G = gw, φ and g bounded with bounded support; ‖f‖_{L²(w)} = ‖φ‖_{L²(σ)}.

*Step 1 (scales).* Let χ ∈ C_c^∞((½,1)), χ ≥ 0. For a suitable constant and with V = (x−y,x−z), (x−y)_1|V|^{−2n−1} = ∫_0^∞t^{−2n}ψ_1(V/t)dt/t with ψ_1(u,v) = cu_1χ(|(u,v)|), and (x−z)_1|V|^{−2n−1} is given in the same way by ψ_2(u,v) = cv_1χ(|(u,v)|). As ψ_1 is odd in u_1 and ψ_2 is odd in v_1, ψ_1 = ∂_{u_1}Ψ_1, ψ_2 = ∂_{v_1}Ψ_2 with Ψ_i ∈ C_c^∞(ℝ^{2n}). Let Λ_t(f,h,G) = ∫∫∫t^{−2n}ψ_i((x−y)/t,(x−z)/t)f(y)h(z)G(x)dxdydz. We have to bound ∫_ε^{1/ε}Λ_tdt/t uniformly in ε (the kernels are odd, so these integrals converge to the forms of R_1^{(1)}, R_1^{(2)}).

*Step 2 (two cancellations).* For q ∈ C_c^∞(ℝ) and i ∈ ℤ let S_i^q be the convolution in the variable x_1 with 2^{−i}q(·/2^i). Since w does not depend on x_1, S_i^q(wg) = wS_i^qg, S_i^q(σφ) = σS_i^qφ. Take an even p ∈ C_c^∞(ℝ) with ∫p = 1, ∫r²p(r)dr = 0, and P_i = S_i^p. The moments of order 0,…,3 of p−½p(·/2) vanish, so P_i−P_{i+1} = (2^i∂_1)⁴S_i^e with e ∈ C_c^∞(ℝ). As P_if → f for i → −∞ and P_if → 0 uniformly for i → ∞,
 Λ_t(f,h,G) = Σ_{i∈ℤ}[Λ_t(P_if,P_ih,P_iG)−Λ_t(P_{i+1}f,P_{i+1}h,P_{i+1}G)],
and the i-th term is the sum of three terms in each of which one function carries (2^i∂_1)⁴S_i^e and the others carry P_i or P_{i+1}. Λ_t is invariant under common translations, so Λ_t(∂_1f,h,G)+Λ_t(f,∂_1h,G)+Λ_t(f,h,∂_1G) = 0. We use this to move one of the four derivatives to the other two functions. Hence Λ_t(f,h,G) is a sum over i of at most six terms ±Λ_t(X_if,Y_ih,Z_iG), where X_i, Y_i, Z_i belong to a finite set of operators S_i^q; one of them is (2^i∂_1)³S_i^e, a second one is 2^i∂_1P_i or 2^i∂_1P_{i+1}. So **at least two of the three functions q have integral 0**.

*Step 3 (decay in |i−log_2t|).* If 2^i ≤ t, take one derivative from (2^i∂_1)³S_i^e and integrate by parts; it falls on t^{−2n}ψ_i(·/t) and gives the factor 2^i/t. If 2^i > t, use ψ_1 = ∂_{u_1}Ψ_1 (ψ_2 = ∂_{v_1}Ψ_2) and integrate by parts; the derivative t∂_1 falls on X_if (on Y_ih) and gives the factor t/2^i, since 2^i∂_1S_i^q = S_i^{q'}. In both cases two of the functions still have cancellation. So
 |Λ_t(X_if,Y_ih,Z_iG)| ≤ C min(2^i/t,t/2^i)·∫∫∫_{|x−y|,|x−z|≤Ct}t^{−2n}|X_if|(y)|Y_ih|(z)|Z_iG|(x)dxdydz
with operators of the same kind (new notation).

*Step 4.* If ∫q = 0, then Σ_i‖S_i^qg‖²_{L²(w)} ≤ C‖g‖²_{L²(w)} by Plancherel's formula in x_1, and the same holds for σ. Always |S_i^qg| ≤ CM_1g, M_1 the maximal function in x_1, which is bounded on L²(w) and L²(σ) with an absolute constant.
 *Type A: X_i and Z_i have cancellation.* As |Y_ih| ≤ C, the triple integral is ≤ C∫w|Z_ig|M(X_if) ≤ C𝓜‖Z_ig‖_{L²(w)}‖X_if‖_{L²(w)}. With the decay in |i−log_2t| the sum over i and the integral over t are ≤ C𝓜‖f‖_{L²(w)}‖g‖_{L²(w)}.
 *Type B: X_i and Y_i have cancellation.* Fix d ∈ ℤ and consider t ∈ [2^τ,2^{τ+1}), i = τ+d. Every ball of radius C2^τ lies in a cube of side 2^{τ+τ_0} of one of C_n lattices 𝒟^ι. So the triple integral is ≤ C Σ_ιΣ_R|R|⟨σ|X_iφ|⟩_R⟨|Y_ih|⟩_R⟨w|Z_ig|⟩_R, R ∈ 𝒟^ι, l(R) = 2^{τ+τ_0}. Let β_R = ⟨|Y_ih|²⟩_R (i = log_2l(R)−τ_0+d) and g* = CM_1g, so |Z_ig| ≤ g*. Then
 (3.1) Σ_{R⊂Q}β_R|R| ≤ C(1+|d|)|Q|:
the scales with 2^i ≤ l(Q) only see h on CQ and give ≤ C∫_{CQ}|h|² by orthogonality; there are at most |d|+C other scales, each of which gives ≤ C|Q|. For fixed ι and d, by the Cauchy–Schwarz inequality, first in R and then over all cubes,
 Σ_R|R|⟨σ|X_iφ|⟩_R⟨wg*⟩_Rβ_R^{1/2} ≤ Σ_R(∫_R|X_iφ|²σ)^{1/2}(β_Rσ(R)⟨wg*⟩_R²)^{1/2} ≤ C‖φ‖_{L²(σ)}(Σ_Rβ_Rσ(R)⟨wg*⟩_R²)^{1/2}.
Let a_R = ⟨w⟩_R⟨σ⟩_R ∈ [1,[w]_{A_2}]. *Claim:* for every k ≥ 0, Σ_{R⊂Q,2^k≤a_R<2^{k+1}}β_R⟨w⟩_R²σ(R) ≤ C(1+|d|)𝓜²w(Q). By the Carleson embedding theorem for the measure w the claim gives Σβ_Rσ(R)⟨wg*⟩_R² ≤ C(1+|d|)𝓜²‖g*‖²_{L²(w)} for the cubes of each level k, and there are at most K levels. So type B contributes ≤ CΣ_d2^{−|d|}(1+|d|)^{1/2}K^{1/2}𝓜‖φ‖_{L²(σ)}‖g‖_{L²(w)}.
 *Proof of the claim* (finitely many cubes). Let 𝒫 be the family of principal cubes: start with the maximal cubes of level k in Q; the children of R are the maximal cubes R' ⊂ R of level k with ⟨w⟩_{R'} > 2⟨w⟩_R. If R is the smallest principal cube that contains R'', then ⟨w⟩_{R''} ≤ 2⟨w⟩_R, and β_{R''}⟨w⟩_{R''}²σ(R'') = β_{R''}a_{R''}⟨w⟩_{R''}|R''| ≤ C2^k⟨w⟩_Rβ_{R''}|R''|. By (3.1) the sum over these R'' is ≤ C(1+|d|)2^k⟨w⟩_R|R| ≤ C(1+|d|)⟨w⟩_R²σ(R). Since ⟨w⟩_R at least doubles from one principal cube to the next, Σ_{R∈𝒫}⟨w⟩_R²1_R ≤ CM(w1_Q)², and ∫M(w1_Q)²σ ≤ 𝓜²w(Q).
 *Type C: Y_i and Z_i have cancellation.* This is type B with (φ,σ) and (g,w) exchanged. ∎

**Statement 3.** Let N ≥ 3 and let w_0, 𝒮_N be as in (E1). Let w(x) = w_0(x_2) on ℝⁿ. Then [w]_{A_2(ℝⁿ)} = [w_0]_{A_2(ℝ)} ≈ 4^N, and w is bounded and bounded away from 0. As M is dominated by the composition of the one-dimensional maximal functions in x_1,…,x_n and w depends on x_2 only, 𝓜 ≤ C2^N. By Proposition 3, max_i‖R_1^{(i)}‖ ≤ CN^{1/2}2^N. Let 𝒮 be the family of all cubes I_1×…×I_n with I_2 ∈ 𝒮_N and dyadic I_j ⊂ [0,1), |I_j| = |I_2|. With E_{I_1×…×I_n} = {x ∈ I_1×…×I_n : x_2 ∈ E_{I_2}} it is 3/8-sparse, so 8/3-Carleson. For f = w^{−1}1_{[0,1)ⁿ}, A_𝒮f(x) = A_{𝒮_N}(w_0^{−1}1_{[0,1)})(x_2) on [0,1)ⁿ, so ‖A_𝒮‖_{L²(w)} ≥ cN2^N ≥ cN^{1/2}max_i‖R_1^{(i)}‖, and N ≥ c log[w]_{A_2}. ∎

## 4. Statement 5(a), 5(b)

**(a)** Taking f_2 = … = f_m = 1_{B(0,ρ)}, ρ → ∞, we see that ‖A_{𝒮,m}‖_{σ→w} is the norm of f ↦ A_𝒮(fσ), which is ∞ by (E2). The form Σ_R⟨φσ⟩_R⟨gw⟩_R|R| is symmetric, so ‖A_{𝒮,m}‖_{w→σ} = ∞ too. Let h_2,…,h_m have bounded support, ‖h_i‖_∞ ≤ 1, and T = R_j^{(1)}(·,h_2,…,h_m). By the theorem of Grafakos and Torres (L²×L^∞×…×L^∞ → L²) and by integration of the kernel and its gradient in y_2,…,y_m, T is a linear Calderón–Zygmund operator with constants independent of the h_i, and its kernel is ≤ C|x−y_1|^{−n}. For fixed y_2,…,y_m the kernel of R_j^{(1)} is odd in y_1−x, so the truncated integrals for R_j^{(1)}(1_{B(x,ρ)},h_2,…,h_m)(x) vanish for all x and ρ. If B(x,ρ) is replaced by B(0,ρ), they change by O(|x|/ρ). So T1 = 0, and (E2) gives ‖R_j^{(1)}‖_{σ→w} < ∞.
Now let T = Σ_iR_j^{(i)}(·,h_2,…,h_m). We have ‖T(·w)‖_{L²(w)→L²(σ)} = ‖T^t(·σ)‖_{L²(σ)→L²(w)}, so by (E2) it suffices that T^t1 = 0 modulo constants. For m = 1, T^t = −R_j. Let m ≥ 2. We have to show ∫Tb dx = 0 for b ∈ C_c^∞ with ∫b = 0. Let V_ε = (Σ_i|x−y_i|²+ε²)^{1/2}. Then Σ_i(x−y_i)_jV_ε^{−mn−1} = −(mn−1)^{−1}∂_{x_j}V_ε^{1−mn}. So the operator T_ε with the kernel Σ_i(x−y_i)_jV_ε^{−mn−1} satisfies T_εb = −(mn−1)^{−1}∂_jΦ_ε, Φ_ε(x) = ∫V_ε^{1−mn}b(y_1)h_2(y_2)…h_m(y_m)dy, and Φ_ε = O(|x|^{1−mn}), ∇Φ_ε = O(|x|^{−mn}) at infinity, uniformly in ε. As mn > n, ∫T_εb = 0 (the boundary term over |x| = ρ is O(ρ^{n−mn})), and ε → 0 gives ∫Tb = 0. So ‖Σ_iR_j^{(i)}‖_{w→σ} < ∞. ∎

**(b)** For N ≥ 3 let w_N, 𝒮_N' be the weight and the family on [0,1)ⁿ from Section 3, σ_N = 1/w_N. For small c_0 > 0 and suitable λ_N, μ_N > 0 with λ_Nμ_N = c_0N^{−1}4^{−N}, the weights λ_Nσ_N1_{[0,1)ⁿ} and μ_Nw_N1_{[0,1)ⁿ} both have mass ≤ 1, because the product of the masses is λ_Nμ_N⟨σ_N⟩⟨w_N⟩ ≤ C c_0/N. With respect to this pair the norms of R_1^{(1)}, R_1^{(2)} are ≤ (λ_Nμ_N)^{1/2}CN^{1/2}2^N ≤ C, and the norm of A_{𝒮_N',2} is ≥ c(λ_Nμ_N)^{1/2}N2^N ≥ cN^{1/2}. Put the pair with N = k+2 on β_k = 16^ke_1+[0,1)ⁿ, call it σ^{(k)}, w^{(k)}, and let τ > 0 be the function of (E3), σ = Σσ^{(k)}+τ, w = Σw^{(k)}+τ. For ‖h‖_∞ ≤ 1 the linear operators R_1^{(i)}(·,h) satisfy the hypotheses of (E3) with one constant B, so ‖R_1^{(i)}‖_{σ→w} < ∞, i = 1, 2. Let 𝒮 be the union of the translated families. For a dyadic Q with l(Q) > 1, Σ_{R⊂Q}|R| ≤ Σ_{β_k⊂Q}(8/3)|β_k| ≤ (8/3)|Q|, so 𝒮 is 8/3-Carleson. For ψ on β_k put φ = ψσ^{(k)}/σ; then φσ = ψσ^{(k)} and ‖φ‖_{L²(σ)} ≤ ‖ψ‖_{L²(σ^{(k)})}, and w ≥ w^{(k)}. So ‖A_{𝒮,2}‖_{σ→w} ≥ sup_kc(k+2)^{1/2} = ∞. ∎

## 5. Statement 4

P = mp > 1, σ = w^{1−P'}, so L^P(w) and L^{P'}(σ) are dual with respect to ∫fg, ‖σ1_E‖^P_{L^P(w)} = σ(E), a_R = ⟨w⟩_R⟨σ⟩_R^{P−1} ∈ [1,[w]]. If f_j = φ_jσ, then ‖f_j‖_{L^P(w)} = ‖φ_j‖_{L^P(σ)}. N = N(w).

### (c)

Let R' be R⁺ or R−2l(R)e_1. For x ∈ R, y_1 ∈ R' the kernel of R_1^{(1)} has one sign; with all functions equal to σ1_{R'} we get ⟨σ⟩_{R'}^{P}w(R) ≤ CN^pσ(R'), so ⟨w⟩_R⟨σ⟩_{R'}^{P−1} ≤ CN^p, and by symmetry ⟨w⟩_{R⁺}⟨σ⟩_R^{P−1} ≤ CN^p. With σ1_{R⁺} in the second place and σ1_R in the other places, R_1^{(2)} gives (⟨σ⟩_R^{m−1}⟨σ⟩_{R⁺})^pw(R) ≤ CN^p(σ(R)^{m−1}σ(R⁺))^{1/m}, that is
 ⟨w⟩_R(⟨σ⟩_R^{m−1}⟨σ⟩_{R⁺})^{(P−1)/m} ≤ CN^p, or a_R(⟨σ⟩_{R⁺}/⟨σ⟩_R)^{(P−1)/m} ≤ CN^p.
As a_{R⁺} ≥ 1, ⟨σ⟩_{R⁺}^{P−1} ≥ ⟨w⟩_{R⁺}^{−1} ≥ cN^{−p}⟨σ⟩_R^{P−1}. So a_R ≤ CN^p·(CN^p)^{1/m} = CN^{p(m+1)/m}. ∎

### (a)

**Reduction to a linear operator.** ⟨φ_j⟩^σ_R ≤ inf_RM^σφ_j, so with Φ = Π_jM^σφ_j, Π_j⟨f_j⟩_R ≤ ⟨σ⟩_R^m⟨Φ⟩^σ_R and ‖Φ‖_{L^p(σ)} ≤ CΠ‖φ_j‖_{L^P(σ)}. So ‖A_{𝒮,m}‖ ≤ C‖Φ ↦ Σ_R⟨σ⟩_R^m⟨Φ⟩^σ_R1_R‖_{L^p(σ)→L^p(w)}. By the testing theorem with λ_R = ⟨σ⟩_R^mw(R), s = p, it suffices that for Q ∈ 𝒟, with 𝒩 = [w]^{1/(P−1)}N and K = 1+log_2[w],
 (5.1) ‖Σ_{R⊂Q}⟨σ⟩_R^m1_R‖_{L^p(w)} ≤ CK^{1/2}𝒩σ(Q)^{1/p}, (5.2) ‖Σ_{R⊂Q}⟨σ⟩_R^{m−1}⟨w⟩_R1_R‖_{L^{p'}(σ)} ≤ CK^{1/2}𝒩w(Q)^{1/p'}.

**Levels.** Let 𝒮_k = {R : 2^k ≤ a_R < 2^{k+1}}, at most K values of k. Lemma 2 with ϖ = P−1, α = m, θ = 0, t_R = 1: (0.2) asks for u ≤ 1, u ≤ m/(P−1), u > m/P = 1/p, which is possible. So Σ_{R'∈𝒮_k,R'⊂R}⟨σ⟩_{R'}^m⟨w⟩_{R'}|R'| ≤ C⟨σ⟩_R^m⟨w⟩_R|R| for R ∈ 𝒮_k. This is (0.1) for μ = w, c_R = ⟨σ⟩_R^m, h_R = Cc_R, and for μ = σ, c_R = ⟨σ⟩_R^{m−1}⟨w⟩_R, h_R = Cc_R. By Lemma 1 it suffices to prove
 (5.3) ‖(Σ_{R⊂Q}⟨σ⟩_R^{2m}1_R)^{1/2}‖_{L^p(w)} ≤ C𝒩σ(Q)^{1/p}, (5.4) ‖V‖_{L^{p'}(σ)} ≤ C𝒩w(Q)^{1/p'}, V = (Σ_{R⊂Q}c_R²1_R)^{1/2}, c_R = ⟨σ⟩_R^{m−1}⟨w⟩_R.

**Proof of (5.3).** Let F^ε = Σ_{R⊂Q}ε_R⟨σ⟩_R1_{E(R⁺)}. As ⟨σ⟩_R ≤ CM(σ1_Q) on R⁺, Buckley's theorem gives ‖F^ε‖_{L^P(w)} ≤ C‖M(σ1_Q)‖_{L^P(w)} ≤ C[w]^{1/(P−1)}σ(Q)^{1/P}. Apply R_1^{(2)} to (σ1_Q,F^ε,σ1_Q,…,σ1_Q). For x ∈ R the kernel has one sign if y_2 ∈ R⁺, so |R_1^{(2)}(σ1_Q,⟨σ⟩_R1_{E(R⁺)},σ1_Q,…)| ≥ c⟨σ⟩_R^m on R. Khintchine's inequality gives the bound CNσ(Q)^{(m−1)/P}[w]^{1/(P−1)}σ(Q)^{1/P} = C𝒩σ(Q)^{1/p}.

**Proof of (5.4).** For 0 ≤ ψ ∈ L^P(σ) let ψ_R = ⟨ψ⟩^σ_R. *Claim:*
 (5.5) ‖(Σ_{R⊂Q}(c_Rψ_R^{m−1})²1_R)^{1/2}‖_{L^{P'}(σ)} ≤ C𝒩w(Q)^{1/p'}‖ψ‖_{L^P(σ)}^{m−1}.
The adjoint of D^{(1,2)} in the first variable maps (gw,f_2,…,f_m) ∈ L^{p'}(w)×L^P(w)^{m−1}, gw ↦ L^{P'}(σ), with norm ≤ 2N (that is ‖D^{*1}(gw,f_2,…)‖_{L^{P'}(σ)} ≤ 2N‖g‖_{L^{p'}(w)}Π‖f_j‖_{L^P(w)}). Take g = 1_Q, f_2 = Σε_R⟨ψσ⟩_R1_{E(R⁺)} (R ⊂ Q) and f_3 = … = f_m = ψσ1_Q. As above, ‖f_2‖_{L^P(w)} ≤ C‖M(ψσ)‖_{L^P(w)} ≤ C[w]^{1/(P−1)}‖ψ‖_{L^P(σ)}. The kernel (y_1−y_2)_1|…|^{−mn−1} has one sign for y_1 ∈ R, y_2 ∈ R⁺ and all x, y_3,…; so the term with the index R has on R absolute value ≥ c⟨w⟩_R⟨ψσ⟩_R^{m−1} = cc_Rψ_R^{m−1}. Khintchine's inequality gives (5.5).
Now 1/P' = 1/p'+(m−1)/P. Let e = p'/P, so that 1+e(m−1) = p'/P', and ψ = V^e1_Q. Put V_R = (Σ_{R⊂R'⊂Q}c_{R'}²)^{1/2}; then V ≥ V_R on R, so ψ_R ≥ V_R^e. For x ∈ Q let R_1 ⊃ R_2 ⊃ … be the cubes of 𝒮 in Q that contain x and S_i = V_{R_i}². Then Σ_ic_{R_i}²ψ_{R_i}^{2(m−1)} ≥ Σ_i(S_i−S_{i−1})S_i^{e(m−1)} ≥ Σ_i∫_{S_{i−1}}^{S_i}s^{e(m−1)}ds ≥ c(sup_iS_i)^{1+e(m−1)} = cV(x)^{2(1+e(m−1))}. So the left side of (5.5) is ≥ c‖V^{p'/P'}‖_{L^{P'}(σ)} = c‖V‖_{p'}^{p'/P'}, while ‖ψ‖_{L^P(σ)}^{m−1} = ‖V‖_{p'}^{p'(m−1)/P}, because eP = p'. As p'/P'−p'(m−1)/P = 1 and ‖V‖_{p'} < ∞ (finite family), (5.4) follows. ∎

So ‖A_{𝒮,m}‖ ≤ CK^{1/2}[w]^{1/(P−1)}N, which is (a). ∎

### (b)

By homogeneity let |u| = 1. Let L be a large integer. We construct weights w with
 (5.6) max_i‖T_i‖ ≤ CL^m, [w] ≈ L^{(m+1)p−1}, ‖A_{𝒮,m}‖ ≥ cL^{m+1} for a 2-Carleson 𝒮.
Then ‖A_{𝒮,m}‖ ≥ c(L^m)^{1+1/m} and ‖A_{𝒮,m}‖ ≥ cL·L^m ≥ c[w]^{1/((m+1)p−1)}max_i‖T_i‖.

**The weight.** Let R_i be the standard dyadic cubes of side 2^{−i} that contain (1/3,…,1/3), and translate this point to 0; dist(0,∂R_i) ≥ 2^{−i}/3. For 0 ≤ i ≤ L let s_i = 2^{−i}/8, z_i = s_iu, B_i = B(z_i,s_i/8) ⊂ R_i, U_i = {¾s_i < |x| ≤ (3/2)s_i} ⊃ B_i, B_* = B(0,s_L/4); add {s_L/4 < |x| ≤ ¾s_L} to U_L; E_∞ = {|x| > (3/2)s_0}. Let i_0 be the least integer with 2^{i_0} ≥ L², L' = L−i_0, κ = L^{−2}. Put w = σ^{1−P} with
* σ = s_L^{−n} on B_*; σ = σ_0 := L^{−1}min(1,max(|x|,s_L))^{−n} outside B_* and the B_i, i ≤ L';
* σ = σ_0ϱ^{(n+p/2)/(P−1)} on B_i, i ≤ L', ϱ = max(8|x−z_i|/s_i,κ), so w = σ_0^{1−P}ϱ^{−n−p/2} there.
Let B_{i,μ} = {x ∈ B_i : 2^{−μ−1} < ϱ ≤ 2^{−μ}} (the last one contains {ϱ = κ}). Then
 (5.7) σ(B_*) ≈ 1, σ(U_i) ≤ CL^{−1}, w(B_*) ≈ s_L^{nP}, w(U_i∖B_i) ≤ CL^{P−1}s_i^{nP}, w(B_{i,μ}) ≈ L^{P−1}s_i^{nP}2^{μp/2}, w(B_i) ≈ L^{P−1+p}s_i^{nP} (i ≤ L').

**A_𝒮 and [w].** 𝒮 = {R_i : 0 ≤ i ≤ L'} is 2-Carleson. For f_1 = … = f_m = σ1_{B_*}, of norm ≈ 1, A_{𝒮,m}(f) ≥ cs_i^{−mn} on B_i, so ‖A_{𝒮,m}‖^p ≥ cΣ_{i≤L'}s_i^{−nP}w(B_i) ≥ cL·L^{P−1+p} = cL^{(m+1)p}.
*The characteristic.* Let l be the side of Q, D = dist(0,Q), a_Q = ⟨w⟩_Q⟨σ⟩_Q^{P−1}. If σ varies on Q by at most a factor A, then a_Q ≤ A^{P−1}.
 (i) l ≥ c max(D,s_L), l ≤ 1. Then Q ⊂ B(0,Cl), σ(Q) ≤ C, and w(Q) ≤ CL^{P−1+p}l^{nP} by (5.7). So a_Q ≤ CL^{P−1+p}. For Q = R_i, i ≤ L', also a_Q ≥ cL^{P−1+p}.
 (ii) l ≥ cD, l > 1. Then σ(Q) ≤ C(1+L^{−1}lⁿ), w(Q) ≤ C(L^{P−1+p}+L^{P−1}lⁿ), so a_Q ≤ CL^{P−1+p}.
 (iii) D ≤ s_L, l < cs_L. Then σ is between cL^{−1}s_L^{−n} and Cs_L^{−n} on Q, so a_Q ≤ CL^{P−1}.
 (iv) D > s_L, l < cD. On Q σ_0 is constant up to a factor C, and Q meets at most one B_i, i ≤ L'. If it meets none or if l < c(|x−z_i|+κs_i) for all x ∈ Q, then a_Q ≤ C. Otherwise l ≈ 2^{−μ}s_i with 2^{−μ} ≥ cκ and Q ⊂ B(z_i,C2^{−μ}s_i), so ⟨w⟩_Q ≤ Cσ_0^{1−P}κ^{−p/2}2^{μn}, ⟨σ⟩_Q ≤ Cσ_02^{−μ(n+p/2)/(P−1)} and a_Q ≤ Cκ^{−p/2}2^{−μp/2} ≤ CL^p.
So [w] ≈ L^{P−1+p} = L^{(m+1)p−1}.

**The norm of T = T_i.** Let K be its kernel, ‖f_j‖_{L^P(w)} = 1, F_j = |f_j|, e_{j,k} the norm of f_j on U_k, ē_k = Σ_je_{j,k}, ē_∞ the same for E_∞. By Hölder's inequality and (5.7)
 (5.8) ∫_{U_k}F_j ≤ CL^{−1/P'}e_{j,k}, ∫_{B_*}F_j ≤ C, so ∫_{|y|≤(3/2)s_0}F_j ≤ C(1+L^{−1/P'}Σ_ke_{j,k}) ≤ C.
Let d(x) = |x−z_i|+κs_i on B_i (i ≤ L'), d(x) = max(|x|,s_L) elsewhere. *Local part:* the part of the integral over {|x−y_j| < c_0d(x) for all j}. The function d is comparable to the Lipschitz function min{max(|x|,s_L),min_{i≤L'}8(|x−z_i|+κs_i)}. So for small c_0 we can cover ℝⁿ by balls D of radius ≈ c_0d with bounded overlap of the 4D. On D the local part is at most |T(f_11_{4D},…,f_m1_{4D})|+CΠ⟨F_j⟩_{4D}. T is bounded L^P×…×L^P → L^p without weights, and w varies on 4D by at most a factor CL^{P−1} (by a factor C if 4D does not meet ∂B_*); since m/P = 1/p, the norm on D is ≤ CL^{(P−1)/p}Π_j‖f_j1_{4D}‖_{L^P(w)}, and by Hölder's inequality the sum over D gives ≤ CL^{m−1/p}.
*Non-local part, large variables.* Here max_j|x−y_j| ≥ c_0d(x) and |K| ≤ C(max_j|x−y_j|)^{−mn}. If |x| ≤ (3/2)s_0, x ∈ U_i or x ∈ B_*, and the largest |y_j| lies in U_k with s_k ≥ Cs_i, then |K| ≤ Cs_k^{−mn}, and by (5.8) this part is ≤ Cs_k^{−mn}L^{−1/P'}ē_k. If the largest |y_j| is in E_∞, the part is ≤ CL^{−1/P'}ē_∞ (the integrals ∫_{E_∞,|y_l|≤|y_j|}F_l ≤ CL^{−1/P'}|y_j|^{n/P'} of the other variables and the exponent mnP'−(m−1)n > n give convergence).

*Output on U_i∖B_i (and on U_i, i > L').* The non-local part is ≤ C(s_i^{−mn}+Σ_{k<i}s_k^{−mn}L^{−1/P'}ē_k+L^{−1/P'}). As mnp = nP, the p-th power, integrated with w(U_i∖B_i) ≤ CL^{P−1}s_i^{nP} and summed over i, is ≤ CΣ_{i≤L}L^{P−1} ≤ CL^P. On B_* it is ≤ Cs_L^{nP}s_L^{−nP} = C.

*Output on B_i, i ≤ L', x ∈ B_{i,μ}.* Let c_1 be small. One of the following three cases holds. (L is large, so i ≤ L' and |y_j| ≥ c_1s_i imply y_j ∉ B_*.)
 (1) *Some |y_j| ≥ c_1s_i, and some |x−y_j| ≥ s_i/16.* The part is ≤ CL^{−1/P'}Σ_{k≤i+C}s_{min(k,i)}^{−mn}ē_k+CL^{−1/P'}ē_∞. Its p-th power times w(B_i) ≈ L^{P−1+p}s_i^{nP}, summed over i, is ≤ CL^{P−1+p−p/P'}(Σ_kē_k^p+1) ≤ CL^{P−1+1/m}·L^{1−1/m} = CL^P, because p−p/P' = p/P = 1/m and Σ_{k≤L}ē_k^p ≤ (L+1)^{1−1/m}(Σē_k^P)^{1/m}.
 (2) *All |y_j| < c_1s_i.* K(z_i,…,z_i) = s_i^{−mn}K(u,…,u) = 0, so |K(x−y_1,…,x−y_m)| ≤ Cs_i^{−mn}(2^{−μ}+Σ_j|y_j|/s_i). The first term contributes ≤ CΣ_iΣ_μw(B_{i,μ})s_i^{−nP}2^{−μp} ≤ CΣ_iL^{P−1}Σ_μ2^{−μp/2} ≤ CL^P. For the second, ∫_{|y|<c_1s_i}F_j|y|s_i^{−1}dy ≤ CL^{−1/P'}Σ_{k>i}2^{−(k−i)}e_{j,k}+Cs_L/s_i. The first sum is treated as in (1). The last term gives ≤ CΣ_{i≤L'}L^{P−1+p}(s_L/s_i)^p ≤ CL^{P−1+p}2^{−i_0p} ≤ CL^P.
 (3) *All |x−y_j| < s_i/16.* Non-local means max_j|x−y_j| ≈ 2^{−μ'}s_i with some μ' ≤ μ+C. Then |K| ≤ C(2^{−μ'}s_i)^{−mn} and all y_j lie in B(z_i,C2^{−μ'}s_i), a set with σ-measure ≤ CL^{−1}2^{−μ'(n+(n+p/2)/(P−1))}. As m/P' = (P−1)/p, the product of the integrals of the F_j over this ball is ≤ CL^{−(P−1)/p}2^{−μ'(mn+1/2)}Π_jb_{j,i}, where b_{j,i} is the norm of f_j on B(z_i,s_i/4). Summing over μ' we see that this part is ≤ Cs_i^{−mn}L^{−(P−1)/p}Π_jb_{j,i}, and its p-th power times w(B_i), summed over i, is ≤ CL^pΣ_iΠ_jb_{j,i}^p ≤ CL^p ≤ CL^P by Hölder's inequality.

*Output on E_∞.* Here w ≈ L^{P−1}, and the non-local kernel is ≤ C(|x|+Σ|y_j|)^{−mn}. Let J be the set of the j with |y_j| ≤ (3/2)s_0, k_0 = |J|. By (5.8) the part is ≤ C|x|^{−k_0n}Π_{j∉J}∫_{E_∞}(|x|+|y|)^{−n}F_jdy. The operators ∫(|x|+|y|)^{−n}F dy are bounded on L^P(dx), the norm of f_j in L^P(E_∞,dx) is ≤ CL^{−(P−1)/P}, and |x|^{−k_0n} ∈ L^{P/k_0}(E_∞). So the norm in L^p(w) is ≤ CL^{(P−1)/p−(m−k_0)(P−1)/P} = CL^{k_0(P−1)/P} ≤ CL^m.

Together ‖T_i‖ ≤ CL^m, and (5.6) is proved. ∎

## 6. Special cases and checks

* *w = 1.* All norms and characteristics are ≈ 1, in agreement with 2, 4(a), 4(c).
* *Statement 1.* p ≤ 1 and p_2 = p_3 = ∞ are covered: hypercontractivity holds for all p > 0, and for p_2 = p_3 = ∞ the bounds for F_2^ε, F_3^ε are trivial. For m = 2 only f_2 is free of weights, and the proof breaks down: with signs on f_2 alone the term with the index R survives only in square functions. This is the loss (log)^{1/2} in 2, and by 3 and 5(b) it cannot be avoided.
* *Statement 2* for p_2 = ∞, p_1 = p = 2 is 5(c) with a = 1, A = [w]_{A_2}. For p_2 < ∞ the sequence t is needed; the condition u > 1/p in Lemma 2 is where p > 1 enters.
* *Statement 4 for m = 1* (not claimed here) gives the known exponents 1/(2p−1) and 2 of the linear case. The three parts of Statement 4 are consistent: in the example [w] ≈ L^{(m+1)p−1}, so (c) gives N(w) ≥ cL^{m−m/(p(m+1))}, slightly less than the bound CL^m; and 1/((m+1)p−1) < 1/(mp−1).
* *The hypothesis K_i(u,…,u) = 0* holds for all R_1^{(i)} if n ≥ 2 (u = e_2) and for all D^{(i,k)} if n ≥ 1. It is needed for the example: if K(u,…,u) ≠ 0, the input σ1_{B_*} in all places gives |T| ≥ cs_i^{−mn} near z_i and ‖T‖ ≥ cL^{m+1}.
* *Numerical model* (`code_blind_A/check_example.py`, output `check_example.txt`; no part of the proof): n = 1, m = 2, p = 2, cells for the weight of 4(b), the non-local part of the forms, norms from below by alternating maximization. For L = 10, 14, 20: [w]/L⁵ = 2.4, 2.6, 2.8; ‖D^{(1,2)}‖/L² = 2.01, 2.04, 2.04; for R_1^{(1)}, whose kernel does not vanish at (u,u), the norm divided by L³ is 0.47, 0.44, 0.42; the lower bound for ‖A_{𝒮,2}‖/L³ is 0.028, 0.040, 0.043. The range of L is small (larger L were started and stopped for lack of processor time), and the values are lower bounds of the discrete norms; they only show no conflict with (5.6).

## 7. Literature and disclosure

*Search* (four short web searches, 08:40–08:41 PT, after the complete first version had been saved at 08:32 PT). I found none of the Statements 1–5. What is known goes in the other direction or concerns other quantities:
* Multilinear Calderón–Zygmund operators are dominated by sparse operators: Damián, Lerner and Pérez (2015, norms), Damián, Hormozi and Li (arXiv 1512.02400, pointwise). Sharp upper bounds for sparse operators: Li, Moen and Sun (arXiv 1212.1054), exponent max(1,p_i'/p) for [w⃗]. In Setting II this is ‖A_{𝒮,m}‖ ≤ C[w]^{max(1,m/(mp−1))}, which agrees with the example in 4(b), since (m+1)/((m+1)p−1) < m/(mp−1).
* Lower bounds for non-degenerate multilinear operators are known for commutators (BMO norms; Li, arXiv 2006.09071). The necessity of the multiple weight condition for multilinear Riesz transforms is in Lerner, Ombrosi, Pérez, Torres and Trujillo-González (2009; quoted from memory); 4(c) is a quantitative form of it.
* Linear two-weight counterexamples: the maximal function is bounded in both directions and a sparse operator is not (Hoang and Moen, arXiv 1609.03889); sparse square functions are bounded in both directions and the Hilbert transform is not (Trans. AMS 375 (2022), no. 5, seen as an abstract). They do not bound sparse operators by singular integrals.
The random signs of Section 1 and the loss (log)^{1/2} did not appear in the papers found. This was a short search, not a complete survey.

*Disclosure.* Read: the statements file, the rules, the statements files of parts 2 and 3; I also know my own reconstruction of part 3. Not opened: the hint file, the constructor files and audits for this problem, the problem sheet, the papers of the project on this subject. No `git log`, `git show`, `git diff`, no search in the repository for keywords of the claims. No search result showed text of this repository. The statements were read at 08:17 PT; the proofs were found by about 08:28 PT and written down by 08:32 PT; later changes only completed justifications.
