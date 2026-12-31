Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/SMALL_PARTS_FINAL_D.md` (md5 8887b27dab8aebc4c384ff6bef9a147d). The fixes F2, F3, F4 of the hostile audit are carried out with the texts of the auditor and marked [FIX NP-...]. The Theorem is not changed. Both checks: Lemmas 1, 2, 3, 5 and the Theorem. Hostile audit only: Proposition 4. **The blind reader proves the theorem without the hypothesis (H) on pairs with fewer components; see `NEAR_PAIRS_WITHOUT_H_v2.md`.** "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, near_intervals.md and constructor_A.md in `../../abn-exponent-4/E_two_intervals/`, CLOSING_GAPS_FINAL_A.md in `../../abn-exponent-4/S_supremum/`, weighted_reflection.md in `../../abn-exponent-4/R_reflection/`, POINT_REFLECTION_FINAL_A.md in `../../abn-exponent-4/P_point_reflection/`, NEAR_MIRRORS_FINAL_A.md and ANY_PARTNER_FINAL_D.md in `../../abn-exponent-5/G_far_unions/`, FEW_COMPONENTS_E.md in `../../abn-exponent-5/H_short_hulls/`. LOG_common, PAIR_METHOD_E.md, HEAVY_PIECES_FINAL_A.md, polarization.md and the programs code/... are not published. See `../AUDIT.md`.

# N131: pairs of sets that are intervals up to small parts; any number of components (line D, with a plan of line A)

**Status.** 30 December 2026. Complete proof, no computer (a table with 16 values of elementary functions, checked with a calculator). The plan (two cuts, per-piece balance of the two reflections, induction on the number of components, removal of the light components) is due to A (LOG_common, 16:33 and its addition). Quoted: `BOUND_FINAL_D.md` ("[B]": definitions, (F1)–(F4), Lemmas 4, 5, removal), `FAR_CONTENTS_FINAL_D.md` ("[C]", Lemma 1), `../energy/NEAR_MIRRORS_FINAL_A.md` ("[J]", Theorem J⁺⁺, Corollary 2), `../energy/CLOSING_GAPS_FINAL_A.md` (Lemma G).

## 0. Result

#S = number of components of a finite union S. Exponents A(S,T), A_x(S,T), "≤ uniformly", 𝓕(t;·,·), u_S as in [B]; Λφ = ∂_yP[φ](·+i0) = (1/π)p.v.∫(φ(y)−φ(x))(x−y)^{−2}dy. A(λS,T) = λA(S,T), so we may scale the long components to length 1.

**Theorem.** *For every X ≥ 2 there are η_0 > 0 and r > 0 (depending only on X) with the following property. Let S, T be finite unions, K a component of S, K′ one of T, |K| = |K′| = 1, S ⊂ K+[−X,X], T ⊂ K′+[−X,X], |S∖K| ≤ η_0, |T∖K′| ≤ η_0. Suppose that*
 (H) A(S′,T′) ≤ ½|S′||T′| *for all finite unions S′, T′ with #S′+#T′ < #S+#T.*
*Then A(S,T) ≤ ½|S||T|−.001(f+f′), where f = |{x ∈ S : dist(x,K) > r/2}|, f′ = |{ξ ∈ T : dist(ξ,K′) > r/2}|.*

So a counterexample to A(S,T) ≤ ½|S||T| with the smallest number of components is never of this form; η_0 does not depend on the number of components, and no assumption is made on gaps, positions (within X) or the number of the small pieces.

**Constants.** H := 1+2X ≥ |hull S|, |hull T|. We choose in this order: ω (absolute, small), r = r(ω,X) ≤ 1/12, κ = κ(H), n_κ, ω′, A_0, L, and at last η_0. C is absolute, C_r depends on r. η := max{|S∖K|,|T∖K′|}. K = K′ = [−½,½]. dist = distance to K, resp. K′.

*Quoted in the form in which they are used:* (Q1) A_y(S,T) ≤ |hull T|u_S(y) uniformly on S (one frequency interval, (F3)). (Q2) If T_b is a union of components of T, A_ξ(T,S) ≤ b on T_b and A(S,T∖T_b) ≤ B, then A(S,T) ≤ b+B (removal for a fixed partner; proof of Lemma 3 of [B]). (Q3) Lemma G: if gaps are closed by translations, x ↦ φ(x), then u_S(x) ≤ u_{S″}(φ(x)).

## 1. Three lemmas about u_S

**Lemma 1 (barrier).** *There is an absolute C_1. (a) Let 0 < s ≤ 1, S a finite union, |S| ≤ 2, M ⊂ ℝ a closed set, V = int S∩{x : dist(x,M) > s}. Then u_S(y) ≤ (1+C_1/s)u_V(y) if dist(y,M) ≥ 2s. (b) For every finite union V of intervals, |V| = v, and every y: u_V(y) ≤ C_1|V∩(y−v,y+v)|.*
*Proof.* For a finite union G Λu_G = −1 on int G (u_G = |Im z|+P[u_G], and ∂_yu_G = 0 on G by symmetry). If w is continuous, w → 0 at ∞, w ≥ 0 off the open set V, w ∈ C² in V and Λw ≤ 0 in V, then w ≥ 0: at a negative minimum Λw > 0. Let χ be smooth, χ = 1 for dist(x,M) ≤ s, χ = 0 for dist(x,M) ≥ 2s, 0 ≤ χ ≤ 1, |χ″| ≤ C/s²; so |Λχ| ≤ C_1/s. w = χ+(1+C_1/s)u_V−u_S: off V either u_S = 0 or χ = 1 ≥ ½|S| ≥ u_S (F1); on V Λw ≤ C_1/s−(1+C_1/s)+1 = 0. (χ need not tend to 0 at ∞; w ≥ 0 for large |x| anyway.) This is (a). (b): the same with χ = 0 on |x−y| ≤ v/2, χ = 1 for |x−y| ≥ v, |Λχ| ≤ C/v and w = ½vχ+(1+C)u_{V∩(y−v,y+v)}−u_V; at y w ≥ 0 gives u_V(y) ≤ (1+C)·½|V∩(y−v,y+v)|. ∎

**Lemma 2 (heavy points).** *Let S be as in the Theorem, f as there, and κ > 0. If dist(y,K) ≥ r, then u_S(y) ≤ C_rf. The points y with dist(y,K) ≥ r and u_S(y) > κf lie in at most C_r/κ intervals of length 4f.*
*Proof.* V = int S∩{dist > r/2}, |V| = f. Lemma 1(a) with M = K, s = r/2 and (F1) give the first claim. If u_S(y) > κf, then by Lemma 1(b) |V∩(y−f,y+f)| ≥ κf/C_r. Take a maximal family of such points y_i with disjoint intervals (y_i−f,y_i+f); it has at most C_r/κ members, and the intervals [y_i−2f,y_i+2f] cover all these points. ∎

**Lemma 3 (outer pieces have a second order effect).** *Let S_0 = K∪N, N ⊂ {0 < dist ≤ ¼} a finite union, |N| ≤ η ≤ 1, 0 < s ≤ ¼, n_s = |N∩{dist ≤ s}|. Then u_{S_0}(x) ≤ ½(1+n_s)+C_sη(|N|−n_s) for |x| ≤ ⅓.*
*Proof.* We remove the part {y > ½+s} from the right end; then the left side in the same way; the rest has measure 1+n_s, and (F1) applies. For e ≥ ½+s let S_e = S_0∩(−∞,e], V_e = int S_e∩(½+s/2,∞). By Lemma 1(a) (M = (−∞,½+s/2], with s/8 in the place of s; the set V there is contained in V_e) and Lemma G (close all gaps of V_e towards its right end)
 (1.1) u_{S_e}(y) ≤ C_su_{V_e}(y) ≤ C_s(η(e−y)^+)^{1/2} for y ≥ ½+¾s.
[Lemma G: u_{V_e}(y) ≤ (|V_e|·|V_e∩(y,e)|)^{1/2}.] Let g be the Green function of D_{S_e} with pole x, normalized by Λg = −δ_x on S_e. g is at most the Green function of the interval (−2,2); so ∫g ≤ C, g ≤ C_3 for |w−x| ≥ 1/10. g* = min{g,C_3} satisfies Λg* ≥ −C on V_e, and the argument of Lemma 1(a) (w = C_3χ+C_su_{V_e}−g*) gives g(w) ≤ C_su_{V_e}(w) ≤ C_s(η(e−w)^+)^{1/2} for w ≥ ½+¾s. The density of the exit distribution from S_e, started at x, at a point y > e is
  ω_x(y) = Λg(y) = (1/π)∫_{S_e}g(w)(w−y)^{−2}dw ≤ C_s+C_sη^{1/2}∫_0^∞τ^{1/2}(τ+y−e)^{−2}dτ ≤ C_s(1+η^{1/2}(y−e)^{−1/2})
[the part w < ½+¾s has |w−y| ≥ s/4].
If (e,e+δ) ⊂ S_0, then u_{S_{e+δ}}(x)−u_{S_e}(x) = E_x[u_{S_{e+δ}}(X_τ); X_τ ∈ (e,e+δ)] (exit from S_e) ≤ ∫_e^{e+δ}ω_x(y)C_s(η(e+δ−y))^{1/2}dy ≤ C_s(η^{1/2}δ^{3/2}+ηδ). Divide N∩{y > ½+s} into small intervals and let δ → 0: the total change is ≤ C_sη|N∩{y > ½+s}|. ∎

## 2. The light components are removed once

Let S^b be the union of the components C ⊂ {dist ≥ r} of S with max_Cu_S ≤ κf, and S° = S∖S^b; T^b, T° in the same way with f′. By (Q1), (Q2), used for T and then for S,
 (2.1) A(S,T) ≤ A(S°,T°)+Hκ(f+f′).
Every component of S° in {dist ≥ r} has length ≤ f and contains a heavy point; by Lemma 2 all these components lie in at most n_κ := ⌈C_r/κ⌉ intervals of length 6f (*heavy intervals*). The components ≠ K of S° that meet {dist < r} have length ≤ η, so they lie in {dist < r+η}. If 2n_κ(6+2A_0)η < r−η, there is r* ∈ (r+η,2r) such that both points at the distance r* from K have distance ≥ A_0f from all heavy intervals. Let N = the components ≠ K of S° in {dist < r*}, F = those in {dist > r*}; S_0 := K∪N, S° = S_0∪F. Unite heavy intervals beyond r* with mutual distance < A_0f; this divides F into *clusters* F_1,…,F_n, n ≤ n_κ, with
 (2.2) |hull F_k| ≤ Lf, L := n_κ(6+A_0); distances between hulls of two clusters ≥ A_0f; p_k := dist(F_k,K) ∈ [r,X]; m_k := |F_k|, Σm_k ≤ f.
In the same way T° = T_0∪F′, T_0 = K′∪N′, F′ = F′_1∪…∪F′_{n′}, p′_j, m′_j. By (Q1) and Lemma 2
 (2.3) A_y(S°,T°) ≤ Y_S := HC_rf on F, A_ξ(T°,S°) ≤ Y_T := HC_rf′ on F′. Y := Y_S+Y_T.
If f = f′ = 0, then S = S_0, T = T_0 and Theorem J⁺⁺ without weights gives A(S,T) ≤ |T|max u_S ≤ ½|S||T|. Let f+f′ > 0.

## 3. The contents of the clusters

For c > 1 let I(c) = (2c/(c²−1)^{1/2})arctan(((c+1)/(c−1))^{1/2})−π/2 ([C], (3.2)); I decreases from ∞ to 0. For p > 0 let **ρ(p) be the solution of (4/π)I(1+2ρ) = p, and e(p) = 1+2ρ(p).**

**Proposition 4.** *Let p_k ≥ ¼ and β_k := ½m_k(e(p_k)+ω). Then (i) A_y(S°,T°) ≤ β_k uniformly on F_k. (ii) Let φ ∈ 𝓕(t;T°,S°) (so φ has its frequencies in tS° and |φ| ≤ 1 off T°), and let φ_k be its part with frequencies in tF_k. Let b′ be a step function with A_ξ(T°,S°) ≤ b′(ξ) ≤ Y on F′. If dist(ξ,K′) ≥ ρ(p_k)+ω, then log|φ_k(ξ)| ≤ πt(sup{b′(ξ′) : ξ′ ∈ F′, |ξ′−ξ| ≤ ω′}+o(1)) (sup ∅ = 0). Everywhere log|φ_k| ≤ πt(β_k+o(1)). The bounds are uniform in φ and ξ. The same holds with S and T exchanged.*

*Proof. Heights.* Let J′ = [−½−2r,½+2r], ℓ′ = 1+4r, φ = φ_0+φ_F, φ_F with frequencies in tF. By (2.3) (in the form of bounds for parts, [C], Section 0) |φ_F| ≤ e^{πt(Y_S+o(1))} on ℝ, |φ| ≤ e^{πt(Y_T+o(1))} on F′, |φ| ≤ 1 off T°. So |φ_0| ≤ e^{πt(Y+o(1))} off J′, its frequencies lie in an interval of length tℓ′, and (F3) gives log|φ| ≤ πt(b+o(1)) on ℝ with
 (3.1) b = ℓ′u_{J′}+Y on J′, b = b′ on F′, b = 0 elsewhere.
*First cut (from K; F_k on the right).* Let ρ_1 = ρ(p_k)+ω/4. For u ≥ 0 let m_0(u) = M_0(u)+Y1_{u ≥ √η}, where M_0(u) = 0 for u ≤ ρ_1 and M_0(u) = sup{ℓ′u_{J′}(ξ)+Y : ξ ∈ J′, dist(ξ,ℝ∖J′) ≤ u−ρ_1} for u > ρ_1. By [C], (3.2),
 (3.2) (4/π)∫_0^∞m_0(u)u^{−2}du = (4/π)[ℓ′I(1+2ρ_1/ℓ′)+Y/ρ_1+Yη^{−1/2}] < p_k−2r =: g_1.
[For r, η → 0 the left side tends to (4/π)I(1+2ρ_1) < p_k, uniformly for p_k ∈ [¼,X]; so (3.2) holds for r ≤ r(ω,X), η ≤ η_0.] Lemma 1 of [C] for m(u) = m_0(|u|) and g_1 (its proof gives the estimate for all u, because m_0 is nondecreasing) yields ψ_t with frequencies in [−tg_1/2,tg_1/2], ψ_t(0) = 1, |ψ_t(u)| ≤ C_ε(1+|u|)^{−2}e^{πt(ε−m_0(|u|))}. Let k_t(u) = ψ_t(u)∫_{ta}^{tb}e(ζu)dζ, a = ½+2r+g_1/2, b = X+g_1+1. Then k_t^ = 1 on t[½+p_k,X+½], k_t^ = 0 on (−∞,t(½+2r)], and |k_t^| ≤ e^{o(t)}. So G := k_t∗φ has its frequencies in tF, and G^ = φ^ on tF_k and further right. If dist(ξ,J′) > ρ_1, then b(ξ′)−m_0(|ξ−ξ′|) ≤ 0 for ξ′ ∈ J′ and for ξ′ ∈ F′, |ξ′−ξ| ≥ √η; hence
 (3.3) log|G(ξ)| ≤ πt(sup{b′(ξ′) : ξ′ ∈ F′, |ξ′−ξ| < √η}+o(1)) if dist(ξ,J′) > ρ_1; log|G| ≤ πt(Y_S+o(1)) on ℝ
[the last bound: ‖G‖_2 ≤ e^{o(t)}‖φ_F‖_2 ≤ e^{πt(Y_S+o(1))}, |G| ≤ (t|F|)^{1/2}‖G‖_2].
*Second cut (from the other clusters).* The hull of F_k has distance ≥ A_0f from the rest of F. Let A_0f > (8/π)Y_S/ω′, that is, A_0 > (8/π)HC_r/ω′. Lemma 1 of [C] with m(u) = Y_S1_{|u| ≥ ω′/2}, (4/π)Y_S/(ω′/2) < A_0f, and the same construction give φ_k = k̃_t∗G, and log|φ_k(ξ)| ≤ πt(sup{(πt)^{−1}log^+|G(ξ′)| : |ξ′−ξ| ≤ ω′/2}+o(1)). With (3.3), √η ≤ ω′/2 and 2r+ω/4+ω′ ≤ ω this is the first claim of (ii).
*Contents.* Take b′ = Y_T. So |φ_k| ≤ e^{o(t)} off E := {dist(ξ,J′) ≤ ρ_1+ω′/2}∪{dist(ξ,F′) ≤ ω′}, and |E| ≤ 1+4r+2ρ_1+ω′+n_κ(6f′+2ω′) < e(p_k)+ω, if 4r+(2n_κ+1)ω′+6n_κη < ω/2. Every component of E contains J′ or a component of F′, so #E ≤ #T°; and #F_k ≤ #S°−1. For small ϑ > 0 (H) gives A(E,F_k+[−ϑ,ϑ]) ≤ ½|E|(m_k+2ϑ#F_k). Let φ̃(ξ) = φ_k(ξ)sin(2πϑt(ξ−ξ_0))/(2πϑt(ξ−ξ_0)). It has its frequencies in t(F_k+[−ϑ,ϑ]), ∫_{ℝ∖E}|φ̃|² ≤ e^{o(t)}, so |φ_k(ξ_0)|² = |φ̃(ξ_0)|² ≤ t·C‖φ̃‖_2² ≤ exp(2πt(½|E|(m_k+2ϑ#F_k)+o(1))), uniformly in ξ_0 and φ. ϑ → 0: log|φ_k| ≤ πt(½m_k|E|+o(1)). By Lemma 5 of [B] this is (i) [all inequalities used are strict, so the construction works for S°+[−h,h], T°+[−h,h], h small, with the same clusters and with bounds that are continuous in h]. ∎

For p_k < ¼ we put β_k := Y_S. [FIX NP-F2:] We take C_r ≥ 1 in Lemma 2. As X ≥ 2, H ≥ 5, and e(¼) < 5.9, we have β_k ≤ ½f(e(¼)+ω) ≤ 3f ≤ HC_rf = Y_S (ω ≤ .1) for all k with p_k ≥ ¼; so β_k ≤ Y_S ≤ Y for all k, and β′_j ≤ Y_T ≤ Y for all j. The numbers β′_j for T are defined in the same way.

## 4. The two reflections

P(σ) := (2/π)arctan((σ/(1+σ))^{1/2}) for σ > 0, P(σ) = 0 for σ ≤ 0: the probability that the exit from K, started at 0, is on the right side at a distance ≤ σ. P(σ+τ)−P(σ) ≤ P(τ) ≤ τ^{1/2}. For the start x_1, |x_1| ≤ ¼, these probabilities change by ≤ C|x_1|. Put
  c⁺(p) = P(p−½)+P(p−3/2), z(p) = 2P(ρ(p)), **a(p) = e(p)c⁺(p), b(p) = e(p)z(p).**

*(Q4) Theorem J⁺⁺ with Corollary 2, in the following form.* Let S_0 = K∪N, N ⊂ {0 < dist ≤ ϱ}, |x_1| ≤ ½−ϱ, h = ½−|x_1|. Let I_i = ½+[p_i,q_i] or −½−[p_i,q_i], p_i > 0, be finitely many intervals with heights β_i ≥ 0, ℓ the function (1.1), (1.2) of [J] built from them, and g ≥ 0 a step function that vanishes at all points at a distance > h from K. Let B be a finite union, and let F ∈ PW_{tB} satisfy ∫_{ℝ∖S_0}|F|²e^{−2πt max{ℓ,g}}dx ≤ e^{o(t)}. Then log|F(x)| ≤ πt(|B|u_{S_0}(x_1)+E_{x_1}max{ℓ,g}(X_τ)+o(1)) (exit from S_0) for x = x_1, for x ∈ N, and, if x_1 = ±1/6, for all x ∈ K beyond x_1. [In [J] the I_i are components of the set and β_i their contents; the proof uses only the inequalities (1.3) of [J], and these hold for the functions built from any intervals and heights.]

We estimate A_x(S°,T°), x ∈ S°. By Lemma 5 of [B] it is enough to bound log|F(x)|, F ∈ 𝓕(t;S°,T°); F has its frequencies in tT°. δ_1 := η^{1/3}.

**4.1. Points x ∈ F:** ≤ Y_S < ¼. **Points x ∈ K, |x| ≥ δ_1.** Use (Q4) for F itself, B = T°, I_k = hull F_k, β_k = Y_S, g = 0, with x_1 = x if |x| ≤ 1/6 and x_1 = ±1/6 if |x| ≥ 1/6. By Lemma G u_{S_0}(x_1) ≤ ((½+η)²−δ_1²)^{1/2}. So log|F(x)| ≤ πt((1+η)((½+η)²−η^{2/3})^{1/2}+Y_S+o(1)) ≤ πt(½−½η^{2/3}) for small η, and ½−½η^{2/3}+Hκ(f+f′) < ½−.001(f+f′).

**4.2. Points x ∈ K, |x| ≤ δ_1 (put x_1 = x), and points x ∈ N (put x_1 = 0).** Let J_f = {j : p′_j ≥ 3/2} and B = T°∖∪_{j∈J_f}F′_j. Then F = F_B+Σ_{j∈J_f}φ′_j, φ′_j the part with frequencies in tF′_j. By Proposition 4 (exchanged roles, b = β_k on F_k) log|φ′_j| ≤ πt(β′_j+o(1)) on ℝ, and log|φ′_j(x)| ≤ πt(max{β_k : dist(x,F_k) ≤ ω′}+o(1)) if dist(x,K) ≥ ρ(p′_j)+ω. Let ℓ be built from the intervals I_k = hull F_k+[−ω′,ω′] with the heights β_k, and g = max{β′_j : j ∈ J_f, dist(x,K) ≤ ρ(p′_j)+ω} [FIX NP-F3: ≤ instead of <, because Corollary 2 of [J] is formulated for upper semicontinuous step functions; at the end points both bounds for φ′_j hold]. As ρ(p′_j)+ω ≤ ρ(3/2)+ω < .35 < h, g is admissible in (Q4). Off S_0 |F_B| ≤ |F|+Σ|φ′_j| ≤ e^{πt(max{ℓ,g}+o(1))} [on F_k |F| ≤ e^{πt(β_k+o(1))}, off S° |F| ≤ 1], and the integral condition holds [for |x| ≥ X+2 φ′_j = k̃_t∗k_t∗F, and the kernels are ≤ e^{o(t)}(1+|u|)^{−2}, multiplied by e^{−πt(height)} on the obstacles; so ∫_{|x|≥X+2}|φ′_j|² ≤ e^{o(t)}]. By (Q4)
 (4.1) log|F_B(x)| ≤ πt(|B|u_{S_0}(x_1)+E_{x_1}max{ℓ,g}(X_τ)+o(1)), |F| ≤ |F_B|+Σ_j|φ′_j|, β′_j ≤ Y.
*The expectation.* If the exit point from K lies in N (probability ≤ C√η), the later exit from S_0 costs at most Y. So E_{x_1}max{ℓ,g} ≤ E^K_{x_1}ℓ+E^K_{x_1}g+C√ηY (exit from K). ℓ is at most the sum of the functions ℓ_k built from the single intervals. For I_k on the right, [p,q] = [p_k−ω′,p_k+|hull F_k|+ω′], ℓ_k = β_k on the right for s ∈ [p,q] and s ≤ q−2h, on the left for p−1 ≤ u ≤ q−h and u ≤ q−3h. With h = ½−|x_1| the probability of this set is ≤ [P(q−1)−P(p−1)]+[P(q)−P(p)]+P(q−½)+P(q−3/2)+Cδ_1^{1/2} ≤ c⁺(p_k)+Cω^{1/2}, if Lη+2ω′+δ_1 ≤ ω; and if p_k < ¼, it is ≤ P(q)−P(p) ≤ (Lη+2ω′)^{1/2}. In the same way E^K_{x_1}g ≤ Σ_{j∈J_f}β′_j(z(p′_j)+Cω^{1/2}). As e(p) ≤ C for p ≥ ¼, and by Lemma 3 (s = r/2), with n = |S∩{0 < dist ≤ r/2}|,
 (4.2) |B|u_{S_0}(x_1)+E_{x_1}max{ℓ,g} ≤ ½(1+n)|B|+½Σ_{p_k≥¼}m_ka(p_k)+½Σ_{j∈J_f}m′_jb(p′_j)+Err,
  Err ≤ [Cω^{1/2}+n_κHC_r(Lη+2ω′)^{1/2}+C_rHη^{1/2}](f+f′).
*Budget.* |S| = 1+n+f, |T| ≥ |B|+Σ_{J_f}m′_j, |B| ≥ 1; so ½|S||T| ≥ ½(1+n)|B|+½f+½Σ_{J_f}m′_j. Together with (2.1): *for all x ∈ S° the bound of A_x(S°,T°), increased by Hκ(f+f′), is ≤ ½|S||T|−min{.001(f+f′),M_S}*, where
 (4.3) M_S = ½(f−Σ_{p_k≥¼}m_ka(p_k))+½Σ_{p′_j≥3/2}m′_j(1−b(p′_j))−Err−Hκ(f+f′).
With exchanged roles the same holds for A_ξ(T°,S°), ξ ∈ T°, and
 (4.4) M_T = ½(f′−Σ_{p′_j≥¼}m′_ja(p′_j))+½Σ_{p_k≥3/2}m_k(1−b(p_k))−Err−Hκ(f+f′).
[FIX NP-F4:] *Uniformity.* Let w = β_k on I_k, w = g elsewhere (maximum, if both apply); w does not depend on x_1, and w ≤ max{ℓ,g} for the function ℓ that belongs to any x_1. The functions x ↦ t^{−1}log sup|G(x)|, sup over G ∈ PW_{tB} with ∫_{ℝ∖S_0}|G|²e^{−2πtw} ≤ 1, are equicontinuous on compact sets, uniformly in t ((1.5) of weighted_reflection.md). (Q4) bounds them at the points of a finite δ-net (points x_1, resp. points x ∈ K beyond ±1/6), and the right side of (4.1) is continuous in x_1. Let t → ∞ and then δ → 0. In 4.1 the same argument is used with w = Y_S on the hulls of the F_k.

## 5. The balance

**Lemma 5.** *a(p) = 0 for p ≤ ½, a(p) ≤ .84 for p ≤ 3/2, and a(p)+b(p) ≤ 1.985 for p ≥ 3/2.*
*Proof.* ρ, e, z decrease, c⁺ increases. The following ρ̄ satisfy (4/π)I(1+2ρ̄) < p, so ρ(p) < ρ̄:

| p | .5 | .6 | .8 | 1 | 1.5 | 1.55 | 1.6 | 1.65 | 1.7 | 1.75 | 1.8 | 1.9 | 2 | 2.2 | 2.5 | 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ρ̄ | 1.176 | .965 | .703 | .547 | .341 | .328 | .315 | .304 | .293 | .283 | .273 | .256 | .240 | .213 | .181 | .143 |
| (2/π)I(1+2ρ̄) (< p/2) | .2498 | .2998 | .3995 | .4989 | .7478 | .7724 | .7988 | .8226 | .8479 | .8724 | .8984 | .9466 | .9971 | 1.0967 | 1.2461 | 1.4924 |
| e ≤ 1+2ρ̄ | 3.352 | 2.930 | 2.406 | 2.094 | 1.682 | 1.656 | 1.630 | 1.608 | 1.586 | 1.566 | 1.546 | 1.512 | 1.480 | 1.426 | 1.362 | 1.286 |
| z ≤ 2P(ρ̄) | – | – | – | – | .595 | .588 | .580 | .573 | .566 | .560 | .553 | .540 | .528 | .506 | .476 | .433 |
| c⁺(p) ≤ | 0 | .187 | .286 | .334 | .392 | .533 | .586 | .623 | .652 | .676 | .696 | .728 | .753 | .791 | .828 | .867 |

On an interval [p,p̂] between neighbouring values a ≤ e(p)c⁺(p̂), a+b ≤ e(p)(c⁺(p̂)+z(p)). This gives a ≤ .63, .84, .81, .83 on [.5,.6], [.6,.8], [.8,1], [1,1.5], and a+b ≤ 1.90, 1.95, 1.97, 1.97, 1.97, 1.97, 1.981, 1.96, 1.96, 1.91, 1.83 on the intervals from 1.5 to 3. For p ≥ 3 c⁺ ≤ 1 and a+b ≤ 1.286·1.433 < 1.85. ∎

*End of the proof of the Theorem.* Add (4.3) and (4.4); Σm_k ≤ f, Σm′_j ≤ f′, and by Lemma 5 every m_k with p_k < 3/2 gets a coefficient ½(1−a(p_k)) ≥ .08, with p_k ≥ 3/2 ½(2−a(p_k)−b(p_k)) ≥ .0075, and the rest of f the coefficient ½. So
  M_S+M_T ≥ .0075(f+f′)−2Err−2Hκ(f+f′).
Choose ω with Cω^{1/2} ≤ .0004 in Err, then r, then κ = .0004/H, then n_κ, then ω′ (Proposition 4 and n_κHC_r(4ω′)^{1/2} ≤ .0004), then A_0, L, and η_0 with Lη_0 ≤ 2ω′ and the other conditions. Then Err+Hκ(f+f′) ≤ .002(f+f′), so M_S+M_T ≥ .0035(f+f′), and one of the two numbers is ≥ .001(f+f′). If it is M_S, then A(S°,T°)+Hκ(f+f′) ≤ ½|S||T|−.001(f+f′); if it is M_T, the same follows from A(S°,T°) = A(T°,S°). By (2.1) this is the Theorem. ∎

## 6. Remarks
(1) (H) was used only in Proposition 4, for the pairs (E,F_k+[−ϑ,ϑ]): a small cluster against a set that is almost an interval. (2) With one kernel for each side of K′ (instead of one symmetric kernel) e(p) could be replaced by the smaller number that belongs to (2/π)I(1+2ρ) = p; then a(p) < 1 for all p, and one reflection would be enough. (3) Not covered: small parts at unbounded distances (H enters through the price of the light components and through the heights Y), and sets in which K itself is cut by very small gaps (see A's points (ii), (v) in LOG_common, 16:33).
