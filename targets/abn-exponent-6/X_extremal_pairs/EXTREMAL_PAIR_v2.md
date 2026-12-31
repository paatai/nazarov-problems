Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/EXTREMAL_PAIR_FINAL_A.md` (md5 8a5dd8576724de611caf7e0ef5f887ec). The fix F6 of the hostile audit (the word "force") is carried out and marked [FIX NP-F6]. No statement is changed. Both checks: Propositions 1, 2, Corollary 3. **Hostile audit only: Proposition 4. The statements (P1), (P2), (P3) there are not proved.** The remarks after Proposition 4 were not checked. "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, near_intervals.md and constructor_A.md in `../../abn-exponent-4/E_two_intervals/`, CLOSING_GAPS_FINAL_A.md in `../../abn-exponent-4/S_supremum/`, weighted_reflection.md in `../../abn-exponent-4/R_reflection/`, POINT_REFLECTION_FINAL_A.md in `../../abn-exponent-4/P_point_reflection/`, NEAR_MIRRORS_FINAL_A.md and ANY_PARTNER_FINAL_D.md in `../../abn-exponent-5/G_far_unions/`, FEW_COMPONENTS_E.md in `../../abn-exponent-5/H_short_hulls/`. LOG_common, PAIR_METHOD_E.md, HEAVY_PIECES_FINAL_A.md, polarization.md and the programs code/... are not published. See `../AUDIT.md`.

# N131: what a minimal, extremal counterexample must look like (constructor A)

**Status.** 30 December 2026. Complete proofs, short, relative to NEAR_PAIRS_FINAL_A.md ("[NP]", Theorem 3), `../one_set_D/DECOUPLING_FINAL_D.md` ("[Dec]", Theorem 1) and, only for (0.1), the Main Theorem of constructor_A.md (two intervals against every set; computer-assisted). The statements (P1)–(P3) in Section 3 are NOT proved; proved is only that each of them would finish the finite case.

## 0. Setting
Notation of [NP]: A(S,T), "A_x(S,T) ≤ β uniformly", #S, u_S, m(S), d(S), T_ε = T+[−ε,ε], (H_N). Suppose that A(S,T) ≤ ½|S||T| is false for some pair of finite unions. Let N be minimal such that it fails for a pair with #S+#T = N. By Theorem 3 of [NP] 2A(S,T)/(|S||T|) has a maximum **Θ > 1** among the pairs with #S+#T = N, hence among all pairs with #S+#T ≤ N. **(S,T) is from now on such a maximal pair**; |S|, |T| are not normalized. As the inequality is true if one of the sets has at most two components (constructor_A.md),
 (0.1) #S ≥ 3, #T ≥ 3, N ≥ 6.
    10|
*A maximum point.* There is x_0 ∈ S such that for no neighbourhood U of x_0 and no B < A(S,T) the bound A_x(S,T) ≤ B holds uniformly on U∩S. [Otherwise finitely many such neighbourhoods cover S and give A(S,T) ≤ max B < A(S,T).] Let K_0 be the component of S that contains x_0. In the same way ξ_0 ∈ T, K′_0.

## 1. First variation
**Proposition 1.** (a) *For every finite union S′ with #S′ ≤ #S: A(S′,T) ≤ ½Θ|S′||T|.* (b) *If a piece of length h is cut off at one end point of S (h ≤ the length of the component), A decreases by at least ½Θh|T|. If S is extended at one end point by h (h ≤ the length of the adjacent gap), A increases by at most ½Θh|T|.* (c) *If components of S are translated without overlaps, A does not increase.* (d) *If R ≠ ∅, R ≠ S, is a union of components of S and A_x(S,T) ≤ β uniformly on R, then β ≥ ½(Θ|S|−|S∖R|)|T| > ½|R||T|.* The same with S and T exchanged.
*Proof.* (a) is the maximality ((H_N) if #S′ < #S). (b), (c) follow from (a) for the changed set S′ and A(S,T) = ½Θ|S||T|. (d) Removal and (H_N): A(S,T) ≤ β+½|S∖R||T|. ∎

[FIX NP-F6:] *In words:* let a(h) be the change of A(S,T), if an end point of S is moved outwards by h (inwards for h < 0). Then a(h) ≤ ½Θ|T|h for all admissible h of both signs. So if a is differentiable at 0, then a′(0) = ½Θ|T| for every end point, next to a gap or at the end of the hull; and the maximum of A over the position of a component is attained at the given position, so no gap exerts a force.

## 2. No far components
For contents m on S_1 let 𝓜[m](x) = (2/π)∫_0^∞(m_x^+(y)+m_x^−(y))y^{−2}dy, m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y} ([Dec], Section 1).
    20|**Proposition 2.** *Let S = S_0∪S_1 be a decomposition into non-empty unions of components, x_0 ∈ S_0, and let m be a step function on S_1 with A_y(S,T) ≤ m(y) uniformly on every component of S_1. Then*
 (2.1) 𝓜[m](x_0) ≥ (Θ|S|/|S_0|−1)·|T|/#T > |S_1||T|/(|S_0|#T).
*Proof.* Let 2ε > 𝓜[m](x_0). 𝓜[m] < 2ε in a compact neighbourhood Q of x_0 in S_0 (m = 0 near x_0). Theorem 1 of [Dec]: A_x(S,T) ≤ A(S_0,T_ε) uniformly on Q. By the choice of x_0 A(S,T) ≤ A(S_0,T_ε), and by (H_N) (#S_0 < #S, #T_ε ≤ #T) this is ≤ ½|S_0||T_ε| ≤ ½|S_0|(|T|+2ε#T). So 2ε#T ≥ Θ|S||T|/|S_0|−|T|. Let 2ε ↓ 𝓜[m](x_0). ∎

**Corollary 3.** (a) *Let D be the distance of x_0 from S_1 and c the maximum of m. Then D ≤ (4/π)c·#T|S_0|/(|S_1||T|), and D ≤ (2/π)c·#T|S_0|/(|S_1||T|) if S_1 lies on one side of x_0. If c = ½ζ|S_1||T|, this is D ≤ (2ζ/π)#T|S_0|, resp. D ≤ (ζ/π)#T|S_0|.* So a group of components with a content of the usual size (ζ ≤ 2) and at a distance ≥ 1.3·#T·|S_0| from the maximum point does not occur.
(b) *The component K_0 is not isolated: the distance of x_0 from the other components is ≤ (2Θ/π)#T·|S||K_0|/|S∖K_0|.*
(c) *Every gap of S has length ≤ C·#T·|S|²/μ, where μ is the smaller one of the two measures of S on the two sides of the gap. So the hulls of S and T are bounded in terms of N, |S|, |T| and of the smallest components.*
*Proof.* (a) 𝓜[m](x_0) ≤ (4/π)c/D, resp. (2/π)c/D. (b) S_0 = K_0, c = A(S,T) = ½Θ|S||T| in (a). (c) S_0 = the side of the gap that contains x_0, c = A(S,T), Θ ≤ C by Nazarov's inequality. ∎

    30|*Use in tests.* In all one-set and pair tests one may therefore restrict to pairs whose far groups satisfy (2.1). For instance a small far component with ζ ≤ 1.2 at the distance p from K_0, |K_0| ≈ |S| = 1, x_0 near the centre, is excluded if p+½ ≥ .39·#T.

## 3. Statements that would finish the finite case
**Proposition 4.** *Each of the following statements implies A(S,T) ≤ ½|S||T| for all finite unions.*
(P1) *For every pair with A(S,T) > ½|S||T|, #S, #T ≥ 3, there are an end point of S or of T (say of S) and a number h > 0, not larger than the length of the component, such that cutting off a piece of length h there decreases A by at most ½h|T| (for an end point of T: by at most ½h|S|).*
(P2) *For every such pair there is a maximum point x_0 (as in Section 0) such that for the end point b of hull S that is farther from x_0 liminf_{h→0}[A(S,T)−A(S∖(b−h,b],T)]/h ≤ A(S,T)/(2|x_0−b|)* (written for a right end point b).
(P3) *For fixed T and fixed lengths of the components of S the function g ↦ A(S,T) of one gap g ∈ (0,∞) of S is quasi-convex: its value at g is ≤ the maximum of its values at any two points on both sides of g.*
*Proof.* (P1) contradicts Proposition 1(b), because ½Θh|T| > ½h|T|. (P2): for the maximal pair the quotient is ≥ ½Θ|T| = A(S,T)/|S| by Proposition 1(b); so 2|x_0−b| ≤ |S|. But 2|x_0−b| ≥ |hull S| > |S|. (P3): induction on N. For g → 0 limsup A ≤ A(S^{(0)},T) ≤ ½|S||T| by outer continuity (Lemma 4 of [NP]) and (H_N), S^{(0)} = the set with this gap closed; for g → ∞ limsup A ≤ ½max(|S′|,|S″|)|T| for the two parts, by [Dec] as in part (i) of the proof of Theorem 3 of [NP]. So A ≤ ½|S||T| for every g. ∎

*Remarks.* (1) If T is an interval, A(S,T) = |T|m(S) is completely monotone in the gaps (`../one_set_E/FEW_COMPONENTS_E.md`), so (P3) holds; (P2) holds as well (polarization.md, Section 2, (Q)). (2) (P3) is weaker than monotonicity in the gaps, which is not true without exception (polarization.md, Section 1). (3) [numerical] (P1) with b as in (P2) was tested by line C ("peeling"): 7050 random pairs and 150 searches, loss/(½h|T|) ≤ .92. [numerical, code/convex.py] For S = (1|g|.4), T = (1|.3|.4) and |S||T|t = 27 the height decreases from .558 (g = .02) to .497 (g = 1.6), convex up to fluctuations of size .003; ½|S||T| = .98.
