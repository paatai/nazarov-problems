Curated by Paata Ivanisvili

# N017, Part B14: consequences of Theorem B24: a dichotomy for kernels of constant sign whose zeros are of power type or regular flat zeros (all p; for n ≥ 3 a real kernel with finitely many zeros has a constant sign), and one Riesz transform for all p for pairs of measures with finitely many changes of sign

Constructor A. Wednesday 30 December 2026. [B5] = `constructor_B5_v2.md` (Theorem B12), [B12] = `constructor_B12_v2.md` (Theorem B23), [B13] = `constructor_B13_v2.md` (Proposition 1, proof of Theorem B24). Everything else is proved here. *Second version* after the hostile audit (first version valid): title, credit for hyperplanes, better constant and weaker hypothesis in Theorem B27; new: Proposition B29 (found by the auditor) and Proposition B30 (local tests).

## B14.0. Claims

n ≥ 2, 1 < p < ∞, σ, w arbitrary locally finite positive Borel measures on ℝⁿ (common point masses allowed). Ω: S^{n−1} → ℝ is continuous, Ω ≢ 0, k(x,y) = Ω(z/|z|)|z|^{−n}, z = x−y ≠ 0, k(x,x) := 0; T_{a,b}, 0 < a < b, are the smooth truncations as in [B5], T = {T_{a,b}}. "T is bounded" means sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} < ∞. If Ω ≥ 0, this is the boundedness of the positive operator with the kernel k.

**Two kinds of zeros.** A zero θ₀ of Ω is *of power type* if there are a neighbourhood U of θ₀ in S^{n−1}, linear maps L₁, …, L_r ≠ 0 from ℝⁿ to Euclidean spaces with L_jθ₀ = 0, and real numbers m₁, …, m_r > 0 with
  c(|L₁θ|^{m₁}+…+|L_rθ|^{m_r}) ≤ |Ω(θ)| ≤ C(|L₁θ|^{m₁}+…+|L_rθ|^{m_r}), θ ∈ U. (P)
It is a *regular flat zero* if it satisfies the condition (F) of [B5]: on one side of θ₀ on some great circle log|Ω| differs by a bounded function from a concave function f(t), t the angle to θ₀, with f(t)/log(1/t) → −∞. Examples: |Ω| ≍ |θ−θ₀|^m near θ₀ (r = 1, L₁ the projection onto θ₀^⊥); in suitable linear coordinates |Ω| ≍ u₁²+u₂⁴; |Ω| = exp(−|θ−θ₀|^{−α}) is a regular flat zero. No condition is made at −θ₀.

> **Theorem B25.** Let Ω ≥ 0 or Ω ≤ 0.
> (a) If all zeros of Ω are of power type, there are finitely many pairs (L_i,m_i), i ≤ s, such that for every p and for ALL pairs σ, w: T is bounded from L^p(σ) to L^p(w) if and only if for all cubes R, all i and all points c
>   ‖T1_R‖_{L^p(w)} ≤ Cσ(R)^{1/p}, ‖T(1_R|L_i(y−c)|^{m_i(p′−1)})‖_{L^p(w)} ≤ C(∫_R|L_i(y−c)|^{m_ip′}dσ)^{1/p}, (0.1)
>   ‖T*1_R‖_{L^{p′}(σ)} ≤ Cw(R)^{1/p′}, ‖T*(1_R|L_i(x−c)|^{m_i(p−1)})‖_{L^{p′}(σ)} ≤ C(∫_R|L_i(x−c)|^{m_ip}dw)^{1/p′}. (0.2)
> One cube at a time is enough, for every p.
> (b) If one zero of Ω is a regular flat zero, then for every p and every D the quadratic tests on 1_Rq, deg q ≤ D, for T and T* do not imply that T is bounded.

> **Corollary B26 (isolated zeros, n ≥ 3).** Let n ≥ 3 and let Ω be real and continuous with finitely many zeros. Then Ω does not change its sign. So if every zero is of power type or a regular flat zero, exactly one of the cases (a), (b) of Theorem B25 occurs. If in addition Ω ∈ C^∞(S^{n−1}) and p = 2, then *tests on polynomials decide for T if and only if Ω has no flat zero.* The same holds for n = 2 if Ω does not change its sign.

> **Theorem B27 (finitely many changes of sign).** Let Ω be real, and let all zeros of |Ω| be of power type (for example one Riesz transform R_i: Ω(θ) = θ_i). Suppose that there is a Borel partition ℝⁿ = E₁∪…∪E_d such that for x ∈ E_l the sign of k(x,y) depends only on y: there are Borel functions s_l: ℝⁿ → {1,−1} with s_l(y)k(x,y) ≥ 0 for w×σ-almost all (x,y) ∈ E_l×ℝⁿ, l = 1, …, d. Then for every p
>   T is bounded ⟺ |T| is bounded ⟺ |T| satisfies the tests (0.1), (0.2),
> where |T| is the operator with the kernel |k|; ‖T‖ ≤ ‖|T|‖ ≤ d^{1/p}‖T‖. The same holds with a partition of the y-space and the constant d^{1/p′}.

> **Corollary B28 (one Riesz transform on hyperplanes, all p).** Let w live on finitely many hyperplanes {x_i = ξ_1}, …, {x_i = ξ_N} and let σ be arbitrary (or conversely). Then for every 1 < p < ∞ the Riesz transform R_i is bounded from L^p(σ) to L^p(w) if and only if for all cubes R and c ∈ ℝ
>   ∫_R(∫_R|x_i−y_i||x−y|^{−n−1}φ(y)dσ(y))^pdw(x) ≤ C∫_Rφ^pdσ for φ = 1 and φ = |y_i−c|^{p′−1},
> and the dual inequalities hold for the functions 1_R and 1_R|x_i−c|^{p−1}. The same is true if supp w ⊂ {x_i ≥ 0}, supp σ ⊂ {y_i ≤ 0}.

*Remark (credit).* For measures w on hyperplanes this is a consequence of Sawyer's theorem on the Poisson integral (Trans. Amer. Math. Soc. 308 (1988), Theorem 2). If w lives on {x_i = ξ}, then on each side of the hyperplane R_i is ±c_n times the adjoint Poisson operator of ℝ^{n+1}_+ for a measure on an (n−1)-plane of ℝⁿ and a measure on an n-dimensional half-space with t = |y_i−ξ|; his criterion uses only 1_R (for T*) and 1_R|y_i−ξ|^{p′−1} (for T). Several hyperplanes: split w. New, as far as we know, are Theorem B27 and the case of two measures in opposite half-spaces.

> **Proposition B29 (p = 2, isolated zeros of finite type; found by the hostile auditor).** Let Ω ∈ C^∞(S^{n−1}), Ω ≥ 0, have finitely many zeros θ_i, and Ω ≥ c|θ−θ_i|^{N_i} near θ_i for some N_i (automatic if Ω is real-analytic). Let for every i either Ω(−θ_i) > 0 or Ω(−θ) ≍ Ω(θ) near θ_i. Then the hypothesis (H) of [B12] holds. So for p = 2 T is bounded if and only if T and T* satisfy the tests on the functions 1_R|q|, q polynomials of a degree ≤ D(Ω).

This covers zeros that are not of power type, for example |Ω| ≍ (u₁−u₂²)²+u₂⁶, u ∈ θ₀^⊥, n = 3.

> **Proposition B30 (local tests).** Let L ≠ 0 be a linear map from ℝⁿ to a Euclidean space, m > 0, and k(x,y) ≍ |L(x−y)|^m|x−y|^{−n−m}, k ≥ 0, for all x ≠ y. Then T is bounded from L^p(σ) to L^p(w), 1 < p < ∞, if and only if for all cubes R and points c
>   ‖1_RT(1_Rφ)‖_{L^p(w)} ≤ C‖1_Rφ‖_{L^p(σ)} for φ = 1 and φ = |L(y−c)|^{m(p′−1)},
>   ‖1_RT*(1_Rψ)‖_{L^{p′}(σ)} ≤ C‖1_Rψ‖_{L^{p′}(w)} for ψ = 1 and ψ = |L(x−c)|^{m(p−1)}.
> In particular this holds for |R_i|, the operator with the kernel |x_i−y_i||x−y|^{−n−1}: the output is needed only on the tested cube.

For p ≠ 2 and arbitrary pairs of measures the natural tests for R_i itself, on 1_R and 1_R|y_i−c|^{p′−2}(y_i−c) and their duals, are not enough (`constructor_B10_v3.md`, Corollary of Theorem B21). In the examples the numbers x_i, x ∈ supp w, and y_i, y ∈ supp σ, separate each other without any bound on the number of changes. Corollary B28 shows that this is no accident: with a bounded number of changes of sign a criterion with single cubes exists for every p.

## B14.1. Proof of Theorem B25

**(a)** Let Ω ≥ 0. The set Z of the zeros is compact. Choose for every θ₀ ∈ Z an open neighbourhood U with (P), and a smaller open neighbourhood U″ whose closure lies in U. Finitely many U″ cover Z; for each of them we have its pairs (L_j,m_j). This gives a finite list (U_i,U′_i,L_i,m_i), i = 1, …, s, with U_i open, U′_i = closure of U″ compact, U′_i ⊂ U_i, and
  Ω(θ) ≥ c|L_iθ|^{m_i} on U_i. (1.1)
On the compact complement of ⋃U″ Ω has a positive minimum; let U₀ be an open neighbourhood of this complement U′₀ on which Ω ≥ c > 0, L₀ := 0, m₀ := 0, |·|⁰ := 1. By (P), summed over the pairs that belong to one neighbourhood,
  Ω(θ) ≤ CΣ_{i≥0 : θ∈U′_i}|L_iθ|^{m_i} for all θ ∈ S^{n−1}. (1.2)
*Necessity* of (0.1), (0.2) is trivial, since (p′−1)p = p′. *Sufficiency.* This is the proof of Theorem B24 in [B13], B13.2, with (1.1), (1.2) in place of (H). We repeat the two places where the hypothesis is used. Let 𝒟^α be the 3ⁿ shifted dyadic systems, x ≠ y, P ∈ 𝒟^α with x, y ∈ P and |x−y|_∞ ≤ ℓ(P) ≤ 6|x−y|_∞, and let A ∋ x, B ∋ y be the subcubes of P of side 2^{−M}ℓ(P). Call (P;A,B) *i-admissible* if (x′−y′)/|x′−y′| ∈ U_i and |x′−y′| ≥ ℓ(P)/12 for all x′ ∈ A, y′ ∈ B. If M is large (depending on n and on the distances of U′_i to the complements of U_i), then (P;A,B) is i-admissible for every i ≥ 0 with (x−y)/|x−y| ∈ U′_i. For i ≥ 0 and each pair of positions of A, B in P let T₀ be the positive dyadic operator with the kernel
  Σ_Pκ_P1_{A_P}(x)1_{B_P}(y)|L_ix−L_iy|^{m_i}, κ_P = ℓ(P)^{−n−m_i} if (P;A_P,B_P) is i-admissible, κ_P = 0 otherwise.
(1) *The kernel of T₀ is at most Ck:* if x′ ∈ A_P, y′ ∈ B_P and κ_P ≠ 0, then by (1.1) k(x′,y′) ≥ c|x′−y′|^{−n−m_i}|L_i(x′−y′)|^{m_i} ≥ cκ_P|L_ix′−L_iy′|^{m_i}, and for given x′, y′ at most C cubes P ∈ 𝒟^α occur. (2) *k is at most C times the sum of the kernels of these finitely many operators:* by (1.2) k(x,y) ≤ CΣ_i|x−y|^{−n−m_i}|L_i(x−y)|^{m_i}, the sum over the i with (x−y)/|x−y| ∈ U′_i, and for each of these i the cube P above is i-admissible. By (1) all T₀ inherit the tests (0.1), (0.2) (all kernels are ≥ 0). These are the hypotheses (t1)–(t2*) of [B13], Proposition 1, with X = Y = L_i, μ₀ = m_i, c replaced by L_ic. In (t2), (t2*) all points c of the Euclidean space E occur; but we may take E = L_i(ℝⁿ), since only values of L_i and their medians enter. So ‖T₀‖ ≤ C, and by (2) T is bounded. ∎

**(b)** This is [B5], Theorem B12; it needs only the values of Ω on one side of θ₀ on a great circle. ∎

**Proof of Corollary B26.** For n ≥ 3 the sphere S^{n−1} without finitely many points is connected; so Ω has a constant sign there. Cases (a), (b) exclude each other: if (P) holds at θ₀, then on every great circle through θ₀, with the direction e, either L_je = 0 for all j, and then Ω = 0 on a whole arc (excluded for isolated zeros), or |Ω| ≥ ct^m for small t, m = min{m_j : L_je ≠ 0}, so log|Ω| ≥ −m log(1/t)−C and (F) fails. Let Ω ∈ C^∞, Ω ≥ 0 and p = 2. In (P) we may omit every j for which L_j is a linear combination of the L_l with m_l < m_j (that is, ⋂_{m_l<m_j}ker L_l ⊂ ker L_j), because then |L_jθ|^{m_j} ≤ CΣ|L_lθ|^{m_j} ≤ CΣ|L_lθ|^{m_l}, the sums over these l. For each remaining j there is a vector e with L_je ≠ 0 and L_le = 0 for all l with m_l < m_j; we may take e ⊥ θ₀, since L_lθ₀ = 0 for all l. On the great circle through θ₀ in the direction e the smooth function t ↦ Ω(cos t θ₀+sin t e) is ≥ 0 and ≍ |t|^{m_j} for small |t|; hence m_j is an even integer. So for p = 2 all functions |L_i(y−c)|^{m_i}, |L_i(x−c)|^{m_i} in (0.1), (0.2) are polynomials, and tests on polynomials decide in case (a). In case (b) they do not. For n = 2 the same proof applies, if Ω has a constant sign. ∎

## B14.2. Proof of Theorem B27 and Corollary B28

For f ≥ 0, w-almost every x ∈ E_l and 0 < a < b
  ∫|k_{a,b}(x,y)|f(y)dσ(y) = T_{a,b}(s_lf)(x), |s_lf| = f,
because the cut-offs do not change signs. So the p-th power of the L^p(w)-norm of the left side is Σ_l∫_{E_l}|T_{a,b}(s_lf)|^pdw ≤ d‖T_{a,b}‖^p‖f‖^p. Let a → 0, b → ∞ (monotone convergence): ‖|T|‖ ≤ d^{1/p}sup‖T_{a,b}‖. The inequality ‖T_{a,b}‖ ≤ ‖|T|‖ is clear. |T| has the kernel |Ω|(z/|z|)|z|^{−n}, and Theorem B25 (a) applies to |Ω|. For a partition of the y-space use T*. ∎

*Corollary B28.* Let ξ_1 < … < ξ_N. Take E_j = {x_i = ξ_j}, 1 ≤ j ≤ N; the rest of ℝⁿ is a w-null set and may be added to E₁. For x ∈ E_j (w-almost everywhere) the sign of x_i−y_i is s_j(y) = 1 if y_i ≤ ξ_j and −1 if y_i > ξ_j. The zeros of |θ_i| are the points of the hyperplane θ_i = 0; they are of power type with L₁θ = θ_i, m₁ = 1. So Theorem B27 with d = N and Proposition B30 for |R_i| give the claim. If the roles are exchanged, use T*. For supp w ⊂ {x_i ≥ 0}, supp σ ⊂ {y_i ≤ 0} the kernel is ≥ 0 almost everywhere, d = 1 suffices. ∎

**Proof of Proposition B29** (the auditor's proof, checked by the constructor). Let g(u) = Ω((θ_i+u)/|θ_i+u|), u ∈ θ_i^⊥, N = N_i, P the Taylor polynomial of g at 0 of degree N. Then |g−P| ≤ C|u|^{N+1} ≤ ½g for |u| ≤ r, r ≤ 1 small. Take an integer K with 2K > N and Q = P+A|u|^{2K}. For |u| ≤ r we have Q ≍ g, since |u|^{2K} ≤ |u|^N ≤ Cg. For |u| ≥ r |P(u)| ≤ C_r|u|^{2K}, so Q > 0 if A > C_r. Hence G_i(z) = (z·θ_i)^{2K}Q(z′/(z·θ_i)), z′ = z−(z·θ_i)θ_i, is a homogeneous polynomial of degree 2K, ≥ 0, equal to A|z′|^{2K} for z·θ_i = 0; it vanishes only on ℝθ_i, G_i(−z) = G_i(z), and G_i ≍ Ω on the sphere near θ_i. Let Ω_m be the product of the G_i, one for each pair {θ_i,−θ_i}. Near a zero θ_i, and near −θ_i if this is a zero too, Ω_m ≍ Ω; near a point −θ_i with Ω(−θ_i) > 0 we have Ω ≍ 1 ≥ cΩ_m; elsewhere both functions are ≍ 1. So c(Ω_m+1_U) ≤ Ω ≤ C(Ω_m+1_{U′}), if U′ is the union of small closed balls about the points −θ_i with Ω(−θ_i) > 0 and U a slightly larger open set. This is (H) of [B12]; apply Theorem B23. ∎

**Proof of Proposition B30.** Necessity is trivial. Let the local tests hold. For the 3ⁿ shifted dyadic systems 𝒟^α let
  T^αf(x) = Σ_{P∈𝒟^α}ℓ(P)^{−n−m}1_P(x)∫_P|L(x)−L(y)|^mf(y)dσ(y).
If x ≠ y, the cubes P ∈ 𝒟^α that contain both points have sides ≥ |x−y|_∞, and there is at most one of each size; so the kernel of T^α is ≤ C|x−y|^{−n−m}|L(x−y)|^m ≤ Ck(x,y) (for x = y it is 0, since m > 0). On the other hand for every x ≠ y there are α and P ∈ 𝒟^α with x, y ∈ P, ℓ(P) ≤ 6|x−y|_∞; so k ≤ CΣ_α(kernel of T^α). By the first inequality every T^α satisfies the local tests for the cubes Q ∈ 𝒟^α (half-open cubes are increasing unions of closed ones). T^α is an operator T₀ of [B13], B13.1, with M = 0, A_P = B_P = P, X = Y = L, μ₀ = m. *In this case the proof of Proposition 1 of [B13] uses only local tests.* Indeed, for M = 0 the stopping cubes F = π_f(P), G = π_g(P), G(P) contain P; so in Lemma 2 the third case, and in 1.4 the case (γ), do not occur (this is the only place where the size of Θ_P is used). In the other cases, for a fixed stopping cube S (S = F or S = G), only cubes P ⊆ S occur, and the sums over these P are at most ∫_ST₀1_S(…)dw, ∫_ST₀*1_S(…)dσ, ∫_ST₀*φ_S(…)dσ, with S the tested cube. Everything else in the proof (medians, sizes, Lemma 3) uses no tests. So ‖T^α‖ ≤ C, and T is bounded. ∎

## B14.3. What is known now about degenerate kernels; ledger

Let Ω be real, continuous, Ω ≢ 0, and let every zero be of power type or a regular flat zero.
– *A regular flat zero exists:* polynomials do not decide, for any p.
– *Only zeros of power type, constant sign:* solved for all p and all pairs of measures (Theorem B25).
– *Only zeros of power type, change of sign:* for p = 2 solved, if Ω = Ω_mΩ′ with a homogeneous polynomial Ω_m and Ω′ ∈ C^∞ without zeros (`constructor_B.md`; one Riesz transform: `constructor_B9_v3.md`). For p ≠ 2 the natural tests are not enough for one Riesz transform (`constructor_B10_v3.md`); for all pairs with finitely many changes of sign the problem is solved for every p by the tests for |T| (Theorem B27).
– *p = 2, constant sign, smooth, isolated zeros of finite type* with Ω(−θ_i) > 0 or Ω(−θ) ≍ Ω(θ): solved, also if the zeros are not of power type (Proposition B29).
*Open:* p = 2, change of sign with a zero θ₀ whose antipode −θ₀ is no zero (or has another order); p ≠ 2, one Riesz transform, arbitrary pairs; p ≠ 2 and zeros that are neither of power type nor regular flat zeros (for n ≥ 3 there are smooth examples of finite order, |Ω| ≍ (u₁−u₂²)²+u₂⁶ near θ₀, u ∈ θ₀^⊥).

| Claim | Status | Rests on |
|---|---|---|
| Theorem B25 (a) | proved | [B13], Proposition 1 |
| Theorem B25 (b) | proved | [B5], Theorem B12 |
| Corollary B26, Theorem B27, Corollary B28 | proved | Theorem B25, Proposition B30 |
| Proposition B29 | proved (idea and proof of the auditor) | [B12], Theorem B23 |
| Proposition B30 | proved | [B13], proof of Proposition 1 |

*Points to attack.* (1) (1.2): near a zero all pairs (L_j,m_j) of one neighbourhood occur in the list with the same U_i, U′_i. (2) The point c in (t2) of [B13] runs through E; with E = L_i(ℝⁿ) it is L_ic. (3) Corollary B26: the reduction to even exponents uses only the terms that are not superfluous. (4) Theorem B27: the partition depends on the pair σ, w; only the sign as a function of y has to be the same for all x ∈ E_l. (5) Proposition B30: M = 0; the list of the places where tests are used.
