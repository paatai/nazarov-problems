Curated by Paata Ivanisvili

*Final text of 31 December 2026: `SMALL_DEFECTS_ABSOLUTE_FINAL_A.md` (md5 c94cb6fcca44e1d0db3282a21725cd6b) with the remarks C2, C3, C4 of the hostile audit (reports/smalldefect_audit_hostile.md). No statement and no constant has changed.*

# N131: the small-defect regime is closed: an absolute constant d_0, any hulls, any numbers of components (fourth round, constructor A)

**Status.** 30 December 2026, version 6 (version 5 with the normalization |S| = |T| = 1 in the statement of Theorem 5 and with cosmetic changes, after two independent internal readings, reading_SMALL_DEFECTS_V5_a.md and reading_SMALL_DEFECTS_V5_b.md: proof correct). Complete proof, no computer, relative to SMALL_DEFECTS_FINAL_A.md ("[SD]"), SMALL_DEFECTS_FAR_FINAL_A.md ("[SF]"), `../one_set_D/DECOUPLING_FINAL_D.md` ("[Dec]", Theorem 1), near_intervals.md (Lemma 18), and through [SF] `../one_set_D/SMALL_PARTS_FINAL_D.md`. The constants are absolute but not computed. Compared with version 4: Section 2 is new and shorter (Lemma 2 and Proposition 3: disjoint masses); the hypotheses (i), (ii) of version 4, its recursion and the use of MASS_CONTENTS have disappeared.

**Theorem 5.** *There is an absolute constant d_0 > 0 such that: if S, T are finite unions with |S| = |T| = 1, (H_{#S+#T}) holds, and d(S), d(T) ≤ d_0, then A(S,T) ≤ ½.*

Here d(S) = |S|−2m(S), as in [SD]; without the normalization the hypothesis reads d(S) ≤ d_0|S|, d(T) ≤ d_0|T|, and the conclusion A(S,T) ≤ ½|S||T|.

There is no condition on the hulls, on the gaps and on the numbers of components. So in the induction on the number of components the regime of two small defects is settled: a minimal counterexample with |S| = |T| = 1 satisfies max{d(S),d(T)} > d_0.

*Idea.* Let the far components of both sets be ordered by their contents c_1 ≥ c_2 ≥ …. If c_j lies above a level w, then c_j−w is at most (mass near the component number j)·(number of components of the other set with contents > w)·(small constant). Take the j between n and 2n, and for w the content number 4n: the numbers n cancel after the summation over j, and what remains is the mass near these n components. For n = P, 2P, 4P, … these masses belong to disjoint sets. So the total drop of the contents from the number 2P on is at most (small constant)·(total far mass), whatever the number of components is.

## 1. Notation
|S| = |T| = 1, D := max{d(S),d(T)}, 2A(S,T) > 1, (H) = (H_{#S+#T}), D ≤ d_0. Let q_0 ≤ r/10 be an absolute number that is chosen at the end; the constants C, A_*, n(κ), g(κ) below do not depend on it. J_S as in [SD], Section 0; S^♯ := S∪J_S, e_S := |S^♯∖S|; T^♯, e_T in the same way. e_S ≤ 4G(d(S)) with G(d) = 32q_0e^{−.29q_0/d}; so, if D ≤ d_0(q_0),
 (1.0) e_S, e_T ≤ D³, #S^♯ ≤ #S, #T^♯ ≤ #T, |S∖J_S|, |T∖J_T| < 2q_0.
S̃ := S^♯/|J_S|, T̃ := T^♯/|J_T|, and after translations K = K′ = [−½,½] are the images of J_S, J_T; dist = distance from K, resp. K′; |S̃|, |T̃| ≤ 1.1. (J_S is a window, the hull of consecutive components of S; so it is a component of S^♯.) r ≤ 1/12 fixed (absolute), f := |{x ∈ S̃ : dist > r/2}|, f′ the same for T̃, g := f+f′. A_* ≥ 1: absolute bound for all exponents A_y(S̃,T̃), A_ξ(T̃,S̃). C: absolute constants (they may depend on r).
*Far components:* the components of S̃, T̃ that are contained in {dist ≥ r}. The components ≠ K have lengths ≤ .21r, so those that are not far lie in {dist ≤ 2r}. For a far component Q let the *content* a(Q) be the infimum of the β with A_y(S̃,T̃) ≤ β uniformly for y ∈ Q (Q ⊂ S̃), resp. A_ξ(T̃,S̃) ≤ β uniformly for ξ ∈ Q (Q ⊂ T̃). c̄ := the largest a(Q) of all far components of both sets; g_* := the measure of all far components of both sets together; so g_* ≤ g.
**(1.1)** *g_* ≤ 13c̄, if there are far components.* [Let R be the union of the components of S that correspond to far components of S̃. If A_y(S,T) ≤ β uniformly on R, then ½ < A(S,T) ≤ β+A(S∖R,T) ≤ β+½(1−|R|), so β ≥ ½|R|. Contents do not decrease from (S,T) to (S^♯,T^♯), and 1/|J_S|, 1/|J_T| are between .99 and 1.03; so |R| ≤ 2.1c̄, and the far components of S̃ have the measure ≤ 2.2c̄. The same for T̃.]
**(1.2)** g_* ≤ g ≤ C(d(S^♯)+d(T^♯)) ≤ CD. [Lemma 18 of near_intervals.md for S^♯/|S^♯| with G = q/40: mass q ≤ r/4 on one side at gap distance ≥ r/4 from the maximum point, which lies in K, gives d ≥ .29q/log 1280; d(S^♯) ≤ d(S)+e_S.]

## 2. The number of heavy far components
Suppose that there are far components. Let 0 < κ < 1 and
 ρ := max{32c̄^{1/2}, κ/416}, Δ := 4A_*/ρ+8ρ+8, P := ⌈Δ/ρ⌉.
Then (2.1) (4/π)(c̄/ρ+2A_*/Δ) < 2ρ [c̄/ρ ≤ ρ/1024, 2A_*/Δ ≤ ρ/2], and (2.2) g_* ≤ ρ/4 [otherwise g_*² > 64c̄ ≥ (64/13)g_*, so g_* > 4; but g_* ≤ .42r].

*Outer components:* the components of S̃, T̃ that are contained in {dist ≥ Δ}. *Selection:* go through the outer components of S̃ in the order of decreasing contents (equal contents in any order) and select Q if Q has a distance ≥ 2ρ from all components that were selected before. Do the same with T̃. Let Q_1, …, Q_M be all selected components of BOTH sets, numbered such that the numbers c_j := a(Q_j) are nonincreasing; c_j := 0 for j > M. Let (Q)_ρ be the closed ρ-neighbourhood, m_j := |S̃∩(Q_j)_ρ| if Q_j ⊂ S̃, m_j := |T̃∩(Q_j)_ρ| if Q_j ⊂ T̃, m_j := 0 for j > M, and N(w) := #{j : c_j > w}.
 (2.3) *Σ_jm_j ≤ g_*.* [For the selected components of one set the sets (Q_j)_ρ have at most end points in common, and they lie in {dist ≥ Δ−ρ}, where this set has only far components.]
 (2.4) *Every outer component Q′ with a(Q′) > w is contained in the (2ρ+g_*)-neighbourhood of a selected component Q_j of the same set with c_j > w.* [Q′ itself, or the reason why Q′ was not selected: an earlier Q_j, so c_j ≥ a(Q′), at a distance < 2ρ from Q′; |Q′| ≤ g_*.]

**Lemma 2.** *c_j ≤ w+4ρ·m_j·(P+N(w)) for all j ≤ M and all w ≥ 0.*
*Proof.* Let Q_j ⊂ S̃ (the other case is the same with S̃, T̃ exchanged). Let T̂ be T̃ without its outer components with contents ≤ w. By removal A_y(S̃,T̃) ≤ w+A_y(S̃,T̂) for y ∈ S̃.
*Decoupling.* S_0 := S̃∩(Q_j)_ρ, S_1 := the closure of S̃∖S_0. For the partner T̂ ⊂ T̃ the exponents of S̃ are not larger than for T̃: on S_1 they are ≤ c̄ on far components, and S_1 has a distance ≥ ρ from every y ∈ Q_j; they are ≤ A_* on the other components, which lie in {dist ≤ 2r}, at a distance ≥ Δ−2r ≥ Δ/2 from Q_j. So by (2.1) 𝓜[m](y) ≤ (4/π)(c̄/ρ+2A_*/Δ) < 2ρ for all y ∈ Q_j. [Dec], Theorem 1 (compact set Q_j, ε = ρ): A_y(S̃,T̂) ≤ A_y(S_0,T̂_ρ) uniformly on Q_j. S_0 consists of parts of far components, at most one part of each (single points are omitted), and K is not among them; so #S_0+#T̂_ρ < #S̃+#T̃ ≤ #S+#T, and (H) gives A_y(S_0,T̂_ρ) ≤ ½m_j|T̂_ρ|. Hence c_j ≤ w+½m_j|T̂_ρ|.
*The measure of T̂_ρ.* The components of T̂ that are not outer have lengths ≤ 1.1 and meet {dist < Δ}; so with their ρ-neighbourhoods they contribute ≤ 1+2(Δ+1.1+ρ) ≤ 3Δ. The outer components of T̂ have contents > w; by (2.4) they lie in the (2ρ+g_*)-neighbourhoods of at most N(w) selected components, and contribute ≤ N(w)(g_*+2(2ρ+g_*)+2ρ) ≤ 7ρN(w), by (2.2). So |T̂_ρ| ≤ 3Δ+7ρN(w) ≤ 8ρ(P+N(w)). ∎

**Proposition 3 (disjoint masses).** *c_{2P} ≤ 32ρg_*; so fewer than 2P selected components have contents > 32ρg_*.*
*Proof.* β_i := c_{2^iP}, i ≥ 0; β_i = 0 for large i (M is finite; the size of M does not matter). Let i ≥ 1 and 2^{i−1}P < j ≤ 2^iP. We claim β_i−β_{i+1} ≤ 4ρm_j·2^{i+2}P. If j > M, both sides are 0. If j ≤ M, use Lemma 2 with w = β_{i+1}: c_j ≥ β_i; an index l with c_l > c_{2^{i+1}P} is < 2^{i+1}P, so P+N(w) ≤ P+2^{i+1}P ≤ 2^{i+2}P. Now add the claim over the 2^{i−1}P indices j of the block and divide by 2^{i−1}P:
  β_i−β_{i+1} ≤ 32ρ·Σ_{2^{i−1}P<j≤2^iP}m_j (i ≥ 1).
The blocks are disjoint. The sum over i ≥ 1 and (2.3) give c_{2P} = β_1 ≤ 32ρg_*. ∎

**Corollary 4.** *Let g_* ≤ g(κ) := 10^{−8}κ². Then the far components Q of S̃ and those of T̃ with a(Q) > κc̄ are contained in n(κ) ≤ C/κ² intervals of length 1.*
*Proof.* 32ρg_* ≤ κc̄: if ρ = κ/416, this is g_* ≤ 13c̄, (1.1). If ρ = 32c̄^{1/2} ≥ κ/416, then c̄^{1/2} ≥ κ/13312, and 1024c̄^{1/2}g_* ≤ κc̄ follows from g_* ≤ κ·κ/(1024·13312). By Proposition 3 fewer than 2P selected components have contents > κc̄. By (2.4) the outer components with a(Q) > κc̄ lie in the neighbourhoods of these, intervals of lengths ≤ 5ρ; the far components that are not outer lie in {dist ≤ Δ+1}. κ/416 ≤ ρ ≤ 32A_*^{1/2}+1, so Δ ≤ C/κ, P ≤ C/κ². ∎

**Corollary 5.** *If g_* ≤ g(¼), then c̄ ≤ Cg.* *Proof.* Let a(Q) = c̄, Q ⊂ S̃. Remove from T̃ the far components with contents ≤ c̄/4: A_y(S̃,T̃) ≤ c̄/4+A_y(S̃,T̂), and T̂ is covered by C unit intervals (Corollary 4, κ = ¼; the components that are not far by 3). As in Lemma 1(a) of [SF] (window r/8, heights ≤ A_*, ε = C): A_y(S̃,T̂) ≤ C|S̃∩{dist > r/2}| ≤ Cf on Q. So c̄ ≤ c̄/4+Cf. ∎

## 3. Proof of Theorem 5
**Proposition A″.** *There is an absolute η_0 > 0 such that: let (S,T) be as in Section 1 (so 2A(S,T) > 1 and (H) hold), suppose that there are far components and |S̃∖K|, |T̃∖K′| ≤ η_0. Then A(S̃,T̃) ≤ ½|S̃||T̃|−.001(d(S̃)+d(T̃)).*
*Proof.* Proof of Proposition A′ of [SF]. There the light components were those with contents ≤ κg, κ absolute. By Corollary 5 κg ≥ κ′c̄ with κ′ = κ/C. By Corollary 4 for κ_2 := κ′/2 the components that are not light lie in n = n(κ_2) unit intervals, also those with a(Q) > κg/2. *Corollary 2 of [SF] for (S̃,T̃):* if a(Q) > κg, Q ⊂ S̃, remove from T̃ the far components with a ≤ κg/2; the rest T̂ is covered by n+3 unit intervals, A_y(S̃,T̃) ≤ κg/2+A_y(S̃,T̂), and Lemma 1(b) of [SF] for (S̃,T̂) gives a point y ∈ Q with |S̃∩[y−Cg,y+Cg]| ≥ κg/C; so these Q lie in ≤ C intervals of length Cg (C depends on κ, n(κ_2), so it is absolute). After the removal of the light components (price 2κg) both sets S°, T° are covered by the absolute number n+3 of unit intervals, and everything that follows in [SF] — Lemma 1 and (b)–(e) — is applied to the pair (S°,T°) with this n. [(H) holds for the pairs used there, because #S° ≤ #S̃ ≤ #S, #T° ≤ #T. The final bound is A(S°,T°)+2κg ≤ ½|S̃||T̃|−.001(d(S̃)+d(T̃)), with f, f′ and the budget of S̃, T̃, as in [D]. Order of the constants: ω, r (as in NEAR_PAIRS_FINAL_A.md, 1(c): r depends on ω only; this is the r of Section 1); A_*; n(¼), g(¼), C of Corollary 5; κ, κ_2, n(κ_2), g(κ_2); the constants of [SF]; η_0. We also take η_0 ≤ η_0(2) of [SD], Proposition A, and 2η_0 ≤ min{g(¼),g(κ_2)}; note g_* ≤ g ≤ 2η_0.] ∎

*Proof of Theorem 5.* q_0 := min{η_0/4,r/10}; η_0 does not depend on q_0, only d_0 does. Suppose 2A(S,T) > 1. D > 0, since A(S,T) = ½ for two intervals. Let D = d(T) ≥ d(S) (the other case is the same). Proposition A″ — or, if there are no far components, Proposition A of [SD] with X = 2 — gives, as in (3.1) of [SD],
 (3.1) 1 < (1+e_S)(1+e_T)−.0018(d(S^♯)+d(T^♯)), so d(S^♯)+d(T^♯) < ε_1 := 5200D³.
By (1.2) and Corollary 5 g ≤ Cε_1, c̄ ≤ Cε_1 (c̄ := 0, if there are no far components; then nothing has to be removed below).
Step 2 of [SD], Section 3 (it uses only d(S^♯) < ε_1), gives a window J_1 ⊃ J_S of S with |J_1∖S| ≤ e_S+2s, |S∖J_1| ≤ 100ε_1log(32/s), s = ε_1^{1/2}. Remove from S and from T all components that have a point at a distance > 10 from J_S, J_T. They correspond to far components; so their contents for the pair (S,T) are ≤ 1.1c̄ ≤ Cε_1, and they do not lie in J_1. The remaining sets have hulls ≤ 22, and Lemma B of [SD] with c = 4.4c̄ ≤ Cε_1 (the price of the removal: 2A(S_in,T_in) > 1−c, for S and T, factor 2), h = 22 and 2m ≤ 1−D for the subset of T gives D ≤ Cε_1^{1/2} ≤ CD^{3/2}, which is false for 0 < D ≤ d_0. ∎

## 4. Remarks
1. *Consequence for the finite case.* A minimal counterexample (S,T) with |S| = |T| = 1 has max{d(S),d(T)} > d_0. What remains is the medium regime; see FINITE_CASE.md.
2. *Constants.* Section 2 is explicit (A_* is the only constant from outside). d_0 depends on the constants of [SF] and SMALL_PARTS and is not computed.
3. *Section 2 without small defects.* Lemma 2 and Proposition 3 use the defects only through (2.2) and the fact that all components except K, K′ are short; the same idea works in other regimes (ONE_SMALL_DEFECT_FINAL_A.md). [This remark is not used.]
