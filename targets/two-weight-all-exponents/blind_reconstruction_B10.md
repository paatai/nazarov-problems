Curated by Paata Ivanisvili

# N017-B10, blind reconstruction

**VERDICT: DISPROVED (level 2).** For every n ≥ 2 and every p ≠ 2 there are locally finite measures σ, w without common point masses for which all quadratic tests of B10 hold uniformly in a, b, but sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} = ∞. Complete proof: Section 5.

| part | status |
|---|---|
| Statement B10 | **DISPROVED**, level 2 (at level 1: not done, and my expectation "true" was wrong, see 5.9.4) |
| Key steps 1 and 2 of the level 2 sheet | PROVED (5.1, 5.2–5.8); no error found |
| 1.1 one pair of separated cubes: the tests give the full local norm | PROVED (level 1) |
| 1.2 w (or σ) carried by one hyperplane x₁ = c: the statement holds, single tests suffice | PROVED (level 1, with the two-weight theorem for positive kernels) |
| 1.3 positivity identity | PROVED (level 1) |
| Sections 2 and 3 (level 1 heuristics and questions) | superseded; 2.1 is false |

Input: `blind_inputs/n017_B10.md` (md5 1a8bbd0a31256b4c82ffc36ea76e592c). Used besides: my own reports `n017_A_blind_reconstruction_2.md` (called [A]), `n017_B4_…`, `n017_B6_…`. Nothing else on the subject.

Notation: g_c(y) = |y₁−c|^{p′−2}(y₁−c), h_c(x) = |x₁−c|^{p−2}(x₁−c), K(x,y) = |x−y|^{−n−1}, Θ = the sum of the test constants. Note (p′−1)p = p′, so ‖1_Rg_c‖_{L^p(σ)}^p = ∫_R|y₁−c|^{p′}dσ.

## 1. What is proved

**1.1 One pair of cubes.** There are C₁, C depending on n, p with: if R, R′ are cubes of side ℓ and C₁ℓ ≤ |x−y| ≤ 4C₁ℓ for x ∈ R′, y ∈ R, then f ↦ 1_{R′}T(1_Rf) (kernel k, no truncation) has norm ≤ CΘ from L^p(σ) to L^p(w).
*Proof.* Let σ(R) > 0. c ↦ ∫_Rg_c dσ is continuous and decreasing from +∞ to −∞; let c be its zero, m the σ-mean of y₁ on R, E := ∫_R|y₁−c|^{p′}dσ. Then ∫_R(y₁−m)g_cdσ = ∫_R(y₁−c)g_cdσ = E and ‖y₁−m‖_{L^{p′}(R,σ)} ≤ 2E^{1/p′}. Put K₀ := K(c_{R′},c_R), N := ‖x₁−m‖_{L^p(R′,w)}σ(R)^{1/p′}+w(R′)^{1/p}E^{1/p′} < ∞. On R′×R, K = K₀(1+ε), |ε| ≤ C/C₁, and x₁−y₁ = (x₁−m)−(y₁−m). So the operator is M+(error), Mf = K₀[(x₁−m)∫_Rf dσ−∫_R(y₁−m)f dσ], and the error has norm ≤ (C/C₁)K₀N. Since M1_R = K₀(x₁−m)σ(R) and Mg_c = −K₀E, the tests on 1_R and 1_Rg_c (for small a and large b the truncation is not seen) give
K₀‖x₁−m‖_{L^p(R′,w)}σ(R)^{1/p′} ≤ Θ+(C/C₁)K₀N, K₀w(R′)^{1/p}E^{1/p′} ≤ Θ+(C/C₁)K₀N.
Add; for C₁ large K₀N ≤ 4Θ. By Hölder the norm of M is ≤ 2K₀N. ∎

**1.2 One hyperplane.** Let w be carried by {x₁ = c}. Then sup_{a,b}‖T_{a,b}‖ ≤ CΘ. (The case of σ on a hyperplane is dual.)
*Proof.* For w-a.e. x, T_{a,b}f(x) = −∫K_{a,b}(x,y)(y₁−c)f(y)dσ(y), K_{a,b} := χχK ≥ 0. Put σ̂ := |y₁−c|^{p′}σ and f = g_cφ; then ‖f‖_{L^p(σ)} = ‖φ‖_{L^p(σ̂)} and T_{a,b}f = −∫K_{a,b}φdσ̂. So |T_{a,b}f| ≤ S|φ|, Sφ := ∫Kφdσ̂, a positive operator. σ̂ has no mass on the hyperplane, so σ̂ and w have no common atoms. For a → 0, b → ∞ the tests on 1_Rg_c give ‖S1_R‖_{L^p(w)} ≤ Θσ̂(R)^{1/p}, and since T*_{a,b}1_R = (c−y₁)∫_RK_{a,b}(x,y)dw(x), the tests on 1_R for T* give ‖S*1_R‖_{L^{p′}(σ̂)} ≤ Θw(R)^{1/p′} (monotone convergence). By the two-weight theorem for positive operators of potential type (Sawyer; Sawyer–Wheeden–Zhao, 1 < p < ∞) ‖S‖_{L^p(σ̂)→L^p(w)} ≤ CΘ. ∎
This shows where the functions g_c come from, and that no counterexample can live on one hyperplane (the examples of B4 do).

**1.3 Positivity.** Let ξ = x₁ and let E be a set at positive distance from x. Then, for every c ∈ ℝ,
∫_E(y₁−ξ)(g_c(y)−g_c(ξ))K(x,y)dσ(y) = g_c(ξ)T1_E(x)−T(1_Eg_c)(x), g_c(ξ) := |ξ−c|^{p′−2}(ξ−c),
and the integrand is ≥ 0 because g_c is increasing in y₁. (Expand T1_E = ∫_E(ξ−y₁)K, T(1_Eg_c) = ∫_E(ξ−y₁)g_cK.) ∎

## 2. SUPERSEDED (level 1): heuristic reasons for TRUE, and a plan (no proofs; 2.1 is false, see 5.9.4)

2.1 *The quadratic local condition.* For many cubes one needs, besides 1.1, the inequality ‖(Σ_S|g_S∫_S(y₁−m_S)f_Sdσ/E_S|²)^{1/2}‖_{L^p(σ)} ≤ C‖(Σ_S|f_S|²)^{1/2}‖_{L^p(σ)} (S in one dyadic tree, supp f_S ⊂ S, g_S = g_{c_S} with ∫_Sg_Sdσ = 0, m_S = mean of y₁, E_S = ∫_S|y₁−c_S|^{p′}dσ) and its dual analogue for (w,h_c,p′). I tested it only on nested sequences of cubes. There it holds for all p; it is essential that c_S is the exact L^{p′}-centre and m_S the exact mean (with c_S in place of m_S the dual analogue fails for p > 3).

2.2 *Decomposition.* Let Δ_P^σy₁ be the martingale differences of the function y₁ with respect to σ, and Δ_J^wx₁ those of x₁ with respect to w. For x, y at distance ~ℓ(P) write x₁−y₁ = (x₁−m^w_P(x))+(m^w_P(x)−m^σ_P(y))+(m^σ_P(y)−y₁) with the means over the cubes of the scale of P. This gives T = T_a+T_b+T_c,
T_af = Σ_JΔ_J^wx₁·A_J(f), T_c*g = −Σ_PΔ_P^σy₁·A_P(g), A_J(f) = ∫_{|x−y|≳ℓ(J)}K f dσ (kernel K > 0).
– T_a, T_c* are martingale transforms of x₁, y₁ with multipliers that are *positive* operators of f, g. For p = 2 they are two-weight problems for K > 0 between σ and the measure Σ_J‖Δ_J^wx₁‖²δ_J (respectively w and Σ_P‖Δ_P^σy₁‖²δ_P) on the tree; these should be Sawyer-type problems, and 1.3 should give their tests.
– T_b has a kernel that is constant in the positions inside small cubes; it is of the scalar type of Theorem M in [A], with a fixed frame of monomials.

2.3 *Warning.* The abstract dyadic theorem behind [A] (Theorem M, S4) is false if the size condition is only assumed in a frame that moves with the cube (short argument in Section 4, checked once). So Theorem M of [A] cannot be applied directly to T with the functions 1, x₁; positivity (1.3) must be used.

## 3. SUPERSEDED (level 1): LEVEL 2 REQUEST

(P1) *Positive parts.* From the tests on 1_R, 1_Rg_c, 1_Rh_c deduce the tests for the positive operators A_J, A_P in 2.2. For p = 2 this is: ∫_R(Σ_{P: y∈P⊂R}ℓ(P)^{−n−1}∫_P|x₁−m^w_P|²dw)²dσ(y) ≤ CΘ²∫_R|x₁−m^w_R|²dw. By 1.3 (dual form, p = 2: ∫_R|x₁−y₁|²K dw = T*(1_R(x₁−c))(y)−(y₁−c)T*1_R(y)) it holds for the y ∈ R whose first coordinate is at distance ≤ C(∫_R|x₁−m_R^w|²dw/w(R))^{1/2} from m_R^w. For the other y the term (m_R^w−y₁)T*1_R(y) is not controlled by the right side, and I have only treated special cases (chains of cubes).
(P2) *Stopping.* The component of f along g_c needs a stopping family that is sparse for S ↦ ∫_S|y₁−c_S|^{p′}dσ, but this family is not sparse for σ. How are the two components (constants and g_c) coupled?
(P3) *Quadratic inequality* 2.1 for general trees.
(P4) *Base case for T_b*: the heavy/light argument of [A], 3.4, uses only the growth of σ; here the displacement of the means also enters.

**Request:** the statements (no proofs) of the key lemmas for (P1)–(P3), and the information whether the constructor's answer is "true" or "false".

## 4. The dyadic model with moving frames (supports 2.3; checked once, not needed for Section 1)

Leaves ℓ have weights a_ℓ ≥ 0 and positions ξ_ℓ ∈ ℝ. Let the increments be X_ℓ(P) = a_ℓ^{1/2}(p_{P,S}+q_{P,S}ξ_ℓ) for ℓ ⊂ S, S child of P, with only Σ_{ℓ⊂P}2^{d(ℓ,P)}|X_ℓ(P)|² ≤ Cσ(P) and the tests Σ_{ℓ⊂S}|y^S_ℓ|² ≤ Cσ(S). Then ‖V‖ can be arbitrarily large.
*Construction.* Take L types of cubes. A cube T of type i is first cut into two halves of equal σ-mass, ω_i := ±1 on them. Then follow ordinary generations; in each of them the fraction 2^{−m_{i−1}} of the σ-mass of every cube P goes to one child of type i−1, until only the fraction 1/L is left. The leaves lie below the cubes of type 1, with a = σ there. Let D_i be the largest depth of a leaf below a cube of type i, and choose m_i ≥ D_i one after the other. Put ξ_ℓ := Σ_iλ_iω_i(ℓ) with λ_1 ≪ λ_2 ≪ … ≪ λ_L, and y^S_ℓ := a_ℓ^{1/2}(ξ_ℓ−μ_T)/λ_i if T, of type i, is the smallest marked cube containing S; μ_T := Σ_{k>i}λ_kω_k. Then y^S_ℓ ≈ a_ℓ^{1/2}ω_i(ℓ), so the tests hold; increments occur only at the marked children S of type i, are affine in ξ_ℓ and ≤ Ca_ℓ^{1/2}, and Σ2^{d(ℓ,P)}|X_ℓ(P)|² ≤ C2^{D_i+1}σ(S) ≤ 2Cσ(P). For f := Σ_iω_i: ‖f‖² ≤ Lσ, but Vf(ℓ) ≈ a_ℓ^{1/2}Σ_iω_i² = La_ℓ^{1/2}, so ‖Vf‖² ≥ cL²σ and ‖V‖ ≥ cL^{1/2}. ∎
For R₁ this configuration is excluded, because the terms of order 0 (the variation of x₁ itself against the positive kernel K) would violate the tests.

# LEVEL 2 (30 December 2026, after reading `blind_inputs/n017_B10_level2.md`, md5 ea9842642300f23e86442f173055dcc6)

**The statement is FALSE for every n ≥ 2 and every p ≠ 2.** Both key steps are correct; I use independent digits (no digit is forbidden), because the inequality (5.4) below makes this restriction unnecessary.

## 5. The counterexample

By duality (5.8) let 1 < p < 2. Put α := p′−1 > 1, s := p/2 ∈ (½,1). C denotes constants that depend only on n, p, χ. Notation: k_{a,b}(x,y) = (x₁−y₁)Ω_{a,b}(|x−y|), 0 ≤ Ω_{a,b}(r) ≤ r^{−n−1}, |Ω′_{a,b}(r)| ≤ Cr^{−n−2}. (MZ): a linear operator L: L^p → L^p satisfies all quadratic inequalities with the constant ‖L‖.

**5.1 Digits.** J ≥ 1, K := 4^J, digits d ∈ {±2^i: 0 ≤ i ≤ J}, π(±2^i) := 4^{−i}/(2Z), Z := Σ_{i≤J}4^{−i} ∈ [1,4/3). So π is symmetric, 3/(8K) ≤ π(d) ≤ ½, π(d)^{1/2}|d| ≤ 1, and V := Σπ(d)d² = (J+1)/Z ≥ ¾(J+1).

**Lemma 5.1 (key step 1).** Let β = 0 or β = α, τ ∈ ℝ, D a set of digits. Then Σ_{d∈D}π(d)|d||d−τ|^β ≤ C(Σ_{d∈D}π(d)|d−τ|^{2β})^{1/2}.
*Proof.* Put v_d := π(d)^{1/2}|d−τ|^β. The left side is ≤ Σ_Dv_d, so Σ_Dv_d ≤ C max_Dv_d is enough. β = 0: v_d ~ 2^{−i}. β = α: the digits with |d| ≥ 2|τ| have |d−τ| ~ |d|, v_d ~ 2^{(α−1)i}, a geometric sequence since α > 1; those with |d| ≤ |τ|/2 have v_d ~ |τ|^α2^{−i}, again geometric; at most 4 digits are left. ∎ (For β = 1, τ = 0 all v_d are equal; this is the reason of the failure.)

**5.2 The measures.** Parameters are chosen in the order J, K, M, H, δ. Let r_k := δ^k, let t_1,…,t_K be independent with the law π and let σ be the law of y = (Σ_{k=1}^Kr_kt_k,0,…,0) on the line ℝe₁. A *cylinder* S of generation k (0 ≤ k ≤ K) is the set of the points with given t_1,…,t_k; c_S := Σ_{j≤k}r_jt_j; S_d (d a digit) are its children; σ(S_d) = π(d)σ(S) ≤ ½σ(S). 𝔽_k is generated by t_1,…,t_k, E_k is the conditional expectation, E_S the mean over S. We take δ ≤ 2^{−J−7}/α; then
(5.1) |y₁−c_S| ≤ L_k := Σ_{j>k}r_j2^J ≤ 2^{J+1}r_{k+1} for y ∈ S (L_K = 0), L_{k+1} ≤ r_{k+1}/(64α).
For S of generation k < K and 1 ≤ m ≤ M let x_{S,m} := (c_S,h_{S,m},0,…,0), h_{S,m} := 2^mH2^{J+1}r_{k+1},
w := Σ_{S,m}ω_{S,m}δ_{x_{S,m}}, ω_{S,m} := (ω′_S/M)h_{S,m}^{(n+1)p}, ω′_S := K^{p/2−1}r_{k+1}^{−p}σ(S)^{1−p}.
Both measures are finite and their supports are disjoint.

**5.3 Main part and error.** Let T⁰_{a,b}f(x_{S,m}) := −Ω_{a,b}(h_{S,m})r_{k+1}∫_St_{k+1}f dσ. *One can choose H = H(J,K,M,n,p) and then δ such that ‖T_{a,b}−T⁰_{a,b}‖_{L^p(σ)→L^p(w)} ≤ 1 for all a, b.*
*Proof.* Let e(x_{S,m},y) be the kernel of the difference. By Hölder (σ is a probability) the norm is ≤ Σ_{S,m}ω_{S,m}^{1/p}sup_y|e(x_{S,m},y)|; the number of the terms depends only on J, K, M. Write h = h_{S,m}. If y ∈ S, then ||x−y|−h| ≤ L_k²/(2h) and |c_S−y₁+r_{k+1}t_{k+1}| ≤ L_{k+1}, so |e| ≤ CL_k³h^{−n−3}+L_{k+1}h^{−n−1}, and
ω_{S,m}^{1/p}|e| ≤ ω′_S^{1/p}(CL_k³h^{−2}+L_{k+1}) ≤ σ(S)^{−1/p′}(C2^{J+1}H^{−2}+2^{J+1}δ).
If y ∉ S, then y and S are separated at a generation j ≤ k, different digits differ by at least 1, so |x−y| ≥ |c_S−y₁| ≥ r_j/2 ≥ r_k/2, |e| ≤ (r_k/2)^{−n} and ω_{S,m}^{1/p}|e| ≤ r_{k+1}^{−1}σ(S)^{−1/p′}(2^{M+J+1}Hr_{k+1})^{n+1}2^nr_k^{−n} = C(J,K,M,H,S)δⁿ. Choose first H large, then δ small. ∎
By (MZ) the error and its adjoint satisfy all quadratic tests with the constant 1. So it remains to study T⁰.

**5.4 The tests for T⁰*.** Let G_i = 1_{R_i}ϕ_i, R_i cubes in ℝⁿ, ϕ_i functions of x₁ only (this contains the test functions λ and λ|x₁−c|^{p−2}(x₁−c)). *Then ‖(Σ_i|T⁰*_{a,b}G_i|²)^{1/2}‖_{L^{p′}(σ)} ≤ C2^{J+1}KM^{−1/2}‖(Σ_i|G_i|²)^{1/2}‖_{L^{p′}(w)}.* We fix M ≥ (2^{J+1}K)²; so the constant is ≤ C.
*Proof.* T⁰*G(y) = −Σ_{S∋y}r_{k+1}t_{k+1}(y)Σ_mω_{S,m}Ω_{a,b}(h_{S,m})G(x_{S,m}). For given S the set {m: x_{S,m} ∈ R_i} is an interval of integers (or empty); let m_i(S) be its largest element. Since ω_{S,m}h_{S,m}^{−n−1} = (ω′_S/M)h_{S,m}^{(n+1)(p−1)} grows geometrically in m, the inner sum for G_i is ≤ C(ω′_S/M)|ϕ_i(c_S)|h_{S,m_i(S)}^{(n+1)(p−1)}. Put u_{S,m} := h_{S,m}^{(n+1)(p−1)}(Σ_{i: m_i(S)=m}|ϕ_i(c_S)|²)^{1/2}. By the triangle inequality in ℓ² (over i) and p′ > 2
(Σ_i|T⁰*G_i(y)|²)^{1/2} ≤ CΣ_{S∋y}2^Jr_{k+1}(ω′_S/M)(Σ_mu_{S,m}²)^{1/2}, (Σ_mu²_{S,m})^{1/2} ≤ M^{1/2−1/p′}(Σ_mu_{S,m}^{p′})^{1/p′}.
Since (n+1)(p−1)p′ = (n+1)p, we have Σ_mu_{S,m}^{p′} ≤ (M/ω′_S)𝒢_S with 𝒢_S := Σ_mω_{S,m}(Σ_i|G_i(x_{S,m})|²)^{p′/2}, Σ_S𝒢_S = ‖(Σ|G_i|²)^{1/2}‖^{p′}_{L^{p′}(w)}. So the S-term is ≤ C2^Jr_{k+1}M^{−1/2}ω′_S^{1/p}𝒢_S^{1/p′} ≤ C2^JM^{−1/2}σ(S)^{−1/p′}𝒢_S^{1/p′} (ω′_S^{1/p} ≤ r_{k+1}^{−1}σ(S)^{−1/p′}). For one generation the S are disjoint, and the L^{p′}(σ)-norm of the sum over them is ≤ C2^JM^{−1/2}(Σ_S𝒢_S)^{1/p′}. Sum over the K generations. ∎

**5.5 Reduction of the tests for T⁰.** Since |Ω_{a,b}(h)| ≤ h^{−n−1} and Σ_mω_{S,m}h_{S,m}^{−(n+1)p} = ω′_S, for all families f_i and all a, b

(5.2) ‖(Σ_i|T⁰_{a,b}f_i|²)^{1/2}‖^p_{L^p(w)} ≤ Σ_Sω′_S(Σ_i|r_{k+1}∫_St_{k+1}f_idσ|²)^{p/2} = K^{s−1}Σ_Sσ(S)(Σ_i|E_S(t_{k+1}f_i)|²)^s (S of generation k = 0,…,K−1).

**Lemma 5.2.** Let X_{k+1} ≥ 0 be 𝔽_{k+1}-measurable, k = 0,…,K−1. Then
(5.3) K^{s−1}Σ_kE[(E_kX_{k+1})^s] ≤ C E[(Σ_kX_{k+1})^s].
*Proof.* First let ϱ := p′/2 > 1. We show for 𝔽_{k+1}-measurable X_{k+1} ≥ 0, Y_k := E_kX_{k+1}, Q := Σ_kX_{k+1}:
(5.4) E Q^ϱ ≤ CK^{ϱ−1}Σ_kE Y_k^ϱ.
Let Q_k := Σ_{j≤k}X_j. Then Q^ϱ = Σ_k(Q_{k+1}^ϱ−Q_k^ϱ) ≤ ϱΣ_kX_{k+1}Q_{k+1}^{ϱ−1} ≤ CΣ_kX_{k+1}(Q_k^{ϱ−1}+X_{k+1}^{ϱ−1}), so E Q^ϱ ≤ C E[(Σ_kY_k)Q^{ϱ−1}]+CΣ_kE X_{k+1}^ϱ. As π(d) ≥ 3/(8K), X_{k+1} ≤ (8K/3)Y_k, hence E_kX_{k+1}^ϱ ≤ (3K)^{ϱ−1}Y_k^ϱ. By Hölder and Young E Q^ϱ ≤ C E(Σ_kY_k)^ϱ+CK^{ϱ−1}Σ_kE Y_k^ϱ, and E(Σ_kY_k)^ϱ ≤ K^{ϱ−1}Σ_kE Y_k^ϱ. This is (5.4).
Now (5.3) by duality. Let h_{k+1} := X_{k+1}^{1/2}, N := (Σ_kE(E_kh_{k+1}²)^{p/2})^{1/p} (> 0), u_{k+1} := h_{k+1}(E_kh_{k+1}²)^{p/2−1}/N^{p−1} (0 where E_kh²_{k+1} = 0). Then Σ_kE(E_ku_{k+1}²)^{p′/2} = 1 and Σ_kE h_{k+1}u_{k+1} = N. By Cauchy–Schwarz, Hölder and (5.4) for u²_{k+1}
N ≤ ‖(Σh²_{k+1})^{1/2}‖_p‖(Σu²_{k+1})^{1/2}‖_{p′} ≤ CK^{1/2−1/p′}‖(Σh²_{k+1})^{1/2}‖_p.
Multiply by K^{1/2−1/p} and take the p-th power; 1/2−1/p′+1/2−1/p = 0. ∎

**5.6 The operators 𝒰_e.** For e ∈ ℝ let S_0(e) be the whole cylinder of generation 0; S_{k+1}(e) := the child S_d of S_k(e) with |e−c_{S_d}| < ½r_{k+1}, if it exists (it is unique, since different digits differ by ≥ 1); otherwise the sequence stops. For h ≥ 0 put 𝒰_eh := Σ_k1_{S_k(e)}E_kh = Σ_k⟨h⟩_{S_k(e)}1_{S_k(e)}.

**Lemma 5.3.** For 1 < q < ∞, all e_i ∈ ℝ and h_i ≥ 0: ‖(Σ_i(𝒰_{e_i}h_i)²)^{1/2}‖_{L^q(σ)} ≤ C_q‖(Σ_ih_i²)^{1/2}‖_{L^q(σ)}, C_q depends on q only.
*Proof.* 𝒰_e is self-adjoint, so by duality let q ≥ 2. Let v ≥ 0, ‖v‖_ϱ = 1, ϱ := (q/2)′ (v = 1 if q = 2). It is enough to find V ≥ v, ‖V‖_ϱ ≤ 2, with ∫(𝒰_eh)²V dσ ≤ C_q∫h²V dσ for all e, h. If q = 2 let V := 1. If q > 2 let 1 < s₁ < ϱ, M_{s₁}v := sup_k(E_kv^{s₁})^{1/s₁}, ‖M_{s₁}v‖_ϱ ≤ B‖v‖_ϱ (Doob), V := Σ_{j≥0}(2B)^{−j}M_{s₁}^jv. Then M_{s₁}V ≤ 2BV, so for cylinders S′ ⊂ S
(i) V ≥ cV(S)/σ(S) on S, (ii) V(S′) ≤ σ(S′)^{1−1/s₁}(∫_SV^{s₁}dσ)^{1/s₁} ≤ C(σ(S′)/σ(S))^{1−1/s₁}V(S), V(S) := ∫_SV dσ.
Write S_k = S_k(e), b_k := ⟨h⟩_{S_k}V(S_k)^{1/2}. As σ(S_{k+1}) ≤ ½σ(S_k), (ii) gives with some ε > 0
∫(𝒰_eh)²V dσ ≤ 2Σ_{k≤l}⟨h⟩_{S_k}⟨h⟩_{S_l}V(S_l) ≤ CΣ_{k≤l}2^{−ε(l−k)}b_kb_l ≤ C′Σ_kb_k².
Let A_j := S_j∖S_{j+1} (S_{j+1} := ∅ at the end), a_j² := ∫_{A_j}h²V dσ. By (i) ∫_{S_j}V^{−1}dσ ≤ Cσ(S_j)²/V(S_j) and V(S_j) ≥ cσ(S_j)V(S_k)/σ(S_k) for j ≥ k. So
b_k ≤ Σ_{j≥k}V(S_k)^{1/2}σ(S_k)^{−1}a_j(∫_{S_j}V^{−1}dσ)^{1/2} ≤ CΣ_{j≥k}(σ(S_j)/σ(S_k))^{1/2}a_j ≤ CΣ_{j≥k}2^{−(j−k)/2}a_j, and Σb_k² ≤ CΣa_j² = C∫h²V dσ. ∎

**5.7 The tests for T⁰.** *Lemma 5.4.* Let I be a bounded interval with the end points e₁, e₂, f = 1_Ig, g = 1 or g = g_c. There are 𝔽_{k+1}-measurable functions X_{k+1} ≥ 0, k = 0,…,K−1, with
(a) |E_S(t_{k+1}f)|² ≤ C E_S(X_{k+1}) for all S of generation k; (b) Σ_kX_{k+1} ≤ C(|f|+𝒰_{e₁}|f|+𝒰_{e₂}|f|+𝒰_c|f|)² (without the last term if g = 1).
*Proof.* Call S *cut* if I contains some but not all points of S. Then an end point e lies in the convex hull of S; since L_j < ½r_j, S = S_k(e). At most two children of S are cut. Let ρ_d := ⟨1_I⟩_{S_d}; ρ_d = 1 for the children S_d ⊂ I. By Lemma 5.1 (β = 0) and π(d)^{1/2}|d| ≤ 1 (for the cut children), for every S

(5.5) Σ_dπ(d)|d|ρ_d ≤ C(Σ_dπ(d)ρ_d²)^{1/2} = C(E_S(E_{k+1}1_I)²)^{1/2}.

*g = 1.* If S is not cut, E_S(t_{k+1}f) = 0 by symmetry. So with (5.5) (a) holds for X_{k+1} := (E_{k+1}f)² on the cut S, := 0 on the others. (b): fix y and let S_k = S_k(y) be cut. If S_{k+1}(y) ⊂ I, this happens for one k only, and X_{k+1}(y) = 1 = f(y)². If S_{k+1}(y) is cut, then S_{k+1}(y) = S_{k+1}(e), e ∈ {e₁,e₂}, and the sum of these X_{k+1}(y) is ≤ Σ_e(𝒰_ef(y))². Otherwise X_{k+1}(y) = 0.

*g = g_c.* First let S = S_k(c). Put X_{k+1} := (E_{k+1}|f|)² on S. Let τ := (c−c_S)/r_{k+1}. For all children S_d ≠ S_{k+1}(c) we have |d−τ| ≥ ½, and on S_d |y₁−c| = r_{k+1}|d−τ|(1+ε), |ε| ≤ 2L_{k+1}/r_{k+1} ≤ 1/(32α), so ½ ≤ |g_c|/(r_{k+1}|d−τ|)^α ≤ 2. Lemma 5.1 (β = α) for the children S_d ⊂ I, S_d ≠ S_{k+1}(c), and π(d)^{1/2}|d| ≤ 1 for the at most three others (cut, or S_{k+1}(c)) give |E_S(t_{k+1}f)| ≤ Σ_dπ(d)|d|⟨|f|⟩_{S_d} ≤ C(Σ_dπ(d)⟨|f|⟩²_{S_d})^{1/2}, that is (a).
Now let S ≠ S_k(c), and let j ≤ k be the first generation with S_j(y) ≠ S_j(c) for y ∈ S (this includes the case that S_j(c) does not exist). Then |y₁−c| ≥ ½r_j−L_j ≥ ¼r_j on S, and the diameter of S is ≤ 2L_k ≤ 2^{J+2}δ^{k+1−j}r_j. So g_c has a constant sign on S and |g_c−γ| ≤ η_{k−j}|γ| on S, γ := g_c(y⁰), y⁰ ∈ S, η_i := C₁2^Jδ^{i+1}; we take δ so small that Σ_iη_i ≤ ¼. Hence |E_S(t_{k+1}f)| ≤ |γ||E_S(t_{k+1}1_I)|+η_{k−j}|γ|Σ_dπ(d)|d|ρ_d. The first term is 0 if S is not cut. By (5.5) and |f| ≥ ¾|γ|1_I on S, (a) holds with X_{k+1} := (1_{S cut}+η²_{k−j})(E_{k+1}|f|)².
(b): fix y; let j be the first generation with S_j(y) ≠ S_j(c). For k+1 < j, X_{k+1}(y) = (1_{S_{k+1}(c)}E_{k+1}|f|)²(y); the sum is ≤ (𝒰_c|f|(y))². For k+1 ≥ j let S′ = S_{k+1}(y). If S′∩I = ∅, X_{k+1}(y) = 0. If S′ is cut, S′ = S_{k+1}(e), and the sum over these k is ≤ 2Σ_e(𝒰_e|f|(y))². If S′ ⊂ I, then E_{k+1}|f|(y) ≤ 2|f(y)|; the factor in front is 1 for k+1 = j and for the one k with S_k(y) cut, and η²_{k−j} besides; the sum is ≤ C|f(y)|². ∎

*Conclusion.* Let R_i be cubes and f_i = λ_i1_{R_i}g_i a family of test functions; on supp σ, 1_{R_i} = 1_{I_i}. Let X^i_{k+1} be the functions of Lemma 5.4 for 1_{I_i}g_i. By (5.2), (a), (5.3) for X_{k+1} := Σ_i|λ_i|²X^i_{k+1}, (b) and Lemma 5.3 with q = p (applied to the four families)
‖(Σ_i|T⁰_{a,b}f_i|²)^{1/2}‖^p_{L^p(w)} ≤ C E[(Σ_kX_{k+1})^{p/2}] ≤ C‖(Σ_i|f_i|²)^{1/2}‖^p_{L^p(σ)}, C = C(n,p,χ), for all a, b, J.

**5.8 The norm, and the end of the proof.** *Norm.* All h_{S,m} lie in a finite set; let 2a ≤ min h_{S,m}, b ≥ 2max h_{S,m}, so Ω_{a,b}(h_{S,m}) = h_{S,m}^{−n−1}. Let f := Σ_{k=1}^Kt_k. By independence and symmetry ‖f‖_{L^p(σ)} ≤ ‖f‖_{L²(σ)} = (KV)^{1/2} and E_S(t_{k+1}f) = V for S of generation k. So (5.2) is an equality for this f and
‖T⁰_{a,b}f‖^p_{L^p(w)} = K^{p/2−1}Σ_{k<K}Σ_Sσ(S)V^p = K^{p/2}V^p, ‖T⁰_{a,b}‖ ≥ K^{1/2}V/(KV)^{1/2} = V^{1/2}.
Hence sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≥ (¾(J+1))^{1/2}−1.
*Summary for 1 < p < 2.* For every J there are finite measures σ_J, w_J with compact disjoint supports for which all tests of B10 (for T_{a,b} and for T*_{a,b}) hold with a constant C(n,p,χ), uniformly in a, b and J (5.3, 5.4, 5.7), while sup_{a,b}‖T_{a,b}‖ ≥ cJ^{1/2}−1.
*One pair.* The gluing argument 1.3 of my report on B4 applies word for word: translate the J-th pair by z_J, |z_J| → ∞ fast enough; the kernels, the cubes and the classes {λ, λg_c}, {λ, λh_c} are invariant under translations, and the interaction between different pairs has norm ≤ 1. The sum is a pair (σ,w) of locally finite measures without common point masses for which all tests hold and sup_{a,b}‖T_{a,b}‖ = ∞.
*p > 2.* Let (σ,w) be the pair for the exponent p′ < 2 and consider (σ̃,w̃) := (w,σ) with the exponent p. Since k_{a,b}(y,x) = −k_{a,b}(x,y), the operator T_{a,b}: L^p(σ̃) → L^p(w̃) is −1 times the adjoint of T_{a,b}: L^{p′}(σ) → L^{p′}(w). The tests for (σ̃,w̃,p) on λ, λ|y₁−c|^{p′−2}(y₁−c) are the dual tests of (σ,w,p′), and conversely. So all tests hold and the norms are unbounded.

**B10 is refuted** for all n ≥ 2, 1 < p < ∞, p ≠ 2. ∎

**5.9 Remarks.**
1. *Mechanism.* On one cylinder the functional f ↦ ∫(y₁−c_S)f dσ sees J+1 scales of equal L²-size. A test function |y₁−c|^{p′−2}(y₁−c), p ≠ 2, or a constant, is large on essentially one of these scales (Lemma 5.1), the function y₁−c_S on all of them. The K = 4^J generations turn the L^p-norm into an L²-norm.
2. The same proof shows that the quadratic tests on the functions λ(y₁−c) fail for this pair (take λ_S1_S(y₁−c_S), λ_S := 1/r_{k+1}, for all S), so adding them would exclude this example. For p = 2, β = α = 1 is not allowed in Lemma 5.1, and the example disappears.
3. *Key steps of the level 2 sheet:* both are correct. In step 2 the restriction "a digit that has been used too often is forbidden" can be dropped (Lemma 5.2).
4. *Correction of level 1.* My expectation "TRUE" was wrong. The inequality 2.1 is false in general trees: with f_S := 1_St_{k+1} (1 < p < 2) it would, together with the quadratic tests on the functions g_{c_S}, give K^{1/2}V ≤ C(KV)^{1/2}, which is false for large J (for p > 2 the dual inequality fails). I had tested it only on chains of cubes. So the questions (P1)–(P4) are pointless in the stated generality. Parts 1.1–1.3 are not affected.
5. *Numerical sanity check (not part of the proof).* The best constant (squared) in Lemma 5.1 over intervals D of digits and a grid of τ, for J = 2, 4, 8, 16, 32: β = 0: 1.8 … 2.25; β = 1.667: 2.0, 2.7, 4.6, 5.5, 5.6 (bounded); β = 1: 2.3, 3.8, 6.8, 12.8, 24.8 (grows like J). The constants in Lemma 5.4 (a), (b) stayed ≤ 3.6 and ≤ 1.0 for random intervals and centres on trees with J ≤ 4, K ≤ 5, p = 1.3, 1.6, 1.8.
