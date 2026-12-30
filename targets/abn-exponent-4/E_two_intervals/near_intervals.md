Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/near_intervals.md` (md5 03e16574acd67b1d847bf47509a883de). The additions of the hostile audit E2 are carried out and marked [FIX E2-...]. No statement is changed. See `../AUDIT.md`.

# N131: Σ close to an interval, any numbers of components (fourth round, constructor A, addendum to constructor_A.md)

**Status.** Proved here: the exponent π for ALL finite unions S and all Σ that fill almost all of their hull, |hull Σ| ≤ (1+κ_1)|Σ|, whatever the numbers of components of S and Σ are (Theorem 12); hence, with a uniform constant C(ε), for all measurable S and all measurable Σ of this kind (Proposition 13). The simpler symmetric case (Theorem 11) is proved first. The constants κ_0, κ_1 are absolute, but tiny and not computed. The proofs of Theorems 11, 12 use no computer (Lemma 10 is used with an absolute constant, see Section 17). Section 18: the Main Theorem is stable (Corollary 14). κ* = π for all pairs is not proved.

Setting, notation, (F1)–(F4), Theorems 3, 7 and Lemmas 7, 8, 12 are those of constructor_A.md.

**Theorem 12.** There is an absolute constant κ_1 > 0 such that A(S,Σ) ≤ |S||Σ|/2 for all finite unions of intervals S and all finite unions of intervals Σ with |hull Σ| ≤ (1+κ_1)|Σ|. The numbers of components are arbitrary, and the roles of S and Σ can be exchanged. Consequently, for every ε > 0 there is C(ε) with
 (17.0) C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for EVERY measurable S of finite measure and EVERY measurable Σ with |hull Σ| ≤ (1+κ_1/2)|Σ|.

**Corollary 14 (sets that almost fill two intervals).** For every q_0 ∈ (0,½] there is κ(q_0) > 0, and for every ε > 0 there is C(ε,q_0), such that (17.0) holds with C(ε,q_0) for every measurable S and every measurable Σ contained in two intervals J_1, J_2 (at any distance) with |J_1|+|J_2| ≤ (1+κ(q_0))|Σ| and q_0(|J_1|+|J_2|) ≤ |J_2| ≤ |J_1|.

**Theorem 11 (symmetric case).** There is an absolute constant κ_0 > 0 such that A(S,Σ) ≤ |S||Σ|/2 for all finite unions S and Σ with |hull S| ≤ (1+κ_0)|S| and |hull Σ| ≤ (1+κ_0)|Σ|.

Theorem 11 is proved in Sections 12–16, Theorem 12 in Section 17, Corollary 14 in Section 18. [FIX E2-6] Corollary 14 uses the Main Theorem of constructor_A.md, whose proof is computer-assisted, more exactly the margins in this proof.

By scaling let |S| = |Σ| = 1. C, c denote absolute positive constants; C_η, c_η may depend on the number η fixed in Section 16.

## 12. A closed system of inequalities

**Lemma 13.** (S1) Let J be the hull of some consecutive components of Σ and A_η(Σ,S) ≤ b uniformly for η ∈ Σ∖J. Then A_y(S,Σ) ≤ |J|u_S(y)+b for y ∈ S.
(S2) Let B be the hull of some consecutive components of S, ℓ ≥ 0 a bounded function on ℝ∖B that is nonincreasing to the right of B and nondecreasing to the left of B, and A_y(S,Σ) ≤ ℓ(y) uniformly for y ∈ S∖B. Then A_x(S,Σ) ≤ u_B(x)+E_xℓ(X_τ) for x ∈ S∩B, exit from B.
(S3) A_y(S,Σ) ≤ |hull Σ|u_S(y) for y ∈ S.
All this holds with the roles of S and Σ exchanged.
*Proof.* (S3) is the one-interval bound. (S1) is proved like Theorem 7 and 9.1(B): let F ∈ PW_{tΣ}, ∫_{ℝ∖S}|F|² ≤ 1, F = F_J+F′, F_J the part with frequencies in tJ. As in 9.1(B), sup_ℝlog|F′| ≤ πt(b+o(1)). (The assumption on Σ∖J is used for S itself.) By Lemma 1 |F_J| ≤ |F|+|F′| ≤ e^{πt(b+Ch+o(1))} on ℝ∖S_h, by (F3) log|F_J| ≤ πt(|J|u_{S_h}+b+Ch+o(1)); let t → ∞, then h → 0. (S2) is Theorem 3 with exchanged roles. There B was a component; the proof does not use this: put ϱ = 0 on tB. Gaps inside B do no harm, since only an upper bound for ∫|f^|²ϱ is needed. (|Σ| = 1.) ∎

For a set B of this kind and a finite union T let ũ denote the *outward majorant* of u_T off B: ũ(y) = sup{u_T(y′) : y′ ∈ T, y′ ≥ y} to the right of B, and sup over y′ ≤ y to the left of B.

## 13. The half-line lemma

Let P ⊂ (0,∞) be a finite union of closed intervals P_1 < … < P_M (the components), e_0 = 0, e_i the right end point of P_i, g_i > 0 the length of the gap (e_{i−1},e_i−|P_i|) in front of P_i, H = (−∞,0)∪P. Let v = v_H be the positive harmonic function in D_H with v = 0 on ℝ∖H and v(−x) = x^{1/2}+O(x^{−1/2}), x → +∞ (v is the function with v(w²) = u_G(w), Im w > 0, G = P^{1/2}∪(−P^{1/2}): both sides are positive harmonic in the half-plane, vanish on ℝ∖G, have normal derivative 0 on G by symmetry, and behave like |Im w| at ∞). Put ṽ(s) = sup{v(y) : y ∈ P, y ≥ s} for s > 0 (0 if there is no such y) and
  K(P) = π^{-1}∫_0^∞ṽ(s)s^{−1/2}ds = (2/π)∫_0^∞ũ_G(w)dw, ũ_G(w) = sup_{|w′|≥|w|}u_G(w′).
For an interval (−∞,e) and x < e let E_x denote the expectation for the exit from (−∞,e); the exit density at s > e is π^{-1}(e−x)^{1/2}(s−e)^{−1/2}(s−x)^{−1}.

**Lemma 14.** K(P) ≤ ½|P|−.059·Ξ(P), Ξ(P) = ∫_Pmin(1,ρ(y))dy, ρ(y) = Σ_{i≤j}g_i/(y−e_{i−1}) for y ∈ P_j. [FIX E2-1: The case g_1 = 0 is allowed (by approximation, or with D = 0 in Step 1); in the iteration P always denotes a set of the same kind.]

*Step 1 (shift).* Let D = g_1^{1/2}, G^+ = P^{1/2}, L = |G^+|, G_1^+ = G^+−D, P′ = {(s^{1/2}−D)² : s ∈ P}. The map G → G_1 = G_1^+∪(−G_1^+) that shifts G^+ by −D and −G^+ by D is a contraction. By Lemma 7 u_G(w) ≤ u_{G_1}(w−D) on G^+, and by (F1) u_G ≤ ½|G| = L. So
  K(P) ≤ (2/π)(D·L+∫_0^∞ũ_{G_1}) = (2/π)DL+K(P′), and |P|−|P′| = ∫_{G^+}(2w−2(w−D))dw = 2DL, hence
 (13.1) ½|P|−K(P) ≥ ½|P′|−K(P′)+(½−π^{-1})(|P|−|P′|).
*Step 2 (new base).* The first component of P′ is [0,e]; let P″ = (P′∖[0,e])−e. *Then K(P′) ≤ ½e+K(P″).* Let H′ = (−∞,0)∪P′, v′ = v_{H′}, and let ṽ′ be its majorant; H′ is (−∞,e)∪(P″+e) up to a point. Let V(x) = (e−x)^{1/2}+E_x[ṽ′(X_τ)], x < e (exit from (−∞,e)). By the maximum principle v′ ≤ V on H′∩(−∞,e), because v′ ≤ ṽ′ on (e,∞). *V is nonincreasing on (−∞,e).* Put x = e−τ², s = e+w²: V = τ+P_τ[φ](0), where φ(w) = ṽ′(e+w²) and P_τ is the Poisson kernel. We have φ = ũ_{G′}, G′ = ±(P″)^{1/2}, and dV/dτ = P_τ[1−Λφ](0), Λ = |d/dw|. So it is enough that Λφ ≤ 1 almost everywhere. If φ(w) = u_{G′}(w), w ∈ G′, then φ ≥ u_{G′} with equality at w, and Λφ(w) ≤ Λu_{G′}(w) = 1. Where φ = 0, Λφ ≤ 0. Every other point |w| lies in an interval (w_0,w_1) on which φ is a constant h, with φ > h on [0,w_0) and h = u_{G′}(w_1) a local maximum of u_{G′}. For w ∈ (w_0,w_1)
  πΛφ(w) = ∫_{|t|>w_1}(h−φ(t))(w−t)^{−2}dt−∫_{|t|<w_0}(φ(t)−h)(w−t)^{−2}dt.
The first integral is ∫_{w_1}^∞(h−φ(t))[(t−w)^{−2}+(t+w)^{−2}]dt and increases with w, the second one decreases with w. So Λφ(w) ≤ Λφ(w_1) ≤ 1 (φ is C^{1,1} near w_1 [FIX E2-2: w_1 is the last point where h is attained; u_{G′} is real analytic and not constant near w_1, so it decreases strictly to the right of w_1, and φ = u_{G′} there]). This proves that V is nonincreasing. As V(x) → ṽ′(e+) for x → e, we get V ≥ ṽ′ on (0,e). Finally we compare the coefficients of |x|^{−1/2} for x → −∞ in
  V(x) = (e−x)^{1/2}+E_x[ṽ′; exit from (−∞,e)] = |x|^{1/2}+E_x[V·1_{(0,e)}+ṽ′·1_{(e,∞)}; exit from (−∞,0)]:
½e+K(P″) = π^{-1}∫_0^eV(s)s^{−1/2}ds+π^{-1}∫_e^∞ṽ′(s)s^{−1/2}ds ≥ K(P′).
*Step 3 (iteration).* So ½|P′|−K(P′) ≥ ½|P″|−K(P″), and P″ has M−1 components. After M repetitions of Steps 1, 2 nothing is left. By (13.1) ½|P|−K(P) ≥ (½−π^{-1})·(total loss of mass in the shifts). Follow a point y ∈ P_j. Let W_l be its distance to the end point of the base before the l-th shift, D_l² the length of the first gap at this moment (it is what remains of the l-th gap), δ_l = D_l/W_l^{1/2} ∈ (0,1), l ≤ j. The shift s ↦ (s^{1/2}−D_l)² multiplies the length element at y by 1−δ_l. So
 (13.2) ½|P|−K(P) ≥ (½−π^{-1})∫_P(1−F(y))dy, F(y) = Π_{l≤j}(1−δ_l).
*Step 4 (the loss of mass).* *We have ρ(y) ≤ 2.54·(−log F(y)).* Consider the moment before the l-th shift. Write D = D_l, W = W_l, δ = δ_l. For i ≥ l let g_i now be the present length of the i-th gap, s_i ≥ 0 the distance of its left end point from the end of the base, a_i = W−s_i, X_l = Σ_{l≤i≤j}g_i/a_i. So s_l = 0, g_l/a_l = δ², X_1 = ρ(y), X_{j+1} = 0. For i > l we have s_i ≥ D², and the shift changes g_i and a_i into
  g_i(1−2D/((s_i+g_i)^{1/2}+s_i^{1/2})), a_i(1−2D/(W^{1/2}+s_i^{1/2})).
As 2D/(W^{1/2}+s_i^{1/2}) ≤ 2δ/(1+δ), the quotient g_i/a_i decreases by at most
  (g_i/a_i)·((1+δ)/(1−δ))·2D(W^{1/2}−(s_i+g_i)^{1/2})/[((s_i+g_i)^{1/2}+s_i^{1/2})(W^{1/2}+s_i^{1/2})] ≤ ((1+δ)/(1−δ))·2DΔ_i/W, Δ_i = (s_i+g_i)^{1/2}−s_i^{1/2};
here g_i = Δ_i((s_i+g_i)^{1/2}+s_i^{1/2}), a_i = (W^{1/2}−s_i^{1/2})(W^{1/2}+s_i^{1/2}) and s_i+g_i ≥ s_i were used. The intervals of length Δ_i are disjoint in (D,W^{1/2}), so ΣΔ_i ≤ W^{1/2}(1−δ), and the sum of all decreases is ≤ 2δ(1+δ). The passage to the new base does not change g_i, a_i. Hence X_l ≤ δ_l²+2δ_l(1+δ_l)+X_{l+1}, and ρ(y) = X_1 ≤ Σ_l(2δ_l+3δ_l²). Since 2δ+3δ² ≤ 2.54·(−log(1−δ)) on (0,1), the claim follows.
So 1−F ≥ 1−e^{−ρ/2.54} ≥ (1−e^{−1/2.54})min(1,ρ) ≥ .325min(1,ρ), and (½−π^{-1})·.325 ≥ .059. ∎

*Test* [numerical, no part of the proof]: in 9900 random sets P with at most 5 components the quotient (½|P|−K(P))/Ξ(P) was ≥ .334.

**Lemma 15 (many gaps).** Let n ≤ M, γ = g_1+…+g_n, let q_n be the measure of the part of P to the right of the n-th gap, and γ ≤ ηq_n, 0 < η < 1. Then Ξ(P) ≥ γ(log(1/η)−1).
If only g_1 = g and |P| are known: Ξ(P) ≥ g log(1+|P|/g).
*Proof.* Let Γ be the union of the gaps, A(y) = sup{|Γ∩(t,y)|/(y−t) : 0 ≤ t < y}. The supremum is attained for t = some e_{i−1} (moving t to the left end point of a gap, or out of P to the next gap, does not decrease the quotient), and then all gaps in (t,y) have y−e_{l−1} ≤ y−t. So A(y) ≤ min(1,ρ(y)). With t = 0: A(y) ≥ r/(r+m) if there are the total gap length r and the mass m between 0 and y; r ≥ g gives the second claim.
For the first claim remove the gaps with numbers > n, that is, contract them to points. This maps y to y′ and P onto a set P* with |P*| = |P|; let Γ* be the union of the remaining gaps, |Γ*| = γ. If we remove the length r* from (t,y)∩Γ, the quotient |Γ∩(t,y)|/(y−t) ≤ 1 does not increase; so A(y) ≥ A*(y′), the same function for Γ*. Let N be the right end point of P* and η < λ < 1. The function Φ(y) = |Γ*∩(0,y)|−λy satisfies Φ(N) < Φ(t) for t < N: if t lies to the right of the n-th gap, this is clear; otherwise |Γ*∩(t,N)| ≤ γ ≤ ηq_n < λ(N−t). By the rising sun lemma E_λ = {y ∈ (0,N) : A*(y) > λ} is a union of intervals (a,b), b < N, with |Γ*∩(a,b)| = λ(b−a), and Γ* ⊂ E_λ up to a null set. Hence |E_λ| = γ/λ and |P*∩E_λ| = γ(1/λ−1). Integration over λ gives Ξ(P) ≥ ∫_{P*}A* ≥ γ∫_η^1(1/λ−1)dλ ≥ γ(log(1/η)−1). ∎

## 14. Bases of finite length

Let B = (α,β), ℓ = |B| ∈ [1/4,3], and let P ⊂ (β,∞) be a finite union of closed intervals. Put v(s) = (s/(s+ℓ))^{1/2}, G^+ = {v(y−β) : y ∈ P}, G = G^+∪(−G^+), P^v = {v² : v ∈ G^+} ⊂ (0,∞), and ϱ(v) = ℓ(1+v²)(1−v²)^{−2}.

**Lemma 16.** (i) For U = u_{B∪P} and y ∈ P, w = v(y−β): U(y) = ∫_GG_G(w,w′)ϱ(w′)dw′, where G_G ≥ 0 is the Green function of Λ = |d/dw| on G. Hence ℓu_G(w) ≤ U(y) ≤ sup_Gϱ·u_G(w).
(ii) Let T = B∪P∪P_L, where P_L is a finite union to the left of B, |P_L| ≤ 1/10, |P| ≤ 1/100. Let y ∈ P, y ≤ β+1/100, let r > 0 be the total length of the gaps between β and y, and let μ be the measure of the set of those y′ ∈ P for which the total gap length between β and y′ is ≥ r/2. Then u_T(y) ≤ 3μr^{−1/2}.
*Proof.* (i) The map w = ((z−β)/(z−α))^{1/2} maps D_B conformally onto the upper half-plane ℂ_+; the two sides of (β,∞) go to (−1,1), β to 0, ∞ to ±1. We have ((z−α)(z−β))^{1/2} = ℓw/(1−w²), so u_B becomes q(w) = Im(ℓw/(1−w²)), and ∂q/∂Im w = ϱ on (−1,1). In the coordinate w the function U is q+P[U·1_G] (Poisson integral), since U−u_B is bounded and harmonic in D_B. By symmetry with respect to ℝ its normal derivative vanishes on P. Therefore ϱ−ΛU = 0 on G, U = 0 on ℝ∖G. As Λu_G = 1 on G and ϱ ≥ ℓ, the rest follows.
(ii) We remove the gaps between β and y up to the gap length r/2, and all gaps to the left of B; we move the components to the right of y to the component of y, and merge the components between the new base and y (Lemmas 7, 8). We get an interval B′ of length ℓ′ ∈ [1/4,3.2] and an interval Q at distance r/2 to the right, |Q| ≤ μ, y ∈ Q, and u_T(y) ≤ max_Qu_{B′∪Q}. In the coordinate w for B′ and in the notation of Section 13 let Q^v be the image of Q, g its distance from 0, h = max u_G = max_{Q^v}v_H. Then ṽ_H = h on (0,g], so (2/π)hg^{1/2} ≤ K(Q^v) ≤ ½|Q^v| by Lemma 14. Here |Q^v| = ∫_Qℓ′(s+ℓ′)^{−2}ds ≤ μ/ℓ′, g = (r/2)/(r/2+ℓ′) ≥ r/(2.1ℓ′) and ϱ ≤ 1.2ℓ′. By (i) u_T(y) ≤ 1.2ℓ′·(π/4)(μ/ℓ′)(2.1ℓ′/r)^{1/2} ≤ 3μr^{−1/2}. ∎

**Lemma 17.** There are absolute constants c_0, C with the following property. Let T = P_L∪B∪P_R be a finite union, B an interval, |B| ∈ [1/4,2], P_R and P_L to the right and to the left of B, contained in the σ-neighbourhood of B, |P_R|+|P_L| = q, q+σ ≤ c_0. Let t ≥ 4q, and let f be the measure of the set of all y ∈ P_R∪P_L such that the total gap length between B and y is ≥ t/4. Then with the outward majorant ũ of u_T off B, for all x ∈ B
 (14.1) u_B(x)+E_x[ũ(X_τ)] ≤ ½(|B|+q)−.05(Ξ(P_R)+Ξ(P_L))+C(q²+tq+σf), exit from B.
Here Ξ(P_R) is formed with β as origin, and Ξ(P_L) in the same way after a reflection. Moreover, let x ∈ B have distance ≥ |B|/8 from both end points. Then E_x[ũ] ≤ Cq, and E_x[ũ_t] ≤ Cf for the outward majorant ũ_t of the restriction of u_T to the points at distance > t from B.
*Proof.* We treat the right side; q_R = |P_R|, q_L = |P_L|. Let B_+ = (α−q_L,β), ℓ_+ = ℓ+q_L, U = u_{B_+∪P_R}. By Lemma 7 u_T ≤ U on P_R. We use the coordinate w = v(s), s = y−β, for the base B_+. "Far" means s > t; G_f ⊂ G is the far part, φ(w) = sup{u_G(w′) : w′ ∈ G_f, |w′| ≥ |w|}.
*Far points.* If y ∈ P_R is far, s = r+m with the gap length r and the mass m ≤ q ≤ t/4 between B and y, so r ≥ 3s/4 and r/2 ≥ t/4. By Lemma 16(ii) (for B_+∪P_R) and (i)
 (14.2) ℓ_+u_G(w) ≤ U(y) ≤ 4f s^{−1/2}.
*We have ∫_0^∞φdw ≤ Cf.* Put ζ = w², and let ζ_1 be the infimum of the far part of P^v. On (0,ζ_1) φ is constant, and by (14.2) φ ≤ Cfζ_1^{−1/2}; so ½∫_0^{ζ_1}φζ^{−1/2}dζ ≤ Cf. On (ζ_1,∞) we replace ζ^{−1/2} by (ζ−ζ_1)^{−1/2} and u_G by the larger function that belongs to the half-line base (−∞,ζ_1) and the far part of P^v. By Lemma 14 (for g_1 = 0 by approximation) ½∫_{ζ_1}^∞φζ^{−1/2}dζ is at most (π/4)·(measure of the far part of P^v) ≤ Cf.
*The majorant of U.* (If t > σ, there are no far points, and Ct may be replaced by Cσ in what follows.) We have ϱ ≤ ℓ_+(1+Ct)+Cσ1_{G_f} on G. So by Lemma 16(i) U ≤ ℓ_+(1+Ct)u_G+CσT_f, T_f(w) = ∫_{G_f}G_G(w,w′)dw′ ≤ u_G. As ΛT_f = 0 on G∖G_f, T_f is there at most its supremum over G_f. So the outward majorant of T_f is ≤ φ, and Ũ ≤ ℓ_+(1+Ct)ũ_G+Cσφ. For w > v(t) ũ_G = φ.
*The expectation.* Let x ∈ B, a = x−α, b = β−x. The exit density from B at β+s is π^{-1}(ab)^{1/2}(s(s+ℓ))^{−1/2}(s+b)^{−1} ≤ π^{-1}(a/(bℓ))^{1/2}s^{−1/2}, and s^{−1/2}ds = 2ℓ_+^{1/2}(1−w²)^{−3/2}dw. So the part of E_x[ũ(X_τ)] on the right side is at most
  (a/b)^{1/2}(ℓ_+/ℓ)^{1/2}(2/π)∫_0^∞Ũ(1−w²)^{−3/2}dw ≤ (a/b)^{1/2}(1+Cq)ℓ_+[(1+Ct)K(P^v)+Cσ∫φdw].
By Lemma 14 K(P^v) ≤ ½|P^v|−.059Ξ(P^v). The map s ↦ s/(s+ℓ_+) from P_R−β to P^v is increasing and concave with derivative ℓ_+(s+ℓ_+)^{−2} ∈ [(1−Cσ)/ℓ_+,1/ℓ_+]. So ℓ_+|P^v| ≤ q_R, the quotients in ρ do not decrease, and ℓ_+Ξ(P^v) ≥ (1−Cσ)Ξ(P_R). Since Ξ(P_R) ≤ q_R, the right part of E_x[ũ] is ≤ (a/b)^{1/2}θ_R, θ_R := ½q_R−.05Ξ(P_R)+C(q²+tq+σf). In the same way the left part is ≤ (b/a)^{1/2}θ_L.
*End.* Let a, b ≥ ℓ/8 and (a/b)^{1/2} = e^{κ}, |κ| ≤ 1. Then u_B(x) = (ab)^{1/2} = ℓ/(2cosh κ), and the left side of (14.1) is at most
  ℓ/(2cosh κ)+e^{κ}θ_R+e^{−κ}θ_L ≤ ½ℓ−cκ²+θ_R+θ_L+C|κ|(θ_R+θ_L) ≤ ½ℓ+θ_R+θ_L+C(θ_R+θ_L)²,
which is (14.1), because θ_R+θ_L ≤ Cq. If a or b is < ℓ/8, then u_B(x) ≤ .331ℓ, and ũ ≤ (3q)^{1/2} by (9.3); so the left side of (14.1) is < ½ℓ for small c_0, while the right side is ≥ ½ℓ. The last two claims were shown on the way (U ≤ Cu_G and ∫φ ≤ Cf). ∎

## 15. A lower bound for the defect

**Lemma 18.** Let T be a finite union, |T| = 1, u_T(x_0) = m(T) = ½(1−d), d ≤ 1/10. Suppose that the points of T to the right of x_0 whose gap distance from x_0 (total length of the gaps between them and x_0) is ≥ G form a set of measure ≥ q, where 0 < q ≤ 1/2, 0 < G ≤ q/40. Then d ≥ .29q/log(32q/G).
*Proof.* As in Lemma 10: shorten the gaps so that the points with gap distance ≥ G form an interval at gap distance exactly G from x_0, move the left components to the component of x_0, and merge the components in between. This gives C′∪Q′ with gap G, x_0 ∈ C′, |Q′| =: q′ ≥ q, |C′| = 1−q′, and u(x_0) ≥ ½(1−d) ≥ .45 for the function u of the new set. After a reflection let Q′ = (0,q′), the gap (q′,q′+G), C′ = (q′+G,b), b = 1+G, U(y) = (y(b−y))^{1/2}. By (F2) u(x_0) = U(x_0)−E_{x_0}[U(X_τ); X_τ ∈ gap]. From U(x_0) ≥ .45 and G ≤ 1/80 we get .27 ≤ x_0 ≤ .75; so q′ < .75. On the gap U² ≥ min(q′(1+G−q′), (q′+G)(1−q′)) ≥ q′/4. As in the proof of Lemma 12(ii) (which holds in the same way for points on the other side of the gap)
  P_{x_0}(X_τ ∈ gap) ≥ log(1/|w|)/log(2/s), |w| = |D_0−Y|/(D_0+Y), Y = (x_0/(b−x_0))^{1/2} ≤ 1.7, D_0² = Y(q′)Y(q′+G), s = tanh(⅛log[(1+G/q′)(1+G/(1−q′))]).
Here D_0 < Y, so log(1/|w|) ≥ 2D_0/(D_0+Y) ≥ D_0/Y ≥ .58q′^{1/2}, because D_0 ≥ Y(q′) ≥ (q′/b)^{1/2} ≥ .99q′^{1/2}; and s ≥ G/(16q′). Therefore
  d ≥ 1−2u(x_0) ≥ −G+2·½q′^{1/2}·.58q′^{1/2}/log(32q′/G) = .58q′/log(32q′/G)−G ≥ .29q′/log(32q′/G),
since (q′/G)/log(32q′/G) ≥ 40/log 1280 > 1/.29. The function q′/log(32q′/G) increases for q′ ≥ q. ∎

## 16. Proof of Theorem 11

Let η = e^{−15}. κ_0 will be small compared with every power of η that occurs. Suppose |S| = |Σ| = 1, |hull S|, |hull Σ| ≤ 1+κ_0 and A(S,Σ) > 1/2. In the following T is one of the sets S, Σ and T′ the other one; A_y(T) stands for A_y(S,Σ) if T = S and for A_y(Σ,S) if T = Σ. So max_{y∈T}A_y(T) > 1/2 for both. The total length of the gaps of T is ≤ κ_0. By (S3) 1/2 < (1+κ_0)m(T), so d(T) := 1−2m(T) ≤ κ_0.

**The tiny gaps.** Let u_T(x_T) = m(T). Let g_1, g_2, … be the lengths of the gaps of T to the right of x_T (from the left to the right), G_i = g_1+…+g_i, G_0 = 0, and let q_i be the measure of the part of T to the right of the i-th gap. Let n be the largest number such that G_i ≤ ηq_i for all i ≤ n. Let f_R = q_{n+1} (0 if there is no gap with number n+1). If f_R > 0, then ηf_R < G_{n+1} ≤ κ_0. On the left side define n′ and f_L in the same way. Let I_T be the smallest interval that contains x_T and all points of T between the gap with number n+1 on the right and the gap with number n′+1 on the left. Let G_T be the total length of the gaps of T inside I_T, f_T = f_R+f_L. Then
  |I_T| = 1+G_T−f_T, f_T ≤ 2κ_0/η, and T lies in the (3κ_0/η)-neighbourhood of I_T.

**Step 1: f_T ≤ (4/η)G_T.** Let f_R ≥ f_L, and suppose that f_R > (2/η)G_T. Then the first gap of T to the right of I_T has the length G_{n+1}−G_n > ηf_R−G_T ≥ ½ηf_R, and by Lemma 15 (β is the right end point of I_T, P_R the part of T to the right of I_T) Ξ(P_R) ≥ ½ηf_Rlog(1+2/η) ≥ 7.8ηf_R. We use (S2) with B = I_T, ℓ = (1+κ_0)ũ, which is admissible by (S3), and Lemma 17 for the set T∪I_T (u_T ≤ u_{T∪I_T}) with q = f_T, σ = 3κ_0/η, t = 4f_T+σ; here f = 0, because all gap lengths are ≤ κ_0 < t/4. For x ∈ T∩I_T
  A_x(T) ≤ u_B(x)+(1+κ_0)E_x[ũ] ≤ ½(1+G_T)−.05Ξ(P_R)+C(κ_0/η)f_T ≤ ½+¼ηf_R−.39ηf_R+C(κ_0/η)f_R < ½
(κ_0E_x[ũ] ≤ Cκ_0f_T if x is not near the end points of B; near the end points the left side is < .4, as in the proof of Lemma 17). For y ∈ T∖I_T A_y(T) ≤ 2u_T(y) ≤ 2f_T^{1/2} < 1/2 by (S3) and (9.3). This is a contradiction. So f_R ≤ (2/η)G_T, and the same argument with exchanged sides if f_L > f_R.

Let 𝒢 = max(G_S,G_Σ) ≤ κ_0. If 𝒢 = 0, then f_S = f_Σ = 0, S and Σ are intervals and A(S,Σ) = 1/2, a contradiction. So 𝒢 > 0, f_T ≤ (4/η)𝒢 for both sets.

**Step 2: a better bound.** For 0 < D ≤ 1 let J_D be the hull of I_{T′} and of all components of T′ whose gap distance from I_{T′} is < D. Then |J_D| ≤ 1+𝒢+2D. On T′∖J_D we have u_{T′} ≤ 3f_{T′}D^{−1/2} by Lemma 16(ii) with B = I_{T′} (u_{T′} ≤ u_{T′∪I_{T′}}; the numbers r, μ satisfy r ≥ D, μ ≤ f_{T′}). By (S3) A_η(T′) ≤ 4f_{T′}D^{−1/2} there, and (S1) gives
 (16.1) A_y(T) ≤ (1+𝒢+2D)u_T(y)+(16/η)𝒢D^{−1/2} for y ∈ T, 0 < D ≤ 1.

**Step 3: the defects.** With D = 𝒢^{2/3} and u_T ≤ ½(1−d(T)) we get 1/2 < ½(1+3𝒢^{2/3})(1−d(T))+(16/η)𝒢^{2/3}, so d(T) ≤ C_η𝒢^{2/3} for T = S and T = Σ.

**Step 4: the depth of the gaps.** Now let T be the set with G_T = 𝒢, and suppose that G_n ≥ 𝒢/2 (otherwise exchange left and right). Let j be the largest number ≤ n with G_j < 𝒢²; then j < n, G_{j+1} ≥ 𝒢². Let q = q_{j+1}. We have G_{j+1} ≤ ηq, and all points to the right of the gap with number j+1 have gap distance ≥ G_{j+1} from x_T. As G_{j+1} ≤ min(ηq,κ_0), Lemma 18 (with min(q,½) for q and G_{j+1} for G) gives d(T) ≥ .29min(q,½)/log(16𝒢^{−2}). With Step 3
 (16.2) q ≤ q_* := C_η𝒢^{2/3}log(1/𝒢).

**Step 5: conclusion.** T, j, q as in Step 4. Let B be the interval from the left end point of I_T to the right end point of the component of T in front of the gap with number j+1; P_R and P_L are the parts of T to the right and to the left of B, |P_R| = q ≤ q_*, |P_L| = f_L ≤ (4/η)𝒢 ≤ q_*. The gaps inside B have the total length G_j+(G_T−G_n) ≤ 𝒢²+½𝒢, so
 (16.3) |B|+q+f_L ≤ 1+½𝒢+𝒢².
Let t = 8q_*, and let σ ≤ C_ηκ_0^{1/2} be such that T lies in the σ-neighbourhood of B. A point of P_R whose gap distance from B is ≥ t/4 = 2q_* lies to the right of the gap with number n+1, because G_n ≤ 𝒢 < 2q_*. So the number f of Lemma 17 (for the set T∪B) is ≤ f_T ≤ (4/η)𝒢.
*The bound ℓ.* On T∖B we use (16.1) with D = 𝒢^{1/2} at the points at distance ≤ t from B, and (S3) at the others. So in (S2)
  ℓ = (1+3𝒢^{1/2})ũ+Λ·1{dist(·,B) ≤ t}+κ_0ũ_t, Λ = (16/η)𝒢^{3/4}
is admissible; ũ is the outward majorant of u_{T∪B} off B, and ũ_t that of its restriction to the points at distance > t from B. Let x ∈ T∩B have distance ≥ |B|/8 from the end points of B. By Lemma 17 E_x[ũ] ≤ Cq_*, E_x[ũ_t] ≤ Cf, and P_x(dist(X_τ,B) ≤ t) ≤ Ct^{1/2}. Hence by (S2), Lemma 17 and (16.3)
  A_x(T) ≤ u_B(x)+E_xℓ ≤ ½+¼𝒢+½𝒢²−.05Ξ(P_R)+R,
  R ≤ C_η[q_*²+κ_0^{1/2}𝒢+𝒢^{1/2}q_*+𝒢^{3/4}q_*^{1/2}+κ_0𝒢] ≤ C_η(κ_0^{1/2}+𝒢^{1/12}log²(1/𝒢))𝒢.
*The gain.* We apply Lemma 15 to P_R. Its first n−j gaps have the total length γ = G_n−G_j ≥ ½𝒢−𝒢² and γ ≤ G_n ≤ ηq_n. So Ξ(P_R) ≥ 14(½𝒢−𝒢²), and .05Ξ(P_R) ≥ .35𝒢−𝒢². As 𝒢 ≤ κ_0,
  A_x(T) ≤ ½−.1𝒢+2𝒢²+C_η(κ_0^{1/2}+κ_0^{1/12}log²(1/κ_0))𝒢 < ½ if κ_0 is small enough.
If x ∈ T∩B is at distance < |B|/8 from an end point of B, then u_B(x) ≤ .331|B| and ℓ ≤ 2(3(q+f_L))^{1/2}+Λ+… is small, so A_x(T) < .4. For y ∈ T∖B A_y(T) ≤ 2u_T(y) ≤ 2(q+f_L)^{1/2} < ½ by (S3) and (9.3). So max_TA_y(T) < 1/2, a contradiction. ∎

*Remarks.* (1) Lemma 14 is the point where the number of components does not matter: closing the first gap in the coordinate s^{1/2} is a contraction, and the mass that is lost, 2DL, is exactly what is needed. (2) The two sets are used in turn: the set with the larger total length 𝒢 of tiny gaps gains at least .35𝒢 from its own gaps by Lemma 15, while the other set can disturb this only by o(𝒢). (3) The value of κ_0 that comes out is absurdly small; no attempt was made to improve it. (4) In Section 17 the assumption on S is removed.

## 17. Arbitrary S

In this section Theorem 12 is proved. First we derive (17.0) from the statement about finite unions; then come three lemmas and the proof of that statement.

**Proposition 13 (uniformity in the numbers of components).** (a) Let κ > 0, and suppose that A(S,Σ) ≤ |S||Σ|/2 for all finite unions S and all finite unions Σ with |hull Σ| ≤ (1+κ)|Σ|. Then for every ε ∈ (0,1] there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every measurable Σ with |hull Σ| ≤ (1+κ/2)|Σ|.
(b) If A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions, then for every K there is C(ε,K) such that the same estimate holds for every measurable S and every measurable Σ that is contained in K intervals of length ≤ K|Σ|.
*Proof.* (a) Let |S| = 1, |Σ| = T, and let ε′ be small. By (R) with m = 1, b = |hull Σ| we may replace S by a union S* of at most Q(ε′) intervals, |S*| ≤ 1+ε′; this costs a factor Ce^{ε′b}, b ≤ (1+κ/2)T. Now S* is contained in Q(ε′) intervals of length ≤ 2. By (R) with exchanged roles Σ may be replaced by a set Σ*, at the cost Ce^{2ε′T}. By the proof of (R) on the sheet Σ* is the union of those intervals I of a grid of mesh cT for which |Σ∩I| > (1−ε′)|I|; here c = c(ε′) can be taken as small as we like. We add to Σ* intervals of the grid that meet hull Σ, until the measure is ≥ T; this makes δ smaller. The new set Σ** has boundedly many components, T ≤ |Σ**| ≤ (1+2ε′+c)T, and |hull Σ**| ≤ |hull Σ|+2cT ≤ (1+κ/2+2c)|Σ**|. So we have pairs with a bounded number of components, and the compactness argument in the proof of Theorem 5(ii) of round 3 applies: the localization (Lemma 4 there) is used only for S*; it replaces Σ** by Σ**+[0,ε″T]. The coverings Σ° by a fine grid that occur there satisfy |hull Σ°| ≤ (1+κ)|Σ°|, if c, ε″ and the mesh are small. So the assumption can be used for the finitely many limit pairs (S°,Σ°). (Order of the choices: ε, ε′, Q(ε′), c, the bound for the number of components of Σ**, ε″, L, the mesh.)
(b) The same, with m = K, b = K|Σ|, ε′/K instead of ε′ and Σ** = Σ*; now Theorem 5(ii) of round 3 can be used as it stands. ∎

**Lemma 19 (small sets do not travel).** Let G be a finite union of intervals (possibly unbounded), z ∈ G, R > 0, G′ = G∩(z−R,z+R), m = |G′|. For the exit point X_τ of the Cauchy process from G′, started at z, P_z(|X_τ−z| ≥ R) ≤ Cm/R.
*Proof.* Let χ(s) = χ_0((s−z)/R), χ_0 smooth, 0 ≤ χ_0 ≤ 1, χ_0(0) = 0, χ_0 = 1 for |s| ≥ 1. Then |Λχ| ≤ C/R. The function χ−E_·[χ(X_τ)] vanishes off G′ and has the image Λχ on G′ under Λ; so it is ≥ −(C/R)u_{G′}, and P_z(|X_τ−z| ≥ R) ≤ E_z[χ(X_τ)] ≤ χ(z)+(C/R)u_{G′}(z) ≤ Cm/(2R). ∎

**Lemma 20 (far sets).** In the situation of Section 13 let |P| = p, and let the total gap length between 0 and y be ≥ r_1 ≥ p for all y ∈ P. Then K(P) ≤ (π^{-1}+C(p/r_1)^{1/2})p.
*Proof.* By (13.2) it is enough that F(y) ≤ C(p/r_1)^{1/2}. In Step 3 of the proof of Lemma 14 let W_l′ = W_l(1−δ_l)² be the distance of y from the base after the l-th shift, and e(l) the length of the first component, which is then absorbed: W_{l+1} = W_l′−e(l). We have Σe(l) ≤ p, W_1 ≥ r_1, and at the end W_j′ ≤ p. Let l_* be the first l with W_l′ < 2p. For l < l_* log(W_l′/W_{l+1}) ≤ 2e(l)/W_l′ ≤ e(l)/p. So
  log(r_1/(2p)) ≤ log(W_1/W′_{l_*}) = Σ_{l≤l_*}2log(1/(1−δ_l))+Σ_{l<l_*}log(W_l′/W_{l+1}) ≤ 2log(1/F(y))+1. ∎

**Lemma 21 (all distances).** For every ν ∈ (0,1/100) there are q_0 = q_0(ν) > 0 and C_ν with the following property. Let T = P_L∪B∪P_R be a finite union, B an interval, |B| ∈ [.95,1.05], P_R to the right and P_L to the left of B at arbitrary distances, q = |P_R|+|P_L| ≤ q_0, 4q ≤ t ≤ q_0, and f as in Lemma 17. Then P_R and P_L can be split into P_R = N_R∪P_R″, P_L = N_L∪P_L″ (each component of N_R is nearer to B than each component of P_R″, the same for P_L), such that for all x ∈ B
 (17.1) u_B(x)+E_x[ũ] ≤ ½(|B|+q)−.05(Ξ(N_R)+Ξ(N_L))−.02(|P_R″|+|P_L″|)+C_ν(q²+tq)+νf.
If x has distance ≥ |B|/8 from the end points of B, then E_x[ũ] ≤ Cq and E_x[ũ_t] ≤ Cf (ũ_t as in Lemma 17).
*Proof.* We treat the right side. By Lemma 7 we may replace u_T on P_R by U = u_{B_+∪P_R}, B_+ = (α−|P_L|,β). The distance of a component means the distance of its left end point from B. Points of P_R at distance s have the gap length between s−q and s.
*Choice of the groups.* Let c_* be a small absolute constant, n_0 = ⌈20/ν⌉, σ_i = 2^{−i}c_*ν. For some i ≤ n_0 the components with distance in (σ_i/2,σ_i] have a total measure ≤ νf/20; put σ = σ_i and let W_1 be the union of these components. (Their gap length is ≥ σ_i/2−q ≥ t/4, if q_0 is small in comparison with σ_{n_0}; so they are counted in f.) Between .07 and .08 there are 66 disjoint intervals (.998r,r]; choose r_0 such that the set W_2 of the components with distance in (.998r_0,r_0] has at most 1/66 of the measure of the components with distance in (σ,.08]. Let N, M, R be the unions of the components with distance in (0,σ], (σ,r_0], (r_0,∞); N_R = N, P_R″ = M∪R, W_1 ⊂ N, W_2 ⊂ M. Then |M∪R|+|W_1| ≤ f.
*Decomposition.* Let U_M = u_{B_+∪N∪M}, U_N = u_{B_+∪N}, let φ_R be the outward majorant of U·1_R, and φ_M that of U_M·1_M; they are constant between B and R, M. By (F2) U ≤ U_M+sup_RU on N∪M, and U_M ≤ U_N+sup_MU_M on N. Therefore ũ ≤ Ũ_N+φ_M+φ_R on the right side of B, Ũ_N the outward majorant of U_N.
*Near part.* By the proof of Lemma 17 (with σ, and with W_1 ⊂ N), the right part of E_x[Ũ_N] is ≤ (a/b)^{1/2}[½|N|−.05Ξ(N)+C(q²+tq+σf)], and Cσf ≤ νf/10 if c_* is small.
*Middle part.* Let y ∈ M. By (F2) U_M(y) ≤ u_1(y)+E_y[U_M(X_τ); X_τ ∈ N∖W_1], exit from G_1 = B_+∪M∪W_1, u_1 = u_{G_1}. The window (y−σ/4,y+σ/4) contains neither points of B_+ nor points of N∖W_1, and G_1 has a measure ≤ f in it. If the exit from the part of G_1 in the window leads to a point of the window, this is also the exit from G_1, and this point is not in N∖W_1. So by Lemma 19 the last term is at most C(f/σ)sup U_M ≤ C(f/σ)q^{1/2} ≤ νf/100 for small q_0 = q_0(ν). For the outward majorant of u_1 we argue as in the proof of Lemma 17, with all points treated alike: with w = v(s), w² ≤ .0778 on G_1∖B_+,
  E_x[majorant of u_1·1_{M∪W_1}] ≤ (a/b)^{1/2}(1+Cq)·sup[(1+w²)(1−w²)^{−7/2}]·ℓ_+K((M∪W_1)^v) ≤ (a/b)^{1/2}·.46(|M|+|W_1|);
here ℓ_+K(…) ≤ (π^{-1}+C_ν q^{1/2})|M∪W_1| by Lemma 20 (the gap lengths are ≥ c_ν, the measure is ≤ q), and 1.432/π < .456.
*Far part.* Let y ∈ R, at distance s. In the same way U(y) ≤ u_2(y)+E_y[U(X_τ); X_τ ∈ (N∪M)∖W_2], u_2 = u_{B_+∪R∪W_2}, and the last term is ≤ Cfq^{1/2} ≤ νf/100 by Lemma 19 (used in the same way with R = 10^{−4}), because the distance of y from B_+ and from (N∪M)∖W_2 is ≥ 10^{−4}. By merging (marked point y) u_2(y) ≤ max_Qu_{B′∪Q}, where the gap between B′ and Q is ≥ s−q and |Q| ≤ p* := |R|+|W_2|, .95 ≤ |B′|+|Q| ≤ 1.06. By (9.7) and (9.8), scaled, this is ≤ (1+Cq)½p*/a(s/1.06). For the expectation we use that P_x(X_τ ∈ (β,β+s)) = (2/π)arctan[(as/(b(s+ℓ)))^{1/2}] ≤ λω(s), λ = max(1,(a/b)^{1/2}), ω(s) = (2/π)arctan[(s/(s+ℓ))^{1/2}], and that a decreasing function has the larger expectation for the larger distribution function. Hence
  E_x[majorant of u_2·1_R] ≤ λ(1+Cq)½p*[ω(r)/a(r/1.06)+∫_r^∞ω′(s)ds/a(s/1.06)], r = .0698, [FIX E2-4: r = .0698 instead of .07 takes care of the difference between the distance s and the gap length ≥ s−q]
and ½[…] ≤ .41 for ℓ ≥ .95: ω decreases with ℓ, so let ℓ = .95; the upper Riemann–Stieltjes sum of […] with the nodes .0698, .09, .12, .17, .25, .4, .7, 1.5, 5, ∞ is .348+.042+.046+.054+.056+.061+.062+.062+.052+.028 = .811.
*Sum.* Since |W_1| ≤ νf/20, |W_2| ≤ (|M|+|R|)/66, the right part of E_x[ũ] is at most λθ_R with
  θ_R = ½|N|+.467|M|+.427|R|−.05Ξ(N)+C_ν(q²+tq)+½νf ≤ ½|P_R|−.05Ξ(N)−.03|M∪R|+C_ν(q²+tq)+½νf,
and the left part is at most max(1,(b/a)^{1/2})θ_L. The end of the proof is the same as for Lemma 17. The last claims follow from the same estimates. ∎

**Proof of Theorem 12.** It is the proof of Theorem 11 with changes, because now only the components of Σ are close to each other. Let |S| = |Σ| = 1, |hull Σ| ≤ 1+κ_1, η = e^{−15}, κ_1 small, and suppose A(S,Σ) > 1/2. By (S3) d(S) ≤ κ_1. For T = S and T = Σ define x_T, g_i, G_i, q_i, n, f_R, f_L, I_T, G_T, f_T as in Section 16.
*Sizes.* For Σ, as before, f_Σ ≤ 2κ_1/η, and Σ lies in the σ_Σ-neighbourhood of I_Σ, σ_Σ = 3κ_1/η. For S the proof of Lemma 10 gives d(S) ≥ c·min(r,1)p with an absolute c > 0, if the points to the right of x_S with gap distance ≥ r form a set of measure ≥ p. (There 1/10 may be replaced by a large absolute number ϱ_1: by (9.7), (9.8) ζ(ϱ_1) ≤ ½−¼p; so no computer is needed. [FIX E2-5: χ ≤ K cot γ·tan(Γ/2) → 0 for ϱ_1 → ∞, uniformly in p ∈ (0,1).]) With p = f_R and r = G_{n+1} > ηf_R we get f_R ≤ C_ηκ_1^{1/2}; so f_S ≤ C_ηκ_1^{1/2}. By Lemma 18 with min(q_n,½) and G_n ≤ ηq_n we get d(S) ≥ G_n; so G_S ≤ 2κ_1.
*Heights.* If y ∈ S∖I_S has gap distance r from I_S, then
 (17.2) u_S(y) ≤ Cf_S·min(r,1)^{−1/2}.
For distances ≤ 1/100 this is Lemma 16(ii). Otherwise remove one half of the gaps between I_S and y and merge, as there; then (9.7), (9.8) give u_S(y) ≤ C|Q|/a(r/3), |Q| ≤ f_S.

*Step 1a: f_S ≤ (4/η)G_S.* Let f_R ≥ f_L and suppose f_R > (2/η)G_S. By (S3), (S2) with B = I_S and Lemma 21 with ν = η/100, q = f_S, t = 4f_S we get for x ∈ S∩I_S, not near the end points of I_S,
  A_x(S) ≤ ½(1+G_S)−.05Ξ(N_R)−.02|P_R″|+C_νf_S²+νf_S+Cκ_1f_S.
Here ½G_S ≤ ¼ηf_R, f_S ≤ 2f_R, νf_S ≤ .02ηf_R, and the terms C_νf_S², Cκ_1f_S are ≤ .01ηf_R if κ_1 is small. If |P_R″| ≥ ½f_R, then .02|P_R″| ≥ .01f_R > ηf_R. Otherwise |N_R| ≥ ½f_R, the first gap of N_R has length > ½ηf_R, and Lemma 15 gives .05Ξ(N_R) ≥ .05·½ηf_Rlog(1+1/η) ≥ .37ηf_R. In both cases A_x(S) < ½. Near the end points of I_S and on S∖I_S A_x(S) < ½ is clear, as before. This is a contradiction.
*Step 1b: f_Σ ≤ (4/η)𝒢, 𝒢 = max(G_S,G_Σ).* For 0 < D ≤ 1 let J_D(S) be the hull of I_S and of the components of S with gap distance < D from I_S. By (17.2) and (S3) A_y(S) ≤ C_ηG_SD^{−1/2} on S∖J_D(S), and (S1) (roles exchanged) gives
 (17.3) A_ξ(Σ,S) ≤ (1+G_S+2D)u_Σ(ξ)+C_η𝒢D^{−1/2}, ξ ∈ Σ, 0 < D ≤ 1.
Let D = c_2η with a small absolute c_2. Suppose f_R ≥ f_L (for Σ) and f_R > (2/η)𝒢. As in Step 1 of Section 16, with ℓ = (1+3D)ũ+C_η𝒢·1{dist(·,I_Σ) ≤ σ_Σ} in (S2),
  A_ξ(Σ,S) ≤ ½(1+G_Σ)−.05Ξ(P_R)+C(κ_1/η)f_Σ+3DCf_Σ+C_η𝒢σ_Σ^{1/2} ≤ ½+(¼−.39+.02)ηf_R+C_ηκ_1^{1/2}f_R < ½,
for ξ ∈ Σ∩I_Σ not near the end points. Near the end points of I_Σ and on Σ∖I_Σ we use (17.3) with this D instead of (S3) (|hull S| may be large): A_ξ(Σ,S) ≤ .331|I_Σ|+2(3f_Σ)^{1/2}+C_η𝒢 < ½, resp. ≤ 2f_Σ^{1/2}+C_η𝒢 < ½. This is a contradiction. If 𝒢 = 0, then f_S = f_Σ = 0 and both sets are intervals. So 𝒢 > 0.
*Step 2.* For both T ∈ {S,Σ}, T′ the other set, and 0 < D ≤ 1
 (17.4) A_y(T) ≤ (1+𝒢+2D)u_T(y)+C_η𝒢D^{−1/2}, y ∈ T.
For T = Σ this is (17.3). For T = S we use (S1) with J = J_D(Σ) as in Section 16; on Σ∖J we have A_ξ(Σ,S) ≤ 4u_Σ(ξ)+C_η𝒢 by (17.3) with D = 1, and u_Σ ≤ 3f_ΣD^{−1/2}.
*Steps 3 and 4* are the same as in Section 16 with (17.4): d(S), d(Σ) ≤ C_η𝒢^{2/3}, and for the set T with G_T = 𝒢 the gaps with numbers > j lie at depth q ≤ q_* = C_η𝒢^{2/3}log(1/𝒢).
*Step 5, T = Σ.* As in Section 16. At the points at distance > t from B we use (17.4) with D = c_2η instead of (S3). [FIX E2-3: The admissible function is ℓ = (1+3𝒢^{1/2})ũ+Λ·1{dist(·,B) ≤ t}+3c_2ηũ_t+C_η𝒢·1{dist(·,B) ≤ σ}, which is monotone on both sides of B.] This adds to E_xℓ at most 3c_2ηCf+C_η𝒢σ^{1/2} ≤ .01𝒢, where σ ≤ C_ηκ_1^{1/2} is such that Σ lies in the σ-neighbourhood of B, as in Section 16. Near the end points of B and on Σ∖B we use (17.4) with D = c_2η instead of (S3), as in Step 1b.
*Step 5, T = S.* As in Section 16, with Lemma 21 (ν = η/1000) instead of Lemma 17. The additional loss is νf ≤ ν(4/η)𝒢 = .004𝒢 and C_νq_*² = o(𝒢). The gain: P_R = N_R∪P_R″. If |P_R″| ≥ ½q_n, it is ≥ .02·½q_n ≥ .01G_n/η > 𝒢. Otherwise the part of N_R to the right of the n-th gap has measure ≥ ½q_n ≥ G_n/(2η), and Lemma 15 for N_R (with 2η) gives a gain ≥ .05(½𝒢−𝒢²)(log(1/(2η))−1) ≥ .32𝒢. In both cases the gain is larger than the losses ¼𝒢+.004𝒢+o(𝒢), and A_x(S) < ½ follows as before. ∎

## 18. Sets that almost fill two intervals

**Corollary 14.** For every q_0 ∈ (0,½] there is κ = κ(q_0) > 0, and for every ε > 0 there is C(ε,q_0), such that C(S,Σ) ≤ C(ε,q_0)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every measurable Σ with the following property: Σ is contained in the union of two intervals J_1, J_2 with |J_1|+|J_2| ≤ (1+κ)|Σ| and q_0(|J_1|+|J_2|) ≤ |J_2| ≤ |J_1|. The distance of J_1 and J_2 is arbitrary; Σ may have any number of components.

So the Main Theorem is stable: the exponent π holds in a neighbourhood of every pair of intervals. The proof uses that the inequalities of Section 9 are strict.

**Lemma 22 (margin).** Let Π ⊂ (0,½]×(0,1] be compact. There is c = c(Π) > 0 such that A(S,Σ_0) ≤ ½−c for all finite unions S with |S| = 1 and all sets Σ_0 of two intervals with |Σ_0| = 1, gap k, shorter interval of length q, (q,k) ∈ Π.
*Proof.* *Small d = d(S).* By Lemma 6(i) ½−m(Σ_0) ≥ (q/π)h(x), x = (k/q)^{1/2}, h(x) = x+(1+x²)arctan x−½πx². We have h(x) ≥ x(2−½πx) > 0 for x ≤ 1.2 (arctan x ≥ x/(1+x²)), and h(x) ≥ ½π−1/x > 0 for x ≥ 1 (arctan x ≥ ½π−1/x). So m(Σ_0) ≤ ½−c_1 on Π. For 0 < D ≤ 1/10 let I be the hull of the component of x_0 and of all components of S at gap distance < D from x_0. By Lemma 10 λ_I ≤ (d/(8D))^{1/2}, and (9.1) gives A(Σ_0,S) ≤ (1+2D)m(Σ_0)+2(d/(8D))^{1/2}. With D = d^{1/3} we see that there is d_0 = d_0(Π) > 0 such that the claim holds with c = c_1/2 if d ≤ d_0.
*d ≥ d_0, k ≥ ¼+ε_1 (ε_1 > 0 fixed below).* The first bound in (1.3) is A ≤ max{½(1−d_0), ½−½q(1−1/(4k))}.
*d ≥ d_0, k ≤ ¼+ε_1.* Suppose that A(S,Σ_0) > ½−c with a small c. We repeat the proof of Section 9. Instead of the negations of (A), (B), (N) we get: d < 1−(1−2c)/B; H(S) > q+(1−q)d−2c (as m ≤ ½−½d_0 < ½−c); H(S) > H_N−c′, where c′ → 0 for c → 0, uniformly on Π (if a_0sinφ+ω(φ)H(S) > ½−c, then ω(φ)H(S) > ½q−c, and H(S) ≤ 3/2 gives ω(φ) ≥ q/6 for c ≤ q/4; so c′ ≤ 6c/q). So z(d) is replaced by z(d)−c″, c″ → 0, because n is bounded from below on Π. The consequences of 9.7 for S do not change. The contradiction in 9.9 comes from strict inequalities between continuous functions of (q,k), which were verified on finitely many closed boxes, and in 9.10 from strict inequalities between continuous functions of (q,k,ξ); they hold with a positive margin on the part of Π with k ≤ ¼ (on the boxes of Case I where Theorem 2 is used, its second bound gives A ≤ max{½(1−d_0), ½−¼(½+2q−𝒴)} with ½+2q−𝒴 > 0), hence also for k ≤ ¼+ε_1 with some ε_1 = ε_1(Π) > 0. (Lemma 11 is needed only for k ≤ 1/20−ε_1, so that d ≤ 1/21 there; Case I of 9.9 holds, by continuity, also for k ≥ 1/20−ε_1.) So for small c = c(Π) there is a contradiction as before. ∎

*Proof of Corollary 14.* Let |J_1∪J_2| = 1, let k be the distance of J_1 and J_2, Σ_0 = J_1∪J_2, q = |J_2| ≥ q_0. We have C(S,Σ) ≤ C(S,Σ_0) and |Σ| ≥ 1/(1+κ).
*k ≤ κ_1/8.* Then |hull Σ| ≤ 1+k ≤ (1+κ_1/2)|Σ| if κ ≤ κ_1/8, and (17.0) is the claim.
*k ≥ 1.* By the uniform form of Theorem 1 (N = 2, Γ = 1, s = 1−q, s_2 = q, s̄ = ½, g = k), C(S,Σ_0) ≤ C(ε)exp((1+ε)π|S|(1−q+q/(2k))) for every measurable S, and 1−q+q/(2k) ≤ 1−q_0/2 ≤ (1−q_0/2)(1+κ)|Σ| ≤ |Σ| for small κ.
*κ_1/8 ≤ k ≤ 1.* Let Π = [q_0,½]×[κ_1/8,1], and let c belong to a slightly larger compact set Π′. As in the proof of Proposition 13, by (R) and by the compactness argument of round 3 (only S is localized; the coverings Σ° are contained in two-interval sets with parameters in Π′ and measure ≤ 1+Cε′), Lemma 22 gives C(S,Σ_0) ≤ C(ε,q_0)e^{((1−2c)π+ε)|S|} for every measurable S. Since 1−2c ≤ (1−2c)(1+κ)|Σ| ≤ |Σ| for small κ, the claim follows. ∎

*Remark.* The number κ(q_0) that comes out tends to 0 for q_0 → 0. For short J_2 one would have to compare the tiny gaps of Σ with |J_2| and with the short components of S far away; this is not done here. (If J_2 is very short, |J_2| ≤ ρ(ε)|J_1|, Corollary 2 of round 3 gives the exponent (π+ε)|S||J_1| for all S.)
