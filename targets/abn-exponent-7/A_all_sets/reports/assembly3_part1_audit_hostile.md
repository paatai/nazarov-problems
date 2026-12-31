Curated by Paata Ivanisvili

# N131, ASSEMBLY_3_B.md, Section 0, Part I (Theorem A) and the appendices used there: hostile audit

Target: `n131_assembly3_audit_version/ASSEMBLY_3_B.md` (md5 0555638b007f62157f204bc66dfe97fd). Started: Wednesday 30 December 2026, 23:02 PT. No blind report and no other audit of this text was opened.

STATUS: FINAL, 23:21 PT, 30 December 2026. **Theorem A is correct as an implication from (FC). No fatal point, no gap. Three pieces of text must be repaired (A1: a false sentence in the proof of Lemma 3; A2: first lines of the proof of Lemma 9; A3: a missing estimate at the end of Theorem 11); complete texts in Section 6. No statement and no constant of a statement changes.**

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 0 (notation, quoted facts, removal costs) | VALID |
| Lemma 1 (accounting), number of steps | VALID, constant 40 correct |
| Lemma 2 = Corollary 8 of M (Appendix A), Lemma T11 (Appendix D) | VALID |
| Lemma 3 (filling) | VALID WITH FIXES (A1: one false sentence in the proof) |
| Lemma 4 (count), Lemma 5 (clean levels), (4.1) | VALID (cosmetic C1, C2) |
| Theorem 11 of C (Appendix C) | VALID WITH FIXES (A3: the last estimate is only quoted; full text given) |
| Corollary 6 | VALID |
| Lemma 7 (no dusty scales), Lemma 8 (duality) | VALID (cosmetic C3) |
| Lemma 9 (cleaning) | VALID WITH FIXES (A2: joining with max(T, largest length), window r) |
| (W) = Lemma 5 of C (Appendix B) | VALID |
| **Theorem A** | VALID WITH FIXES (A1 to A3), as an implication: (FC) ⇒ E ≤ (π+ε)T+C(ε) in the range [T^{−2/5},T^{2/5}] |

**Answers to the attack list**

| Point | Result |
|---|---|
| (1) uniformity in the numbers of intervals | (FC) enters once, at the end, with M, N ≤ e^{2R_*(ε)+1}. Before that the numbers occur only in log t and in \|Σ+(−a,a)\| ≤ \|Σ\|+2a·4e^R ≤ 2T, where R ≤ (2/5)log T is used |
| (2) order of the reductions | correct: each step uses the extremal f of the current pair and compares E before and after; (2.1) and "no dust" are established at the same time, when no step is possible any more; nothing is destroyed later, because after Lemma 8 only "few intervals of bounded length" is used |
| (3) accounting | yes, the sum is over the measure that is really removed (7.2) |
| (4) Theorem 11 | hypotheses satisfied by γ_k = max_{i≤k}b_i; complex arguments only in (5.1), correct; constant 1+Ce^{−c_6Θ}(1+β/h) correct |
| (5) Lemma 3, one option for all levels | yes, the sum over the levels is taken with the same i; the needed separation holds, but with another reason (A1) |
| (6) very short pieces | harmless (7.4) |
| (7) quantifiers | C(ε) does not depend on the pair; only the number of rounds depends on T |

## 2. Section 0, accounting, localization, windows (Appendices A, B, D)

| Step | What I checked | Result |
|---|---|---|
| A(h)/h, A(2h) | A′(h) = n_S(h) for almost every h, A(h) ≥ hn_S(h), n_S nonincreasing | correct |
| number of components | every length ≥ e^{−R}, \|S\| = 1: ≤ e^R; the same for Σ | correct |
| content, removal from S | ∫_{removed}\|f\|² ≤ T^Ce^Dδ: either E ≤ D+C log T, or the rest has norm² ≥ ½ and leak ≤ 2δ+2T^Ce^Dδ | correct |
| removal from Σ | f itself is a test function: leak for Σ∖J = δ+∫_J\|f^\|² | correct |
| **Lemma 1, removed measure** | m_{i+1} is the (relative) measure of 𝒦_{i+1}, and exactly 𝒦_{i+1} is removed at the cost ≤ C_3ρm_iT+D_1 ≤ 2C_3ρT·m_{i+1}+D_1. The removed parts of S (of all steps, of every kind) are disjoint subsets of the original S: sum ≤ 1; Σ the same. Case (b): m_I ≤ 2(n+2)^{−2}, sum over n steps ≤ C_3ρT. Together 5C_3ρT = 40(ρ/c_1)log_2(n+2)T | correct; the constant too |
| Lemma 1, number of cells | (I+1)/C_3 ≤ c_1/4+c_1/8: #𝒦_i ≥ (5/8)c_1N_k for i ≤ I+1 | correct |
| Lemma 1, n | the choice of 𝒦′ uses n, so an upper bound n for the number of steps must be known before; it is (≤ CR²) | correct |
| number of steps | a removed h-cluster takes an interval of length ≥ h out of S_h; so A(h) falls by the factor 1−c_2; A(h) ∈ [h,2e^{2R}]; later removals of any kind do not increase it | ≤ CR²/c_2, also for interleaved steps: correct |
| Lemma T11 (App. D) | windows, kernel (sin y/y)^k, k = ⌈C_0T⌉+2; (N) for (S∩(c_w−R,c_w+R),Σ^{(R)}); tail ≤ e^{−2C_0T} ≤ Cδ. Bound for the integral of \|F\|² over the thin part, so ANY part of it may be removed | correct |
| **Corollary 8 (App. A)** | chain of windows with strictly smaller level: length ≤ i+1, so W is within 2(i+2) windows of a window with s > θ_0 (≤ N/(40(I+2)) of them) or of a fresh one of level j < i (≤ 2r_j/θ_j < 2N/C_3); (4I+9)(1/(40(I+2))+2I/C_3) < ¼. If r_i ≥ θ_iN/C_3: cost ≤ (CC_3/M)T·r_i, r_i the removed measure; otherwise 2^{−I} ≤ (n+2)^{−4} | correct; N_S(l) falls by the factor 4 in each step |
| Lemma 2, log(R+2) instead of loglog T | N_S(l), N_Σ(T/l) ≤ e^{4R} for l ∈ [e^{−2R},e^{2R}]: ≤ CR² steps, I ≤ C log(R+2) | correct |
| A(l) against lN_S(l) | lN_S(l) ≤ A(2l) ≤ 2A(l), A(l) ≤ 2lN_S(l) | (4.3) gives (2.1): correct |
| **Lemma 2, short pieces** | S is cut only at dyadic l > e^{−R} [for l ≤ e^{−R} the CURRENT set satisfies A(l) ≤ 2, because it is a subset of the original one]; the dyadic grids are nested; pieces ≤ \|S\|/l_0+2e^R ≤ 3e^R. For Σ: windows g ≤ Te^{−R}: N_Σ(g) ≤ 2\|Σ_g\|/g ≤ 4T/g = 4l ≤ 4A(l), so nothing is cut there if M_0 ≥ 4 | ≤ 4e^R components at every time: correct |
| **(W) = Lemma 5 of C (App. B)** | ψ_c = transform of a kernel on an interval of length h; step l = k^{1/2}/h; Σψ_c² ≥ (1−π²/(24k))^{2k} ≥ .41, ≤ C (Gauss sum e^{−π²j²/3}); tail beyond R = 2ek/(πh): Ck^{1/2}(2e)^{−2k} ≤ Ce^{−T_*} ≤ Cδ; pigeonhole over c | \|W\| = 4ek/(πh) ≤ C_1T_*/h: VALID for all S, Σ of finite measure |

## 3. Filling, good and bad levels, Corollary 6 (Sections 3, 4, 6)

| Step | What I checked | Result |
|---|---|---|
| Lemma 3, monotonicity | neighbours M_1, M_2 (≥ s, gap ≤ ts) of 𝓑 lie in M_1′, M_2′ ∈ 𝓑′ (≥ s); all gaps of 𝓑′ between M_1′ and M_2′ are ≤ ts ≤ t′s, so M_1′ and M_2′ are joined. Length of option 0 ≤ A(1+θ)^{n_1} ≤ 1.1A | correct |
| **Lemma 3, "all gaps are gaps of the original family, and two of them are equal or disjoint"** | FALSE as it stands: a "gap at level s" contains the shorter members. Example: members [0,100], [101,103], [104,204]; with t = ½ the gap (100,101) is filled at level 2, with t = ¼ the gap (100,104) at level 16 | sentence to be replaced, **fix A1** |
| Lemma 3, what is needed | for ONE level s, i′ ≤ i−p−1, G ∈ X(i,p), G′ ∈ X(i′,p): dist(G,G′) ≥ s. Own proof (text A1): the neighbours N_1, N_2 (≥ s) of G in option i lie in members ≥ s of option i′, so G′ does not meet them; G′ ⊄ G, because \|G′\| > t_is ≥ \|G\|. So G′ lies beyond N_1 or N_2 | correct, does not use the false sentence |
| Lemma 3, sum | p+1 classes; the intervals of length s/2 to the right of the gaps of one class are disjoint and lie in the set of option 0: Σ_i#X(i,p)s ≤ 2.2(p+1)A; Σ_p2^{−p}(p+1) < ∞; sum over n_1 levels with the SAME i | one option i for all levels of the stretch: correct |
| (4.1) | the set of the process (some levels skipped) is contained in the set of the full option, so the growth of the measure in a stretch is ≤ F. The first family has total length A(h)−hn_S(h) ≤ A | correct |
| (4.1), second inequality | e^{C_Fθn_1} may be as large as e^{C_F/100}; "A_J ≤ 3AN^{.01}" follows from the first form: (C_F/K_1)θn_1 ≤ (c_6/16)/100 | correct with the first form, cosmetic |
| K never swallowed | s_j > \|K\| for j ≥ 5; at good levels \|G\| ≥ κs_j > t_ms_j | correct |
| **Lemma 4, one run** | by induction the component at every level of the run is the same G: a larger one would contain a member of length ≥ s_{i−1} = s_i/2 > κs_i. \|G\| < 2κ2^{−ℓ}s⁺; q+1 ≤ 2q gaps between q ≥ 1 members | ≤ 4κ2^{−ℓ}\|I\|: correct |
| **Lemma 4, several runs** | G ⊂ G′ (ends of the members next to K do not move towards K), G ≠ G′ (a good level s between them needs \|G\| ≥ κs > κs_j), so G′ contains a full neighbour of G and the count applies inside G′. Product (4κ)^r2^{−m}; the text has 8κ | correct |
| Lemma 4, K_h ⊂ G | all other members have distance ≥ h from K | correct |
| Lemma 4, sum over σ | binom(m−1,r−1) ≤ binom(m,r); Σbinom(J,r)binom(m,r)x^r ≤ (1+√x)^{J+m}; 6κ^{1/2} ≤ .27η, (η/2)log 2 = .347η | ≤ 4AN^{−η}: correct |
| Lemma 5, distances | the end piece of a final member next to a remaining gap was a member of length ≥ s_k at level k (induction over the later joins), and no other member ≥ s_k lies in the gap | distance ≥ γ_k: correct |
| Lemma 5, t_min | a bad run has ≤ ηJ levels and follows a good level or the levels 1 to 4 | ≥ c2^{−ηJ}: correct |
| **Lemma 5, clean levels** | three cases for i ≥ k; exponent (j−k)/4−K_1−1−¾(i−j) ≥ 0, because j−k > 4K_1+4+3ℓ. Not clean: ≤ (4K_1+8)ηJ levels; last incomplete stretch ≤ θn_1; θ(4K_1+9)ηJ ≤ Θ_0(4K_1+9)2^{−K_1−7} ≤ Θ_0/4 | Σ ≥ (7/8−1/4−1/8)Θ_0 ≥ Θ_0/4: correct |
| Corollary 6, β | above level n nothing is filled (a join at level k > n would give a member > β); so β ≤ A_n ≤ A exp((C_F/K_1)Θ_0+1), C_F/K_1 ≤ c_6/16 | correct |
| Corollary 6, end | e^{−c_6Θ_0/4}·3Ne^{c_6Θ_0/16}, Θ_0 ≥ 2^{−K_1−2}θlog_2N | N^{1−c_7}, c_7 absolute: correct |
| Corollary 6, β < 2h | then "s_n ≤ β < s_{n+1}" has no n ≥ 1; take n = 1 in Theorem 11 (only β < s_{n+1} is needed) | cosmetic |
| constants | c_6 (Theorem 11) and C_F (Lemma 3) are absolute and do not depend on each other; then K_1, η, κ, θ, n_1, c_7 | order correct, no circle |

*Own test* (`check_filling.py`, random multi-scale families, θ < κ < ½). Lemma 3: 67 011 pairs in one class, distance ≥ s always; monotonicity never violated; 1357 pairs of filled gaps are neither equal nor disjoint (see A1); ΣF_i/t_i ≤ .24n_1A. Lemmas 4, 5: 44 590 clusters K (4168 with two or more bad runs): never swallowed; class length ≤ .19·A_J(4κ)^r2^{−m}; no distance < γ_k; no clean level with t̃_k < t_m.

## 4. Theorem 11 of C (flux count, Appendix C)

| Step | What I checked | Result |
|---|---|---|
| hypotheses | γ_k = t_ks_k ∈ [h,s_k] nondecreasing; any two blocks of length ≥ s_k have distance ≥ γ_k; only β < s_{n+1} is used. Lengths of pieces inside the blocks do not occur. t bounds H_0, the number of blocks and of components of Σ, β/h, h/β, H/h, h\|Σ\| | satisfied in Corollary 6: Lemma 5 gives exactly these γ_k; h/β ≤ T^C, because the longest member is ≥ \|S\|/(4e^R) (or put β := max(β,h)) |
| order of constants | ℓ_1 = Aℓ → κ → κ_k → D_2 → λ = 2D_2 → r = AnD_2/h; ϵ_k = t_k/32; D_2 ≤ Cℓ²/t_min; (n+4)r ≤ Cℓ⁴/(t_minh) ≤ a | correct |
| Λm_k^+ ≤ πs_{k+1}, ΛM ≤ πs_{n+1} | spectrum in [−s_{k+1}/2,s_{k+1}/2] after the shift to the centres; add the inequalities for +y and −y | correct |
| **(5.1)** | k valid: ‖E‖ ≤ 2te^{−ℓ_1}e^M; some I ∈ 𝓑_k has ‖F_I‖ ≥ e^M/√t; so 𝓑_k has ≥ 2 elements, ‖u_k‖, ‖v_k‖ ≥ e^M/(8t). Frequencies of e(ζ·)P_i are ζ−x ≥ ½γ_k: decay e^{−πγ_ky} in the upper half-plane; Q_i in the lower one. With v_k = −u_k+(small) and Markov's inequality (norms ≥ 1, because M ≥ ℓ_1): error ≤ t^{A_0}e^{−ℓ_1}/r ≤ ½πγ_k (1/r ≤ h ≤ γ_k) | ΛΓ_k ≤ −¾πγ_k: correct. This is the only place where complex arguments ξ+iy occur |
| X_k | −(31/32)(3/4)πγ_k+πγ_k/16 ≤ −½πγ_k | correct |
| **(5.2)** | validity is monotone in k (m_{k−1}^+ increases). If Y_k is maximal and k is not valid, the largest valid k′ < k gives Y_{k′} ≥ M+κ_k+2c′+9 > Y_k (κ_{k′}−κ_k ≥ κ = ℓ_1+4c′+10). Off Σ^+ the largest valid index gives Y_{k′} > M | correct; all θ_j with j < k are 1 at ξ, because Σ_{j+3} ⊂ Σ_{k+2} |
| g_j, w_j, (5.3) | g_j ≤ V+D_2 on ℝ; V ≤ g_j on E_j; w_{i+1} ≤ w_i+πs_{i+2}u_{D_i}+D_2 (maximum principle in D_i, on E_i directly); V ≤ w_n+πs_{n+1}u_{D_n} | correct |
| V_j | V_j = V on E_j; ΛV_j ≤ −g_0 on E_j, ≤ 0 on D_j∖Σ^+ (both cases of the maximum), ∫ΛV_j = 0 (square roots at the end points: W^{1,p}, p < 2) | correct |
| **Step 4** | 𝒩 thickened at the scale q = nD_2/s_j ≤ r; maximal inequality: \|𝒩+(−3q,3q)\| ≤ CΣ\|D_i\|/τ_i; ∫\|Λψ\| ≤ C\|𝒩+(−q,q)\|/q (every interval ≥ 2q). Claim ∫u_D\|Λψ\| ≤ Cτ\|D\|: from x ∈ D the process stays in D∩B(x,ϱ(x)) for a time ≤ Cτϱ, \|Λψ\| ≤ 2C/ϱ there, and with probability ≥ 1−Cτ it has left D; ν ≤ Cτ+Cτν | correct |
| Step 4, test with 1−ψ | 1−ψ = 0 on Σ^+, the only place where ΛV_j may be > 0; −∫ΛV_j(1−ψ) = ∫V_jΛψ; ∫w_jΛψ = ∫ψΛw_j ≤ πs_{j+1}∫ψ; the constants nD_2 cost nD_2C/q = Cs_j | (5.4): correct |
| **Step 5** | (5.5) from (5.4) by Σ_{j≤i<k}2^{−(i−j)/2}s_i ≤ C2^{−(k−j)/2}s_k; 1/t̂_k ≤ 2^{(k−j)/4}/t̃_j; Abel summation gives exactly C_4(b_j−a_j), b_j = (1−x)a_j+xb_{j+1}; so b_j(1+((1−x)/x)·(t̃_j/C_4)/(1+t̃_j/C_4)) ≤ b_{j+1} | b_j ≤ e^{−c_6t̃_j}b_{j+1} with an absolute c_6: correct |
| **Step 6, constant 1+Ce^{−c_6Θ}(1+β/h)** | k ≤ k_0: γ_k ≥ h, hΣL_k ≤ a_{k_0}; k > k_0: t̃_ks_k ≥ 2^{k−k_0}h, and e^{c_6(k−k_0)}2^{−(k−k_0)} is summable; s_{n+1} ≤ 2β+4h | correct (the text has 2h; the constant does not matter) |
| end: ∫_{ℝ∖Ω}\|F_I\|² ≤ t^Ce^{2λ} | only a reference to a theorem of line T that is not in this file; the argument is step (c) of Lemma R with a cut-off for the single block I | correct, text to be added: **fix A3** |
| (N) for (S∩I,Ω) | Ω any measurable set of finite measure | correct |

*Uniformity:* the numbers of blocks and of components of Σ enter only through ℓ = log t. All other constants are absolute.

*Own test* (`check_T11.py`). For Σ^♯ = one long interval and a very light cluster at 0 the exact content is π|S∩K||Σ^♯|X(0), X = Martin factor of the other blocks. (i) Two-sided geometric chains with relative gap t: X grows like (β/h)^{1−α(t)}, α(t) = .935, .887, .835, .769, .724, .686 for t = 1, ½, ¼, .1, .05, .025: the gain is much larger than the claimed c_6t. (ii) Hill climbing over 144 000 sets with ≤ 16 blocks, β/h ≤ 3000: X(0) ≤ 3(1+β/h)e^{−.49Θ} always. One long block alone gives X ≈ ½(β/h)^{1/2}, Θ ≈ log_2(β/h), so c_6 ≤ .34 is necessary for large β/h; the text has c_6 ≤ ¼. No contradiction.

## 5. Lemmas 7, 8, 9 and Theorem A (Sections 7, 8)

| Step | What I checked | Result |
|---|---|---|
| Lemma 7, family | dusty: ≥ (A/20)/(21h) ≥ N/420 clusters with hull ≤ 20h; exceptional ones ≤ 4N^{1−η} ≤ N/840 for N ≥ N_0 | correct |
| **Lemma 7, where R ≤ (2/5)log T is used** | \|Σ+(−a,a)\| ≤ T+2a·4e^R, a ≤ (log T)^CN^{3η}e^R, N ≤ 5e^R: the second term is ≤ (log T)^CT^{(2+3η)·2/5} < T. Σ-clusters: a′ ≤ (log T)^CN^{3η}e^R/T, 8a′e^R < 1 | correct. Except for logarithms this is the only place where the numbers of pieces enter |
| Lemma 7, cost | ρ = CN_0^{−c_7}: the exponent C in N_0 is ≥ 2/c_7; log(n+2) ≤ C log(R+2); CR² additive terms ≤ T^{1/8} | ≤ ε′T+T^{1/2}: correct |
| **Lemma 7, order of the reductions** | a step uses the extremal f of the CURRENT pair and gives a bound for E(before)−E(after); nothing about contents or (2.1) is carried over to the next pair. A step of type "(2.1)" is made if (2.1) fails for some l, a dust step if some h or g is dusty; every step lowers N_S(l), N_Σ(T/l), A(h) or \|Σ_g\| by a fixed factor and never increases the others: ≤ CR² steps. At the end BOTH properties hold at the same time | correct; this is the right order, no property is destroyed afterwards |
| Lemma 8, A(2h) ≤ 1.1A(h) | < A/(20h) clusters with hull ≤ 20h (each of length ≥ h in S_h), < A/(20h) longer ones | n_S(h) ≤ A/(10h): correct |
| Lemma 8, balance | l ≤ T/g_m: N_Σ(T/l) ≤ 2\|Σ_g\|/g ≤ 2N_0; P ≤ 1 and P > 1 computed again: P ≤ 16C_9⁴, l_m ≤ CC_9², g_m ≤ CC_9²T | correct |
| Lemma 8, range | the scales l_m ∈ [\|S\|/N_0,2e^R] and T/g_m must lie in [e^{−2R},e^{2R}]: true if e^{2R} ≥ CN_0/ε | otherwise S, Σ lie in one interval of relative length e^R ≤ (CN_0/ε)^{1/2}: cosmetic, C3 |
| **Lemma 9, first line** | "if β < T, put β = T": then "distances ≥ (C_3/c)β" is not proved | **fix A2** (join with max(T, largest length)) |
| Lemma 9, ghost lemma | f = φ+(f^1_{ℝ∖Σ})^∨, φ from the blocks of Σ, \|φ\|² has integral ≤ δ off S; Lemma R (b) with b = β, h = (C_3/c)β, "Σ^♯" = S: \|Ω\| ≤ (1+2c/C_3)(\|S\|+32re^R); log K ≤ C log T, since hull(Σ)·r ≤ e^RC log T | correct with r = C log T/T (then the number of windows is ≤ T^C without a condition on K_2Q), in A2 |
| Lemma 9, removal | on S∖W: 2πβλ = ε′T/8 | correct |
| Lemma 9, W_h | ∂_y(y+P_y[u]) is harmonic with boundary values 1−Λu ≥ 0; Harnack factor e^{−1/4} for \|x−y\| ≤ s/4; −Λu(y) ≥ s^{−1}P_s[u](y) ≥ 1/(4κ′); ∫_{ℝ∖Ω}(−Λu) = \|Ω\| | \|W_h∖Ω\| ≤ 4κ′\|Ω\|: correct (test: 24 049 random Ω, quotient ≤ .006) |
| Lemma 9 for Σ after Lemma 9 for S | only "S′ lies in N intervals" and the number of components of Σ are used; the unknown number of components of S′ = S∩W does not enter | correct |
| **one round** | R_1 = CN_0log(C/ε′)+C log Q; S′_h, Σ′_{Th} have ≤ 2e^{R_1} components; (W) twice with h′ = e^{−3R_1}; new lengths and gaps ≥ h′, hull ≤ C/h′ | (8.1): correct; depends on R and ε′ only |
| **rounds** | q_k = F_ε(q_{k+1},k); for R_*(ε) large q_{k+1} ≥ exp(q_k^{c}); start at the first k with q_k ≥ R; then R_1 ≤ q_k < R in every round; ≤ C log log T rounds; 2^{−k} ≥ (log T)^{−C}, so 32e^Rr ≤ ε′_k/8 for T ≥ C(ε) | correct |
| sums | Σ4ε′_k ≤ ε/32; Π(1+8ε′_k) ≤ e^{ε/16} ≤ 1+ε/15 (text: 1+ε/16) | cosmetic |
| **end, (FC)** | range ≤ e^{R_*(ε)}, so M, N ≤ e^{2R_*(ε)+1}; (FC) with ε/4: C(M,N,ε/4) = C′(ε) | bounded by a function of ε only: correct |
| **quantifiers** | order: absolute constants → ε → R_*(ε) → C_1(ε) (T ≥ C_1) → pair. The number of rounds depends on T, but not the constants. T < C_1(ε), and \|S\| or \|Σ\| too small: (N) | C(ε) does not depend on the pair: correct |

## 6. Issues and complete texts of the fixes

No fatal point. No gap in the sense of a missing idea.

**A1 (Lemma 3, to be fixed; one false sentence in the proof, the lemma is true).** "All gaps, in all options, are gaps of the original family, and two of them are equal or disjoint" is false (example in Section 3). Replace the first sentence of the proof by:

> A gap that is filled at level s is the whole interval between two neighbours among the members of length ≥ s; it may contain shorter members, so gaps of different levels may be nested. Below only gaps of one and the same level are compared.

and the sentence "so G′ is not filled in option i up to level s; it is disjoint from the member of length ≥ s next to G in option i, so dist(G,G′) ≥ s" by:

> Let N_1, N_2 be the two members of length ≥ s next to G in option i (at the beginning of level s). By monotonicity (t_{i′} ≥ t_i) each of them lies in a member of option i′, which has length ≥ s too. G′ is the interval between two neighbours among the members of length ≥ s of option i′; so G′ does not meet N_1∪N_2. As |G′| > t_is ≥ |G|, G′ is not contained in G. Hence G′ lies beyond N_1 or beyond N_2, and dist(G,G′) ≥ s.

**A2 (Lemma 9, to be fixed; first lines of the proof).** Replace "Join two of the intervals … distances ≥ (C_3/c)β." and the choice of r by:

> Join two neighbouring intervals as long as their distance is < (C_3/c)·max(T, largest current length). One joining multiplies this maximum by at most 2+C_3/c, and there are ≤ N−1 joinings. At the end put β := max(T, largest length). Then T ≤ β ≤ K_2QT, all lengths are ≤ β, and all distances are ≥ (C_3/c)β. The windows of the ghost lemma have the half-length r = C log T/T: this is ≥ C log T/β, as needed for the gluing (κA_4/r ≤ (π/4)h with h = (C_3/c)β ≥ T), it gives log(hull(Σ)·r) ≤ C log T, 8r·4e^R ≤ c/8 (T ≥ C(c)), and S is covered by ≤ T^C windows. (S and Σ exchanged: β := max(1, largest length), r = C log T.)

**A3 (Theorem 11, Step 6, to be added: the proof of ∫_{ℝ∖Ω}|F_I|² ≤ t^Ce^{2λ}; the text refers to "Theorem T15 of line T", which is not in the file).** Text:

> Let μ ∈ C^∞, 0 ≤ μ ≤ 1, μ = 1 on I, μ = 0 at distance ≥ h/3 from I, |μ^{(m)}| ≤ (Am²/h)^m for all m, and k = μ^. Then |k(s)| ≤ Ah·exp(−c(h|s|)^{1/2}) for |s| ≥ 1/h. The other blocks have distance ≥ h from I, so F_I = F∗k. The part F1_{ℝ∖Σ} contributes ≤ 1 to ‖F_I‖_2. The part F1_Σ contributes ≤ e^{H_0}∫_{|s|≥ϱ}|k| ≤ 1 to the L² norm on {dist(ξ,Σ) ≥ ϱ}, ϱ = A(H_0+1)²/h. The set {dist(ξ,Σ) < ϱ}∖Ω is covered by ≤ t^C intervals (ξ−r,ξ+r) with ξ ∉ Ω. So ∫_{ℝ∖Ω}|F_I|² ≤ 8+t^Ce^{2λ}.

**Cosmetic.**
- C1 ((4.1)): write "≤ A exp((C_F/K_1)θ(J+n_1)) ≤ 2AN^{0.01}" for the second inequality; e^{C_Fθn_1} is only ≤ e^{C_F/100}. The same in the last line of the proof of Lemma 4.
- C2 (Lemma 5, Corollary 6): "n = max(1,n′), s_{n′} ≤ β < s_{n′+1}"; for β < 2h take n = 1; and replace β by max(β,h) in Theorem 11, so that h/β ≤ 1.
- C3 (Lemmas 7, 8): "dusty" is used for dyadic h, g only. Add in Lemma 8: "We may assume e^{2R} ≥ CN_0/ε, so that l_m, T/g_m ∈ [e^{−2R},e^{2R}]; otherwise S and Σ lie in one interval of relative length e^R ≤ Q := (M_0N_0/ε)^C."
- C4 (Theorem A): Π(1+8ε′_k) ≤ e^{ε/16} ≤ 1+ε/15; the last line remains true: (π+ε/4)(1+ε/15)+ε/8 ≤ π+ε for ε ≤ 1.
- C5 (Section 1): A(h) ≤ 2e^{2R} instead of e^{2R}.
- C6 (Theorem A): C(S,Σ) is not defined. Add: "C(S,Σ) = the smallest C with ∫|f|² ≤ C(∫_{ℝ∖S}|f|²+∫_{ℝ∖Σ}|f^|²); e^E ≤ C(S,Σ) ≤ 2e^E+1."
- C7 (head): "Everything that is used is in this file" is not quite true: Appendix E quotes Steps B, D, E of constructor_B.md, Appendix D quotes Corollary T5, Appendix C quotes T15 (see A3).

## 7. Decisive points, own derivation

**7.1 Why the numbers of intervals disappear.** They enter (a) through logarithms of t ≤ T^C, always with the additive factor (log T)^CN^{3η}, and there are only CR² ≤ C log²T such terms; (b) through |Σ+(−a,a)| ≤ |Σ|+2a·(number of components), which is harmless as long as (number)·a ≪ T, that is e^{R}·e^{R}N^{3η} ≪ T: this is the hypothesis R ≤ (2/5)log T. The main terms are proportional to ρ = CN_0^{−c_7}, where N_0 depends on log(R+2)/ε′ only. (FC) is used once, at the end, for sets with ≤ e^{2R_*(ε)+1} intervals. No step uses a bound for the number of intervals that would grow with T and be put into (FC).

**7.2 Accounting.** Let a step remove 𝒦_{i+1} from S, m = its measure. All its cells have |K| ≤ C_3m_i/N ≤ 2C_3m/N; the cost is the MAXIMUM of the contents, ≤ ρNT·max|K|+D_1 ≤ 2C_3ρT·m+D_1. So the cost is at most a constant times ρT times the measure that has disappeared from S for ever. Σm ≤ 1 for S and for Σ, over all steps of the round and also over different kinds of steps. Case (b) (no comparable cells on I consecutive levels) gives cells that are lighter than 2^{−I}/N, and nT2^{−I} ≤ T/n. So the sum is really the removed measure; nothing is counted twice.

**7.3 Compactness (Lemma 8).** Let l_m be the scale at which S has N_0 windows. Below l_m there is no dust, so A(2l) ≤ 1.1A(l), while 2^{1/4} = 1.19: A grows at most like l^{1/4}. (2.1) at l = T/g gives A(l) ≤ M_0·N_Σ(g) = O(M_0N_0) as soon as Σ has O(N_0) windows of length g. If l_mg_m = PT with P > 1, both N_0l_m and N_0g_m/T are ≤ 2C_9P^{1/4}, their product is N_0²P; so P^{1/2} ≤ 4C_9²/N_0². This uses both (2.1) and the absence of dust for the SAME final pair, for both sets.

**7.4 Very short pieces.** Removals can create very short pieces (cuts at windows, S∩W). They never matter: Theorem 11 and Lemma R use hulls of clusters, distances and numbers of pieces; |S_h| ≤ |S|+h·(number) needs the number only; (N) is used for arbitrary measurable sets; and at the end of a round all pieces are enlarged to the length h′, which costs (number)·h′ ≤ 2e^{−2R_1}.

## 8. Closing remarks

**(1) What is proved.** (FC) implies E ≤ (π+ε)T+C(ε) for all finite unions whose lengths, gaps and hulls lie in [T^{−2/5},T^{2/5}] (Σ: times T). *Conditional* on (FC), which is open. *Unconditional* in Part I: Lemmas 1 to 5, 7, 8, 9, Theorem 11, Corollary 6, (W). *Not proved, and not claimed:* larger ranges (Part II, other auditor), all measurable sets.

**(2) Novelty and credit.** No new search of the literature. Known tools: Nazarov's inequality, the maximal inequality of Hardy and Littlewood, Harnack, Dynkin's formula, Markov's inequality for polynomials, Gevrey cut-offs. The text credits lines C, M, T, B for the single parts; this agrees with what I know from the earlier texts.

**(3) What was not checked.** Part II, Theorem 9, Section 10. Lemma R (Appendix E) with Steps B, D, E of constructor_B.md: checked by me line by line in an earlier audit (`n131_U_audit_hostile.md`), here only its use. Theorem T15 of line T was not opened; A3 replaces it.

*Own programs* in `EX/n131_assembly3_part1_audit_code/`: `check_filling.py` (Lemmas 3, 4, 5), `check_T11.py` (Theorem 11 for one interval Σ), `check_L9.py` (Lemma 9), `martin.py`; outputs `.txt`.
