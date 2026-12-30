Curated by Paata Ivanisvili

# N017, Part B4: one Riesz transform, p ≠ 2: tests on polynomials never suffice; p = 2: tests on indicators alone do not suffice

Constructor A. Wednesday 30 December 2026. Self-contained (nothing from the other parts is used in the proofs). [B3] = `constructor_B3.md`.

## B4.0. Claims

n ≥ 2, N = n+1, R₁ = the Riesz transform with the kernel k(x,y) = (x₁−y₁)|x−y|^{−n−1} (constant factor 1), T_{a,b} its smooth truncations with the kernels χ(|x−y|/a)χ(b/|x−y|)k(x,y), 0 < a < b < ∞, χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞). 1 < p < ∞, 1/p+1/p′ = 1. For a set 𝒢 of functions g on ℝⁿ the *quadratic tests on 1_Rg, g ∈ 𝒢* for an operator T: L^p(σ) → L^p(w) are the inequalities
  ‖(Σ_i|T(1_{R_i}g_i)|²)^{1/2}‖_{L^p(w)} ≤ C‖(Σ_i|1_{R_i}g_i|²)^{1/2}‖_{L^p(σ)} for all finite families of cubes R_i and g_i ∈ 𝒢 (𝒢 closed under multiplication by constants). (0.1)
They are necessary for boundedness (Marcinkiewicz–Zygmund). 𝒫_m = polynomials in n variables of degree ≤ m, complex coefficients. By [B3], Theorem B8, for p = 2 the tests on 1_Rg, g ∈ span{1,x₁}, for T_{a,b} and T*_{a,b} characterize the boundedness of R₁ for all pairs of measures.

> **Theorem B10.** Let n ≥ 2 and p ≠ 2. There are measures σ, w (locally finite sums of point masses, without common points) with the following properties.
> (a) For every m ≥ 0 the quadratic tests (0.1) on 1_Rq, q ∈ 𝒫_m, hold for T_{a,b} from L^p(σ) to L^p(w), and for T*_{a,b} from L^{p′}(w) to L^{p′}(σ), with constants C(n,p,m) that do not depend on a, b.
> (b) The quadratic A_p condition with absolute values holds: (0.1) and its dual hold with g = 1 and with |k(x,y)| in place of k_{a,b}(x,y).
> (c) sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} = ∞.

So for p ≠ 2 the analogue of Theorem B8 of [B3] is false, also with polynomials of an arbitrary fixed degree. For non-degenerate kernels (for example the vector of all Riesz transforms) the tests on 1_R suffice for all p (Part A, Theorem 2). So for one Riesz transform the exponents p = 2 and p ≠ 2 behave differently.

> **Proposition B11.** Let n ≥ 2, p = 2. There are σ, w as above such that for all m the tests on 1_Rq, q ∈ 𝒫_m, hold for T_{a,b}, and the tests on 1_R hold for T*_{a,b}, with constants C(n,m), but sup‖T_{a,b}‖_{L²(σ)→L²(w)} = ∞. So in Theorem B8 the functions (x₁−c)1_R cannot be omitted, not even for one of the two operators.

*Idea.* If w lives on the axis ℝe₂ and σ on the axis ℝe₁, then k = −y₁|x−y|^{−n−1}, and for |x| ≥ 2 ≥ 2|y| this is ≈ −y₁|x|^{−n−1}: R₁ has rank one up to constants, and its norm is ‖y₁‖_{L^{p′}(σ)}‖|x|^{−N}‖_{L^p(w)}. The extremal function is |y₁|^{p′−2}y₁, which is not a polynomial if p ≠ 2. On a measure for which all scales of y₁ contribute equally to ‖y₁‖_{L^{p′}(σ)} every polynomial lives on boundedly many scales and does not see the norm.

## B4.1. A lemma on exponential polynomials

**Lemma 1.** *Let λ₀, …, λ_m be different real numbers, all ≠ 0. There is C such that Σ_{k∈I}|v_k| ≤ C(Σ_{k∈I}|v_k|²)^{1/2} for all finite intervals I ⊂ ℤ and all sequences v_k = Σ_ic_i2^{λ_ik}, c_i ∈ ℂ.*

*Proof.* Let 𝒱 be the space of these sequences. An element of 𝒱 is determined by its values at m+1 consecutive integers (Vandermonde), and 𝒱 is invariant under shifts. Let v⁺, v⁻ be the parts of v with λ_i > 0 and with λ_i < 0, λ = min|λ_i|. All norms on 𝒱 are equivalent. So with a constant that does not depend on the integers a, b (shift invariance)
  |v⁺_k| ≤ C2^{−λ(b−k)}max_{b−m≤l≤b}|v_l| (k ≤ b), |v⁻_k| ≤ C2^{−λ(k−a)}max_{a≤l≤a+m}|v_l| (k ≥ a).
Let I = [a,b]. If b−a < m, use the Cauchy–Schwarz inequality. If b−a ≥ m, sum these two inequalities over k ∈ I: Σ_I|v_k| ≤ Cmax_I|v_l|. ∎

## B4.2. The building block, p > 2

Let p > 2 (so 0 < p′−1 < 1), K ≥ 1 an integer, M = ⌈K^{p/2}⌉, and
  σ = Σ_{k=1}^Kσ_kδ_{2^{−k}e₁}, σ_k = K^{−1}2^{kp′}; w = Σ_{j=1}^Mw_jδ_{2^je₂}, w_j = 2^{jNp}. (2.1)
For x = 2^je₂, y = 2^{−k}e₁ we have k(x,y) = −2^{−k}(4^j+4^{−k})^{−N/2}, that is
  −k(x,y) = θ_{jk}2^{−k}2^{−jN}, (17/16)^{−N/2} ≤ θ_{jk} ≤ 1. (2.2)

**Lemma 2.** *For these σ, w the quadratic tests on 1_Rq, q ∈ 𝒫_m, hold for every operator with a kernel k̃, |k̃| ≤ |k|, and for its adjoint, with C = C(n,p,m); and ‖R₁‖_{L^p(σ)→L^p(w)} ≥ c(n)K^{1/2}.*

*Proof.* A cube meets each axis in an interval.
*Tests for T.* Let f_i = 1_{S_i}q_i, I_i = {k : 2^{−k}e₁ ∈ S_i}, an interval of integers, h_k² = Σ_i|f_i(2^{−k}e₁)|². By (2.2) |Tf_i(2^je₂)| ≤ 2^{−jN}Σ_{k∈I_i}2^{−k}|q_i(2^{−k}e₁)|σ_k = 2^{−jN}K^{−1}Σ_{k∈I_i}|v_k|, v_k = 2^{k(p′−1)}q_i(2^{−k}e₁). v is an exponential polynomial with the exponents p′−1−l, 0 ≤ l ≤ m, which are ≠ 0 because 0 < p′−1 < 1. By Lemma 1
  Σ_i|Tf_i(2^je₂)|² ≤ C4^{−jN}K^{−2}Σ_k(2^{k(p′−1)}h_k)².
Since Σ_jw_j2^{−jNp} = M, and by Hölder's inequality on K terms, the left side of (0.1) is at most
  CM^{1/p}K^{−1}K^{1/2−1/p}(Σ_k(2^{k(p′−1)}h_k)^p)^{1/p} = CM^{1/p}K^{−1/2}(Σ_kσ_kh_k^p)^{1/p} ≤ C‖(Σ_i|f_i|²)^{1/2}‖_{L^p(σ)};
here (p′−1)p = p′ and M^{1/p} ≤ CK^{1/2} were used.
*Tests for T\*.* Let g_i = 1_{R_i}q_i, I_i = {j : 2^je₂ ∈ R_i}, h_j² = Σ_i|g_i(2^je₂)|². Then |T*g_i(2^{−k}e₁)| ≤ 2^{−k}Σ_{j∈I_i}2^{−jN}|q_i(2^je₂)|w_j = 2^{−k}Σ_{j∈I_i}|v_j|, v_j = 2^{jN(p−1)}q_i(2^je₂), with the exponents N(p−1)+l > 0. By Lemma 1 Σ_i|T*g_i(2^{−k}e₁)|² ≤ C4^{−k}Σ_j(2^{jN(p−1)}h_j)². As Σ_kσ_k2^{−kp′} = 1 and p′ < 2,
  ‖(Σ_i|T*g_i|²)^{1/2}‖_{L^{p′}(σ)} ≤ C(Σ_j(2^{jN(p−1)}h_j)²)^{1/2} ≤ C(Σ_j(2^{jN(p−1)}h_j)^{p′})^{1/p′} = C(Σ_jw_jh_j^{p′})^{1/p′}, since (p−1)p′ = p.
*Norm.* For f(2^{−k}e₁) = 2^{−k(p′−1)}, ‖f‖^p_{L^p(σ)} = Σσ_k2^{−kp′} = 1 and |R₁f(2^je₂)| ≥ c2^{−jN}Σ_k2^{−kp′}σ_k = c2^{−jN}; so ‖R₁f‖_{L^p(w)} ≥ cM^{1/p} ≥ cK^{1/2}. ∎

## B4.3. Proof of Theorem B10

*p > 2.* For l = 1, 2, … let (σ^l,w^l) be the pair (2.1) with K = 4^l, translated by z_l ∈ ℝⁿ. The total masses do not depend on z_l. Choose |z_l| → ∞ inductively so fast that the distance D_{l,l′} of the l-th and the l′-th configuration satisfies
  Σ_{l≠l′}D_{l,l′}^{−n}σ^l(ℝⁿ)^{1/p′}w^{l′}(ℝⁿ)^{1/p} ≤ 1, D_{l,l'} ≥ 1.
Let σ = Σσ^l, w = Σw^l. By Hölder's inequality the positive operator with the kernel |k(x,y)|, x in the l′-th and y in the l-th configuration, l ≠ l′, has norm ≤ 1; so it satisfies (0.1) and its dual for all functions (Minkowski's inequality in ℓ²). The remaining part of T_{a,b} is the direct sum of its restrictions to the configurations. The restriction of 1_Rq to the l-th configuration is, after the translation, again of this form with a polynomial of the same degree; so (0.1) follows from Lemma 2, taking p-th powers and summing over l. Since |k_{a,b}| ≤ |k|, this proves (a), and also (b) (q = 1). If a ≤ 1 and b ≥ 2^{M_l+2}, then T_{a,b} coincides with R₁ on the l-th configuration, because there 2 ≤ |x−y| ≤ 2^{M_l+1}. So ‖T_{a,b}‖ ≥ c2^l for such a, b; this is (c).

*p < 2.* The kernel of T*_{a,b} is k_{a,b}(x,y) = −k_{a,b}(y,x) as a function of (y,x). So T*_{a,b}: L^{p′}(w) → L^{p′}(σ) is −T_{a,b} with the measures exchanged. Take the measures for p′ > 2 and exchange them. ∎

*Remarks.* 1. The same proof works for test functions 1_Eq, where E is a union of at most m cubes, or the difference of two such unions. 2. In (2.1) the L^p-average of the functions does not matter, only Σ_k|F_k| ≤ C(ΣF_k²)^{1/2} for F_k = 2^{k(p′−1)}f(2^{−k}e₁). The function f = |y₁|^{p′−2}y₁ gives F_k = 1 and shows the norm. 3. The same example works for every kernel (x₁−y₁)K(x,y) with K(x,y) ≈ |x−y|^{−n−1}.

## B4.4. Proof of Proposition B11

Let p = 2, K ≥ 1, σ = Σ_{j=1}^KK^{−1}4^{jN}δ_{2^je₂}, w = Σ_{k=1}^K4^kδ_{2^{−k}e₁}. Now k(x,y) = θ_{jk}2^{−k}2^{−jN} for x = 2^{−k}e₁, y = 2^je₂.
*Tests for T on 1_Sq:* |T(1_Sq)(2^{−k}e₁)| ≤ 2^{−k}K^{−1}Σ_{j∈I}2^{jN}|q(2^je₂)|; by Lemma 1 (exponents N+l > 0) and Σ_kw_k4^{−k} = K the square of the norm is ≤ CK·K^{−2}Σ_{j∈I}4^{jN}|q(2^je₂)|² = C‖1_Sq‖²_{L²(σ)}.
*Tests for T\* on 1_R:* |T*1_R(2^je₂)| ≤ 2^{−jN}Σ_{k∈I}2^k; Σ_jσ_j4^{−jN} = 1 and Lemma 1 give ‖T*1_R‖² ≤ CΣ_{k∈I}4^k = Cw(R).
*Norm:* for g(2^{−k}e₁) = 2^{−k}, ‖g‖² = K and T*g(2^je₂) ≥ c2^{−jN}K, so ‖T*g‖ ≥ cK = cK^{1/2}‖g‖.
The superposition of such pairs for K = 4^l is made as in B4.3. ∎

## B4.5. What this means

(1) For p ≠ 2 a criterion for one Riesz transform needs other test functions. The example suggests the functions 1_R and 1_R|y₁−c|^{p′−2}(y₁−c), c ∈ ℝ, for T and 1_R, 1_R|x₁−c|^{p−2}(x₁−c) for T*. For the Poisson integral, which is the case that w or σ lives on a hyperplane {x₁ = const}, this is a theorem of Sawyer (Trans. Amer. Math. Soc. 308 (1988)): his dual test function is t^{p−1}1. Whether these tests suffice for two arbitrary measures is not claimed here.
(2) For p = 2 the example of Proposition B11 is the Poisson integral with the dual test function 1 instead of t.

## B4.6. Ledger

| Claim | Status |
|---|---|
| Lemma 1, Lemma 2 | proved |
| Theorem B10, Proposition B11 | proved |
| B4.5 (1): the right test functions for p ≠ 2 | heuristic (proved only in the direction "necessary") |

*Points to attack.* (1) Lemma 1: uniformity of the constant in I. (2) Lemma 2: the exponents p′−1−l ≠ 0 (this is where p ≠ 2 enters; for p = 2, l = 1 gives 0) and the powers of K. (3) B4.3: the superposition for all m at the same time (the constants depend on m, the measures do not).
