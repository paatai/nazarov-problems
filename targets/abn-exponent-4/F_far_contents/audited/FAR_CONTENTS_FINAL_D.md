Curated by Paata Ivanisvili

# N131: contents of separated clusters; a bound without hulls, inner gaps and numbers of components (line D)

**Status.** 30 December 2026. Complete proof, no computer. Quoted: `BOUND_FINAL_D.md` ("[B]": definitions, (F3), Lemmas 4, 5), Hörmander's L²-estimate for ∂̄, the Paley–Wiener theorem, and Lemma 23 of `../energy/many_intervals.md` (good sets on measurable sets; it is also used in [B], 6(d)).
*Purpose.* In the pair method the price of a far piece of T is |hull S|·max u_T. If S has far pieces too, |hull S| is large. Here the price of a far cluster C of T is ½|C|·(measure of S and of a small neighbourhood), whatever the inner structure and the hull of C is; only the gaps next to C count.

## 0. Definitions

T, S are finite unions, t ≥ 1; e(s) = e^{2πis}. 𝓕(t) = 𝓕(t;S,T) ([B], 2.1): all F ∈ PW_{tT} with |F| ≤ 1 on ℝ∖S, ∫_{ℝ∖S}|F|² ≤ 1, ‖F‖_2 ≤ C_1e^{C_1t}. For a union C of components of T F_C is the part of F with frequencies in tC. *The content of C is ≤ a*, if log|F_C| ≤ πt(a+o(1)) on ℝ, t → ∞, uniformly for F ∈ 𝓕(t). *The content of S′ ⊂ S is ≤ c*, if log|F| ≤ πt(c+o(1)) on S′, uniformly for F ∈ 𝓕(t). As in Lemma 5 of [B] all bounds are understood as functions of the pair (S,T) that are continuous under S → S+[−h,h], T → T+[−h,h]; then "content of C ≤ a" is the same as A_η(T,S) ≤ a uniformly on C, and "content of S′ ≤ c" the same as A_x(S,T) ≤ c uniformly on S′ [Lemma 5 of [B] in one direction; in the other one ‖F_C‖_2² = ∫_{tC}|F^|², F^ = (F1_S)^+(L²-norm ≤ 1), and sup|F_C| ≤ (t|C|)^{1/2}‖F_C‖_2]. A*_+(C) as in [B]; for a good set A*_+(C) = ½|C| (in the θ*-argument ½θ|C|).

For a bounded function m ≥ 0 on ℝ with compact support and x ∈ ℝ let
  m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y} (y ≥ 0), **𝓜(x) = (2/π)∫_0^∞(m_x^+(y)+m_x^−(y))y^{−2}dy.**
If the obstacles on one side of x have the heights α_1 < α_2 < … (records) at the distances d_1 < d_2 < …, this side contributes (2/π)[α_1/d_1+(α_2−α_1)/d_2+…].

## 1. Kernels

**Lemma 1.** *Let m be as above, m = 0 on (−d_0,d_0), d_0 > 0, and 𝓜(0) < g. For every ε > 0 there are C and entire functions ψ_t, t ≥ 1, whose Fourier transforms are supported in [−tg/2,tg/2], with ψ_t(0) = 1 and |ψ_t(y)| ≤ C(1+|y|)^{−2}exp(πt(ε−m(y))) for real y.*
*Proof. Step 1 (one obstacle).* Let d, γ > 0, G(z) = (z/(z−d))^{1/2}, holomorphic in ℂ_+, G(∞) = 1, Φ(z) = −iγ∫_0^zG dζ, v = Re Φ in ℂ_+, v(z̄) = v(z). For real x < 0 and x > d G is positive, so v is constant there and ∂_yv(x+0) = γG(x) > 0. For 0 < x < d G = −i(x/(d−x))^{1/2}, so ∂_yv = 0, ∂_xv = −γ(x/(d−x))^{1/2}. Hence v = 0 on (−∞,0], v decreases on [0,d], v = −α on [d,∞) with α = γπd/2. v is continuous in ℂ, harmonic off ℝ∖(0,d), and subharmonic because of the sign of ∂_yv. As Φ(z) = −iγ(z+½d log z)+O(1), v−γ|Im z| is bounded; its boundary values on ℝ are ≤ 0, so v ≤ γ|Im z|; and v−γ|Im z| is uniformly continuous in ℂ. *So the obstacle "height α at distance ≥ d on the right" needs the type γ = (2/π)α/d.*
*Step 2 (all obstacles).* m_0^± are bounded, nondecreasing and 0 on [0,d_0). Choose step functions Σ_kα_k^±1_{[d_k^±,∞)} ≥ m_0^± with finitely many steps and (2/π)Σ_k(α_k^+/d_k^++α_k^−/d_k^−) =: γ < g. The sum V of the functions v of Step 1 for (d_k^+,α_k^+) and of the reflected ones for (d_k^−,α_k^−) is subharmonic and continuous, V(0) = 0, V ≤ −m on ℝ, V ≤ γ|Im z|; let ω(ρ) be the modulus of continuity of V−γ|Im z| plus γρ.
*Step 3 (∂̄).* Let 0 < ρ < 1, χ ∈ C_c^∞(D(0,ρ)), χ = 1 on D(0,ρ/2), |∇χ| ≤ C/ρ. By Hörmander's theorem with the weight 2πtV there is α̃ with ∂̄α̃ = z^{−1}∂̄χ and ∫|α̃|²e^{−2πtV}(1+|z|²)^{−2}dA ≤ C∫|z^{−1}∂̄χ|²e^{−2πtV}dA ≤ C_ρe^{2πtω(ρ)}. ψ = χ−zα̃ is entire, ψ(0) = 1, ∫|ψ|²e^{−2πtV}(1+|z|²)^{−3}dA ≤ C_ρe^{2πtω(ρ)}, and the mean value property on discs of radius ρ gives |ψ(z)| ≤ C_ρ(1+|z|)³exp(πt(V(z)+2ω(ρ))). Let ψ_t(z) = ψ(z)(sin(bz)/(bz))^5, 5b = πt(g−γ). ψ_t has exponential type ≤ πtg, is in L²(ℝ), ψ_t(0) = 1, and |ψ_t(y)| ≤ C(1+|y|)^{−2}exp(πt(2ω(ρ)−m(y))). Take ρ small; use the Paley–Wiener theorem. ∎

## 2. A part of F is controlled by F and the adjacent gaps

**Lemma 2.** *Let C ≠ T be a union of consecutive components of T, dist(C,T∖C) ≥ g > 0. Let m ≥ 0 be bounded, upper semicontinuous, with compact support, and log|F| ≤ πt(m+o(1)) on ℝ, uniformly for F ∈ 𝓕(t). Let K be a closed set with m = 0 on a neighbourhood of K and sup_K𝓜 < g. Then log|F_C| ≤ o(t) on K, uniformly for F ∈ 𝓕(t).*
*Proof.* Let [a,b] = hull C, x_0 ∈ K, and let ψ_t be the functions of Lemma 1 for u ↦ m(x_0−u) and some ε. Put k_t(u) = ψ_t(u)∫_{t(a−g/2)}^{t(b+g/2)}e(ηu)dη. Then k_t^(ξ) = ∫_{ξ−t(b+g/2)}^{ξ−t(a−g/2)}ψ_t^(ζ)dζ is ψ_t(0) = 1 on tC and 0 on t(T∖C). So F_C = k_t∗F, and
  |F_C(x_0)| ≤ t(b−a+g)∫|ψ_t(x_0−y)||F(y)|dy ≤ C_εte^{2επt}.
*Uniformity:* for |x−x_0| ≤ δ, m_x^±(y) ≤ m_{x_0}^±(y+δ); so for small δ one can take the same functions ψ_t for all these x (Lemma 1 for the function sup_{|δ′|≤δ}m(x_0−u+δ′)). So the estimate is uniform on compact parts of K, and for large |x| one uses one obstacle of height max m at a large distance. ∎
*Remark.* C may have any number of components and any hull; T∖C may be on both sides of C. No property of T∖C is used except its distance from C.

## 3. The theorem

Let T = T_0∪T_1∪…∪T_P, where the T_i are groups of consecutive components with disjoint hulls; h_0 = |hull T_0|, g_i = dist(T_i,T∖T_i). Let S ⊂ J′∪H_1∪…∪H_Q with disjoint compact intervals J′, |J′| = ℓ′, and H_j, |H_j| = η_j. Let B, c_1,…,c_Q ≥ 0 be such that the contents of T_1,…,T_P are ≤ B and the content of S∩H_j is ≤ c_j. Put B_+ = max{B,c_1,…,c_Q},
 (3.1) m(x) = h_0u_{J′}(x)+B_+ on J′, m = c_j on H_j, m = 0 elsewhere,
and for g > 0 **E(g) = J′∪H_1∪…∪H_Q∪{x : 𝓜(x) ≥ g}.** (u_{J′}(x) = (s(ℓ′−s))^{1/2}, s = distance to an end point of J′.)

**Theorem 3.** *The content of T_i is ≤ A*_+(T_i)·|E(g_i)|, i = 1,…,P. So A_η(T,S) ≤ ½|T_i||E(g_i)| for η ∈ T_i, if T_i is good.*

*Proof. (a) log|F| ≤ πt(m+o(1)) on ℝ.* Off S |F| ≤ 1, on S∩H_j this is the assumption. On J′: off J′ |F_{T_0}| ≤ |F|+Σ_{i≥1}|F_{T_i}| ≤ exp(πt(B_++o(1))). The frequencies of F_{T_0} lie in an interval of length th_0; so (F3) for G = int J′ gives log|F_{T_0}| ≤ πt(h_0u_{J′}+B_++o(1)) on J′; add the F_{T_i}. *(b)* Let E′ ⊃ E(g_i) be open, |E′| ≤ |E(g_i)|+ε. 𝓜 is continuous off J′∪∪H_j and tends to 0 at ∞, so sup_{ℝ∖E′}𝓜 < g_i, and Lemma 2 (C = T_i, K = ℝ∖E′) gives log|F_{T_i}| ≤ o(t) off E′. *(c)* F_{T_i} ∈ PW_{tT_i} is bounded by e^{o(t)} off the set E′ of finite measure. By Lemma 23 of many_intervals.md, exactly as in [B], 6(d), sup_ℝ|F_{T_i}| ≤ exp(πt(A*_+(T_i)|E′|+o(1))). Let ε → 0. ∎

**The function 𝓜 near J′.** Let x have the distance d from J′, c = 1+2d/ℓ′. The interval J′ contributes to 𝓜(x) at most (2/π)[h_0I(c)+B_+/d],
 (3.2) I(c) = ∫_0^{ℓ′/2}((ℓ′−2s)/(2(s(ℓ′−s))^{1/2}))(d+s)^{−1}ds = (2c/(c²−1)^{1/2})·arctan(((c+1)/(c−1))^{1/2})−π/2,
because the height at depth s is h_0(s(ℓ′−s))^{1/2}+B_+ for s ≤ ℓ′/2 [s = ½ℓ′(1−cosφ)]. (If the other obstacles behind J′ are lower than ½h_0ℓ′+B_+, they do not contribute.) For h_0 = ℓ′ = 1, B_+ → 0 and no far part in S this gives |E(g)| = 2.79, 2.10, 1.49, 1.29, 1.19, 1.10 for g = ⅓, ½, 1, 1.5, 2, 3; compare V = (1+1/g)^{1/2} = 2, 1.73, 1.41, 1.29, 1.22, 1.15, the constant of [B] for one short component, and 1+|hull S| for the N = 1 price if S has a far piece.

**Corollary 4 (simple form).** *Let X′ be the distance of J′ from H_1∪…∪H_Q, 0 < D ≤ X′ a lower bound for the distances between two of the H_j, c = max c_j,*
 e_0 = (2/π)(h_0I(1+X′/ℓ′)+2B_+/X′), κ_1g = g−e_0−8c/(πD), κ_0g = g−4c/(πX′).
*Suppose κ_1 > 0, let ρ_j = 2c_j/(πκ_1g), let ρ_0 be the solution of (2/π)(h_0I(1+2ρ_0/ℓ′)+B_+/ρ_0) = κ_0g, and suppose ρ_0 ≤ X′/2. Then |E(g)| ≤ ℓ′+2ρ_0+Σ_{j≥1}(η_j+2ρ_j).*
*Proof.* Let x be outside of all the intervals, d_0 = dist(x,J′) > ρ_0 and dist(x,H_j) > ρ_j for all j. (i) d_0 ≥ X′/2. J′ contributes ≤ e_0, because its contribution decreases in d_0. Let H_j be the nearest of the H's, at the distance d. If d < D/2, the H's behind it have distances ≥ D and those on the other side ≥ D/2; as the records add up to at most c on each side, 𝓜(x) ≤ e_0+(2/π)(c_j/d+c/D+2c/D) < e_0+κ_1g+6c/(πD) < g. If d ≥ D/2, 𝓜(x) ≤ e_0+(2/π)(4c/D) < g. (ii) d_0 < X′/2. All H_j have distances ≥ X′/2; those behind J′ are lower than ½h_0ℓ′+B_+ and do not contribute. So 𝓜(x) ≤ (2/π)(h_0I(1+2d_0/ℓ′)+B_+/d_0)+(2/π)(2c/X′) < g. ∎

**Corollary 5 (far part against far part; no numbers, no inner structure).** *Let S = S_0∪S_1∪…∪S_Q be decomposed in the same way (S_0 ⊂ J′, S_j ⊂ H_j = hull S_j, g′_j = dist(S_j,S∖S_j)), and let J, ℓ = |J|, be an interval that contains T_0. Suppose that all T_i, S_j, i, j ≥ 1, are good and that*
 |E(g_i)| ≤ L′+λ′Σ_jc_j for all i ≥ 1, |E′(g′_j)| ≤ L+λΣ_ia_i for all j ≥ 1
*for the contents a_i of T_i, c_j of S_j (E′ is the set E for exchanged roles). Let f = Σ_{i≥1}|T_i|, s = Σ_{j≥1}|S_j| and ¼λλ′fs < 1. Then*
 a_i ≤ ½|T_i|·(L′+½λ′sL)/(1−¼λλ′fs), c_j ≤ ½|S_j|·(L+½λfL′)/(1−¼λλ′fs).
*Proof.* Theorem 3 for both sets: Σa_i ≤ ½f(L′+λ′Σc_j), Σc_j ≤ ½s(L+λΣa_i). The contents are finite numbers, so the linear system can be solved; insert Σc_j, Σa_i. ∎

*Remarks.* (1) Theorem 3 is useful if hull T_i is long (a chain of pieces with small gaps). If all far clusters have hulls ≤ h_2, Corollary 2 of [B] gives the content ≤ ½|T_i|((g+h_1)(g+h_2))^{1/2}/g for every S, which is better for short clusters. (2) [numerical, code_D/farc.py; T = S = one unit interval and one piece of length f at the distance R] content/(½f) from Theorem 3 for both sets: R = 1.5: 1.41, 1.91 (f = .05, .2); R = 2: 1.29, 1.63, 2.31 (f = .05, .2, .4); R = 3: 1.19, 1.45, 1.89; R = 5: 1.13, 1.33, 1.63; the N = 1 price is 2+R+f. (3) In Lemma 2 one may also ask for log|F_C(x_0)| ≤ λ: replace m by (m−λ)^+; so {b_C > λ} is controlled by the obstacles higher than λ.
