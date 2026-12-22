Curated by Paata Ivanisvili

# N127, supplement S: one Λ(4)-set with uniform log-integrability of every order that is not a Λ(q)-set for any q > 4

Corrected and self-contained write-up of Appendix A (Theorem A1) of `paper/log-integrability-spectra/AUDIT_paper_2.md`. The verdict and the list of corrections are in `audit_hostile_S.md`.
Sections 1 and 3 repeat, for the case n = 2 that is needed here, the verified proofs of `constructor_A.md` (= Sections 4, 6, 7 of the paper). Section 2 is the new part.

## 0. Statement and quoted results

𝕋 = ℝ/2πℤ, μ = normalized Lebesgue measure, L²_Λ = {f ∈ L²(𝕋) : spec f ⊂ Λ}, λ_q(Λ) = sup{‖f‖_q : f ∈ L²_Λ, ‖f‖₂ = 1}, K_p(Λ) = sup{∫log^{(p−2)/2}(1+1/|f|)dμ : f ∈ L²_Λ, ‖f‖₂ = 1}.
For finite F ⊂ ℤ^r we use the functions f(z) = Σ_{m∈F}c_mz^m on 𝕋^r (|z_j| = 1) with the Haar probability measure P, expectation E and norms ‖·‖_s; "spec f ⊂ F" means that f has this form; λ_q(F) is defined as before,
λ_q(∅) = 0, and f_F = Σ_{m∈F}z^m. The Hamming distance of m, m' is the number of coordinates in which they differ.

**Theorem S.** There is a set Λ of positive integers with the following properties.
(a) There are C, c > 0 with μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f ∈ L²_Λ, ‖f‖₂ = 1. Hence K_p(Λ) < ∞ for every p > 2.
(b) Λ is a Λ(4)-set.
(c) Λ is not a Λ(q)-set for any q > 4.

*Quoted.*
* **[Tal]** M. Talagrand, Acta Math. 175 (1995), 273–300, Theorem 1.3, in the case θ = 2. Let ‖·‖ be the norm of a (real) Banach space X, let x_1,…,x_N ∈ X, and let τ' = sup{Σ_ix*(x_i)² : ‖x*‖ ≤ 1}. Let ‖·‖_~ be another norm on X with ‖·‖ ≤ ‖·‖_~ and
  ‖x_i‖_~ ≤ 1 which is 2-smooth: ‖x+y‖_~+‖x−y‖_~ ≤ 2+C‖y‖_~² if ‖x‖_~ = 1, ‖y‖_~ ≤ 1. Let ε > 0 and let ξ_1,…,ξ_N be independent with values in {0,1} and mean δ' = 1/(τ'(log N)^KN^ε). Then E sup{Σ_iξ_ix*(x_i)² : ‖x*‖ ≤ 1} ≤ K/ε. Here K depends only on C.
* **[N93]** F. Nazarov, St. Petersburg Math. J. 5 (1994), 663–717, Theorem 1.4: if P(x) = Σ_{k≤M}c_ke^{iν_kx} with distinct integers ν_k and μ(E) > 0, then Σ|c_k| ≤ (14/μ(E))^{M−1}sup_E|P|.
* Khintchine's inequality (E|Σε_ka_k|^p)^{1/p} ≤ C√p(Σ|a_k|²)^{1/2}, p ≥ 2, a_k ∈ ℂ. The contraction principle (Ledoux–Talagrand, *Probability in Banach Spaces*, Theorem 4.12): if φ: ℝ → ℝ is L-Lipschitz, φ(0) = 0 and T ⊂ ℝ^M is
  bounded, then E sup_{t∈T}|Σε_kφ(t_k)| ≤ 2L E sup_{t∈T}|Σε_kt_k|. Here ε_k are independent random signs.

## 1. Small balls

**Lemma 1.** For (a,b) ≠ 0, ∫_𝕋|a+bz|^{−1/2}dμ ≤ 3(|a|²+|b|²)^{−1/4}.
*Proof.* As |a+bz| = |b+az̄| for |z| = 1, we may assume |a| ≥ |b|. After a rotation of z, |a+bz| = |a||1+tz| with t = |b|/|a| ≤ 1. Since |1+tz| ≥ 1−t, we have |1+z| ≤ |1+tz|+(1−t) ≤ 2|1+tz|. Since |e^{iθ}−1| ≥ 2|θ|/π for |θ| ≤ π,
∫|1+z|^{−1/2}dμ = ∫|z−1|^{−1/2}dμ ≤ (1/π)∫₀^π(2θ/π)^{−1/2}dθ = √2. So the integral is at most 2|a|^{−1/2} ≤ 2·2^{1/4}(|a|²+|b|²)^{−1/4}. ∎

**Lemma 2.** If g ≢ 0 is a polynomial on 𝕋^k with exponents in {0,1}^k, k ≥ 0, then E|g|^{−1/2} ≤ 3^k‖g‖₂^{−1/2}.
*Proof.* Induction on k; for k = 0 this is trivial, and g ≠ 0 almost everywhere by induction and Fubini's theorem. Write g = A_0+z_kA_1 with functions A_a of z_1,…,z_{k−1}, σ_a = ‖A_a‖₂, σ² = σ_0²+σ_1² = ‖g‖₂². By Lemma 1 the integral of |g|^{−1/2} over z_k is at most
3(|A_0|²+|A_1|²)^{−1/4}. By Jensen's inequality for the convex function t^{−1/4} and the weights σ_a²/σ² (only a with σ_a > 0), this is at most 3σ^{−1/2}Σ_a(σ_a²/σ²)(|A_a|/σ_a)^{−1/2}. By induction E(|A_a|/σ_a)^{−1/2} ≤ 3^{k−1}. ∎

**Proposition 1.** Let 0 < κ ≤ 1 and let ∅ ≠ F ⊂ {0,1}^r have pairwise Hamming distances at least κr. Let γ = κ/(4 log 3). Then P(|f| ≤ ε) ≤ 8λ_4(F)⁴ε^γ for all f with spec f ⊂ F, ‖f‖₂ = 1 and all 0 < ε ≤ 1.
*Proof.* Let λ = λ_4(F) ≥ 1. If |F| = 1, then |f| = 1. Let |F| ≥ 2 and |f|² = Σ_hw_hz^h, w_h = Σ_{m−m'=h}c_mc̄_{m'}. Then w_0 = 1, Σ_h|w_h|² = ‖f‖₄⁴ ≤ λ⁴, and h ≠ 0, w_h ≠ 0 imply that supp h = {j : h_j ≠ 0} has at least κr elements.
For J ⊂ {1,…,r} let V_J be the mean of |f|² over the variables z_j, j ∈ J. For fixed values of the other variables f is a polynomial in z_J with exponents in {0,1}^J and L²-norm V_J^{1/2}. If V_J > 1/4, then Chebyshev's inequality and Lemma 2 give the conditional bound

 P_{z_J}(|f| ≤ ε) ≤ ε^{1/2}3^{|J|}V_J^{−1/4} ≤ 2·3^{|J|}ε^{1/2}. (1.1)

Moreover V_J = 1+Σw_hz^h, where the sum is over h ≠ 0 with J∩supp h = ∅, so Var V_J = Σ|w_h|² over the same h. If J is uniformly distributed on the subsets with k elements, then P(J∩S = ∅) ≤ (1−|S|/r)^k ≤ e^{−κk} for |S| ≥ κr. So the mean of Var V_J is at most e^{−κk}λ⁴, and some J
with |J| = k satisfies Var V_J ≤ e^{−κk}λ⁴, hence P(V_J ≤ 1/4) ≤ (16/9)e^{−κk}λ⁴. With (1.1): P(|f| ≤ ε) ≤ 2λ⁴e^{−κk}+2·3^kε^{1/2} for every integer 0 ≤ k ≤ r. Let k_0 = log(1/ε)/(4 log 3), so 3^{k_0} = ε^{−1/4}. If k_0 ≤ r, take k = ⌊k_0⌋; then 3^kε^{1/2} ≤ ε^{1/4} and
e^{−κk} ≤ e·ε^γ. If k_0 > r, use (1.1) with J = {1,…,r}, V_J = 1; then P(|f| ≤ ε) ≤ 2·3^rε^{1/2} ≤ 2ε^{1/4}. As γ ≤ 1/4, in both cases P(|f| ≤ ε) ≤ (2e+2)λ⁴ε^γ ≤ 8λ⁴ε^γ. ∎

## 2. Random subsets of the cube

Let B = {0,1}^r, N = 2^r, and c(s) = ‖1+z‖_s/√2, where ‖1+z‖_s^s = ∫_𝕋|1+z|^sdμ = Γ(s+1)/Γ(s/2+1)². So ‖1+z‖₄⁴ = 6 and c(4)⁴ = 3/2.

**Proposition 2.** There are absolute constants K_0, r_0 such that for every r ≥ r_0 there is F_r ⊂ B with
(i) λ_4(F_r) ≤ K_0; (ii) any two distinct points of F_r have Hamming distance at least r/25; (iii) |F_r| ≥ ¼(4/√6)^r.
For **every** q > 4 it follows that ‖f_{F_r}‖_q ≥ ½ρ_q^r|F_r|^{1/2} with ρ_q = ‖1+z‖_q/‖1+z‖_4 > 1. The set F_r does not depend on q.

*Proof.* **The whole cube.** λ_s(B) ≤ c(s)^r for s ≥ 2. For r = 1 and |a|²+|b|² = 1, ‖a+bz‖_s^s = ∫(1+2|ab|cos θ)^{s/2}, and t ↦ ∫(1+t cos θ)^{s/2} is convex and even on [−1,1], so it is largest for |a| = |b| = 2^{−1/2}. For r > 1 write f = A_0+z_rA_1; then
‖f‖_s ≤ c(s)‖(|A_0|²+|A_1|²)^{1/2}‖_s ≤ c(s)(‖A_0‖_s²+‖A_1‖_s²)^{1/2} by the triangle inequality in L^{s/2}, and we use induction.

Let δ = c(4)^{−2r} = (2/3)^{r/2}, so δN = (4/√6)^r. Let F contain every m ∈ B independently with probability δ; ξ_m = 1 if m ∈ F, otherwise ξ_m = 0. Fix β = 0.55 and A = 2^{βr}. The main point is

 **E λ_4(F)² ≤ K_1 for all r ≥ r_1, with absolute constants K_1, r_1.** (2.1)

**Step 1 (duality).** The adjoint of ℓ²(F) → L⁴ gives λ_4(F)² = sup{Σ_{m∈F}|ĥ(m)|² : ‖h‖_{4/3} ≤ 1}, ĥ(m) = ∫h z̄^mdP. Let
H_a = {h : ‖h‖_{4/3} ≤ 1, ‖h‖_∞ ≤ A}, H_b = {h : ‖h‖_{4/3} ≤ 1, P(h ≠ 0) ≤ A^{−4/3}}, S_a = sup_{h∈H_a}Σ_{m∈F}|ĥ(m)|², S_b = sup_{h∈H_b}Σ_{m∈F}|ĥ(m)|².
If ‖h‖_{4/3} ≤ 1, then h1_{|h|≤A} ∈ H_a and h1_{|h|>A} ∈ H_b by Chebyshev's inequality. So λ_4(F)² ≤ 2S_a+2S_b.

**Step 2 (E S_a is bounded).** *The deterministic bound.* Let 2 < s < 4 and 1/t = 1−1/s, so 4/3 < t < 2. For h ∈ H_a, ‖h‖_t^t ≤ A^{t−4/3}, so ‖h‖_t ≤ A^{1−4/(3t)} = A^{(4−s)/(3s)}. By duality τ := sup_{h∈H_a}Σ_{m∈B}|ĥ(m)|² ≤ λ_s(B)²A^{2(4−s)/(3s)}, so

 (δτ)^{1/2} ≤ 2^{Θ(s)r}, Θ(s) = log₂‖1+z‖_s − log₂‖1+z‖_4 + β(4−s)/(3s).

Here Θ(4) = 0 and Θ'(4) = D/log 2 − β/12, where D = (d/ds)log‖1+z‖_s at s = 4. With log‖1+z‖_s = s^{−1}(log Γ(s+1)−2 log Γ(s/2+1)) and Γ'/Γ(5)−Γ'/Γ(3) = 1/3+1/4 we get D = 7/48−(log 6)/16 = 0.033848… So Θ'(4) > 0, and Θ(s) < 0 for some s < 4, if
β < 12D/log 2 = (7−3 log 6)/(4 log 2) = 0.58599… For β = 0.55 one may take s = 3.66: Θ(3.66) = −0.000543… Put η = −Θ(3.66) > 0. Then **δτ ≤ N^{−2η}**, and η is an absolute constant.

*Application of [Tal].* Let X be the **real** vector space of all functions Σ_{m∈B}c_mz^m, c_m ∈ ℂ (its dimension is 2N, so it is complete in every norm), with the norms ‖f‖ = sup_{h∈H_a}|∫f h̄ dP| and ‖f‖_~ = ‖f‖_4, and let the vectors x_i be the N functions z^m, m ∈ B.
* ‖·‖ is a norm: for f ≠ 0 the function h = f/‖f‖_∞ belongs to H_a, because A ≥ 1. By Hölder's inequality ‖f‖ ≤ ‖f‖_4. Also ‖z^m‖_4 = 1.
* ‖·‖_4 is 2-smooth with C = 3. Pointwise |x+y|⁴+|x−y|⁴ = 2(|x|²+|y|²)²+8(Re xȳ)² ≤ 2|x|⁴+12|x|²|y|²+2|y|⁴ for x, y ∈ ℂ. Integrate and use the Cauchy–Schwarz inequality: ½(‖x+y‖₄⁴+‖x−y‖₄⁴) ≤ (‖x‖₄²+3‖y‖₄²)². So for ‖x‖_4 = 1,
  ‖x+y‖_4+‖x−y‖_4 ≤ 2(1+3‖y‖₄²)^{1/2} ≤ 2+3‖y‖₄². The constant does not depend on r.
* The unit ball of the dual of (X,‖·‖) is U = {f ↦ Re∫f h̄ dP : h ∈ H_a}. Indeed U is convex and symmetric, and it is compact, because H_a is weakly compact in L^{4/3}. As H_a is invariant under multiplication by unimodular constants, ‖f‖ = max_{u∈U}u(f), and the claim is the bipolar theorem.
* Since Re∫z^mh̄ dP = Re ĥ(m), the number τ' of the theorem is sup_{h∈H_a}Σ_{m∈B}(Re ĥ(m))². It satisfies 1 ≤ τ' ≤ τ; for the lower bound take h = z^m.

The theorem with ε = η gives E sup_{h∈H_a}Σ_mξ'_m(Re ĥ(m))² ≤ K/η for independent ξ'_m with mean δ' = 1/(τ'(log N)^KN^η) ≤ 1, with an absolute constant K. For all large r we have N^η ≥ (log N)^K, and then δ ≤ N^{−2η}/τ ≤ δ'. The left side does not decrease if the density increases, since variables with mean δ
can be realized as ξ_m ≤ ξ'_m. So the same bound holds for ξ_m. As iH_a = H_a, it also holds with Im ĥ(m). Hence E S_a ≤ 2K/η.

**Step 3 (E S_b is bounded; method of Giné and Zinn).** For h ∈ H_b, |ĥ(m)| ≤ ‖h‖_1 ≤ ‖h‖_{4/3}P(h ≠ 0)^{1/4} ≤ a := A^{−1/3}. Let ε_m be independent random signs, independent of F. By symmetrization
E S_b ≤ δ sup_{H_b}Σ_{m∈B}|ĥ(m)|²+E sup_{H_b}|Σ_{m∈B}(ξ_m−δ)|ĥ(m)|²| ≤ δλ_4(B)²+2E sup_{H_b}|Σ_{m∈F}ε_m|ĥ(m)|²|. The first term is at most 1. In the second term write |ĥ|² = (Re ĥ)²+(Im ĥ)². The function x² is 2a-Lipschitz on [−a,a], so the contraction principle (F fixed) bounds
the last expectation by 8a E sup_{H_b}|∫hḠ dP|, G = Σ_{m∈F}ε_mz^m. By Hölder's inequality, for h ∈ H_b and p ≥ 4,

 |∫hḠ| ≤ ‖G1_{h≠0}‖_4 ≤ ‖G‖_pP(h ≠ 0)^{1/4−1/p} ≤ A^{−1/3+4/(3p)}‖G‖_p.

Take p = 4+log A. Then A^{4/(3p)} ≤ e^{4/3}, and E(‖G‖_p | F) ≤ C(p|F|)^{1/2} by Khintchine's inequality and Fubini's theorem. As E|F|^{1/2} ≤ (δN)^{1/2}, we get

 E S_b ≤ 1+C(1+r)^{1/2}A^{−2/3}(δN)^{1/2} = 1+C(1+r)^{1/2}2^{−νr}, ν = 2β/3 − ½(1−½log₂(3/2)) = 2β/3 − 0.353759…

For β = 0.55, ν = 0.0129… > 0; in general one needs β > ¾(1−½log₂(3/2)) = 0.53064… This proves (2.1). [The two conditions on β are compatible: 0.53064 < 0.58599. This is equivalent to log 96 < 14/3, that is, 96 < e^{14/3} = 106.3…]

**Step 4 (choice).** By (2.1) and Chebyshev's inequality λ_4(F)² ≤ 4K_1 with probability at least 3/4. Since |F| has mean δN → ∞ and variance at most δN, P(|F| < ½δN) → 0. A point of B has at most 2^{H(1/25)r} points of B at Hamming distance less than r/25, where
H(x) = −x log₂x−(1−x)log₂(1−x) and H(1/25) = 0.2423. So the mean number of pairs of distinct points of F at distance less than r/25 is at most δN·δ2^{H(1/25)r} ≤ δN·2^{−0.05r}, because δ = 2^{−0.2924…r}. So the probability that there are more than ¼δN such pairs tends to 0. For large r there is therefore a set
F with λ_4(F)² ≤ 4K_1, |F| ≥ ½δN and at most ¼δN such pairs. Remove one point of each of these pairs, and let F_r be the rest. Then (ii) and (iii) hold, and λ_4(F_r) ≤ λ_4(F) ≤ K_0 := 2K_1^{1/2}, because F_r ⊂ F.

**Step 5 (large L^q norms for all q > 4).** Let q > 4 and φ(z) = 2‖1+z‖_q^{−q}|1+z|^{q−2}(1+z). As φ(z) = z·conj φ(z), the Fourier coefficients satisfy φ̂(1) = conj φ̂(0) = φ̂(0) (they are real, since φ(z̄) = conj φ(z)). Their sum is ∫φ(z)(1+z̄)dμ = 2, so φ̂(0) = φ̂(1) = 1.
With 1/q+1/q' = 1, ‖φ‖_{q'} = 2‖1+z‖_q^{−q}‖1+z‖_q^{q−1} = 2/‖1+z‖_q. All coefficients of Φ(z) = Π_{j≤r}φ(z_j) with frequencies in B are 1. So |F_r| = ∫f_{F_r}Φ̄ dP ≤ ‖f_{F_r}‖_q(2/‖1+z‖_q)^r, and by (iii) and ‖1+z‖_4 = 6^{1/4}

 ‖f_{F_r}‖_q|F_r|^{−1/2} ≥ |F_r|^{1/2}(‖1+z‖_q/2)^r ≥ ½((4/√6)^{1/2}·½‖1+z‖_q)^r = ½(6^{−1/4}‖1+z‖_q)^r = ½ρ_q^r.

ρ_q > 1, because |1+z| is not constant. ∎

## 3. Gluing

**Proposition 3.** Let A_0 ≥ 1 and 0 < γ ≤ 1. For j = 1, 2, … let r_j ≥ 1 and ∅ ≠ E_j ⊂ {0,1}^{r_j} be such that

 P(|g| ≤ ε‖g‖₂) ≤ A_0ε^γ for all 0 < ε ≤ 1 and all g ≢ 0 with spec g ⊂ E_j. (3.1)

Then there are pairwise disjoint finite sets Λ_j of positive integers such that Λ = ⋃Λ_j has the following properties.
(a) μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0, f ∈ L²_Λ, ‖f‖₂ = 1, where C, c > 0 depend only on A_0 and γ.
(b) λ_4(Λ)⁴ ≤ sup_jλ_4(E_j)⁴+2.
(c) For every j and every q > 2 the function g_j = |E_j|^{−1/2}Σ_{λ∈Λ_j}e^{iλx} satisfies ‖g_j‖₂ = 1 and ‖g_j‖_q ≥ |E_j|^{−1/2}‖f_{E_j}‖_q−½.

*The set.* Let T_j = |E_1|+…+|E_j|, T_0 = 0, δ_j = ½exp(−(T_j+j)²); δ_j decreases to 0. Divide {1,2,…} into consecutive blocks {l_j,…,l_j+r_j}, l_1 = 1. Choose integers q_l ≥ 4 one after another, put Q_1 = 1, Q_{l+1} = q_lQ_l, Λ_j = {Q_{l_j}+Σ_{i≤r_j}h_iQ_{l_j+i} : h ∈ E_j}, such that

 q_l ≥ 2^{l+4}π|E_j|^{1/2}/δ_j for l in block j; Q_{l_j} ≥ 8πT_{j−1}^{1/2}N_{j−1}/δ_j for j ≥ 2, N_{j−1} = max(Λ_1∪…∪Λ_{j−1}). (3.2)

(The E_j, T_j, δ_j are fixed in advance and N_{j−1} depends only on Q_l, l < l_j, so these are lower bounds for q_l and for q_{l_j−1}.) Every λ ∈ Λ is Σd_lQ_l with digits d_l ∈ {0,1}. Since q_l ≥ 4, a finite sum Σd_lQ_l with integers 0 ≤ d_l ≤ 2 determines the d_l. (3.3)
So the Λ_j are disjoint, and every f with finite spectrum in Λ is f(x) = Σ_jw_jf_j(y^{(j)}), where w_j = z_{l_j}, y^{(j)} = (z_{l_j+1},…,z_{l_j+r_j}), z_l = e^{iQ_lx}, spec f_j ⊂ E_j and ‖f‖₂² = Σ‖f_j‖₂². (3.4)

*Coupling.* Let θ_l (uniform on {0,…,q_l−1}), U_l (uniform on [0,1]), l ≥ 0, be independent. Then x = 2πΣ_{l≥1}θ_l/Q_{l+1} has distribution μ. Fix j and put x̂ = 2π(Σ_{l<l_j}θ_l/Q_{l+1}+U_0/Q_{l_j}), ẑ_l = exp(2πi(θ_l+U_l)/q_l), l ≥ l_j. These variables are functions of disjoint groups of the
θ_l, U_l, so x̂, ẑ_{l_j}, ẑ_{l_j+1}, … are independent; x̂ is uniform on [0,2π] and ẑ_l is uniform on the circle. As 0 ≤ Σ_{l≥m}θ_l/Q_{l+1} ≤ 1/Q_m, we get |x−x̂| ≤ 2π/Q_{l_j}. For l ≥ l_j, Q_lx/2π ≡ (θ_l+t_l)/q_l mod 1 with t_l = Q_{l+1}Σ_{k>l}θ_k/Q_{k+1} ∈ [0,1], so |e^{iQ_lx}−ẑ_l| ≤ 2π/q_l.

*Comparison.* Let f be as in (3.4), ‖f‖₂ ≤ 1, f_< = Σ_{i<j}w_if_i as a function of x and f_≥ = Σ_{i≥j}w_if_i as a function of the variables z_l, l ≥ l_j. Then |f(x)−f_<(x̂)−f_≥(ẑ)| ≤ δ_j for all values of the variables. (3.5)
Indeed, f_< has at most T_{j−1} frequencies, all in [1,N_{j−1}], and ℓ²-norm of coefficients at most 1, so |f_<(x)−f_<(x̂)| ≤ T_{j−1}^{1/2}N_{j−1}2π/Q_{l_j} ≤ δ_j/4 (it is 0 for j = 1). The monomials of w_if_i have exponents 0 or 1 in each z_l, and the sum of the moduli of the coefficients is at most
|E_i|^{1/2}. So |f_≥(e^{iQ_lx})−f_≥(ẑ)| ≤ Σ_{i≥j}Σ_{l∈block i}2π|E_i|^{1/2}/q_l ≤ Σ_l2^{−l−3}δ_j ≤ δ_j/4.

**Lemma 3.** There is C = C(A_0,γ) such that the following holds. Let ζ_1,…,ζ_M be uniform on the unit circle, Y_1,…,Y_M complex random variables, all independent, a_k > 0, Σa_k² = 1, P(|Y_k| ≤ εa_k) ≤ A_0ε^γ for 0 < ε ≤ 1. Then P(|ω+Σζ_kY_k| ≤ ε) ≤ Cε^{γ/4} for all ω ∈ ℂ, 0 < ε ≤ 1.
*Proof.* Let a = max a_k = a_{k_0}. *If a ≥ ε^{1/2}*, fix all variables except ζ_{k_0}. For y ≠ 0 the set {|ζ| = 1 : |ζy+v| ≤ ε} is the part of the circle in a disc of radius ϱ = ε/|y|; its normalized measure is at most ϱ (for ϱ < 1 it is an arc of length ϑ ≤ π with chord 2 sin(ϑ/2) ≤ 2ϱ). With
probability at least 1−A_0ε^{γ/4} we have |Y_{k_0}| > ε^{1/4}a, and then ε/|Y_{k_0}| ≤ ε^{1/4}. So the probability is at most ε^{1/4}+A_0ε^{γ/4}.
*If a < ε^{1/2}*, let φ_k(ξ) = E exp(i Re(ζ_kY_kξ̄)) = E J_0(|ξ||Y_k|). There is an absolute c_0 ∈ (0,1) with |J_0(t)| ≤ 1−c_0min(1,t²), because |J_0(t)| < 1 for t > 0, J_0(t) = 1−t²/4+O(t⁴) and J_0(t) → 0 as t → ∞. Choose ϰ ∈ (0,1) with A_0ϰ^γ ≤ ½; then P(|Y_k| > ϰa_k) ≥ ½, and with c_1 = ½c_0ϰ²
|φ_k(ξ)| ≤ 1−c_1min(1,|ξ|²a_k²) ≤ exp(−c_1a_k²min(a^{−2},|ξ|²)). As Σa_k² = 1 and a^{−2} > ε^{−1}, |Πφ_k(ξ)| ≤ e^{−c_1|ξ|²}+e^{−c_1/ε}. Finally 1_{|v|≤ε} ≤ √e·e^{−|v|²/(2ε²)} = √e(ε²/2π)∫_ℂe^{−ε²|ξ|²/2}e^{i Re(vξ̄)}d²ξ. Put v = ω+Σζ_kY_k and take expectations:
P(|v| ≤ ε) ≤ √e(ε²/(2c_1)+e^{−c_1/ε}) ≤ Cε^{γ/4}. ∎

*Proof of (a).* Let first f have finite spectrum, ‖f‖₂ = 1. For u < 8 take C large. Let u ≥ 8, let j be the smallest index with δ_j ≤ e^{−u}, split f as in (3.5), and let σ² = Σ_{i≥j}‖f_i‖₂².
*Case I: σ ≥ e^{−u/2}.* By (3.5) and independence, μ{|f| ≤ e^{−u}} ≤ P(|f_<(x̂)+f_≥(ẑ)| ≤ 2e^{−u}) ≤ sup_ωP(|ω+f_≥(ẑ)| ≤ 2e^{−u}). Lemma 3 applies to σ^{−1}f_≥(ẑ) = Σŵ_iσ^{−1}f_i(ŷ^{(i)}) with a_i = σ^{−1}‖f_i‖₂ (f_i ≢ 0) by (3.1). As 2e^{−u}/σ ≤ 2e^{−u/2} ≤ 1, we get
μ{|f| ≤ e^{−u}} ≤ C(2e^{−u/2})^{γ/4} ≤ 2Ce^{−γu/8}.
*Case II: σ < e^{−u/2}.* Then j ≥ 2 and δ_{j−1} > e^{−u}, so (T_{j−1}+j−1)² < u, and f_< has M ≤ T_{j−1} < √u terms. Also ‖f_<‖₂² = 1−σ² ≥ ½, and μ{|f−f_<| ≥ e^{−u/4}} ≤ σ²e^{u/2} ≤ e^{−u/2}. Outside this set |f| ≤ e^{−u} implies |f_<| ≤ 2e^{−u/4}. Let E = {|f_<| ≤ 2e^{−u/4}} and
μ(E) > 0. By [N93] 2^{−1/2} ≤ ‖f_<‖₂ ≤ (14/μ(E))^{M−1}2e^{−u/4}. For M = 1 this is false, since 2e^{−2} < 2^{−1/2}. For M ≥ 2, t := 2^{3/2}e^{−u/4} < 1 and M−1 < √u give μ(E) ≤ 14t^{1/(M−1)} ≤ 14t^{1/√u} ≤ 21e^{−√u/4}. So μ{|f| ≤ e^{−u}} ≤ e^{−u/2}+21e^{−√u/4}.
*General f.* Let S_kf be the part of f with spectrum in Λ_1∪…∪Λ_k. For large k, ‖S_kf‖₂ ≥ ½ and μ{|f| ≤ e^{−u}} ≤ μ{|S_kf|/‖S_kf‖₂ ≤ 4e^{−u}}+e^{2u}‖f−S_kf‖₂². Let k → ∞; then μ{|f| ≤ e^{−u}} ≤ Ce^{−c√(u−log 4)} for u ≥ log 4, and for u < log 4 the bound is trivial after enlarging C. ∎

*Proof of (b).* Let f have finite spectrum, f = Σ_λb_λe^{iλx} = Σ_jw_jf_j. ‖f‖₄⁴ = Σ_n|Σ_{λ+λ'=n}b_λb_{λ'}|². By (3.3), λ_1+λ_2 = λ_3+λ_4 holds for elements of Λ if and only if the digit vectors satisfy d(λ_1)+d(λ_2) = d(λ_3)+d(λ_4). So ‖f‖₄ does not change if the functions z_l = e^{iQ_lx} are replaced by independent
variables that are uniform on the circle. Then the w_j are independent of the f_j, and for fixed values of the f_j the mean over the w_j of |Σw_jf_j|⁴ is Σ_j|f_j|⁴+2Σ_{i≠j}|f_i|²|f_j|². The functions f_i, f_j, i ≠ j, are independent, so

 ‖f‖₄⁴ = Σ_j‖f_j‖₄⁴+2Σ_{i≠j}‖f_i‖₂²‖f_j‖₂² ≤ (sup_jλ_4(E_j)⁴+2)‖f‖₂⁴.

For general f ∈ L²_Λ use the functions S_kf and Fatou's lemma along a subsequence. ∎

*Proof of (c).* ‖g_j‖₂ = 1 by (3.3). By (3.5) with this j (then f_< = 0) and the coupling, ‖g_j‖_{L^q(μ)} ≥ ‖|E_j|^{−1/2}ŵ_jf_{E_j}(ŷ^{(j)})‖_{L^q}−δ_j = |E_j|^{−1/2}‖f_{E_j}‖_q−δ_j, and δ_j ≤ ½. ∎

## 4. Proof of Theorem S

Let F_r, r ≥ r_0, be the sets of Proposition 2, and let r_j = r_0+j, E_j = F_{r_j}. By Proposition 1 with κ = 1/25, condition (3.1) holds with A_0 = 8K_0⁴ and γ = 1/(100 log 3) for all j. Let Λ be the set of Proposition 3. Then (a) holds. For p > 2 and σ = (p−2)/2,
∫(log⁺(1/|f|))^σdμ = ∫₀^∞σu^{σ−1}μ{|f| < e^{−u}}du ≤ ∫₀^∞σu^{σ−1}Ce^{−c√u}du < ∞ uniformly in f, and log(1+1/t) ≤ log 2+log⁺(1/t); so K_p(Λ) < ∞. By Proposition 3(b), λ_4(Λ)⁴ ≤ K_0⁴+2, so (b) holds. For every q > 4, Propositions 2 and 3(c) give
‖g_j‖_q ≥ ½ρ_q^{r_0+j}−½ → ∞ as j → ∞, with the same functions g_j for all q. This is (c). ∎

## 5. Remarks

**(1) A second proof of (2.1), without a condition on β.** (2.1) is a special case of a published theorem: C. Demeter, H. Jung, D. Ryou, *Maximal Λ(p)-subsets of manifolds*, Mathematika 71 (2025), no. 3, e70026 (arXiv:2411.04248), Theorem 5.2(b). It says: let Φ be a uniformly bounded orthonormal system of N real functions, let K_q(Φ)
be its best constant in ‖Σa_iφ_i‖_q ≤ K(Σa_i²)^{1/2}, a_i ∈ ℝ, and suppose that N^κ ≤ K_q(Φ)² with some κ > 0; if Ψ contains each φ_i independently with probability K_q(Φ)^{−2}, then P(K_q(Ψ) ≥ u) ≤ C exp(−cu²), where C, c depend on q, κ (and the uniform bound) only.
To apply it, let s_m = 3^r+Σ_jm_j3^{j−1}, m ∈ B. Sums of two numbers s_m have no carries, so λ_4({s_m : m ∈ G}) = λ_4(G) for every G ⊂ B. The systems {√2cos(s_mx)} and {√2sin(s_mx)} are orthonormal and bounded by √2. Their constants K_4 lie between (3/8)^{1/4}√2c(4)^r and √2c(4)^r: the upper bound is clear, and for
g = N^{−1/2}Σ_me^{is_mx} the frequencies of g⁴ and g³ḡ are positive, so ‖Re g‖₄⁴ = ‖Im g‖₄⁴ = (3/8)‖g‖₄⁴ = (3/8)c(4)^{4r}. So K_4² is at least N^{0.29} for large r, and the density K_4^{−2} is at least δ/2. A random set of density δ is contained in the union of three independent random sets of density δ/2 (δ ≤ 2/3).
Splitting into cosines and sines and into real and imaginary parts of the coefficients we get (2.1).
For exponents p > q (instead of p = q) the corresponding result is due to Bourgain (Israel J. Math. 67 (1989), 291–311, Theorem 4). It would give, for each given q > 4, sets F ⊂ {0,1}^r with bounded λ_4 and unbounded λ_q, but with constants that depend on q. For one set Λ and all q > 4 the endpoint p = q is needed.

**(2) What is not claimed.** The set of Theorem 1 of `constructor_A.md` (it depends on q) has R(Λ) = 1. The proof above gives no bound for R(Λ). In the random set F a difference h with t nonzero coordinates has on average 2^{r−t}δ² = (4/3)^r2^{−t} representations, which is large for t < 0.41r. Whether one set with (a) and (c) can satisfy
R(Λ) < ∞ is not decided here. Nothing is claimed for 2 < q ≤ 4, about direction (i), or about the best rate in (a).

**(3) Numerical evidence (not used).** `code_audit_S/window.py`: all constants of Section 2 with 40 digits. `exponents_direct.py`: the upper end 0.58599 of the interval for β is the exact truncation threshold of the extremal product function, so it is not an artefact of the interpolation. `random_sets.py`: lower bounds for λ_4(F) by power iteration are
between 1.30 and 1.38 for r = 6,…,13, without growth, while c(4)^r grows from 1.84 to 3.74. `gluing.py`: the identity in the proof of (b) in exact integer arithmetic; it fails for bases q_l = 2, so (3.3) is needed.

**(4) Credits.** Theorem 1.3 of Talagrand and the method of Giné and Zinn (Ann. Probab. 12 (1984), 929–989), used as in Section 2 of [Tal]; Demeter, Jung and Ryou for (2.1), see (1). The test function in Step 5 is the extremal function for the norm of the cube; the argument is Rudin's (J. Math. Mech. 9 (1960), Theorem 3.5). Sections 1 and 3: `constructor_A.md` and
the paper. The combination (Theorem S) is new as far as we can tell.
