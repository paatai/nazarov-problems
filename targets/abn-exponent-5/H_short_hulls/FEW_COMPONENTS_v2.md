Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/FEW_COMPONENTS_E.md` (md5 d5a59fa63e8cc3134e85dc86d25ae510). Valid as it stands (hostile audit E3); nothing is changed. The folder names `../energy/`, `../one_set_D/` mean the parts E_two_intervals, R_reflection, S_supremum and D_bound of `../../abn-exponent-4/`; the programs are in `levels_only/` (of the constructor), `code_audit_E3/` (interval arithmetic, hostile auditor) and `code_blind_E3/` (ball arithmetic, blind reader). See `../AUDIT.md`.

# N131: the levels u_T are completely monotone functions of the gaps; reduction to few components (line E)

**Status.** 30 December 2026. Complete proofs, elementary, no computer. Quoted are only the definition of u_T and the facts (F2), (F4) of `../one_set_D/BOUND_FINAL_D.md`.

*Purpose.* All tests of the project use T only through lengths of hulls, lengths of gaps and levels 2max_K u_T. Here: the levels are convex, even log-convex, functions of the whole vector of gaps. So sets with many components can be deformed into sets with few components without losing finitely many inequalities of the type "level ≥ constant", "length ≥ constant".

## 0. Notation
T = T(g) = K_1∪…∪K_n (from left to right), the lengths ℓ_i > 0 of the components are fixed, g = (g_1,…,g_{n−1}) ∈ Ω = (0,∞)^{n−1} are the gaps. A *marked point* is p = (i,s), 0 ≤ s ≤ ℓ_i: the point of K_i at distance s from its left end; Y_p(g) is its position. u_T is the Martin function: u_T(z) = |Im z|+P[u_T](z), u_T = 0 on ℝ∖T, u_T harmonic across int T. With Λf(x) = (1/π)p.v.∫(f(x)−f(y))(x−y)^{−2}dy = −∂_yP[f](x+i0) this means
 (0.1) Λu_T = 1 on int T, u_T = 0 off T.
(So u_T(x) is the expected exit time of the Cauchy process from T.) (F2) u_G ≤ u_{G′} for G ⊂ G′; (F4) u_{G+(−r,r)} → u_G uniformly, r → 0. Level of a component: w_T(K) = 2max_K u_T; M_T = max_K w_T(K).

## 1. Complete monotonicity
**Theorem 1.** *For every marked point p there is a positive Borel measure μ_p on [0,∞)^{n−1} with*
 u_{T(g)}(Y_p(g)) = ∫e^{−⟨σ,g⟩}dμ_p(σ) for all g ∈ Ω.
*Hence f_p(g) = u_{T(g)}(Y_p(g)) is nonincreasing in every gap and log-convex in g ∈ Ω jointly: f_p((1−θ)g+θg′) ≤ f_p(g)^{1−θ}f_p(g′)^θ. If p is not an end point of K_i, f_p is strictly decreasing in every gap and its Hessian is positive definite. The levels w_{T(g)}(K_i) and M_{T(g)} are nonincreasing, strictly decreasing in every gap, and log-convex; in particular convex.*

*Proof.* Let G_i be the Green operator of K_i: G_iφ is the solution v of Λv = φ on int K_i, v = 0 off K_i; it has a kernel G_i(x,y) > 0. Let u_i = u_T1_{K_i}. For x ∈ K_i, (0.1) reads Λu_i(x) = 1+Σ_{j≠i}(1/π)∫_{K_j}u_j(y)(x−y)^{−2}dy =: 1+(Ju)(x), so u = G1+GJu, where G = ⊕G_i and J has the kernel J(x,y) = (πr²)^{−1}, r = |x−y|, between points of different components (0 in the same component). Let v_m = Σ_{k≤m}(GJ)^kG1. All terms are ≥ 0, and v_m ≤ u by induction (v_{m+1} = G1+GJv_m ≤ G1+GJu = u). So v_m increases to some v ≤ u with v = G1+GJv, that is Λv = 1 on int T, v = 0 off T; v is continuous, because Jv is bounded and continuous on each K_i. P[u−v] is bounded and harmonic in the slit domain D_T with boundary values 0, so v = u:
 (1.1) u = Σ_{k≥0}(GJ)^kG1.
Write the points of K_i in the coordinate s ∈ [0,ℓ_i]. The kernels G_i do not depend on g. For x ∈ K_i, y ∈ K_j, i ≠ j, the distance is r = c+Σ_{k∈I(i,j)}g_k, where I(i,j) is the set of gaps between K_i and K_j and c ≥ 0 depends only on the two coordinates and the lengths; and
 r^{−2} = ∫_0^∞σe^{−σr}dσ.
So every term of (1.1) is an integral with a positive measure of products of functions e^{−σΣ_{k∈I}g_k}. This is the formula. Monotonicity is clear, log-convexity is Hölder's inequality. Let p be an inner point of K_i. The chains K_i → K_{i+1} → K_{i+2} → … → K_{l+1} and the chains to the left occur in (1.1) with positive weight; the first one gives σ = (0,…,0,σ_i,…,σ_l,0,…) with independent σ_i,…,σ_l > 0. So ⟨σ,e⟩ = 0 for μ_p-almost all σ only for e = 0, and all σ_k are > 0 on sets of positive measure; the derivatives are −∫σ_ke^{−⟨σ,g⟩}dμ_p < 0 and the Hessian is ∫σ⊗σe^{−⟨σ,g⟩}dμ_p > 0. The levels are 2max_{0≤s≤ℓ_i}f_{(i,s)}, and a supremum of log-convex functions is log-convex; the maximum is attained at inner points, which gives the strict monotonicity. ∎

*Remarks.* (1) Lemma G of `../energy/CLOSING_GAPS_FINAL_A.md` (shortening a gap increases u_T) is the first part. (2) So d(T(g)) = 1−M_{T(g)} (|T| = 1) is a *concave* function of the gaps, d(T(θg)) ≥ θd(T(g)) for 0 < θ < 1 [d = 0 for g = 0]. (3) *Exit functionals.* Let some of the intervals K_1,…,K_n be the components of a set T_0 and let the others, Z_j, carry numbers β_j ≥ 0. Then E_{Y_p}[Σβ_j1_{Z_j}(X_τ)], exit from T_0, p a marked point of T_0, is completely monotone in g as well: it is Σ_jβ_j∫_{Z_j}(J𝒢)(z,Y_p)dz, 𝒢 = Σ(GJ)^kG the Green kernel of T_0. If the β_j are themselves nonnegative log-convex functions of g (for instance levels), the functional is log-convex. So all expressions |Σ|u_{T_0}(x)+E_xℓ(X_τ) of the reflection tests are log-convex in the gaps, as long as the weights sit on intervals that move with the components.

**Lemma 2 (closing a gap).** *Let g_k → 0, the other gaps fixed or convergent to positive limits, and let T′ be the limit set, in which K_k and K_{k+1} are joined to one component. Then limsup u_{T(g)}(Y_p(g)) ≤ u_{T′}(Y′_p), Y′_p the limit position. So levels do not drop when two components are joined.*
*Proof.* With one common point kept fixed, T(g) ⊂ T′+(−r,r) with r → 0. Use (F2), (F4) and the continuity of u_{T′}. ∎

## 2. Reduction to few components
We say that a function Ψ on Ω is *admissible* if it is convex. By Theorem 1 admissible are: every level w_T(K_i), M_T; every affine function of the gaps with coefficients of any sign (lengths of hulls, −g_k, …); sums of admissible functions with coefficients ≥ 0; maxima of admissible functions; products of log-convex functions.

**Theorem 3 (reduction principle).** *Let Ψ_1,…,Ψ_k be admissible, let Ψ_1 be strictly decreasing in every gap (for instance a level), and let Ψ_j(g⁰) ≥ c_j, j = 1,…,k, for some g⁰ ∈ Ω. If n−1 ≥ k, there is a half-open segment [g⁰,g¹) ⊂ Ω on which all inequalities Ψ_j ≥ c_j hold and whose end point g¹ has at least one coordinate 0.* So one can join two components, keep |T| and all k inequalities (Lemma 2 for the levels, continuity for lengths), and repeat this as long as there are more than k components.
*Proof.* Choose subgradients q_j of Ψ_j at g⁰: Ψ_j(g) ≥ Ψ_j(g⁰)+q_j·(g−g⁰) on Ω. As k ≤ n−1, there is e ≠ 0 in ℝ^{n−1} with q_j·e ≥ 0 for j = 1,…,k: if the linear map e ↦ (q_j·e)_j has a kernel, take e in the kernel; otherwise k = n−1 and the map is bijective, take the preimage of (1,…,1). So Ψ_j(g⁰+λe) ≥ Ψ_j(g⁰) ≥ c_j for all λ ≥ 0 with g⁰+λe ∈ Ω. If all coordinates of e were ≥ 0, Ψ_1(g⁰+λe) < Ψ_1(g⁰), a contradiction. So the ray leaves Ω at a finite λ. ∎

**Corollary 4 (weighted sums of levels).** *Let y_1,…,y_m ∈ ℝ, λ_1,…,λ_m ≥ 0, τ > 0. Then sup{Σ_jλ_ju_T(y_j) : T a finite union, |T| ≤ τ} does not change if one admits only unions of at most m intervals, each of which contains at least one y_j.*
*Proof.* Let K be a component of T that contains no y_j. Move K, the rest being fixed, until it touches a neighbour or reaches some y_j. Along this motion the function Σλ_ju_T(y_j) is convex (Theorem 1 on a line; points y_j ∉ T contribute 0). If the motion is possible in both directions up to finite distances, the function is at one of the two ends at least as large as at the start. If K is the outermost component, it is convex and bounded on a half-line, hence nonincreasing in the outward direction, and one moves K inwards. In both cases the number of components without a y_j drops by one (Lemma 2). ∎

**Corollary 5 (maxima of minima).** *Let the lengths be fixed and let g⁰ ∈ Ω be a local maximum point of min_{j≤k}Ψ_j, where the Ψ_j are C² with positive definite Hessian. Then at least n of the Ψ_j are active at g⁰ (equal to the minimum).*
*Proof.* If at most n−1 are active, there is e ≠ 0 with ∇Ψ_j(g⁰)·e ≥ 0 for all active j (as in Theorem 3), and Ψ_j(g⁰+λe) > Ψ_j(g⁰) for small λ > 0 and all active j. ∎
So a set with many components can be extremal for "the best of k tests" only if at least as many tests as components give exactly the same value.
