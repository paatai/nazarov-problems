Curated by Paata Ivanisvili

# Hostile audit of ASSEMBLY_3_B.md, Part II (Theorem 9) with Appendices A, B, D and the passage to Theorem A; and of Part III (Theorem 10, Corollaries 11, 12) of ASSEMBLY_4_B.md

Started 2026-12-30 23:02 PST. Audited file: n131_assembly3_audit_version/ASSEMBLY_3_B.md, md5 0555638b007f62157f204bc66dfe97fd. Rules: briefs/CHECK_BRIEF.md, briefs/OWN_VM_RULES.md. Taken as given: Theorem A (Part I), (N), Lemmas 3–5 and Theorem 11 (read as an extra, Table 4). No other report on this target was opened. Disclosure: I audited an earlier closing argument of line B (Theorem U18) and proved a lemma for it; that text is not used here.

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| Lemma 6 (accounting), Lemma 7 (number of steps), Appendix A | VALID (G3: one line where it is used) |
| Corollary 8 (two-sided localization), Appendix A | VALID; use in 5.3: G4 (one line) |
| Lemma T11 (thin points), Appendix D | VALID (G8, reference) |
| (W): Lemma 5, Corollary 6, Appendix B | VALID |
| Lemma 10 (clusters of moderate hull) | VALID, given Lemmas 3–5 and Theorem 11 |
| **Lemma 11 (window estimate)** | **VALID WITH FIXES** (G1: the condition ε′+6c_* < 6η must be guaranteed) |
| 5.3 (removal procedure, number of steps, cost, (FS), (5.3)) | VALID WITH FIXES (G3, G4, G5: one line each) |
| **Lemma 12, Lemma 13, Consequence** | **VALID** |
| 5.5 (passage to Theorem A) | VALID |
| **Theorem 9: (FC) ⇒ exponent π for R ≤ T^{c_*}** | **VALID WITH FIXES (G1, G3–G5, G8)**, given Theorem A, Lemmas 3–5, Theorem 11; conditional on (FC) |
| Lemma 3 (Part I, extra reading) | VALID WITH FIXES (G2: a false sentence that is not needed) |
| **Part III: Theorem 10 (measurable sets that do not grow below exp(−T^{c_*/2}))** | **VALID WITH FIXES** (H1: where and when the cut components are enlarged, one clause); conditional on (FC) |
| Part III: (7.1) | VALID |
| **Part III: Corollary 11 (N intervals, also N = N(T))** | **VALID**, given Theorem 10 |
| Part III: Corollary 12 and its uniform version | VALID, given Theorem 10 |

No gap in Parts II and III. No hidden dependence on R or N.

## Answers to the six points of attack (first pass, saved early)

1. *Window estimate.* One removal, one function: f is extremal for the CURRENT pair, δ is its leak, and for every part 𝒦′ of the family f·1_{S∖∪𝒦′} is a test function for the new pair. So the cost of ANY part is ≤ max D_K+C log T, with the same δ for all K. After a removal nothing is carried over: the next step starts with the extremal function of the new pair, and (2.1) is tested again before it. Correct.
2. *Additive terms.* n ≤ CR²T^{ε_4}, so nT^{6η} ≤ CT^{2c_*+ε_4+6η} ≤ T^{.07}. Harmless.
3. *Interleaving.* A(h), N_S(l), N_Σ(g) never increase under ANY removal; so the numbers of steps of each kind are bounded independently of the order. Removed measures add up to ≤ 1 (≤ T) for all kinds together. (2.1) and (FS) are symmetric in S and Σ.
4. *Short components.* A_current(l) ≤ A_original(l) ≤ 2 for l ≤ e^{−R}, whatever has been cut; so S is never cut below the mesh ½e^{−R} (exact text: G5). Lengths are used from below nowhere (Theorem 11: only β/h, h/β with β ≥ h, H/h, numbers).
5. *The end.* Correct for both sets relative to |S′|, |Σ′|, because |S′| ≥ w, |Σ′| ≥ wT, 2θ_4 < c ≤ 1/10 < 2/5.
6. *Uniformity.* c_* = min(η,ε_4)/100 is absolute; ε enters only through w, M_0 = (C/ε)(log T)² and T ≥ C(ε); R only through R ≤ T^{c_*}. One condition on the constants is used but not stated: **G1**.

## Table 1: Appendices A, B, D

| step | what I checked (derived again) | result |
|---|---|---|
| Lemma 6, choice of 𝒦_i | one level loses < N/C_3 cells; (I+1)/C_3 ≤ c_1/4+c_1/8; so #𝒦_i ≥ (c_1/2)N up to i = I+1 | right |
| Lemma 6, (a) | cost ≤ 2C_3ρT·(removed measure)+D_1; removed measures of all steps for one set are disjoint | right, sum ≤ 2C_3ρT per set |
| Lemma 6, (b) | 2^{−I} ≤ 2(n+2)^{−2} | right; n is an A PRIORI bound for the number of steps (G3) |
| Lemma 7 | K_i+[0,h] are disjoint from the rest, measure ≥ h | right |
| Cor. 8, (4.4) | T11 at one scale: abs(S∩(c_w−l,c_w+l)) ≤ θ; sum over w bounds every part of the thin set at once | right |
| Cor. 8, Claim | chain of windows with strictly falling level, ≤ i+1 links of length ≤ 2; ≤ 1/θ_0 windows with s > θ_0; ≤ 2r_j/θ_j fresh windows of level j; (4I+9)/(40(I+2)) ≤ .1125 | right |
| Cor. 8, cost | (C/M)N·5θ_iT ≤ (CC_3/M)T·r_i, r_i = removed measure; last case 200(I+2)2^{−I}, 2^{−I} ≤ 2(n+2)^{−4} | right |
| Cor. 8 for Σ | S+[−C_5l,C_5l] has measure ≤ Cl·N_S(l) ≤ CN_Σ/M | right |
| T11 | k = ⌈C_0T⌉+2; φ_w² ≥ c on w; tail (2e)^{−2k} | right |
| (W), Lemma 5 of Appendix B | three sums over c; Σ_c leak_c ≤ C′δ, Σ_c‖f_c‖² ≥ c_0, so one c is good; Cor. 6: twice, T′ ≤ 2C_0T+C | right |

## Table 2: Lemmas 10 and 11

| step | what I checked (derived again) | result |
|---|---|---|
| Lemma 10, process | K shorter than κs_j/4 for j ≥ j_K, so never a member of length ≥ s_j; the gap of K is filled only if it is ≤ t_ms_j < κs_j, which is excluded at good levels | right |
| Lemma 10, count | for fixed (j_K,σ) all K see the same families; K_h ⊂ G; factor ≤ J for the values of j_K | right, given Lemma 4 |
| Lemma 10, distances | t_k = 2^{−k} for k < j_K; 1/t_min ≤ Cn^{2η+η} ≤ Cn^{4η} | right |
| Lemma 10, clean levels | lost: (4K_1+8)ηJ+j_K+k_0 ≤ (4K_1+10)ηJ+C; (4K_1+10)2^{−K_1−7} ≤ 1/4 | right, given Lemma 5 |
| Lemma 10, all K | t_k = 2^{−k}: 1/t_min ≤ Cn, 1+β/h ≤ Cn | right |
| Lemma 11, leaks | off Σ^♯ only φ_w·(f^1_{ℝ∖Σ})^∨ and the tail abs(x−c_w) ≥ D count; Σ_w leak_w ≤ CT^{1/2}(δ+e^{−2C_0T}) ≤ C′T^{1/2}δ by (N) | right |
| Lemma 11, clusters of 𝒮_V | w and K lie well inside 3V (hull ≤ hT^{ηε′} ≤ D/4), so K is an h-cluster of 𝒮_V for every V that is used | right |
| Lemma 11, exceptional K | more than ηJ bad levels: geometry of (𝒮_V,h) only, not of w or j_w; every point lies in ≤ 3 of the 3V | right |
| Lemma 11, fattening | a ≤ T/D, abs(Σ+[−CT/D,CT/D]) ≤ C(T/D)N_Σ(T/D) ≤ CM_0T·N_S(D), l = D in (2.1) | right for n_V ≥ T^{ε′}; for n_V < T^{ε′} **G1** |
| Lemma 11, sum over K | ≤ T clusters meet one w; Σ_KΣ_w ≤ CTe^{max D}Σ_w leak_w | right |
| Lemma 11 for Σ | g_0 = f^1_Σ/‖·‖ has the leak δ for (Σ,S): (λ−λ²)/λ = 1−λ, λ = 1−δ | right |

## Table 3: 5.3, 5.4, 5.5

| step | what I checked (derived again) | result |
|---|---|---|
| Rule (2), family | half of the h-clusters have hull ≤ 2A(h)/n_S(h) ≤ 2hT^{ε_4} ≤ hT^{ηε′}; exceptional ≤ CT^{−ηε′/2}N_S(h) ≤ n_S(h)/4, because ε_4 = ηε′/8 | right |
| Rule (2), form of the cost | D_K ≤ ρ_S·φ_*N_S(h)·T·abs(S∩K)+T^{6η}, φ_*N_S(h) ≤ n_S(h) | this is (4.1) of Lemma 6; for Σ the same with abs(Σ∩J) |
| Rule (2) cannot remove everything | ρ_S(h,D) ≤ T^{−ε_5} forces N_S(h) ≥ T^{ε′} | right |
| Number of steps | ≥ n_S(h)/8 clusters per step, factor 1−φ_*/8, CR scales h ∈ [e^{−C_1R},e^{2R}] | ≤ CR²T^{ε_4}; steps (1) ≤ CR² |
| Cost | (ε/8)T from Cor. 8 with M_0 = (C/ε)(log T)²; 160T^{1−ε_5}log₂(n+2); nT^{6η} | ≤ (ε/4)T |
| (FS), (5.3) | contraposition of rules (2), (3); (1+φ_*)^{CR} → 1 because c_* < ε_4 | right |
| H_k in the range | N_S(e^{2R}) ≤ 2; N_S(e^{−C_1R}) ≥ we^{C_1R} ≥ wT^{50} | right |
| Lemma 12 | (2.1) on [H_4,H_1]; g^- exists, since otherwise 16T ≤ 6T; G ≤ 2g_bT^{1/2} ≤ g_bT^{3/4}; exponent θ_4+ε_4+2μ−c/2 ≤ −c/4 (μ ≤ ε_4/10 = exponent of M_0) | right |
| Lemma 13 (i) | N_S(D) ≤ T^{θ_k}, N_S(h) ≥ T^{θ_{k+1}}, cθ_{k+1} = 4θ_k; D ≤ hT^{1−6η} because h ≥ 4H_kT^{−1+6η} | right |
| Lemma 13 (ii) | induction downwards; D ≤ H_{k+1}/2 because 3/4−6η > 1/2; A(D) ≤ 4A(h) | right |
| Consequence | h_S ≥ (w/4)T^{−θ_4}, g_Σ ≥ (w/4)T^{1−θ_4}; k may be different for S and Σ | right |
| 5.5, components | (W) twice; lengths of S_{h_S} ≥ h_S; ≤ C_wT^{2θ_4} components in V, W | right |
| 5.5, repair of short pieces | added measure C_wT^{2θ_4−c}, 2θ_4 = c/8; then lengths and gaps ≥ T^{−c} (times T) | right |
| 5.5, new normalization | abs(S′) ∈ [w,1+o(1)], abs(Σ′) ∈ [wT,(1+o(1))T], T′ ≥ w²T; relative scales in [cT^{−c},C_wT^{θ_4}] ⊂ [T′^{−2/5},T′^{2/5}] for both sets | right for T ≥ C(ε) |
| 5.5, end | (π+ε/4)(1+o(1))T+(ε/4)T+C(ε) | right |

*Constants (expo9.py, exact arithmetic):* all 26 exponent inequalities of Part II hold for every c ≤ 1/10, η ≤ 1/100 on a grid down to 10^{−37}, except the two that need ε′+6c_* < 6η (G1); with c ≤ η all hold.

## The point that decides the validity (own derivation)

**D1 (why both sets must be solid).** Suppress all losses T^{small}. Let a(x) = log_TA(T^{−x}), ν(x) = a(x)+x = log_TN_S(T^{−x}). (2.1) says |Σ_{T^{1+x}}| = T^{1+ν(x)}, so the profile of Σ is determined by that of S. (FS) with D = T^{1/2}h says: if ν(x)−ν(x−½) > (1−c)min(½,ν(x)), then a is constant near x, i.e. ν has slope 1. Let x_1 = inf{ν > 0}. On (x_1,x_1+½) ν(x−½) = 0 and the condition holds, so ν = x−x_1 there. If ν = x−x_1 up to a point x ≥ x_1+½, then ν(x)−ν(x−½) = ½ > (1−c)½, and this goes on. So a = −x_1 for ALL x > x_1; since A → |S| ≈ 1 at the finest scales, x_1 = 0: S is solid below the scale 1. Lemma 13 is exactly this induction with losses: (i) is the first interval, where T^{θ_k} is played against T^{θ_{k+1}}, (ii) is the continuation. Lemma 12 is needed because with losses ν could stay between θ_k and θ_{k+1} on a long interval; this cannot happen for all k = 1, 2, 3, because then Σ would grow by T^{θ_1} on that interval and violate its own (FS). Only c > 0, i.e. ANY power gain n^{−c} of the removal lemma, is used. No position of scales, no upper bound for R enters, except through the number of steps and log t ≤ CL. ∎

## Issues, with the exact text of the fixes

**G1 (to be fixed; one clause in the constants). The condition ε′+6c_* < 6η is used and not stated.** In Lemma 11, for the windows V with n_V < T^{ε′}, one needs CL⁶T^{ε′}/h ≤ T/D (only T/D ≥ T^{6η}/h is known) and CL⁴T^{ε′} ≤ ½T^{6η}. With c = min(c_7,1/10) and η ≤ 1/100 this does not follow: ε′ = c⁴/4096, and c = 1/10, η = 10^{−9} give ε′ > 6η. (With the numbers that the proofs of Lemma 5 and Corollary 6 produce, c_7 is much smaller than η, so the result is not in danger; but c_7 is introduced only as "an absolute constant".) *Replace* "c := min(c_7,1/10), eta <= 1/100 (absolute)" *by* "eta <= 1/100, c := min(c_7,eta) (absolute; Corollary 6 of [A2] and Lemma 10 remain true for a smaller exponent). So eps' = c^4/4096 < eta." *In the proof of Lemma 11 replace* "for n_V < T^{eps'}: a <= C L^6T^{eps'}/h" *by* "for n_V < T^{eps'}: a <= C L^6T^{eps'}/h <= T/D and C L^4n_V <= T^{6 eta}/2, because eps'+6c_* < 6 eta".

**G2 (to be fixed; Part I, Section 3; harmless). A false sentence in the proof of Lemma 3.** "All gaps, in all options, are gaps of the original family, and two of them are equal or disjoint" is false: a gap filled at level s may contain shorter members, and gaps of different options can be nested. *Example* (h = 1, θ = 2^{−12}, n_1 = 40): members of lengths 2^{30}, 2^{13}, 2^{30} with gaps 1.5 and 2^{16}; option 0 fills the gap 1.5 at the level 2^{13}, option 1 fills the whole interval of length 1.5+2^{13}+2^{16} at the level 2^{30}. The proof does not need the sentence. *Replace the first sentence by* "Two gaps filled in the same option are disjoint; gaps of different options may be nested." *and* "|G′| > 2^{−p−1}t_{i′}s ≥ t_is, so … dist(G,G′) ≥ s" *by* "|G′| > 2^{−p−1}t_{i′}s ≥ t_is ≥ |G|, so G′ is not contained in G. The members of length ≥ s next to G in option i lie, by monotonicity, in members of length ≥ s of option i′; so G′ does not meet them. Hence G′ lies beyond one of them, and dist(G,G′) ≥ s." (fill.py: 28 135 such pairs in 3000 random families over 40 levels, 7287 nested pairs, no violation of dist ≥ s.)

**G3 (to be fixed; one line). Number of steps in Lemma 6.** The choice of 𝒦′ depends on n, which is not known in advance. *Add in 5.3:* "Lemma 6 is used with the a priori bound n = CR²T^{ε_4} in the place of the number of steps; its proof uses n only as an upper bound."

**G4 (to be fixed; one line). Range of l in Corollary 8.** It is stated for l ∈ [e^{−2R},e^{2R}] and for Σ with scales in [e^{−R},e^R]; 5.3 uses it on [e^{−C_1R},e^{C_1R}] and with scales of Σ in T[e^{−R},e^R]. *Add:* "The proof of Corollary 8 is the same for all dyadic l ∈ [e^{−C_1R},e^{C_1R}] and for scales of Σ in T[e^{−R},e^R]: n ≤ C(C_1R+log T)², C_1 absolute."

**G5 (to be fixed; the reason in "Range of scales").** "(…for shorter l relation (2.1) holds up to a constant, because S has not grown there)". After the cuts S may have about e^{2R} components, so a bound by their number is not enough at l ≈ e^{−2R}. The reason is monotonicity. *Write:* "Removals never increase |S_l|; so |S_l| ≤ 2 for l ≤ e^{−R} at all times, and the first inequality of (2.1) holds. For Σ: |Σ_{T/l}| ≤ 2T for l ≥ e^R, so N_Σ(T/l) ≤ Cl ≤ CA(l). Hence S is cut only at multiples of a dyadic l ≥ ½e^{−R}, Σ only at multiples of T/l ≥ ½Te^{−R}, and each set has ≤ Ce^{2R} components at all times."

**G6 (cosmetic). Lemma 11:** "up to the choice of V among two neighbours" can be deleted: K ⊂ 3V for every V that contains the centre of a window w meeting K. K is called exceptional if it is exceptional for one of these ≤ 3 V.

**G7 (cosmetic). Numbering.** Lemmas 5, 6, 7 and Corollaries 6, 8 mean different statements in Part I, in Appendix A and in Appendix B; Part II quotes all of them. Use A6, A7, A8, B5, B6 for the appendices.

**G8 (to be fixed; references to texts that are not in the file).** The header says that everything that is used is in the file. Theorem 11, Step 6, refers to Theorem T15, and Lemma T11 to Corollary T5; both are missing. *Replace in Step 6 the sentence "As in the proof of Theorem T15 …" by:* "Let φ be a cut-off function, φ = 1 on I, φ = 0 at distance ≥ h/3 from I, |φ^{(n)}| ≤ (An²/h)^n; then F_I = F∗φ^. As in Appendix E, part (c), F1_{ℝ∖Σ} contributes at most 1 to the L²-norm of F_I, and F1_Σ at most 1 on {dist(ξ,Σ) ≥ ϱ}, ϱ = A(H_0+ℓ)²/h. The rest of ℝ∖Ω is covered by t^A windows (ξ_i−r,ξ_i+r) with ξ_i ∉ Ω, and there ‖F_I‖ ≤ e^λ. So ∫_{ℝ∖Ω}|F_I|² ≤ t^Ce^{2λ}." *Replace in T11 "finish as for Corollary T5" by* "use Section 0: removing parts with ∫|F|² ≤ e^Dδ costs ≤ D+C."

## Table 4: extra reading of the pieces of Part I that Lemma 10 uses directly (the auditor of Part I decides)

| piece | what I checked | result |
|---|---|---|
| Lemma 3 | monotonicity; p+1 residue classes with s-separated gaps; Σ_p(p+1)2^{−p} | right after G2 |
| Lemma 4 | one gap per bad run, 2κ2^{−ℓ}; nested gaps for several runs; Σ_rbinom(J,r)binom(m,r)x^r ≤ (1+√x)^{2J}; 6κ^{1/2} ≤ .27η, C_Fθ ≤ η²/1000 against (η/2)log 2 = .347η | right |
| Lemma 5 | end pieces next to a remaining gap; clean levels: (j−k)/4−K_1−1−¾(i−j) ≥ 0; sum ≥ (7/8−1/4−1/8)Θ_0 | right |
| Theorem 11, Steps 1, 2 | (5.1): the ∂_y terms cancel for v_k = −u_k; largest valid index; κ_kA/r ≤ ¼πγ_k | right |
| Theorem 11, Steps 3, 4 | w_{i+1} ≤ w_i+πs_{i+2}u_{D_i}+D_2 by the maximum principle; ∫ΛV_j = 0; ∫w_jΛψ = ∫ψΛw_j; ν ≤ Cτ+Cτν | right |
| Theorem 11, Steps 5, 6 | t̃_j ≤ 2^{(k−j)/4}t̂_k for k > j; t̃_ja_j ≤ C_4(b_j−a_j); k ≤ k_0 by t_ks_k ≥ h | right |

## Addition (proved): measurable sets [now Theorem 10 of version 4, see Part III below]

*(FC) implies: for ε > 0 there is C(ε) with E(S,Σ) ≤ (π+ε)T+C(ε), T = |S||Σ|, for ALL measurable S, Σ with |S+(−ρ|S|,ρ|S|)| ≤ (1+ε/20)|S|, |Σ+(−ρ|Σ|,ρ|Σ|)| ≤ (1+ε/20)|Σ|, ρ = exp(−T^{c_*/2}). No condition on hulls, large gaps or numbers of components.*
*Proof.* |S| = 1, |Σ| = T ≥ C(ε). Corollary 6 of Appendix B with h = ρ, g = ρT: E(S,Σ) ≤ E(S_ρ∩V,(Σ∩W)_{ρT})+C, |V| ≤ C/ρ, |W| ≤ CT/ρ. Let S′ be the union of the components of S_ρ that meet V, gaps < ρ filled; Σ′ = (Σ∩W)_{ρT}, gaps < ρT filled. Then S′ ⊂ S+(−ρ,ρ), Σ′ ⊂ Σ+(−ρT,ρT); lengths and gaps are ≥ ρ (≥ ρT), hulls ≤ C/ρ (≤ CT/ρ). If |S′| or |Σ′|/T is < ε/(8C_0), use (N). Otherwise the logarithm of the range is ≤ T^{c_*/2}+C(ε) ≤ T′^{c_*}, T′ = |S′||Σ′| ≤ (1+ε/20)²T. Apply Theorem 9 with ε/4. ∎
So, besides (FC), only sets that still grow below the relative scale exp(−T^{c_*/2}) are missing.

## Closing paragraphs

**What is proved, what is open.** Theorem 9 is conditional on (FC) (lines A, D, E). It does not answer the question of the sheet: (FC) is open, and sets that still grow below the relative scale exp(−T^{c}) are not covered (also not by Part III). The text says both. The exponent c_* is absolute, but extremely small (c_* = c⁴η/3.3·10⁶, with η = 2^{−2K_1−10}).

**Novelty and credit.** No new search. Accounting and localization: line M; flux count and windows: line C; levels and thin points: line T.

**Not checked.** (FC), (N), Lemmas 7–9 and the proof of Theorem A (Part I, other auditor), Appendix E.

# Part III (added; file ASSEMBLY_4_B.md, md5 d62b0d4b0a9365c4f9b8b7aa1de92b7e)

Compared with version 3 by diff: only the heading, Part III and item 2 of Section 10 are new. So all of the above holds for version 4, and G1–G8 are still to be made there. *Disclosure:* Theorem 10 is, up to a factor 2 in h, my "Addition" above, which I had written before I saw Part III; the two proofs use the same tool (W). So this is a check by someone who already believed the statement; I therefore looked at the constants and at the construction of S″ separately.

| step | what I checked (derived again) | result |
|---|---|---|
| (7.1), order of the choices | Lemma 5 of Appendix B gives W from T_* ≥ max(1,E(S,Σ)); then Lemma 5 with exchanged roles for the pair (S_h,Σ∩W) gives V from T′ ≥ max(1,E(S_h,Σ∩W)). T′ depends on W, but E(S_h,Σ∩W) ≤ C_0(1+ε/20)T+C_0 for EVERY W; so T_* = T′ = C_0′T can be fixed first | right, no circle |
| (7.1), sizes | abs(W) ≤ C_1C_0′T/h = CT/q; abs(V) ≤ C_1C_0′T/(qT) = C/q | right |
| (7.1), measurable sets | Lemma 5 is stated and proved for sets of finite positive measure; S_h is open | right; null sets: H2 |
| number of components | abs(S_h) ≤ 2, lengths ≥ h: ≤ 2/h; abs((Σ∩W)_g) ≤ abs(Σ_g) ≤ 2T: ≤ 2T/g | right |
| S″, lengths and gaps | enlarge FIRST, fill AFTERWARDS: after the enlargement all components (also merged ones) are ≥ h; filling only removes gaps < h² and makes components longer | lengths ≥ h, gaps ≥ h², right in this order only: **H1** |
| S″, added measure | ≤ 2h by two enlargements, ≤ (2/h+2)h² by the gaps | ≤ 6h, right |
| Σ″ | (Σ∩W)_g has only components ≥ g, nothing is enlarged; gaps < g²/T = q²T; (2T/g)(g²/T) = 2g | right |
| measures | (1+ε/20+6q)(1+ε/20+2q) ≤ 1+ε/8 for q ≤ ε/1000 | right for T ≥ C(ε) |
| monotonicity | S″ ⊃ S_h∩V, Σ″ ⊃ (Σ∩W)_g | right |
| small T″ | T″ ≤ T/C_0: E ≤ C_0T″+C ≤ T+C ≤ πT+C; otherwise abs(S″) > 1/(2C_0), abs(Σ″) > T/(2C_0), as each factor is ≤ 2 (≤ 2T) | right |
| R ≤ (T″)^{c_*} | relative scales in [q²/2,2C_0C/q] ⊂ [q³,q^{−3}] for BOTH sets, each relative to its own measure; R = 3T^{c_*/2}; (T/C_0)^{c_*} ≥ 3T^{c_*/2} ⇔ T^{c_*/2} ≥ 3C_0^{c_*} | right for T ≥ C, an absolute constant |
| end | (π+ε/4)(1+ε/8) ≤ π+.68ε | right |
| Cor. 11 | abs(S_h) ≤ abs(S)+Nh; Nq ≤ ε/20 ⇔ T^{c_*/2} ≥ log(20N/ε); otherwise T < (log(20N/ε))^{2/c_*} and (N) | right |
| Cor. 11, N depending on T | the alternative is decided for each single pair (S,Σ,N); C(ε) of Theorem 10 does not contain N; log(20N/ε) ≤ (1+log N)(1+log(20/ε)), so C(ε) = C_0(1+log(20/ε))^K+C | right for every N = N(T); see the remark |
| Cor. 11, constants of (FC) | (FC) is used once, for ≤ N_0(ε) intervals (end of the proof of Theorem A) | any C(N,ε) is allowed, right |
| Cor. 12 | (rΣ)_{qr·abs(Σ)} = r·Σ_{q·abs(Σ)}; for compact S ∩_hS_h = S and abs(S_h) < ∞; ε fixed, r → ∞, then ε → 0 | right |
| uniform version | (7.2) holds as soon as ω(q) ≤ ε/20, i.e. T ≥ T_0(ε,ω); below T_0 (N) | right |

**H1 (to be fixed; one clause). The enlargement of the cut components.** The sentence "after components shorter than h have been enlarged …, and after all gaps shorter than h² have been filled" does not say where the enlargement takes place, and the order matters: if the gaps are filled first and the pieces are then enlarged into V, a gap can become shorter than h². *Example:* h = .1, S_h = (−1,.03)∪(.105,.5), V = (0,1): the gap .075 is not filled; after the enlargement of (0,.03) to (0,.1) the gap is .005 < h² = .01. *Write:* "First enlarge each of the at most two cut components shorter than h to the length h **inside the component of S_h to which it belongs** (this component has length ≥ h); no other component and no gap is changed. Then fill all gaps shorter than h²." With this choice lengths ≥ h, gaps ≥ h² hold in either order, and S″ is contained in S_h together with the filled gaps. (enlarge.py: 17 491 random cases; no violation for the order of the text and none for the new wording; 174 violations for the reversed order.)

**H2 (cosmetic).** *Add:* "If S_h∩V or Σ∩W is a null set, then E(S,Σ) ≤ 2C_1."

**Remark (what Corollary 11 says).** It is new exactly for log(20N/ε) ≤ T^{c_*/2}, and then the error is C(ε), without N. For log N ≥ T^{c_*/2} one has (1+log N)^K ≥ T, and the statement is weaker than (N). So the sentence "error (log N)^K" should not be read as a gain for N ≥ exp(T^{c_*/2}); the text says this correctly under "What is left".

**Consequence for the claims.** Under (FC) the exponent π now holds for each fixed pair of compact sets of positive measure under dilation (Corollary 12). Still open: (FC), and one constant C(ε) for ALL measurable pairs. The heading and Section 10 of version 4 state this correctly.
