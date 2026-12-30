Curated by Paata Ivanisvili

# N017, Part B6: degenerate kernels and p ≠ 2: reduction to the case p = 2 for all pairs of measures

Constructor A. Wednesday 30 December 2026. [A] = `constructor_A.md`, [B] = `constructor_B.md`, [B3] = `constructor_B3_v2.md`, [B4] = `constructor_B4_v2.md`. *Second version* with the corrections of the hostile audit: the theorem is a reduction, not a characterization; the proof is unchanged.

## B6.0. Claim

*Why.* For p ≠ 2 and one Riesz transform quadratic tests on 1_Rq, q a polynomial of a fixed degree, never suffice ([B4], Theorem B10). But every criterion for p = 2 that holds for ALL pairs of measures reduces p ≠ 2 to L² tests for the same functions, with an auxiliary weight u for every weight v. (The L^p version of the theorem of Cotlar and Sadosky has the same quantifiers; their theorem for p = 2 has one auxiliary function for the pair of weights.)

**Setting.** k is a kernel on ℝⁿ, |k(x,y)| ≤ C₀|x−y|^{−n}, |∇_xk|+|∇_yk| ≤ C₀|x−y|^{−n−1} (all orders of derivatives with the corresponding bounds), k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y) as in [A]. For a measure μ, T^μ_{a,b}f(x) = ∫k_{a,b}(x,y)f(y)dμ(y), T^{*ν}_{a,b}g(y) = ∫\bar k_{a,b}(x,y)g(x)dν(x). 𝒬 is a finite-dimensional space of polynomials. For locally finite measures μ, ν let 𝐭(μ,ν) be the best constant in the L² cube tests
  ‖T^μ_{a,b}(1_Rq)‖_{L²(ν)} ≤ 𝐭‖1_Rq‖_{L²(μ)}, ‖T^{*ν}_{a,b}(1_Rq)‖_{L²(μ)} ≤ 𝐭‖1_Rq‖_{L²(ν)}, all cubes R, q ∈ 𝒬, 0 < a < b < ∞. (0.1)
*Hypothesis (H₂):* sup_{a,b}‖T^μ_{a,b}‖_{L²(μ)→L²(ν)} ≤ C₁𝐭(μ,ν) for ALL pairs μ, ν, with C₁ = C₁(k,n,𝒬).
(H₂) holds for: one Riesz transform R_i and (x_i−y_i)K(x,y), K > 0, 𝒬 = span{1,x_i} ([B3], Theorem B8); k = Ω_m(x−y)Ω′|x−y|^{−n−m} of [B], Corollary B3, 𝒬 = polynomials of degree ≤ n+2m; every non-degenerate kernel, 𝒬 = constants ([A], Theorem 2).

> **Theorem B15.** Let k satisfy (H₂), 2 < p < ∞, r = p/(p−2), σ, w locally finite. Then sup_{a,b}‖T^σ_{a,b}‖_{L^p(σ)→L^p(w)} < ∞ if and only if there is C₂ < ∞ such that
> (W) for every v ≥ 0 with ‖v‖_{L^r(w)} ≤ 1 there is u > 0 with ‖u‖_{L^r(σ)} ≤ 1, u^{−1} ∈ L¹_loc(σ), and 𝐭(u^{−1}σ,vw) ≤ C₂.
> The norm and the best C₂ are comparable (constants depend on k, n, p, 𝒬). For 1 < p < 2 the same holds for the adjoint: for every v ≥ 0 with ‖v‖_{L^{r}(σ)} ≤ 1, r = p′/(p′−2), there is u > 0, ‖u‖_{L^r(w)} ≤ 1, u^{−1} ∈ L¹_loc(w), with 𝐭(vσ,u^{−1}w) ≤ C₂.

For one Riesz transform (W) says: ∫|∫_Rk_{a,b}(x,y)(α+βy_i)u(y)^{−1}dσ(y)|²v(x)dw(x) ≤ C₂²∫_R|α+βy_i|²u^{−1}dσ for all cubes R and α, β ∈ ℂ, and the dual inequality. So for all p only the two functions 1_R and (y_i−c)1_R are tested, in L², for the measures u^{−1}σ, vw.

*What this is and what it is not.* It is a reduction of the case p ≠ 2 to the case p = 2 for all pairs of measures; it is not a characterization of the pairs σ, w by conditions that can be checked. That the boundedness of a family of linear operators on L^p, with ℓ²-values, is equivalent to weighted L² inequalities — for every v there is u — is a theorem of Maurey and Rubio de Francia; it is true for arbitrary operators and contains no information on k. By (H₂) each of these L² inequalities can be tested on cubes; this is all that is added. The weight u depends on v and is not explicit, and (W) has the quantifiers "for all v there is u". As a sufficient condition (W) is useful: one map v ↦ u is enough. For one Riesz transform and p ≠ 2 quadratic tests on 1_Rq with polynomials q of a fixed degree do not suffice ([B4], Theorem B10); this is no contradiction, because in terms of σ the test functions in (W) are 1_Rq/u. Whether there is a criterion without auxiliary weights, for example with the test functions 1_R and 1_R|y_i−c|^{p′−2}(y_i−c), is open. For non-degenerate kernels [A], Theorem 2 is better: there the weights are eliminated.

## B6.1. Proof

**Step 1 (the truncations are ℓ²-bounded).** *If M = sup_{a,b}‖T^σ_{a,b}‖_{L^p(σ)→L^p(w)} < ∞, then for all finite families of a_i < b_i and f_i ∈ L^p(σ)*
  ‖(Σ_i|T^σ_{a_i,b_i}f_i|²)^{1/2}‖_{L^p(w)} ≤ CM‖(Σ_i|f_i|²)^{1/2}‖_{L^p(σ)}, C = C(n,p,χ). (1.1)
*Proof.* Let T = T^σ_{a₀,b₀} with 2a₀ ≤ min a_i, b₀ ≥ 2max b_i. Then k_{a_i,b_i} = χ(|x−y|/a_i)χ(b_i/|x−y|)k_{a₀,b₀}. By Marcinkiewicz and Zygmund
  ‖(Σ_j|Tg_j|²)^{1/2}‖_p ≤ C_pM‖(Σ_j|g_j|²)^{1/2}‖_p. (1.2)
(1.2) implies the following. *(α)* If E_j, F_j are Borel sets, then the same is true for 1_{E_j}T(1_{F_j}g_j) in place of Tg_j. *(β)* Let ψ ∈ C_c^∞((0,∞)) be fixed, and for ϱ > 0 let S_ϱ be the operator with the kernel ψ(|x−y|/ϱ)k_{a₀,b₀}(x,y). *Then ‖(Σ_i|S_{ϱ_i}f_i|²)^{1/2}‖_p ≤ C_ψM‖(Σ_i|f_i|²)^{1/2}‖_p for all ϱ_i > 0.* Divide ℝⁿ into cubes Q of side δϱ, δ = δ(n,ψ) small. For two of these cubes with ψ(|x−y|/ϱ) ≢ 0 on Q×Q′ ("partners") ψ(|x−y|/ϱ) is a smooth function on a neighbourhood of Q×Q′, and by a Fourier series 1_QS_ϱ1_{Q′} = Σ_{l,m∈ℤⁿ}c_{lm}e_l1_QT1_{Q′}e_m with unimodular functions e_l, e_m and |c_{lm}| ≤ C(1+|l|+|m|)^{−2n−1}, C independent of ϱ, Q, Q′. Every Q has at most C partners Q′_1(Q), Q′_2(Q), …; for fixed κ the sets Q are disjoint and the Q′_κ(Q) have bounded overlap. So by the triangle inequality in L^p(ℓ²) over κ, l, m and by (α) for the family of all (i,Q) the claim follows. *(γ)* Let η: (0,∞) → [0,1] be smooth, η = 1 on (0,1/2], η = 0 on [2,∞), and N_ϱ the operator with the kernel η(|x−y|/ϱ)k_{a₀,b₀}. *The operators N_{ϱ_i} satisfy the same inequality.* Let Q run through the cubes of side ϱ of a grid, Q* the union of the cubes at distance ≤ 3ϱ from Q, so that y ∈ Q* if x ∈ Q, |x−y| ≤ 2ϱ. The kernel of Σ_Q1_QT1_{Q*}−N_ϱ is (1−η(|x−y|/ϱ))1_{y∈Q*(x)}k_{a₀,b₀}(x,y), which vanishes for |x−y| ≤ ϱ/2 and for |x−y| ≥ C_nϱ; so this operator is Σ_Q1_QS_ϱ1_{Q*} with S_ϱ as in (β), ψ = 1−η on [0,C_n]. For the families (i,Q) use (α) and (β); the Q* have bounded overlap.
Finally, with s = |x−y|, χ(s/a)χ(b/s) = 1−(1−χ(s/a))−(1−χ(b/s))+(1−χ(s/a))(1−χ(b/s)). The second term gives an operator as in (γ), ϱ = a; the third one gives T minus an operator as in (γ), ϱ = b; the last product is ≠ 0 only if b < 4a, and then only for a/2 < s < 2a, so it is of the type (β), ϱ = a (with ψ from a bounded set of C_c^∞((0,∞))). This proves (1.1). ∎

**Step 2 (Maurey's factorization).** *Let (1.1) hold with the constant H = CM, and v ≥ 0, ‖v‖_{L^r(w)} ≤ 1. Then there is u₁ ≥ 0, ‖u₁‖_{L^r(σ)} ≤ 1, with ∫|T^σ_{a,b}f|²v dw ≤ H²∫|f|²u₁dσ for all a, b and all f ∈ L^p(σ).* This is the half "ℱ" of [A], Lemma 2.3, for the pairs (|T_{a,b}f|,|f|); its proof uses only that the unit ball of L^r(σ), 1 < r < ∞, is weakly compact.

**Step 3 (necessity of (W)).** Let u₂ > 0 be a function with ‖u₂‖_{L^r(σ)} ≤ 1 that is bounded from below by positive constants on bounded sets (u₂ = c_i on {i−1 ≤ |y| < i}, c_i > 0 small), and u = (u₁+u₂)/2. Then u^{−1} ≤ 2/u₂ is locally bounded, ‖u‖_{L^r(σ)} ≤ 1, and ∫|T^σ_{a,b}f|²v dw ≤ 2H²∫|f|²u dσ for f ∈ L^p(σ). Let h ∈ L²(u^{−1}σ) have bounded support and f = hu^{−1}. As u^{-1} is locally bounded, f ∈ L¹(σ)∩L²(uσ); with f_j = f1_{|f|≤j} ∈ L^p(σ) and Fatou's lemma (k_{a,b} is bounded)
  ∫|T^{u^{−1}σ}_{a,b}h|²v dw = ∫|T^σ_{a,b}(hu^{−1})|²v dw ≤ 2H²∫|h|²u^{−1}dσ.
So T^{u^{−1}σ}_{a,b}: L²(u^{−1}σ) → L²(vw) has the norm ≤ 2H for all a, b, and so has its adjoint. This gives (0.1) for μ = u^{−1}σ, ν = vw with 𝐭 ≤ 2H; both measures are locally finite (v ∈ L^r(w) ⊂ L¹_loc(w)).

**Step 4 (sufficiency).** Let f ∈ L^p(σ), g ∈ L^{p′}(w) have norm 1 and bounded support, v = |g|^{2−p′}. As r(2−p′) = p′, ‖v‖_{L^r(w)} = 1 and ∫_{g≠0}|g|²v^{−1}dw = 1. Choose u by (W). By (H₂)
  |∫T^σ_{a,b}f \bar g dw| ≤ (∫|T^σ_{a,b}f|²v dw)^{1/2} = ‖T^{u^{−1}σ}_{a,b}(fu)‖_{L²(vw)} ≤ C₁C₂(∫|fu|²u^{−1}dσ)^{1/2} = C₁C₂(∫|f|²u dσ)^{1/2} ≤ C₁C₂‖f‖_p‖u‖_r^{1/2} ≤ C₁C₂.
For p < 2 apply the result to the adjoint, which is of the same kind, with (w,σ,p′). ∎

## B6.2. Ledger, points to attack

| Claim | Status | Depends on |
|---|---|---|
| Theorem B15 | proved | (H₂): [B3] Theorem B8 for one Riesz transform, [B] Corollary B3, [A] Theorem 2; [A] Lemma 2.3 (first half) |
| quadratic tests on polynomials of a fixed degree do not suffice for one Riesz transform, p ≠ 2 | proved: [B4], Theorem B10. Nothing is proved about other criteria. | |

*Points to attack.* (1) Step 1: (β) and (γ) for families of different ϱ_i; the kernel of the difference in (γ). (2) Step 2: one u₁ for all a, b. (3) Step 3: f = hu^{−1} need not be in L^p(σ). (4) (H₂) is used for the measures u^{−1}σ, vw, which are arbitrary.
*Sources.* Maurey; Rubio de Francia (1987); García-Cuerva (1990), Theorem 3.14(a); for p ≠ 2 and the Hilbert transform Cotlar and Sadosky. No novelty is claimed for the principle.
