Curated by Paata Ivanisvili

# N131, part B (uniformity): final assembly. Finite unions of intervals with an error (log N)^K, for every exponent κ_0

Written by line B from results of lines C, M, T and B; 30 and 31 December 2026. The file is self-contained (Appendices A–F: texts of C, M, T, B with the repairs of the audits).
**Hypothesis (FC′), with a number κ_0 ≥ π:** for all M, N, ε there is C(M,N,ε) with E(S,Σ) ≤ (κ_0+ε)|S||Σ|+C(M,N,ε) for unions of ≤ M, ≤ N intervals. *κ_0 = κ_f := the smallest number with this property: (FC′) holds by definition, and everything below is unconditional. κ_0 = π: this is the finite case (FC) (open; lines A, D, E).*
**Theorem 10 (Part III).** (FC′) implies E(S,Σ) ≤ (κ_0+ε)|S||Σ|+C(ε) for all measurable S, Σ that grow at most by the factor 1+ε/20 up to the relative scale exp(−T^{c_*/2}), T = |S||Σ|, c_* > 0 absolute. *This is the statement that C/all_sets_C.md uses.*
**Corollary 11.** (FC′), with ANY constants C(M,N,ε), implies E(S,Σ) ≤ (κ_0+ε)|S||Σ|+C(ε)(1+log N)^K for all unions of ≤ N intervals, with arbitrary lengths, gaps and hulls; K absolute. **Corollary 12.** limsup_{r→∞}E(S,rΣ)/(r|S||Σ|) ≤ κ_0 for all compact S, Σ of positive measure.
**Part I** proves the case R ≤ (2/5)log T (Theorem A), R = log of the range of scales. **Part II** reduces R ≤ T^{c_*} to Theorem A (Theorem 9). **Part III** removes the condition on R.
**Status.** Two hostile audits of the versions before (Part I with Appendices A–E: n131_assembly3_part1_audit_hostile.md; Parts II, III: n131_assembly3_part2_audit_hostile.md): no gap; all their fixes are made here. The number κ_0 in the place of π: n131_allsets_audit_hostile_2.md, Section 5, answer YES. Blind: Part III proved at level 1; Theorems A and 9 in work.
**Numbering.** Lemmas 5, 6, 7 and Corollaries 6, 8 have different meanings in Part I and in the appendices. In Part II "Lemma 6", "Lemma 7", "Corollary 8" are those of Appendix A, "(W)" is Lemma 5 and Corollary 6 of Appendix B, and "of [A2]" means Part I.

# Part I

## 0. Notation and inputs
δ(S,Σ) = 1−‖P_SP_Σ‖², E = log(1/δ), T = |S||Σ|. S, Σ finite unions of intervals, normalized by |S| = 1, |Σ| = T. S_h = S+(−h/2,h/2), A(h) = |S_h|; h-clusters = parts of S in the components of S_h, n_S(h) = their number. A(h)/h is nonincreasing, A(2h) ≤ A(h)+hn_S(h).
*Range of scales ≤ e^R:* all lengths, gaps and hulls of S lie in [e^{−R},e^R], those of Σ in T·[e^{−R},e^R]. So S and Σ have ≤ e^R components.
content(K) = log(∫_K|f|²/δ), f extremal for the current pair. Removing finitely many parts of content ≤ D (at most T^C of them) costs ≤ D+C log T in E. C, c: absolute constants.
**(N)** E ≤ C_0T+C. **(FC′)** E ≤ (κ_0+ε)T+C(M,N,ε) for unions of ≤ M, N intervals; κ_0 ≥ π, see the heading. We may assume κ_0 ≤ 8 log 2 < 5.55: for larger κ_0 all statements below follow from the theorem of the sheet N131 (E ≤ (8 log 2+ε)T+C(ε) for all measurable sets). Without that theorem one writes ε/C_0 for ε in the area factors (audit, loc. cit.).
C(S,Σ) := the smallest C with ∫|f|² ≤ C(∫_{ℝ∖S}|f|²+∫_{ℝ∖Σ}|f^|²) for all f ∈ L²(ℝ); C(S,Σ) = 1/(1−‖P_SP_Σ‖), so e^E ≤ C(S,Σ) ≤ 2e^E.
**(W)** [C, Lemma 5; proof: Appendix B] For h > 0 there is an interval W, |W| ≤ CT/h, with E(S,Σ) ≤ E(S_h,Σ∩W)+C; also with S, Σ exchanged.

## 1. Accounting [M; also Appendix A]
**Lemma 1.** A sequence of n steps removes parts of S or of Σ. Suppose that in each step there is a family of ≥ c_1N_k disjoint cells of the current set such that the removal of ANY part 𝒦′ of the family costs ≤ ρN_kT·max_{K∈𝒦′}|K|+D_1 (|K| = measure divided by that of the original set). Then the 𝒦′ can be chosen with ≥ (c_1/2)N_k cells each such that all steps together cost ≤ 40(ρ/c_1)log₂(n+2)T+nD_1.
*Proof.* C_3 = (8/c_1)log₂(n+2), I = ⌊c_1C_3/4⌋, 𝒦_0 = the family, m_i = measure of 𝒦_i, 𝒦_{i+1} = {K ∈ 𝒦_i : |K| ≤ C_3m_i/N_k}. By Markov's inequality one level loses ≤ N_k/C_3 cells, so 𝒦_i has ≥ (c_1/2)N_k cells for i ≤ I+1. If m_{i+1} ≥ m_i/2 for some i < I, remove 𝒦_{i+1}: the cost is ≤ C_3ρm_iT+D_1 ≤ 2C_3ρT·m_{i+1}+D_1, and m_{i+1} is the REMOVED measure; these add up to ≤ 1 for each of the two sets. Otherwise m_I ≤ 2^{−I} ≤ 2(n+2)^{−2}; remove 𝒦_{I+1} at the cost ≤ 2C_3ρ(n+2)^{−2}T+D_1. ∎
*Number of steps.* If a step at the scale h removes ≥ c_2A(h)/h h-clusters, A(h) decreases at least by the factor 1−c_2; it never increases, and it lies between h and 2e^{2R}. So there are ≤ CR²/c_2 such steps at all dyadic scales in [e^{−R},e^R].

## 2. Two-sided localization [M, Corollary 8; proof: Appendix A]
**Lemma 2.** 0 < ε ≤ 1, M_0 = (C/ε)(log(R+2))². By removals of total cost ≤ εT+CR²log T one reaches a pair with, for ALL dyadic l ∈ [e^{−2R},e^{2R}],
 (2.1) A(l) ≤ M_0N_Σ(T/l), N_Σ(T/l) ≤ M_0A(l), N_Σ(g) = number of the intervals [jg,(j+1)g) that meet Σ.
[M has log(R+2)+loglog T; for these l all numbers of windows are ≤ e^{4R}, so there are ≤ CR² steps, and loglog T is not needed. The dust steps of Section 7 are interleaved with these steps; the total number is still ≤ CR², and the accounting is common.]
*Number of components.* For l ≤ e^{−R} A(l) ≤ 2, so the first inequality of (2.1) holds and nothing is removed from S at such a scale. So S is cut only at points of a grid of mesh ≥ ½e^{−R}, and the removal of h-clusters creates no new components: S always has ≤ 4e^R components, hence |S_h| ≤ |S|+4he^R. The same for Σ with T·½e^{−R}. (Lengths of single pieces are never used from below; in Theorem 11 only the number of pieces and the ratios of distances and hulls enter t.)

## 3. Filling [C, LOG 20:00]
A *family* is a finite set of disjoint intervals (members). *Filling at level s with t:* fill every gap of length ≤ ts between two neighbours among the members of length ≥ s (shorter members in the gap are swallowed).
**Lemma 3.** Let a family have total length A, let s run through n_1 consecutive levels s = 2^jh, θ > 0, θn_1 ≤ 1/100, t_i = 2^{−i}θ (0 ≤ i ≤ K_1). Option i: fill at all n_1 levels, from below, with t_i. F_i = total length filled. Then Σ_iF_i/t_i ≤ C_Fn_1A; so F_i ≤ (C_F/K_1)t_in_1A for some i.
*Proof.* A gap that is filled at level s is the whole interval between two neighbours among the members of length ≥ s; it may contain shorter members, so gaps of different levels may be nested. Below only gaps of one and the same level are compared. (*Monotonicity*) If every member of 𝓑 lies in a member of 𝓑′, this remains true after filling 𝓑 with t (or not at all) and 𝓑′ with t′ ≥ t at the same level. Hence every option gives a set contained in that of option 0, whose length is ≤ A(1+θ)^{n_1} ≤ 1.1A.
 Fix a level s; let X(i,p) be the set of the gaps filled at level s in option i with length in (2^{−p−1}t_is,2^{−p}t_is], p ≥ 0. Two gaps of X(i,p) are separated by a member of length ≥ s. Let i′ ≤ i−p−1, G ∈ X(i,p), G′ ∈ X(i′,p): |G′| > 2^{−p−1}t_{i′}s ≥ t_is. Let N_1, N_2 be the two members of length ≥ s next to G in option i (at the beginning of level s). By monotonicity (t_{i′} ≥ t_i) each of them lies in a member of option i′, which has length ≥ s too. G′ is the interval between two neighbours among the members of length ≥ s of option i′; so G′ does not meet N_1∪N_2. As |G′| > t_is ≥ |G|, G′ is not contained in G. Hence G′ lies beyond N_1 or beyond N_2, and dist(G,G′) ≥ s. Hence for fixed p the options split into p+1 classes in which all gaps are s-separated; next to each gap there is an interval of length s/2 in the set of option 0. So Σ_i#X(i,p)·s ≤ C(p+1)A. As F_i(level s)/t_i ≤ Σ_p2^{−p}s·#X(i,p), summation over i, p and the n_1 levels gives the claim. ∎

## 4. Good and bad levels [T, LOG 20:48; constants: B]
**Constants (absolute, in this order):** c_6 ∈ (0,¼] from Theorem 11 (Section 6), C_F from Lemma 3; K_1 = ⌈16C_F/c_6⌉; η = 2^{−2K_1−10}; κ = η²/(500(1+C_F)); θ = κ/2; n_1 = ⌊1/(100θ)⌋ (≥ 32K_1).
h > 0, A = A(h), N = A/h ≥ C, J = ⌈2log₂N⌉, s_j = 2^jh. The levels 1,…,J are divided into stretches of n_1 levels.
*Process for an h-cluster K with hull ≤ 20h* (only such clusters are considered in Section 7). At the levels j ≤ 4 nothing is done; they count as bad, but not as one of the bad levels of Lemma 4. At the levels j ≥ 5 s_j ≥ 32h > |hull K|, so K is not one of the members of length ≥ s_j. First family: the hulls of the h-clusters (mutual distances ≥ h). At the beginning of the stretch m choose, by Lemma 3 for the current family, an option t_m ∈ {2^{−i}θ : i ≤ K_1} with F ≤ (C_F/K_1)t_mn_1·(current length). Then for the levels j ≥ 5 of the stretch: let G be the component of ℝ∖∪{members of length ≥ s_j} that contains K. If |G| < κs_j, level j is **bad** for K: do nothing. If |G| ≥ κs_j, it is **good**: fill at level s_j with t_m.
 K is never swallowed, because t_m < κ. By monotonicity the length filled in a stretch is at most that of the option with all levels good; so the length A_j after level j satisfies
 (4.1) A_j ≤ A exp((C_F/K_1)Σ_{i≤j+n_1}t_{m(i)}) ≤ A exp((C_F/K_1)θ(J+n_1)) ≤ 2AN^{0.01}, m(i) = stretch of level i.
 The current family depends on K only through the sequence σ ∈ {good,bad}^J of K. As A_J ≤ 2AN^{0.01} < hN² ≤ s_J, no member is longer than s_J.
**Lemma 4 (count).** The h-clusters K with hull ≤ 20h and more than ηJ bad levels j ≥ 5 have total length (measured in S_h) ≤ 4A·N^{−η}.
*Proof.* Fix σ; all K with this sequence see the same families. *One run.* Let the levels j,…,j+ℓ−1 be a maximal bad run. The family does not change. The component G at level j has |G| < κs_j. If the next level is bad, the component there has length < 2κs_j < s_j; so it contains no member of length ≥ s_j, and it is again G. In the same way for all levels of the run (at level i the component has length < κs_i, and by induction it is G). Hence there is ONE gap G for the run, both neighbours have length ≥ s⁺ := s_{j+ℓ−1}, and |G| < κs_j = 2κ2^{−ℓ}s⁺. Two gaps of this kind are separated by a member of length ≥ s⁺. So their number in an interval I that contains such a member is ≤ 2|I|/s⁺, their total length ≤ 4κ2^{−ℓ}|I|; on the whole line it is ≤ 2κ2^{−ℓ}A_J.
 *Several runs.* The component containing K does not decrease with the level [a filling at level s joins only members of length ≥ s, and the ends of the members next to K do not move towards K]. Let G′ belong to a later run. G′ ⊃ G, and G′ ≠ G: otherwise G is the component at a good level s > s_j between the runs, so |G| ≥ κs > κs_j. So G′ contains a neighbour of G. From the last run to the first: for σ with r runs and m bad levels the K with this σ have total length ≤ A_J(8κ)^r2^{−m}.
 *Sum over σ.* There are ≤ binom(J,r)binom(m,r) sequences with given r, m, and Σ_rbinom(J,r)binom(m,r)x^r ≤ (1+x^{1/2})^{2J}. So the total length for m > ηJ is ≤ 2A_J2^{−ηJ}exp(6κ^{1/2}J). By the choice of κ, 6κ^{1/2}+2C_Fθ ≤ (η/2)log 2, and A_J ≤ 2^{1/2}A e^{C_Fθ J} by (4.1); so it is ≤ 4A2^{−ηJ/2} ≤ 4AN^{−η}. ∎
**Lemma 5 (clean levels).** Let K have ≤ ηJ bad levels, 𝓑_K = its final family, β = longest member, n ≤ J with s_n ≤ β < s_{n+1} (n = 1 if β < 2h; only β < s_{n+1} is used). There are numbers h ≤ γ_1 ≤ … ≤ γ_n, γ_k ≤ s_k, such that two members of length ≥ s_k have distance ≥ γ_k. With t_k = γ_k/s_k, t̃_k = min_{k≤i≤n}2^{(i−k)/4}t_i, t_min = min t_k, k_0 = ⌈log₂(1/t_min)⌉:
 (4.2) t_min ≥ c2^{−ηJ} [the levels 1–4 are one more bad run at the beginning; they spoil no level before them and cost a constant in t_min and in the sum]; and if n ≥ J/8, J ≥ C: Σ_{k_0≤k≤n}t̃_k ≥ Θ_0/4, Θ_0 := Σ_{k≤n}t_{m(k)} ≥ 2^{−K_1−3}θJ.
*Proof.* *Distances.* b_0 := h, b_k := max(h,t_{m(k)}s_k) if k is good, b_k := b_{k−1} if k is bad, γ_k := max_{i≤k}b_i. After the filling at a good level k neighbouring members of length ≥ s_k have distance > t_{m(k)}s_k (the gap of K is ≥ κs_k). A gap of the final family between two members of length ≥ s_k is a gap between members of length ≥ s_k at level k: later only members longer than s_k are joined, so the end pieces next to a remaining gap had length ≥ s_k. For γ_k note that members of length ≥ s_k also have length ≥ s_i, i ≤ k. The bound for t_min: a bad run has length ≤ ηJ, and t_m ≥ 2^{−K_1}θ.
 *Clean levels.* Call k (stretch m) clean if it is good, not among the last 4K_1 levels of its stretch, and if there is no bad run [j,j+ℓ−1], j > k, with j−k ≤ 4K_1+4+3ℓ. For clean k t̃_k ≥ t_m: let i ≥ k. If i is good in the stretch m, t_i ≥ t_m. If i is good in a later stretch, t_i ≥ 2^{−K_1}t_m and i−k ≥ 4K_1. If i lies in a bad run beginning at j > k, t_i ≥ 2^{−K_1}t_m2^{−(i−j+1)}, and (i−k)/4−K_1−(i−j+1) = (j−k)/4−K_1−1−¾(i−j) ≥ 0.
 *Sum.* The bad runs make ≤ Σ(4ℓ+4K_1+4) ≤ (4K_1+8)ηJ levels not clean; the last 4K_1 levels are ≤ 1/8 of a stretch. So Σ_{k_0≤k≤n}t̃_k ≥ (7/8)Θ_0−θ((4K_1+8)ηJ+k_0+n_1), k_0 ≤ ηJ+C. For n ≥ J/8 Θ_0 ≥ 2^{−K_1}θn ≥ 2^{−K_1−3}θJ, and θ(4K_1+9)ηJ ≤ Θ_0(4K_1+9)2^{−K_1−7} ≤ Θ_0/4. The bounded terms are ≤ Θ_0/8 for J ≥ C. ∎

## 6. The flux count [C; proof: Appendix C, checked line by line by B]
**Theorem 11.** Let S lie in finitely many intervals ("blocks") of lengths ≤ β with mutual distances ≥ h; s_k = 2^kh, β < s_{n+1} [ADDED 31 December 2026, after the audit: n ≥ 1 is the SMALLEST number with this property; reason: Setting of Appendix C]; γ_k = t_ks_k (1 ≤ k ≤ n), h ≤ γ_k ≤ s_k, nondecreasing, such that two blocks of length ≥ s_k have distance ≥ γ_k; t̃_k, k_0 as in Lemma 5, Θ = Σ_{k_0≤k≤n}t̃_k; Σ a finite union, f ∈ L²(S), ℓ = log t (t bounds the numbers of pieces, the ratios of lengths, log‖f‖² for leak 1). Then for every block I
 (6.1) log(∫_I|f|²/∫_{ℝ∖Σ}|f^|²) ≤ C_0|S∩I|·|Σ+(−a,a)|·{1+Ce^{−c_6Θ}(1+β/h)}+Cℓ⁴/t_min, a = Cℓ⁶/(t_minh).
**Corollary 6.** Let N = A(h)/h ≥ C. For all h-clusters K of S with hull ≤ 20h, except some of total length ≤ 4A(h)N^{−η},
 (6.2) content(K) ≤ C|S∩K|·|Σ+(−a,a)|·N^{1−c_7}+C(log T)⁴N^{3η}, a = C(log T)⁶N^{3η}/h, with an absolute c_7 ∈ (0,½). The same with S, Σ exchanged. (All quantities ≤ T^C.)
*Proof.* K with ≤ ηJ bad levels, 𝓑_K, β, n as in Lemma 5; K itself is a member. In Theorem 11 β may be replaced by max(β,h); so h/β ≤ 1. 1/t_min ≤ C2^{ηJ} ≤ CN^{3η}. If n < J/8, then β/h < 2^{J/8+1} ≤ CN^{1/4}, and (6.1) without the exponential factor is enough. If n ≥ J/8: by (4.1), with levels ≤ n (above n nothing is filled), β/h ≤ N exp((C_F/K_1)Θ_0+1) ≤ 3N exp(c_6Θ_0/16), and Θ ≥ Θ_0/4; so the bracket is ≤ CN exp(−(3/16)c_6Θ_0) ≤ CN^{1−c_7}. ∎

## 7. No dusty scales, duality, cleaning
Let R ≤ (2/5)log T. A dyadic scale h ∈ [e^{−R},e^{2R}] is **dusty** for S if the h-clusters with hull ≤ 20h have total length ≥ A(h)/20 in S_h; for Σ in the same way with g ∈ T·[e^{−R},e^{2R}].
**Lemma 7.** Let ε′ ∈ (0,1], N_0 = (C log(R+2)/ε′)^C, T ≥ C. By removals of total cost ≤ ε′T+T^{1/2} one reaches a pair that satisfies (2.1) with M_0 = (C/ε′)(log(R+2))², and in which no h with A(h) ≥ N_0h is dusty for S and no g with |Σ_g| ≥ N_0g is dusty for Σ.
*Proof.* Let h be dusty, N = A(h)/h ≥ N_0. There are ≥ N/420 clusters with hull ≤ 20h; by Corollary 6 at least N/840 of them satisfy (6.2). a ≤ (log T)^CN^{3η}e^R, N ≤ e^{2R}, and Σ has ≤ 4e^R components (Section 2): |Σ+(−a,a)| ≤ T+(log T)^Ce^{(2+6η)R} ≤ 2T, as (2+6η)·(2/5) < 1. So content(K) ≤ CN^{−c_7}·N·T|S∩K|+D_1, D_1 = (log T)^CN^{3η} ≤ T^{1/8}: Lemma 1 applies with N_k = N, c_1 = 1/840, ρ = CN_0^{−c_7}. For Σ: |S+(−a′,a′)| ≤ 2 for a′ = (log T)^CN^{3η}/g. Each step removes ≥ N/1680 clusters. Together with the steps of Lemma 2 there are ≤ CR² steps, and the accounting is common. Total cost ≤ CN_0^{−c_7}log(R+2)T+(ε′/2)T+CR²T^{1/8}. When no step is possible any more, the pair has the properties. ∎
**Lemma 8 (duality) [C, LOG 20:46, there with 2 in the place of N_0].** For the final pair of Lemma 7 S lies in ≤ 4N_0 intervals of length ≤ Q, Σ in ≤ 4N_0 intervals of length ≤ QT, Q = (M_0N_0)^C.
*Proof.* We may assume e^{2R} ≥ CN_0/ε′, so that l_m and T/g_m (below) lie in [e^{−2R},e^{2R}]; otherwise S and Σ lie in one interval of relative length ≤ e^R ≤ Q, as N_0 ≥ 1/ε′. If h is not dusty, there are ≤ A(h)/(20h) clusters with hull ≤ 20h and ≤ A(h)/(20h) longer ones, so A(2h) ≤ 1.1A(h). l_m := sup{l : A(l) ≥ N_0l}, g_m := sup{g : |Σ_g| ≥ N_0g}. As A(l)/l is nonincreasing, no l ≤ l_m is dusty, so A(l) ≤ 2A(l_0)(l/l_0)^{1/4} for l_0 ≤ l ≤ l_m; the same for Σ below g_m. For l ≤ T/g_m N_Σ(T/l) ≤ 4N_0, hence A(l) ≤ C_9 := 8M_0N_0 by (2.1); in the same way |Σ_g| ≤ C_9T for g ≤ T/l_m.
 P := l_mg_m/T. If P ≤ 1: N_0l_m ≤ A(l_m) ≤ C_9, N_0g_m ≤ C_9T. If P > 1: N_0l_m ≤ A(l_m) ≤ 2C_9P^{1/4}, N_0g_m ≤ 2C_9TP^{1/4}; the product gives P ≤ 4C_9²P^{1/2}, P ≤ 16C_9⁴. So l_m ≤ CC_9², g_m ≤ CC_9²T, and at the scale 2l_m S has ≤ 4N_0 windows. ∎
**Lemma 9 (cleaning of the fine scales) [B; U20 of no_slow_start_B.md with a given number of windows].** Let Σ lie in N intervals of length ≤ QT (Q ≥ 1), c, ε′ ∈ (0,1/10], R ≤ (2/5)log T. There is S′ ⊂ S with E(S,Σ) ≤ E(S′,Σ)+ε′T+C log T and |S′_h| ≤ 1+2c for h ≤ ε′c/(CK_2Q), K_2 = (2+C/c)^N. The same with S and Σ exchanged.
*Proof.* Join two neighbouring intervals as long as their distance is < (C_3/c)·max(T, largest current length). One joining multiplies this maximum by at most 2+C_3/c, and there are ≤ N−1 joinings. At the end put β := max(T, largest length). Then T ≤ β ≤ K_2QT, all lengths are ≤ β, and all distances are ≥ (C_3/c)β. The ghost lemma in x [Appendix E, part (b) of the proof of Lemma R, with S and Σ exchanged; Σ has bounded hull, so its step (a) is not needed: log(hull) ≤ C log T. The windows of the ghost lemma have the half-length r = C log T/T: this is ≥ C log T/β, as needed for the gluing (κA_4/r ≤ (π/4)h with h = (C_3/c)β ≥ T), it gives log(hull(Σ)·r) ≤ C log T, 8r·4e^R ≤ c/8 (T ≥ C(c); S has ≤ 4e^R components), and S is covered by ≤ T^C windows. (S and Σ exchanged: β := max(1, largest length), r = C log T.)] gives a finite union Ω ⊃ S of open intervals, |Ω| ≤ 1+c/2, with log(δ^{−1}∫_{x−r}^{x+r}|f|²) ≤ 2πβu_Ω(x)+C log T; u_Ω = mean exit time of the Cauchy process from Ω.
 λ := ε′T/(16πβ), W := {u_Ω > λ}, S′ := S∩W; the removal of S∖S′ costs ≤ (ε′/8)T+C log T. Let y ∉ Ω, x ∈ W, |x−y| < κ′λ/4, s = κ′λ (κ′ ≤ ½). |Im z|+P[u_Ω](z) increases with |Im z| (its normal derivative has the boundary values 1−Λu_Ω ≥ 0), so P_s[u_Ω](x) ≥ u_Ω(x)−s ≥ λ/2, P_s[u_Ω](y) ≥ λ/4, and −Λu_Ω(y) ≥ s^{−1}P_s[u_Ω](y) ≥ 1/(4κ′). Since ∫_{ℝ∖Ω}(−Λu_Ω) = ∫_ΩΛu_Ω = |Ω|, the h-neighbourhood W_h satisfies |W_h∖Ω| ≤ 4κ′|Ω| for h ≤ κ′λ/4. Take κ′ = c/16. ∎

## 8. The theorem
**Theorem A [proved, given (FC′)].** For every ε > 0 there is C(ε) such that C(S,Σ) ≤ C(ε)e^{(κ_0+ε)|S||Σ|} for all pairs of finite unions of intervals with the following property: after the dilation to |S| = 1, |Σ| = T, all lengths, gaps and hulls of S lie in [T^{−2/5},T^{2/5}], those of Σ in T·[T^{−2/5},T^{2/5}].
*Proof.* T ≥ C(ε), otherwise (N). If at any time |S| or |Σ| has fallen below ε/(8C_0) of its original value, (N) finishes; otherwise a new normalization changes the range by a factor ≤ C/ε.
*One round*, range ≤ e^R, R ≤ (2/5)log T, ε′ ≤ 1/10. Lemma 7, Lemma 8: both sets lie in 4N_0 intervals of relative length ≤ Q. Lemma 9 for S, then for Σ, with c = ε′: growth ≤ 1+2ε′ up to the relative scale e^{−R_1}, R_1 = CN_0log(C/ε′)+C log Q. Replace S, Σ by S_h, Σ_{Th}, h = e^{−R_1}: the area grows by ≤ (1+2ε′)²; there are ≤ 2e^{R_1} components of relative length ≥ e^{−R_1}. (W) with the relative width h′ = e^{−3R_1}, for Σ and then for S: both sets may be restricted to intervals of relative length ≤ C/h′ at the cost C, and the measures grow by the factor ≤ 1+2e^{−2R_1}; short pieces at the ends are enlarged to relative length h′, gaps < h′ are filled. So the new range is ≤ e^{R′},
 (8.1) R′ ≤ (C log(R+2)/ε′)^C+C log(1/ε), cost ≤ 4ε′T+T^{1/2}, area ≤ (1+8ε′)·(old area).
*Rounds.* Number the rounds backwards; ε′_k = ε2^{−k−8} in the k-th round before the end. Let q_0 = R_*(ε) be large, and define q_{k+1} by q_k = (C log(q_{k+1}+2)/ε′_k)^C+C log(1/ε). For large R_* the q_k increase to ∞, faster than any iterated exponential of fixed order. Start with the first k with q_k ≥ R. After these (≤ C log log T) rounds the range is ≤ e^{R_*}, the total cost ≤ (ε/8)T+T^{2/3}, the area ≤ (1+ε/15)T. Both sets are unions of ≤ e^{2R_*+1} intervals, and (FC′) gives E ≤ (κ_0+ε/4)(1+ε/15)T+(ε/8)T+T^{2/3}+C(ε) ≤ (κ_0+ε)T+C′(ε), because κ_0/15+1/4+ε/60+1/8 < 0.77. ∎

# Part II (line M, verbatim from constructor_M.md, Section 5; [A2] = Part I of this file, constructor_C.md = Appendices B, C, Lemma T11 = Appendix D, Lemma 6, Corollary 8 = Appendix A)

## 5. All ranges of scales up to exp(T^{c_*}) [proved, given (FC′) and the texts quoted]
Quoted: [A2] = ASSEMBLY_2_B.md (Lemmas 1-5, Theorem 11 of line C, Theorem A); (W) = Lemma 5 and Corollary 6 of constructor_C.md. Notation of [A2], Section 0: S, Sigma finite unions of intervals, |S| = 1, |Sigma| = T, S_h = S+(-h/2,h/2), A(h) = |S_h|, h-clusters, n_S(h) = their number. In addition N_S(h) := A(h)/h, N*_Sigma(g) := |Sigma_g|/g; these functions are continuous and nonincreasing, and tend to 1. A(2h) <= A(h)+h n_S(h).
All lengths, gaps, hulls of S lie in [e^{-R},e^R], those of Sigma in T[e^{-R},e^R].
**Theorem 9.** (FC′) implies: there is an absolute c_* > 0 such that for every eps > 0 there is C(eps) with E(S,Sigma) <= (kappa_0+eps)T+C(eps) for all such pairs with R <= T^{c_*}.
*Constants.* c_7, eta from [A2]; eta <= 1/100, c := min(c_7,eta) (absolute; Corollary 6 of [A2] and Lemma 10 remain true for a smaller exponent). So eps' = c^4/4096 < eta. theta_4 = c/16, theta_{k-1} = (c/4)theta_k for k = 4,3,2; so 0 < theta_1 < theta_2 < theta_3 < theta_4, c theta_{k+1} = 4 theta_k. eps' = theta_1/4, eps_4 = eta eps'/8, eps_5 = eps_4, phi_* = T^{-eps_4}, c_* = min(eta,eps_4)/100. We may assume T >= C(eps), and e^R >= T^{c/8} (otherwise Theorem A of [A2] applies). L := R+log T <= 2T^{c_*}.
*Range of scales.* C_1 = 400/c; all dyadic h, D, l for S are taken in [e^{-C_1R},e^{C_1R}], all g, G for Sigma in T[e^{-C_1R},e^{C_1R}]; note T <= e^{8R/c}. The steps of Corollary 8 cut intervals at the ends of windows. Removals never increase |S_l|; so |S_l| <= 2 for l <= e^{-R} at all times, and the first inequality of (2.1) holds. For Sigma: |Sigma_{T/l}| <= 2T for l >= e^R, so N_Sigma(T/l) <= Cl <= CA(l). Hence S is cut only at multiples of a dyadic l >= e^{-R}/2, Sigma only at multiples of T/l >= Te^{-R}/2, and each set has <= Ce^{2R} components at all times. So the numbers of components of S and Sigma stay <= e^{C_1R/4}, and |S_h| <= |S|+e^{-C_1R/2} for h <= e^{-C_1R}. Nothing else is needed about short pieces: in Theorem 11 only the NUMBER of pieces and the ratios of the distances and hulls enter log t.

### 5.1 The count for clusters of moderate hull
**Lemma 10.** Let S' be a finite union of intervals, h > 0, A' = |S'_h|, n = A'/h >= C; Sigma' a finite union, j in L^2(S'), leak = int_{R minus Sigma'}|j^|^2. For all h-clusters K of S' with hull <= h n^{eta}, except some of total length <= C A' n^{-eta/2} (measured in S'_h),
 (5.1) log(int_K|j|^2/leak) <= C|S' n K|·|Sigma'+(-a,a)|·n^{1-c}+C l^4n^{4 eta}, a = C l^6n^{4 eta}/h, l = log t, t bounds the numbers of pieces, the ratios of lengths, h|Sigma'| and log(||j||^2/leak).
 For ALL h-clusters K: the same with n^{1-c}, n^{4 eta} replaced by n [Theorem 11 with t_k = 2^{-k}].
*Proof.* This is Section 4 and Corollary 6 of [A2]; there K is treated in the process as an interval that is short at every level. Let j_K = the smallest j with kappa s_j >= 4|hull K|; j_K <= eta log_2 n+C. *Process:* at the levels j < j_K do nothing; from level j_K on as in [A2]. At a level j >= j_K K is shorter than kappa s_j/4, so it is not one of the members of length >= s_j, the component G containing K is defined, and K is never swallowed. The options t_m are chosen at the beginning of each stretch from the current family (skipping levels only makes sets smaller). The current family depends on K only through j_K and sigma in {good,bad}^{levels >= j_K}.
 *Count:* for fixed j_K and sigma the proof of Lemma 4 of [A2] applies word for word (K_h lies in the gap G, because its neighbours are at distance >= h). Summation over the <= J values of j_K gives total length <= J·4A'n^{-eta} for the K with more than eta J bad levels among the levels >= j_K.
 *Distances:* for k < j_K put gamma_k = h; from j_K on as in Lemma 5 of [A2]. So t_min >= c 2^{-eta J-j_K}, 1/t_min <= C n^{4 eta} (J <= 2log_2n+1). The levels < j_K are one more bad run, at the beginning; it spoils no level before it. So in the sum of Lemma 5 only j_K <= eta J+C more levels are lost (they are not clean, and k_0 <= eta J+j_K+C), and theta((4K_1+8)eta J+2 eta J+...) <= Theta_0/4 remains true, as K_1 >= 16. Hence (4.2) holds, and the end of the proof of Corollary 6 is unchanged. QED

### 5.2 Windows
Let (S,Sigma) be a pair with |S| <= 1, |Sigma| <= T (not normalized) that satisfies (2.1) of [A2] for all dyadic l in the range with a constant M_0 <= T^{eps_4/10}; f in L^2(S) extremal, ||f|| = 1, delta = int_{R minus Sigma}|f^|^2 >= c_0e^{-C_0T}. Let h, D be dyadic with hT^{1/2} <= D <= hT^{1-6 eta}.
**Lemma 11.** For all h-clusters K of S with hull <= hT^{eta eps'}, except some of total length <= C T^{-eta eps'/2}A(h) (measured in S_h), there are numbers D_K with
 (5.2) D_K <= C M_0T·N_S(D)·(T^{eps'}+min(D/h,N_S(h))^{1-c})·|S n K|+T^{6 eta},
such that for every set 𝒦' of such clusters E(S,Sigma) <= E(S minus union of 𝒦',Sigma)+max_{𝒦'}D_K+C log T.
The same with S and Sigma exchanged: g, G dyadic, gT^{1/2} <= G <= gT^{1-6 eta}, clusters J of Sigma,
 (5.2') D_J <= C M_0·N*_Sigma(G)·(T^{eps'}+min(G/g,N*_Sigma(g))^{1-c})·|Sigma n J|+T^{6 eta}.
*Proof.* k = [C_0T]+3, B = 2ek/(pi D), windows w = intervals of a partition of length D/(ek^{1/2}) with centres c_w, phi_w(x) = (sin(pi B(x-c_w)/k)/(pi B(x-c_w)/k))^k. As in Lemma T11 of line T: phi_w^2 >= c on w, sum phi_w^2 <= CT^{1/2}, the sum of phi_w^2 over the w with |x-c_w| >= D is <= C T^{1/2}(2e)^{-2k} <= C e^{-2C_0T}, and phi_w^ lives on an interval of length B with centre 0.
 Let V run through a partition into intervals of length D, 𝒮_V = S n 3V (3V = the interval with the same centre and the threefold length), n_V = |(𝒮_V)_h|/h; n_V <= C min(D/h,N_S(h)). For w with c_w in V let j_w = f phi_w 1_{3V} in L^2(𝒮_V), Sigma^# = Sigma+[-B,B]. Off Sigma^# the transform of f phi_w is that of phi_w·(f^1_{R minus Sigma})^v, and |x-c_w| >= D off 3V; so
 sum_w leak_w <= 2 sum_w (||phi_w(f^1_{R minus Sigma})^v||^2+int_{|x-c_w|>=D}|f|^2phi_w^2) <= C T^{1/2}(delta+e^{-2C_0T}) <= C T^{1/2}delta, leak_w = int_{R minus Sigma^#}|j_w^|^2.
 An h-cluster K of S with hull <= D/4 that meets w (c_w in V) is an h-cluster of 𝒮_V, because K is contained in 3V (at most 3 intervals V occur for one K; K is called exceptional if it is exceptional for one of them); and int_{K n w}|f|^2 <= C int_K|j_w|^2. Which clusters are exceptional in Lemma 10 depends only on the geometry of 𝒮_V and h, not on j_w. For V with n_V >= T^{eps'} we apply Lemma 10 to 𝒮_V, Sigma^#, j_w for all w with c_w in V; hull <= hT^{eta eps'} <= h n_V^eta. The exceptional clusters of all these V have total length <= C sum_V|(𝒮_V)_h|T^{-eta eps'/2} <= C A(h)T^{-eta eps'/2}. For V with n_V < T^{eps'} we use the last statement of Lemma 10.
 l <= CL [log(||j_w||^2/leak_w) <= C_0|𝒮_V||Sigma^#|+C <= e^{CR}T^C]. So a <= C L^6(5T)^{4 eta}/h <= T/D [12c_*+4 eta < 6 eta-c_*; for n_V < T^{eps'}: a <= C L^6T^{eps'}/h <= T/D and C L^4n_V <= T^{6 eta}/2, because eps'+6c_* < 6 eta], and |Sigma^#+(-a,a)| <= |Sigma+[-CT/D,CT/D]| <= C(T/D)N_Sigma(T/D) <= C M_0(T/D)A(D) by (2.1), l = D. The additive terms are <= C L^4T^{4 eta}+C log T <= T^{6 eta}/2. This gives int_K|j_w|^2 <= e^{D_K}leak_w with (5.2).
 At most T clusters K meet one w. So sum_{K in 𝒦'}int_K|f|^2 <= C T e^{max D_K} sum_w leak_w <= T^Ce^{max D_K}delta, and E(S,Sigma) <= E(S minus union of 𝒦',Sigma)+max D_K+C log T as in [A2].
 For Sigma: the extremal function g_0 = f^ restricted to Sigma, normalized, has the same leak for the pair (Sigma,S); |S+[-CT/G,CT/G]| <= C A(T/G) <= C M_0N_Sigma(G) <= C M_0N*_Sigma(G), by the first inequality of (2.1). QED

### 5.3 The removal procedure
For dyadic h <= e^{2R} in the range and dyadic D in [hT^{1/2},hT^{1-6 eta}] put
 rho_S(h,D) = C M_0·N_S(D)/(phi_*N_S(h))·(T^{eps'}+min(D/h,N_S(h))^{1-c}); in the same way rho_Sigma(g,G) with N*_Sigma, g <= Te^{2R}.
*Rules.* (1) If (2.1) is violated for some dyadic l in the range, make a step of Corollary 8 (= Lemma 2 of [A2]). (2) If (2.1) holds, and there are h, D with n_S(h) >= phi_*N_S(h) and rho_S(h,D) <= T^{-eps_5}: at least half of the h-clusters have hull <= 2A(h)/n_S(h) <= 2h/phi_* <= hT^{eta eps'}; the exceptional ones of Lemma 11 are <= C T^{-eta eps'/2}N_S(h) <= n_S(h)/4 in number (each has length >= h in S_h). So a family of >= n_S(h)/4 clusters satisfies (5.2), and D_K <= rho_S(h,D)·n_S(h)T|S n K|+T^{6 eta}. Remove a part of this family according to Lemma 6 (N_k = n_S(h), c_1 = 1/4, rho = T^{-eps_5}). (3) The same for Sigma.
*Number of steps.* A step (2) removes >= n_S(h)/8 h-clusters, so A(h) decreases at least by the factor 1-phi_*/8; it never increases and lies in [h,2e^{2R}]. So there are <= C R^2T^{eps_4} steps (2), (3) and <= C R^2 steps (1); n <= T^{2c_*+2eps_4}, log(n+2) <= C log T. Lemma 6 is used with the a priori bound n = CR^2T^{eps_4} in the place of the number of steps; its proof uses n only as an upper bound. The proof of Corollary 8 is the same for all dyadic l in [e^{-C_1R},e^{C_1R}] and for scales of Sigma in T[e^{-R},e^R]: n <= C(C_1R+log T)^2, C_1 absolute.
*Cost.* By Corollary 8 with (eps/8) and M_0 = (C/eps)(log T)^2, and by Lemma 6: all steps together cost <= (eps/8)T+C T^{1-eps_5}log T+n·(T^{6 eta}+C log T) <= (eps/4)T.
If |S| < eps/(8C_0) or |Sigma| < eps T/(8C_0) at some time, (N) finishes. So the procedure ends with a pair, again called (S,Sigma), with w := eps/(8C_0) <= |S| <= 1, wT <= |Sigma| <= T, (2.1), and
 (FS) *if rho_S(h,D) <= T^{-eps_5} for some D, then n_S(h) < phi_*N_S(h), so A(2h) <= (1+phi_*)A(h)*; the same for Sigma.
As R phi_* -> 0: if h_1 < h_2 are dyadic in the range and n_S < phi_*N_S for all dyadic h in [h_1,h_2), then A(h_2) <= (1+o(1))A(h_1). (5.3)

### 5.4 From the coarsest scale downwards
H_k := sup{h : N_S(h) >= T^{theta_k}}, k = 1,...,4. So N_S(H_k) = T^{theta_k}, H_1 >= H_2 >= H_3 >= H_4, all H_k lie in the range [N_S(e^{2R}) <= 2; N_S(e^{-C_1R}) >= we^{C_1R} >= T^{theta_4}], and A(H_k) = H_kT^{theta_k} >= w.
**Lemma 12.** There is k in {1,2,3} with H_{k+1} >= H_kT^{-1/4}.
*Proof.* Otherwise H_4 <= H_1T^{-3/4}. By (2.1), for l in [H_4,H_1] |Sigma_{T/l}| lies between T N_S(l)/(C M_0) and C M_0T N_S(l). So |Sigma_{g_b}| >= T^{1+theta_1}/(C M_0) >= 16T for g_b = T/H_1, and |Sigma_g| <= C M_0T^{1+theta_4} for g <= g_bT^{3/4} <= T/H_4. If there were no dyadic g <= g_b with n_Sigma(g) >= phi_*N*_Sigma(g), (5.3) would give |Sigma_{g_b}| <= 3|Sigma_{Te^{-C_1R}}| <= 6T. Let g^- be the largest such g. By (5.3) |Sigma_{g^-}| >= |Sigma_{g_b}|/6 >= T. Let G be dyadic in [g^-T^{1/2},2g^-T^{1/2}]; |Sigma_G| <= C M_0T^{1+theta_4}, so N*_Sigma(G)/N*_Sigma(g^-) <= C M_0T^{theta_4-1/2}, and
 rho_Sigma(g^-,G) <= C M_0^2T^{theta_4+eps_4-1/2}(T^{eps'}+C T^{(1-c)/2}) <= T^{-c/4} <= T^{-eps_5}, because theta_4 = c/16. This contradicts (FS). QED
**Lemma 13.** With this k: n_S(h) < phi_*N_S(h) for all dyadic h in [e^{-C_1R},H_{k+1}/2].
*Proof.* (i) h >= 2H_kT^{-1+6 eta}·2. Take D dyadic, max(hT^{1/2},H_k) <= D <= 2max(hT^{1/2},H_k) <= hT^{1-6 eta}. N_S(D) <= T^{theta_k}, N := N_S(h) >= T^{theta_{k+1}}; rho_S(h,D) <= C M_0T^{theta_k+eps_4}(T^{eps'}N^{-1}+N^{-c}) <= C M_0(T^{theta_k+eps_4+eps'-theta_{k+1}}+T^{theta_k+eps_4-4theta_k}) <= T^{-theta_1} <= T^{-eps_5}. Use (FS).
(ii) h < 4H_kT^{-1+6 eta}. Then H_{k+1}/h >= T^{3/4-6 eta}/4 >= 8T^{1/2}. Induction from the larger to the smaller h: let the claim be true for all dyadic h' in (h,H_{k+1}/2]. D dyadic in [hT^{1/2},2hT^{1/2}]; D <= H_{k+1}/2. By (5.3) A(D) <= 2A(2h) <= 4A(h). So rho_S(h,D) <= 4C M_0(h/D)T^{eps_4}(T^{eps'}+C T^{(1-c)/2}) <= C M_0T^{eps_4-c/2} <= T^{-eps_5}. Use (FS). QED
*Consequence.* Let h_S be the largest dyadic number <= H_{k+1}/2. By (5.3) A(h_S) <= (1+o(1))A(e^{-C_1R}) <= (1+o(1))|S|+e^{-R}, and h_S >= H_{k+1}/4 >= (w/4)T^{-theta_4}. In the same way, with S and Sigma exchanged: there is g_Sigma >= (w/4)T^{1-theta_4} with |Sigma_{g_Sigma}| <= (1+o(1))|Sigma|+e^{-R}T.

### 5.5 Proof of Theorem 9
By (W), for S and Sigma: E(S,Sigma) <= E(S',Sigma')+C, S' = S_{h_S} n V, Sigma' = (Sigma n W)_{g_Sigma}, |V| <= C T/g_Sigma <= C_wT^{theta_4}, |W| <= C T/h_S <= C_wT^{1+theta_4}. S_{h_S} consists of intervals of length >= h_S; so S' and Sigma' have <= C_wT^{2theta_4} components, |S'| <= 1+o(1), |Sigma'| <= (1+o(1))T.
Let h' = T^{-c}. Enlarge the components of S' that are shorter than h' to the length h' and fill the gaps < h' afterwards; this adds <= C_wT^{2theta_4-c} = o(1) to |S'|. The same for Sigma' with Th'. Now all lengths, gaps and hulls lie in [T^{-c},C_wT^{theta_4}], resp. T times this interval. If |S'| < w or |Sigma'| < wT, (N) gives E <= (eps/4)T+C. Otherwise, after the normalization |S'| = 1, they lie in [T'^{-2/5},T'^{2/5}] (times T'), T' = |S'||Sigma'| <= (1+o(1))T, since c <= 1/10; Theorem A of [A2] gives E(S',Sigma') <= (kappa_0+eps/4)T'+C(eps). Together with the cost (eps/4)T of 5.3 this proves the theorem. QED
*What was used:* [A2] (with (FC′)), Theorem 11 of C, the count of T in the form of Lemma 10, Corollary 8, Lemma 6. No removal of clusters inside heavy windows is needed: at the coarsest scales there are only T^{theta_k} windows, and below them S is solid by induction.
*What is left:* R > T^{c_*}. The procedure needs about R^2 steps, each with an additive cost.

# Part III (line M, verbatim from constructor_M.md, Section 7; Corollary 6 of constructor_C.md = Appendix B). Checked line by line by B.

## 7. No condition on lengths and gaps: only the logarithm of the number of intervals counts [proved, given (FC′) and Theorem 9]
Quoted: Theorem 9; (N): E(S,Σ) ≤ C_0|S||Σ|+C_0; Corollary 6 of constructor_C.md: for S, Σ of finite positive measure and all h, g > 0 there are intervals V, W with
 (7.1) E(S,Σ) ≤ E(S_h∩V,(Σ∩W)_g)+2C_1, |W| ≤ C_1T_*/h, |V| ≤ C_1T'/g, for any T_* ≥ max(1,E(S,Σ)), T' ≥ max(1,E(S_h,Σ∩W)).
Here S_h = S+(−h/2,h/2). c_* is the constant of Theorem 9.

**Theorem 10.** Assume (FC′). For every ε ∈ (0,1] there is C(ε) such that the following holds. Let S, Σ be measurable, 0 < |S|, |Σ| < ∞, T = |S||Σ|, q := exp(−T^{c_*/2}), and
 (7.2) |S_h| ≤ (1+ε/20)|S| for h = q|S|, |Σ_g| ≤ (1+ε/20)|Σ| for g = q|Σ|.
Then E(S,Σ) ≤ (κ_0+ε)T+C(ε). [Nothing is assumed on the number of components, on their lengths, gaps, hulls.]
*Proof.* By scaling |S| = 1, |Σ| = T, and we may assume T ≥ C(ε) (otherwise (N)). Then h = q, g = qT. By (N) and (7.2) E(S,Σ) and E(S_h,Σ∩W) are ≤ C_0'T; so (7.1) holds with |V| ≤ C/q, |W| ≤ CT/q. If S_h∩V or Σ∩W is a null set, then E(S,Σ) ≤ 2C_1.
 *The sets.* S_h is open, its components have length ≥ h, so there are at most 2/h of them. V cuts at most two. Let S'' arise from S_h∩V as follows. First enlarge each of the at most two cut components shorter than h to the length h inside the component of S_h to which it belongs (this component has length ≥ h); no other component and no gap is changed. Then fill all gaps shorter than h². This adds at most 2h+(2/h+2)h² ≤ 6h. In the same way Σ'' ⊃ (Σ∩W)_g: its components have length ≥ g, there are at most 2T/g of them; fill the gaps shorter than g²/T; this adds at most 2g. So
 |S''| ≤ 1+ε/20+6q, |Σ''| ≤ (1+ε/20+2q)T, T'' := |S''||Σ''| ≤ (1+ε/8)T,
 all lengths, gaps and hulls of S'' lie in [q²,C/q], those of Σ'' in T[q²,C/q].
 *End.* E is monotone in both sets, so E(S,Σ) ≤ E(S'',Σ'')+2C_1. If T'' ≤ T/C_0, then (N) gives E(S,Σ) ≤ T+C ≤ κ_0T+C. Otherwise |S''| ≥ 1/(2C_0), |Σ''| ≥ T/(2C_0); after the normalization |S''| = 1, |Σ''| = T'' the lengths, gaps, hulls lie in [e^{−R},e^R], resp. T''[e^{−R},e^R], R = 3T^{c_*/2} ≤ (T'')^{c_*} for T ≥ C(ε). Theorem 9 with ε/4 gives E(S'',Σ'') ≤ (κ_0+ε/4)(1+ε/8)T+C(ε) ≤ (κ_0+ε)T+C(ε), because κ_0/8+1/4+ε/32 < 0.98. QED

**Corollary 11 (number of intervals).** Assume (FC′) (with any constants C(M,N,ε)). Then for all finite unions S, Σ of at most N intervals each
 E(S,Σ) ≤ (κ_0+ε)|S||Σ|+C(ε)(1+log N)^{K}, K = 2/c_* absolute.
*Proof.* |S_h| ≤ |S|+Nh, |Σ_g| ≤ |Σ|+Ng. So (7.2) holds if Nq ≤ ε/20, that is T^{c_*/2} ≥ log(20N/ε). Otherwise T < (log(20N/ε))^{K}, and (N) gives E ≤ C_0T+C_0 ≤ C(ε)(1+log N)^K. QED

**Corollary 12 (fixed sets, large dilation).** Assume (FC′). Let S, Σ be compact sets of positive measure (more generally: |S_h| → |S|, |Σ_h| → |Σ| as h → 0). Then limsup_{r→∞} E(S,rΣ)/(r|S||Σ|) ≤ κ_0.
*Proof.* T = r|S||Σ| → ∞, q → 0. |S_{q|S|}| → |S|; |(rΣ)_{qr|Σ|}| = r|Σ_{q|Σ|}|, and |Σ_{q|Σ|}| → |Σ|. So (7.2) holds for r ≥ r_0(S,Σ,ε). QED
The convergence is uniform on every class of sets with a common modulus: |S_{h|S|}| ≤ (1+ω(h))|S|, |Σ_{h|Σ|}| ≤ (1+ω(h))|Σ| with a fixed function ω(h) → 0; then E(S,Σ) ≤ (κ_0+ε)|S||Σ|+C(ε,ω).

*What is left for all measurable sets:* pairs for which one of the sets grows by a fixed factor already at the relative scale exp(−T^{c_*/2}); for finite unions this means more than exp(T^{c}) intervals.

## 10. What is not in this file
1. **κ_f = π**, that is (FC): lines A, D, E.
2. **All measurable sets with one constant C(ε).** By Theorem 10 only pairs are left in which S or Σ grows by a fixed factor already below the relative scale exp(−T^{c_*/2}). They are treated in C/all_sets_C.md, with Theorem 10 as a black box. The consequence κ* = κ_f, and classes of measurable sets with exponent π without any hypothesis: KAPPA_F_B.md.

# Appendix A (line M: accounting, two-sided localization; verbatim)

## 4. Many removal steps cost only a logarithm [proved]
A sequence of pairs (S_0,Sigma_0), (S_1,Sigma_1), ...; (S_{k+1},Sigma_{k+1}) arises from (S_k,Sigma_k) by removing a part of ONE of the two sets. |S_0| <= 1, |Sigma_0| <= T. The *cost* of step k is E(S_k,Sigma_k)-E(S_{k+1},Sigma_{k+1}). In every step the extremal function of the current pair is used, so nothing has to be known about contents after a removal.

**Lemma 6 (accounting).** Let n >= 1, 0 < c_1 <= 1, rho > 0, D_1 >= 0. Suppose that for each k < n there are a finite family 𝒦_0 of disjoint measurable subsets ("cells") of S_k and a number N_k with #𝒦_0 >= c_1N_k and
 (4.1) E(S_k,Sigma_k) <= E(S_k minus union of 𝒦', Sigma_k) + rho N_k T max_{K in 𝒦'}|K| + D_1 for EVERY part 𝒦' of 𝒦_0;
or the same for Sigma_k [cells J in Sigma_k, cost <= rho N_k max|J| + D_1]. Then in each step 𝒦' can be chosen with #𝒦' >= (c_1/2)N_k such that all n steps together cost at most
 (4.2) 40(rho/c_1)log_2(n+2)·T + nD_1.
*Proof.* C_3 = (8/c_1)log_2(n+2), I = [c_1C_3/4] >= 2log_2(n+2)-1. Step k for S, N = N_k: m_i = |union of 𝒦_i|, theta_i = C_3m_i/N, 𝒦_{i+1} = {K in 𝒦_i : |K| <= theta_i}. If m_i > 0, the number of K in 𝒦_i with |K| > theta_i is < m_i/theta_i = N/C_3. So for i <= I+1:
#𝒦_i >= c_1N-(I+1)N/C_3 >= c_1N(1-1/4-1/8) >= (c_1/2)N. (If m_i = 0, remove 𝒦_i at the cost D_1.)
(a) If m_{i+1} >= m_i/2 for some i < I, let 𝒦' = 𝒦_{i+1}. The cost is <= rho N T theta_i+D_1 = C_3rho m_iT+D_1 <= 2C_3rho T·m_{i+1}+D_1, and m_{i+1} is the measure that is REMOVED in this step.
(b) Otherwise m_I <= 2^{-I}m_0 <= 2(n+2)^{-2}; let 𝒦' = 𝒦_{I+1}. The cost is <= C_3rho m_IT+D_1 <= 2C_3rho(n+2)^{-2}T+D_1.
A point is removed only once. So the steps (a) for S cost together <= 2C_3rho T+(D_1 each), those for Sigma the same (|J| is measured by |Sigma_0| = T), the steps (b) <= 2nC_3rho(n+2)^{-2}T <= C_3rho T. QED

*Why this is not obvious.* One pass over all scales costs about rho T, and R passes may be necessary, because a pass lowers the covering numbers only by a constant factor. Adding the maxima gives R rho T. But if the masses of the cells of a family are comparable, the cost is proportional to the removed mass; and if they are not, the lower half of the cells is lighter than the average by a factor that is exponentially small in C_3.

**Lemma 7 (number of steps).** If h-clusters K_1,...,K_j of S are removed (maximal parts without gaps >= h), |S+[0,h]| decreases by at least jh; and |S+[0,h]| is monotone in S. So let every step at the scale h (h in a finite set H) remove at least c_2|S_k+[0,h]|/h h-clusters of the current set. Then there are at most
#H·(1+max_h c_2^{-1}log(|S_0+[0,h]|/h)) steps for S. If all lengths, gaps and hulls lie between e^{-R} and e^R and H = the dyadic h in [e^{-R},e^R], this is <= C(R+1)^2/c_2.
*Proof.* K_i+[0,h] is disjoint from the sets K+[0,h] of the other h-clusters and has measure >= h. The current value is >= h as long as S_k is not empty. QED

**Corollary 8 (two-sided localization with a logarithm).** Let |S| = 1, |Sigma| = T >= 2, all lengths, gaps and hulls between e^{-R} and e^R, R >= 1; 0 < eps <= 1. N_S(l) = number of the intervals [jl,(j+1)l) that meet S in positive measure. There are S' in S, Sigma' in Sigma (one of them may be empty) with
 E(S,Sigma) <= E(S',Sigma')+eps T+C R^2 log T
and for ALL dyadic l in [e^{-2R},e^{2R}], with M = (C/eps)(log(R+2)+loglog T)^2:
 (4.3) l N_{S'}(l) <= M·N_{Sigma'}(T/l), N_{Sigma'}(T/l) <= M·l N_{S'}(l).
*Proof.* Suppose the current pair violates the first inequality for some l; N = N_S(l), so |Sigma^{(l)}| <= C(T/l)N_Sigma(T/l) <= CTN/M, Sigma^{(l)} = Sigma+[-C_5T/l,C_5T/l]. By the proof of Lemma T11 of line T (thin points; only one scale is needed): removing any part of {x in S : |S cap (x-2l,x+2l)| <= theta} costs
<= C theta|Sigma^{(l)}|+C log T <= (C/M)N theta T+C log T. (4.4)
For a window W let s_W = |S cap W|, m_W = the maximum of s over W and its two neighbours on each side; x in W implies |S cap (x-2l,x+2l)| <= 5m_W. n = the number of steps, I = [4log_2(n+2)], theta_0 = 40(I+2)/N, theta_i = 2^{-i}theta_0, U_i = {W : 0 < s_W, m_W <= theta_i}, r_i = |S cap union of U_i|, C_3 = C I^2.
*Claim.* If r_i < theta_iN/C_3 for all i < I_1 (I_1 <= I), then #U_i >= 3N/4 for i <= I_1. Let s_W > 0, W not in U_i. A window W' at distance <= 2 windows has s_{W'} > theta_i. If s_{W'} > theta_0, or if theta_{j+1} < s_{W'} <= theta_j and m_{W'} <= theta_j (call W' fresh of level j < i), stop. Otherwise there is W'' at distance <= 2 from W' with a strictly smaller level, and so on. After at most i+1 steps we stop. So W lies at distance <= 2(i+2) from a window with s > theta_0 (at most 1/theta_0 = N/(40(I+2)) of them) or from a fresh window of a level j < i; the latter lie in U_j and have s > theta_j/2, so there are at most 2r_j/theta_j < 2N/C_3 per level.
Hence the number of these W is <= (4I+9)(N/(40(I+2))+2IN/C_3) <= N/4 for large C. This proves the claim.
If r_i >= theta_iN/C_3 for some i < I, take the smallest such i and remove S cap union of U_i; the cost is <= (C/M)N·5theta_iT+C log T <= (CC_3/M)T·r_i+C log T, r_i = the REMOVED measure. Otherwise remove S cap union of U_I: cost <= (C/M)·200(I+2)2^{-I}T+C log T. In both cases N_S(l) is divided by 4 at least.
The same for Sigma if the second inequality is violated. N_S(l), N_Sigma(T/l) never increase and are <= e^{CR}T^C, so n <= C(R+log T)^2 steps are possible, and as in Lemma 6 the total cost is <= (CI^2/M)T+C n log T. (If one set becomes empty, E = 0.) QED
[n log T <= C(R+log T)^2log T; for R <= T^{1/3} this is o(T).]

**Remark (what is needed of a gain).** Let the loud zone of at least half of the h-clusters K of S have measure <= rho_0(|S_h|/h)·C_2T, let h be a scale with n_S(h) >= phi|S_h|/h clusters. (4.1) holds with N = n_S(h), rho = C rho_0/phi, D_1 = C log(...). So all removals of this kind, at all scales with rate >= phi and as often as one likes, cost together <= C(rho_0/phi)log(R/phi)T+o(T), R <= T^c. A gain rho_0 <= c eps phi/log(R/phi) over the linear loss is sufficient; a gain 1/R is not necessary.

# Appendix B (line C: windows; verbatim)

**Lemma 5.** There is an absolute constant C_1 such that: S, Sigma of finite positive measure, T_* >= max(1,E(S,Sigma)), h > 0. Then there is an interval W, |W| <= C_1T_*/h, with E(S,Sigma) <= E(S_h,Sigma cap W)+C_1. The same with S and Sigma exchanged.
*Proof.* k = ceil(T_*)+2, sinc y = sin(pi y)/(pi y), psi_c(xi) = sinc(h(xi-c)/k)^k. psi_c is the Fourier transform of a function supported in an interval of length h with centre 0. Take the points c = c_w = j l, l = k^{1/2}/h, j in Z. (i) sum_c psi_c^2 >= c_0 > 0 on R: some c has |xi-c| <= l/2, so |h(xi-c)/k| <= k^{-1/2}/2 and psi_c^2 >= (1-pi^2/(24k))^{2k} >= c_0. (ii) sum_c psi_c^2 <= C: psi_c^2 <= exp(-pi^2h^2(xi-c)^2/(3k)) for |h(xi-c)/k| <= 1 (sin t/t <= e^{-t^2/6} for |t| <= pi), a Gauss sum with step l, and for |h(xi-c)/k| >= 1 psi_c^2 <= (pi h|xi-c|/k)^{-2k}, whose sum is <= C k^{1/2} pi^{-2k}. (iii) With R = 2ek/(pi h): the sum of psi_c^2 over the c with |xi-c| >= R is <= C k^{1/2}(2e)^{-2k} <= C e^{-T_*}.
Let f in L^2(S), ||f|| = 1, int_{R-Sigma}|F|^2 <= 2 delta, F = f^, delta = delta(S,Sigma) >= e^{-T_*}. The function f_c with the transform F psi_c lies in L^2(S_h). Let W_c = (c-R,c+R) and leak_c = int_{R-(Sigma cap W_c)}|F psi_c|^2 <= int_{R-Sigma}|F|^2psi_c^2 + int_{|xi-c|>=R}|F|^2psi_c^2. By (ii), (iii) sum_c leak_c <= 2C delta + C e^{-T_*} <= C' delta, by (i) sum_c ||f_c||^2 >= c_0. So ||f_c||^2 >= (c_0/C'delta) leak_c for some c with f_c not 0, that is delta(S_h,Sigma cap W_c) <= (C'/c_0)delta. QED

**Corollary 6.** For all h, g > 0 there are intervals V, W with E(S,Sigma) <= E(S_h cap V, (Sigma cap W)_g)+2C_1, |W| <= C_1T_*/h, |V| <= C_1T'/g, T_* >= max(1,E(S,Sigma)), T' >= max(1,E(S_h,Sigma cap W)).

# Appendix C (line C: the exponential flux count, Theorem 11; verbatim)

## 5. Blocks of all lengths at once: a gain that is exponential in the sum of the relative gaps [proved; written 21:00–21:40 PT]
**Setting.** S ⊂ ∪I, the I ("blocks") finitely many disjoint bounded intervals of lengths ≤ β with mutual distances ≥ h > 0. s_k = 2^kh; n ≥ 1 with β < s_{n+1} [ADDED 31 December 2026, after the audit: and n is the SMALLEST such number. If n were larger, the levels k with s_k > β would be empty, t_k = 1 would be allowed there, and Θ could be made as large as one likes. The proof uses this in Step 6 ("n minimal"), and Lemma 5 and Corollary 6 take this n]. γ_0 = h; for 1 ≤ k ≤ n let γ_k = t_ks_k be such that any two different blocks of lengths ≥ s_k have distance ≥ γ_k; we may assume h ≤ γ_k ≤ s_k, γ_k nondecreasing in k, so t_k ≥ 2^{−k}. t_min = min t_k.
 Σ = finite union of bounded intervals, f ∈ L²(S), ∫_{ℝ∖Σ}|f^|² = 1, ‖f‖² ≤ e^{2H_0}. ℓ = log t, t ≥ 2 so large that t bounds: H_0, the number of blocks, β/h, h/β, H/h if S ⊂ [−H,H], h|Σ|, the number of components of Σ. Then n ≤ 2ℓ, 1/t_min ≤ t. A, C, c: absolute constants.
**Theorem 11.** Let t̃_k = min_{i≥k}2^{(i−k)/4}t_i (1 ≤ k ≤ n), k_0 = ⌈log_2(1/t_min)⌉, Θ = Σ_{k_0≤k≤n}t̃_k, a = Aℓ^6t_min^{−1}/h. Then for every block I
 log∫_I|f|² ≤ C_0|S∩I|·|Σ+(−a,a)|·{1+Ce^{−c_6Θ}(1+β/h)}+Cℓ^4/t_min.
(For t_k = 2^{−k} this is Theorem T4 of line T up to a factor log. New is the factor e^{−c_6Θ}, whatever the numbers of blocks in the size classes are.)

**Step 1 (functions).** Constants, in this order: ℓ_1 = Aℓ, c′ = 2ℓ, κ = ℓ_1+4c′+10, κ_k = (n−k+1)κ, ϵ_k = γ_k/(16s_{k+1}), D_2 = max_k κ_k/ϵ_k+κ_0 ≤ Cℓ²/t_min, λ = 2D_2, r = AnD_2/h, Σ_i = Σ+(−ir,ir), Σ^+ = Σ_{n+4} (so a ≥ (n+4)r). F_I = (f1_I)^, F = f^ = ΣF_I. All norms are taken in L²(−r,r), g(ξ) stands for the function g(ξ+·). e(x) = e^{2πix}, Λ = |d/dξ|.
 m_k = log-norm of the vector (e(c_I·)F_I)_{|I|<s_{k+1}} (c_I = centre of I), M = m_n (all blocks), m_{−1} = −∞, m_k^+ = max(m_k,0). As e(c_I·)F_I has its spectrum in [−|I|/2,|I|/2]: Λm_k^+ ≤ πs_{k+1}; ΛM ≤ πs_{n+1}.
 𝓑_0 = all blocks, 𝓑_k = {|I| ≥ s_k}. For the i-th gap between neighbours in 𝓑_k let ζ_i be its centre, P_i, Q_i = the sums of the F_I, I ∈ 𝓑_k, to the left and to the right of ζ_i; u_k = (e(ζ_i·)P_i)_i, v_k = (e(ζ_i·)Q_i)_i, Γ_k = ½(log‖u_k‖+log‖v_k‖). Always Γ_k ≤ M^++c′.
 Call k *valid* at ξ if ξ ∉ Σ_2 and M(ξ) ≥ m_{k−1}^+(ξ)+ℓ_1.
 (5.1) If k is valid at ξ: |Γ_k−M| ≤ c′ and ΛΓ_k ≤ −¾πγ_k at ξ.
 *Proof.* P_i+Q_i = E := F−Σ_{|I|<s_k}F_I, ‖F‖ ≤ 1 as ξ ∉ Σ_2; so ‖E‖ ≤ 2te^{m_{k−1}^+} ≤ 2te^{−ℓ_1}e^M. Some I has ‖F_I‖ ≥ e^M/t; it is in 𝓑_k. F_I = P_i−P_{i−1} (P_0 = 0; for the last block F_I = E−P_{last}), so ‖u_k‖ ≥ e^M/(4t); v_k = −u_k+(e(ζ_i·)E)_i. [If 𝓑_k has only one element, F_I = E is a contradiction.] This gives the first claim. The spectrum of e(ζ_i·)P_i lies in [γ_k/2,∞), that of e(ζ_i·)Q_i in (−∞,−γ_k/2]; hence for y > 0 log‖u_k(ξ+iy)‖ ≤ P_y[log‖u_k‖](ξ)−πγ_ky, the same for v_k(ξ−iy). At y = 0:
  ∂_ylog‖u_k(ξ+iy)‖+∂_ylog‖v_k(ξ−iy)‖ ≤ −2ΛΓ_k(ξ)−2πγ_k. If v_k were = −u_k, the left side would be 0; in general it is ≥ −C(‖u_k′‖‖E‖‖u_k‖^{−2}+‖(e(ζ_i·)E)_i′‖‖u_k‖^{−1}) ≥ −t^{A_0}e^{−ℓ_1}/r ≥ −½πγ_k (A large), by Markov's inequality: if g is entire with ‖g‖ ≤ e^B on |z−ξ| ≤ 4r, then ‖g′‖ ≤ C(B²/r)(‖g‖+r^{1/2}e^{−B}) [Taylor polynomial of degree 8B]; here B ≤ t^{A}. ∎
**Step 2 (one function V).** X_k = (1−ϵ_k)Γ_k+ϵ_km_k^+. If k is valid: ΛX_k ≤ −(1−ϵ_k)¾πγ_k+ϵ_kπs_{k+1} ≤ −½πγ_k. Always X_k ≤ M^++c′−ϵ_k(M^+−m_k^+); if k is valid, X_k ≥ M−c′−ϵ_k(M−m_k^+).
 θ_k smooth, 0 ≤ θ_k ≤ 1, θ_k = 0 on Σ_{k+2}, = 1 off Σ_{k+3}, |Λθ_k| ≤ A/r. Y_k = X_k−c′−1+κ_kθ_k, V_0 = max{M,Y_0,…,Y_n}, V = (V_0−λ)^+. V is Lipschitz with compact support; V_0 ≤ M^++κ_0, so V(ξ) > 0 implies M(ξ) ≥ λ−κ_0 ≥ ℓ_1.
 (5.2) Let V(ξ) > 0. If V_0(ξ) = Y_k(ξ), then k is valid at ξ, ΛV(ξ) ≤ −¼πγ_k, and m_k^+(ξ) ≥ V_0(ξ)−D_2. Otherwise V_0(ξ) = M(ξ), ξ ∈ Σ^+ and ΛV(ξ) ≤ πs_{n+1}.
 *Proof.* Let V_0(ξ) = Y_k(ξ). Then θ_k(ξ) > 0 (otherwise Y_k ≤ M−1), so ξ ∉ Σ_{k+2} and θ_j(ξ) = 1 for j < k. Suppose k is not valid, and let k′ < k be the largest valid index (0 is valid). As k′+1 is not valid, m_{k′}^+ > M−ℓ_1, so Y_{k′} ≥ M−2c′−1−ℓ_1+κ_{k′} > M+κ_k ≥ Y_k, a contradiction. So k is valid, V ≥ Y_k−λ with equality at ξ, ΛV(ξ) ≤ ΛY_k(ξ) ≤ −½πγ_k+κ_kA/r ≤ −¼πγ_k. From M ≤ V_0 = Y_k ≤ M−ϵ_k(M−m_k^+)+κ_k we get M−m_k^+ ≤ κ_k/ϵ_k, and V_0 ≤ M+κ_0. If ξ ∉ Σ^+, all θ_j = 1; let k′ be the largest valid index; then m_{k′}^+ ≥ M−ℓ_1 (also if k′ = n), Y_{k′} > M; so V_0 ≠ M. ∎
**Step 3 (comparison functions).** X_t = Cauchy process (generator −Λ, jump density 1/(πx²)). For a bounded open D ⊂ ℝ: σ_D = exit time, u_D(ξ) = E_ξσ_D (Λu_D = 1 in D, u_D = 0 off D), G_Dκ(ξ) = E_ξ∫_0^{σ_D}κ(X_t)dt, P_Dg(ξ) = E_ξg(X_{σ_D}). u_D ≤ 2|D| [P_ξ(X_t ∈ D) ≤ |D|/(πt); so P_ξ(σ_D > mt_0) ≤ 2^{−m} for t_0 = 2|D|/π]. ∫_Du_Dκ = ∫_DG_Dκ.
 For ξ ∉ Σ^+, V(ξ) > 0 let k*(ξ) = min{k : V_0(ξ) = Y_k(ξ)}. L_k = |{ξ ∉ Σ^+ : V > 0, k* = k}|, g_0 = ¼πγ_{k*} on {V > 0}∖Σ^+, g_0 = 0 elsewhere.
 For 0 ≤ j ≤ n: D_j = Σ^+∪{V > 0, k* > j} (up to finitely many points a finite union of open intervals: V_0, Y_k are piecewise real analytic if the θ_k are chosen so), E_j = ℝ∖D_j. D_n = Σ^+ ⊂ D_{n−1} ⊂ … ⊂ D_0, and |D_i| = |Σ^+|+Σ_{k>i}L_k.
 g_j := (m_j^++D_2−λ)^+. Then Λg_j ≤ πs_{j+1}, g_j ≤ V+D_2 on ℝ, and V ≤ g_j on E_j [(5.2): m_j^+ ≥ m_{k*}^+ ≥ V_0−D_2 there]. g_j has compact support as λ > D_2.
 w_j := g_j on E_j, w_j := P_{D_j}g_j+πs_{j+1}u_{D_j} in D_j. By the maximum principle w_j ≥ g_j, hence Λw_j ≤ πs_{j+1} on ℝ.
 (5.3) V−w_j ≤ 0 on E_j, V−w_j ≤ Σ_{i=j}^nπs_{i+2}u_{D_i}+nD_2 on D_j.
 *Proof.* w_{i+1} ≤ w_i+πs_{i+2}u_{D_i}+D_2 on ℝ: on E_i ⊂ E_{i+1} we have w_{i+1} = g_{i+1} ≤ V+D_2 ≤ g_i+D_2 = w_i+D_2; in D_i Λ(w_{i+1}−w_i−πs_{i+2}u_{D_i}) ≤ πs_{i+2}−πs_{i+1}−πs_{i+2} < 0; maximum principle. In the same way V ≤ w_n+πs_{n+1}u_{D_n}, as ΛV ≤ πs_{n+1} on D_n = Σ^+. Add up. ∎
 V_j := max(V,w_j^−), w_j^− := P_{D_j}g_j−D_2 in D_j, g_j−D_2 on E_j. So V_j = V on E_j, V_j ≥ V, w_j−V_j ≤ πs_{j+1}u_{D_j}+D_2, and V_j−w_j satisfies (5.3). ΛV_j ≤ ΛV ≤ −g_0 on E_j [≤ 0 where V = 0]; in D_j∖Σ^+ ΛV ≤ 0 and Λw_j^− = 0, so ΛV_j ≤ 0. V_j ≥ 0 has compact support, ∫ΛV_j = 0.

**Step 4 (type × area).** (5.4) ∫_{E_j}g_0dξ ≤ C_3Σ_{i=j}^n2^{−(i−j)/2}s_i|D_i|, 0 ≤ j ≤ n.
 *Proof.* q = nD_2/s_j (≤ r), τ_i = τ_02^{−(i−j)/2} for i ≥ j (τ_0 a small absolute constant), N_i = {ξ : |D_i∩(ξ−ρ,ξ+ρ)| ≥ 2τ_iρ for some ρ ≥ q}, 𝒩 = ∪_{i≥j}(N_i+(−q,q)). Σ^+ ⊂ N_i, as its components are longer than q. N_i+(−4q,4q) ⊂ {ξ : maximal function of 1_{D_i} ≥ τ_i/5}, so |𝒩+(−3q,3q)| ≤ CΣ_{i≥j}|D_i|/τ_i. ψ = (indicator of 𝒩+(−q,q)) ∗ φ_q, φ_q ≥ 0 smooth, support in (−q,q), ∫φ_q = 1. So ψ = 1 on 𝒩, |Λψ| ≤ C/q, ∫ψ ≤ CΣ|D_i|/τ_i, and ∫|Λψ| ≤ (C/q)Σ_{i≥j}|D_i|/τ_i [an interval w of length l ≥ 2q contributes ≤ C(1+log(l/q)) ≤ Cl/q].
 *Claim:* ∫u_{D_i}|Λψ| ≤ Cτ_i|D_i| for i ≥ j. Let D = D_i, x ∈ D, d(x) = dist(x,ℝ∖N_i), ϱ(x) = ½max(d(x),q). Then |Λψ(x)| ≤ C/ϱ(x) [if d(x) ≥ q, ψ = 1 on (x−d,x+d)], and |D∩B(x,ϱ(x))| ≤ Cτ_iϱ(x) [there are points e ∉ N_i with |x−e| ↓ d(x), and |D∩B(e,ρ)| ≤ 2τ_iρ for all ρ ≥ q; B(x,ϱ) ⊂ B(e,(3/2)max(d,q)+)]. Let the process start at x and let σ be the exit time of D∩B(x,ϱ(x)). E_xσ ≤ Cτ_iϱ(x); before σ |Λψ(X_t)| ≤ 2C/ϱ(x), as ϱ is ½-Lipschitz; and P_x(|X_σ−x| ≥ ϱ(x)) ≤ (C/ϱ(x))E_xσ ≤ Cτ_i (Dynkin's formula for a smooth cut-off function). If |X_σ−x| < ϱ(x), the process has left D. So ν := sup_DG_D|Λψ| ≤ Cτ_i+Cτ_iν, ν ≤ 2Cτ_i, and ∫u_D|Λψ| = ∫_DG_D|Λψ| ≤ ν|D|.
 Now 1−ψ = 0 on Σ^+, so by Step 3
  ∫_{E_j}g_0(1−ψ) ≤ −∫ΛV_j(1−ψ) = ∫V_jΛψ = ∫w_jΛψ+∫(V_j−w_j)Λψ
   ≤ πs_{j+1}∫ψ+Σ_{i≥j}πs_{i+2}∫u_{D_i}|Λψ|+πs_{j+1}∫u_{D_j}|Λψ|+2nD_2∫|Λψ| ≤ CΣ_{i≥j}(s_j/τ_i+s_iτ_i)|D_i|.
 On E_j g_0 ≤ ¼πγ_j ≤ s_j, so ∫_{E_j}g_0ψ ≤ s_j∫ψ. As s_j/τ_i = 2^{−(i−j)/2}s_i/τ_0, (5.4) follows. ∎

**Step 5 (decay).** t̂_k = t_k for 0 ≤ k ≤ k_0 (t_0 = 1), t̂_k = t̃_k ≤ t_k for k_0 < k ≤ n, t̂_{n+1} = 1; y_k = s_kL_k (0 ≤ k ≤ n), y_{n+1} = s_{n+1}|Σ^+|; a_j = Σ_{k≤j}t̂_ky_k. As ∫_{E_j}g_0 = ¼πΣ_{k≤j}γ_kL_k and |D_i| = |Σ^+|+Σ_{k>i}L_k, (5.4) and Σ_{i<k}2^{−(i−j)/2}s_i ≤ C2^{−(k−j)/2}s_k give
 (5.5) a_j ≤ C_4Σ_{k=j+1}^{n+1}2^{−(k−j)/2}y_k, 0 ≤ j ≤ n.
 Let k_0 ≤ j ≤ n (we may assume k_0 ≥ 1). For k > j: 1/t̂_k ≤ 2^{(k−j)/4}/t̃_j by the definition of t̃. So with x = 2^{−1/4}, a_i := a_{n+1} for i > n+1, b_j := (1−x)Σ_{i≥j}x^{i−j}a_i:
  t̃_ja_j ≤ C_4Σ_{k>j}x^{k−j}(a_k−a_{k−1}) = C_4(b_j−a_j).
 As b_j = (1−x)a_j+xb_{j+1}, this gives b_j ≤ e^{−c_6t̃_j}b_{j+1} (0 < c_6 ≤ ¼). b_{n+1} = a_{n+1} = a_n+y_{n+1} ≤ Cy_{n+1} by (5.5), and a_j ≤ b_j. So
 (5.6) a_j ≤ C exp(−c_6Σ_{i=j}^nt̃_i)·s_{n+1}|Σ^+|, k_0 ≤ j ≤ n.
**Step 6 (end).** For k ≤ k_0 t_ks_k ≥ h; so hΣ_{k≤k_0}L_k ≤ a_{k_0}. For k > k_0 t̃_k ≥ t_min ≥ 2^{−k_0}, so L_k ≤ a_k/(t̃_ks_k) ≤ 2^{−(k−k_0)}a_k/h, and a_k ≤ C e^{c_6(k−k_0)}e^{−c_6Θ}s_{n+1}|Σ^+|. Together, with Ω = Σ^+∪{V > 0} and n minimal (s_{n+1} ≤ 2β+2h):
 (5.7) |Ω| ≤ |Σ^+|·(1+Ce^{−c_6Θ}(1+β/h)).
 Off Ω we have M ≤ V_0 ≤ λ, so ‖F_I‖_{L²(ξ−r,ξ+r)} ≤ e^λ for all blocks I and ξ ∉ Ω. Let μ ∈ C^∞, 0 ≤ μ ≤ 1, μ = 1 on I, μ = 0 at distance ≥ h/3 from I, |μ^{(m)}| ≤ (Am²/h)^m for all m, and k = μ^. Then |k(s)| ≤ Ah·exp(−c(h|s|)^{1/2}) for |s| ≥ 1/h. The other blocks have distance ≥ h from I, so F_I = F∗k. The part F1_{ℝ∖Σ} contributes ≤ 1 to ‖F_I‖_2. The part F1_Σ contributes ≤ e^{H_0}∫_{|s|≥ϱ}|k| ≤ 1 to the L² norm on {dist(ξ,Σ) ≥ ϱ}, ϱ = A(H_0+1)²/h. The set {dist(ξ,Σ) < ϱ}∖Ω is covered by ≤ t^C intervals (ξ−r,ξ+r) with ξ ∉ Ω. So ∫_{ℝ∖Ω}|F_I|² ≤ 8+t^Ce^{2λ}. (N) for the pair (S∩I,Ω): ∫_I|f|² ≤ e^{C_0|S∩I||Ω|+C}∫_{ℝ∖Ω}|F_I|². ∎
**Remarks.** (a) Nothing is assumed about the numbers of blocks in the size classes, about their order, or about Σ. (b) The three inputs are only: V is within D_2 of a function of type s_{j+1} off D_j; the loss of V is ≥ ¼πγ_k where the size s_k rules; and the process leaves a set D inside the region where D is not thin (probability ≥ 1−Cτ).

# Appendix D (line T: thin points; verbatim)

**Lemma T11.** There are absolute constants C_5, C such that: let |S| = 1, |Σ| = T ≥ 2, ℛ a finite set of positive numbers, D ≥ 1. For R ∈ ℛ let Σ^{(R)} = Σ+[−C_5T/R,C_5T/R] and
 S_thin = {x ∈ S : |S∩(x−2R,x+2R)|·|Σ^{(R)}| ≤ D for some R ∈ ℛ}.
Then E(S,Σ) ≤ E(S∖S_thin,Σ)+C D+C log T+2log(1+#ℛ). The same with S and Σ exchanged.
*Proof.* Let F ∈ PW_Σ, ‖F‖ = 1, δ = ∫_{ℝ∖S}|F|²; by (N) δ ≥ c_0e^{−C_0T}. Fix R ∈ ℛ; k = ⌈C_0T⌉+2, B = 2ek/(πR), φ_w(x) = (sin(πB(x−c_w)/k)/(πB(x−c_w)/k))^k, where the w form a partition of ℝ into intervals of length ℓ = 2k^{1/2}/(πB) = R/(ek^{1/2}) with centres c_w. The spectrum of φ_w lies in an interval of length B centred at 0. On w the argument has modulus ≤ k^{−1/2}, so φ_w² ≥ c > 0 there. For |x−c_w| ≥ R: φ_w² ≤ (k/(πB|x−c_w|))^{2k} = (2e)^{−2k}(R/|x−c_w|)^{2k}. Hence Σ_wφ_w² ≤ Ck^{1/2} and Σ_wφ_w²1_{|x−c_w|≥R} ≤ Ck^{1/2}e^{−2C_0T}. If w contains a point x ∈ S that is thin for R, then (c_w−R,c_w+R) ⊂ (x−2R,x+2R) (ℓ ≤ R), and Fφ_w has its spectrum in Σ+[−B/2,B/2] ⊂ Σ^{(R)}, if C_5 is large. (N) for the pair (S∩(c_w−R,c_w+R),Σ^{(R)}) gives
 c∫_w|F|² ≤ c_0^{−1}e^{C_0D}(∫_{ℝ∖S}|F|²φ_w²+∫_{|x−c_w|≥R}|F|²φ_w²).
Sum over these w: ∫_{thin for R}|F|² ≤ CT^{1/2}e^{C_0D}(δ+e^{−2C_0T}) ≤ C′T^{1/2}e^{C_0D}δ. Sum over R ∈ ℛ, and use Section 0: removing parts with ∫|F|² ≤ e^{D′}δ costs ≤ D′+C. ∎

# Appendix E (line B: the ghost lemma; verbatim from uniformity.md, Section 8)

## 8. Removal of short pieces: a tool for sets with many pieces in BOTH sets
A, A_0, A_1, …: absolute constants. Λ = |d/dξ|, u_Ω, (3), (4) as in Part V of constructor_B.md: (3) if 𝐠 is the transform of a (vector) function supported in [α,β], then ∂_ylog‖𝐠‖ ≤ −Λlog‖𝐠‖+2πβ, −∂_ylog‖𝐠‖ ≤ −Λlog‖𝐠‖−2πα on ℝ; (4) maximum principle; u_Ω ≤ |Ω|/2.

**Lemma R [proved, unconditional].** Let L_1,…,L_p,J_1,…,J_q be bounded intervals with mutual distances ≥ h > 0, |L_i| ≤ b, |J_i| ≤ b′ ≤ b, m = p+q ≥ 1; Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. For every f ∈ L²(∪L_i∪∪J_i)
 (8.1) ∫_{∪J_i}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = πb′(1+2b/h)(W+A_0N log(m+1)/h)+A_0log t, t = 2+m+N+(b+h)W+b/h.
*Proof.* This is the method of Part VI of constructor_B.md (Theorem 11) with η = ¼ and with explicit constants. Let ∫_{ℝ∖Σ^♯}|f^|² = 1, ‖f‖² = e^E; E ≤ At² by (N). S_1,…,S_m: the intervals from left to right, F_k = (f1_{S_k})^, F = ΣF_k. r = A_1log(m+1)/h, Σ_i = Σ^♯+(−ir,ir), so |Σ_i| ≤ W+2iNr; ‖G(ξ)‖ = norm of G(ξ+·) in L²(−r,r).
(a) *Distant groups.* Cut the family at all gaps > g_0 = A_2(E+1)²/r. As in Step B there (its constants do not depend on the number of intervals), ∫_{ξ−2r}^{ξ+2r}|F^𝒢|² ≤ 4 for ξ ∉ Σ_3 and every group 𝒢. Fix a group, call its intervals again S_1,…,S_{m′}, 𝐅 = F^𝒢; hull ⊂ [−H,H], H ≤ m(b+g_0), Hr ≤ At^A.
(b) *Ghosts.* Let m′ ≥ 2. d_k = centre of S_k, c_j = centre of the j-th gap, G_j = F_1+…+F_j, H_j = 𝐅−G_j, e_c(ξ) = e^{2πicξ}, Φ = log‖(e_{d_k}F_k)_k‖, γ = log‖u‖, χ = log‖w‖, u = (e_{c_j}G_j)_j, w = (e_{c_j}H_j)_j, Γ = ½(γ+χ). On ℝ: ΛΦ ≤ πb, ∂_yγ ≤ −Λγ−πh, −∂_yχ ≤ −Λχ−πh, Γ ≤ Φ+log m.
Off Σ_3 we have w = −u+g, ‖g‖ ≤ 2√m. Let K = A_3√m(E+1+Hr+log(m+1))²(1+1/(rh)); log K ≤ A log t. If ‖u(ξ)‖ ≥ K, then |∂_yγ−∂_yχ| ≤ (π/2)h (Step D: ‖u′‖ ≤ An²r^{−1}‖u‖ with n ≤ A(E+1+Hr+log(m+1)), ‖g′‖ ≤ A√m(E+1+Hr)/r), so ΛΓ ≤ −¾πh, and Φ ≤ Γ+2. If ‖u(ξ)‖ < K, then Φ, Γ ≤ log K+1.
Let θ be smooth, θ = 0 on Σ_3, θ = 1 off Σ_4, |Λθ| ≤ A_4/r; κ = log m+2, λ = log K+κ+2, V_0 = max(Φ,Γ−log m+κθ), V = (V_0−λ)^+, B′ = {V > 0}∖Σ_4. As κA_4/r ≤ (π/4)h for large A_1, ΛV ≤ πb1_{Σ_4}−(π/2)h1_{B′} a.e. (Step E). ∫ΛV = 0 gives |B′| ≤ 2b|Σ_4|/h.
So there is a finite union Ω of open intervals with |Ω| ≤ (1+2b/h)|Σ_4| and Φ ≤ λ+1 off Ω. For v = log‖(e_{d_k}F_k)_{k : S_k is one of the J_i}‖ we have Λv ≤ πb′ and v ≤ Φ, so by (4)
 (8.2) v ≤ λ+1+(π/2)b′(1+2b/h)|Σ_4| on ℝ. For m′ = 1 this follows from (4) on Σ_3.
(c) *L² norm on ℝ.* Let F_J = (f1_{∪J_i})^. μ ∈ C^∞, 0 ≤ μ ≤ 1, μ = 1 on ∪J_i, μ = 0 on ∪L_i and at distance ≥ h/3 from ∪J_i, |μ^{(n)}| ≤ (An²/h)^n. Then F_J = F∗k, k = μ^, |k(s)| ≤ Amh·exp(−a(h|s|)^{1/2}) for |s| ≥ 1/h (as in Step B; μ′ lives on at most 2m intervals of length ≤ h).
The part F1_{ℝ∖Σ^♯} contributes at most 1 to the L² norm of F_J; the part F1_{Σ^♯} contributes at most e^{E/2}∫_{|s|≥ϱ}|k| ≤ 1 on the set {dist(ξ,Σ^♯) ≥ ϱ}, ϱ = A_5(E+1+log(m+1))²/h. The set {dist(ξ,Σ^♯) < ϱ} is covered by At^A intervals of length 2r. There are at most m groups. With (8.2): ∫_ℝ|F_J|² ≤ 4+At^A exp(2λ+2+πb′(1+2b/h)|Σ_4|). Since |Σ_4| ≤ W+8Nr, this is (8.1). ∎

*Used in Lemma 9 only:* part (b), that is, the function Φ, its bound off a finite union Ω of intervals with |Ω| ≤ (1+2b/h)|Σ_4|, and the maximum principle.
The facts (3), (4) and the Steps B, C, D, E quoted there are in Appendix F.

# Appendix F (line B: the steps quoted in Appendix E; verbatim from abn-exponent-2/B/constructor_B.md)

*From Part V.*
**Step 1 (one function on the line).** Λu(ξ) = (1/π)PV∫(u(ξ)−u(t))(ξ−t)^{−2}dt (= |d/dξ|; −Λ generates the Cauchy process).
*Claim.* Let 𝐠 be an entire function with values in a Hilbert space such that ⟨𝐠,e⟩ is, for every e, the Fourier transform of an integrable function (or a finite measure) supported in [a,b]; 𝐠 ≠ 0 on ℝ, φ = log‖𝐠‖. Then on ℝ
   (3)  ∂_yφ ≤ −Λφ+2πb,  −∂_yφ ≤ −Λφ−2πa,  hence Λφ ≤ π(b−a).
*Proof.* ⟨𝐠(z),e⟩e^{2πibz} is bounded and analytic in ℂ_+; so log|⟨𝐠(z),e⟩| ≤ P_y[log|⟨𝐠,e⟩|](ξ)+2πby ≤ P_y[φ](ξ)+2πby (P_y the Poisson integral; also ∫|φ|(1+t²)^{−1}dt < ∞). Take the supremum over ‖e‖ = 1: φ(ξ+iy) ≤ P_y[φ](ξ)+2πby, with equality for y = 0. Since (P_y[φ](ξ)−φ(ξ))/y → −Λφ(ξ), the first inequality follows;
the second one in the same way in ℂ_−, with e^{2πiaz}. Add them. ∎
**Step 2 (potential theory of Λ; Ω ⊂ ℝ bounded, open, finitely many components).** u_Ω: continuous, 0 off Ω, Λu_Ω = 1 in Ω (mean exit time of the Cauchy process). G_Ω ≥ 0: Green function of Λ in Ω.
(4) *Maximum principle.* Let v be continuous on ℝ, limsup_{|ξ|→∞}v ≤ 0, v ≤ 0 off Ω, v ∈ C² in Ω and Λv ≤ 0 in Ω. Then v ≤ 0. [At a positive maximum, which lies in Ω, Λv > 0.]
*From Part VI* (S = S_1∪…∪S_q ⊂ q intervals of lengths ≤ b with mutual distances ≥ h, Σ a union of N intervals; in Appendix E the same steps are used with explicit constants and with η = ¼; Σ^♯ there is Σ here).
**Step A (preparations).** W = |Σ|, t = 1+bW. If bW ≤ A(q,η,τ) use (N); so let bW ≥ A(q,η,τ) ≥ 1, chosen below; η ≤ ¼. By (Red) Σ is a union of N = N(q,η) intervals. S = S_1∪…∪S_q from left to right. f extremal, F = f^ = ΣF_k, F_k = (f1_{S_k})^, ∫_{Σ^c}|F|² = 1, ‖f‖² = e^E, E ≤ C_qt by (N).
r = ηW/(16N), Σ_i = Σ+(−ir,ir), |Σ_i| ≤ (1+η)W for i ≤ 8. For functions G put G(z) := G(z+·) ∈ L²(−r,r), ‖G(z)‖ the norm there. M = max{0, log‖F_k(ξ)‖ : k ≤ q, ξ ∈ clos Σ_3}. As in (2): E ≤ 2M+C(q,η).
**Step B (very distant groups decouple).** Let g_0 = A_1C_q²t²/r. Cut the family S_1,…,S_q at all gaps > g_0 into groups. For a group 𝒢 let F^𝒢 = Σ_{k∈𝒢}F_k. *Claim:* ∫_{ξ−2r}^{ξ+2r}|F^𝒢|² ≤ 4 for ξ ∉ Σ_3.
*Proof.* Take μ ∈ C^∞(ℝ), 0 ≤ μ ≤ 1, μ = 1 on the hull of 𝒢, μ = 0 at distance ≥ g_0 from it, |μ^{(n)}| ≤ (A_2n²/g_0)^n (n ≥ 1). Then F^𝒢 = F∗k, k = μ^, and |2πs|^n|k(s)| ≤ ∫|μ^{(n)}| ≤ 2g_0(A_2n²/g_0)^n; with n ~ (g_0|s|/A_2)^{1/2}: |k(s)| ≤ Ag_0exp(−a(g_0|s|)^{1/2}) for |s| ≥ r.
Split F = F1_{I}+F1_{I^c}, I = (ξ−3r,ξ+3r), I∩Σ = ∅. ‖(F1_I)∗k‖_2 ≤ ‖F1_I‖_2 ≤ 1, and on (ξ−2r,ξ+2r) the other part is ≤ e^{E/2}‖k1_{|s|≥r}‖_2, so its L² norm there is ≤ Ae^{E/2}(g_0r)^{1/2}e^{−a(g_0r)^{1/2}/2} ≤ 1. ∎
Choose the group in which M is attained; drop the F_k that vanish identically; call its intervals again S_1,…,S_p, S_k = [α_k,β_k], p ≤ q, and 𝐅 = F_1+…+F_p. Gaps h_j = α_{j+1}−β_j ≥ h; hull length H ≤ C_q(b+t²/r) ≤ C_qt²/r (since br ≤ t); translate so that the hull lies in [−H,H].
If p = 1, then ‖F_1‖ ≤ 2 off Σ_3 and M ≤ log 2+πb|Σ_3|/2 by Steps 1, 2 of Part V. Let p ≥ 2.
**Step C (three functions).** d_k = centre of S_k, c_j = (β_j+α_{j+1})/2 = centre of the j-th gap, e_c(ξ) = e^{2πicξ}. G_j = F_1+…+F_j, H_j = F_{j+1}+…+F_p, 1 ≤ j ≤ p−1; G_j+H_j = 𝐅.
   Φ = log‖(e_{d_k}F_k)_{k≤p}‖, γ = log‖u‖, χ = log‖w‖, u = (e_{c_j}G_j)_{j<p}, w = (e_{c_j}H_j)_{j<p}   (norms in L²(−r,r;ℂ^p), L²(−r,r;ℂ^{p−1})), Γ = ½(γ+χ).
On ℝ the factors e_c have modulus 1: e^{2Φ} = Σ‖F_k‖², e^{2γ} = Σ‖G_j‖², e^{2χ} = Σ‖H_j‖². These functions are real analytic near ℝ and → −∞ at ±∞. e_{d_k}F_k has spectrum in [−b/2,b/2], e_{c_j}G_j in (−∞,−h_j/2] ⊂ (−∞,−h/2], e_{c_j}H_j in [h/2,∞). By (3) of Part V, on ℝ
   (12)  ΛΦ ≤ πb;      (13)  ∂_yγ ≤ −Λγ−πh,  −∂_yχ ≤ −Λχ−πh.
(14) Γ ≤ Φ+log q on ℝ, because Σ_j‖G_j‖² ≤ Σ_jjΣ_{k≤j}‖F_k‖² ≤ q²e^{2Φ}, and the same for H_j.
**Step D (off Σ).** Let K = C_qt⁴/(ηrh)+4√q+4 with a large C_q; rh ≥ ητbW/(16N), so log K ≤ 4log t+C(q,η,τ). For ξ ∉ Σ_3 with ‖u(ξ)‖ ≥ K:
   (15)  ΛΓ ≤ −π(1−η)h;      (16)  Φ ≤ Γ+2.      For ξ ∉ Σ_3 with ‖u(ξ)‖ < K: (17)  Φ ≤ log K+1, Γ ≤ log K+1.
*Proof.* Off Σ_3: w = −u+g, g = (e_{c_j}𝐅)_j, ‖g‖ ≤ 2√q. (16), (17): F_k = G_k−G_{k−1} (G_0 = 0, G_p = 𝐅) gives Σ‖F_k‖² ≤ 4‖u‖²+8, and |‖w‖−‖u‖| ≤ 2√q. (15): by (13) it is enough to show |∂_yγ−∂_yχ| ≤ 2πηh. As in Step 3 of Part V: ∂_yγ = −Im⟨u′,u⟩/‖u‖², ⟨w′,w⟩ = ⟨u′,u⟩−⟨u′,g⟩+⟨g′,w⟩, hence
|∂_yγ−∂_yχ| ≤ 20√q‖u′‖/‖u‖²+2‖g′‖/‖u‖. (i) ‖𝐅′(ξ)‖ ≤ A(t+Hr)C_q/r (interior estimate, the window of 𝐅 is 2r), so ‖g′‖ ≤ C_q(H+(t+Hr)/r). (ii) ‖u′‖ ≤ C_q(t+Hr)²r^{−1}‖u‖ (Taylor polynomials of degree ≤ C_q(t+Hr) and Markov's inequality; |x−c_j| ≤ 2H on the hull). As Hr ≤ C_qt², both give ≤ C_qt⁴/(rK) ≤ 2πηh. ∎
**Step E (gluing).** Let θ ∈ C^∞(ℝ), 0 ≤ θ ≤ 1, θ = 0 on Σ_3, θ = 1 off Σ_4, |θ′| ≤ A/r, |θ″| ≤ A/r²; then |Λθ| ≤ A_4/r. Put κ = log q+2, λ = log K+κ+2,
   V_0 = max(Φ, Γ−log q+κθ),   V = (V_0−λ)^+,   B′ = {V > 0}∖Σ_4.
*Claim:* (18)  ΛV ≤ πb1_{Σ_4}−π(1−2η)h1_{B′} almost everywhere; hence (19)  |B′| ≤ b|Σ_4|/((1−2η)h).
*Proof.* V is Lipschitz with compact support. If V(ξ) > 0 and V_0(ξ) = X(ξ), X one of the two smooth functions, then V ≥ X−λ on ℝ with equality at ξ, so ΛV(ξ) ≤ ΛX(ξ). If V(ξ) = 0, ΛV(ξ) ≤ 0.
On Σ_3: θ = 0 and (14) give V_0 = Φ: ΛV ≤ πb. Off Σ_3 with ‖u‖ < K: V_0 ≤ log K+3 < λ by (17), so V = 0. Off Σ_3 with ‖u‖ ≥ K: if X = Φ, ΛV ≤ πb (possible only in Σ_4, because off Σ_4 the second function is Γ+2 ≥ Φ by (16)); if X is the second function, ΛV ≤ −π(1−η)h+κA_4/r ≤ −π(1−2η)h by (15),
because κA_4/(rh) ≤ πη if A(q,η,τ) is large. This is (18). ∫_ℝΛV = 0 (Step 4 of Part V) gives (19). ∎
[∫_ℝΛV = 0 for a Lipschitz function V with compact support: the transform |2πξ|V^(ξ) of ΛV is continuous and vanishes at ξ = 0, and ΛV is integrable. "(2)" in Step A: ‖f‖² is at most the sum of the squares of the norms on windows that cover Σ, plus 1.]

# Differences against the versions before

**A. Against ASSEMBLY_5_B.md (version 6; md5 539183ce2a482cdc4936c7b3f74ad2c9).** Sources: C1–C7 = cosmetic remarks of n131_assembly3_part1_audit_hostile.md; G6, G7, H2 = those of n131_assembly3_part2_audit_hostile.md (final; md5 f243d22d56bc2e86d24d3c4e2140dc5c); κ_0 = n131_allsets_audit_hostile_2.md, Section 5.
| fix | place | change |
|---|---|---|
| Heading | whole heading | rewritten: (FC′) with κ_0, status of the audits, note on the numbering (G7), self-contained (C7) |
| κ_0 | Section 0, (N), (FC) | (FC′) with κ_0 in the place of (FC); definition of C(S,Σ) (C6) |
| C5 | Section 1, number of steps | 2e^{2R} |
| C1 | Section 4, (4.1) | second inequality of (4.1) |
| C1 | Section 4, after (4.1) | constant |
| C1 | Section 4, end of the proof of Lemma 4 | how (4.1) is used |
| C2 | Section 4, Lemma 5 | case β < 2h |
| C2 | Section 6, proof of Corollary 6 | case β < h |
| C3 | Section 7, definition of dusty | dyadic scales |
| C3 | Section 7, proof of Lemma 8 | range of l_m, T/g_m |
| κ_0 | Section 8, Theorem A | κ_0 |
| κ_0, C4 | Section 8, end of the proof | κ_0; area factor 1+ε/15 |
| κ_0 | Part II, heading | (FC′) |
| κ_0 | Part II, Theorem 9 | κ_0; c_* does not depend on κ_0 |
| G6 | Part II, proof of Lemma 11 | clusters near the ends of V |
| κ_0 | Section 5.5 | κ_0 |
| κ_0 | Section 5.5, "What was used" | (FC′) |
| κ_0 | Part III, heading | (FC′) |
| κ_0 | Theorem 10 | (FC′) |
| κ_0 | Theorem 10, statement | κ_0 |
| H2 | Theorem 10, proof | null sets |
| κ_0 | Theorem 10, end | κ_0 ≥ 1 |
| κ_0 | Theorem 10, end | κ_0 ≤ 8 log 2 is used here |
| κ_0 | Corollary 11 | (FC′) |
| κ_0 | Corollary 11 | κ_0 |
| κ_0 | Corollary 12 | (FC′) |
| κ_0 | Corollary 12 | κ_0 |
| κ_0 | after Corollary 12 | κ_0 |
| Section 10 | whole section | updated |
| C7 | Appendix F (new) | the steps of constructor_B.md that Appendix E quotes |

**B. Version 6 against ASSEMBLY_4_B.md (version 5; md5 d62b0d4b0a9365c4f9b8b7aa1de92b7e; this version was audited).**
| fix | place | change |
|---|---|---|
| A1 | Section 3, proof of Lemma 3, first sentence | the false sentence "all gaps are gaps of the original family, and two of them are equal or disjoint" is removed |
| A1 | Section 3, proof of Lemma 3, separation of G and G′ | new reason for dist(G,G′) ≥ s; this is also fix G2 of the second report |
| A2 | Section 7, proof of Lemma 9, joining | joining with max(T, largest current length) |
| A2 | Section 7, proof of Lemma 9, windows | r = C log T/T in the place of C log T/β |
| A3 | Appendix C, Theorem 11, Step 6 | the estimate was only quoted from a text that is not in the file; full proof. The second report (G8, first part) gives an equivalent text for the same place; the one of the first report is used |
| G1 | Part II, Constants | c := min(c_7,eta) in the place of min(c_7,1/10); this guarantees eps'+6c_* < 6 eta |
| G1 | Part II, proof of Lemma 11 | the condition is stated where it is used |
| G5 | Part II, Range of scales | correct reason (monotonicity) why nothing is cut at very fine scales |
| G3, G4 | Section 5.3, end of "Number of steps" | two sentences added |
| G8 | Appendix D, last line of the proof of Lemma T11 | reference to a text that is not in the file replaced (the report writes D; here D′, because D is the threshold of the lemma) |
| H1 | Part III, proof of Theorem 10, the set S'' | where and in which order the cut components are enlarged |

No lemma, theorem or number of a statement has changed, except that π as an exponent is κ_0. Text without this list, i.e. the output of awk '/^# Differences against/{exit} {print}' ASSEMBLY_FINAL_B.md: md5 0ab8911035c563dc0100f9792914e758. [31 December 2026: with the two marked additions to the statement of Theorem 11 (n is the smallest number with β < s_{n+1}) this md5 is 66a7a8235758f84948e3af9787ada90a; see `../AUDIT.md`, Part A.]
