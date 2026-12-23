Curated by Paata Ivanisvili

# N028, fourth pass (m-linear sparse operators): statements for a blind reconstruction

No proofs and no hints here. Hints are in `blind_hints_A.md`.

## Definitions

n, m ≥ 1. Cubes in ℝⁿ have sides parallel to the axes; ⟨f⟩_Q is the Lebesgue mean; M is the maximal function over cubes. A weight is a locally integrable function ≥ 0. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟 (equivalently, there are disjoint E_R ⊂ R with |E_R| ≥ |R|/Λ).
A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R, A_𝒮 = A_{𝒮,1}.
R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m (1 ≤ i ≤ m, 1 ≤ j ≤ n) are the m-linear Riesz transforms without their constant factor. D^{(i,k)} = R_1^{(k)}−R_1^{(i)}.
Norms are taken over bounded functions with bounded support. Constants C, c > 0 depend only on n, m, the exponents, Λ (and on the kernels in Statement 4).
*Setting I.* For weights σ, w, ‖T‖_{σ→w} is the best N in ‖T(φσ,f_2,…,f_m)‖_{L^p(w)} ≤ N‖φ‖_{L^{p_1}(σ)}‖f_2‖_{p_2}…‖f_m‖_{p_m}.
*Setting II.* 1 < p < ∞, w ∈ A_{mp}, norms L^{mp}(w)×…×L^{mp}(w) → L^p(w) (m factors), [w] = [w]_{A_{mp}}.

You may use: standard facts on A_p weights and on m-linear Calderón–Zygmund operators (Grafakos–Torres), and the following facts from an earlier report.
(E1) For every integer N ≥ 3 there are a weight w_0 on ℝ, bounded and bounded away from 0, c4^N ≤ [w_0]_{A_2} ≤ C4^N, with ‖M‖_{L²(w_0)}+‖M‖_{L²(1/w_0)} ≤ C2^N, and a 3/8-sparse finite family 𝒮_N of dyadic intervals in [0,1) with ‖A_{𝒮_N}(w_0^{−1}1_{[0,1)})‖_{L²(w_0;[0,1))} ≥ cN2^N‖w_0^{−1}1_{[0,1)}‖_{L²(w_0)}.
(E2) There are strictly positive, locally bounded weights σ, w on ℝⁿ and a 3/8-sparse 𝒮 such that f ↦ A_𝒮(fσ) is unbounded from L²(σ) to L²(w), while ‖T(·σ)‖_{L²(σ)→L²(w)} ≤ C(‖T‖_{CZ}+‖T1‖_{L^∞ mod constants}) for every linear Calderón–Zygmund operator T.
(E3) Gluing: if σ^{(k)}, w^{(k)} are bounded weights of mass ≤ 1 on the cubes β_k = 16^ke_1+[0,1)ⁿ, k ≥ 1, there is τ > 0, bounded, such that ‖T‖_{Σσ^{(k)}+τ→Σw^{(k)}+τ} ≤ C(B)(1+sup_k‖T‖_{σ^{(k)}→w^{(k)}}) for all linear T with ‖T‖_{L²→L²} ≤ B and |Th(x)|, |T^*h(x)| ≤ B dist(x,β)^{−n}‖h‖_1 for h supported in a cube β (norms L²(σ) → L²(w), f ↦ T(fσ)).

## Statements

**1.** Setting I, m ≥ 3, 0 < p < ∞, 1 < p_2, p_3 ≤ ∞, 1 ≤ p_i ≤ ∞ otherwise. For all weights σ, w and all Λ-Carleson 𝒮: ‖A_{𝒮,m}‖_{σ→w} ≤ C‖D^{(2,3)}‖_{σ→w}. The same is true if f_4,…,f_m also carry weights.

**2.** m = 2, 1 < p_1 < ∞, 1 < p_2 ≤ ∞, 1/p = 1/p_1+1/p_2 < 1, w > 0, σ = w^{1−p_1′}, ν = w^{p/p_1}, [w]_* = sup_Q⟨ν⟩_Q⟨σ⟩_Q^{p/p_1′} < ∞. Let N(w) be the larger of the norms of R_1^{(1)}, R_1^{(2)}: L^{p_1}(w)×L^{p_2}(dx) → L^p(ν). Then [w]_* ≤ CN(w)^p and ‖A_{𝒮,2}‖ ≤ C(log(e+[w]_*))^{1/2}N(w) for the same spaces and all Λ-Carleson 𝒮.

**3.** n ≥ 2, m = 2, p_1 = p = 2, p_2 = ∞. There are w_i ∈ A_2(ℝⁿ), bounded and bounded away from 0, [w_i]_{A_2} → ∞, and 8/3-Carleson 𝒮_i with ‖A_{𝒮_i}‖_{L²(w_i)} ≥ c(log[w_i]_{A_2})^{1/2}max_{i′=1,2}‖R_1^{(i′)}‖_{L²(w_i)×L^∞→L²(w_i)}.

**4.** Setting II, m ≥ 2. (a) ‖A_{𝒮,m}‖ ≤ C(log(e+[w]))^{1/2}[w]^{1/(mp−1)}N(w), N(w) = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖), for all w ∈ A_{mp} and all Λ-Carleson 𝒮. (b) Let T_1,…,T_M be m-linear Calderón–Zygmund operators with kernels K_i ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn, K_i(u,…,u) = 0 for all i and some u ≠ 0. There are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/((m+1)p−1)}max_i‖T_i‖ and ‖A_{𝒮_J,m}‖ ≥ c(max_i‖T_i‖)^{1+1/m}. (c) [w] ≤ CN(w)^{p(m+1)/m} for all w ∈ A_{mp}.

**5.** Setting I, p_1 = p = 2, p_2 = … = p_m = ∞. (a) For every m ≥ 1 the weights and the family of (E2) satisfy ‖A_{𝒮,m}‖_{σ→w} = ∞ and ‖R_j^{(1)}‖_{σ→w} < ∞ for all j; for the pair (w,σ), ‖A_{𝒮,m}‖_{w→σ} = ∞ and ‖Σ_iR_j^{(i)}‖_{w→σ} < ∞ for all j. (b) For m = 2, n ≥ 2 there are strictly positive, locally bounded σ, w and an 8/3-Carleson 𝒮 with ‖A_{𝒮,2}‖_{σ→w} = ∞, ‖R_1^{(1)}‖_{σ→w}, ‖R_1^{(2)}‖_{σ→w} < ∞. (c) m = 2, A = sup_𝒮⟨σ⟩_R⟨w⟩_R, a = inf_𝒮⟨σ⟩_R⟨w⟩_R > 0: ‖A_{𝒮,2}‖_{σ→w} ≤ C(1+log(A/a))^{1/2}max(‖R_1^{(1)}‖_{σ→w},‖R_1^{(2)}‖_{σ→w}).
