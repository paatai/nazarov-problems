Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_A3.md`, md5 132b944529dad09bf9b1074ac65a61f7, with the corrections of the hostile audit, listed in FIXES.md. The audited version is kept unchanged.)*

# N066: separatrices above a moderate level, exponential rate (constructor A, third text)

Target `neighbour-tail-order-2`. Written Wednesday 30 December 2026, 06:02 PT. This text continues `constructor_A.md` (md5 257a6de7a7a50af42cd113b8e9d35d25), quoted as [A], and `constructor_A2.md` (md5 8959d8d6d06d62ece202031ef97cd8bc), quoted as [A2]. Notation, constants and the numbers of lemmas and formulas are those of the two texts.

One reader checked this text line by line, first a preliminary version and then the repaired one. Two small gaps that he found (the size of the relaxation of the constants in Proposition 34; the bound of the times of a leg by T) are repaired. No outside audit yet.

**Status: PARTIAL.** Proved here, without any hypothesis: the rate in Theorem 4 of [A2] is e^{−T/2} instead of exp(−T/M^{C_4}). So the exponential rate that (L1) demands holds for all separatrices that are at the time T still above the level −T^{c_6} and at least ½ away from their end. Not proved: the exponential rate for deeper separatrices, hence (L1) and (SB) of [A]; nothing new for N_z.

---

## 1. Claims
> **Theorem 6.** There are absolute constants C_6 ≥ 1 and C such that for M ≥ C and M^{C_6} ≤ T ≤ e^{M} the outer probability that some saddle s ∈ D(0,1) of U_f has a descending separatrix γ, clock at K^{−5}, K = C_1M², with U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most Ce^{−T/2}.
>
> **Corollary 9.** There are absolute constants c_6 > 0 and C such that for T ≥ 1 the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at e^{−T/4}, with U(γ(T)) ≥ −T^{c_6} and diam γ([T,τ(γ))) ≥ 1/2, is at most Ce^{−T/3}.

*Comparison.* For a fixed point w the exact law is P{τ_w > t} = e^{−2t}. (L1) of [A] asks for the bound Ce^{−cT} for all separatrices with a life > T, clock at e^{−cT}. Corollary 9 gives it, with an absolute rate, under two conditions at the time T: the curve is not deeper than −T^{c_6}, and it still has a diameter ≥ ½ ahead. In Theorem 3 of [A] the depth is not restricted, and the rate is T^{c_3};
by the proof of Lemma 6 of [A], a separatrix with diam γ([T,τ(γ))) ≥ ½ is below the level −m at the time T only with a probability ≤ Ce^{−cm}. So the depth is the only reason why the rate in Theorem 3 is not exponential for these separatrices.

*Idea.* The proof in 7.5 of [A] shows more than it says. In the window |ϑ| ≤ e^{−Y}G^{−10} the curve stays in place up to the level Y. So one does not only get the probability e^{−Δ}G^{C} for a leg from the level Y to the level Y+Δ, but this factor *times* the expected number of separatrices that reach the level Y. A curve that lives longer than T has (1−o(1))T/Δ legs of the fixed length Δ = 10⁴log G, and the factors multiply.

*Not claimed.* (SB), (L1) without the condition on the depth, a better exponent for D_z or N_z.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 6 | [proved], Sections 3–6; uses 7.0–7.5 of [A], Section 3 and Proposition 25 of [A2] |
| Corollary 9 | [proved], Section 7 |
| (SB), (L1) for deep separatrices | [open] |

## 3. Constants, legs, classes
**3.1. Constants.** Let M be large, K = C_1M², m_0 = K^{44}, η = K^{−20}, H = e^{3M}, and let Y_0, L_1, D_1, m, Λ be as in [A2], 5.1. Put
     G = exp(Λ^{12}),   Δ = ⌈10⁴log G⌉,   M^{C_6} ≤ T ≤ e^{M},                                          (3.1)
where C_6 is so large that K^{60}Δ ≤ T/100. So G and Δ do not depend on T now. Then for all exponents C ≤ 10
     e^{CM}, T^C, e^{m_0}, e^{K^{10}}, exp(CΛ^{10}) ≤ G^{1/1000}.                                          (3.2)
In [A] and [A2] G and Δ are connected with T by Δ = T/K^{60}, G = e^{Δ/100}. *In 7.2–7.7 and 7.9 of [A] and in Sections 3–9 of [A2] only the following is used:* (3.2); T ≤ e^{M}; T ≥ K^{50} (for the bound T² in Lemma 16(c) of [A]; this follows from K^{60}Δ ≤ T/100); log G ≤ Δ/100; that all times of the leg are ≤ T+1; the relation r_a ≥ 8Δ for the leg, which gives x = e^{r−ρ} ≥ e^{−Y+7Δ} on it and r_a ≥ r_Λ+K^{27}, r_Λ = 100MΛ²; that the slow interval of the leg begins before r_a−7Δ;
and that c_R ≥ ½ (or a little less) up to the time r_2+K/2, which gives |c_I| ≤ CK²e^{−K/2}+CK³η ≤ K^{−16} on the leg by Lemma 14(iii). (In Lemma 18(a) one gets |ω^W_ϑ| ≤ 4HΛ³G^{−10}e^{−7Δ} ≤ G^{−9}, which is what is claimed there.) We use this without further mention.
Let c_* = 1/2000, R_T = (4MT)^{1/2}+10, and
 (g1) U ≤ M in D(0,R_T+10), and |ξ_k| ≤ e^{M}(1+k) for all k ≥ 0.
P{(g1) fails} ≤ CR_T²exp(−ce^{2M}) ≤ Ce^{−T}. In [A2] also (g4) is assumed: ||F(s)|−1| ≥ G^{−c_*} for the saddle s; the saddles without this property are treated separately in Section 5.

**3.2. Legs.** Let γ be a separatrix with (7.2) up to a time r^♯, −M ≤ U ≤ M on γ((−∞,r^♯]). As |c_R| ≤ |F| ≤ 2K², |ρ'| ≤ 2K². Let j ≥ K⁴ be an integer. We say that γ *has the leg j* (up to the time r^♯) if there are times r_a < r_2 ≤ r^♯−K such that
 (i) ρ(r_a) = jΔ, ρ(r_2) = (j+1)Δ, ρ < jΔ on [0,r_a);   (ii) x ≤ 2η on [r_a−8Δ,r_2+K], and c_R ≥ ½ on [r_a,r_2+K].
Here r_a ≥ (jΔ−21 log K)/(2K²) ≥ 9Δ. As ρ' ≥ ½ on [r_a,r_2+K], r_a and r_2 are unique; as |ρ'| ≤ 2K², r_2−r_a ≥ Δ/(2K²). So the interval [r_a−8Δ,r_2+K] lies in a slow interval: otherwise x > η on it, and U would decrease on it by ≥ η²Δ/(2K²) > 2M+1. Hence [r_a,r_2] is a leg in the sense of Lemma 15 of [A], with Y = jΔ.

> **Lemma 33.** Let f satisfy (g1), and let γ be a separatrix as in Theorem 6. The set 𝒥(γ) of all j for which γ has the leg j up to the time T has at least (T−K^{52}Δ)/Δ elements; more generally, for y ≥ 0 at least (T−y−K^{52}Δ)/Δ elements j with jΔ ≥ y. All of them are ≤ T². 𝒥(γ) is a union of at most m_0 sets of consecutive integers.

*Proof.* By [A2], 3.2, (7.2) and −M ≤ U ≤ M hold on γ((−∞,T]). Let Ŷ(r) = max(max_{[0,r]}ρ, r+log(1/η)) as in the proof of Lemma 15, and let I_i = [r_i^−,r_i^+], i ≤ p ≤ m_0, be the slow intervals in [0,T]. Off the slow intervals Ŷ grows at most with the rate 1, and their complement has the length ≤ K^{41}. So with a_i = Ŷ(r_i^−), g_i = Ŷ(r_i^+)−a_i
     Σ_ig_i ≥ Ŷ(T)−Ŷ(0)−K^{41} ≥ T−2K^{41}.
Let t_i^* be the stop of I_i, or r_i^+ if there is none. ρ increases on [r_i^−,t_i^*] and decreases afterwards. As ρ(r_i^+) ≥ r_i^++log(1/(2η)), b_i := ρ(t_i^*) ≥ Ŷ(r_i^+)−log 2 if g_i > 0. Let j be an integer with
     a_i+16K²Δ ≤ jΔ,   (j+1)Δ ≤ b_i−2K⁴,   j ≥ K⁴.                                                  (3.3)
Then ρ ≤ a_i < jΔ on [0,r_i^−], and ρ takes the values jΔ, (j+1)Δ at times r_a < r_2 in [r_i^−,t_i^*]. By |ρ'| ≤ 2K², r_a−r_i^− ≥ 8Δ and t_i^*−r_2 ≥ K² ≥ K+1, so c_R ≥ ½ up to the time r_2+K (Lemma 14(ii), (iv)). So γ has the leg j. For given i the numbers j with (3.3) are consecutive, and there are at least g_i/Δ−17K² of them, except those with j < K⁴.
The level intervals [a_i,a_i+g_i] have disjoint interiors; so at most (y+K⁴Δ)/Δ+2m_0 of all these j have jΔ < y or j < K⁴. Summation over i ≤ m_0 = K^{44} gives the claim. Finally ρ ≤ 21 log K+2K²T ≤ T². (γ may have a leg j that is not of the form (3.3); then [r_a−8Δ,r_2] lies in one of the slow intervals, r_2 before its stop, so the legs of I_i form a set of consecutive integers as well.) ∎

**3.3. Classes.** Let 𝒥 be a finite set of integers ≥ K⁴ (it may be empty), j_n its largest element, and let 0 ≤ u ≤ 1/100. For a function f let 𝒩^{(u)}_𝒥(f) be the number of pairs (s,γ) with the following properties: s is a saddle of U_f in D(0,1+u), γ is one of its descending separatrices, clock at ϱ_0 = K^{−5}; f satisfies (g1); (7.2) and −M ≤ U ≤ M hold on γ((−∞,r^♯]),
where r^♯ = r_2+K and [r_a,r_2] is the leg j_n (r^♯ = 0, if 𝒥 is empty); r^♯ ≤ T; and γ has all legs j ∈ 𝒥. For u > 0 the slow intervals are defined with 2.1η in place of 2η, as in the proof of Claim 2 in 7.5 of [A]; Lemma 14 of [A] holds for x ≤ 20η. All this is required only up to the factor 1±u in the constants: r^♯ ≤ T+u, M+u in place of M, the bounds in (7.2) with a factor 1+u (and radii with 1−u), ρ < jΔ+u, x ≤ 2η(1+u), c_R ≥ ½−u, the times (8−u)Δ before r_a and K(1−u) after r_2, and so on. So the class grows with u. *All estimates of the three texts have room for such changes.*
We split the pairs into two kinds, according to δ_s := ||F(s)|−1| = |F(s)|−1:
 𝒩^{(u),R}_𝒥 counts the pairs with δ_s ≥ (1−u)G^{−c_*};  for 0 < δ < G^{−c_*}, 𝒩^{(u),δ}_𝒥 counts the pairs with (1−u)δ ≤ δ_s ≤ (2+u)δ.
E* denotes the upper expectation. (*Measurability.* Let Ω_0 be the set of full measure on which all zeros of f are simple, all critical points of U_f are nondegenerate, and no two saddles are connected. It is covered by countably many relatively open sets on each of which finitely many continuous functions of f give all the saddles in the closed disc of radius 2. So these saddles and their two separatrices can be numbered by Borel functions of f, and
(f,r) ↦ γ(r) is a Borel function that is continuous in r. A condition for all r in an interval with Borel end points can be tested at rational r. The times r_a, r_2 of the leg j are unique, and the stops can be numbered in their order; so these times are Borel functions on the Borel sets where they exist. The box B is given by finitely many
linear functionals of g that are Borel functions of f; so P_g(B) is a Borel function of f, and φ'(0), φ''(0) are Borel functions of (f,g). Hence 𝒩^{(u)}_𝒥 and 𝒩_a are Borel functions of f, N^♯(F_θ,G_θ) is a Borel function of (θ,f,g), and the sets 𝒯_b are Borel sets. So E* = E, Fubini's theorem can be used, and P* = P in Theorem 6 and Corollary 9.) By the Rice formula (Lemma 1 of [A])
     E𝒩^{(u),R}_∅ ≤ C,    E𝒩^{(u),δ}_∅ ≤ Cδ².                                                    (3.4)

> **Proposition 34 (one step).** Let 𝒥 ≠ ∅, 𝒥' = 𝒥∖{j_n}, u ≤ 1/100−G^{−3}, u' = u+G^{−3}. Then
> (R) E𝒩^{(u),R}_𝒥 ≤ G^{40}e^{−Δ}·E𝒩^{(u'),R}_{𝒥'};    (N) if j_nΔ ≥ 2log(1/δ), then E𝒩^{(u),δ}_𝒥 ≤ G^{8}e^{−2Δ}·E𝒩^{(u'),δ}_{𝒥'}.

## 4. Proof of (R)
Put Y = j_nΔ, ℓ = e^{−Y}G^{−10}. For a pair (s,γ) counted in 𝒩^{(u),R}_𝒥(f) let 𝔇 be the set of the stops with x ≤ x_d in (0,r_a), and B = B(f,γ,𝔇) the box (7.4). For an integer a ≥ 0 let 𝒩_a(f) be the number of the pairs with e^{−a−1} < P_g(B) ≤ e^{−a}. As in 7.5 of [A] (and [A2], 3.4) only a ≤ T³ occur.
*Norm.* In the definition of ‖g‖_* ([A2], 3.3) we take the supremum over |w| ≤ R_T+10 and add the term sup_k|ξ_k(g)|/(1+k); this is still a norm with ‖g‖_* ≤ (e^{32}+1)‖g‖ and P_g{‖g‖_* ≤ M/2} ≥ ½, and nothing else changes in 7.5. So (g1) for f and ‖g‖_* ≤ M imply (g1) for f+ϑg, |ϑ| ≤ 2ℓ, with M+G^{−8} in place of M.
*Good directions.* Let B^{good} ⊂ B be as in 7.5. By Proposition 25 of [A2] and the correlation inequality P_g(B^{good}) ≥ 0.1·P_g(B). Let N^♯(f,g) be the number of the pairs counted in 𝒩_a(f) for which g ∈ B^{good}(f,γ,𝔇). By Fubini's theorem EN^♯(f,g) ≥ 0.1e^{−a−1}E𝒩_a(f).
*Rotation.* With F_θ, G_θ as in (F4) of [A], EN^♯(f,g) = ℓ^{−1}E∫_0^ℓN^♯(F_θ,G_θ)dθ. A saddle s of F_{θ_0}, θ_0 ∈ [0,ℓ], with δ_s ≥ ½G^{−c_*} belongs to exactly one C¹ family s_θ, θ ∈ [0,ℓ], of saddles of F_θ, and |s_θ−s_{θ_0}|, |δ_{s_θ}−δ_{s_{θ_0}}| ≤ ℓG ≤ G^{−9}. Let b run through the families (s_θ,γ_θ)_{θ∈[0,ℓ]},
and let 𝒯_b be the set of the θ for which (s_θ,γ_θ) is counted in N^♯(F_θ,G_θ). So
     0.1e^{−a−1}E𝒩_a ≤ ℓ^{−1}EΣ_b|𝒯_b|.                                                      (4.1)
*Claim 1: |𝒯_b| ≤ CℓG^{38}e^{−Δ}.* This is Claim 1 in 7.5, where the inequality is proved in this form.
*Claim 2.* The difference to 7.5 is that we do not only count the families but keep what we know about the curve at θ = 0. *Let 𝒯_b ≠ ∅. Then the pair (s_0,γ_0) of f = F_0 is counted in 𝒩^{(u'),R}_{𝒥'}(f). Moreover, for fixed f and b, P_g{𝒯_b ≠ ∅} ≤ 2^{8m_0}e^{−a}.* The second statement is Claim 2 in 7.5. For the first one let θ_0 ∈ 𝒯_b, f_0 = F_{θ_0}, g_0 = G_{θ_0} ∈ B(f_0,γ_{θ_0},𝔇_0).
Up to a constant factor f is f_0−tan(θ_0)g_0, and |tan θ_0| ≤ 2ℓ. By Lemma 17 (with f_0, γ_{θ_0} in place of f, γ) the curve γ_0 is given by (7.6) for 0 ≤ r ≤ r_a with |ω|+|σ| ≤ G^{−8}. The lemma also holds up to the time r_a+2K, with G^{−7} in place of G^{−8}: there Y ≤ ρ ≤ Y+4K³, and V_g changes by at most H∫e^{−2r}x dr = H∫e^{−r−ρ}dr ≤ 2KHe^{−r_a−Y} ≤ e^{−Y};
so (7.5) remains true with G^{1/10}, and the proof of Lemma 17 with G^{−8}e^{8K³} ≤ G^{−7}. So up to the time r_a+2K the points, the speeds and the numbers c, ρ of the two curves differ by relative errors ≤ G^{−6}, and the functions f_0, f by ≤ ℓe^{4M} in the relevant local coordinates. All legs j ∈ 𝒥' of γ_{θ_0} end at a time ≤ r_a (their level is ≤ Y), so the conditions for these legs contain only times ≤ r_a+K.
Since they hold for γ_{θ_0} with the constants relaxed by u, they hold for γ_0 with u' = u+G^{−3}. This proves the claim.
By (4.1) and the two claims, 0.1e^{−a−1}E𝒩_a ≤ CG^{38}e^{−Δ}·E_fΣ_b1{(s_0,γ_0) is counted in 𝒩^{(u'),R}_{𝒥'}(f)}·P_g{𝒯_b ≠ ∅} ≤ CG^{38}e^{−Δ}2^{8m_0}e^{−a}E𝒩^{(u'),R}_{𝒥'}. The factors e^{−a} cancel. Summation over a ≤ T³ gives (R). ∎

## 5. Proof of (N): nearly degenerate saddles
Let 0 < δ < G^{−c_*}, Y = j_nΔ ≥ 2log(1/δ), and let (s,γ) be counted in 𝒩^{(u),δ}_𝒥(f). Now the first variation is never small. Let e_b be the unit vector in the direction in which γ leaves s, an eigenvector of DX(s) for λ = 1+|F(s)| = 2+δ_s.

> **Lemma 35.** Let ‖g‖_* ≤ M, h = g/f, and let r_2 be the end of the leg j_n. There is a real number η_*, ϱ_0/2 ≤ η_* ≤ 2ϱ_0, with
>      V_g(r) = λη_*h'(s)e_b/δ_s+O(H²)  for 0 ≤ r ≤ r_2.                                             (5.1)
> The probability P_g that ‖g‖_* ≤ M and |Im V_g(r)| ≥ e^{−3M}/δ for all r ∈ [0,r_2] is at least 0.4.

*Proof.* Let η(r) = γ(r)−s, r ≤ 0. By Lemma 9(i) |η| ≤ ϱ_0e^{3r/2}. By (7.2) X(s+v) = DX(s)v+O(K³|v|²), and γ is the unstable manifold, so η = η_be_b+O(K³|η|²) with a real function η_b > 0, η_b' = λη_b+O(K³|η|²). So (log η_b)' = λ+O(K³|η|), and η_b = η_*e^{λr}(1+O(K³ϱ_0e^{3r/2})), η_* = lim e^{−λr}η_b; as |η(0)| = ϱ_0, η_* ∈ [ϱ_0/2,2ϱ_0].
Hence h'(γ)X = h'(s)e_bλη_*e^{λr}+O(HK³ϱ_0²e^{3r}), because the last bound contains the errors K³|η|², H|η|·|X| and K³ϱ_0e^{3r/2}·η_b (and |η| ≤ Cϱ_0e^{λr}). Multiply by e^{−2r} and integrate over (−∞,0]: since λ−2 = δ_s, V_g(0) = λη_*h'(s)e_b/δ_s+O(H²). For r ≥ 0 |V_g(r)−V_g(0)| ≤ ∫_0^re^{−2v}|h'||X|dv ≤ HK. This is (5.1).
As f'(s) = conj(s)f(s), h'(s) = (g'(s)−conj(s)g(s))/f(s) = ξ/f_s(0), where ξ is the first coefficient of the GEF g_s; so ξ is a standard complex Gaussian variable, and |f_s(0)| = e^{U(s)} ≤ e^{M+1}. Hence |Im(h'(s)e_b)| ≥ e^{−M−1}/100 with probability ≥ 0.95, and then the main term in (5.1) has an imaginary part of the absolute value ≥ ϱ_0e^{−M}/(600δ) ≥ 2e^{−3M}/δ, while the error is ≤ CH² ≤ e^{−3M}/δ, because δ < G^{−c_*}. As P_g{‖g‖_* ≤ M} ≥ ½, the claim follows. ∎

*The window.* Let ℓ_N = δe^{−2Y}G^{−5}. As e^{−Y} ≤ δ², ℓ_N ≤ δ⁵G^{−5}. For complex |ϑ| ≤ 4ℓ_N let f_ϑ = f+ϑg, ‖g‖_* ≤ M. The saddle s_ϑ, |s_ϑ−s| ≤ 2|ϑ|H/δ_s, and the point of γ_ϑ on the normal line of γ at γ(0) are analytic in |ϑ| ≤ δ³e^{−CM} (as in 3.3 of [A2]; the matrix DX(s) has an inverse of the norm ≤ 1/δ_s; by the implicit function theorem s_ϑ is analytic for |ϑ| ≤ δ²e^{−CM}; for |ϑ| ≤ δ³e^{−CM} the eigenvalues of the linearisation at s_ϑ are λ+O(δ²) and −δ_s(1+O(δ)); the unstable manifold is the fixed point of a contraction with the weight e^{−3r/2}, whose constants depend on K and on the gap 2+2δ_s of the eigenvalues, but not on 1/δ_s), and by Cauchy's estimates q(0) = ϑIm V(0)+O(|ϑ|²δ^{−6}e^{CM}) = ϑIm V(0)+O(e^{−2Y}G^{−9}), because |ϑ|²δ^{−6} ≤ 16e^{−4Y}δ^{−4}G^{−10} ≤ 16e^{−2Y}G^{−10}.

> **Lemma 36.** For |ϑ| ≤ 4ℓ_N the separatrix γ_ϑ has the form (7.6) for 0 ≤ r ≤ r_a+2K, with |ω_ϑ|+|σ_ϑ| ≤ G^{−4}, analytic in ϑ, and q_ϑ(r) = e^{−2ρ}ω_ϑ(r) = ϑIm V_g(r)+O(e^{−2Y}G^{−8}).

*Proof.* We argue as in the proof of Lemma 17. By (5.1) |ϑIm V_g(r)| ≤ 4ℓ_NCH²/δ ≤ e^{−2Y}G^{−4.9} for all r. *Assume* |q| ≤ 2e^{−2Y}G^{−4.9}. As ρ ≤ Y+4K³ on [0,r_a+2K], |ω| ≤ e^{2ρ}|q| ≤ G^{−4.8}. The three products in the proof of Lemma 17 are now bounded by
     e^{−2ρ}|ω|² = e^{2ρ}|q|² ≤ e^{−2Y}G^{−9.7},   e^{−2ρ}|ω||ϑ|/x = |ω||ϑ|e^{−ρ−r} ≤ e^{−2Y}G^{−9},   e^{−2ρ}|ϑ|²/x² = |ϑ|²e^{−2r} ≤ e^{−2Y}G^{−9}.
Hence |q'−ϑIm V̇| ≤ e^{−2Y}G^{−8.9}(1+|c_I|+x), and Lemma 16(c) gives |q−ϑIm V_g| ≤ e^{−2Y}G^{−8.5}. This is stronger than the assumption. The bound for σ follows as in Lemma 17. ∎

*End of the proof of (N).* Let g be as in Lemma 35. On the leg [r_a,r_2] let W_ϑ be the trajectory of f_ϑ through γ(r_2), as in (7.10), and φ(ϑ) = e^{−2Y}(ω_ϑ(r_a)−ω^W_ϑ(r_a)). Lemma 18(a), (b) and their proofs remain valid for |ϑ| ≤ 2ℓ_N (in (b) the numbers G^{−7}, G^{−8} are replaced by G^{−4}): φ is analytic, |φ| ≤ e^{−2Y}G^{−4}, φ(0) = 0, φ'(0) = Im V_g(r_2);
and if γ_ϑ, ϑ real, also has the leg j_n, then |φ(ϑ)| ≤ Ge^{−2(Y+Δ)}. By Cauchy's estimate |φ''| ≤ Ce^{−2Y}G^{−4}ℓ_N^{−2} for |ϑ| ≤ ℓ_N. So for |ϑ| ≤ ℓ_NG^{−3/2}
     |φ'(ϑ)−φ'(0)| ≤ Ce^{−2Y}G^{−5.5}/ℓ_N = CG^{−1/2}/δ ≤ e^{−3M}/(2δ) ≤ ½|φ'(0)|.                                    (5.2)
Let N^♯(f,g) be the number of the pairs (s,γ) counted in 𝒩^{(u),δ}_𝒥(f) for which g has the two properties in Lemma 35. As in Section 4, 0.4·E𝒩^{(u),δ}_𝒥 ≤ EN^♯(f,g) = ℓ_N^{−1}EΣ_b|𝒯_b|, where b runs through the families (s_θ,γ_θ)_{θ∈[0,ℓ_N]} (they exist, and δ_{s_θ} changes by ≤ CHK³ℓ_N/δ = CHK³e^{−2Y}G^{−5} ≤ δG^{−6}, because e^{−Y} ≤ δ² and e^{−Y} ≤ e^{−K⁴Δ} ≤ G^{−2}).
Let θ_0 ∈ 𝒯_b. By (5.2), applied to F_{θ_0}, G_{θ_0}, the set 𝒯_b∩[θ_0−½ℓ_NG^{−3/2},θ_0+½ℓ_NG^{−3/2}] has a length ≤ C·Ge^{−2(Y+Δ)}·δe^{3M} = Cℓ_NG^{6}e^{3M}e^{−2Δ}. So |𝒯_b| ≤ ℓ_NG^{7.6}e^{−2Δ}. If 𝒯_b ≠ ∅, then by Lemma 36 the points, the speeds and the numbers c, ρ of γ_{θ_0} and γ_0 differ up to the time r_a+2K by relative errors ≤ G^{−3}/2, and as in Claim 2 the pair (s_0,γ_0) of f = F_0 is counted in 𝒩^{(u'),δ}_{𝒥'}(f).
Hence E𝒩^{(u),δ}_𝒥 ≤ 2.5G^{7.6}e^{−2Δ}E𝒩^{(u'),δ}_{𝒥'}. ∎

## 6. End of the proof of Theorem 6
Let (g1) hold and let s, γ be as in Theorem 6.
*Regular saddles, δ_s ≥ G^{−c_*}.* By Lemma 33 γ has the legs j ∈ 𝒥(γ), |𝒥(γ)| ≥ (T−K^{52}Δ)/Δ ≥ (1−1/50)T/Δ. There are at most (2T²)^{2m_0} ≤ G possibilities for the set 𝒥(γ). For each of them we apply Proposition 34 (R) step by step, first to the largest element; the number of steps is ≤ T², and u stays ≤ T²G^{−3} ≤ 1/100. By (3.4) the outer probability of this case is
     ≤ G·max_𝒥(G^{40}e^{−Δ})^{|𝒥|}·C ≤ CG·exp(−0.98·0.996·T) ≤ Ce^{−0.9T},
because G^{40}e^{−Δ} ≤ e^{−0.996Δ} and log G ≤ T/100.
*Nearly degenerate saddles, e^{−T/4} ≤ δ_s < G^{−c_*}.* Let δ = 2^ie^{−T/4} with δ ≤ δ_s ≤ 2δ; there are ≤ T values of i. Now we use only the legs j with jΔ ≥ 2log(1/δ). By Lemma 33 there are at least (T−2log(1/δ)−T/100)/Δ of them, and Proposition 34 (N) can be used in every step. So for fixed δ the outer probability is
     ≤ G·(G^{8}e^{−2Δ})^{n}·Cδ²,   nΔ ≥ 0.99T−2log(1/δ) ≥ 0.49T,
and this is ≤ CG·exp(−1.99(0.99T−2log(1/δ))−2log(1/δ)) ≤ CG·exp(−1.9T+2log(1/δ)) ≤ CGe^{−1.4T}. The sum over i is ≤ Ce^{−T}.
*Very degenerate saddles, δ_s < e^{−T/4}.* By the Rice formula their expected number in D(0,1) is ≤ C(e^{−T/4})² = Ce^{−T/2}.
Together with P{(g1) fails} ≤ Ce^{−T} this proves Theorem 6. ∎

*Remark.* The rate ½ comes only from the choice of the cut e^{−T/4}. With the cut e^{−(1−ε)T/2} and Δ = C_ε log G the same proof gives the bound C exp(−(1−ε)T) in Theorem 6, for M ≥ C_ε. The rate 1 is the limit of the method: it comes from the case that the first variation is degenerate and the second one is not (|{|φ| ≤ κ}| ~ κ^{1/2}). If the first variation is not small, one gets the rate 2, as for points.

## 7. Proof of Corollary 9
Let c_6 = 1/(2C_6), let T be large and M = T^{c_6}; so M^{C_6} = T^{1/2} ≤ 5T/6 ≤ e^{M}. Let γ be as in the corollary, and suppose that (g1) holds. As in [A2], 3.2, (7.2) holds along γ up to the time T, so by Lemma 9(i) of [A] d|γ−s|/dr ≥ (3/2)|γ−s| as long as |γ−s| ≤ ϱ_0. So γ needs at most the time (2/3)(T/4) = T/6 from the distance e^{−T/4} to the distance ϱ_0 = K^{−5}.
In the clock at K^{−5} the point γ(T) belongs to a time T' ≥ 5T/6. As U decreases along γ and the remaining piece at the time 5T/6 contains the one at the time T', γ satisfies the conditions of Theorem 6 with 5T/6 in place of T. So the outer probability is ≤ Ce^{−5T/12} ≤ Ce^{−T/3}. For small T enlarge C. ∎

## 8. Bearing on the question, and what stays open
1. *(L1) and (SB).* Let 𝓛_T be the event that some saddle s ∈ D(0,1) has a separatrix γ, clock at e^{−T/4}, with diam γ([T,τ(γ))) ≥ ½. By Corollary 9 P*(𝓛_T) ≤ Ce^{−T/3}+P*(𝓛_T, U(γ(T)) < −T^{c_6}). So for separatrices that still have to travel a macroscopic distance only the deep ones are not under control, and for these we have only the price of the depth, ≤ C exp(−cT^{c_6}).
   To get the exponential rate also there one has to treat local constants of f of the order T^{1/2} (this is what a region of depth and irregularity T^{1/2} costs). For separatrices that end near the place where they are slow (diameter < ½ ahead) we only have Theorem 1 of [A], that is, the exponential rate if the initial piece satisfies (i) and (ii).
2. *The farthest neighbour.* In the proof of Corollary 7 of [A2] one may use Theorem 6 in place of Theorem 4. The result has the same form, P{D_z ≥ R} ≤ C exp(−R^{1+c}), because T ≥ M^{C_6} is needed; so the exponent 8/5 now depends only on the *threshold* M^{C_6}, not on the rate: with the threshold T ≥ M^{4}/100 (M = R^{2/5}, T = R²/(64M)) Theorem 6 would give the bound C exp(−cR^{8/5}).
3. *Where the threshold comes from.* The factor per leg is e^{−Δ}G^{40}, and log G has to be larger than log(1/|φ''|) ~ Λ^{5}, the loss in Proposition 25, where Λ is a large power of the local constant K. The windows and boxes need log G ≥ C(K³+M+log T+m_0), and Lemma 33 needs T ≥ CK²m_0Δ. With m_0 = K^{44} these two conditions alone lead to the threshold T ≥ CK^{90}. So for the exponent 8/5 also the number of the slow intervals and the loss of 17K²Δ per slow interval have to be improved, not only Proposition 25.
4. *N saddles.* Nothing new.

## 9. Literature
As in [A], Section 11, and [A2], Section 13. The bound P{τ_w > t} = e^{−2t} for points and the use of Liouville's theorem are from [NSV]. *Verdict:* Theorem 6 and Corollary 9 NEW AS FAR AS WE CAN TELL.

## 10. Steps an auditor should attack hardest
1. Section 3.1: that G and Δ may be decoupled from T, i.e. that 7.2–7.7, 7.9 of [A] and Sections 3–9 of [A2] use only the listed relations.
2. Lemma 33: the number of legs (the growth of Ŷ over the slow intervals, the margins 2K⁴ and 16K²Δ, the levels below y).
3. Claim 2 in Section 4: that the pair at θ = 0 has all earlier legs, with slightly relaxed constants, and that the factor P_g{𝒯_b ≠ ∅} ≤ 2^{8m_0}e^{−a} can be separated from this information (it holds for every fixed f and b).
4. That the accumulated relaxation u ≤ T²G^{−3} is harmless, also in Proposition 25.
5. (5.1): the size of the first variation at a nearly degenerate saddle; that the window ℓ_N is so small that no box is needed.
6. The sum over the sets 𝒥 (only ≤ G of them) and over δ in Section 6.

## 11. Proposed text for the sheet N066 (section "Our progress")
```latex
\emph{Long separatrices.} There are absolute constants $c,C>0$ such that for $T\ge1$ the probability that some saddle in the unit disc has a
descending separatrix that is, $T$ units of time after it has left the disc of radius $e^{-T/4}$ about the saddle, still above the level $-T^{c}$ of $U$ and not closer
than $\frac12$ to its end, is at most $Ce^{-T/3}$. (A given point lives longer than $T$ with the probability $e^{-2T}$.) For deeper separatrices only the bound
$C\exp(-T^{c})$ is known. An exponential bound for all separatrices would give the order $\exp(-\Theta(R^{8/5}))$ for the farthest neighbour.
```
