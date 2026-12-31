Curated by Paata Ivanisvili

# N131, ONE_SMALL_DEFECT_FINAL_A.md and SMALL_DEFECTS_ABSOLUTE_FINAL_A.md: hostile audit

Targets: `n131_smalldefect_audit_version/ONE_SMALL_DEFECT_FINAL_A.md` (md5 1b1524a741928dd07d983257992722ef), `SMALL_DEFECTS_ABSOLUTE_FINAL_A.md` (md5 c94cb6fcca44e1d0db3282a21725cd6b). No blind report and no other audit of these texts was opened.

Started: 23:58 PT, Wednesday 30 December 2026.

STATUS: FINAL, 00:12 PT, Thursday 31 December 2026. **All four main statements are correct. No fatal point, no gap, no fix that changes a proof; four cosmetic remarks. Theorems 7 and 8 are unconditional; Theorem 5 and Corollary 9 use the induction hypothesis (H) and the quoted texts.**

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem 7** (a), (b), with Lemma 6 | VALID (unconditional) |
| **Theorem 8** | VALID for all finite unions, without (H) (cosmetic C1) |
| **Theorem 5** | VALID, relative to the quoted texts and (H) |
| Lemma 2, Proposition 3, Corollaries 4, 5, (1.1), (1.2) | VALID |
| Proposition A″ | VALID (cosmetic C2: it is a statement about the pair of the proof by contradiction) |
| **Corollary 9** | VALID (given Theorem 5) |
| Lemma 18 of near_intervals.md and its use | VALID |
| quoted and read again: [Dec] Theorem 1, Lemma 1 of FAR_CONTENTS, Lemma B and Proposition A of [SD], Lemma 1, Corollary 2 and Proposition A′ of [SF], theorem of [D], J⁺⁺ | no error found |

**Answers to the attack list**

| Point | Result |
|---|---|
| (a) removal, decoupling, uniformity | the pair is fixed, only exponents enter; constants C_ε may depend on the pair. Each w is used in one inequality between exponents; only finitely many w occur. Uniformity in y: compact Q_j, finitely many components |
| (b) selection, multiplicity α, inequality (2) | correct; components of S near J are never removed and are counted in \|J+[−3s,3s]\| ≤ 8B |
| (c) Lemma 2, Proposition 3, (1.1), constants | masses disjoint inside each set; (1.1) from minimality; order ω, r, A_*, g(¼), κ, κ_2, n(κ_2), g(κ_2), constants of [SF], η_0, q_0, d_0: no circle, nothing depends on #S, #T or hulls |
| (d) Lemma 18, q = min{q_R,½} | correct, hypotheses satisfied; the result q < ½ gives q_R = q |
| (e) numerical test | done (Section 5): no contradiction |

## 2. ONE_SMALL_DEFECT_FINAL_A.md

| Step | What I checked | Result |
|---|---|---|
| uniformity, constants C_ε | the pair (S,T) is fixed and t → ∞; "A_y ≤ β uniformly on Q" means \|F(y)\|² ≤ C_εe^{2πt(β+ε)} for all y ∈ Q; finitely many components, so C_ε is uniform on unions of components. C_ε may depend on the pair, on #S, #T, w: only the exponents enter all later inequalities | harmless |
| removal at every level w | F = F_b+F_g, F_b = part with frequencies in tT_b, \|F_b\| ≤ e^{πt(w+ε)}; so \|F(y)\| ≤ e^{πt(w+A_y(S,T∖T_b)+2ε)}. The result is an inequality between exponents, for one w at a time. In Lemma 6 only the finitely many values w = c_{2^{i+1}P} occur | legitimate |
| Lemma 6 | c_k ≥ β_i, N(β_{i+1}) < 2^{i+1}P, P+2^{i+1}P ≤ 2^{i+2}P; average over 2^{i−1}P indices: factor 8; blocks disjoint, β_i = 0 for large i | correct |
| [Dec], Theorem 1, and Lemma 1 of FAR_CONTENTS | one obstacle: v = Re(−iγ∫_0^z(ζ/(ζ−d))^{1/2}dζ) is subharmonic, 0 on (−∞,0], −γπd/2 on [d,∞), ≤ γ\|Im z\|: height α at distance d costs the band γ = (2/π)α/d; sum over the records of m^±; ∂̄ theorem gives ψ_t with frequencies in [−tε,tε]. F·ψ_t(x_0−·) has frequencies in tT_ε and is ≤ e^{o(t)} off S_0. S_1 need not consist of whole components | correct (both proofs read and recomputed) |
| **selection, S** | outer components have distance ≥ s from J; the (Q_j)_{s/2} are disjoint and do not meet J: Σm_j ≤ μ | correct |
| **selection, T** | all components of T, distance 2ρ′ = 2C_0/s: Σm′_l ≤ 1 | correct |
| (1) | 𝓜 ≤ (4/π)C_0/ρ = 2.55C_0/s < 2ε = 4C_0/s; \|T̂_ε\| ≤ N_T(w)(3+8C_0/s) ≤ 11C_0N_T(w)/s | correct; also if T̂ = ∅ |
| **(2), components of S near J** | components of S that are not outer are never removed: they are in J or at a distance < s from J with length ≤ μ ≤ s; with the s-neighbourhood ≤ \|J+[−3s,3s]\| ≤ 8B. Outer ones with content > w: 7sN_S(w) | correct |
| **multiplicity α** | copies of Q_j are counted α times in N(w) and in ΣM_k; (1): N_T(w) ≤ N(w); (2): B+sN_S(w) ≤ (s/α)(P+αN_S(w)). ΣM_k ≤ 11C_0²αμ/s+8C_0s/α | hypothesis of Lemma 6 holds: correct |
| numbers | 64C_0s/α ≤ η/4; min{η,s}·max{s/η,1} = s; 88·257·10^{−5} = .226; 33·257·10^{−5} = .085 | correct, C_0³ is what is needed |
| (a), (b) | every outer content ≤ a_1; 2P−1 ≤ 3αB/s; length 1+2(2ρ′+1) = 3+4C_0/s | Theorem 7: VALID |
| consequence | first S (price η), then T for the partner S_1 (contents do not increase; price η/2) | correct |
| **Lemma 18** | reduction to one gap G with outer mass q′ ≥ q (convexity in the gaps: the best position may be further inside, therefore q′ ≥ q); x_0 ∈ [.274,.739]; P(gap) ≥ log(1/\|w\|)/log(2/s): own proof with the arcsine measure on the slit, U(w) = log[(1+(1−w²s²)^{1/2})/(\|w\|+(w²−s²)^{1/2})] ≥ log(1/\|w\|) because w⁴ ≤ 1, U ≤ log(2/s) on the slit; s ≥ G/(16q′); .58q′/log−G ≥ .29q′/log since q′/G ≥ 40 | correct |
| **use with q = min{q_R,½}, G = min{σ,q/40}** | hypotheses 0 < q ≤ ½, G ≤ q/40, "gap distance ≥ G has measure ≥ q" hold; q ≤ 24.7d(S) or ≤ 3.45d(S)log(16/σ); so q < ½, hence q_R = q | correct |
| Theorem 8 | log(160/δ)/log(2/δ) ≤ 7.33 for δ ≤ 1; μ ≤ 118c_2δ³ ≤ c_1(δ/10)³; J an interval ≤ 1.2, B = 1; J⁺ ≤ 1+2σ+2s+2μ; 2A ≤ 2η+(1+.6δ)(1−δ) ≤ 1−.2δ | VALID, for all finite unions, without (H) |
| Theorem 8, "d(S) ≤ c_2" | for δ near 1 only d(S) ≤ 1.45c_2 | cosmetic |
| Corollary 9 | x³/log(2/x) increases on (0,1); d_* ≤ d_0; if d(T) > d_0 Theorem 8, otherwise Theorem 5 | VALID, given Theorem 5 |

## 3. SMALL_DEFECTS_ABSOLUTE_FINAL_A.md, Sections 1 and 2

| Step | What I checked | Result |
|---|---|---|
| filled window J_S, (1.0) | Lemma 18 with q = q_0, G = 2G(d): G(d) ≤ ½G(d), impossible; so \|S∖J_S\| < 2q_0, e_S ≤ 4G(d) ≤ D³ for D ≤ d_0(q_0); d = 0 only for intervals | correct |
| **(1.1)** | R = the components of S that become far: A(S∖R,T) ≤ ½(1−\|R\|) by (H) (#(S∖R) < #S); ½ < β+½(1−\|R\|); contents grow from (S,T) to (S^♯,T^♯); scaling factors .98 to 1.03: g_* ≤ 4.4c̄ | correct (13 is generous). It uses 2A(S,T) > 1: only for the pair of the proof by contradiction, as stated |
| (1.2) | the maximum of u_{S^♯} lies in K: outside of K u ≤ (.02)^{1/2} < ½ by closing the gaps; mass on one side ≤ .21r, so its gap distance is ≥ r/2−.21r > r/4; Lemma 18 with G = q/40 | g ≤ C(d(S^♯)+d(T^♯)): correct |
| (2.1), (2.2) | c̄/ρ ≤ ρ/1024, 2A_*/Δ ≤ ρ/2: 𝓜 ≤ .64ρ < 2ρ; g_* > ρ/4 would give g_* > 4.9 | correct |
| (2.3) disjoint masses | (Q_j)_ρ ⊂ {dist ≥ Δ−ρ}, there only far components; disjoint for the selected components of ONE set; two sets: sum ≤ measure of the far parts of S̃ plus that of T̃ | Σm_j ≤ g_*: correct |
| (2.4) | a component is not selected only because of an earlier one, so with a content at least as large, at a distance < 2ρ | correct |
| **Lemma 2** | heights on S_1 for the partner T̂ ⊂ T̃: ≤ c̄ at distance ≥ ρ, ≤ A_* at distance ≥ Δ/2; S_0 = S̃∩(interval) has at most one part of each far component and nothing of K: #S_0 ≤ #S̃−1, #T̂_ρ ≤ #T̃, so (H) applies and gives the factor ½m_j\|T̂_ρ\|; not outer: 1+2(Δ+1.1+ρ) ≤ 3Δ; outer: N(w)(6ρ+3g_*) ≤ 7ρN(w) | correct |
| **Proposition 3** | block (2^{i−1}P,2^iP], w = c_{2^{i+1}P}: 4ρm_j·2^{i+2}P, average: 32ρΣ_{block}m_j; the blocks are disjoint, the telescoping sum starts at c_{2P} | c_{2P} ≤ 32ρg_*: correct; no number of components occurs |
| Corollary 4 | 32/416 = 1/13 with (1.1); 1024·13312 = 1.37·10⁷ < 10⁸; P ≤ C/κ², Δ ≤ C/κ, ρ ≤ 32A_*^{1/2}+1 | n(κ) ≤ C/κ², absolute: correct |
| Corollary 5 | κ = ¼; T̂ covered by C unit intervals; S_0 near Q does not meet K; \|S_0\| ≤ f; c̄ ≤ ¼c̄+Cf | correct |

## 4. Proposition A″ and the end of the proof of Theorem 5

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 of [SF] | (a) heights A_* at distance ≥ ρ/2, ρ = r/8; (b) heights C_nf ≤ ρ at distance ≥ ρ/2, A_* at distance ≥ r/8: 𝓜 ≤ (4/π)(2+8A_*/r); ε depends on r only; \|T_ε\| ≤ n(1+2ε) | correct |
| **heavy far components in A″** | a(Q) > κg ≥ κ′c̄ (Corollary 5). Remove from T̃ the far components with a ≤ κg/2; the rest has a > κ_2c̄ and lies in n(κ_2)+3 unit intervals (Corollary 4). Then Lemma 1(b): some y ∈ Q has \|S̃∩[y−Cg,y+Cg]\| ≥ κg/C; disjoint such intervals: ≤ C | correct |
| price of the light components | first S^b, then T^b with the smaller partner: 2κg; no hull occurs | correct |
| the rest of the proof ([D] with the changes of [SD], [SF], [NP]) | read again: Proposition 4 of [D] (first cut with band p_k−2r, second cut with A_0g > (8/π)Y_S/ω′, set E, (H) for (E,F_k+[−ϑ,ϑ])); (Q4) = J⁺⁺ (list of mirrors and (1.3) recomputed); (4.2), budget, (4.3), (4.4); weights .995/.005; d(S) ≤ f+d(S_0); unbounded p_k: p−(4/π)I(1+2ρ(p)+ω/2) has a positive minimum on [¼,∞) | every error term is (small)·g with g = f+f′, the gain is ≥ .0075g and .0025(d(S_0)+d(T_0)): correct |
| **order of the constants** | ω → r(ω) → A_* → n(¼), g(¼), C(Cor. 5) → κ → κ_2 = κ/(2C) → n(κ_2), g(κ_2) → C_n, n_κ, ω′, A_0, L of [SF] with n = n(κ_2)+3 → η_0 → q_0 = min{η_0/4,r/10} → d_0 | no circle: no constant before η_0 uses q_0; g_* ≤ g ≤ 2η_0. Nothing depends on #S, #T, hulls |
| (3.1) | 2A(S,T) ≤ \|J_S\|\|J_T\|·2A(S̃,T̃); (e_S+e_T+e_Se_T)/.0018 ≤ 1200D³ | ε_1 = 5200D³: correct |
| Step 2 of [SD] | Lemma 18 for S^♯/\|S^♯\| with s = ε_1^{1/2}; J_1 ⊃ J_S, because \|S∖J_1\| < ½ | correct |
| removal of what is farther than 10 | these are far components, contents ≤ 1.1c̄ ≤ Cε_1 for (S,T); gap distance ≥ 10−2q_0 > s, so not in J_1; hulls ≤ 21.1 | correct |
| Lemma B of [SD] | (S1), (S3), Lemma 4 of [H] (checked in my earlier audit); V_2(x;c′) ≤ x(1+c′^{−1/2}); (1−c)/(1−D) ≥ 1+D−2c | D ≤ C(ε_1+D³+ε_1^{1/2}+(ε_1log(1/ε_1))^{2/3}) ≤ C′D^{3/2}: false for small D > 0. Correct |
| D > 0, no far components | two intervals: A = ½; without far components Proposition A with X = 2 | correct |

## 5. Own tests (they support the texts, they are not proofs)

`check_smalldefect.py`: (i) Lemma 5 of [D] on a fine grid: a(p) ≤ .698 for p ≤ 3/2 (claim .84), a(p)+b(p) ≤ 1.930 for p ≥ 3/2 (claim 1.985). (ii) Lemma 18 on 21 103 random sets with small pieces: d·log(32q/G)/q ≥ 4.2 (claim ≥ .29). (iii) Lemma 6 on 30 000 sequences with the smallest admissible M_k: c_{2P} ≤ .29·8ΣM_k. [My first version of (iii) used sequences that violate the hypothesis of the lemma and showed false "violations"; the test was corrected.]

`check_theorem8.py`: T = two intervals (d(T) = .05 to .42), S = interval plus 1 to 3 small pieces of total mass .003 or .03, positions optimized for a large E(S,tT) at t = 6, exact eigenvalues. The growth rate of E between t = 5 and t = 8, divided by that of two intervals, is .55 to .95, the same as for S = interval up to 3·10^{−4}, and far below 1−d(T)/5. The hypothesis of Theorem 8 itself (d(S) ≤ 10^{−11}C_0^{−3}d(T)³/log) cannot be reached in a computation; here d(S) is .001 to .01.

## 6. Issues

No fatal point, no gap, no wrong number. Only cosmetic remarks:

- C1 (proof of Theorem 8): "d(S) ≤ c_2 < 1/10" → "d(S) ≤ 1.5c_2 < 1/10, because x³/log(2/x) ≤ 1/log 2 on (0,1]".
- C2 (Proposition A″): (1.1) and with it Corollary 4 use 2A(S,T) > 1. Text for the statement: "*There is an absolute η_0 > 0 such that: let (S,T) be as in Section 1 (so 2A(S,T) > 1 and (H) hold), suppose that there are far components and |S̃∖K|, |T̃∖K′| ≤ η_0. Then …*"
- C3 (end of the proof of Theorem 5): write the price explicitly: "2A(S_in,T_in) > 1−c, c = 4.4c̄ ≤ Cε_1 (S and T, factor 2)".
- C4 (Section 3, order of the constants): add at the beginning "(ω, r as in NEAR_PAIRS_FINAL_A.md, 1(c): r depends on ω only)"; this is the r of Section 1.

## 7. Decisive points, own derivation

**7.1 Why the number of components cancels (Lemma 6, Proposition 3).** Let c_1 ≥ c_2 ≥ … be the contents of separated pieces and c_j ≤ w+M_j(P+N(w)). Compare c_j, n < j ≤ 2n, with w = c_{4n}: the number N(w) < 4n is at most 4 times the number of the indices j that are used. So the mean over j gives c_{2n}−c_{4n} ≤ 8Σ_{n<j≤2n}M_j, and the blocks n = P, 2P, 4P, … use disjoint pieces, hence disjoint masses. A chain of many very light pieces cannot keep a high content: every halving of the rank costs mass that is not used again. The number of the pieces and the ratio of their masses never enter. The only inputs are: decoupling with a price ε that does not depend on the pieces, and the count |T̂_ε| ≤ C(P+N(w)).

**7.2 The two different scales in Theorem 7.** S has tiny outer mass μ and is cut at the scale s; T is arbitrary (mass 1) and is cut at the scale C_0/s, so that the band ε = s is enough for the other direction. The products are 11C_0²m_j/s (small, because m_j ≤ μ) and 8C_0s·m′_l (NOT small, only O(s)). The multiplicity α ~ C_0s/η moves a factor α from the second product to the first one: αμ/s against s/α. Both are ≤ η as soon as μ ≤ cηs·min{η,s}. This is why one tight set is enough and T may be anything.

**7.3 (1.1).** In a minimal counterexample every union R of components has a content ≥ ½|R|: otherwise the pair (S∖R,T), which has fewer components, would give A(S,T) ≤ β+½(1−|R|) ≤ ½. So c̄ ≥ g_*/13. This is the only use of minimality apart from (H) for the small pieces, and it is what makes "32ρg_* ≤ κc̄" possible.

**7.4 End of Theorem 5.** The gain .0018(d(S^♯)+d(T^♯)) beats e_S+e_T ≤ 2D³; so both filled sets have defects ≤ ε_1 ~ D³. Let D = d(T) ≥ d(S). Then S is, up to a mass ~ ε_1log(1/ε_1), contained in a window J_1 of length ≤ 1+O(ε_1^{1/2}) = 1+O(D^{3/2}). For such a partner S the inequality 2A(S,T) > 1−Cε_1 forces 2m(T) ≥ 1−O(D^{3/2}) (Lemma B), that is D = d(T) ≤ CD^{3/2}. The step needs that the far parts have contents ≤ Cε_1 for BOTH sets; this is Corollary 5 with (1.2).

## 8. Closing remarks

**(1) Does it answer the question of the sheet?** No, a part of the finite case. *Unconditional:* Theorem 7, Theorem 8 (all finite unions). *In the induction on the number of components:* a minimal counterexample to A(S,T) ≤ ½|S||T| has d(S) > d_*|S| and d(T) > d_*|T| (Corollary 9), d_* absolute, not computed. *Open:* pairs in which both defects are > d_*. The statements concern the exponent for a fixed pair and t → ∞; they say nothing about uniformity in finite t.

**(2) Novelty and credit.** No new search of the literature. Known tools: Nazarov's inequality, Hörmander's ∂̄ theorem, one-interval bound, polarization/closing of gaps. The averaging over ranks (Lemma 6) is, as far as I know, new in this project; in the texts it is due to constructor A, the extension of Theorem 7 to finite unions J and part (b) to an internal reader.

**(3) What was not checked.** The reflection theorem with weights (weighted_reflection.md, limit_theorem.md; quoted through Theorem J⁺⁺, whose own proof I recomputed), Lemmas 4, 5 of BOUND_FINAL_D (audited by me earlier), Theorems 2, 3 of SMALL_DEFECTS_FINAL_A, HULLS_13_E.md and SHORT_CLUSTERS_FINAL_D.md (not used here). The reports of the internal readers were not opened.

*Own programs* in `EX/n131_smalldefect_audit_code/`: `check_smalldefect.py`, `check_theorem8.py`, `martin.py`; outputs `.txt`.
