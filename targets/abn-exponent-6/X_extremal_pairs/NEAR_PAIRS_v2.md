Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/NEAR_PAIRS_FINAL_A.md` (md5 1680eb49f8656fe71e8047fe18e3f798). The fixes F4, F5 and a change of wording of the hostile audit are carried out and marked [FIX NP-...]; one quotation is replaced by the integrator. No theorem is changed. Both checks: Theorems 1, 2, 3. Hostile audit only: Lemmas 3, 4. **The blind reader proves Theorems 1 and 2 without the hypothesis (H) on pairs with fewer components; see `NEAR_PAIRS_WITHOUT_H_v2.md`.** "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, near_intervals.md and constructor_A.md in `../../abn-exponent-4/E_two_intervals/`, CLOSING_GAPS_FINAL_A.md in `../../abn-exponent-4/S_supremum/`, weighted_reflection.md in `../../abn-exponent-4/R_reflection/`, POINT_REFLECTION_FINAL_A.md in `../../abn-exponent-4/P_point_reflection/`, NEAR_MIRRORS_FINAL_A.md and ANY_PARTNER_FINAL_D.md in `../../abn-exponent-5/G_far_unions/`, FEW_COMPONENTS_E.md in `../../abn-exponent-5/H_short_hulls/`. LOG_common, PAIR_METHOD_E.md, HEAVY_PIECES_FINAL_A.md, polarization.md and the programs code/... are not published. See `../AUDIT.md`.

# N131: pairs of small defect, for a fixed number of components; small parts at any distance, and long components that are cut by tiny gaps (constructor A)

**Status.** 30 December 2026. Complete proof relative to `../one_set_D/SMALL_PARTS_FINAL_D.md` ("[D]", md5 8887b27d…; Theorem 1 below is a variant of its theorem, and all changes of its proof are listed), `../one_set_D/DECOUPLING_FINAL_D.md` ("[Dec]", Theorem 1), `../one_set_D/BOUND_FINAL_D.md` ("[B]": definitions, removal), near_intervals.md (Lemma 18), NEAR_MIRRORS_FINAL_A.md. No computer (except the table of [D]). The theorem and its proof are joint work of the lines A and D.

## 0. Results
Exponents A(S,T), A_x(S,T) as in [B]; #S = number of components; u_S the Martin function, m(S) = max u_S, **d(S) = |S|−2m(S) ≥ 0** (the *defect*; d(S) = 0 only for intervals). For N ≥ 2 let

(H_N) A(S′,T′) ≤ ½|S′||T′| *for all finite unions S′, T′ with #S′+#T′ < N.*

**Theorem 1 (small parts at any distance).** *For every N there is η_0(N) > 0 such that: let S, T be finite unions, #S+#T ≤ N, K a component of S and K′ one of T, |K| = |K′| = 1, |S∖K| ≤ η_0, |T∖K′| ≤ η_0 (no assumption on positions and gaps). If (H_{#S+#T}) holds, then A(S,T) ≤ ½|S||T|−.001(d(S)+d(T)).*
    10|
**Theorem 2 (pairs of small defect).** *For every N there is η_*(N) > 0 such that: let #S+#T ≤ N, |S| = |T| = 1, d(S) ≤ η_*, d(T) ≤ η_*. If (H_{#S+#T}) holds, then A(S,T) ≤ ½, with strict inequality unless S and T are intervals.*

**Theorem 3 (extremal counterexamples exist).** *Let Θ_N := sup{2A(S,T)/(|S||T|) : #S+#T = N}. If (H_N) holds and Θ_N > 1, then the supremum is attained. Every pair with #S+#T = N, |S| = |T| = 1, 2A(S,T) = Θ_N satisfies*
 (a) max{d(S),d(T)} > η_*(N);
 (b) *if R ≠ ∅, R ≠ S, is a union of components of S and A_x(S,T) ≤ β uniformly on R, then β ≥ ½(|R|+Θ_N−1); the same for T;*
 (c) *A(S′,T) ≤ A(S,T) for every S′ that arises from S by translations of the components, as long as they do not overlap.*

So, if A(S,T) ≤ ½|S||T| is false for some finite unions, then there is a counterexample that maximizes A(S,T)/(|S||T|) among all pairs with at most N components, N minimal; the two sets are not both close to intervals [FIX NP, wording: max{d(S),d(T)} > η_*(N)], every component carries at least its fair share (b), and no gap can be changed with profit (c). In an induction on the number of components only such pairs have to be excluded.

*Notation.* A_* := 2C_0 with the absolute constant C_0 of Nazarov's inequality δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|}; so A_y(S,T) ≤ A_* uniformly on S, if |S||T| ≤ 2 (use |F(y)|² ≤ t|T|‖F‖_2² for F ∈ PW_{tT}). T_ε = T+[−ε,ε]; |T_ε| ≤ |T|+2ε#T and #T_ε ≤ #T.

**Lemma 3 (contents from the local mass).** *Let |S|, |T| ≤ 1.2, 0 < ρ ≤ 1, let Y be a non-empty union of components of S such that at least one component of S does not meet Y+[−ρ,ρ]; let μ = |S∩(Y+[−ρ,ρ])|. If (H_{#S+#T}) holds, then A_y(S,T) ≤ C(#T)μ/ρ uniformly for y ∈ Y.*
*Proof.* Cover Y by finitely many intervals Q of length ρ/8 that meet Y. S_0 := S∩(Q+[−ρ/2,ρ/2]) ⊂ Y+[−ρ,ρ], S_1 := the closure of S∖S_0; so |S_0| ≤ μ, and S_1 has distance ≥ ρ/2 from Q. [FIX NP-F5:] Isolated points of S_0 are omitted; they belong to S_1 as end points of its intervals, and they are not in Q. By Theorem 1 of [Dec] with the contents A_* on S_1 and 2ε = 3A_*/ρ > (2/π)·2A_*/(ρ/2): A_y(S,T) ≤ A_y(S_0,T_ε) uniformly for y ∈ Q∩Y. Different components of S_0 come from different components of S (S_0 is the intersection of S with an interval), and at least one component of S does not meet S_0; so #S_0 < #S, #T_ε ≤ #T, and (H_{#S+#T}) gives A(S_0,T_ε) ≤ ½μ(|T|+3A_*#T/ρ). ∎

## 1. Proof of Theorem 1
We follow [D] and use its notation (f, f′, r, ω, Λ, clusters, e(p), c⁺(p), z(p), a(p), b(p), M_S, M_T). The changes are the following. C_N denotes constants that depend on N and r.

**(a) No light components.** Section 2 of [D] (removal of the light components, the only place where the price |hull T| enters, and Lemma 2 there) is omitted: S° = S, T° = T, and n_κ is replaced by N. A component ≠ K of S in {dist ≥ r} has length ≤ f. If 2N(1+2A_0)η < r−η, there is r* ∈ (r+η,2r) such that both points at distance r* from K have distance ≥ A_0f from all components of S in {dist ≥ r}. The components beyond r* are united to clusters as in [D]; |hull F_k| ≤ Lf with L = N(1+A_0), at most N clusters.
**(b) Heights.** (2.3) of [D] is replaced by: A_y(S,T) ≤ Y_S := C_Nf on F, A_ξ(T,S) ≤ Y_T := C_Nf′ on F′. This is Lemma 3 with Y = F, ρ = r/4: the points of F have distance ≥ r* > r from K, so Y+[−ρ,ρ] ⊂ {dist > r/2} does not meet K, and μ ≤ f. Lemma 3 holds with the same constants for S+[−h,h], T+[−h,h], h small (the same components), as is needed for the transfer from exponents to parts (Lemma 5 of [B]). As before Y := Y_S+Y_T ≤ C_N(f+f′) ≤ 2C_Nη. We take C_N ≥ ½(e(¼)+ω), so that also β_k ≤ Y_S.
**(c) Unbounded distances.** In Proposition 4 of [D] the numbers p_k now lie in [¼,∞). The condition (3.2) there reads (4/π)[ℓ′I(1+2ρ_1/ℓ′)+Y/ρ_1+Yη^{−1/2}] < p_k−2r with ρ_1 = ρ(p_k)+ω/4 ≥ ω/4. The function p ↦ p−(4/π)I(1+2ρ(p)+ω/2) is continuous and positive on [¼,∞) and tends to ∞ for p → ∞ (I(1+ω/2) is a fixed number), so it has a positive minimum; and ℓ′I(1+2ρ_1/ℓ′) → I(1+2ρ_1) for r → 0 (ℓ′ = 1+4r), uniformly for ρ_1 ≥ ω/4, and Yη^{−1/2} ≤ 2C_Nη^{1/2}. So (3.2) holds for r ≤ r(ω) and η ≤ η_0(N), and r depends only on ω. In the definition of k_t take b > max S+g_1. The constants in "uniformly in φ and ξ" may depend on the pair (S,T); this is all that is used. In the second cut take A_0 > (8/π)C_N/ω′. The measure of the set E is ≤ 1+4r+2ρ_1+ω′+N(f′+2ω′). The pairs (E,F_k+[−ϑ,ϑ]) have fewer than #S+#T components, as in [D].
**(d) Section 4 of [D].** In 4.1 use Y_S ≤ C_Nη: for x ∈ K, |x| ≥ δ_1 = η^{1/3}, log|F(x)| ≤ πt((1+η)((½+η)²−η^{2/3})^{1/2}+C_Nη+o(1)) ≤ πt(½−½η^{2/3}) for small η, and ½−½η^{2/3} ≤ ½|S||T|−.001(d(S)+d(T)), because d(S)+d(T) ≤ 2η. In 4.2 replace X+2 by a bound for S∪T, and n_κHC_r, C_rH by NC_N, C_N in Err.
    30|**(e) The gain from the near part.** In (4.2) of [D] the term |B|u_{S_0}(x_1) was estimated by ½(1+n)|B|+C_rηf|B| (Lemma 3 of [D]; |N|−n ≤ f). We also have u_{S_0} ≤ m(S_0) = ½(1+|N|−d(S_0)) ≤ ½(1+n+f−d(S_0)). Take the first bound with the weight 1−τ and the second one with the weight τ = .005:
  |B|u_{S_0}(x_1) ≤ ½(1+n)|B|+C_rηf|B|+½τ|B|(f−d(S_0)).
As 1 ≤ |B| ≤ 1.02, (4.3) of [D] holds with M_S+½τd(S_0)−.0026f in the place of M_S, and (4.4) with M_T+½τd(T_0)−.0026f′. With Lemma 5 of [D] (it covers all p ≥ ½) and Err ≤ .001(f+f′) (choice of ω, then r, ω′, A_0, L, η_0 as in [D])
  M_S+M_T ≥ (.0075−.0026−.002)(f+f′)+.0025(d(S_0)+d(T_0)) ≥ .0025[(f+d(S_0))+(f′+d(T_0))] ≥ .0025(d(S)+d(T)),
because d(S) = |S|−2m(S) ≤ |S_0|+f−2m(S_0) = d(S_0)+f. So one of the two numbers is ≥ .00125(d(S)+d(T)). If f = f′ = 0, then S = S_0, T = T_0, and Theorem J⁺⁺ without weights gives A(S,T) ≤ min{|T|m(S),|S|m(T)} ≤ ½|S||T|−¼(d(S)+d(T)). ∎

**(f) Uniformity in x (it concerns 4.1, 4.2 of [D] as well).** Theorem J⁺⁺ gives, for every fixed x_1, a bound with a constant that may depend on x_1; for the bound of A(S,T) one needs uniformity. By (1.5) of weighted_reflection.md the functions x ↦ t^{−1}log p_{s,x}(e) are equicontinuous on compact sets, uniformly in t (Remark in Section 1 of POINT_REFLECTION_FINAL_A.md). So one uses finitely many points x_1 that form a δ-net; the bounds in 4.1, 4.2 are continuous in x_1 and S, T, and one lets δ → 0 and then h → 0 for the sets S+[−h,h], T+[−h,h]. [FIX NP-F4: the weight ℓ depends on x_1; see the paragraph "Uniformity" at the end of 4.2 of SMALL_PARTS_v2.md.] (For p_k < ¼ and x_1 ≠ 0 the probability in 4.2 is ≤ C(q−p)^{1/2}; this is what is used in Err.)

## 2. Proof of Theorem 2
Let η_0 = η_0(N) ≤ 1/10 be the number of Theorem 1, q_0 := η_0/4, c_1 := .0009, d = d(S), d′ = d(T). If S or T is an interval, A(S,T) = |S|m(T), resp. |T|m(S), and nothing is to be proved. Let d, d′ > 0 be small. *Gap distance* of a component from a point x_0 = total length of the gaps between them. C_N now depends only on N.

**Step 1 (filling the tiny gaps).** Let u_S(x_0) = m(S), G(d) := 32q_0e^{−.29q_0/d}, d so small that 2G(d) ≤ q_0/40. *The components to the right of x_0 with gap distance ≥ 2G(d) have together measure < q_0*: otherwise Lemma 18 (with q = q_0, G = 2G(d)) gives d ≥ .29q_0/log(16q_0/G(d)), that is G(d) ≤ 16q_0e^{−.29q_0/d} = ½G(d). The same on the left. Let J be the hull of the components with gap distance < 2G(d) from x_0 (J contains the component of x_0), S^♯ := S∪J. J is a component of S^♯,
    40| (2.1) e := |J∖S| ≤ 4G(d), |S∖J| < 2q_0 = η_0/2, |J| ≥ 1−η_0/2 ≥ .9, #S^♯ ≤ #S.
In the same way T^♯ = T∪J′, e′ ≤ 4G(d′). Theorem 1 applies to S^♯/|J|, T^♯/|J′| (|S∖J|/|J| ≤ η_0). As A(λS,μT) = λμA(S,T) and d(λS) = λd(S), it gives
 (2.2) A(S,T) ≤ A(S^♯,T^♯) ≤ ½(1+e)(1+e′)−.001(|J′|d(S^♯)+|J|d(T^♯)) ≤ ½+e+e′−c_1(d(S^♯)+d(T^♯)).
If e+e′ < c_1(d(S^♯)+d(T^♯)), we are done.

**Step 2 (both filled sets are extremely close to intervals).** Let now d(S^♯)+d(T^♯) ≤ ε_1 := (e+e′)/c_1. Let D = max{d,d′}, and let D = d′ = d(T) (otherwise exchange S and T; A(S,T) = A(T,S)). By (2.1)
 (2.3) ε_1 ≤ (256q_0/c_1)e^{−.29q_0/D}.
Let x_1 be a maximum point of u_{S^♯}, s := ε_1^{1/2}, and let J_1 be the hull of all components of S^♯ that are reached from x_1 without crossing a gap of length ≥ s. So |J_1∖S^♯| ≤ Ns, and all components outside J_1 have distance ≥ s from J_1 and gap distance ≥ s from x_1. *Claim:* q_1 := |S^♯∖J_1| ≤ 100ε_1log(32/s). Consider the right side and scale S^♯ to measure 1 (|S^♯| ≤ 1+e ≤ 2). Let q > 0 be the measure of the part to the right of J_1, q̃ = min{q,½}, G = min{s/2,q̃/40}. Lemma 18 gives ε_1 ≥ .29q̃/log(32q̃/G), so q̃ ≤ (log 1280/.29)ε_1 ≤ 25ε_1 or q̃ ≤ 3.5ε_1log(32/s); for small ε_1 this is < ½, so q = q̃. Both sides and the scaling give a factor ≤ 4. 
By Lemma 3 (for S^♯, T, Y = S^♯∖J_1, ρ = s/2; Y+[−ρ,ρ] does not meet J_1, μ = q_1) A_y(S^♯,T) ≤ b := C_Nq_1/s uniformly for y ∈ Y. By removal and the theorem for one interval
    50| (2.4) A(S,T) ≤ A(S^♯,T) ≤ b+A(S^♯∩J_1,T) ≤ b+A(J_1,T) = b+|J_1|m(T) ≤ b+(1+e+Ns)·½(1−D)
    ≤ ½−½D+C_Nε_1^{1/2}log(32/ε_1^{1/2}).
By (2.3) the last term is ≤ ¼D, if D ≤ η_*(N). So A(S,T) ≤ ½−¼D. ∎

## 3. Proof of Theorem 3
**Lemma 4 (outer continuity).** *Let S, T be finite unions, S_h = S+[−h,h]. Then A(S_h,T) ≤ A(S,T)+|hull T|·max{u_{S_h}(x) : x ∈ S_h∖int S}, and the maximum tends to 0 for h → 0.*
*Proof.* Let F ∈ PW_{tT}, ∫_{ℝ∖S_h}|F|² ≤ 1, and let β be the last term. By the bound for one interval |F| ≤ e^{πt(β+o(1))} on S_h∖S. So ∫_{ℝ∖S}|F|² ≤ e^{2πt(β+o(1))} and ‖F‖_2 ≤ e^{πt(β+A(S,T)+o(1))}. u_{S_h} → u_S uniformly ((F4) of [B]), u_S is continuous and 0 on ℝ∖int S. ∎

*Existence.* By Nazarov's inequality Θ_N < ∞. Let #S_k+#T_k = N, |S_k| = |T_k| = 1, 2A(S_k,T_k) → Θ_N > 1; we may assume #S_k = n_1, #T_k = n_2 for all k. n_1, n_2 ≥ 2, because A(S,T) ≤ ½|S||T| if one set is an interval.
(i) *The gaps are bounded.* Suppose that (for a subsequence) S_k has a gap of length D_k → ∞; let S′_k, S″_k be the parts of S_k on the two sides of it. By Theorem 1 of [Dec] with the contents A_* on S″_k and 2ε_k = 2A_*/D_k > (2/π)·2A_*/D_k: A_x(S_k,T_k) ≤ A_x(S′_k,(T_k)_{ε_k}) uniformly for x ∈ S′_k, and by (H_N) this is ≤ ½|S′_k|(1+2ε_kN). In the same way for x ∈ S″_k. So A(S_k,T_k) ≤ ½(1+2ε_kN) → ½, a contradiction. The same holds for T_k.
(ii) *The limit.* After translations all S_k, T_k lie in a fixed interval, and for a subsequence all end points converge. Let S* be the union of the limits of those components of S_k whose lengths do not tend to 0 (touching intervals are united), and P the finite set of the limit points of the other components that do not lie in S*; T*, P′ in the same way. |S*| = |T*| = 1, #S* ≤ n_1, #T* ≤ n_2. Let h > 0 be small. For large k S_k ⊂ S*_h∪P_h, T_k ⊂ T*_h∪P′_h (P_h = P+[−h,h]). On P_h the Martin function of S*_h∪P_h is ≤ Ch, C independent of h ([integrator:] Lemma 1(a) of [D] with the closed set S*_h, a fixed s ≤ ¼dist(P,S*), s ≤ 1, and (F1): it is ≤ (1+C_1/s)·½|P_h| ≤ (1+C_1/s)h#P; version 1 quoted Lemma 1 of HEAVY_PIECES_FINAL_A.md); so the exponents A_x on P_h are ≤ C′h, and the same holds for T. By removal and Lemma 4 (used for S* and then for T*)
  A(S_k,T_k) ≤ A(S*_h∪P_h,T*_h∪P′_h) ≤ A(S*_h,T*_h)+2C′h ≤ A(S*,T*)+o(1) (h → 0).
So ½Θ_N ≤ A(S*,T*). If #S*+#T* < N, then A(S*,T*) ≤ ½ by (H_N), a contradiction. So #S*+#T* = N, and (S*,T*) is a maximizer.
*Properties.* (a) is Theorem 2, because A(S,T) > ½ and neither set is an interval. (b) By removal and (H_N) ½Θ_N = A(S,T) ≤ β+A(S∖R,T) ≤ β+½(1−|R|). (c) |S′| = |S|, #S′ ≤ #S, and (H_N), Θ_N > 1. ∎

## 4. Remarks
(1) *Dependence on N.* It enters only through the measure of the neighbourhoods of the small components and through the enlarged measure |T_ε| in Lemma 3. For small parts in a bounded region X|K| the theorem of [D] has constants that do not depend on N (light components are removed at the N = 1 price, Lemma 2 of [D] or HEAVY_PIECES_FINAL_A.md). For the induction on the number of components the form given here is sufficient.
(2) *What is left open.* The inequality A(S,T) ≤ ½ for the pairs with max{d(S),d(T)} > η_*(N). η_*(N) is not explicit. [numerical] In the tests of line E (PAIR_METHOD_E.md with Theorem J⁺, up to 4 components in each set) the bounds give A(S,T) ≤ ½−.29·min{d(S),d(T)}, and for pairs with far pieces in both sets the tests with Theorem J⁺⁺ give ½−.06(d(S)+d(T)) or better; a proof of such an inequality for all N is missing.
(3) Theorem 1 with (e) shows that the gain is proportional to the defects, not only to the far masses.
