Curated by Paata Ivanisvili

# N131: the best exponent for all measurable sets is the best exponent for finite unions of intervals
Final version. Line C, Thursday 31 December 2026, 00:57 PT. This is all_sets_C.md (md5 a4b3b38b64c3f73edd90f76d8c355484) with ALL fixes of the two hostile audits, one fix that a blind reader found, and the statement without the hypothesis (FC); list of the differences at the end. Texts of lines B (Part 3), M (Part 5), C (Parts 0, 1, 2, 4; Part 1 after T and M).

## Part 0. Results
S, Σ ⊂ ℝ measurable, 0 < |S|, |Σ| < ∞. E(S,Σ) = log(1/δ), δ = 1−‖P_SQ_Σ‖² = inf{∫_{ℝ∖Σ}|f^|² : f ∈ L²(S), ‖f‖ = 1}; for the constant C(S,Σ) of the Amrein–Berthier–Nazarov inequality E ≤ log C(S,Σ) ≤ E+log 2.
 (N) [Nazarov] E(S,Σ) ≤ C_0|S||Σ|+C_0, C_0 ≥ 1 absolute.
**Definition.** κ_f := the smallest number κ such that for all M, N ∈ ℕ and ε > 0 there is C(M,N,ε) with E(S,Σ) ≤ (κ+ε)|S||Σ|+C(M,N,ε) for all unions S of ≤ M and Σ of ≤ N bounded intervals (*best exponent for finite unions*). π ≤ κ_f ≤ C_0 (one interval each: E = π|S||Σ|+O(log(2+|S||Σ|)); (N)).
**Theorem K.** *For every ε > 0 there is C(ε) such that for ALL measurable S, Σ ⊂ ℝ of finite measure*
 E(S,Σ) ≤ (κ_f+ε)|S||Σ|+C(ε).
*So the best exponent for all measurable sets, κ* := limsup_{T→∞}sup{E(S,Σ)/T : |S||Σ| = T}, is equal to κ_f.* No hypothesis is used. [κ_f ≤ κ*: for finite unions E ≤ (κ*+ε)|S||Σ|+C(ε) by the definition of κ* and (N).]
**Corollary 1.** *Suppose (FC): for all M, N, ε there is C(M,N,ε) with E(S,Σ) ≤ (π+ε)|S||Σ|+C(M,N,ε) for unions of ≤ M, ≤ N intervals. Then for every ε > 0 there is C(ε) with E(S,Σ) ≤ (π+ε)|S||Σ|+C(ε) for all measurable S, Σ of finite measure.* [(FC) says κ_f = π. (FC) is NOT proved here (lines A, D, E).]
**Corollary 2 (fixed shapes).** *κ_f = κ_s := 2π·sup{A(S,Σ)/(|S||Σ|)}, supremum over all pairs of finite unions of intervals, A(S,Σ) = limsup_{t→∞}E(S,tΣ)/(2πt).* So (FC) is equivalent to A(S,Σ) ≤ ½|S||Σ| for all finite unions.
*Proof.* κ_s ≤ κ_f: E(S,tΣ) ≤ (κ_f+ε)t|S||Σ|+C(M,N,ε). For κ* ≤ κ_s repeat the proof of Theorem K with κ_s in the place of κ_f. The definition of κ_f is used only in the last line of the proof of Theorem A of [A], for pairs whose lengths, gaps and hulls lie in [e^{−R_*},e^{R_*}] (times T for Σ), R_* = R_*(ε). Enlarge the intervals of S to end points of a grid of mesh εe^{−4R_*}, those of Σ to a grid of mesh Tεe^{−4R_*}. There are ≤ e^{2R_*+1} intervals, so the measures grow by a factor ≤ 1+Cεe^{−R_*}, no gap disappears, E does not decrease, and up to translations only finitely many pairs (S⁺,T^{−1}Σ⁺) are left (their number depends on ε only). For each of them E(S⁺,Σ⁺) ≤ (κ_s+ε/8)|S⁺||Σ⁺|+C(S⁺,T^{−1}Σ⁺,ε); take the largest constant. ∎

**Black box: ASSEMBLY_5_B.md** (md5 539183ce2a482cdc4936c7b3f74ad2c9), called [A]. Used from it: Theorem 10 (Part III), Section 3 (filling, Lemma 3), Section 4 (count, Lemmas 4, 5), Lemma 10 (Part II, 5.1), M's Claim in the proof of Corollary 8 and (4.4) (Appendix A), Appendix B (windows), Appendix C (Theorem 11: Steps 1, 2 and the Claim in Step 4), Lemma T11 (Appendix D).
**Theorem 10 of [A] with κ_f.** [A] is written with the hypothesis (FC) and the number π. (FC) is used there only in the last line of the proof of Theorem A; as an exponent π occurs only in the statements and in the last lines of the proofs of Theorems A, 9, 10 (all other π are types of entire functions). Replace (FC) by the definition of κ_f and π by κ_f:
 Theorem A: ε′_k = ε2^{−k−8}/C_0, so the area is ≤ (1+ε/(15C_0))T, and (κ_f+ε/4)(1+ε/(15C_0))T+(ε/8)T+T^{2/3} ≤ (κ_f+ε)T for T ≥ C(ε), because 1, κ_f ≤ C_0.
 Theorem 9 (5.5): E(S′,Σ′) ≤ (κ_f+ε/4)T′+C(ε), T′ ≤ (1+o(1))T, cost (ε/4)T.
 Theorem 10: (7.2) with ε/(20C_0) in the place of ε/20; then T″ ≤ (1+ε/(8C_0))T and (κ_f+ε/4)(1+ε/(8C_0)) ≤ κ_f+ε; if T″ ≤ T/C_0, E ≤ T+C and κ_f ≥ 1. Result:
 **(T10)** *There is an absolute c_* > 0; for ε ∈ (0,1] there is C(ε) such that, with T = |S||Σ| and q = exp(−T^{c_*/2}), |S_{q|S|}| ≤ (1+ε/(20C_0))|S| and |Σ_{q|Σ|}| ≤ (1+ε/(20C_0))|Σ| imply E(S,Σ) ≤ (κ_f+ε)T+C(ε).* S_h := S+(−h/2,h/2).

**Order of the proof of Theorem K.** Part 1: geometric count, windows. Part 2: Theorem 12 (flux count with bad levels). Part 3: exact maximizers [B]. Part 4: Theorem 12′ (solid part of Σ cut out) and the block lemma (BL) [C]. Part 5: from (BL) to the theorem [M].
**Dictionary.** Part 3: Theorem 4 = (8) in Part 4 = (T4), (1.1) in Part 5; Theorem 5 = (T5); Lemma 1 = (M) in Part 4. (BL) in Part 5 is needed for r = 1/16 only; Part 4 gives it with y_0 = c_2 and every θ_0 ≤ c_2/256. k = ⌈C_2T⌉, 𝖬 = C(log T)^4 everywhere; k_1 = T(log T)^{10} in Part 4.
**Checks.** Two hostile audits (n131_allsets_audit_hostile_1.md, _2.md, 31 December): no gap, no fatal point; all their fixes are carried out here. Three blind readers (n131_allsets_part1/2/3_blind_reconstruction.md, level 1): Part 5, Theorems 4 and 5 of Part 3; Theorems 12 and 12′, Lemma G; the block lemma: PROVED. So every part has an independent proof. Inside the group: every part has at least two readers who did not write it. [A]: audits of versions 4, 5.
**Grids.** S and Σ (the maximizers of Part 3) are unions of cells of two fixed fine grids (meshes μ_S, μ_Σ), and Lemma 1 of Part 3 (= (M) in Part 4) is for unions of such cells. All sets that are removed are of this kind: h-clusters of S and g-clusters of Σ are unions of mesh cells, and the auxiliary cells (l-cells in Part 3; U_0 of mesh g_y in Part 4, Step 2) are taken as unions of mesh cells (change the mesh by a factor ≤ 2). If g_y < μ_Σ, take for the U_0 the mesh cells of Σ themselves: their number is |Σ|/μ_Σ ≤ N_Σ(g_y), so N_* ≤ 𝖬|S_{k/g_y}| is still true, and nothing else changes. The same with S and Σ exchanged.
 *Below the mesh.* If l ≤ μ_S, Theorem 4 is trivial: |S| = 1, so S has at most 1/μ_S components, and at most 1/l+2/μ_S ≤ 3/l cells of length l meet S, while |Σ_{k/l}|/T ≥ k/(lT) ≥ C_2/l. In the same way at most 3T/g ≤ (3/C_2)|S_{k/g}| cells of length g ≤ μ_Σ meet Σ. In Theorem 5 |S_h| ≤ 1+h/μ_S gives h_1 ≥ ε_5μ_S, so ℓ ≥ h_1/c_1 ≥ 10μ_S, and all cells there can be taken as unions of mesh cells; the same for Σ.

## Part 1. Geometric count; windows
**Lemma G.** There are absolute c, η ∈ (0,1/100), C with the following property. Let S′ be a finite union of intervals, h > 0, n := |S′_h|/h ≥ C. For all h-clusters K of S′ with hull ≤ hn^η, except at most Cn^{1−η/2} of them, there are a finite family 𝓑 of disjoint intervals (blocks) that covers S′, contains hull K and satisfies the hypotheses of Theorem 12 with a set 𝒢 of good levels, numbers t_k and β = the longest block, such that 1+Ce^{−c_6Θ}(1+β/h) ≤ Cn^{1−c}.
*Proof.* [A], Section 4 and Lemma 10, where c_6 ∈ (0,¼] is the smaller one of the constants of Theorems 12 and 12′; both are absolute and do not depend on K_1, η, κ, θ, n_1, which are chosen after c_6 as in [A], Section 4. (These numbers may differ from the ones used in [A]; Theorem 10 of [A] is quoted as a black box.) J = ⌈2log₂n⌉, s_j = 2^jh, stretches of n_1 levels, constants K_1, η, κ, θ, C_F as there. j_K := the smallest j with κs_j ≥ 4|hull K|, so j_K ≤ ηlog₂n+C. *Process for K:* first family = hulls of the h-clusters (distances ≥ h). At the levels j < j_K nothing is done. At a level j ≥ j_K let G be the component of ℝ∖∪{members of length ≥ s_j} that contains K. |G| < κs_j: bad level, nothing is done. |G| ≥ κs_j: good level, all gaps of length ≤ t_ms_j between neighbouring members of length ≥ s_j are filled, t_m ∈ {2^{−i}θ : i ≤ K_1} = the option of the stretch m chosen by [A], Lemma 3. K is never swallowed. 𝓑 := the final family. By [A], (4.1), the total length after level j is ≤ nh·exp((C_F/K_1)Σ_{i≤j+n_1}t_{m(i)}).
 *Exceptional K:* those with more than ηJ bad levels among the levels ≥ j_K. By [A], Lemma 4, for each value of j_K their total length in S′_h is ≤ 4nh·n^{−η}; there are ≤ J values of j_K.
 *Good levels.* Let n_β be defined by s_{n_β} ≤ β < s_{n_β+1} (if β < 2h there is nothing to prove). 𝒢 := the good levels k ≤ n_β, t_k := t_{m(k)}. Two members of 𝓑 of lengths ≥ s_k, k ∈ 𝒢, have distance ≥ t_ks_k: this is true after the filling at level k (the gap around K is ≥ κs_k > t_ks_k), and later only members longer than s_k are joined across whole gaps.
 *Θ.* Let k ∈ 𝒢 be not among the last 4K_1 levels of its stretch m. For i ∈ 𝒢, i ≥ k: t_i = t_m if i is in the stretch m; otherwise t_i ≥ 2^{−K_1}t_m and i−k ≥ 4K_1. So t̃_k = min_i2^{(i−k)/2}t_i ≥ t_m. With Θ_0 := Σ_{k≤n_β}t_{m(k)} ≥ 2^{−K_1}θn_β: Θ ≥ (7/8)Θ_0−θ(ηJ+j_K+n_1+1), as n_1 ≥ 32K_1. If n_β ≥ J/8, then θ(2ηJ+C) ≤ Θ_0/8 for J ≥ C, by η = 2^{−2K_1−10}; so Θ ≥ Θ_0/2, and by the choice K_1 ≥ 16C_F/c_6
 e^{−c_6Θ}β/h ≤ n exp(−c_6Θ_0/2+c_6Θ_0/16+C) ≤ Cn exp(−(7/16)c_62^{−K_1−3}θJ) ≤ Cn^{1−c}. If n_β < J/8, β/h ≤ 2^{J/8+1} ≤ Cn^{1/4}. ∎
**Windows (details for Corollary 1 in Part 4).** k′ := ⌈2C_0T⌉+3, B := 2ek′/(πD), w = intervals of a partition into pieces of length D/(ek′^{1/2}), c_w = centre of w, φ_w(x) = (sin(πB(x−c_w)/k′)/(πB(x−c_w)/k′))^{k′}. φ_w^ is supported in (−B/2,B/2); φ_w² ≥ c on w; Σ_wφ_w² ≤ CT^{1/2}; the sum of φ_w²(x) over the w with |x−c_w| ≥ (2/3)D is ≤ CT^{1/2}(4e/3)^{−2k′} ≤ e^{−4C_0T}. For a D-window V and the w with dist(c_w,V) ≤ D/3 let j_w = j_{w,V} := fφ_w1_{3V} ∈ L²(S∩3V) (for each w at most 3 windows V). Off Σ^# := Σ′+(−B,B) the transform of fφ_w is that of φ_w·(f^1_{ℝ∖Σ′})^∨. So leak_w := ∫_{ℝ∖Σ^#}|j_w^|² satisfies Σ_wleak_w ≤ CT^{1/2}(∫_{ℝ∖Σ′}|f^|²+e^{−4C_0T}‖f‖²) ≤ CT^{1/2}Λ_0. An h-cluster K of S with hull ≤ D/4 and centre in V is an h-cluster of S∩3V; every w that meets K has dist(c_w,V) ≤ D/3, and ∫_K|f|² ≤ CΣ_{w∩K≠∅}∫_K|j_{w,V}|². Put Λ_K := CΣ_{w∩K≠∅}(leak_w+e^{−3C_0T}‖j_w‖²); at most CT clusters K meet one w, so Σ_KΛ_K ≤ T²Λ_0. Lemma G is applied to S′ = S∩3V, Theorem 12′ to each j_w.

## Part 2. Theorem 12 ("Section 5" = Appendix C of [A])
### 2.1. The same with BAD levels: only good levels count, bad levels cost nothing [proved; replaces Steps 3–6 of Section 5]
**Theorem 12.** Setting of Section 5, but the condition on the distances is only required for k in a set 𝒢 ⊂ {1,…,n} of *good* levels: two different blocks of lengths ≥ s_k have distance ≥ t_ks_k for k ∈ 𝒢 (0 < t_k ≤ 1); nothing is assumed at the other levels. *Here n ≥ 1 is the SMALLEST number with β < s_{n+1}: only levels with s_k ≤ β count (and k = 1).* t̃_k = min_{i∈𝒢,i≥k}2^{(i−k)/2}t_i, Θ = Σ_{k∈𝒢}t̃_k, a = Aℓ^4/h. Then for every block I
 log∫_I|f|² ≤ C_0|S∩I|·|Σ+(−a,a)|·{1+Ce^{−c_6Θ}(1+β/h)}+Cℓ², c_6 > 0 absolute.
[The minimality of n is necessary: with empty levels s_k > β, t_k = 1, in 𝒢 the statement would be false (blind reader 2, Remark 1.6, with an example). In Lemma G and in the applications only levels k ≤ n_β are used.]
**Preparation.** γ_k := max(h, max{t_is_i : i ∈ 𝒢, i ≤ k}) (1 ≤ k ≤ n), γ_0 = h: blocks of lengths ≥ s_k have distances ≥ γ_k, γ_k is nondecreasing. Take the functions of Steps 1, 2 for ALL levels, with λ = κ_0+ℓ_1 ≤ Cℓ² and r = Aℓ^3/h, Σ^+ = Σ_{n+4}. (Steps 1, 2 need of λ only λ ≥ κ_0+ℓ_1, of r only r ≥ Aκ_0/h.) k*, g_0, D_J, E_J as in Step 3. Let b_J = (m_J^+−λ)^+: Λb_J ≤ πs_{J+1}, 0 ≤ b_J ≤ V on ℝ, and V−b_J ≤ D^{(J)} := κ_0+max_{i≤J}κ_i/ϵ_i on E_J. As γ_i ≥ h, κ_i/ϵ_i ≤ Cℓ²s_i/γ_i ≤ Cℓ²s_J/h for i ≤ J; so with q := Aℓ²/h ≤ r:
 (6.1) D^{(J)} ≤ q s_J for all J [the error constant may grow like the type s_J: it is only compared with type × area].
 N[D,τ] := {ξ : |D∩(ξ−ρ,ξ+ρ)| ≥ 2τρ for some ρ ≥ q}. X_Y(ξ) := (1/π)∫Y(η)(ξ−η)^{−2}dη, so ΛY = −X_Y where Y = 0 (Y ≥ 0).
 (6.2) [Claim in Step 4] If D ⊂ D′, ψ = 1 on N[D′,τ]+(−q,q), 0 ≤ ψ ≤ 1, |Λψ| ≤ C/q, τ ≤ τ_0, then sup_DG_D|Λψ| ≤ Cτ.
**Cutting down to type s.** Let U ≥ 0 have compact support and finite energy, 𝒟 = finite union of bounded open intervals, s > 0. cut(U;𝒟,s) := U−Y, Y = minimizer of ½⟨Y,ΛY⟩−∫(ΛU−πs)Y over all Y ≥ 0 with Y = 0 off 𝒟. This is the largest function ≤ U that equals U off 𝒟 and satisfies Λ(·) ≤ πs in 𝒟. Obstacle problem: ΛY = ΛU−πs on {Y > 0}, ΛY ≤ 0 on {Y = 0}. By the Lewy–Stampacchia inequality ΛU−πs ≤ ΛY ≤ (ΛU−πs)⁺ in 𝒟. In all stages (ΛU)⁺ is bounded near ∂𝒟 and lies in L^p for some p > 1; so ΛY is a function (no mass on ∂{Y > 0}), Y is continuous, and all identities below hold a.e. So
 (6.3) ΛY ≤ (ΛU)^+ in 𝒟; Λ(U−Y) ≤ πs in 𝒟, Λ(U−Y) = ΛU+X_Y off 𝒟; ∫ΛY = 0; if b ≤ U and Λb ≤ πs on ℝ, then b ≤ U−Y.
**Stages.** τ_{l,l′} = τ_02^{−(l−l′)}. V_0 = V, J_0 = n+1, 𝒟_0 = Σ^+. Stage l ≥ 1: choose a level J_l ∈ 𝒢, J_l < J_{l−1} (see below), and put
 𝒩_l = (N[D_{J_l},τ_0]+(−q,q)) ∪ ∪_{l′<l}(N[𝒟_{l′},τ_{l,l′}]+(−q,q)), ψ_l = (indicator of 𝒩_l+(−q,q))∗φ_q, 𝒟_l = 𝒩_l+(−2q,2q), V_l = cut(V_{l−1};𝒟_l,s_{J_l+1}), Y_l = V_{l−1}−V_l.
 All components of 𝒟_l are longer than q, so 𝒟_{l′} ⊂ 𝒩_l for l′ < l; ψ_l = 1 on 𝒩_l, supp ψ_l ⊂ 𝒟_l, |Λψ_l| ≤ C/q, ∫|Λψ_l| ≤ C|𝒟_l|/q. b_{J_l} ≤ b_{J_{l'}} ≤ V_{l′} for l′ < l, so b_{J_l} ≤ V_l.
 S_l := ∫(ΛV_l)^+ = ∫(ΛV_l)^− ("source" = "sink"), S_0 ≤ πs_{n+1}|Σ^+|; T_l := s_{J_l}|𝒟_l|, T_0 = s_{n+1}|Σ^+|.
 (6.4) |𝒟_l| ≤ (C/τ_0)(|D_{J_l}∖𝒟_{l−1}|+Σ_{l′<l}2^{l−l′}|𝒟_{l′}|) (maximal theorem, as in Step 4).
 (6.5) For l′ ≤ l: ∫Y_{l′}|Λψ_l| ≤ Cτ_{l,l′}(T_{l′}+S_{l′−1})+[l′ = l]CT_l.
 *Proof.* On E_{J_{l′}}: Y_{l′} ≤ V−b_{J_{l′}} ≤ D^{(J_{l′})}. In D_{J_{l′}}∩𝒟_{l′} ΛY_{l′} ≤ (ΛV_{l′−1})^+. By the maximum principle Y_{l′} ≤ D^{(J_{l′})}+G[(ΛV_{l′−1})^+], G = G_D, D = D_{J_{l′}}∩𝒟_{l′}; and Y_{l′} = 0 off 𝒟_{l′}. By (6.2) (D′ = 𝒟_{l′} for l′ < l, D′ = D_{J_l} for l′ = l) ∫G[(ΛV_{l′−1})^+]|Λψ_l| = ∫(ΛV_{l′−1})^+G|Λψ_l| ≤ Cτ_{l,l′}S_{l′−1}. For l′ = l: D^{(J_l)}∫|Λψ_l| ≤ qs_{J_l}·C|𝒟_l|/q. For l′ < l and ξ ∈ 𝒟_{l′}: |𝒟_{l′}∩(ξ−q,ξ+q)| ≥ q, so (ξ−q/(8τ_{l,l′}),ξ+q/(8τ_{l,l′})) ⊂ N[𝒟_{l′},τ_{l,l′}], ψ_l = 1 there, |Λψ_l(ξ)| ≤ Cτ_{l,l′}/q; this gives D^{(J_{l′})}∫_{𝒟_{l′}}|Λψ_l| ≤ Cτ_{l,l′}T_{l′}. ∎
 (6.6) Σ_{l′≤l}∫_{ℝ∖𝒟_l}X_{Y_{l′}} ≤ 2Σ_{l′≤l}∫Y_{l′}|Λψ_l|.
 *Proof.* l′ < l: ψ_l = 1 on 𝒟_{l′} and ψ_l = 0 off 𝒟_l, so ∫_{ℝ∖𝒟_l}X_{Y_{l′}} ≤ ∫_{ℝ∖𝒟_{l′}}X_{Y_{l′}}(1−ψ_l) = −∫ΛY_{l′}(1−ψ_l) = ∫Y_{l′}Λψ_l. l′ = l: ∫_{ℝ∖𝒟_l}X_{Y_l} = ∫_{𝒟_l}ΛY_l = ∫Y_lΛψ_l+∫_{𝒟_l}ΛY_l(1−ψ_l), and by (6.3) the last term is ≤ ∫(ΛV_{l−1})^+(1−ψ_l). As ψ_l = 1 on 𝒟_{l−1} ⊃ Σ^+, and off 𝒟_{l−1} ΛV_{l−1} = ΛV+Σ_{l′<l}X_{Y_{l′}} with ΛV ≤ 0, it is ≤ Σ_{l′<l}∫_{ℝ∖𝒟_{l′}}X_{Y_{l′}}(1−ψ_l) = Σ_{l′<l}∫Y_{l′}Λψ_l. ∎
 On 𝒟_l ΛV_l ≤ πs_{J_l+1}; off 𝒟_l ΛV_l = ΛV+Σ_{l′≤l}X_{Y_{l′}} and −ΛV ≥ g_0. With (6.5), (6.6) and B_0 := C_9T_0, B_l := C_9T_l+C_9Σ_{l′≤l}τ_{l,l′}(T_{l′}+B_{l′−1}) [terms with l′ ≥ 1]:
 (6.7) S_l ≤ B_l, ∫_{ℝ∖𝒟_l}g_0 ≤ S_l+Σ_{l′≤l}∫_{ℝ∖𝒟_l}X_{Y_{l′}} ≤ 2B_l.
**Choice of J_l.** R_{l−1} := 2B_{l−1} bounds ∫_{ℝ∖𝒟_{l−1}}g_0 (l ≥ 2: (6.7); l = 1: ∫g_0 ≤ ∫(ΛV)^+ = S_0). Let W ⊂ 𝒢 be a set of levels. On D_J∖𝒟_{l−1} we have V > 0, k* > J. For k = k*(ξ) let i be the largest good level ≤ k; for J ∈ W, J < k: t̃_Js_J ≤ 2^{(i−J)/2}t_i·2^{−(i−J)}s_i, so Σ_{J∈W,J<k}t̃_Js_J ≤ Ct_is_i ≤ Cγ_k. Hence
 (6.8) Σ_{J∈W}t̃_Js_J|D_J∖𝒟_{l−1}| ≤ C∫_{ℝ∖𝒟_{l−1}}g_0 ≤ CR_{l−1}.
 Constants (absolute), in this order: τ_* from (6.2); C_9 from (6.5), (6.6), valid for every τ_0 ≤ τ_*; τ_0 = min(τ_*,1/(10C_9)); ε_3 = 1/(2C_9); Θ_1, m_2. The set {k* > J} is {V_0 > max_{k≤J}Y_k} (V_0 from Step 2); so D_J = Σ^+∪({V > 0}∩{V_0 > max_{k≤J}Y_k}) is open for every J, and nothing has to be assumed about piecewise analytic functions. The bound for Y_{l′} in (6.5) is Dynkin's formula Y(x) = E_xY(X_σ)+E_x∫_0^σΛY(X_t)dt for the exit time σ of D. Go down from the level n: leave out the first m_2 good levels, let W_1 be the next good levels until Σ_{W_1}t̃_J ≥ Θ_1, leave out m_2 good levels, W_2, and so on. As t̃ ≤ 1 there are at least L ≥ c_7Θ−1 windows W_1,…,W_L. By (6.8) there is J_l ∈ W_l with s_{J_l}|D_{J_l}∖𝒟_{l−1}| ≤ CB_{l−1}/Θ_1. As J_{l′}−J_l ≥ m_2(l−l′), (6.4) gives
 T_l ≤ (C/τ_0){B_{l−1}/Θ_1+Σ_{0≤l′<l}2^{−(m_2−1)(l−l′)}T_{l′}}.
 *Induction:* B_l ≤ K(3/4)^lT_0 and T_l ≤ ε_3K(3/4)^lT_0 (l ≥ 0), K := 1/ε_3 (≥ C_9). For T_l: (C/τ_0){(4/3)/Θ_1+ε_3Σ_{i≥1}2^{−(m_2−1)i}(4/3)^i} ≤ ε_3 if Θ_1, m_2 are large. For B_l: C_9ε_3+C_9τ_0Σ_{i≥0}2^{−i}(4/3)^i(ε_3+4/3) ≤ C_9ε_3+5C_9τ_0 ≤ 1 if τ_0 ≤ 1/(10C_9), ε_3 ≤ 1/(2C_9). ∎
**End.** g_0 ≥ ¼πh on {V > 0}∖Σ^+, and |𝒟_L| = T_L/s_{J_L} ≤ T_L/h. So |{V > 0}∪Σ^+| ≤ |Σ^+|+|𝒟_L|+(4/πh)∫_{ℝ∖𝒟_L}g_0 ≤ |Σ^+|+C(3/4)^LT_0/h ≤ |Σ^+|{1+Ce^{−c_6Θ}(1+β/h)}. The rest is Step 6 of Section 5 (off Ω all blocks are quiet, additive term 2λ+C log t ≤ Cℓ²). ∎
**Remark.** The proof uses a conservation law (line B, 21:00): cutting V down to type s in 𝒟 does not create sources, and every source of density > s in 𝒟 is spread out or absorbed. The additive errors enter only through Y_l ≤ D^{(J_l)} on E_{J_l}∩𝒟_l, and (6.1).
*Remark (independent proof).* Blind reader 2 proved Theorems 12 and 12′ in a different and shorter way, with a = Cℓ/h and the additive term Cℓ, ℓ = log(N+2), N = number of blocks (Theorem 12′: additive term C log T), c_6 = 1/2040: successive partial balayage at ALL levels from above, and one comparison function for all blocks (n131_allsets_part2_blind_reconstruction.md, Sections 1, 2). Not used here. *Credit:* cut(U;𝒟,s) is a partial balayage (Gustafsson–Sakai, Nonlinear Anal. 22 (1994), as pointed out by auditor 1).

## Part 3. Exact maximizers (line B; [C, Lemma 5] = Appendix B, M = Appendix A, T11 = Appendix D of [A])
### 1. Setting
Let ω_* = limsup_{T→∞}sup{E(S,Σ)/T : |S||Σ| = T}, suppose ω_* > κ_f, and let κ_f < κ < ω_* (so π ≤ κ ≤ C_0; nothing else about κ is used in Parts 3 and 4, and all constants there are absolute). Fix two finite grids and T_1; the class 𝒢 = {(S,Σ) : unions of grid cells, |S||Σ| ≤ T_1} is finite. Let (S,Σ) maximize E(S,Σ)−κ|S||Σ| in 𝒢, T := |S||Σ|. The maximum tends to ∞ for suitable sequences of classes, so T → ∞, and κT ≤ E(S,Σ) ≤ C_0T+C. Dilation: |S| = 1, |Σ| = T; T ≥ T_0.
**(M)** For unions of grid cells S′ ⊂ S, Σ′ ⊂ Σ: E(S,Σ)−E(S′,Σ′) ≥ κ(T−|S′||Σ′|).
f ∈ L²(S) extremal, ‖f‖ = 1, δ = ∫_{ℝ∖Σ}|f^|² ∈ [c_0e^{−C_0T},¼]; u := (1_Σf^)^∨. Then u = (1−δ)f on S, ∫_{ℝ∖S}|u|² = δ(1−δ).
**Lemma 1.** Let 𝒦 ⊂ S be a union of grid cells, a = ∫_𝒦|f|² ≤ ½. Then κT|𝒦| ≤ log(1+a/δ)+2a ≤ 3a/δ. In particular every grid cell in S contains points with |f|² ≥ κTδ/3.
*Proof.* [C, (0.1)] P_SQ_{Σ^c}f = δf gives ‖Q_{Σ^c}(f−f1_𝒦)‖² = δ−2δa+‖Q_{Σ^c}(f1_𝒦)‖² ≤ δ+a, and ‖f−f1_𝒦‖² = 1−a. Use (M). ∎

### 2. Kernel bound
**Lemma 2.** For u with spectrum in Σ, g > 0, k ∈ ℕ: |u(x)|² ≤ |Σ_g|∫h_k(g(x−y))²|u(y)|²dy, h_k(t) = (sin(πt/k)/(πt/k))^k, Σ_g = Σ+(−g/2,g/2).
*Proof.* h_k is the transform of a probability density with support in [−½,½]. So the transform of K(y) = (1_{Σ_g})^∨(y)h_k(gy) equals 1 on Σ, u = u∗K; Cauchy–Schwarz, ∫|(1_{Σ_g})^∨|² = |Σ_g|. ∎
We use k = ⌈C_2T⌉ and g = k/l: the kernel is ≤ π^{−2k}(l/|x−y|)² for |x−y| ≥ l. V_l := |Σ_{k/l}|.

### 3. There are few light cells
**Lemma 3.** Cells W: a grid of length l (multiple of the mesh). The number of cells with 0 < |S∩W|, |S∩5W|V_l ≤ ½ is ≤ CV_l/T.
*Proof.* Let φ_w be the windows of [C, Lemma 5] in x: w small intervals of length l/(C k^{1/2}), φ_w² ≥ c on w, Σ_wφ_w² ≤ C, spectrum in an interval of length k/l (with k/2 in the place of k), and Σ_w∫_{dist(x,w)≥l}|f|²φ_w² ≤ e^{−3C_0T}. Put λ_w = ∫|f−u|²φ_w²+(the tail of w); Σ_wλ_w ≤ Cδ, as f−u = δf on S, = −u off S. Let w meet 3W. G = fφ_w1_{dist(x,w)<l} lives on S∩5W; off Σ_{k/l} its transform has L² norm² ≤ 2λ_w; on Σ_{k/l} it has norm² ≤ |S∩5W|V_l‖G‖² ≤ ½‖G‖². So ‖G‖² ≤ 4λ_w. Summation over the w that meet 3W: ∫_{3W}|u|² ≤ Cλ_W, λ_W = Σ_{w∩3W≠∅}λ_w. By Lemma 2 |f|² ≤ 2|u|² ≤ CV_l(λ_W+τ_W) on S∩W, Σ_Wτ_W ≤ Cπ^{−2k} ≤ δ. Lemma 1 for 𝒦 = S∩W: κT|S∩W| ≤ C|S∩W|V_l(λ_W+τ_W)/δ. So λ_W+τ_W ≥ cTδ/V_l; the sum over all W is ≤ Cδ. ∎

### 4. Two-sided localization at every scale
**Theorem 4.** With 𝖬 = C(log T)^4: for every l > 0 the number of l-cells that meet S is ≤ 𝖬|Σ_{k/l}|/T, and for every g > 0 the number of g-cells that meet Σ is ≤ 𝖬|S_{k/g}|. [k = ⌈C_2T⌉. No condition on R.]
*Proof.* Let N be the number of non-empty l-cells, V = V_l, and suppose N > 𝖬V/T. Notation of M, proof of Corollary 8: s_W = |S∩W|, m_W = the maximum of s over W and two neighbours on each side, θ_i = 2^{−i}·40(I+2)/N, I := the least integer with 2^{−I}·40(I+2)V/N ≤ 1/10 (so θ_IV ≤ 1/10 < θ_iV for i < I), U_i = {W : s_W > 0, m_W ≤ θ_i}, r_i = |S∩∪U_i|, C_3 = CI². As V/N < T/𝖬, I ≤ 2log₂T. M's Claim: if r_j < θ_jN/C_3 for all j < i, then #U_i ≥ 3N/4.
 If r_j < θ_jN/C_3 for all j < I, the ≥ 3N/4 cells of U_I satisfy |S∩5W|V ≤ 5θ_IV ≤ ½; by Lemma 3 3N/4 ≤ CV/T < CN/𝖬, a contradiction.
 Otherwise let i < I be the first index with r_i ≥ θ_iN/C_3. By Lemma T11 in the form (4.4) of Appendix A of [A] (removal of ANY part of the thin set, one scale, D = max(1,5θ_iV) ≤ 10θ_iV) the removal of S∩∪U_i costs ≤ Cθ_iV+C log T ≤ (CC_3/𝖬)Tr_i+C log T; by (M) it is ≥ κTr_i. So r_i ≤ C log T/T. But θ_iV > 1/10 gives r_i ≥ N/(10C_3V) > 𝖬/(10C_3T). Contradiction for 𝖬 = C(log T)^4. The second statement: exchange S and Σ [|Σ_{k/l}|/T is |Σ_{k/l}|/|Σ|]. ∎

### 5. No slow start
**Theorem 5.** Let 0 < ε_5 ≤ 1/10, 2 ≤ K_0 ≤ T^{1/4}, h_1 = sup{h : |S_h| ≤ 1+ε_5}, h_M = sup{h : |S_h| ≤ K_0}, T ≥ T_0(ε_5). Then
 log(h_M/h_1) ≤ C(ε_5)K_0³(log T)^{12}. The same for Σ, with |Σ_g|/T in the place of |S_h|.
*So a maximizer has no fine structure at the bottom that develops slowly, however large R is.*
*Proof.* Q_0 := 𝖬K_0. For g ≥ k/h_M Σ has ≤ Q_0 g-clusters, by Theorem 4. The number of g-clusters is a nonincreasing INTEGER valued function of g. So [k/h_M, c_1/h_1] contains an interval (g_a,g_b) without a jump, s := log(g_b/g_a) ≥ (log(h_M/h_1)−C log T)/(Q_0+1) (T's pigeonhole). Suppose s ≥ C log T and s > C(ε_5)Q_0²; the second assumption will lead to a contradiction. On it Σ ⊂ ∪_{i≤Q}U_i, Q ≤ Q_0, |U_i| ≤ b := 2Q_0g_a, distances ≥ g_b. ℓ := (g_ag_b)^{−1/2}, so ℓb ≤ e^{−s/4}, ℓg_b = e^{s/2}, ℓ ≥ h_1/c_1.
 (a) *Cells that are not dense.* J = ℓ-cells; dense: |S∩J| ≥ (1−c_1)ℓ. There are ≤ 1/((1−c_1)ℓ) dense cells. As c_1ℓ ≥ h_1, 1+ε_5 ≤ |S_{c_1ℓ}| ≤ (1+c_1)ℓ·#{J : S∩J ≠ ∅}. For c_1 = ε_5/10 there are N_nd ≥ ε_5/(4ℓ) non-empty cells that are not dense. m := the measure of S in them.
 (b) *Upper bound for m* [Turán cleaning, T, LOG 21:26]. u = Σu_i, u_i with spectrum in U_i. On J u is, up to errors of total L² norm² ≤ e^{−3C_0T}, an exponential polynomial of order n_1 = Q_0(CT/s+2) (Taylor polynomials, (Cℓb)^{CT/s} ≤ e^{−2C_0T}). If J is not dense, ∫_J|u|² ≤ (C/c_1)^{2n_1}∫_{J∖S}|u|²+(error) [Nazarov's Turán inequality for exponential polynomials in the L² form: O. Kovrijkine, Proc. AMS 129 (2001), 3037–3047, Lemma 3]. So all these cells together have a/δ ≤ exp(Cn_1log(C/c_1)); the exponent is ≤ κT/4 by the choice of s, so a ≤ ½, and Lemma 1 gives κTm ≤ C(ε_5)n_1.
 (c) *Regular cells.* z_i = centre of U_i, a_i = u_ie(−z_i·), a = (a_i). J is regular if ‖a′‖ ≤ ‖a‖/(10ℓ) on J. Then sup_J|u|² ≤ Q_0sup_J‖a‖² and ∫_J|u|² ≥ ½∫_J‖a‖² (integration by parts, gaps ≥ g_b), so sup_J|u|² ≤ (8Q_0/ℓ)∫_J|u|². *Count:* let I be an interval of length 1/b that meets S. By Lemma 1 ‖a‖² ≥ cTδ/Q_0 at a point of I, and ‖a‖² ≤ CT for |z−I| ≤ 4/b. For a random (Gaussian) vector η the scalar function p = ⟨a,η⟩ has ≤ CT zeros near I (Jensen), so |p′| ≤ |p|/(1000ℓ) on I except on ≤ CT² cells; and if J is not regular, |p′| > |p|/(1000ℓ) somewhere on J with probability ≥ ½. So I contains ≤ CT² irregular cells. Since 1/b ≤ h_M, at most 2K_0b+1 intervals I meet S, and 2K_0b ≥ 1 [|S_{1/b}| ≥ 1/b if S ≠ ∅, ≤ K_0]. So there are ≤ CK_0bT² ≤ CK_0T²e^{−s/4}/ℓ ≤ N_nd/4 irregular non-empty cells.
 (d) *Lower bound for m.* Let J be regular, 0 < |S∩J| ≤ ℓ/(16Q_0). Then ∫_{S∩J}|u|² ≤ ½∫_J|u|², so ∫_J|u|² ≤ 2∫_{J∖S}|u|² =: 2L_J and |f|² ≤ CQ_0L_J/ℓ on S∩J. Lemma 1: κT|S∩J| ≤ C|S∩J|Q_0L_J/(ℓδ), so L_J ≥ cTℓδ/Q_0. As ΣL_J ≤ δ, there are ≤ CQ_0/(Tℓ) ≤ N_nd/4 such cells. So N_nd/2 cells have |S∩J| ≥ ℓ/(16Q_0), and m ≥ ε_5/(128Q_0).
 (b), (d): T/Q_0 ≤ C(ε_5)Q_0(T/s+1), so s ≤ C(ε_5)Q_0² (as Q_0² ≤ c(ε_5)T for T ≥ T_0(ε_5)), the contradiction. Hence log(h_M/h_1) ≤ (Q_0+1)(C(ε_5)Q_0²+C log T)+C log T. ∎

## Part 4. The flux count without the solid part of Σ, and the block lemma (line C)
### 0. Setting and statement
(S,Σ) = exact maximizer of E−κ|S||Σ|, κ_f < κ < ω_* (Part 3), |S| = 1, |Σ| = T ≥ T_0; f, u, δ as there, E = log(1/δ) up to O(1). k = ⌈C_2T⌉, 𝖬 = C(log T)^4. S_h = S+(−h/2,h/2); h-clusters = components of S_h (or the parts of S in them), n_S(h) = their number, N(h) = |S_h|/h ≥ n_S(h) (nonincreasing, comparable to the number of h-cells that meet S); N_Σ(g) = |Σ_g|/g.
 **(8)** [Theorem 4 of B] N(l) ≤ 𝖬|Σ_{k/l}|/T, N_Σ(g) ≤ 𝖬|S_{k/g}| for all l, g > 0. So |Σ_g| ≤ 𝖬kN(k/g).
 **(M)** [Lemma 1 of B] 𝒦 ⊂ S, a = ∫_𝒦|f|² ≤ ½: κT|𝒦| ≤ log(1+a/δ)+1. ω ⊂ Σ, b = ∫_ω|f^|² ≤ ½: κ|ω| ≤ log(1+b/δ)+1. In every part of S (of positive measure, union of grid cells) there are points with |u|² ≥ cTδ.
 k_1 := T(log T)^{10}. c, η ∈ (0,1/100): constants of the count (gain n^{1−c}, exceptional part n^{−η/2}). *Parameters:* ε_1 = 1/100, φ = 1/1000, e_ν = 10^{−4}, ν = T^{e_ν}, c_2 = e_νc²η/100, p = T^{−5c_2}, p_1 = T^{−5.5c_2}, ν′ = T^{7c_2/c}. So ν^{η/2} ≥ T^{50c_2}, ν^{c/2} ≥ T^{50c_2/c} ≥ ν′T^{c_2}, ν′^c = T^{7c_2}.
**(BL)** *Let 0 < θ_0 ≤ c_2/256, T ≥ T_0(θ_0), n_S(h) ≥ T^{−θ_0}N(h). Then N(h′) ≥ n_S(h)(h/h′)^{1/16} for one of h′ = C_2T^{c_2}h, T^{ε_1}h, T^{1/2}h. The same with S and Σ exchanged.*
(So y_0 = c_2, r = 1/16 in M's notation.)

### 1. The flux count with the solid part of Σ cut out
**Theorem 12′.** Setting of Theorem 12 (blocks of lengths ≤ β with distances ≥ h, good levels 𝒢, Θ), all blocks in an interval of length ≤ hT². f ∈ L²(S), Λ_0 := ∫_{ℝ∖Σ}|f^|²+e^{−3C_0T}‖f‖². Let Z be a union of cells of the grid of mesh ρ = k_1/h. With a = (log T)^5/h, for every block I
 (1.1) log(∫_I|f|²/Λ_0) ≤ C|S∩I|{|Z|+|Σ_a∖Z|·(1+Ce^{−c_6Θ}(1+β/h))}+C(log T)².
 Nothing is assumed about |Σ| and the number of components of Σ.
*Proof.* (i) *Localization in ξ.* W = intervals of a partition of length T^6/h (up to a factor 2, unions of ρ-cells); Φ_W smooth, |Φ_W| ≥ c on W, ΣΦ_W² ≤ C, Φ_W^∨ supported in (−h/T²,h/T²), |Φ_W(ξ)| ≤ C exp(−(T^{−2}h·dist(ξ,W))^{1/2}). F_I = (f1_I)^; F_I^W := F_IΦ_W has its transform in the block I′ = I+(−h/T²,h/T²): the size classes {|I| < s_{k+1}}, {|I| ≥ s_k} are those of the original blocks; then the type of e(c_I·)F_I^W is ≤ π(1+T^{−1})s_{k+1}, and the distances in the class {|I| ≥ s_k} are ≥ (1−T^{−1})γ_k; the numerical constants of Steps 1, 2 have room for these factors. f^Φ_W = Σ_IF_I^W has outside Σ^W := Σ∩{dist(·,W) ≤ T^6/h} norm² ≤ Λ_W, and norm² ≤ e^{4C_0T}Λ_W, where Λ_W := ∫_{ℝ∖Σ}|f^|²Φ_W²+∫_{dist(ξ,W)>T^6/h}|f^|²Φ_W²+e^{−3C_0T}∫|f^|²Φ_W², ΣΛ_W ≤ CΛ_0. We may add to Σ^W the 1/h-cells that it meets. So for fixed W all quantities in Theorem 12 are ≤ t = T^C, ℓ = C log T.
 (ii) *Fixed W, Λ_W = 1.* Take M, V, k*, g_0, b_J, D_J, E_J, D^{(J)}, r, q, Σ^+ (= Σ^W thickened by ≤ a/2; its components are longer than 2r ≥ 2q) as in Theorem 12. 0 ≤ V ≤ H_1 := 3C_0T. Let ψ̃ be smooth, 0 ≤ ψ̃ ≤ 1, ψ̃ = 1 on Z_1 := Z+(−ρ/4,ρ/4), ψ̃ = 0 off Z_2 := Z+(−ρ/2,ρ/2), |Λψ̃| ≤ C/ρ. Put
  V⁰ := (V−H_1ψ̃)^+, b_J⁰ := (b_J−H_1ψ̃)^+.
 As H_1|Λψ̃| ≤ CH_1h/k_1 ≤ h/100, and Λ(w^+) ≤ Λw where w > 0, Λ(w^+) ≤ 0 where w ≤ 0: V⁰ = 0 on Z_1, V⁰ = V off Z_2; off Σ^+ ΛV⁰ ≤ −g_0+h/100 ≤ −¾g_0 where V⁰ > 0 [g_0 ≥ ¼πh there]; on Σ^+∖Z_1 ΛV⁰ ≤ 2πs_{n+1}; Λb_J⁰ ≤ 2πs_{J+1}, 0 ≤ b_J⁰ ≤ V⁰, and V⁰−b_J⁰ ≤ V−b_J ≤ D^{(J)} on E_J, V⁰−b_J⁰ = 0 on Z_1.
 **Flux lemma.** *Let h > 0, s_k = 2^kh, 𝒢 ⊂ {1,…,n}, t_k ∈ (0,1] for k ∈ 𝒢, γ_k, t̃_k, Θ as in Theorem 12; q > 0; 𝒟_0 a finite union of bounded open intervals longer than q. Let V, b_1 ≤ … ≤ b_n be Lipschitz functions with compact support, 0 ≤ b_J ≤ V, and k* : {V > 0}∖𝒟_0 → {0,…,n}, such that a.e.*
 *(a) ΛV ≤ 2πs_{n+1} in 𝒟_0; off 𝒟_0 ΛV ≤ −½γ_{k*} where V > 0, and ΛV ≤ 0 where V = 0;*
 *(b) Λb_J ≤ 2πs_{J+1};*
 *(c) V−b_J ≤ qs_J off D_J := 𝒟_0∪{V > 0, k* > J}, and D_J is open.*
 *Then |𝒟_0∪{V > 0}| ≤ |𝒟_0|{1+Ce^{−c_6Θ}s_{n+1}/h}, C, c_6 > 0 absolute.*
 *Proof.* This is what the proof of Theorem 12 shows, from "Cutting down to type s" to "End", with 2πs in the place of πs, 𝒟_0 in the place of Σ^+ and T_0 = s_{n+1}|𝒟_0|: there V, b_J, k*, Σ^+ are used only through (a), (b), (c), 0 ≤ b_J ≤ V, b_J increasing in J, and the length of the components of 𝒟_0. (Theorem 12 itself is the case 𝒟_0 = Σ^+.) ∎
 We apply it to V⁰, b_J⁰, k* and 𝒟_0 := the union of the components of Σ^+∖Z that are not contained in Z_1 (they are longer than q). (a), (b) were shown above [¾·¼π ≥ ½]. (c): if V⁰(ξ) > 0, ξ ∉ 𝒟_0, then ξ ∉ Z_1 and ξ ∉ Σ^+, so k*(ξ) is defined, and k*(ξ) ≤ J gives ξ ∈ E_J; D_J⁰ = 𝒟_0∪({V⁰ > 0}∩{V_0 > max_{k≤J}Y_k}) is open. Result: |𝒟_0∪{V⁰ > 0}| ≤ |Σ^+∖Z|{1+Ce^{−c_6Θ}(1+β/h)}.
 *Which Z.* For fixed W let Z^W be the union of the cells of Z at distance ≤ 2T^6/h from W; everywhere in (ii) Z stands for Z^W. As Σ_W^+ has distance ≤ 1.5T^6/h from W, Σ_W^+∖Z^W = Σ_W^+∖Z.
 The set Ω_W := Σ^+∪{V > 0} is contained in Z_2∪𝒟_0∪{V⁰ > 0}, |Z_2| ≤ 2|Z|.
 (iii) *End.* Off Ω_W all blocks are quiet: ∫_{W∖Ω_W}|F_I|² ≤ e^{C(log T)²}Λ_W. Ω := ∪(Ω_W∩W) has |Ω| ≤ C{|Z|+|Σ_a∖Z|(1+…)} [|Ω_W| ≤ 2|Z^W|+|Σ_W^+∖Z|(1+Ce^{−c_6Θ}(1+β/h)), and every point lies in ≤ C of the sets Z^W, Σ_W^+], ∫_{ℝ∖Ω}|F_I|² ≤ e^{C(log T)²}Λ_0, and (N) for the pair (S∩I,Ω) gives (1.1). ∎
**Corollary 1 (windows).** Let (log T)^{20}h ≤ D ≤ hT^{1/2}, Σ′ ⊂ Σ a finite union, f ∈ L²(S), Λ_0 = ∫_{ℝ∖Σ′}|f^|²+e^{−2C_0T}‖f‖². For an h-cluster K let V be the D-window (fixed grid) that contains a marked point of hull K, chosen by the same rule for all K (the centre, or the left end point; in Step 4 of Section 3 the left end point), n_K := |(S∩3V)_h|/h. There are numbers Λ_K with ΣΛ_K ≤ T²Λ_0, such that for all K with hull ≤ hn_K^η, except some whose number in each V is ≤ Cn_K^{1−η/2}, and for every union Z of cells of the grid of mesh k_1/h
 (1.2) log(∫_K|f|²/Λ_K) ≤ C|S∩K|{|Z|+|Σ′_{k_1/D}∖Z|·n_K^{1−c}}+C(log T)².
 The exceptional clusters depend only on S, h, D. The same with S and Σ exchanged.
 *Scope.* S and Σ′ may be ARBITRARY finite unions of intervals and f any function in L²(S); T ≥ T_0 is then only a parameter. [The proofs use no property of maximizers and no bound for |S|, |Σ′|: the terms e^{−3C_0T}‖f‖², e^{−2C_0T}‖f‖² are part of Λ_0.] In Step 4 of Section 3 it is applied to Σ^{(i)}, f^1_{Σ^{(i)}} and S in the places of S, f and Σ′; the clusters are the g-clusters of Σ^{(i)}.
*Proof.* Lemma G needs n_K ≥ C. If n_K < C, all clusters with marked point in V are called exceptional; their number is ≤ n_K ≤ C^{η/2}n_K^{1−η/2}. The windows are those of Part 1 [a marked point different from the centre changes nothing: hull K ≤ D/4 gives K ⊂ V+(−D/4,D/4) ⊂ 3V, and w∩K ≠ ∅ gives dist(c_w,V) ≤ D/4+|w|/2 ≤ D/3]. Lemma 11 of M: windows φ_w in x (precision e^{−2C_0T} at the distance D, spectrum in an interval of length CT/D), j_w = fφ_w1_{3V} ∈ L²(S∩3V), Σ^# = Σ′+(−CT/D,CT/D). The count (Lemma 10 of M) is a statement about the geometry of S∩3V only: for all clusters K with hull ≤ hn^η, except ≤ Cn^{1−η/2} of them, there is a family of blocks 𝓑_K ∋ K that covers S∩3V, with good levels such that 1+Ce^{−c_6Θ}(1+β/h) ≤ Cn^{1−c} [levels at which nothing is done and bad levels are not in 𝒢; Theorem 12 does not need them; Θ ≥ Σ over the good levels outside the last 4K_1 levels of each stretch]. Use Theorem 12′ for j_w; CT/D+a ≤ k_1/(2D) as D ≤ hT^{1/2}. (The part of Σ′_{k_1/D}∖Z that comes from Σ′∩Z is counted in (1.2); it has measure ≤ |Z|h/D, so its contribution is ≤ C|Z|.) ∎

### 2. Light clusters, or a heavy family [idea: line B, LOG 23:13 (1)]
c(K) := log(N(h)∫_K|f|²/δ) for K ⊂ S.
**Lemma 2.** Let n_S(h) ≥ T^{−θ_0}N(h). Either N(C_2T^{c_2}h) ≥ n_S(h)(log T)^{−30} [then (BL) holds], or there is a family 𝒦 of h-clusters with
 (2.1) #𝒦 ≥ pN(h), hull K ≤ hT^{3c_2}, c(K) ≥ (log T)^{20}, c(K) ≥ pTN(h)|S∩K| for all K ∈ 𝒦.
*Proof.* Kernel: ψ^ ≥ 0, supp ψ^ ⊂ [−½,½], ∫ψ^ = 1, |ψ(t)| ≤ C exp(−|t|/log²(2+|t|)); as in Lemma 2 of B |u(x)|² ≤ |Σ_g|∫ψ(g(x−y))²|u(y)|²dy. Take g = Z_0/h, Z_0 = T^{1−c_2}. By (8) |Σ_g| ≤ 𝖬kN(C_2T^{c_2}h) ≤ 𝖬kN(h).
 𝒦_0 := the h-clusters with hull ≤ 2hT^{θ_0}; #𝒦_0 ≥ ½n_S(h). For K ∈ 𝒦_0 let x_K ∈ K, |u(x_K)|² ≥ ½sup_K|u|², so |u(x_K)|² ≥ cTδ by (M). B_K = {dist(·,K) < h/2}: disjoint, S∩B_K = S∩K. R_j(K) = {jh/2 ≤ dist(·,K) < (j+1)h/2}, j ≥ 1; for fixed j a point lies in ≤ 4 of the R_j(K). K is *bad* if the part of the kernel integral over ∪R_j(K) is ≥ ½|u(x_K)|². Then for some j ≥ 1 ∫_{R_j(K)}|u|² ≥ e^{w_j}δ/N(h), w_j = cZ_0j/log²(2+Z_0j).
 *j ≥ j_1 := T^{2c_2}:* w_j ≥ 3E+2log(1+j)+3 [Z_0j ≥ T^{1+c_2}, and x/log²(2+x) ≥ (4/c)log(2+x) for large x]; as ‖u‖² ≤ 1, there are ≤ Σ_{j≥j_1}4N(h)e^{E−w_j} ≤ N(h)e^{−E} such K. *j < j_1:* the part of R_j(K) off S has large energy for ≤ 4j_1N(h)e^{1−w_1} clusters K only. For the other ones a cluster L ≠ K, dist(L,K) ≤ j_1h, has c(L) ≥ w_1−C ≥ T^{1−2c_2} (L is *high*). Every L serves ≤ 2j_1+2 clusters K. The high L with hull ≥ hT^{3c_2} are ≤ N(h)T^{−3c_2} in number and serve ≤ 4T^{−c_2}N(h) ≤ n_S(h)/16 clusters. Let 𝓛 = the high L with hull < hT^{3c_2}.
 (i) #𝓛 ≥ T^{−2.5c_2}N(h). 𝒦 := {L ∈ 𝓛 : |S∩L| ≤ 2/#𝓛}, #𝒦 ≥ ½#𝓛. pTN(h)|S∩L| ≤ 2T^{1−2.5c_2} ≤ T^{1−2c_2} ≤ c(L). So (2.1).
 (ii) #𝓛 < T^{−2.5c_2}N(h). Then ≤ n_S(h)/8 clusters are bad, ≥ n_S(h)/4 of 𝒦_0 are good: |u(x_K)|² ≤ C|Σ_g|∫_{B_K}|u|². If |S∩K||Σ_g| ≤ c_3, then ∫_{S∩K}|u|² ≤ 2|S∩K||u(x_K)|² ≤ ½∫_{B_K}|u|², so cTδ ≤ C|Σ_g|∫_{B_K∖S}|u|²; as the B_K are disjoint, there are ≤ C|Σ_g|/T ≤ C𝖬N(C_2T^{c_2}h) such K. If they are ≥ n_S(h)/8, the first alternative holds. Otherwise ≥ n_S(h)/16 good K have c_3/|Σ_g| ≤ |S∩K| ≤ 16/n_S(h). Take a dyadic class s ≤ |S∩K| < 2s with m_s ≥ n_S(h)/(C log T) elements. By (M) at least half of them have c(K) ≥ ½κTsm_s−2 [if c(K) ≤ θ for all K of a subfamily, its energy is ≤ e^θδ, so κT × (its measure) ≤ θ+2; θ ≤ E−1 as sm_s ≤ 1]. This is ≥ pTN(h)|S∩K|; and κTsm_s ≥ cn_S(h)/(𝖬 log T·N(C_2T^{c_2}h)) ≥ (log T)^{21} unless the first alternative holds. ∎

### 3. Proof of (BL) for a heavy family
Let 𝒦 be as in (2.1). D_1 = hT^{ε_1}, D_2 = hT^{1/2}; g_0 = k_1/h, g_1 = k_1/D_1, g_y = k_1/D_2. w = cells of the grid of mesh g_0.
**Step 1 (poor windows).** Corollary 1 with D = D_1; n_K. If #{K ∈ 𝒦 : n_K < ν} ≥ ½#𝒦: every D_1-window contains the centres of ≤ ν+1 of these K, so N(D_1) ≥ cpN(h)/ν ≥ T^{−5c_2−e_ν−o(1)}N(h) ≥ (h/D_1)^{1/16}N(h): (BL) holds. So let 𝒦′ := {K ∈ 𝒦 : n_K ≥ ν} have ≥ ½pN(h) elements. The exceptional clusters of Corollary 1 with n_K ≥ ν are ≤ CΣ_Vn_V^{1−η/2} ≤ Cν^{−η/2}N(h) ≤ pN(h)/8 in number, and hull K ≤ hT^{3c_2} ≤ hν^η.
**Step 2 (levels).** Fine cells U_0: grid of mesh g_y; N_* := number of the U_0 that meet Σ; by (8) N_* ≤ C𝖬|S_{D_2}| ≤ C𝖬hT^{1/2}N(h). ϑ_i := (i+1)C_6(log T)²,
 Σ^{(i)} := ∪{Σ∩U_0 : ∫_{Σ∩U_0}|f^|² ≥ e^{ϑ_i}δ/N_*}, 0 ≤ i ≤ I := (log T)^{10}.
 Σ^{(i)} decreases with i, ∫_{Σ∖Σ^{(i)}}|f^|² ≤ e^{ϑ_i}δ, ϑ_I ≤ (log T)^{13}.
**Step 3 (many rich w).** N_w^{(i)}(g) := |Σ^{(i)}_g∩w|/g. W_i := {w : N_w^{(i)}(g_1) ≥ ν^{c/2}}, decreasing in i. *Claim:* #W_i ≥ p_1hN(h) for all i ≤ I.
 *Proof.* Corollary 1 with Σ′ = Σ^{(i)}, D = D_1, Z = ∪W_i, Λ_0 ≤ 3e^{ϑ_i}δ. For all but pN(h)/8 clusters Λ_K ≤ T³e^{ϑ_i}δ/(pN(h)). So some K ∈ 𝒦′ is not exceptional and has
 c(K) ≤ C|S∩K|{|Z|+|Σ^{(i)}_{g_1}∖Z|n_K^{1−c}}+ϑ_i+C(log T)²; the last two terms are ≤ ½c(K) by (2.1). So by (2.1) |Z|+|Σ^{(i)}_{g_1}∖Z|n_K^{1−c} ≥ cpTN(h).
 At most C𝖬hN(h) cells w meet Σ [(8), k/g_0 ≤ h]. So |Σ^{(i)}_{g_1}∖Z| ≤ Cg_1ν^{c/2}𝖬hN(h); n_K^{1−c} ≤ 4(D_1/h)ν^{−c}; the product is ≤ Ck_1𝖬ν^{−c/2}N(h) ≤ ½cpTN(h). Hence |Z| = (k_1/h)#W_i ≥ ½cpTN(h). ∎
 𝒲* := W_I ⊂ W_i for all i.
**Step 4 (dual count: rich windows w cannot be dusty).** Smoothed quantities: Ā_w^{(i)}(g) := Σ_j2^{−|j|}|Σ^{(i)}_g∩(w+jg_0)|, N̄ := Ā/g; n̄_w^{(i)}(g) := Σ_j2^{−|j|}(half the number of end points of components of Σ^{(i)}_g in w+jg_0). Ā_w(2g) ≤ Ā_w(g)+4gn̄_w(g). g runs through the dyadic multiples of g_y in [g_y,g_0]. w is *dusty* at (i,g) if n̄_w ≥ φN̄_w and N̄_w ≥ ν′.
 *Claim.* Let 𝒲′ ⊂ 𝒲* be a set of w that are dusty at (i,g), #𝒲′ ≥ #𝒲*/(log T)³. Then N̄_w^{(i+1)}(g) ≤ (1−φ/40)N̄_w^{(i)}(g) for at least half of the w ∈ 𝒲′.
 *Proof.* As N̄_w ≥ ν′, g ≤ 3g_0/ν′. Components of Σ_g^{(i)} longer than 40g/φ have together at most ¼φN̄_w of n̄_w; so ≥ ½φN̄_w comes from *short* components, assigned to the cell of their left end. The |j| > 3log₂T and the pairs (w,j) with 2^{−|j|}m_{w,j} < φN̄_w/(1000 log T), m_{w,j} = number of short components in w+jg_0, are neglected. For the other pairs
 (3.1) n_{w,j} := |Σ_g^{(i)}∩3(w+jg_0)|/g ≤ C2^{|j|}N̄_w ≤ C(log T)φ^{−1}m_{w,j}, m_{w,j} ≥ ν′T^{−c_2/100}.
 We may assume that N̄_w and the weighted number Σ_j2^{−|j|}m_{w,j} vary at most by the factor 2 over 𝒲′ (dyadic classes; O(log T) many; classes with < #𝒲′/(log T)^2 elements are neglected). For fixed j and m = 2^a let 𝒲′_{j,m} = {w : m ≤ m_{w,j} < 2m}; the w that lie in a class with fewer than #𝒲′/(log T)^4 elements for some j are neglected (≤ #𝒲′/log T of the w). 𝒰 := the set of the parts U = Σ^{(i)}∩(short component) for (w,j), w ∈ 𝒲′_{j,m}; #𝒰 ≥ m#𝒲′_{j,m} ≥ m p_1hN(h)(log T)^{−10} ≥ T^{−2}N_*.
 Corollary 1 with S and Σ exchanged: f^1_{Σ^{(i)}} ∈ L²(Σ^{(i)}), leak off S ≤ 4e^{ϑ_i}δ, windows of length g_0, Z = ∅, thickening of S by k_1/g_0 = h. The exceptional U are ≤ Cn_{w,j}^{1−η/2} ≤ m/1000 per window. For all but #𝒰/1000 of the others the local leak is ≤ T^5e^{ϑ_i}δ/N_*, so
 (3.2) log(N_*∫_U|f^|²/δ) ≤ x_U+ϑ_i+C(log T)², x_U := C|U∩Σ^{(i)}|·hN(h)·(m log T/φ)^{1−c} [|S_{2h}| ≤ 2hN(h)].
 *x_U ≤ (log T)² for all but #𝒰/100 of the U:* x_U ≥ T² holds for ≤ #𝒰/1000 of them, as |Σ| = T. Otherwise a dyadic X ∈ [(log T)²,T²] has #𝒰_X ≥ #𝒰/(log T)², 𝒰_X = {X ≤ x_U < 2X} (not exceptional, (3.2)). Their measure is ≥ #𝒰_X·cX/(hN(h)(m log T/φ)^{1−c}) ≥ p_1m^cX(log T)^{−15}. By (M) for Σ and (3.2) κ × measure ≤ 2X+ϑ_i+C(log T)² ≤ X(log T)^{12} if b ≤ ½ in (M) [there are ≤ 3N_* sets U]; if b > ½, then 2X+ϑ_i+C(log T)² ≥ E−2, X ≥ E/3, and κ × measure ≤ κT ≤ E ≤ 3X. So m^c ≤ (log T)^{30}/p_1 ≤ T^{6c_2}; but m^c ≥ ν′^cT^{−c_2/100} ≥ T^{6.9c_2}. Contradiction.
 So for almost all U ∫_U|f^|² ≤ e^{ϑ_i+C(log T)²}δ/N_* < e^{ϑ_{i+1}}δ/N_* (C_6 large), and U∩Σ^{(i+1)} = ∅. Every component that disappears takes a length ≥ g from Σ_g near its left end. In each class (j,m) at most the part 1/50 of 𝒰 remains. Call (w,j) bad if more than m_{w,j}/2 components remain; so in each class the sum of m_{w,j} over the bad w is ≤ 2#𝒰/50. With M_w := Σ_j2^{−|j|}m_{w,j} (pairs that are not neglected) we get Σ_wΣ_{j bad}2^{−|j|}m_{w,j} ≤ (1/25)Σ_wM_w. As the M_w differ at most by a factor 2, the bad pairs carry more than M_w/2 for at most 4/25 of the w. For all other w at least ¼ of the weighted short components disappear; so for at least half of the w ∈ 𝒲′ Ā_w^{(i+1)} ≤ Ā_w^{(i)}−φgN̄_w/40 [weight ≥ ½·2^{−|j|}, number ≥ ¼·(½−1/50)φN̄_w]. ∎
**Step 5 (a good level).** Q_i := Σ_{w∈𝒲*}Σ_glog(2+N̄_w^{(i)}(g)) ∈ [0,C(log T)²#𝒲*], decreasing in i. If for some g the w ∈ 𝒲* that are dusty at (i,g) are ≥ #𝒲*/(log T)³ in number, then Q_i−Q_{i+1} ≥ c#𝒲*/(log T)³. This happens for ≤ C(log T)^5 < I values of i. Fix another i. Then at least half of the w ∈ 𝒲* are dusty at NO dyadic g ∈ [g_y,g_0].
**Step 6 (solid windows, end).** Let w be one of these. N̄_w(g_1) ≥ ν^{c/2} (w ∈ W_i), so N̄_w(g) ≥ cν^{c/2} ≥ ν′ for g_y ≤ g ≤ g_1 [g_1-separated points of Σ^{(i)} near w: each gives a length g in Σ^{(i)}_g], and n̄_w(g) < φN̄_w(g) there: Ā_w(2g) ≤ (1+4φ)Ā_w(g). So Ā_w(g_1) ≤ 4T^{6φ}Ā_w(g_y) [g_1 need not be a dyadic multiple of g_y: one doubling more], that is N̄_w(g_y) ≥ ¼T^{−6φ}N̄_w(g_1)g_1/g_y ≥ ¼T^{1/2−ε_1−6φ} [N̄_w(g_1) ≥ 1]. Sum over ≥ ½p_1hN(h) cells w: 3N_Σ(g_y) ≥ ⅛p_1hN(h)T^{1/2−ε_1−6φ}. By (8) N_Σ(g_y) ≤ 𝖬|S_{D_2}| = 𝖬hT^{1/2}N(D_2). Hence
 N(D_2) ≥ T^{−ε_1−6φ−6c_2}N(h) ≥ T^{−1/32}N(h) = (h/D_2)^{1/16}N(h) [ε_1+6φ+6c_2 ≤ 0.017 < 1/32]. ∎ (BL) is proved. All steps are symmetric in S and Σ (dilate so that |Σ| = 1, |S| = T).

## Part 5. From the block lemma to Theorem K (line M)
S, Σ ⊂ ℝ measurable, 0 < |S|, |Σ| < ∞; E(S,Σ) = log(1/δ), δ = 1−‖P_SQ_Σ‖²; S_h = S+(−h/2,h/2).

### 1. What is quoted
(N) E(S,Σ) ≤ C_0|S||Σ|+C_0.
(T10) Theorem 10 of [A] with κ_f, see Part 0: there is an absolute c_* > 0; for ε ∈ (0,1] there is C(ε) such that, with T = |S||Σ| and q = exp(−T^{c_*/2}), |S_{q|S|}| ≤ (1+ε/(20C_0))|S| and |Σ_{q|Σ|}| ≤ (1+ε/(20C_0))|Σ| imply E(S,Σ) ≤ (κ_f+ε)T+C(ε).
*Maximizers* (Part 3, Section 1). ω_* := limsup_{T→∞} sup{E(S,Σ)/T : |S||Σ| = T} (= κ* of Part 0). If ω_* > κ_f, fix κ ∈ (κ_f,ω_*). There are pairs (S,Σ) of finite unions of intervals, exact maximizers of E−κ|S||Σ| in finite classes, normalized to |S| = 1, |Σ| = T, with T arbitrarily large and E(S,Σ) ≥ κT. In this part "maximizer" means such a pair. Put k = ⌈C_2T⌉ (C_2 absolute),
 N(h) = |S_h|/h, N_Σ(g) = |Σ_g|/g, n_S(h), n_Σ(g) = number of the components of S_h, Σ_g.
(T4) Part 3, Theorem 4: with 𝖬 = C(log T)^4, for all l > 0: at most 𝖬|Σ_{k/l}|/T cells of a grid of length l meet S, and at most 𝖬|S_{k/l}| cells of a grid of length l meet Σ. Hence
 (1.1) N(l) ≤ 2𝖬|Σ_{k/l}|/T, N_Σ(l) ≤ 2𝖬|S_{k/l}|.
(T5) Part 3, Theorem 5: for 0 < ε_5 ≤ 1/10, 2 ≤ K_0 ≤ T^{1/4}, h_1 = sup{h : |S_h| ≤ 1+ε_5}, h_M = sup{h : |S_h| ≤ K_0}: log(h_M/h_1) ≤ C(ε_5)K_0³(log T)^{12}. The same for Σ with |Σ_g|/T.
**(BL) Block lemma [proved in Part 4 for r = 1/16, which is enough].** *For r ∈ (0,1/8] there are y_0 ∈ (0,1/2], θ_0 ∈ (0,ry_0/16] (θ_0 may be taken as small as we like, with the same y_0) and T_0 such that for every maximizer with T ≥ T_0 and every h > 0 with*
 N(h) ≥ T^{10}, n_S(h) ≥ T^{−θ_0}N(h)
*there is h′ ∈ [hT^{y_0},hT] with N(h′) ≥ n_S(h)(h/h′)^r. The same with S and Σ exchanged (N_Σ, n_Σ).*
[In words: if a part T^{−θ_0} of the h-cells of S are separate clusters, then their number decreases only slowly when h grows.]

**Elementary facts.** (1.2) N is continuous and nonincreasing [|S_{ah}| ≤ a|S_h| for a ≥ 1]. (1.3) |S_{2h}| ≤ |S_h|+h n_S(h) [each component of S_h grows by h], so N(2h) ≤ ½(N(h)+n_S(h)).

### 2. Clusters stay clusters
**Lemma 1.** Assume (BL) for r ∈ (0,1/8], with y_0, θ_0, T_0. Let (S,Σ) be a maximizer, T ≥ C(r,y_0,θ_0), h_0 > 0 with n_S(h_0) ≥ T^{−θ_0}N(h_0). Then for all h ≥ h_0
 (2.1) N(h) ≥ N(h_0)(h/h_0)^{−3r}T^{−11}.
*Proof.* Call h > 0 *good* if n_S(h) ≥ T^{−θ_0}N(h).
 *Claim.* If h is good and N(h) ≥ T^{10}, there is a good h″ ∈ [hT^{y_0/2},hT] with N(h″) ≥ N(h)(h/h″)^{3r}.
 Let h′ be as in (BL), h″ := the largest good number among h, 2h, 4h, … that is ≤ h′. For the numbers x = 2^jh with h″ < x ≤ h′ (1.3) gives N(2x) ≤ ½(1+T^{−θ_0})N(x). Let x_1 = 2h″ and let x_2 be the largest of the numbers 2^jh with x_2 ≤ h′. If x_1 ≤ x_2: N(h′) ≤ N(x_2) ≤ (½(1+T^{−θ_0}))^{log_2(x_2/x_1)}N(x_1), and x_2/x_1 ≥ h′/(4h″). As log_2(h′/h) ≤ 2log T, the factors (1+T^{−θ_0}) give together at most 2. So in all cases
  N(h′) ≤ 8(h″/h′)N(h″).
 On the other side N(h″) ≤ N(h) ≤ T^{θ_0}n_S(h) ≤ T^{θ_0}(h′/h)^rN(h′). Together h′/h″ ≤ 8T^{θ_0}(h′/h)^r. As T^{y_0} ≤ h′/h, 8T^{θ_0} ≤ (h′/h)^{2θ_0/y_0} ≤ (h′/h)^{r/8} for large T; so h′/h″ ≤ (h′/h)^{9r/8} ≤ (h′/h)^{1/4}, and h″/h ≥ (h′/h)^{3/4} ≥ T^{y_0/2}. Finally
  N(h″) ≥ N(h′) ≥ n_S(h)(h/h′)^r ≥ T^{−θ_0}N(h)(h/h′)^r ≥ N(h)(h/h′)^{r+θ_0/y_0} ≥ N(h)(h/h″)^{(4/3)(17/16)r} ≥ N(h)(h/h″)^{3r}. This is the claim.
 Start with h_0 and apply the claim again and again: good numbers h_0 < h_1 < h_2 < …, h_{i+1} ∈ [h_iT^{y_0/2},h_iT], N(h_i) ≥ N(h_0)(h_i/h_0)^{−3r}, as long as N(h_{i−1}) ≥ T^{10}. Since N(h) → 1 and N(h_0) < ∞ we may stop at the first i = I with N(h_I) < T^{10} [if N(h_0) < T^{10}, I = 0]; it exists, because h_i → ∞.
 Let h ≥ h_0. If h ≤ h_I, h ∈ [h_i,h_{i+1}] for some i < I, so N(h) ≥ N(h_{i+1}) ≥ N(h_0)(h_{i+1}/h_0)^{−3r} ≥ N(h_0)(h/h_0)^{−3r}T^{−3r}. If h > h_I, N(h) ≥ 1 ≥ T^{−10}N(h_I) ≥ T^{−10}N(h_0)(h_I/h_0)^{−3r}. In both cases (2.1). ∎

### 3. The start
**Lemma 2.** Let 0 < ε_5 ≤ 1/10, θ_0 ∈ (0,1). For every maximizer with T ≥ C(ε_5,θ_0) there is h_0 with n_S(h_0) ≥ T^{−θ_0}N(h_0),
 1 ≤ |S_{h_0}| ≤ T^{θ_0/10}, h_1 ≤ h_0 ≤ h_1exp(T^{θ_0/2}), h_1 = sup{h : |S_h| ≤ 1+ε_5}. The same for Σ: g_0 with n_Σ(g_0) ≥ T^{−θ_0}N_Σ(g_0), T ≤ |Σ_{g_0}| ≤ T^{1+θ_0/10}, g_1 ≤ g_0 ≤ g_1exp(T^{θ_0/2}), g_1 = sup{g : |Σ_g| ≤ (1+ε_5)T}.
*Proof.* K_0 := T^{θ_0/10} ∈ [2,T^{1/4}], h_M := sup{h : |S_h| ≤ K_0}. By (T5) log(h_M/h_1) ≤ C(ε_5)T^{3θ_0/10}(log T)^{12} ≤ ¼T^{θ_0/2}. Suppose n_S(h) < T^{−θ_0}N(h) for all h = 2^jh_1 ≤ h_M, j ≥ 0. By (1.3) |S_{2h}| ≤ (1+T^{−θ_0})|S_h| for these h; so |S_{h_M}| ≤ (1+ε_5)exp(T^{−θ_0}(2T^{θ_0/2}+1)) ≤ 1+2ε_5 < K_0 = |S_{h_M}|, a contradiction. So one of these h can be taken as h_0. ∎

### 4. The theorem
**Theorem K.** For every ε > 0 there is C(ε) such that for ALL measurable S, Σ of finite measure
 E(S,Σ) ≤ (κ_f+ε)|S||Σ|+C(ε). In particular ω_* = κ_f [κ_f ≤ ω_*: Part 0].
*Proof.* Suppose ω_* > κ_f; κ ∈ (κ_f,ω_*), ε := min{1,(κ−κ_f)/2}, ε_5 := ε/(20C_0), r := 1/16. Take y_0 from (BL) and θ_0 ≤ min{ry_0/16,c_*/4}. Let (S,Σ) be a maximizer with large T; h_0, g_0, h_1, g_1 from Lemma 2, ρ := log(k/(g_0h_0)).
 *Step 1: ρ ≤ 80 log T.* Suppose ρ > 80 log T; then h_0 < k/g_0. By Lemma 1 and (1.1) with l = k/g_0
  N(h_0)e^{−3rρ}T^{−11} ≤ N(k/g_0) ≤ 2𝖬|Σ_{g_0}|/T ≤ 2𝖬T^{θ_0/10}, and N(h_0) ≥ 1/h_0. So log(1/h_0) ≤ 3rρ+12 log T.
 In the same way (Lemma 1 for Σ; g_0 < k/h_0) N_Σ(g_0)e^{−3rρ}T^{−11} ≤ N_Σ(k/h_0) ≤ 2𝖬|S_{h_0}| ≤ 2𝖬T^{θ_0/10}, N_Σ(g_0) ≥ T/g_0, so log(T/g_0) ≤ 3rρ+12 log T. The sum is
  ρ−log(k/T) = log(T/(g_0h_0)) ≤ 6rρ+24 log T, that is (5/8)ρ ≤ 25 log T, ρ ≤ 40 log T: a contradiction.
 *Step 2: no fine structure.* S_{h_0} ≠ ∅ is a union of intervals of length ≥ h_0, so h_0 ≤ |S_{h_0}| ≤ T; g_0 ≤ |Σ_{g_0}| ≤ T². With Step 1 h_0 = ke^{−ρ}/g_0 ≥ T^{−82}, g_0 = ke^{−ρ}/h_0 ≥ T^{−81}. By Lemma 2 h_1 ≥ T^{−82}exp(−T^{θ_0/2}), g_1 ≥ T^{−81}exp(−T^{θ_0/2}). As θ_0 ≤ c_*/4, for large T both are larger than q = exp(−T^{c_*/2}), resp. qT. So |S_q| ≤ |S_{h_1}| = 1+ε_5 and |Σ_{qT}| ≤ (1+ε_5)T: the hypotheses of (T10).
 *Step 3.* κT ≤ E(S,Σ) ≤ (κ_f+ε)T+C(ε) ≤ ½(κ_f+κ)T+C(ε), so T ≤ 2C(ε)/(κ−κ_f). But T is arbitrarily large. This contradiction shows ω_* ≤ κ_f.
 *Uniform constant.* ω_* ≤ κ_f means: for every ε > 0 there is T_ε with E(S,Σ) ≤ (κ_f+ε)|S||Σ| for |S||Σ| ≥ T_ε. For |S||Σ| < T_ε use (N): C(ε) := C_0T_ε+C_0.
 *Finite unions suffice.* ω_* was defined with all measurable sets; the classes of Part 3 contain only finite unions. This is no loss: ‖P_SQ_Σ−P_{S′}Q_{Σ′}‖ ≤ ‖(P_S−P_{S′})Q_Σ‖_{HS}+‖P_{S′}(Q_Σ−Q_{Σ′})‖_{HS} ≤ (|SΔS′||Σ|)^{1/2}+(|S′||ΣΔΣ′|)^{1/2}. So for finite unions (of cells of fine grids) with |SΔS_n| → 0, |ΣΔΣ_n| → 0 we have δ(S_n,Σ_n) → δ(S,Σ) and |S_n||Σ_n| → |S||Σ|. ∎

### 5. Remarks
(a) (BL) is used only for scales h between h_0 and k/g_0 (and the same for Σ).
(b) The constants: r = 1/16 is enough. So (BL) is needed for ONE value of r only, with some y_0 > 0 and some θ_0 ≤ min{y_0/256,c_*/4}.
(c) The numbers of components of S and Σ, the range of scales and the number of steps do not occur anywhere.

# Differences against all_sets_C.md
Old file: md5 a4b3b38b64c3f73edd90f76d8c355484. H1, H2 = n131_allsets_audit_hostile_1.md, _2.md. "R" = number in repairs_all_sets_C.md (R1–R15 md5 7a886b05fef7f92481bd3e1902506134, R16 added). No estimate has changed. Statements that changed: Theorem 12 (n minimal), Corollary 1 (wider scope), (T10) and Theorem K (κ_f in the place of π, no hypothesis).

| fix | place | change |
|---|---|---|
| H2 Section 5, line B (KAPPA_F_B.md) | Part 0; Part 3, Section 1; Part 4, Section 0; Part 5 | statement without (FC): κ_f in the place of π; (FC) ⇒ π is Corollary 1; Corollary 2 (fixed shapes) new; ε/(20C_0) in the place of ε/20 |
| – | Part 0 | black box is now ASSEMBLY_5_B.md (version 4 with the repairs of its audits); H1-F8 (R3) is contained in it (its fix A1) |
| H2-F1 (R1) | Part 0, Grids | cells below the mesh |
| H1-F3 (R2) | Part 1, Lemma G | which c_6 |
| blind reader 2, Remark 1.6 (R16) | Part 2, Theorem 12, statement | n is the smallest number with β < s_{n+1}; before, only β < s_{n+1} was written, and the statement was false for larger n. The proof (Step 6 of Appendix C, "n minimal") and all applications (k ≤ n_β) had this already |
| H1-F1 (R4) | Part 2, cutting down | Lewy–Stampacchia inequality |
| H1-F2 (R5) | Part 2, choice of J_l | order of the constants, D_J open, Dynkin's formula |
| – | Part 2, end | remark: shorter independent proof of the blind reader; credit |
| H2-C4 (R6) | Part 3, Theorem 4 | choice of I; form (4.4) of Lemma T11 |
| H2-C2, C6 (R6) | Part 3, Theorem 5 | T ≥ T_0(ε_5); source of the Turán inequality |
| H1-F5 (R7) | Part 4, Theorem 12′ (i) | size classes |
| H1-F6 (R8) | Part 4, Theorem 12′ (ii), (iii) | explicit Flux lemma in the place of "word for word"; Z^W |
| H1-F9, H2-C1 (R10) | Part 4, Corollary 1 | marked point of K |
| H2-F3 (R9) | Part 4, Corollary 1 | scope: arbitrary finite unions |
| H1-F4 (R11) | Part 4, Corollary 1, proof | bounded n_K |
| H1-F7 (R12) | Part 4, Corollary 1, last sentence | reason corrected |
| H2-F2, H1 Section 7(4) (R13) | Part 4, Lemma 2 | w_j for large j |
| H2-F4 (R14) | Part 4, Step 4 | count of the bad pairs (w,j) |
| H2-C3 (R15) | Part 4, Step 4 | E−2 |
| H2-C5 (R15) | Part 4, Step 6 | one doubling more; factors ¼, ⅛ |
