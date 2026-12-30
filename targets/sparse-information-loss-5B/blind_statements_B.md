Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N028, different weights for the m functions)

Setting and claims only. The task: prove or refute each claim from the hypotheses given here.

## Setting

n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, 1/p = 1/p_1+…+1/p_m, p > 1, p′ = p/(p−1), p_i′ = p_i/(p_i−1). Cubes in ℝⁿ have sides parallel to the axes; ⟨f⟩_Q is the Lebesgue mean over the cube Q. A weight is a measurable function with values in (0,∞). For weights w_1,…,w_m on ℝⁿ let
 v = Π_{i=1}^mw_i^{p/p_i}, σ_i = w_i^{1−p_i′}, [w⃗] = sup_Q⟨v⟩_QΠ_{i=1}^m⟨σ_i⟩_Q^{p/p_i′}.
Only w⃗ = (w_1,…,w_m) with [w⃗] < ∞ are considered. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟;
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
For 1 ≤ i ≤ m, 1 ≤ j ≤ n
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m,
where |·| is the Euclidean norm in ℝ^{mn} and (·)_j the j-th coordinate. ‖T‖ is the norm of T from L^{p_1}(w_1)×…×L^{p_m}(w_m) to L^p(v), taken over bounded functions with bounded support and finite norms. C, c > 0 depend only on n, m, p_1,…,p_m, Λ. Put
 N_1(w⃗) = max_{1≤i≤m}‖R_1^{(i)}‖, N_2(w⃗) = max_{1≤i≤m,1≤j≤n}‖R_j^{(i)}‖,
 μ = min(1/p′,1/p_1,…,1/p_m), p_{min} = min(p′,p_1,…,p_m), β_{min} = 1−1/p_{min}.

## Claims

**Claim 1.** Let γ_1 = 1/(p(m+μ)), that is, 1/γ_1 = mp+min(p−1,p/p_1,…,p/p_m). For all n ≥ 1, all w⃗ and all Λ-Carleson 𝒮:
 ‖A_{𝒮,m}‖ ≤ C[w⃗]^{γ_1}N_1(w⃗).

**Claim 2.** Let n ≥ 2. There are w⃗_J, J = 1, 2, …, with [w⃗_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c[w⃗_J]^{γ_1}N_1(w⃗_J) and ‖A_{𝒮_J,m}‖ ≥ cN_1(w⃗_J)^{1+1/m}.

**Claim 3.** ‖A_{𝒮,m}‖ ≤ CN_1(w⃗)^{1+1/m}(log(e+N_1(w⃗)))² for all w⃗ and all Λ-Carleson 𝒮, and [w⃗] ≤ CN_1(w⃗)^{p(m+1)/m}.

**Claim 4.** Let n ≥ 1 and ψ = min(m+2β_{min},2(m−1+μ)). For all w⃗ and all Λ-Carleson 𝒮:
 ‖A_{𝒮,m}‖ ≤ C(log(e+[w⃗]))^m[w⃗]^{1/(pψ)}N_2(w⃗).

**Claim 5.** Let n ≥ 1 and p_{min} ≤ 2. There are w⃗_J with [w⃗_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c(log(e+[w⃗_J]))^{−1}[w⃗_J]^{1/(p(m+2β_{min}))}N_2(w⃗_J) and ‖A_{𝒮_J,m}‖ ≥ cN_2(w⃗_J)^{1+1/(m+1)}(log(e+N_2(w⃗_J)))^{−C}.

**Claim 6.** Let p_{min} > 2 and p_{max} = max(p′,p_1,…,p_m). For all n ≥ 1, m ≥ 2 and for each of the two numbers e = m−1+p_{min} and e = 2m−1+2/p_{max} there are w⃗_J with [w⃗_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c(log(e_0+[w⃗_J]))^{−C}[w⃗_J]^{1/(pe)}N_2(w⃗_J), e_0 = 2.718….

**Claim 7.** Let n = 1 and m = 2. Put ψ_2 = 4−2/p_{min} if p_{min} ≤ 2, and ψ_2 = min(1+p_{min},3+2/p_{max}) if p_{min} > 2. For all w⃗ and all Λ-Carleson 𝒮:
 ‖A_{𝒮,2}‖ ≤ C(log(e_0+[w⃗]))²[w⃗]^{1/(pψ_2)}N_2(w⃗) and ‖A_{𝒮,2}‖ ≤ CN_2(w⃗)^{1+1/ψ_2}(log(e_0+N_2(w⃗)))³.

**Claim 8.** Let n = 1, m ≥ 2. For every interval Q and every bounded f ≥ 0 with support in Q, Mf being the Hardy–Littlewood maximal function,
 ∫_QMf dx ≤ C_m(∫_ℝ|R^{(1)}(f,…,f)|^{1/m}dx+∫f dx).

## Consequences to be checked

(a) For n ≥ 2 the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_1(w⃗) (all w⃗, all Λ-Carleson 𝒮) is γ_1; for m = 2, p_1 = p_2 = 4, p = 2 it is 2/9.
(b) For n ≥ 1, m ≥ 3 and p ≥ 2 the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_2(w⃗) (all w⃗, all Λ-Carleson 𝒮) is 1/(mp+2).
(c) For n = 1, m = 2 the infimum of the γ with ‖A_{𝒮,2}‖ ≤ C[w⃗]^γN_2(w⃗) (all w⃗, all Λ-Carleson 𝒮) is 1/(pψ_2); for p ≥ 2 it is 1/(2p+2), and for p_1 = p_2 = 4, p = 2 it is 1/6.
