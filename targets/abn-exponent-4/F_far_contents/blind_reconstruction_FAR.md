Curated by Paata Ivanisvili

# N131, statements F1 to F4 (FAR_CONTENTS): blind reconstruction, level 1

STATUS: FINAL, 3:44 to 3:50 PM PT, 30 December 2026. Read: `blind_inputs/n131_FAR_CONTENTS.md` (md5 42205c0659b7599293c777a0569feca8) and my own earlier reports on N131. No level 2 request.

## 0. Verdicts
| Statement | Verdict | Level |
|---|---|---|
| F1 | **PROVED** (Section 1); C is uniform (1.4) | 1 |
| F2 | **PROVED** (Section 2), also in an L² form (2.4) | 1 |
| F3 | **PROVED** (Section 3), with the inequality quoted in the statement as a black box; B, c_j ≥ 0 is understood | 1 |
| F4 | **PROVED** for λ, λ′ ≥ 0 (Section 4); false for λ′ < 0 without a sign condition on c_j | 1 |

Plan. F1: an explicit subharmonic function for one step on one side (type 2/π for a step of height 1 at the distance 1), superposition, L² theorem for ∂̄. F2: multiply F by ψ_t(·−x), project onto the frequencies near tC. F3: F2 with the given m, then the quoted inequality.

## 1. F1
**1.1. One step on one side.** Let f be holomorphic in the upper half-plane with f′(z) = −(2/π)(z/(1−z))^{1/2} (the branch which is > 0 on (0,1)), f(0) = 0, and 𝒰(z) = Re f(z) for Im z ≥ 0, 𝒰(z̄) = 𝒰(z).
**Lemma 1.1.** 𝒰 is continuous and subharmonic in ℂ. On ℝ: 𝒰 = 0 on (−∞,0], 𝒰 = −1 on [1,∞), −1 ≤ 𝒰 ≤ 0 on [0,1]. 𝒰(z) = (2/π)|Im z|+P[𝒰|_ℝ](z), P = Poisson integral in the half-planes.
*Proof.* On (0,1), x = sin²φ: 𝒰(x) = −(2/π)∫_0^x(s/(1−s))^{1/2}ds = −(2/π)(φ−sin φ cos φ) ∈ [−1,0], and 𝒰(1) = −1. z/(1−z) maps the upper half-plane into itself; so for x < 0 and for x > 1 the boundary value of (z/(1−z))^{1/2} is i|x/(1−x)|^{1/2}. There f′ is purely imaginary, so 𝒰 is constant on (−∞,0] and on [1,∞), and ∂_y𝒰(x+i0) = −Im f′ = (2/π)|x/(1−x)|^{1/2} ≥ 0; on (0,1) ∂_y𝒰 = 0. So the distribution Δ𝒰 is the measure 2∂_y𝒰(x+i0)dx ≥ 0 on ℝ (|∇𝒰| = O(|z−1|^{−1/2}) near 1, no point masses). At ∞ f′(z) = −(2i/π)(1+1/(2z)+O(z^{−2})), so 𝒰(z)−(2/π)|Im z| is bounded, and it is the Poisson integral of its boundary values. ∎
𝒰|_ℝ is uniformly continuous. So there is ω with ω(r) → 0 for r → 0 and |𝒰(z)−𝒰(x)| ≤ ω(|z−x|), x ∈ ℝ, z ∈ ℂ, |z−x| ≤ 1 (ω nondecreasing; the Poisson integral is uniformly close to its boundary values near ℝ).
**1.2. Superposition.** Let m be as in F1, m ≤ m_max. m_0^± are nondecreasing, 0 on [0,d_0), bounded by m_max. Let μ^± be the measures with μ^±((0,y]) = m_0^±(y+); they live on [d_0,∞) and have a mass ≤ m_max. Put
U(z) = ∫𝒰(z/a)dμ^+(a)+∫𝒰(−z/a)dμ^−(a).
(i) U is continuous and subharmonic, U(0) = 0. (ii) U(z) ≤ 𝓜(0)|Im z|, because 𝒰 ≤ (2/π)|Im z| and (2/π)∫a^{−1}dμ^±(a) = (2/π)∫_0^∞m_0^±(y)y^{−2}dy (Fubini, a^{−1} = ∫_a^∞y^{−2}dy). (iii) U ≤ −m on ℝ: for y > 0 the second integral is 0 and the first one is ≤ −μ^+((0,y]) = −m_0^+(y+) ≤ −m(y); y < 0 in the same way. (iv) |U(z)−U(x)| ≤ 2m_maxω(r/d_0) for x ∈ ℝ, |z−x| ≤ r ≤ d_0.
**1.3. The entire functions.** Let ε > 0. By (iv) there is r ∈ (0,1), depending only on ε, d_0, m_max, with |U(z)−U(x)| ≤ ε for x ∈ ℝ, |z−x| ≤ r. Let v = πtU, χ ∈ C_c^∞(B(0,r)), 0 ≤ χ ≤ 1, χ = 1 on B(0,r/2). Hörmander's L² theorem with the subharmonic function 2v+2log|z| gives w with ∂̄w = ∂̄χ and
∫|w|²|z|^{−2}e^{−2v}(1+|z|²)^{−2}dA ≤ C∫|∂̄χ|²|z|^{−2}e^{−2v}dA ≤ C_re^{2πtε},
since U ≥ −ε on B(0,r). w is holomorphic near 0 and |w|²|z|^{−2} is integrable there, so w(0) = 0. Φ = χ−w is entire, Φ(0) = 1, and ∫|Φ|²e^{−2v}(1+|z|²)^{−3}dA ≤ C_re^{2πtε}. The mean value property over B(z,r) gives |Φ(z)|² ≤ C_r(1+|z|)^6exp(2sup_{B(z,r)}v+2πtε). So
|Φ(y)| ≤ C_r(1+|y|)³exp(πt(2ε−m(y))) for y ∈ ℝ, |Φ(z)| ≤ C_r(1+|z|)³exp(πt(𝓜(0)|Im z|+𝓜(0)r+ε)).
Let η = g−𝓜(0) > 0 and ψ_t(z) = Φ(z)(sin(πηz/5)/(πηz/5))^5. Then ψ_t(0) = 1, the exponential type is ≤ πt𝓜(0)+πη ≤ πtg (t ≥ 1), |ψ_t(y)| ≤ C(1+|y|)^{−2}exp(πt(2ε−m(y))) on ℝ. So ψ_t ∈ L²(ℝ), and by the Paley–Wiener theorem its frequencies lie in [−tg/2,tg/2]. Replace ε by ε/2. ∎ **F1: PROVED (level 1).**
**1.4. Uniformity.** *C depends only on ε, d_0, m_max and on a lower bound of g−𝓜(0).* (Not on the support of m.)
*Remark.* The constant 2/π is the right one: if U ≤ 0 on ℝ, U ≤ −1 on [1,∞), U ≤ γ|Im z|+O(1) and U(0) = 0, then the exit from (−R,1) gives 0 ≤ γR^{1/2}−(2/π)arctan R^{1/2} for every R > 0, and R → 0 gives γ ≥ 2/π.

## 2. F2
Let ε_t → 0 with |F(y)| ≤ exp(πt(m(y)+ε_t)) for all y ∈ ℝ, F ∈ 𝓕(t); m_max = sup m; ℓ = |hull C|. The support of m (the closure of {m > 0}) is compact and does not meet the closed set K, so d_0 := dist(K,supp m) > 0 (d_0 := 1 if m = 0; for K = ∅ there is nothing to prove). Let g_1 = sup_K𝓜 < g and ε > 0.
**2.1. The multiplier.** For x ∈ K the function m^{(x)}(y) = m(x+y) is 0 on (−d_0,d_0), and its 𝓜(0) is 𝓜(x) ≤ g_1 < g. Let ψ_{t,x} be the functions of F1 for m^{(x)} and ε. By 1.4 the constant C is the same for all x ∈ K:
(2.1) |ψ_{t,x}(y−x)| ≤ C(1+|y−x|)^{−2}exp(πt(ε−m(y))), y ∈ ℝ, x ∈ K.
**2.2. The projection.** Let H(y) = F(y)ψ_{t,x}(y−x) ∈ L²(ℝ) and I = t·hull(C)+[−tg/2,tg/2], |I| = t(ℓ+g). Since C consists of consecutive components, T∖C lies outside of hull(C) and has a distance ≥ g from it. So F_C·ψ_{t,x}(·−x) has frequencies in I, and F_{T∖C}·ψ_{t,x}(·−x) has frequencies in t(T∖C)+[−tg/2,tg/2], which does not meet the interior of I. Hence the part of H with frequencies in I is F_C·ψ_{t,x}(·−x). Its value at x is F_C(x), because ψ_{t,x}(0) = 1. So F_C(x) = ∫_IH^(ξ)e(xξ)dξ, and by the Cauchy–Schwarz inequality, Plancherel's theorem and (2.1)
(2.2) |F_C(x)|² ≤ |I|·‖H‖_2² ≤ t(ℓ+g)C²e^{2πtε}∫_ℝ|F(y)|²e^{−2πtm(y)}(1+|y−x|)^{−4}dy, x ∈ K.
**2.3. End.** |F(y)|²e^{−2πtm(y)} ≤ e^{2πtε_t}, so |F_C(x)|² ≤ C′t·exp(2πt(ε+ε_t)) for all x ∈ K, F ∈ 𝓕(t). As ε > 0 is arbitrary, sup_{x∈K,F∈𝓕(t)}log|F_C(x)| ≤ o(t). ∎ **F2: PROVED (level 1).**
**2.4. L² version (used for F3).** Integrate (2.2) over x ∈ K (m is a Borel function). As m ≥ 0 and ∫_{ℝ∖S}|F|² ≤ 1,
(2.3) ∫_K|F_C|²dx ≤ C″t·e^{2πtε}∫_ℝ|F|²e^{−2πtm}dy ≤ C″t·e^{2πtε}(1+|S|e^{2πtε_t}) = e^{o(t)}, uniformly for F ∈ 𝓕(t); K may be unbounded.
*Remark.* The bound ‖F‖_2 ≤ C_1e^{C_1t} is not used beyond F ∈ L².
**2.5. Finite-t check (not a part of the proof).** S = [0,1], T = [0,.3]∪[1.3,1.6], C = [0,.3], g = 1, sup|F_C(x)| computed from the kernel matrix (t = 4, …, 32, high precision). At x = 1.5 and x = 2 (upper bounds for 𝓜: 0.86 and 0.46, so < g) (1/πt)log sup|F_C(x)| is at t = 32 only 0.012, the trivial size log(t|C|)/(2πt). At x = 1.02 to 1.3 it is also small (≤ 0.019); there only the upper bound for 𝓜, computed from m ≤ 1.6u_S, is > g, and 𝓜 itself was not computed. So this check is consistent with F2, but it says nothing about its sharpness.

## 3. F3
Conventions: B, c_j ≥ 0 (m ≥ 0 is required for 𝓜, and |F| ≤ 1 off S gives no more than the exponent 0 there), P ≥ 1. E° = J′∪H_1∪…∪H_Q, m_max = sup m. ε_t → 0 is a common bound for the terms o(1) of the assumptions.
**3.1. m is a majorant:** *log|F| ≤ πt(m+o(1)) on ℝ, uniformly for F ∈ 𝓕(t).* Off E° |F| ≤ 1 and m = 0. On H_j |F| ≤ 1 off S and |F| ≤ exp(πt(c_j+ε_t)) on S, m = c_j. Let x ∈ J′. On ℝ∖J′ |F| ≤ exp(πt(B_++ε_t)), so G := F_{T_0} = F−Σ_{i≥1}F_{T_i} satisfies |G| ≤ (P+1)exp(πt(B_++ε_t)) on ℝ∖J′. G ∈ L² has its frequencies in t·hull(T_0), an interval of the length th_0 with the centre tξ_0, say. So v(z) = log|G(z)e^{−2πitξ_0z}| is subharmonic and ≤ πth_0|Im z|+const (G is bounded on ℝ; Phragmén–Lindelöf). v−πth_0u_{J′} is subharmonic and bounded above in ℂ∖(ℝ∖J′), with boundary values ≤ πt(B_++ε_t)+log(P+1) on ℝ∖J′. By the maximum principle v ≤ πt(h_0u_{J′}+B_++ε_t)+log(P+1) on J′. Hence |F| ≤ |G|+Σ_{i≥1}|F_{T_i}| ≤ (2P+1)exp(πt(m+ε_t)) on J′. ∎
m is bounded, ≥ 0, upper semicontinuous (E° is compact, m is continuous on each of the disjoint compact intervals and 0 elsewhere) and has compact support.
**3.2. 𝓜 off E°.** Let (p,q) be a component of ℝ∖E°, x ∈ (p,q). For q < ∞ put N(e) = sup{m(e′): q ≤ e′ ≤ e} for e ≥ q. Then m_x^+(y) = N(x+y) for y ≥ q−x and 0 otherwise, so ∫_0^∞m_x^+(y)y^{−2}dy = ∫_q^∞N(e)(e−x)^{−2}de is continuous in x < q (it is 0 for q = ∞); in the same way for m_x^−. So 𝓜 is continuous on ℝ∖E°, and 𝓜(x) ≤ (4/π)m_max/dist(x,E°) → 0 for |x| → ∞.
**3.3. The exceptional set.** Fix i ≥ 1. T_i ≠ T is a union of consecutive components, dist(T_i,T∖T_i) = g_i > 0. For 0 < η < g_i let
K_η = {x: dist(x,E°) ≥ η, 𝓜(x) ≤ g_i−η}, Z_η = ℝ∖K_η.
K_η is closed, m = 0 near K_η and sup_{K_η}𝓜 < g_i. By F2 in the form (2.3) with C = T_i, g = g_i: ∫_{K_η}|F_{T_i}|² ≤ e^{o(t)} uniformly for F ∈ 𝓕(t) (for fixed η).
Z_η is bounded (3.2) and decreases for η ↓ 0, and ∩_ηZ_η ⊂ E°∪{x ∉ E°: 𝓜(x) ≥ g_i} ⊂ E(g_i). So lim_{η→0}|Z_η| ≤ |E(g_i)|.
**3.4. End.** Let ε > 0. The quoted inequality with the finite union T_i, Z = Z_η, G = F_{T_i} gives
‖F_{T_i}‖_2² ≤ C(T_i,ε)exp((2πA*_+(T_i)+ε)|Z_η|t)·e^{o(t)}.
As |F_{T_i}(x)|² ≤ t|T_i|·‖F_{T_i}‖_2² on ℝ, limsup_{t→∞}sup_{F,x}(1/πt)log|F_{T_i}(x)| ≤ (A*_+(T_i)+ε/(2π))|Z_η|. Let η → 0 and ε → 0: log|F_{T_i}| ≤ πt(A*_+(T_i)|E(g_i)|+o(1)) on ℝ, uniformly for F ∈ 𝓕(t). ∎ **F3: PROVED (level 1)**, with the quoted inequality as a black box.
*Remark.* The assumptions log|F_{T_i}| ≤ πt(B+o(1)), i ≥ 1, are used only in 3.1. So F3 can be iterated: a new, smaller B gives a smaller m and a smaller E(g_i).

## 4. F4
Here i and j run over finite sets, a_i, c_j, L, L′ are real numbers, |T_i|, |S_j| ≥ 0 and λ, λ′ ≥ 0 (this is understood in the statement; see the remark). Put a = Σa_i, c = Σc_j, q = ¼λλ′fs < 1. Summation gives a ≤ ½f(L′+λ′c), c ≤ ½s(L+λa). As λ ≥ 0, c ≤ ½sL+¼λfs(L′+λ′c) = ½sL+¼λfsL′+qc, so c(1−q) ≤ ½sL+¼λfsL′. As λ′ ≥ 0,
(1−q)(L′+λ′c) ≤ (1−q)L′+½λ′sL+¼λλ′fsL′ = L′+½λ′sL.
So a_i ≤ ½|T_i|(L′+λ′c) ≤ ½|T_i|(L′+½λ′sL)/(1−q). The second claim follows by interchanging the roles. ∎
*Remark (why λ, λ′ ≥ 0).* For λ′ = −1, λ = 0, one i and one j, |T_1| = |S_1| = 1, L = L′ = 0: c_1 ≤ 0 and a_1 ≤ −½c_1 are satisfied by c_1 = −2, a_1 = 1, but the claim would be a_1 ≤ 0.

## 5. What is used
Hörmander's L² theorem for ∂̄ in ℂ, the Paley–Wiener theorem, the Phragmén–Lindelöf and maximum principles, Plancherel's theorem; for F3 the quoted inequality with A*_+(K).
*Numerical check of 1.1, 1.2 (not a part of the proof):* the normal derivative 2/π−Λ𝒰 computed from the boundary values agrees with the formula of Lemma 1.1 at 11 points (six digits); U ≤ −m on a grid for 300 random step functions m.

End: 3:50 PM PT, 30 December 2026.
