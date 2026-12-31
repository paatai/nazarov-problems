Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/DECOUPLING_FINAL_D.md` (md5 f2343d35125444de39678b61c0894336). The fix F1 of the hostile audit (a condition in Corollary 3) is carried out and marked [FIX NP-F1]. Theorem 1 and Corollary 2 are not changed; both have both checks. **Hostile audit only: Corollary 3.** "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, near_intervals.md and constructor_A.md in `../../abn-exponent-4/E_two_intervals/`, CLOSING_GAPS_FINAL_A.md in `../../abn-exponent-4/S_supremum/`, weighted_reflection.md in `../../abn-exponent-4/R_reflection/`, POINT_REFLECTION_FINAL_A.md in `../../abn-exponent-4/P_point_reflection/`, NEAR_MIRRORS_FINAL_A.md and ANY_PARTNER_FINAL_D.md in `../../abn-exponent-5/G_far_unions/`, FEW_COMPONENTS_E.md in `../../abn-exponent-5/H_short_hulls/`. LOG_common, PAIR_METHOD_E.md, HEAVY_PIECES_FINAL_A.md, polarization.md and the programs code/... are not published. See `../AUDIT.md`.

# N131: far pieces decouple (line D)

**Status.** 30 December 2026. Complete proofs, no computer. Uses `FAR_CONTENTS_FINAL_D.md` ("[C]": definitions of contents and of 𝓜, Lemma 1), hence Hörmander's theorem, and the one-interval facts quoted in Section 2.
*Content in one sentence.* If S = S_0∪S_1 and F ∈ PW_{tT} is bounded by 1 off S and by e^{πtc} on the far part S_1, then multiplication by a band-limited function that is 1 at x ∈ S_0 and e^{−πtc} on S_1 removes S_1 completely; the price is T → T+[−ε,ε] with 2ε = (2/π)c/dist(x,S_1). No gap between S_0 and S_1 is needed, only the distance of S_1 from the point x.

## 1. The lemma

S, T finite unions; A(S,T), A_x(S,T) (bounds "A_x(S,T) ≤ B") as in [B], Section 0; T_ε := T+[−ε,ε]. For a bounded function m ≥ 0 with compact support let m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y} and 𝓜[m](x) = (2/π)∫_0^∞(m_x^+(y)+m_x^−(y))y^{−2}dy.

**Theorem 1 (decoupling).** *Let S = S_0∪S_1, where S_0, S_1 are finite unions of compact intervals (S_1 need not consist of whole components of S), S_1 = ∪_jS_{1,j} with intervals S_{1,j}, and let c_j ≥ 0 be numbers with A_y(S,T) ≤ c_j uniformly for y ∈ S_{1,j}. Put m = max{c_j : y ∈ S_{1,j}} on S_1 and m = 0 off S_1. Let Q ⊂ S∖S_1 be compact, ε > 0 and sup_Q𝓜[m] < 2ε. If B is a function on Q with A_x(S_0,T_ε) ≤ B(x) uniformly on Q, then A_x(S,T) ≤ B(x) uniformly on Q. In short:*
 (1.1) A_x(S,T) ≤ A_x(S_0,T_ε) if 𝓜[m](x) < 2ε.
*By symmetry: if T = T_0∪T_1, A_η(T,S) ≤ c_i on T_{1,i}, m = c_i on T_{1,i}, ξ ∈ T∖T_1 and 𝓜[m](ξ) < 2ε, then A_ξ(T,S) ≤ A_ξ(T_0,S_ε).*

*Proof.* Let F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² ≤ 1, δ > 0. By assumption |F(y)| ≤ C_δe^{πt(m(y)+δ)} on S_1. Let x_0 ∈ Q; m = 0 near x_0. Lemma 1 of [C] for the function u ↦ m(x_0−u) and g = 2ε gives entire functions ψ_t with frequencies in [−tε,tε], ψ_t(0) = 1 and |ψ_t(u)| ≤ C_δ(1+|u|)^{−2}exp(πt(δ−m(x_0−u))) for real u. Put G(y) = F(y)ψ_t(x_0−y). Then G ∈ PW_{tT_ε}, G(x_0) = F(x_0), and, since S_0∪S_1 = S and m ≥ 0,
  ∫_{ℝ∖S_0}|G|² ≤ ∫_{ℝ∖S}|F|²|ψ_t(x_0−·)|²+∫_{S_1}|F|²|ψ_t(x_0−·)|² ≤ C_δ²e^{2πtδ}+C_δ⁴e^{4πtδ}∫(1+|u|)^{−4}du ≤ C_δ′e^{4πtδ}.
So |F(x_0)|² = |G(x_0)|² ≤ C exp(2πt(B(x_0)+3δ)). For x near x_0 one can take the same functions ψ_t (Lemma 1 of [C] for sup_{|δ′|≤δ_1}m(x_0−u+δ′) with a small δ_1; 𝓜 is upper semicontinuous in this sense), so C does not depend on x near x_0; Q is compact. The second claim is the first one for the pair (T,S). ∎

**The size of ε.** One component of height c at the distance d from x (all of S_1 on one side): 2ε = (2/π)c/d. Pieces on both sides: the two contributions are added. Several pieces on one side: only records count, (2/π)[α_1/d_1+(α_2−α_1)/d_2+…], in any case ≤ (2/π)c_max/d_min.
*Compare the gain:* S loses the measure |S_1|. If c = ½C|S_1||T| (content constant C; C = 1 is the ideal value, C ≈ 1–2 for pieces with a clear gap), then 2ε = (C/(πd))|S_1||T|. So a far part at the distance d from the point x costs only the fraction C/(πd) of its fair share: .64C, .38C, .32C, .21C, .13C for d = ½, .83, 1, 1.5, 2.5.

## 2. Consequences

**Corollary 2 (one set has no near part; the other one is arbitrary).** *Let S = K′∪S_1, K′ = [−½,½] a component of S, all points of S_1 at distance ≥ X from K′. Let c_R, c_L bound the contents of the components of S_1 on the right and on the left. For |x| < ½ let 2ε(x) > (2/π)[c_R/(½+X−x)+c_L/(½+X+x)]. Then for EVERY finite union T*
  A_x(S,T) ≤ min{m(T_{ε(x)}), |T_{ε(x)}|u_{K′}(x)}.
*Proof.* Theorem 1 and the one-interval theorem A_x(K′,Σ) ≤ min{|K′|m(Σ),|Σ|u_{K′}(x)} (constructor_A.md, 6.1 and (PW) for one interval). ∎
So up to the points of S_1 (where the contents are ≤ max c) the pair is settled as soon as 2m(T_ε) ≤ |T||S|; with d = ½+X at the centre, 2ε ≈ (C/(π(½+X)))|S_1||T|. No assumption on T: near parts, gaps, numbers of components of T enter only through the Martin function of T_ε.

**Corollary 3 (reduction to bounded hulls).** *Let S = S_0∪S_1, T = T_0∪T_1 with S_0 ⊂ [−R−½,R+½], T_0 ⊂ [−R−½,R+½], S_1, T_1 outside of these intervals (no gap required). Suppose that the contents of S_1 are ≤ c and those of T_1 are ≤ b. [FIX NP-F1:] Let |x| ≤ r, |ξ| ≤ r, where r < R+½, and in the second claim r+ε < R+½; put 2ε = (4/π)c/(R+½−r)+0, 2ε_1 = (4/π)b_1/(R+½−r−ε)+0, where b_1 is a bound of A_η(T_ε,S_0) for η ∈ (T_1)_ε. Then*
 A_x(S,T) ≤ A_x(S_0,T_ε), *and* A_ξ(T_ε,S_0) ≤ A_ξ((T_0)_ε,(S_0)_{ε_1}).
*One may take b_1 = |hull S_0|·max of u_{T_ε} on (T_1)_ε (bound for one interval, with the short hull of S_0).* [Theorem 1 twice; in the second step T_ε = (T_0)_ε∪(T_1)_ε, and |ξ| ≤ r has the distance ≥ R+½−r−ε from (T_1)_ε; choose 2ε_1 with this distance.] ∎
So far pieces in both sets can be removed one after the other; after the first step the price of the second set is computed with a partner of bounded hull.
*Trivial choice for very far pieces:* with the a priori bound c ≤ A(S,T) =: A one gets 2ε ≤ (4/π)A/(R+½−r), hence |T_ε| ≤ |T|+(4/π)A·n_T/(R+½−r), n_T = number of components of T. So all pieces beyond R can be removed, whatever their structure is, for a thickening of total length ≤ κμ (μ = any mass), if R+½−r ≥ (4/π)A·n_T/(κμ). The number n_T cannot be omitted in this argument (see Section 3); a version without n_T is `ANY_PARTNER_FINAL_D.md`. [Version 2, 30 December, 18:14: in version 1 the factor n_T was missing in this remark; nothing else uses the remark.]

*Remark (relation to other tools).* For the exit-weighted removal the far part S_1 costs 2z·c with the exit probability z ≈ .3–.5 into its ghost zone; here it costs (2/π)c/d. At d ≥ 1 this is .64c/d instead of ≈ .7c, and it needs neither that T∖… is an interval nor any information on ghosts.

## 3. What it does not do
The price is the thickening of T: every component of T grows by 2ε (components with gaps < 2ε flow together), so |T_ε| ≤ |T|+2ε·(number of components of T). If T has many components, one should first remove the light ones (their price is a content bound). In this respect the lemma is not free of numbers; Theorem 3 of [C] is.
