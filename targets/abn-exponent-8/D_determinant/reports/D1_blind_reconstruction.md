Curated by Paata Ivanisvili

# N131, D1: determinants of time-frequency operators (Theorem 1 and Corollary): blind reconstruction, level 1

STATUS: FINAL, 2:41 to 2:49 AM PT, 31 December 2026. No level 2 request. Read: `blind_inputs/N131_D1_level1.md` (md5 2b79c45934532145d52224ab4690b459) only. Used: the quoted facts F1 to F4, nothing else from earlier work on N131.

## 0. Verdicts
| Claim | Verdict | Level |
|---|---|---|
| Theorem 1 | **PROVED** (Sections 1 to 3) from F2, F3, F4 | 1 |
| Corollary | **PROVED** (Section 4) from Theorem 1 and F1 | 1 |

Plan. k_S(x,x) = sup{|F(x)|²: F in PW_{tT}, ||F||_S <= 1}. If an end point of S moves outwards, dD = k_S(end point) d(end point). Move the rightmost component [a,b] of S to the left; D changes by k(a)-k(b). Reflection at the centre of [a,b] and gluing (F3, F4) give k^T(b) <= k^{T_{2 eta}}(a)+tiny. The loss k^{T_{2 eta}}(a)-k^T(a) is small after integration over the enlargement s of S. So D does not decrease (up to o(t²)) until the gap is closed; repeat.

## 1. The kernel and the derivative of D
All finite unions consist of closed intervals. For finite unions S, T let k_S^{T}(x,y) be the reproducing kernel of the Hilbert space (PW_T,‖·‖_S), that is the kernel of Q_T(1−Q_TP_SQ_T)^{−1}Q_T (‖F‖_S² = ⟨(1−Q_TP_SQ_T)F,F⟩, and 1−Q_TP_SQ_T ≥ δ > 0). So
(1.1) k_S^T(x,x) = sup{|F(x)|²: F ∈ PW_T, ‖F‖_S ≤ 1}.
*Monotonicity:* k_S^T(x,x) and D(S,T) increase with S and with T. (For D: P_SQ_TP_S increases with T; D(S,T) = D(T,S).)
**Lemma 1.1.** If A ∩ S is a null set, D(S∪A,T)−D(S,T) = −log det(1−P_Ak_S^TP_A). *Proof.* −log det(1−P_SQ_TP_S) = −log det(1−Q_TP_SQ_T); factor 1−Q_TP_{S∪A}Q_T = B^{1/2}(1−B^{−1/2}Q_TP_AQ_TB^{−1/2})B^{1/2}, B = 1−Q_TP_SQ_T on PW_T, and det(1−XX^*) = det(1−X^*X). ∎
For small |A| the right side is ∫_Ak_S^T(x,x)dx+O(|A|²), locally uniformly in S. k_S^T(x,x) is continuous in x and in the end points of S. Hence *D(S,T) is C¹ in the end points of S (as long as components do not meet), and*
(1.2) ∂D/∂(end point e, moved outwards) = k_S^T(e,e).
**Lemma 1.2 (uniform bounds).** Let Ĵ be a bounded interval, g > 0. There are C, t_0 with the following properties for t ≥ t_0.
(a) If S ⊂ Ĵ and b is the right end point of S, then k_S^{tT}(b,b) ≤ Ct².
(b) If S ⊂ Ĵ, and all gaps of T have the length ≥ g, T_η = T+[−η,η], 0 ≤ η ≤ g/8, then 0 ≤ D(S,tT_η)−D(S,tT) ≤ Cηt².
*Proof.* (a) S ⊂ [b−|Ĵ|,b]; by monotonicity and translation k_S^{tT}(b,b) ≤ k_{[−|Ĵ|,0]}^{tT}(0,0) ≤ Ct² by (F2) for this one pair of sets.
(b) D(S,tT_η) = D(T_η,tS). By (1.2) its derivative in η is the sum over the end points ξ of T_η of k_{T_η}^{tS}(ξ,ξ) ≤ k_{T_η}^{tĴ}(ξ,ξ). Let ξ be a right end point of T_η. The next component is at a distance ≥ g−2η ≥ g/2, so T_η ⊂ ξ+M_0, M_0 = [−R,0]∪[g/2,R] with a fixed large R; so k_{T_η}^{tĴ}(ξ,ξ) ≤ k_{M_0}^{tĴ}(0,0) ≤ Ct² by (F2) for the pair M_0, Ĵ. In the same way for left end points. ∎

## 2. The key lemma
Let S be a finite union with the rightmost component [a,b], c = (a+b)/2. Then S^r∩(−∞,c) = [a,c) ⊂ S, so (F3) applies with this c. For s > 0 smaller than half of all gaps let S_s = S+[−s,s], a_s = a−s, b_s = b+s (the same c). Let T = T_1∪…∪T_N be the components of T.
**Lemma 2.1.** Let η > 0 be small, let t run through a sequence for which the inequality in (F3) holds for a fixed s (for every fixed R). Then for large t of this sequence
k_{S_s}^{tT}(b_s,b_s)^{1/2} ≤ (1+e^{−c_1t})·k_{S_s}^{tT_{2η}}(a_s,a_s)^{1/2}+e^{−c_1t}, c_1 = c_1(η,S,T) > 0.
*Proof.* Let F ∈ PW_{tT}, ‖F‖_{S_s} = 1, |F(b_s)|² = k_{S_s}^{tT}(b_s,b_s). G(w) = conj F(2c−w̄) ∈ PW_{tT}, |G(a_s)| = |F(b_s)|. By (F3) |𝐆(w)|_{s,w} ≤ e^{ε_tt} for Re w ≤ c, |w| ≤ R, ε_t → 0; and for all w |𝐆(w)|_{s,w} ≤ ‖G‖_{S_s} ≤ ‖G‖_2 = ‖F‖_2 ≤ e^{Ct} by (F2).
*Weight.* Let ϱ = (b−a)/4, U(w) = |Im((w−c)²−ϱ²)^{1/2}|: subharmonic in ℂ, harmonic off [ℝ∖(c−ϱ,c+ϱ)], 0 on ℝ∖(c−ϱ,c+ϱ), U ≤ |Im w|+ϱ. For Re w ∈ [c−ϱ/2,c], y = Im w: U² ≥ y²+ϱ²−ϱ²/4, so U ≥ ½(|y|+ϱ). Put ϕ = 2πηtU.
*Cut-off.* χ = χ(Re w), χ = 1 for Re w ≤ c−ϱ/2, χ = 0 for Re w ≥ c. The strip Σ = {c−ϱ/2 ≤ Re w ≤ c} has a distance ≥ ϱ from ℝ∖S_s and from a_s. By (F4) and Hörmander's theorem with the metric |·|²_{s,w}e^{−2ϕ}(1+|w|²)^{−2} there is 𝐮 = (u_1,…,u_N) with ∂̄𝐮 = 𝐆∂̄χ and
(2.1) ∫|𝐮|²_{s,w}e^{−2ϕ}(1+|w|²)^{−2}dA ≤ C∫_Σ|𝐆|²_{s,w}e^{−2ϕ}dA.
On Σ 2ϕ ≥ 2πηt(|y|+ϱ). Choose R = R(η) so large that |y| ≥ 2C/(πη) for w ∈ Σ, |w| ≥ R. Then the right side is ≤ C′e^{2ε_tt−2πηϱt}+C′∫_{|y|≥2C/(πη)}e^{2Ct−2πηt(|y|+ϱ)}dy ≤ e^{−πηϱt} for large t.
*Values of u = Σu_j on ℝ∖S_s and at a_s.* Let x be in the closure of ℝ∖S_s. In B = B(x,t^{−2}) 𝐮 is holomorphic, ϕ ≤ C (U is smooth near x and 0 at x), and |u(w)| ≤ q(w)|𝐮(w)|_{s,w}, q(w) = sup{|F_*(w)|: F_* ∈ PW_{tT}, ‖F_*‖_{S_s} ≤ 1}. By (F4) and (F2) q(w) ≤ t^Cexp(Ct|w−x|^{1/2})q(x) ≤ t^{C}. So the mean value property and (2.1) give
(2.2) |u(x)| ≤ t^C(1+|x|)²e^{−πηϱt/2}.
*The function H.* H_j = χG_j−u_j is entire. With q_j(w) = sup{|F_{*,j}(w)|: ‖F_*‖_{S_s} ≤ 1} ≤ e^{Ct}exp(2πt·max_{ξ∈T_j}(−ξIm w)) (‖F_{*,j}‖_2 ≤ ‖F_*‖_2 ≤ e^{Ct}) and |u_j| ≤ q_j|𝐮|_{s,w}, the mean value property over discs of the radius 1 for H_j, (2.1) and U ≤ |Im w|+ϱ give
|H_j(w)| ≤ C_t(1+|w|)²exp(2πt·max_{ξ∈T_j}(−ξIm w)+2πηt|Im w|).
Let m(w) = (sin z/z)^4, z = πηt(w−a_s)/2: m(a_s) = 1, |m| ≤ 1 on ℝ, |m(x)| ≤ C(1+|x−a_s|)^{−4} for real x and t ≥ 1/η, exponential type 2πηt. So mH_j ∈ L²(ℝ), and by the Paley–Wiener theorem its spectrum is in tT_j+[−2ηt,2ηt]. Hence H := mΣ_jH_j ∈ PW_{tT_{2η}}, and on ℝ H = m(χG−u).
*Its norm.* If x ∉ S_s and χ(x) ≠ 0, then x < c, so x < a_s and 2c−x > b_s, 2c−x ∉ S_s. So ∫_{ℝ∖S_s}|χG|² ≤ ∫_{y>b_s}|F(y)|²dy ≤ 1, and with (2.2) ‖H‖_{S_s} ≤ 1+t^Ce^{−πηϱt/2}. *Its value:* |H(a_s)| = |G(a_s)−u(a_s)| ≥ |F(b_s)|−t^Ce^{−πηϱt/2} (χ(a_s) = 1). By (1.1) for tT_{2η}: k_{S_s}^{tT_{2η}}(a_s,a_s)^{1/2} ≥ |H(a_s)|/‖H‖_{S_s}. This is the claim. ∎
*Remark.* The gain comes from the enlargement of T by 2η: the weight ϕ is 0 on ℝ∖S_s and ≥ cηt on the strip where G is cut off, so the error e^{o(t)} of (F3) is beaten, and for large |Im w| even the trivial bound e^{Ct} is enough.

## 3. Proof of Theorem 1
**3.1. One step.** *Let S have M ≥ 2 components. For every small s_0 > 0 there is a finite union S′ with at most M−1 components, |S′| ≤ |S|+(4M+1)s_0, D(S,tT) ≤ D(S′,tT)+o(t²).*
Let [a,b] be the rightmost component of S, S⁻ the union of the others, g_0 the last gap. s_0 is so small that 5s_0 < g_0 and 4s_0 < all other gaps of S. Let τ_1 = g_0−5s_0 and for 0 ≤ τ ≤ τ_1, s_0 ≤ s ≤ 2s_0
S(τ) = S⁻∪[a−τ,b−τ], S(τ)_s = S(τ)+[−s,s], a_{τ,s} = a−τ−s, b_{τ,s} = b−τ+s.
All these sets lie in one interval Ĵ, and the components of S(τ)_s do not meet (the last gap is ≥ s_0). Write k^T(·) for k_{S(τ)_s}^{tT}(·,·). By (1.2)
∂_τD(S(τ)_s,tT) = k^T(a_{τ,s})−k^T(b_{τ,s}). So
(3.1) ∫_{s_0}^{2s_0}[D(S_s,tT)−D(S(τ_1)_s,tT)]ds = ∫_0^{τ_1}∫_{s_0}^{2s_0}[k^T(b_{τ,s})−k^T(a_{τ,s})]ds dτ ≤ A_1+A_2,
A_1 = ∫∫[k^{T_{2η}}(a_{τ,s})−k^T(a_{τ,s})]ds dτ, A_2 = ∫∫[k^T(b_{τ,s})−k^{T_{2η}}(a_{τ,s})]^+ds dτ, η > 0 small and fixed.
*A_1.* For fixed τ and T′ = T or T_{2η} ∂_sD(S(τ)_s,tT′) is by (1.2) the sum of k^{T′} over all end points of S(τ)_s. Every difference k^{T_{2η}}−k^T is ≥ 0. So the inner integral is ≤ [D(S(τ)_s,tT_{2η})−D(S(τ)_s,tT)]_{s=s_0}^{s=2s_0} ≤ Cηt² (Lemma 1.2(b); the value at s_0 is ≥ 0). Hence A_1 ≤ Cτ_1ηt², C independent of η, t.
*A_2 = o(t²) for fixed η, s_0.* Let Ψ_t(τ,s) = t^{−2}[k^T(b_{τ,s})−k^{T_{2η}}(a_{τ,s})]^+. By Lemma 1.2(a) 0 ≤ Ψ_t ≤ C. I show ∫_{s_0}^{2s_0}Ψ_t(τ,s)ds → 0 for every τ; then A_2 = t²∫∫Ψ_t = o(t²) by dominated convergence. Suppose ∫Ψ_{t_n}(τ,s)ds ≥ ϑ > 0 for a sequence t_n → ∞. Apply (F3) to S(τ), c = (a+b)/2−τ and this sequence: there are a subsequence and a set 𝒜 ⊂ [s_0,2s_0] of admissible s with |[s_0,2s_0]∖𝒜| ≤ ϑ/(2C). For s ∈ 𝒜 Lemma 2.1 gives k^T(b_{τ,s}) ≤ k^{T_{2η}}(a_{τ,s})+(terms ≤ Ct²e^{−c_1t}+C e^{−c_1t}t), where k^{T_{2η}}(a_{τ,s}) ≤ k^T(b_{τ,s}) ≤ Ct² may be assumed; so Ψ_t(τ,s) → 0 along the subsequence. By dominated convergence limsup∫Ψ_t ds ≤ C·ϑ/(2C) = ϑ/2, a contradiction.
*Conclusion.* D(S,tT) ≤ D(S_s,tT), and D(S(τ_1)_s,tT) ≤ D(S′,tT) with S′ := S(τ_1)_{2s_0}∪(its last gap, of the length s_0). |S′| ≤ |S|+4Ms_0+s_0. By (3.1) s_0[D(S,tT)−D(S′,tT)] ≤ Cτ_1ηt²+o(t²). S′ does not depend on η; divide by s_0t², let t → ∞, then η → 0. ∎
**3.2. End of the proof.** Let ϑ ∈ (0,|S|]. Apply 3.1 at most M−1 times, each time with s_0 so small that the measure grows by ≤ ϑ/M. The result is an interval J_1 with |J_1| ≤ |S|+ϑ and D(S,tT) ≤ D(J_1,tT)+o(t²). By monotonicity we may take |J_1| = |S|+ϑ, J ⊂ J_1. By (1.2) and Lemma 1.2(a) (for right end points; left end points by reflection) D(J_1,tT)−D(J,tT) ≤ Cϑt² with C independent of ϑ. So limsup_{t→∞}t^{−2}[D(S,tT)−D(J,tT)] ≤ Cϑ for every ϑ > 0. ∎ **Theorem 1: PROVED** (from F2, F3, F4).

## 4. The Corollary
Let J, J′ be intervals with |J| = |S|, |J′| = |T|. By Theorem 1 and D(J,tT) = D(tT,J) = D(T,tJ), and by Theorem 1 for the pair (T,J) in the place of (S,T):
D(S,tT) ≤ D(J,tT)+o(t²) = D(T,tJ)+o(t²) ≤ D(J′,tJ)+o(t²).
By (F1) with n = |J′|·t|J| = t|S||T| the right side is (πt|S||T|)²/8+O(log(2+t))+o(t²). ∎ **Corollary: PROVED** (from Theorem 1 and F1).

## 5. Use of the facts, remarks
– (F1): only for the Corollary. (F2): Lemma 1.2, the bound ‖G‖_2 ≤ e^{Ct}, q(x) ≤ Ct, growth of H_j. (F3): only for the centre c of the *rightmost* component, for one fixed R = R(η) (I read (F3) as valid for every fixed R), and with the statement on the measure of the admissible s. (F4): the L² theorem for ∂̄ with the metric |·|_{s,w}, and the equicontinuity (only for |w−w′| ≤ t^{−2}).
– Constants in (F2) may depend on S and T. The proof uses (F2) only for finitely many fixed pairs ([−|Ĵ|,0] with T; M_0 with Ĵ and its mirror image; and for each fixed (τ,s) the pair S(τ)_s, T); uniformity comes from monotonicity and translation.
– The error terms o(t²) are not effective, because (F3) is not.
– *Numerical attempt to refute (not a part of the proof):* D(S,tT)−D(J,tT) for 14 random pairs (S with 2 or 3, T with 1 to 3 intervals, |S| = |T| = 1, t = 3 and 6, 400 bits): always negative, at t = 6 between −0.70t² and −0.18t². For two intervals D = 20.64, 80.03 for n = 4, 8; (πn)²/8 = 19.74, 78.96, in agreement with (F1).

End: 2:49 AM PT, 31 December 2026.
