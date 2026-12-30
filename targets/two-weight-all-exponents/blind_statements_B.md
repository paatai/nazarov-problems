Curated by Paata Ivanisvili

# Statements for the blind reconstruction (N017, part B: degenerate kernels, p = 2)

Prove or refute each statement. Nothing about the proof is given here. Published theorems may be quoted with exact references. The theorem [S] below may be used as given (it is proved in this project and audited).

**Setting.** n ≥ 1, m ≥ 0 integers; σ, w locally finite positive Borel measures on ℝⁿ (common point masses allowed); cubes R with sides parallel to the axes, side ℓ(R), centre c_R. χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞). For a kernel k put k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), k(x,x) = 0, T_{a,b}f(x) = ∫k_{a,b}(x,y)f(y)dσ(y), T*_{a,b}g(y) = ∫conj(k_{a,b}(x,y))g(x)dw(x), 0 < a < b.

**Kernels.** k(x,y) = P(x,y)K(x,y), P(x,y) = Σ_{j=1}^r a_j(x)conj(b_j(y)) with polynomials a_j, b_j (complex coefficients), and |D_x^iK|+|D_y^iK| ≤ C₀|x−y|^{−n−m−i} for 0 ≤ i ≤ n+m+1. K is non-degenerate if |K(x,y)| ≥ c₀|x−y|^{−n−m}. P may vanish anywhere; it is only assumed that P(t,t) = 0 for every common point mass t of σ and w.

**Tests.** 𝒫_b = {Σ_jb_jp_j : p_j polynomials of degree ≤ n+m}, 𝒫_a = {Σ_ja_jp_j : deg p_j ≤ n+m}. 𝓑 = least constant with ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ 𝓑‖1_Rq‖_{L²(σ)} for all cubes R, q ∈ 𝒫_b, 0 < a < b; 𝓑* = least constant with ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ 𝓑*‖1_Rq‖_{L²(w)} for all R, q ∈ 𝒫_a, a, b.
𝒜_P² = sup_R∫_R∫_{ℝⁿ}|P(x,y)|²(ℓ(R)+|y−c_R|)^{−2n−2m}dσ(y)dw(x) + sup_R∫_R∫_{ℝⁿ}|P(x,y)|²(ℓ(R)+|x−c_R|)^{−2n−2m}dw(x)dσ(y).

**[S] (given).** Let N ≥ 1, let Σ, W be r×r matrix measures on ℝ^N (countably additive on bounded Borel sets, values positive semidefinite), ‖F‖_Σ² = ∫⟨dΣF,F⟩, and let k be a bounded scalar kernel on ℝ^N with k(X,Y) = 0 for |X−Y| ≥ b, k(X,X) = 0, |D_X^ik|+|D_Y^ik| ≤ C₀|X−Y|^{−N−i} for 0 ≤ i ≤ N+1 (X ≠ Y). Then the norm of F ↦ ∫k(X,Y)dΣ(Y)F(Y) from L²(Σ) to L²(W) is at most C(N,r,C₀)(𝒜+𝓑+𝓑*), where
𝒜² = sup_Q tr(W(Q)∫dΣ(Y)/(ℓ(Q)+|Y−c_Q|)^{2N}) + sup_Q tr(Σ(Q)∫dW(X)/(ℓ(Q)+|X−c_Q|)^{2N}), and 𝓑, 𝓑* are the test constants of the operator and of its adjoint on 1_Qp, Q a cube, p a ℂʳ-valued polynomial of degree ≤ N.

## Statements

**B1.** (i) ‖T_{a,b}‖_{L²(σ)→L²(w)} ≤ C(𝒜_P+𝓑+𝓑*), C = C(n,m,r,C₀,χ), for every K as above. (ii) If K is non-degenerate, then 𝒜_P ≤ C(𝓑+𝓑*), so sup_{a,b}‖T_{a,b}‖ is comparable to 𝓑+𝓑*, with constants C(n,m,r,C₀,c₀,χ). In particular 𝒜_P < ∞ is necessary.

**B2 (one Riesz transform).** Let k(x,y) = (x_i−y_i)/|x−y|^{n+1}. For all pairs σ, w the truncations are uniformly bounded from L²(σ) to L²(w) if and only if, uniformly in a, b, for all cubes R and all polynomials q of degree ≤ n+2, ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ C‖1_Rq‖_{L²(σ)} and ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ C‖1_Rq‖_{L²(w)}. For n ≥ 2 the usual A₂ condition sup_R σ(R)w(R)/ℓ(R)^{2n} < ∞ is not necessary.

**B3.** The same (degree ≤ n+2m) for k(x,y) = Ω_m(x−y)Ω′((x−y)/|x−y|)|x−y|^{−n−m}, Ω_m ≢ 0 a homogeneous polynomial of degree m ≥ 1 and Ω′ ∈ C^∞(S^{n−1}) without zeros; in particular, for n = 2, for every even or odd Ω ∈ C^∞(S¹) all of whose zeros have finite order.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed. Decide also whether the class of test functions in B2 can be made smaller (for example 1_R and (y_i−c_i)1_R only) with your method.
