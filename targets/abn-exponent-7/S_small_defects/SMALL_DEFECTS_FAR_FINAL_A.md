Curated by Paata Ivanisvili

# N131: pairs of small defect with far parts at arbitrary distances (fourth round, constructor A; supplement to SMALL_DEFECTS_FINAL_A.md)

**Status.** 30 December 2026, version 2 (two missing lines and wording after an internal reading, reading_SMALL_DEFECTS_FAR.md: correct). Complete proof, no computer, relative to SMALL_DEFECTS_FINAL_A.md ("[SD]"), `../one_set_D/SMALL_PARTS_FINAL_D.md` ("[D]"), `../one_set_D/DECOUPLING_FINAL_D.md` ("[Dec]", Theorem 1), NEAR_PAIRS_FINAL_A.md ("[NP]"). It contains Theorem 1 of [SD] and Theorem 2 of [NP] as special cases. The constants are not computed.

*What is new.* No bound for the hulls and no bound for the numbers of components: only the number n of intervals of length 1 that are needed to cover S and T enters. These intervals may lie anywhere.

**Theorem 4.** *For every n there is d_0(n) > 0 such that: let S, T be finite unions, |S| = |T| = 1, let S be contained in the union of n intervals of length 1, and T also (any positions). If d(S), d(T) ≤ d_0(n) and (H_{#S+#T}) holds, then A(S,T) ≤ ½.*

So in the small-defect regime the only open case is: the far parts of S or T are spread over more than n unit intervals, for every fixed n (Section 3).

A_* denotes an absolute bound: A_y(S,T) ≤ A_* uniformly on S, if |S||T| ≤ 2 (Nazarov's inequality, [NP], Section 0). (H) = (H_{#S+#T}). T_ε = T+[−ε,ε]; **if T is covered by n unit intervals, then |T_ε| ≤ n(1+2ε), and #T_ε ≤ #T.** This replaces |T_ε| ≤ |T|+2ε#T.

## 1. Contents from the local mass
**Lemma 1.** *Let |S|, |T| ≤ 1.2, let K be a component of S, |K| = 1, T covered by n unit intervals, (H). Let 0 < r ≤ 1/12, f := |{x ∈ S : dist(x,K) > r/2}|. dist = distance from K. C_n depends only on n and r.*
(a) *A_y(S,T) ≤ C_nf uniformly for y ∈ S, dist(y) ≥ 3r/4.*
(b) *If C_nf ≤ ρ ≤ r/8, then A_y(S,T) ≤ C_n′|S∩[y−ρ,y+ρ]| uniformly for y ∈ S, dist(y) ≥ r.*
*Proof.* Let Q be an interval of length ρ/8 that meets the set of these y (for (a): ρ := r/8), S_0 := S∩(Q+[−ρ/2,ρ/2]), S_1 := the closure of S∖S_0; S_1 has distance ≥ ρ/2 from Q. Heights m on S_1: in (a) m = A_*. In (b) m = C_nf ≤ ρ on {dist ≥ 3r/4}, by (a), and m = A_* on {dist < 3r/4}, which has distance ≥ r/8 from Q. So sup_Q𝓜[m] ≤ (4/π)·2A_*/ρ in (a), and ≤ (4/π)(2C_nf/ρ+8A_*/r) ≤ (4/π)(2+8A_*/r) in (b). In both cases this is < 2ε with a number ε that depends only on r. By Theorem 1 of [Dec] A_y(S,T) ≤ A_y(S_0,T_ε), y ∈ Q∩S. K does not meet S_0, so #S_0 < #S, and (H) gives A(S_0,T_ε) ≤ ½|S_0||T_ε| ≤ ½n(1+2ε)|S_0|. In (a) S_0 ⊂ {dist > r/2}, |S_0| ≤ f. Finitely many Q are enough. ∎
The same holds with S and T exchanged, and for S+[−h,h], T+[−h,h] with constants that tend to these for h → 0 (take C_n slightly larger).

**Corollary 2 (heavy points).** *Let S and T satisfy the hypotheses of Lemma 1 (both roles), f′ := |{ξ ∈ T : dist(ξ,K′) > r/2}|, g := f+f′, ρ := C_ng ≤ r/8. For κ > 0 the components D ⊂ {dist ≥ r} of S on which A_y(S,T) ≤ κg does NOT hold uniformly are contained in at most C_n″/κ intervals of length 6ρ.*
*Proof.* Such a component D has length ≤ f ≤ ρ (C_n ≥ 1) and, by (b), contains a point y with |S∩[y−ρ,y+ρ]| ≥ κg/(2C_n′). Choose a maximal family of such points with disjoint intervals [y_i−ρ,y_i+ρ]; they lie in {dist > r/2}, so there are at most 2C_n′f/(κg) of them. Every other D lies within 2ρ+ρ of one of the y_i. ∎

## 2. Proof of Theorem 4
**Proposition A′.** *Proposition A of [SD] holds with the hypothesis "S and T are each covered by n intervals of length 1" in the place of S ⊂ K+[−X,X], T ⊂ K′+[−X,X], with η_0 = η_0(n).*
*Proof.* The proof of [D] with the changes of [SD], Section 1, and the following ones (g = f+f′; C_n, C_{n,κ} instead of HC_r):
(a) *Light components.* S^b := the union of the components D ⊂ {dist ≥ r} of S with A_y(S,T) ≤ κg uniformly on D; T^b in the same way. By removal for a fixed partner, first S^b, then T^b (contents do not increase when S becomes smaller), A(S,T) ≤ A(S∖S^b,T∖T^b)+2κg. This replaces (2.1) of [D] (price Hκg); the hulls do not enter.
(b) *Heavy components.* By Corollary 2 the components of S° = S∖S^b in {dist ≥ r} lie in at most n_κ = C_{n,κ} intervals of length 6C_ng (C_n is a generic constant; in 4.2 of [D] the letter n has another meaning). This replaces Lemma 2 of [D]; f and f′ are replaced by g in "Lf", "A_0f". So the clusters have hulls ≤ Lg and mutual distances ≥ A_0g.
(c) *Heights.* (2.3) of [D] is Lemma 1(a): Y_S = C_nf, Y_T = C_nf′, Y = Y_S+Y_T. (With A_0 > (8/π)C_n/ω′ in the second cut.)
(d) *Unbounded distances p_k:* [NP], 1(c), 1(d). The set E there has measure ≤ 1+4r+2ρ_1+ω′+n_κ(C_ng+2ω′), #E ≤ #T°.
(e) *Err* ≤ [Cω^{1/2}+C_{n,κ}(Lg+2ω′)^{1/2}+C_nη^{1/2}]g. The order of the choices is ω, r, κ, n_κ, ω′, A_0, L, η_0, as in [D].
Everything else is unchanged; for the pairs (E,F_k+[−ϑ,ϑ]) (H) is used as in [D]. ∎

*Proof of Theorem 4.* As in Section 3 of [SD]: q_0 := η_0(2n+2)/4, D := max{d(S),d(T)} = d(T) > 0, 2A(S,T) > 1. S^♯/|J_S|, T^♯/|J_T| are covered by 2n+2 unit intervals. Step 1 gives d(S^♯)+d(T^♯) < ε_1 ≤ CG(D) with Proposition A′. Step 2 did not use the hulls: there are windows J_1 of S and J_1′ of T with |J_1∖S| ≤ e+2s, |S∖J_1|, |T∖J_1′| ≤ μ_1 = 100ε_1log(32/s), s = ε_1^{1/2}, and J_1 ⊃ J_S, J_1′ ⊃ J_T.
*Step 3.* Let S_far be the union of the components of S that have a point at a distance > 10 from J_S, T_far in the same way; they do not lie in J_1, J_1′ (gap distance > 9 > s), so |S_far|, |T_far| ≤ μ_1. By the proof of Lemma 1(a) (ρ = 1; now the obstacle with height A_* has distance ≥ ½ from Q, and no component K is needed: S_0 = S∩(Q+[−½,½]) lies at distance > 9 from J_S, so its components have gap distance > 8 > s from x_1 and |S_0| ≤ |S∖J_1| ≤ μ_1) the contents of S_far and of T_far are ≤ C_nμ_1. By removal 2A(S∖S_far,T∖T_far) > 1−c, c := C_nμ_1; both sets have hulls ≤ 22. Lemma B of [SD] (h = 22) for the window J_1 of S∖S_far gives (1−c)/(1−D) ≤ 1+e+2s+(12h²μ_1)^{2/3}; so D ≤ C_nε_1^{1/2} ≤ C_n′e^{−.14q_0/D}, which is false for 0 < D ≤ d_0(n). ∎

## 3. What remains in the small-defect regime
**(FM′)** *Missing:* an absolute number n and d_0 > 0 such that in a minimal pair with defects ≤ d_0 the sets S, T are covered by n unit intervals, up to parts whose contents (for the pair (S^♯,T^♯)) (or whose first moments, [SD], Theorem 2) are small compared with d(S^♯)+d(T^♯).
In such a counterexample the number of unit intervals that contain far components with contents > κg would have to be larger than any fixed number. By the argument of Corollary 2 with [Dec] this forces a chain of such sets: if T has more than C/(κε) heavy pieces at mutual distances > ε ≥ Cg^{1/2}, most of them have a mass ≤ g^{3/2}/κ and still a content > κg; this is possible only if S has at least cκ²/g pieces with contents > κg/2, and so on with S and T exchanged, the numbers growing by a factor ~ g^{−1/2} at every step until the thresholds reach g^{3/2}. So S or T would have at least exp(c·log²(1/g)) separated pieces of extremely small mass and far larger content. [This last paragraph is a sketch and is not used.]
