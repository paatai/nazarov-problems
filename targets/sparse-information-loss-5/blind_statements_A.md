Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N028, all functions with the same weight)

Setting and claims only. The task: prove or refute each claim from the hypotheses given here.

## Setting

n ≥ 1, m ≥ 2, 1 < p < ∞, r = mp, r′ = r/(r−1), p′ = p/(p−1). Cubes in ℝⁿ have sides parallel to the axes; ⟨f⟩_Q is the Lebesgue mean over the cube Q. A weight is a locally integrable function w > 0; σ = w^{−1/(r−1)};
 [w] = sup_Q⟨w⟩_Q⟨σ⟩_Q^{r−1}, and w ∈ A_r means [w] < ∞.
A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟;
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
For 1 ≤ i ≤ m, 1 ≤ j ≤ n
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m,
where |·| is the Euclidean norm in ℝ^{mn} and (·)_j the j-th coordinate. ‖T‖ always is the norm of T from L^{mp}(w)×…×L^{mp}(w) to L^p(w), taken over bounded functions with bounded support. C, c > 0 depend only on n, m, p, Λ (in Claim 5 also on the kernels). Put
 N_1(w) = max_{1≤i≤m}‖R_1^{(i)}‖, N_2(w) = max_{i,j}‖R_j^{(i)}‖.

## Claims

**Claim 1.** Let γ_1 = 1/(mp+min(1,p−1)). For all n ≥ 1, w ∈ A_{mp} and all Λ-Carleson 𝒮:
 ‖A_{𝒮,m}‖ ≤ C[w]^{γ_1}max(‖R_1^{(1)}‖,‖R_1^{(2)}‖).
(For p = 2: exponent 1/(2m+1).)

**Claim 2.** Let n ≥ 2. There are w_J ∈ A_{mp} with [w_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{γ_1}N_1(w_J) and ‖A_{𝒮_J,m}‖ ≥ cN_1(w_J)^{1+1/m}.

**Claim 3.** With N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖): ‖A_{𝒮,m}‖ ≤ CN^{1+1/m}(log(e+N))² for all w ∈ A_{mp} and all Λ-Carleson 𝒮.

**Claim 4.** Let n ≥ 1, s = max(2,p′).
(a) For all w ∈ A_{mp} and all Λ-Carleson 𝒮, ‖A_{𝒮,m}‖ ≤ C[w]^γN_2(w), where γ = 1/(mp+2) if p ≥ 2, and γ = max(1/(mp+p′),1/(2mp−2)) if p < 2. (For p = 2: exponent 1/(2m+2).)
(b) If p ≥ 2, then ‖A_{𝒮,m}‖ ≤ CN_2(w)^{1+1/(m+1)}log(e+N_2(w)); for p = 2 the logarithm can be omitted.
(c) There are w_J ∈ A_{mp} with [w_J] → ∞ and 2-Carleson families 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(mp+s)}(log(e+[w_J]))^{−1}N_2(w_J) and ‖A_{𝒮_J,m}‖ ≥ cN_2(w_J)^{1+1/(m−1+s)}(log(e+N_2(w_J)))^{−C}.
(d) If p < 2, there are also w_J ∈ A_{mp} with [w_J] → ∞ and 2-Carleson families 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(2mp+p−2)}(log(e+[w_J]))^{−C}N_2(w_J).

**Claim 5 (general kernels).** Let T_1,…,T_M be m-linear Calderón–Zygmund operators with the kernels K_i(x−y_1,…,x−y_m), K_i ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn.
(a) If for some unit vector u ∈ ℝⁿ all K_i(s_1u,…,s_mu) = 0 for all s_1,…,s_m > 0, then there are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(mp+1)}max_i‖T_i‖ and ‖A_{𝒮_J,m}‖ ≥ c(max_i‖T_i‖)^{1+1/m}.
(b) If for some unit vector e ∈ ℝⁿ K_i(−e,…,−e) = −K_i(e,…,e) for all i, then Claim 4(c) holds with max_i‖T_i‖ in place of N_2.
(c) If p ≤ 2 and for some unit vector e ∈ ℝⁿ K_i(−ς_1e,…,−ς_me) = −K_i(ς_1e,…,ς_me) for all i and all signs ς_1,…,ς_m ∈ {1,−1}, then Claim 4(d) holds with max_i‖T_i‖ in place of N_2.

## Consequences to be checked

For the family R_1^{(1)},…,R_1^{(m)}, n ≥ 2, the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w]^γN_1(w) (all w ∈ A_{mp}, all Λ-Carleson 𝒮) is γ_1 for every 1 < p < ∞. For the family of all R_j^{(i)}, n ≥ 1, it is 1/(mp+2) for p ≥ 2; for p < 2 it lies between max(1/(mp+p′),1/(2mp+p−2)) and max(1/(mp+p′),1/(2mp−2)), so it is 1/(mp+p′) if mp ≥ 2+p′.
