Curated by Paata Ivanisvili

# N131, all sets: hostile audit, part 1 (Lemma G, windows; Theorem 12; Theorem 12′ and Corollary 1)

Frozen target: `n131_allsets_audit_version/all_sets_C.md` (md5 a4b3b38b64c3f73edd90f76d8c355484), "[t]"; black box `ASSEMBLY_4_B.md` (md5 d62b0d4b0a9365c4f9b8b7aa1de92b7e), "[A]". Checksums verified. My part: Part 1, Part 2, Part 4 Sections 0 and 1. Not mine: Part 3, Part 4 from Section 2 on, Part 5, and [A] Parts I to III (I use from [A] Sections 3, 4, 6, 5.1, 5.2 and Appendices B, C and check only how they are used).
Hostile auditor 1, 30/31 December 2026, 23:54 to 00:16 PT.

## 0. Verdict table

| Statement | Verdict |
|---|---|
| Part 1, Lemma G | VALID WITH FIXES (F3: c_6 must be the constant of Theorem 12′; F8: one sentence in the proof of the quoted Lemma 3 of [A]) |
| Part 1, windows | VALID |
| Part 2, **Theorem 12**: (6.1) to (6.8), induction, end | VALID (F1, F2: two clarifying sentences; the constants are chosen without a circle, nothing at bad levels is used) |
| Part 4, Section 0 (quotes, parameters) | consistent |
| Part 4, Section 1, **Theorem 12′** | VALID WITH FIXES (F5: size classes; F6: Z^W and an explicit flux lemma instead of "word for word") |
| Part 4, Section 1, **Corollary 1**, both versions | VALID WITH FIXES (F4: bounded n_K; F7: last sentence; F9: the window may be the one of the left end point, as Section 3 needs it) |

No fatal error and no gap. All fixes are changes of wording; no estimate changes. Constants: c_6 (absolute, Theorems 12, 12′) → C_F → K_1 → η → κ → θ → n_1 → c, C of Lemma G → e_ν, c_2, p, p_1, ν′ of Part 4. c_6 does not depend on anything that is chosen later.

## 1. Part 1: Lemma G and the windows

| Step | What I checked | Result |
|---|---|---|
| Order of the constants | c_6; C_F ([A], Lemma 3, absolute); K_1 = ⌈16C_F/c_6⌉; η = 2^{−2K_1−10}; κ; θ = κ/2; n_1; at last c, C. In the later parts c, η come before c_2, p, p_1, ν′ | consistent, if c_6 is the constant of the version that is applied, that is of Theorem 12′ (F3) |
| [A], Lemma 3 (source of t_m, C_F) | proof read again. The sentence "all gaps are gaps of the original family, two of them are equal or disjoint" is not exact (short members inside a gap differ from option to option), but dist(G,G′) ≥ s for i′ ≤ i−p−1 is true: in option i the set G′ contains no member ≥ s, and the ≥ s-neighbours of G lie in members of option i′ which are ≥ s; a gap of option i′ inside G is ≤ \|G\| < \|G′\| | correct |
| j_K ≤ ηlog₂n+C | κ2^jh ≥ 4hn^η; for j ≥ j_K \|hull K\| ≤ κs_j/4: K is not in the class ≥ s_j | correct |
| K is never swallowed | the gap G ∋ K has \|G\| ≥ κs_j > θs_j ≥ t_ms_j at a good level (or is unbounded) | correct |
| Families that depend on K | the family is a function of (j_K,σ) only (options t_m are determined by the current family). Theorem 12 is applied to each K separately with the block I = hull K, so different families do no harm | correct |
| Count for fixed j_K | own proof of [A], Lemma 4, with levels j_K, …, J instead of 5, …, J: one run gives one gap G, \|G\| < 2κ2^{−ℓ}s⁺, with both neighbours ≥ s⁺; later runs give strictly larger gaps (a good level s > s_j lies between, there \|G\| < κs_j would contradict \|G\| ≥ κs); K+(−h/2,h/2) ⊂ G. Total ≤ (8κ)^r2^{−m}A_J; Σ over σ ≤ (1+(8κ)^{1/2})^{2J} | correct |
| Sum over j_K | ≤ J values, each ≤ 4nh·n^{−η} in S′_h, each cluster has length ≥ h there: ≤ 4Jn^{1−η} ≤ Cn^{1−η/2} | correct |
| Distances after the filling | after level k ∈ 𝒢 all gaps between neighbours ≥ s_k are > t_ks_k (the gap of K included). End pieces: if two final members ≥ s_k are neighbours in this class, their end pieces at level k are ≥ s_k (later joins use only members ≥ s_j > s_k at both ends), and no member ≥ s_k was in between | correct |
| Θ ≥ Θ_0/2 | losses: last 4K_1 levels of complete stretches ≤ Θ_0/8 (n_1 ≥ 32K_1), last stretch ≤ θn_1, bad levels ≤ θηJ, levels < j_K. Θ_0 ≥ 2^{−K_1−3}θJ against θ(2ηJ+C), 2^{−2K_1−9} ≤ 2^{−K_1−7} | correct: even Θ ≥ ¾Θ_0 |
| β/h | above n_β nothing is filled (all members stay < s_j), so β ≤ nh·exp((c_6/16)(Θ_0+n_1θ)) | correct |
| n_β < J/8, β < 2h | β/h ≤ 2^{J/8+1} ≤ Cn^{1/4}; bracket ≤ C | correct |
| φ_w | support (−B/2,B/2); on w sinc(y)^{2k′} with \|y\| ≤ k′^{−1/2}; for \|x−c_w\| ≥ ⅔D \|y\| ≥ 4e/3, 2k′log(4e/3) ≥ 5.1C_0T | correct |
| j_w, leak_w | dist(c_w,V) ≤ D/3, x ∉ 3V ⟹ \|x−c_w\| ≥ ⅔D; ≤ 2 windows V for each w | correct |
| K ⊂ 3V, ∫_K\|f\|² | hull ≤ D/4, centre in V: K ⊂ V+(−D/8,D/8), w ∩ K ≠ ∅ ⟹ dist(c_w,V) ≤ D/8+\|w\|/2 | correct |
| ΣΛ_K ≤ T²Λ_0 | \|w\| ≤ Ch, since D ≤ hT^{1/2}: a w meets ≤ C clusters | correct |

*Simulation (moderate constants κ = .05, .1, θ = κ/2, families with nested gaps):* 66,095 clusters, 31,281 of them with bad levels, up to 5 bad runs: K was never swallowed, no distance < t_ks_k, and (total length of all K with the same (j_K,σ))/((8κ)^r2^{−m}A_J) ≤ .07.

**Verdict: Lemma G VALID WITH FIXES (F3: which c_6; F8: a sentence in the quoted Lemma 3). Windows: VALID.**

## 2. Part 2, Theorem 12 (all of 2.1)

| Step | What I checked | Result |
|---|---|---|
| Steps 1, 2 of Appendix C with λ = κ_0+ℓ_1, r = Aℓ³/h | Read again line by line. (5.1): r is used only in t^{A_0}e^{−ℓ_1}/r ≤ ½πγ_k; γ_kr ≥ hr = Aℓ³. (5.2): "V > 0 ⟹ M ≥ λ−κ_0 ≥ ℓ_1", κ_kA/r ≤ ¼πγ_k ⟸ r ≥ Cκ_0/h. The number D_2 (hence t_min) enters only in the third claim, in the form M−m_k^+ ≤ κ_k/ϵ_k | correct for ALL levels, good or bad, with γ_k ≥ h |
| γ_k | a block of length ≥ s_k has length ≥ s_i for i ≤ k; so distance ≥ t_is_i for every good i ≤ k. h ≤ γ_k ≤ s_k, nondecreasing | correct; no condition at bad levels |
| D_J | {k* > J} = {V_0 > max_{k≤J}Y_k}, so D_J = Σ^+∪({V > 0}∩{V_0 > max_{k≤J}Y_k}) is open; "up to finitely many points" (Appendix C) is not needed | correct (F2) |
| b_J | Λb_J ≤ πs_{J+1}; b_J ≤ (M−λ)^+ ≤ V; on E_J either V = 0, or V_0 = Y_{k*}, k* ≤ J, m_J^+ ≥ m_{k*}^+ ≥ M−κ_{k*}/ϵ_{k*}, V_0 ≤ M+κ_0 | correct |
| (6.1) | κ_i/ϵ_i = 16κ_is_{i+1}/γ_i ≤ 32κ_0s_J/h, i ≤ J | correct; q ≤ r |
| (6.2) | own proof below, D ⊂ D′ is enough | correct |
| (6.3) | own proof below (Lewy–Stampacchia) | correct; one reference should be added (F1) |
| (6.4) | N[D,τ]+(−4q,4q) ⊂ {maximal function of 1_D ≥ τ/5}; the term \|𝒟_{l−1}\| is one of the terms of the sum | correct |
| (6.5) | Y_{l′} ≤ V−b_{J_{l′}} ≤ D^{(J_{l′})} on E_{J_{l′}} (b_{J_{l′}} ≤ V_{l′} by (6.3)); maximum principle in D_{J_{l′}}∩𝒟_{l′}; symmetry of G_D; l′ < l: ρ = q/(8τ)+q gives the interval of length q/(4τ) in N[𝒟_{l′},τ], if τ ≤ 3/8 | correct |
| (6.6) | signs and supports: ψ_l = 1 on 𝒟_{l−1}, ψ_l = 0 off 𝒟_l, ∫ΛY = 0; off 𝒟_{l−1} ΛV_{l−1} = ΛV+ΣX_{Y_{l′}} with ΛV ≤ 0 | correct |
| (6.7) | S_l ≤ πs_{J_l+1}\|𝒟_l\|+Σ_{l′≤l}∫_{ℝ∖𝒟_l}X_{Y_{l′}}; ∫_{ℝ∖𝒟_l}g_0 ≤ ∫_{ℝ∖𝒟_l}(−ΛV) = ∫_{ℝ∖𝒟_l}(−ΛV_l)+ΣX | correct |
| (6.8) | J ∈ W, J < k = k*(ξ), i = largest good level ≤ k, so J ≤ i: t̃_Js_J ≤ 2^{−(i−J)/2}t_is_i, sum ≤ 3.5γ_k | correct, also if k itself is bad |
| Windows W_l | one cycle uses ≤ m_2+Θ_1+1 of Θ, L ≥ Θ/(m_2+Θ_1+1)−1; J_{l′}−J_l ≥ m_2(l−l′), also for l′ = 0 (J_0 = n+1) | correct |
| Induction | l = 0: C_9 ≤ K, T_0 = ε_3KT_0. T_l uses B_{l−1}, T_{l′} (l′ < l); B_l uses T_l, T_{l′}, B_{l′−1}: no circle. Σ(2/3)^i = 3: C_9ε_3+3C_9τ_0(ε_3+4/3) ≤ 1 | correct |
| Order of the constants | C_9 [from (6.2), (6.5), (6.6), valid for all τ_0 below an absolute number]; τ_0 = 1/(10C_9); ε_3 = 1/(2C_9), K = 1/ε_3; Θ_1 ≥ C/(τ_0ε_3); m_2 with C2^{−m_2}/τ_0 small; c_7 = 1/(m_2+Θ_1+1); c_6 = c_7log(4/3) | no circularity; nothing depends on t_k, Σ, K_1, η, θ |
| End | g_0 ≥ ¼πh on {V > 0}∖Σ^+; T_0/h ≤ C\|Σ^+\|(1+β/h); L = 0 is covered by ∫g_0 ≤ S_0 | correct |
| "Nothing at bad levels is used" | They occur only as possible values of k*(ξ); there one uses ΛV ≤ −¼πγ_{k*} with γ_{k*} ≥ γ_i, i the last good level | correct |

**Verdict: Theorem 12 is VALID** (F1, F2: two clarifying sentences).

## 3. Part 4, Sections 0 and 1

**Section 0 (quotes, parameters).** (8) is Theorem 4 of Part 3 (|S_l|/l ≤ 2·number of l-cells; |Σ_g| = gN_Σ(g) ≤ 𝖬kN(k/g)). (M) is Lemma 1 of Part 3 with 2a ≤ 1. The last sentence of (M) needs the form κT|𝒦| ≤ 3a/δ of that lemma (the "+1" form would not give it); it is there. Parameters: ν^{η/2} = T^{e_νη/2} ≥ T^{50c_2} = T^{e_νc²η/2}; ν^{c/2} = T^{e_νc/2} ≥ T^{50c_2/c} = T^{e_νcη/2} ≥ T^{7c_2/c+c_2}; ν′^c = T^{7c_2}: correct.

| Theorem 12′: step | What I checked | Result |
|---|---|---|
| (i) Φ_W | 1_W∗χ, χ^∨ supported in (−h/T²,h/T²), \|χ(ξ)\| ≤ C exp(−(T^{−2}h\|ξ\|)^{1/2}): exists for every constant in the exponent (∫\|x\|^{1/2}(1+x²)^{−1}dx < ∞; products of sinc functions with widths c/j², j ≥ j_0) | correct |
| ΣΛ_W ≤ CΛ_0 | far part: exponent (T^{−2}h·T^6/h)^{1/2} = T², so Σ_W ≤ Ce^{−T²}‖f‖² ≤ e^{−3C_0T}‖f‖² | correct |
| blocks I′ | distances ≥ (1−2T^{−2})·old, spectrum type ≤ π(s_{k+1}+2h/T²) | correct if the classes are those of the ORIGINAL lengths \|I\| (F5) |
| ℓ = C log T | blocks ≤ T²+1, β/h ≤ T²; h/β′ ≤ T² (\|I′\| ≥ 2h/T²); Σ^W in an interval ≤ CT^6/h, after adding the 1/h-cells ≤ CT^6 components; log(norm²/leak) ≤ 4C_0T | correct; nothing about \|Σ\|, #Σ is needed |
| (ii) V ≤ H_1 | Σ_I‖F_I^W‖² = ‖ΣF_I^W‖² ≤ e^{4C_0T}Λ_W (disjoint I′), so M ≤ 2C_0T, V ≤ 2C_0T+κ_0 ≤ 3C_0T | correct |
| Λ(w^+) | w Lipschitz with compact support; Λw, Λw^+ are functions in L^p; at a point with w > 0 w^+ ≥ w with equality there: Λw^+ ≤ Λw; at w ≤ 0 w^+ has a minimum: Λw^+ ≤ 0 | correct (also as distributions) |
| V⁰ | V ≤ H_1 ⟹ V⁰ = 0 on Z_1; V⁰ > 0 ⟹ V > 0, so off Σ^+ ΛV⁰ ≤ −g_0+H_1\|Λψ̃\|, H_1C/ρ = 3CC_0h(log T)^{−10} ≤ h/100 ≤ .013g_0 | correct |
| b_J⁰ | x ↦ (x−H_1ψ̃)^+ is monotone and 1-Lipschitz: 0 ≤ V⁰−b_J⁰ ≤ V−b_J ≤ D^{(J)} on E_J | correct |
| 𝒟_0 | components of Σ^+∖Z not inside Z_1: a full component of Σ^+ (≥ 2r), or one end on Z (≥ ρ/4), or both ends on Z (≥ ρ); all > q. Off 𝒟_0: V⁰ = 0 (then ΛV⁰ ≤ 0) or x ∉ Σ^+, V > 0, V⁰ > 0 | correct |
| E_J⁰ = ℝ∖D_J⁰ | V⁰(x) > 0, x ∉ 𝒟_0 ⟹ x ∉ Z_1, x ∉ Σ^+; with k* ≤ J x ∈ E_J. So V⁰−b_J⁰ ≤ D^{(J)} there | correct |
| "word for word" | the proof of Theorem 12 uses V, b_J, 𝒟_0 only through: ΛV ≤ 2πs_{n+1}1_{𝒟_0}−¾g_01_{V>0}, Λb_J ≤ 2πs_{J+1}, 0 ≤ b_J ≤ V, V−b_J ≤ qs_J off D_J, b_J increasing in J, components of 𝒟_0 longer than q. All hold | correct; new absolute constants C_9, …, hence a new c_6 (F3) |
| Ω_W | {V > 0}∖Z_2 ⊂ {V⁰ > 0}, Σ^+∖Z_2 ⊂ 𝒟_0 | correct |
| (iii) sum over W | for fixed W replace Z by Z^W = cells within 2T^6/h of W; Σ_W^+∖Z^W = Σ_W^+∖Z; bounded overlap | correct (F6: say Z^W) |
| (iii) quiet blocks | W∖Ω_W is covered by ≤ CT^6 intervals of length r, on each norm² ≤ e^{2λ}Λ_W, \|Φ_W\| ≥ c on W | correct; Theorem T15 is NOT needed here |
| (N) | for f1_I ∈ L²(S∩I) and Ω | correct |

| Corollary 1: step | What I checked | Result |
|---|---|---|
| Thickening | Σ^# = Σ′+(−B,B), B = 2ek′/(πD) ≤ CT/D; Σ^#_a ⊂ Σ′+(−(B+a/2),B+a/2) ⊂ Σ′_{k_1/D} ⟺ B+a/2 ≤ k_1/(2D). B ≤ k_1/(4D) for (log T)^{10} ≥ C; a/2 = (log T)^5/(2h) ≤ k_1/(4D) ⟸ D ≤ ½hT(log T)^5 | correct (D ≤ hT^{1/2} is more than enough) |
| (1.1) for j_w | S∩3V lies in an interval 3D ≤ hT²; leak of j_w off Σ^# plus e^{−3C_0T}‖j_w‖² is the summand of Λ_K; ∫_K\|f\|² ≤ CΣ_w∫_K\|j_w\|² | correct |
| Independence | V, S∩3V, Lemma G use only S, h, D (and the fixed grid); Λ_K uses f, Σ′; Z enters only in Theorem 12′. So the exceptional K do not depend on f, Σ′, Z; Λ_K does not depend on Z | correct; this is what Steps 1 to 4 of Section 3 need |
| Edge of Z | The part of Σ′_{k_1/D}∖Z that comes from Σ′∩Z is contained in Σ′_{k_1/D}∖Z, so (1.2) is true as it stands; the last sentence of the proof is not needed. It would even be harmless: this part has measure ≤ (\|Z\|h/k_1)·k_1/D = \|Z\|h/D, and times n_K^{1−c} ≤ (4D/h)^{1−c} it is ≤ 4\|Z\| | correct (F7: delete or explain) |
| hull ≤ hn_K^η ≤ D/4 | n_K ≤ (3D+h)/h, D ≥ (log T)^{20}h | correct |
| n_K bounded | Lemma G needs n ≥ C. For n_K < C declare all K of V exceptional: ≤ n_K ≤ C^{η/2}n_K^{1−η/2} | to be said (F4) |
| S ↔ Σ | Theorem 12′, Lemma G, (N) contain no normalization of \|S\|, \|Σ\|; T is only the number in e^{−3C_0T}, k_1, T². For U ⊂ Σ, scale g, (log T)^{20}g ≤ G ≤ gT^{1/2}: Z = cells of mesh k_1/g in x, thickening S′_{k_1/G}, Λ_0 = ∫_{ℝ∖S′}\|g_0^∨\|²+e^{−2C_0T}‖g_0‖² for g_0 ∈ L²(Σ) | correct |
| Uses in Section 3 (only the interface) | Step 1: Σ_Vn_V^{1−η/2} ≤ Cν^{−η/2}N(h); Step 3: Σ′ = Σ^{(i)}, D = D_1, Λ_0 ≤ 3e^{ϑ_i}δ, g_1D_1/h = k_1/h; Step 4: G = g_0 ∈ [ν′g/3,gT^{1/2}], thickening of S by k_1/g_0 = h, S′ = S | the hypotheses of Corollary 1 are satisfied, with the window of the left end point in Step 4 (F9) |

**Verdicts: Theorem 12′ VALID WITH FIXES (F3, F5, F6: wording); Corollary 1 VALID WITH FIXES (F4, F7, F9: wording).**

## 4. The deciding points, own derivations

**4.1. (6.3): cutting down.** 𝒦 = {Y ∈ H^{1/2}(ℝ) : Y ≥ 0, Y = 0 off 𝒟}, g = ΛU−πs. The minimizer satisfies ⟨ΛY−g,Z−Y⟩ ≥ 0 for Z ∈ 𝒦. (i) Z = Y+φ: μ := ΛY−g ≥ 0 in 𝒟, that is Λ(U−Y) ≤ πs; Z = 0, 2Y: ⟨μ,Y⟩ = 0. (ii) *Lewy–Stampacchia:* g ≤ ΛY ≤ g⁺ in 𝒟. Let u minimize ½⟨v,Λv⟩−∫g⁺v over {v ≤ Y, v = 0 off 𝒟}; u⁺ is admissible and not worse, so 0 ≤ u ≤ Y, and Λu ≤ g⁺ (test with u−φ). Z = u for Y and v = Y for u give ⟨Λ(Y−u),Y−u⟩ ≤ ∫(g−g⁺)(Y−u) ≤ 0, so u = Y. Hence ΛY is a function, g⁺ ∈ L^p for some p > 1 [(ΛV)⁺ is bounded; later X_{Y_{l′}} has singularities dist^{−1/2} at ∂𝒟_{l′}, at distance ≥ q from ∂𝒟_l], Y is continuous, ΛY = g on {Y > 0}, ΛY = −X_Y ≤ 0 a.e. on {Y = 0}. (iii) *Maximality.* Let b ≤ U, Λb ≤ πs in 𝒟. w := max(b,U−Y) is ≤ U, = U off 𝒟, Λw ≤ πs in 𝒟. Put W = w−(U−Y) ∈ 𝒦. ⟨μ,W⟩ ≥ 0; Λ(U−Y) = πs−μ, so ⟨ΛW,W⟩ = ⟨Λw−πs,W⟩+⟨μ,W⟩ ≤ ⟨μ,W⟩, and W ≤ Y, so ⟨μ,W⟩ ≤ ⟨μ,Y⟩ = 0. So W = 0, b ≤ U−Y. ∎ [Discrete check, 60 random cases on 900 points: all inequalities of (6.3) hold up to 10^{−13}.]

**4.2. (6.2).** x ∈ D, N = N[D′,τ], d = dist(x,ℝ∖N), ϱ = ½max(d,q). If d ≥ q, ψ = 1 on (x−d,x+d), |Λψ(x)| ≤ 2/(πd); so always |Λψ(x)| ≤ C/ϱ, and ≤ 2C/ϱ on B(x,ϱ). There is e ∉ N with |x−e| ≤ d+0; B(x,ϱ) ⊂ B(e,3ϱ+0) and 3ϱ ≥ q, so |D∩B(x,ϱ)| ≤ |D′∩B(e,3ϱ+0)| ≤ 6τϱ. The exit time σ of D∩B(x,ϱ) has E_xσ ≤ 2·6τϱ, the process leaves B(x,ϱ) by σ with probability ≤ (C/ϱ)E_xσ ≤ Cτ. With ν = sup_DG_D|Λψ| < ∞: ν ≤ (2C/ϱ)·12τϱ+Cτν. So ν ≤ C′τ for τ ≤ τ_*, C′, τ_* absolute. ∎ (This fixes C_9 before τ_0.)

**4.3. One stage of the count.** All sources (ΛV_{l−1})⁺ are cut to the density πs_{J_l+1} on 𝒟_l. What is removed is not destroyed; it leaves 𝒟_l only as ∫_{ℝ∖𝒟_l}X_{Y_l} = ∫Y_lΛψ_l+∫_{𝒟_l}ΛY_l(1−ψ_l). The first term is small, because Y_l ≤ qs_{J_l}+G_D[(ΛV_{l−1})⁺] and G_D|Λψ_l| ≤ Cτ_0 (a particle that starts at a source is stopped inside 𝒟_l with probability ≥ 1−Cτ_0); the second one, because 1−ψ_l lives where V_{l−1} has only the sources X_{Y_{l′}}, l′ < l. So
  S_l ≤ C_9{s_{J_l}|𝒟_l|+Σ_{1≤l′≤l}τ_02^{−(l−l′)}(s_{J_{l′}}|𝒟_{l′}|+S_{l′−1})}.
And s_{J_l}|𝒟_l| ≤ (C/τ_0)(s_{J_l}|D_{J_l}∖𝒟_{l−1}|+Σ_{l′<l}2^{l−l′}2^{−m_2(l−l′)}s_{J_{l′}}|𝒟_{l′}|), where by (6.8) s_{J_l}|D_{J_l}∖𝒟_{l−1}| ≤ (C/Θ_1)∫_{ℝ∖𝒟_{l−1}}g_0 ≤ CB_{l−1}/Θ_1 for a suitable J_l ∈ W_l. So with the majorants B_l of the text one has B_l ≤ C_9T_l+Cτ_0B_{l−1}+(geometrically small multiples of older terms) and T_l ≤ ε_3·(¾)^l…; the factor ¾ in each stage follows as in the text. The size of t_k at a level outside of 𝒢 does not occur. [Discrete check of (6.6), (6.7): 40 random V with sources πs_0 on Σ^+ and variable sinks, three nested cuts each: both inequalities hold with positive slack in all cases.]

## 5. Issues and exact text of the fixes (all: to be fixed in the wording; none is fatal, none touches an estimate)

**F1 (Theorem 12, (6.3)).** Add after "Obstacle problem: …":
> *By the Lewy–Stampacchia inequality ΛU−πs ≤ ΛY ≤ (ΛU−πs)⁺ in 𝒟. In all stages (ΛU)⁺ is bounded near ∂𝒟 and lies in L^p for some p > 1; so ΛY is a function (no mass on ∂{Y > 0}), Y is continuous, and all identities below hold a.e.*

**F2 (Theorem 12, order of the constants).** Replace "Constants: τ_0, then ε_3, then Θ_1, m_2 (absolute)." by:
> *Constants (absolute), in this order: τ_* from (6.2); C_9 from (6.5), (6.6), valid for every τ_0 ≤ τ_*; τ_0 = min(τ_*,1/(10C_9)); ε_3 = 1/(2C_9); Θ_1, m_2. The set {k\* > J} is {V_0 > max_{k≤J}Y_k} (V_0 from Step 2); so D_J = Σ^+∪({V > 0}∩{V_0 > max_{k≤J}Y_k}) is open for every J, and nothing has to be assumed about piecewise analytic functions. The bound for Y_{l′} in (6.5) is Dynkin's formula Y(x) = E_xY(X_σ)+E_x∫_0^σΛY(X_t)dt for the exit time σ of D.*

**F3 (Lemma G, Theorem 12′, Part 4: which c_6).** The proof of Theorem 12′ runs with 2πs in the place of πs and with ¾g_0; its constants C_9, Θ_1, m_2, hence c_6, may be different from those of Theorem 12. Lemma G is used only together with Theorem 12′. Replace in the proof of Lemma G "with c_6 from Theorem 12" by:
> *where c_6 ∈ (0,¼] is the smaller one of the constants of Theorems 12 and 12′; both are absolute and do not depend on K_1, η, κ, θ, n_1, which are chosen after c_6 as in [A], Section 4. (These numbers may differ from the ones used in [A]; Theorem 10 of [A] is quoted as a black box.)*

**F4 (Corollary 1, bounded n_K).** Add at the beginning of the proof:
> *Lemma G needs n_K ≥ C. If n_K < C, all clusters with centre in V are called exceptional; their number is ≤ n_K ≤ C^{η/2}n_K^{1−η/2}.*

**F5 (Theorem 12′ (i), size classes).** A block I with |I| < s_k ≤ |I′| could violate the distance condition. Replace "distances and lengths change by a factor 1+O(T^{−1})" by:
> *the size classes {|I| < s_{k+1}}, {|I| ≥ s_k} are those of the original blocks; then the type of e(c_I·)F_I^W is ≤ π(1+T^{−1})s_{k+1}, and the distances in the class {|I| ≥ s_k} are ≥ (1−T^{−1})γ_k; the numerical constants of Steps 1, 2 have room for these factors.*

**F7 (Corollary 1, last sentence).** Replace by:
> *(The part of Σ′_{k_1/D}∖Z that comes from Σ′∩Z is counted in (1.2); it has measure ≤ |Z|h/D, so its contribution is ≤ C|Z|.)*

**F9 (Corollary 1, the window of a cluster).** In Step 4 of Section 3 (S and Σ exchanged) the short components are assigned to the cell of their LEFT END, in Corollary 1 the window contains the CENTRE of K; for a cluster near the end of a cell these are different windows. Replace "let V ∋ centre of K be the D-window (fixed grid)" by:
> *let V be the D-window (fixed grid) that contains a marked point of hull K, chosen by the same rule for all K (for example the centre, or the left end point).*

[The proof is the same: hull K ≤ D/4 gives K ⊂ V+(−D/4,D/4) ⊂ 3V, and w∩K ≠ ∅ gives dist(c_w,V) ≤ D/4+|w|/2 ≤ D/3.]

**F8 ([A], Lemma 3, used for t_m).** The sentence "so all gaps, in all options, are gaps of the original family, and two of them are equal or disjoint" is not exact, since a gap contains the short members that are swallowed. What is needed is: *if G, G′ are filled at the level s in the options i, i′ < i and |G′| > |G|, then dist(G,G′) ≥ s.* Proof: the neighbours P, Q (≥ s) of G lie in members P″, Q″ (≥ s) of option i′; every gap of option i′ between P″ and Q″ is contained in G, hence shorter than G′; so G′ lies outside of the hull of P″∪Q″, and dist(G,G′) ≥ min(|P|,|Q|) ≥ s.

**F6 (Theorem 12′ (ii), (iii); "word for word", Z^W).** Replace "So the proof of Theorem 12 applies word for word … T_0 = s_{n+1}|𝒟_0|." by the following text (it is exactly what the proof of Theorem 12 shows, from "Cutting down to type s" to "End", with 2πs in the place of πs; it contains Theorem 12 with 𝒟_0 = Σ^+):
> ***Flux lemma.** Let h > 0, s_k = 2^kh, 𝒢 ⊂ {1,…,n}, t_k ∈ (0,1] for k ∈ 𝒢, γ_k, t̃_k, Θ as in Theorem 12; q > 0; 𝒟_0 a finite union of bounded open intervals longer than q. Let V, b_1 ≤ … ≤ b_n be Lipschitz functions with compact support, 0 ≤ b_J ≤ V, and k\* : {V > 0}∖𝒟_0 → {0,…,n}, such that a.e.*
> *(a) ΛV ≤ 2πs_{n+1} in 𝒟_0; off 𝒟_0 ΛV ≤ −½γ_{k\*} where V > 0, and ΛV ≤ 0 where V = 0;*
> *(b) Λb_J ≤ 2πs_{J+1};*
> *(c) V−b_J ≤ qs_J off D_J := 𝒟_0∪{V > 0, k\* > J}, and D_J is open.*
> *Then |𝒟_0∪{V > 0}| ≤ |𝒟_0|{1+Ce^{−c_6Θ}s_{n+1}/h}, C, c_6 > 0 absolute.*
> *We apply it to V⁰, b_J⁰, k\* and 𝒟_0 := the union of the components of Σ^+∖Z that are not contained in Z_1. (a), (b) were shown above [¾·¼π ≥ ½]. (c): if V⁰(ξ) > 0, ξ ∉ 𝒟_0, then ξ ∉ Z_1 and ξ ∉ Σ^+, so k\*(ξ) is defined, and k\*(ξ) ≤ J gives ξ ∈ E_J; D_J⁰ = 𝒟_0∪({V⁰ > 0}∩{V_0 > max_{k≤J}Y_k}) is open.*

In (ii) and (iii) replace Z by Z^W:
> *For fixed W let Z^W be the union of the cells of Z at distance ≤ 2T^6/h from W, and use Z^W in (ii). As Σ_W^+ has distance ≤ 1.5T^6/h from W, Σ_W^+∖Z^W = Σ_W^+∖Z. So |Ω_W| ≤ 2|Z^W|+|Σ_W^+∖Z|(1+Ce^{−c_6Θ}(1+β/h)), and every point lies in ≤ C of the sets Z^W, Σ_W^+.*

## 6. Attempts to refute

1. *All levels bad.* Two blocks of length β, a cluster K in a gap 3h between them. The levels with 2^k > 3/t_k are bad, Θ = O(1), and the bound is C(1+β/h). This is the true order (∂_yu ≈ β/h in the gap). No contradiction; such K are few (≤ n/(β/h)).
2. *All levels good for a trivial reason.* One block β and a short block at distance h: the condition is empty for all k ≥ 1, t_k = 1, Θ = n = log₂(β/h). The theorem claims the factor (β/h)^{1−c_6/log 2}; the true one is (β/h)^{1/2}. So the theorem would be false for c_6 > ½log 2; the proof gives a small c_6.
3. *Theorem 12′ without the factor β/h at Z.* Example 1 with Σ = Z = an interval of length L ≥ k_1/h. For the exponents alone the content of K is ≈ |K|L·β/h, not |K|L. No contradiction: Λ_0 ≥ e^{−3C_0T}‖f‖² limits all heights by H = 3C_0T, so the two blocks act on K only with (1/π)∫H(x−y)^{−2}dy ≤ CT/h ≤ L. For L ≪ T/h the factor would come back; so k_1 ≥ CT is necessary, and k_1 = T(log T)^{10} is enough.
4. *Errors that grow with the level.* D^{(J)} ≈ qs_J is as large as V itself at high levels. It is only integrated against |Λψ_l| (≤ C|𝒟_l|/q) and compared with s_{J_l}|𝒟_l|. This is the point where Theorem 11 needed 1/t_min; I found no place where D^{(J)} is compared with something else.
5. *Sources near ∂𝒟_l.* X_{Y_l} is unbounded there (dist^{−1/2}), but integrable, and it is included in S_l and in (6.6); in the next stage it lies inside {ψ_{l+1} = 1}.
6. *Lemma G:* clusters with hull ≈ hn^η in gaps ≈ hn^η between blocks hn^{2η}: ≈ η log₂n < ηJ bad levels, so K is not exceptional; there β/h = n^{2η}, and the bound holds because of n_β < J/8. Solid intervals of length hn^η with gaps h: β/h = n^η, trivial. Simulation: Section 1.
7. *Order of magnitude of the flux count (heuristic).* Let t_k = t for all k. In the extremal case the type that rules at the distance x from 𝒟_0 is ≈ V(x)/x, so the sink density is ≈ tV(x)/x; with y = log x and the flux F: V′ ≈ −cF, F′ ≈ −tV, V ≈ x^{−c√t}. The region ends where V/x ≈ h; so |{V > 0}| ≈ |𝒟_0|(s_{n+1}/h)^{1−c√t}. The theorem claims (s_{n+1}/h)^{1−c_6t/log 2}: weaker, hence consistent. (So exp(−cΣ√t̃_k) may be the true gain; not needed here.)

## 7. End

**(1) Relation to the question of the sheet.** The sheet asks for E(S,Σ) ≤ (π+ε)|S||Σ|+C(ε) for all sets of finite measure. The text proves this only under the hypothesis (FC), a statement for unions of ≤ M and ≤ N intervals with a constant that may depend on M, N, ε in any way. (FC) is not proved, so the question of the sheet stays open. My part (the count: Lemma G, Theorems 12, 12′, Corollary 1) does not use (FC), nor the sharp constant π; it is an unconditional statement, as is all of Part 4, except for the assumption that a maximizer of E−κ|S||Σ| with κ > π, T ≥ T_0 is given. The conclusion for all sets needs in addition Parts 3, 4 (from Section 2 on), 5 and Theorem 10 of [A] (audited by others).

**(2) Novelty and credit (short search).** Nazarov (1993) and Jaming (2007) give exponents C|S||Σ| with an unspecified C; I found no result on the sharp exponent for arbitrary sets, and nothing like the multi-scale count of Theorem 12. The operation cut(U;𝒟,s) is a known tool, *partial balayage*: Gustafsson and Sakai, Nonlinear Analysis 22 (1994) (largest function ≤ U with bounded Laplacian; min(σ,λ) ≤ Bal(σ,λ) ≤ λ), here for Λ = |d/dξ| and with a fixed region 𝒟. The two-sided bound in F1 is the Lewy–Stampacchia inequality; for fractional operators see Servadei and Valdinoci (2013). Both should be quoted. The filling process and the count of bad levels are of Cantor–Whitney type; I know no source for them.

**(3) Simplification (mine, not audited).** Theorem 12 with Lemma G is stronger than Theorem 11 with Lemma 5 of [A]: no additive term Cℓ⁴/t_min and a = Aℓ⁴/h instead of Aℓ⁶/(t_minh). So in [A] Corollary 6 and Lemma 10 can be replaced by: *for all h-clusters K with hull ≤ hN^η, except ≤ CN^{1−η/2}, content(K) ≤ C|S∩K||Σ+(−a,a)|N^{1−c}+C(log T)²*; Steps 3 to 6 of Appendix C (except the Claim) and Lemma 5 are then not needed.

**(4) Outside my part (read once to see how Corollary 1 is used; this is not an audit).** Part 4, Sections 2, 3 and Part 5: I found no error and no use of Corollary 1 beyond its statement (with F9). In Step 3 g_1·(D_1/h) = k_1/h gives |Σ^{(i)}_{g_1}∖Z|n_K^{1−c} ≤ Ck_1𝖬ν^{−c/2}N(h) ≪ pTN(h); in Step 4 the exceptional U are ≤ Cn^{1−η/2} ≤ m/1000, because n ≤ C(log T)φ^{−1}m and m is a power of T. The constants fit: y_0 = c_2, r = 1/16, θ_0 ≤ c_2/256 = ry_0/16. *Cosmetic:* in the proof of Lemma 2 of Section 2 "w_j ≥ 3E+j" fails for extremely large j (log²j > Z_0); write w_j ≥ 3E+j^{1/2}, the sum is still ≤ N(h)e^{−E}.

**(5) Not checked.** (N); Theorem T15 of line T, which is quoted at the end of Theorem 12 (norm of F_I far from Σ) – it is not needed for Theorem 12′, the only version that is used later; Theorem 10 and Parts I to III of [A] apart from Lemmas 3, 4, 10, 11; Part 3 beyond the two quotes in Section 0; Part 4 from Section 2 on and Part 5 (see (4)). No reports of other auditors were read.
