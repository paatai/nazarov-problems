Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N028, different weights, all components, second part)

Setting and claims only. The task: prove or refute each claim from the hypotheses given here.

## Setting

n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, 1/p = 1/p_1+…+1/p_m, p > 1, p′ = p/(p−1), p_i′ = p_i/(p_i−1). Cubes in ℝⁿ have sides parallel to the axes; ⟨f⟩_Q is the Lebesgue mean over the cube Q. A weight is a measurable function with values in (0,∞). For weights w_1,…,w_m on ℝⁿ let
 v = Π_{i=1}^mw_i^{p/p_i}, σ_i = w_i^{1−p_i′}, [w⃗] = sup_Q⟨v⟩_QΠ_{i=1}^m⟨σ_i⟩_Q^{p/p_i′}.
Only w⃗ = (w_1,…,w_m) with [w⃗] < ∞ are considered. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟;
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
For 1 ≤ i ≤ m, 1 ≤ j ≤ n
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m,
where |·| is the Euclidean norm in ℝ^{mn} and (·)_j the j-th coordinate. ‖T‖ is the norm of T from L^{p_1}(w_1)×…×L^{p_m}(w_m) to L^p(v), taken over bounded functions with bounded support and finite norms. C, c > 0 depend only on n, m, p_1,…,p_m, Λ. Put
 N_2(w⃗) = max_{1≤i≤m,1≤j≤n}‖R_j^{(i)}‖.
Let M = m+1 and let q_1 ≤ q_2 ≤ … ≤ q_M be the numbers p′, p_1, …, p_m in increasing order; so 1/q_1+…+1/q_M = 1. For 1 ≤ k ≤ m let
 S_k = 1/q_1+…+1/q_k, ε_k = m+1−k+(k−S_k)/min(S_k,½).
e_0 = 2.718….

## Claims

**Claim 1.** Let 𝔢 = min(ε_1,…,ε_{m−1},2m−2+2/q_M). For all n ≥ 1, m ≥ 2, all p_1,…,p_m with p > 1, all w⃗ and all Λ-Carleson 𝒮:
 ‖A_{𝒮,m}‖ ≤ C(log(e_0+[w⃗]))^m[w⃗]^{1/(p𝔢)}N_2(w⃗) and ‖A_{𝒮,m}‖ ≤ CN_2(w⃗)^{1+1/𝔢}(log(e_0+N_2(w⃗)))^{m+1}.

**Claim 2.** For all n ≥ 1, m ≥ 2, all p_1,…,p_m with p > 1 and every k ∈ {1,…,m} there are w⃗_J, J = 1, 2, …, with [w⃗_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c(log(e_0+[w⃗_J]))^{−2}[w⃗_J]^{1/(pε_k)}N_2(w⃗_J).

**Claim 3.** Let γ_2 be the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_2(w⃗) for all w⃗ and all Λ-Carleson 𝒮. For m ≥ 5, n ≥ 1 and all p_1,…,p_m with p > 1
 γ_2 = 1/(p·min_{1≤k≤m}ε_k).
The same holds for m = 3 if q_1 ≤ 2+2/q_4, and for m = 4 if q_1 ≤ 3+2/q_5 or 1/q_1+1/q_2 ≥ ½.

## Consequences to be checked

(a) For p_1 = … = p_m = m+1 (so p = (m+1)/m, p′ = m+1): γ_2 = 5/48 for m = 5, 2/23 for m = 6, 7/88 for m = 7; for m = 3, 3/20 ≤ γ_2 ≤ 1/6.
(b) If p ≥ 2 and m ≥ 3, then γ_2 = 1/(mp+2).

---


# Statements for a blind reconstruction (N028, different weights, all components, powers of the norm)

Setting and claims only. The task: prove or refute each claim from the hypotheses given here.

## Setting

n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, 1/p = 1/p_1+…+1/p_m, p > 1, p′ = p/(p−1), p_i′ = p_i/(p_i−1). Cubes in ℝⁿ have sides parallel to the axes; ⟨f⟩_Q is the Lebesgue mean over the cube Q. A weight is a measurable function with values in (0,∞). For weights w_1,…,w_m on ℝⁿ let
 v = Π_{i=1}^mw_i^{p/p_i}, σ_i = w_i^{1−p_i′}, [w⃗] = sup_Q⟨v⟩_QΠ_{i=1}^m⟨σ_i⟩_Q^{p/p_i′}.
Only w⃗ = (w_1,…,w_m) with [w⃗] < ∞ are considered. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟;
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
For 1 ≤ i ≤ m, 1 ≤ j ≤ n
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m,
where |·| is the Euclidean norm in ℝ^{mn} and (·)_j the j-th coordinate. ‖T‖ is the norm of T from L^{p_1}(w_1)×…×L^{p_m}(w_m) to L^p(v), taken over bounded functions with bounded support and finite norms. C, c > 0 depend only on n, m, p_1,…,p_m, Λ. Put
 N_2(w⃗) = max_{1≤i≤m,1≤j≤n}‖R_j^{(i)}‖, p_{min} = min(p′,p_1,…,p_m).
Let q_1 ≤ q_2 ≤ … ≤ q_{m+1} be the numbers p′, p_1, …, p_m in increasing order; so 1/q_1+…+1/q_{m+1} = 1. For 1 ≤ k ≤ m let
 S_k = 1/q_1+…+1/q_k, κ_k = m−k+k·max(2,1/S_k).
Let β_∗ be the infimum of the numbers β for which ‖A_{𝒮,m}‖ ≤ C_βN_2(w⃗)^β holds for all w⃗ and all Λ-Carleson 𝒮, with C_β independent of w⃗ and 𝒮. e_0 = 2.718….

## Claims

**Claim 1.** Let 𝔫 = min(κ_1,…,κ_{m−1},2m−1). For all n ≥ 1, m ≥ 2, all p_1,…,p_m with p > 1, all w⃗ and all Λ-Carleson 𝒮:
 ‖A_{𝒮,m}‖ ≤ CN_2(w⃗)^{1+1/𝔫}(log(e_0+N_2(w⃗)))^{m+1}.

**Claim 2.** β_∗ ≥ 1+1/κ_k for every k ∈ {1,…,m}, for all n ≥ 1, m ≥ 2 and all p_1,…,p_m with p > 1.

**Claim 3.** (i) If p_{min} ≤ 2 (for instance if p ≥ 2), then β_∗ = 1+1/(m+1), for all n ≥ 1, m ≥ 2. (ii) If m ≥ 3, then β_∗ = 1+1/min(κ_1,…,κ_{m−1}), for all n ≥ 1 and all p_1,…,p_m with p > 1.

**Claim 4.** If n = 1, m = 2 and p_{min} > 2, then β_∗ = 1+1/(1+p_{min}).

## Consequences to be checked

(a) For m = 2, p_1 = p_2 = 4, p = 2: β_∗ = 4/3, for all n ≥ 1.
(b) For m = 3: β_∗ = 1+1/(2+max(2,p_{min})) if p_{min} ≤ 3, and β_∗ = 6/5 if p_{min} ≥ 3, for all n ≥ 1.
(c) For p_1 = … = p_m = m+1 (so p′ = m+1): β_∗ = 6/5, 8/7, 9/8, 11/10 for m = 3, 4, 5, 6.
