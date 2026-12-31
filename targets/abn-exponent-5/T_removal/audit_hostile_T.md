Curated by Paata Ivanisvili

# N131, constructor_T.md and constructor_M.md (tools for the passage to all measurable sets): hostile audit

Targets: `n131_night_audit_version/T/constructor_T.md` (md5 a1214fc4...) and `M/constructor_M.md` (md5 ea7399fc...). Started: Wednesday 30 December 2026, 18:19 PT. No blind report and no other audit of these texts was opened.

STATUS: FINAL, 18:44 PT, 30 December 2026. **No fatal point, no gap. All theorems and lemmas of my part are correct as they are stated. Four short pieces of text must be repaired: TF1 (choice of A_1 in T8), TF2 (the remark "T8 contains T6" is true only for b ≤ Ch), MF1 (existence of w in M, Lemma 3), MF2 (periodic form of Lemmas 2, 3 of M); complete texts in Section 8.** The two texts are tools: they do not prove (U)/(X2).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **T1** | VALID |
| **T2** | VALID |
| **T4** | VALID |
| **T5** | VALID |
| **T6** | VALID |
| **T7** | VALID |
| **T8** | VALID WITH FIXES (TF1: choice of the constant A_1; TF2: two remarks). No change of the statement |
| **T9** | VALID (given TF1) |
| **Lemma T10** | VALID |
| **M, Lemma 1** | VALID |
| **M, Lemma 2** | VALID |
| **M, Lemma 3** | VALID WITH FIXES (MF1: existence, continuity and compact support of w). No change of the statement |
| **M, Lemma 5** | VALID; its last sentence VALID WITH FIXES (MF2: periodic form of Lemmas 2, 3) |
| **M, Theorem 4** | VALID as an implication (DR) ⇒ (U). Its hypothesis is false for resonant pairs, as the text says; for generic v it is open |

**Answers to the attack list**

| Point | Result |
|---|---|
| T8 Step 1: which function is the maximum | complete table in 5.2: off Σ_5 it can only be Y_1 or Y_2, on R′ always Y_2; ties are harmless. Correct |
| T8: role of ϵ | force: ϵπb ≤ πh/8 keeps ΛX ≤ −⅜πh; size: ϵ(L−M) pushes Y_1 below L where L > M+D_0. Both are needed, both are correct |
| T8 Step 3: holomorphic function | correct; the jump is e(ζ·)𝐅, small on the whole segment; λ_1 = πhϱ is needed and is there |
| T6: gluing, zone Q | κ = 2log(m+1)+6 has no log K: no circle with r = A_1log t/h. O∪Q has at most N components, because ẽ is convex in every gap |
| T6: regularity at the end points | square root, V ∈ W^{1,p} for p < 2, no singular part of ΛV: ∫ΛV = 0 holds |
| T4: (N) with Ω | legitimate for every measurable set Ω of finite measure; applied to (G∩I_k,Ω), one k at a time |
| T2: large sieve, 3η^{1/2} | correct; condition used: η^{1/2} ≤ δ/√2 |
| T8 for several constants A | A must not depend on A_1: small repair TF1 |
| M Lemma 1: all at once | correct for any number of pieces; it needs the content bound for the original pair |
| M Lemmas 2, 3: constants | all correct (6π, 8, 4, 12π; 2ΣR_i, H_i); existence in Lemma 3 repaired by MF1 |

## 2. T1, T2, T10

| Step | What I checked | Result |
|---|---|---|
| T1 | ‖v_1‖ ≤ q+‖v_2‖ ≤ 2e^{D/2}q; ‖f_A‖² ≤ e^{E(A,X)}‖f_A−g_X‖², the same for B; sum ≤ (4+1)e^{max+D}q²; best g = Q_Σf, then inf over f, since δ(S,Σ) = 1−‖Q_ΣP_S‖² | VALID, even with log 5 |
| T1, remark | E(A,X) ≤ (θ+o(1))π\|A\|\|X\|+o(T) for products ≤ T; so max{(1−x)(1−y), xy} ≥ 1−o(1) | correct |
| **T2, large sieve** | f_w has its support in an interval of length ℓ; for r-separated points Σ\|f_w^(ξ_i)\|² ≤ (ℓ+1/r)‖f_w‖² (the sharp continuous form of the large sieve, N−1+1/δ in the discrete case); one point per cell u, every second cell: r-separated, two families: factor 2 | correct |
| T2, (i), (ii) | ‖Q_Yf‖² ≤ n_A·2υ(ℓ+1/r)‖f‖² = 2(1+ℓr)(n_Aυ/r)‖f‖² ≤ ½η‖f‖²; the same for P_BQ_X | correct (the text has a factor 2 in reserve) |
| **T2, factor 3η^{1/2}** | cross terms: 2‖Q_Xf_A‖‖Q_Xf_B‖+2‖Q_Yf_A‖‖Q_Yf_B‖ ≤ 4η^{1/2}‖f_A‖‖f_B‖ ≤ 2η^{1/2}; squares ≤ η ≤ η^{1/2} | sum ≤ 3η^{1/2}: correct |
| T2, end | η ≤ ½e^{−2E} means η^{1/2} ≤ δ(S,Σ)/√2; min{δ(A,X),δ(B,Y)} ≤ (1+3/√2)δ ≤ 3.13δ ≤ 4δ | VALID; infinitely many cells in B, Y are allowed |
| T10 | one step: the shorter length a gets the weight log_2(4/q), q ≥ 2a, so Ψ falls by ≥ a; all other old lengths get smaller weights; added measure ≤ d < ηa with weight ≤ log_2(4/s): Ψ falls by ≥ ¾a. Growth ≤ (4/3)η·(decrease of Ψ) ≤ (4/3)η log_2(4/s) ≤ 1/3. Before a step the measure is ≤ 4/3, so after it ≤ 4/3+ηa ≤ 2: all logarithms stay ≥ 1 | VALID; components of length ≥ s |

*Own test* (`check_M3_T10.py`): 4000 random sets with up to 60 intervals: growth ≤ .083 of the bound (4/3)η log_2(4/s). The table in Section 6 of T is reproduced (Q = 10, 100, 1000; own solver).

## 3. T4, T5 (light clusters with arbitrary contents)

| Step | What I checked | Result |
|---|---|---|
| input from Lemma R of [U] | Steps (a), (b) there use only f ∈ L²(∪I_k), the lengths and the distances (checked line by line in `n131_U_audit_hostile.md`); off Ω: ‖F_k(ξ)‖ ≤ e^{Φ(ξ)} ≤ e^{λ+1} for every k of the group; for a group with one interval ‖F_1‖ ≤ 2 off Σ_3 | correct |
| Step (c) for one I_k | cut-off = 1 on I_k, 0 at distance ≥ h/3 from it: the part of F_k far from Σ^♯ has norm ≤ 2; the rest is covered by ≤ At^A intervals (ξ−r,ξ+r) with centres ξ ∉ Ω (cut ℝ into intervals of length r, keep those that meet the complement of Ω) | ∫_{ℝ∖Ω}\|F_k\|² ≤ At^A: correct |
| **(N) with Ω** | (N) holds for arbitrary measurable pairs: f1_{I_k} ∈ L²(G∩I_k), \|G∩I_k\| ≤ μ, \|Ω\| < ∞: ∫_{I_k}\|f\|² ≤ c_0^{−1}e^{C_0μ\|Ω\|}∫_{ℝ∖Ω}\|F_k\|². Neither the number of components of Ω nor the structure of G∩I_k enters | correct; this is the point where the length b′ of Lemma R is replaced by the measure μ (at the price C_0 instead of π) |
| sum | ≤ m ≤ t values of k; \|Σ_4\| ≤ W+8A_1N log(m+1)/h | T4 VALID |
| T5, clusters | hulls of different h-clusters have distance ≥ h (the components of S+[−h/2,h/2] are disjoint); m < ∞ since S is bounded | correct |
| T5, Σ_a | every component of Σ_a has length ≥ 2a: N log(m+1)/h = Na ≤ ½\|Σ_a\| | correct |
| T5, removal | e^Dδ > ½: E ≤ D+log 2; otherwise ‖f′‖² ≥ ½, ∫_{ℝ∖Σ}\|f′^\|² ≤ 2δ+2e^Dδ ≤ 4e^Dδ (D ≥ 0) | T5 VALID |

## 4. T6, T7 (one long interval, square-root loss)

| Step | What I checked | Result |
|---|---|---|
| (i) to (iv) | from Lemma R; (iii) Γ ≤ ½log(e^{2Φ_s}+e^{2L})+log(m+1) ≤ max(Φ_s,L)+log(m+1)+½log 2; (iv) ‖F_0‖ ≤ 2+√m·e^{Φ_s} off Σ_3 | correct |
| w̄, (1), (2) | w̄ = M+c off O, Λw̄ = πb in O. In O Λ(M+c) ≤ πb (also where M = 0), so M+c ≤ w̄; Λ(L−w̄−πΔu_O) ≤ πb_0−πb−πΔ = 0 | correct |
| (3) | at a.e. ξ ∉ O: w̄ ≥ M+c with equality at ξ, so Λw̄(ξ) ≤ ΛM(ξ) ≤ πb | correct |
| **zone Q** | ẽ is convex on every component of ℝ∖O and ∞ at its end points: {Δẽ ≤ h/4} is an interval, a half-line or empty in each component. So O∪Q arises from O by enlarging and merging components: **at most N components** (up to end points); O′ adds ≤ 2Nr | correct |
| (4) | Lemma 8 of BOUND with Δ → 2Δ, s → h/4: (h/4)(\|O\|+\|Q\|) ≤ ((h/4)(h/4+2Δ))^{1/2}\|O\| | correct: factor (1+8Δ/h)^{1/2} |
| **Gluing, κ against r** | κ = c+c′+3 = 2log(m+1)+6 contains no log K, so κA_4/r = κA_4h/(A_1log t) ≤ ¼πh with an absolute A_1; no circle | correct |
| case V_0 = w̄ | only on O′: off O′ θ = 1 and ‖u‖ ≥ K (otherwise w̄ ≤ log K+1+c < λ, Y ≤ log K+1−c′+κ < λ), hence Y = Γ+c+3 ≥ max(Φ_s,L,0)−2+c+3 ≥ M+c+1 > w̄ (Γ ≥ 0 is used if M = 0) | correct |
| case V_0 = Y > w̄ | θ > 0, so ξ ∉ O∪Q: −¾πh+πΔẽ(ξ)+κA_4/r ≤ −¾πh+¼πh+¼πh | ΛV ≤ −¼πh: correct |
| **regularity at the end points of O** | near an end point e: w̄ = value+O(\|ξ−e\|^{1/2}), u_O ~ \|ξ−e\|^{1/2}; V ∈ W^{1,p}, p < 2, compact support; ΛV = Hilbert transform of V′ ∈ L^p (no singular part), O(ξ^{−2}) at ∞, and its Fourier transform \|τ\|V^(τ)·const vanishes at 0 | ∫ΛV = 0: correct |
| (5) | ¼πh\|{V > 0}∖O′\| ≤ πb\|O′\|; off Ω: Φ_s ≤ M ≤ w̄−c ≤ λ | T6 VALID |
| groups without I_0 | here the argument of T4 is used for one group (with this r), not its statement; it gives the smaller factor 1+2b/h | correct |
| T7 | Σ^♯ = Σ_a, a = log t/h, N log t/h ≤ ½\|Σ_a\|; numbers t with the property exist, because \|Σ_a\| ≤ \|Σ\|+2N_0log t/h | T7 VALID |

*Consistency:* the normal derivative of the Martin function of an interval of length b_0 at distance h is (b_0/2+h)/(h(h+b_0))^{1/2} ~ ½(b_0/h)^{1/2}: the square root in T6 is of the right order.

## 5. T8, T9 (several long intervals)

**5.1 Facts and Step 1**

| Step | What I checked | Result |
|---|---|---|
| (F1), (F2) | [U], Steps C, D, with ALL gaps of the group | correct |
| (F3), sizes | F_l = 𝐅−Σ_short F_k, so ‖g‖ ≤ √q(2+√m)e^M ≤ te^M ≤ (t/K)e^L; ‖u_l‖ ≥ e^{L−2} ≥ K/e² ≥ 1 | correct |
| (F3), derivatives | Markov's inequality of [U], Step D (Taylor polynomial of degree ≤ t^A, remainder ≤ 1) needs norms ≥ 1: true for u_l by the last line and for g because M ≥ 0; so \|∂_ylog‖u_l‖−∂_ylog‖w_l‖\| ≤ t^A/(rK) ≤ ½πh_L | correct |
| (F3), sign | u_l decays like e^{−πh_Ly} in ℂ_+, w_l in ℂ_−: ∂_ylog‖u_l‖−∂_ylog‖w_l‖ ≤ −2ΛΓ_l−2πh_L; so ΛΓ_l ≤ −πh_L+¼πh_L | ≤ −¾πh_L: correct |
| **role of ϵ, force** | ϵ ≤ ⅓, ϵ ≤ h/(8b): ΛX ≤ −(1−ϵ)¾πh+ϵπb ≤ −½πh+⅛πh = −⅜πh (where M = 0 > Φ_s: ΛM ≤ 0) | correct |
| **role of ϵ, size** | (1−ϵ)(max(M,L)−2)+ϵM ≤ X ≤ max(M,L)−ϵ(L−M)^++c′. So the short function Y_1 loses ϵ(L−M) where L ≫ M: for L > M+D_0, D_0 ≥ κ_1/ϵ, it lies below L, and only the long function Y_2 (with the strong force h_L) remains | correct; this is the point of the construction |
| **the four functions** | see 5.2 | exhaustive, correct |
| conclusion | V_0 = max of locally smooth functions: ΛV ≤ Λ(maximal function); V = 0: ΛV ≤ 0; V Lipschitz with compact support, ∫ΛV = 0: ½πh_L\|R′\| ≤ πb_0\|Σ_5\| | \|R′\| ≤ (2b_0/h_L)\|Σ_5\| |

**5.2 Which of the four functions is the maximum (V(ξ) > 0).** If ξ ∉ Σ_3 and ‖u‖ < K, all four are ≤ log K+1+κ_1 ≤ λ; so ‖u‖ ≥ K off Σ_3.

| Maximum | On Σ_3 | On Σ_4∖Σ_3 | On Σ_5∖Σ_4 | Off Σ_5 |
|---|---|---|---|---|
| M or L (ties included) | possible, ΛV ≤ πb_0 | possible, ≤ πb_0 | possible, ≤ πb_0 | impossible: L ≥ M+log K gives Y_2 ≥ L−2c′+κ_2 = L+1; L < M+log K gives Y_1 ≥ max(M,L)+κ_2+2 |
| Y_1 > max(M,L) | impossible (θ_1 = 0: Y_1 ≤ max(M,L)) | ΛV ≤ −⅜πh+κ_1A_4/r ≤ 0 | ≤ 0 | ≤ 0 |
| Y_2 > max(M,L,Y_1) | impossible (θ_2 = 0: Y_2 ≤ L−1) | impossible (θ_2 = 0) | L ≥ M+log K, otherwise Y_1 ≥ L+κ_2+2 > L+κ_2 ≥ Y_2; so (F3): ≤ −¾πh_L+(κ_2+1)A_4/r ≤ −½πh_L | the same |

On R′ (off Σ_5, L > λ, L > M+D_0): Y_2 ≥ L+1 > M, L and Y_1 ≤ L−ϵ(L−M)+κ_1 < L: always the last row. ∎

**5.3 Steps 2 to 5**

| Step | What I checked | Result |
|---|---|---|
| (1) | in D_1: L(z)−πb_0\|Im z\| is bounded above, the right side extends to a harmonic function in ℂ∖(ℝ∖D_1) with boundary values λ+D_0+m ≥ L | maximum principle: correct |
| (2) | P[w̄]+πb\|Im z\| is harmonic across D_1 and touches (Φ_s(z)−λ)^+ from above at the points of ℝ∖D_1 | subharmonic, mean value over discs: correct |
| **Step 3, choice of ζ** | e^{2A_0} ≤ 4‖u‖²+8, at most q+m−1 gaps: one partial sum has norm ≥ e^{A_0}/(4(q+m)) (A_0 > λ is large) | correct |
| **Step 3, holomorphic function** | \|x−ξ_0\| < 2r and ξ_0 ∉ Σ_5: x ∉ Σ_3, so ‖Ψ‖ ≤ 2, ‖Ψ′‖ ≤ t^A/r, ‖Φ_0‖ ≤ t^A in the disc. Jump of 𝓗 over the real segment: e(ζ·)(G_−+G_+) = Ψ = jump of Φ_0. So 𝓗−Φ_0 is continuous and holomorphic (Morera) in D(ξ_0,ϱ) with values in L²(−r,r) | correct |
| Step 3, decay | e(ζz)F_k(z) = ∫f(x)e^{2πi(ζ−x)z}dx, ζ−x ≥ h/2 on the left: factor e^{−πh Im z} in ℂ_+; on the right the same in ℂ_− | correct |
| Step 3, positive part | α ≥ λ_1 = πhϱ gives P[α] ≥ πh\|Im z\| in the disc, so log^+‖𝓗‖ ≤ log(q+m)+P[α]−πh\|Im z\| | correct; without λ_1 the step would be wrong |
| Step 3, end | λ+w̄(ξ_0) ≤ A_0 ≤ λ+D_0+K_ϱ∗w̄+πΔK_ϱ∗u_1−πhℓ+A log t; ½πhℓ = (2/3)A_1(1+b/h)log t | (3) correct with the constants of TF1 |
| Step 4 | ∫(K_ϱ∗w̄−w̄) = 0; integrand ≥ −πbℓ on D_1, ≥ 0 where w̄ = 0, (3) and (2) on Z; max{½h−y,−b} = ½h−min{y,½h+b}; Lemma 8 of BOUND with s = ½h+b, Δ′ = 2C_8Δ: ½h\|Z\| ≤ (s(s+2C_8Δ))^{1/2}\|D_1\| | \|Ω\| ≤ C((1+b/h)(1+b_0/h))^{1/2}(1+b_0/h_L)\|Σ_5\|: correct |
| Step 5 | as T4; 2λ gives C(1+b/h)log t; \|Σ_5\| ≤ W+10Nr | correct |
| T9 | components of Σ_a ≥ 2a, a = (1+b/h)log t/h: the N-term is ≤ C\|Σ_a\|; removal as in T5; uses (a) to (c) | VALID |

*Own test* (`check_T8.py`). Let Σ^♯ be one interval of length W → ∞ and let a light piece of length μ ≪ h lie at 0, at distance h from the other intervals S. Near 0 the Martin function of S∪{light piece} is X_S(0)((μ/2)²−x²)^{1/2}, so the exact exponent is D = πμW·X_S(0)(1+o(1)), and T8 says X_S(0) ≤ C·(its factor). 1.1 million configurations with 1 to 4 long and up to 5 short intervals: X_S(0) ≤ 1.000 × (1+b_0/h_L)((1+b/h)(1+b_0/h))^{1/2} (equality only for lengths → 0; ≤ .55 for long lengths ≥ 10h, ≤ .50 for ≥ 1000h). For one long interval the ratio tends to ½: the square root is sharp.

*Remark (no correction).* T9 is not always better than T5. For b ≤ h it has the factor (b_0/h_L)(b_0/h)^{1/2}, T5 has b_0/h; so T9 is better only for h_L > (b_0h)^{1/2}. For a light piece in the middle of a gap 2h between two pieces of length b_0 the exact factor is ≈ .7 to .9 times (b_0/h)/log(b_0/h) (`check_T5_T9.py`, b_0/h = 10 to 10⁴); this confirms the sentence "this loss is real (up to a logarithm)" after T5. In remark (c) after T9 "costs the factor b_0/h_L" means: in addition to the factor of T7.

## 6. Text M (Lemmas 1, 2, 3, 5, Theorem 4)

| Step | What I checked | Result |
|---|---|---|
| **Lemma 1** | S_λ = {x ∈ S : \|F(x)\|² > e^λδ′} for ONE F: ∫_{ℝ∖S_λ}\|F\|² ≤ δ′+\|S\|e^λδ′, and F is still a test function for (S_λ,Σ) | correct (trivial, but exactly what is needed) |
| **Lemma 1, removal at once** | F extremal for (S,Σ). If \|F\|² ≤ e^{εT}δ on S_dust, then S_λ ⊂ S∖S_dust (λ = εT), and δ is decreasing in S: E(S,Σ) ≤ E(S∖S_dust,Σ)+εT+log(1+\|S\|). Number, lengths, distances and scales of the pieces do not enter; nothing is iterated | VALID. The same with ∫_{S_dust}\|F\|² ≤ e^{εT}δ instead of the pointwise bound |
| Lemma 1, what it does not give | the bound of the content must hold for the ORIGINAL pair, that is, for one piece while all the other dust is still there. T4 to T9 give this only for the classes that they allow | no error of the text; the open point is there |
| Lemma 2, set-up | c_1 = p−g/2, c_2 = q+g/2: frequencies of u ≤ −g/2, of v ≥ g/2; \|F_D\| ≤ √2\|u\|; \|u\| ≤ (2\|Σ\|)^{1/2}M | correct |
| Lemma 2, Cauchy integral | on every horizontal line ‖C‖_2 ≤ ‖l‖_2 ≤ √2; local norm (dt/2ρ on [−ρ,ρ]) ≤ (2/2ρ)^{1/2} = ρ^{−1/2} | correct |
| Lemma 2, continuation | jump of G_1 at x: −((u+v)1_S)(x+·) = 0 in L²([−ρ,ρ]) if dist(x,S) > ρ; boundary values are continuous in x (translations in L²), so G_1 is analytic there | correct |
| Lemma 2, one step | φ_1(x) ≤ log 3+mean(…)^+ ≤ 2+…; the disc D(x,ρ) avoids the cut because dist(x,S) > 2ρ | correct |
| **Lemma 2, constants** | κ = πgρ = 6π; (Pφ_1−πg\|y\|)^+ ≤ 2κ+Pφ_2−πg\|y\| (right side ≥ κ); mean of πg\|y\| = πg·4ρ/(3π) = 4gρ/3 = 8: this is (2.2) | correct |
| Lemma 2, comparison | w for the sink g/2: w(x) ≥ mean Pw−4; so φ_2−w ≤ N+4−6 = N−2 off S^{+2ρ}, ≤ 0 on it by the choice of H; N ≤ max(0,N−2) needs no point where the supremum is attained | N ≤ 0; factor 2ρ^{−1/2}e^{12π+w}: VALID |
| **Lemma 3, size** | ν_i(ℝ) = 2πgR_i; 0 = ∫Λw ≤ ν(ℝ)−πg\|{w > 0}\| | ≤ 2ΣR_i: correct |
| **Lemma 3, height** | concavity of t ↦ log\|x−t\|: z ≤ 0 for \|x\| ≥ R_i; Kato, test with (z^+−w)^+; on J_i the mean of log\|x−t\| over J_i is ≤ log r_i−1, the integral over (−R_i,R_i) ≥ 2R_i(log R_i−1) | z ≥ 2gR_i log(R_i/r_i) = H_i: correct |
| Lemma 3, existence | "v ≥ 0 in the closure of C_c^∞ in the form norm": in one dimension this closure is not a space of functions; "compact support" is stated without proof | **to be fixed: MF1** |
| Lemma 3, last claim | R = H_i/(gL): log(R/r_i) = L+log 2−log L ≥ L/2 (min of L/2−log L is 1−log 2, at L = 2) | correct |
| **Theorem 4** (a) | means over θ: #Λ/v has mean T, ‖p−q‖² has mean δ; Markov ⅛+⅛ | probability ≥ ¾: correct |
| Theorem 4 (b) | density of kv at y−x: 1/(\|k\|T²) ≤ 2/r, at most r/(2T²)+1 values k, r ≥ T²: sum ≤ 1/T²+2/r ≤ 3/T²; P(A_x) ≥ 1−3/T²−12/(μ_0T²) | correct |
| Theorem 4 (c) | ∫_{S_lt}\|f\|² ≤ 4∫_{E_lt}\|q\|²+4‖p−q‖² ≤ 64e^{εT}δ; ∫_{ℝ∖Σ}\|f_h^\|² ≤ 2δ+128e^{εT}δ; ‖f_h‖² ≥ ½ if δ < e^{−εT}/128 | VALID as an implication |
| Theorem 4, with (FC) | S_h lies in ≤ 1+2/μ_0 intervals of length 4; if \|S_h\|T is bounded use (N) | correct |
| Theorem 4, hypothesis | (DR) is false as stated (the text gives the counterexample E = q equal arcs, Λ = (q/v)ℤ; I checked it: p has the period v/q, so the pair is one arc of measure 1/q against one interval of frequencies of length qT, E = πT+O(log T), although all cells of E are light) | the implication can only be used for generic v, θ |
| Lemma 5 | #Λ ≤ 8vT gives \|Σ′\| ≤ 8vT/(2v) = 4T; \|φ_0\| ≥ 1 on one period; Σ_k\|φ_0(x+k)\|² ≤ C; cut-off error e^{−cT^{3/2}} against δ ≥ e^{−CT} | VALID |
| Lemma 5, "word for word for periodic functions" | Lemma 2 needs another function instead of the Cauchy integral of l (l is not in L²(ℝ)) and 2ρ ≤ v; Lemma 3 needs 2ΣR_i < v | true, **to be completed: MF2** |

*Own tests.* `check_M3_T10.py` (line, dense collocation with an active set iteration, 150 random families): min of w/H_i on J_i = 1.155 (claim ≥ 1), |{w > 0}| ≤ .794·2ΣR_i (claim ≤ 1). `check_M3_circle.py` (circle, 120 families, 2ΣR_i/v up to .98, the same R_i): 1.204 and .926.

## 7. Decisive points, own derivation

**7.1 Large sieve (T2).** Let supp f ⊂ I, |I| = ℓ, and let ξ_i be r-separated. Let B ≥ 1_I be Selberg's majorant with B^ = 0 off (−r,r), ∫B = ℓ+1/r. Then ‖Σa_ie(ξ_ix)‖²_{L²(I)} ≤ ∫B|Σa_ie(ξ_ix)|² = B^(0)Σ|a_i|² = (ℓ+1/r)Σ|a_i|². By duality Σ|f^(ξ_i)|² ≤ (ℓ+1/r)‖f‖². Nothing else is used about the cells, so the number of the cells of B and Y may be infinite.

**7.2 The step from length to measure (T4).** Let I be one interval of the group, F = (f1_I)^, and |F| ≤ "small" in the mean off Ω. The pair to which (N) is applied is (G∩I, Ω), not (I,Ω): f1_I vanishes off G∩I, so ∫_I|f|² ≤ c_0^{−1}exp(C_0|G∩I||Ω|)∫_{ℝ∖Ω}|F|². (N) is Nazarov's inequality for two arbitrary measurable sets of finite measure; its constant does not depend on the number of components of Ω. The only place where b enters is |Ω|. This is correct and it is the whole gain over Lemma R.

**7.3 T8, Step 3, once more.** Let ξ_0 ∉ D_1, A_0 = max(Φ_s,L)(ξ_0) > λ. One partial sum G_− (intervals left of a gap with centre ζ) is as large as e^{A_0} up to the factor 4(q+m). Put 𝓗 = e(ζ·)G_− above and −e(ζ·)G_+ below the real line. Both parts decay like e^{−πh|y|}, because all intervals have distance ≥ h/2 from ζ. On the segment |x−ξ_0| < 2ϱ the two boundary values differ by e(ζ·)𝐅, which is small there (norm ≤ 2, derivative ≤ t^A/r). So 𝓗 is holomorphic in the disc up to an error of size t^A, and the mean value property for log^+ gives A_0 ≤ mean over the disc of (P[α]−πh|y|)+A log t: the value at ξ_0 is smaller than the mean of P[α] by πhℓ. If only the short intervals are counted, the same function grows at most like πb|y|, which is (2). The long intervals enter α only through (1), with the price πΔu_1, and this is the term Δe in (3). The disc has the radius ϱ = r, and x ∉ Σ_3 for |x−ξ_0| < 2r because Σ_5 ⊂ D_1. No derivative of u_1 at the end points of D_1 is used: this is why no regularity problem occurs here (in contrast to T6, where it is settled by ΛV ∈ L^p, p < 2).

**7.4 T6 against T8.** In T6 the gluing constant κ = 2 log(m+1)+6 contains no log K; therefore r = A_1log t/h is enough. In T8 κ_1 contains ϵ log K and D_0 contains κ_1/ϵ ~ (1+b/h)log t; therefore r must have the factor 1+b/h. There is no circular choice of constants in either proof (for T8 see TF1).

**7.5 Can the removal be done "at once"? (M, Lemma 1).** Yes. For one function F the set where |F|² is small is removed in one step, at the cost log(1+|S|). The statement does not say that every light piece has a small content; that must be known for the pair with ALL pieces present. T5, T7, T9 give this for one class of light pieces while the remaining set satisfies the assumptions on lengths and distances. So Lemma 1 removes the problem "the costs of many scales add up", and not the problem "the content of a light piece next to pieces of several intermediate classes".

## 8. Issues and complete texts of the fixes

No fatal point. No gap in the sense of a missing idea.

**TF1 (T8, to be fixed, small: choice of A_1).** The text says "A denotes constants that do not depend on A_1" and uses Hr ≤ t^A, log K ≤ A log t, D_0 ≤ A(1+b/h)log t, and then "if A_1 is large". But b_0r contains the factor A_1, so Hr ≤ t^A cannot hold with an A that does not depend on A_1 (t bounded, A_1 → ∞). The dependence is only logarithmic, and the proof is saved by the following text, to be put after "Notation":

> *Choice of A_1.* H ≤ (q+m)(b_0+g_0) with g_0 = A_2(E+1)²/r, E ≤ At² by (N), and b_0r = A_1(1+b/h)(b_0/h)log t; so Hr ≤ A_1t^A. Therefore (F1) to (F3) hold with c′ ≤ A log t and K = (A_1t)^A, where A does not depend on A_1. Hence κ_2 ≤ A log t, κ_1 ≤ A(log t+log A_1), D_0 ≤ A(1+b/h)(log t+log A_1), and the error "A log t" in Step 3 is A(log t+log A_1). The conditions κ_1A_4/r ≤ ⅜πh and (κ_2+1)A_4/r ≤ ¼πh_L of Step 1, and D_0+A(log t+log A_1) ≤ ½πhℓ = ⅔A_1(1+b/h)log t of Step 3, follow from A(log t+log A_1) ≤ c_1A_1log t with an absolute c_1 > 0. Since t ≥ 4, this holds if A_1 is larger than an absolute constant. We fix such an A_1.

**TF2 (two remarks on T6 and T8, to be fixed, one sentence each).** "For q = 1 this contains Theorem T6" and "Theorem T8 below contains Theorem T6" are true only for b ≤ Ch: T8 has N(1+b/h)log t/h and C(1+b/h)log t, T6 has N log t/h and A_0log t. Texts:

> (after T8) For q = 1 and b ≤ h this contains Theorem T6, up to the constant. For b > h the coefficient of W is smaller than in T6 by the factor (1+b/h)^{1/2}, but the terms with log t are larger, by at most the factor 1+b/h.

> (after T7) *Remark.* For b ≤ h Theorem T8 below contains Theorem T6, and it allows several long clusters. T6 is kept because its proof is shorter and because its terms with log t are better for b > h.

**MF1 (M, Lemma 3, to be fixed: existence, continuity, compact support).** The closure of C_c^∞(ℝ) in the norm ⟨v,Λv⟩^{1/2} is not a space of functions in one dimension (constants are limits of 0), and the compact support is not proved. Replace the sentences from "Let w be the minimizer" to "Λw ≤ 0 on {w = 0}" by:

> Let all J_i lie in [−e_1,e_1] (after a translation), c_♯ = max_i 2πgR_i/r_i (so ν ≤ c_♯), e_2 = e_1exp(c_♯log 2/(πg)), and
>  w^♯(x) = (πg/log 2)∫_{e_1}^{e_2}((s²−x²)_+)^{1/2}ds/s.
> Λ(s²−x²)_+^{1/2} is 1 for |x| < s and 1−|x|(x²−s²)^{−1/2} for |x| > s, and ∫_0^1((1−τ²)^{−1/2}−1)dτ/τ = log 2. Hence Λw^♯ = c_♯ on (−e_1,e_1) and Λw^♯ ≥ −πg for |x| > e_1. So w^♯ ≥ 0 is continuous with support [−e_2,e_2], and Λw^♯ ≥ ν−πg on ℝ.
> Let w be the minimizer of ½⟨v,Λv⟩−∫(ν−πg)v over the closed convex set of all v ∈ H^{1/2}(ℝ) with v ≥ 0 and v = 0 off [−2e_2,2e_2]; on this set ⟨v,Λv⟩ ≥ c‖v‖_2² with c = c(e_2) > 0, so w exists. The competitor min(w,w^♯) gives ⟨Λ(w−w^♯),(w−w^♯)^+⟩ ≤ 0, hence w ≤ w^♯ and supp w ⊂ [−e_2,e_2]. By the Lewy–Stampacchia inequality ν−πg ≤ Λw ≤ (ν−πg)^+ on (−2e_2,2e_2). For |x| > e_2 we have Λw(x) = −(1/π)∫w(y)(x−y)^{−2}dy, which increases with |x|; so Λw ≥ −πg = ν−πg also for |x| ≥ 2e_2. Thus Λw is bounded and O(x^{−2}), w′ ∈ L^p for 1 < p < ∞, w is continuous, Λw = ν−πg on the open set {w > 0}, and Λw(x) = −(1/π)∫w(y)(x−y)^{−2}dy ≤ 0 at almost every x with w(x) = 0.

(Tested numerically: `check_MF1.py`, Λw^♯ = c_♯ to 4 digits on [−e_1,e_1], minimum outside −.9985πg.)

**MF2 (M, Lemma 5, last sentence, to be completed).** "Lemmas 2, 3 above hold word for word for periodic functions" is true, but the Cauchy integral of l is not defined for a periodic l, and Lemma 3 needs a condition. Replace the sentence by:

> *Periodic form of Lemmas 2 and 3.* Let F = Σ_{λ∈Λ}c_λe^{2πiλx} be as in (DR), norms over one period, E in the place of S, #Λ/v in the place of |Σ|, and 2ρ ≤ v. The components of l = (e_{−c_1}F,e_{−c_2}F)1_{E^c} are periodic up to a factor of modulus 1. Let l_+ and l_− be the parts of l with frequencies ≥ 0 and < 0, and put C = l_+ in ℂ_+, C = −l_− in ℂ_−. Then C has the jump l, and on every horizontal line its norm over one period is ≤ ‖l‖ ≤ 2^{1/2}; as 2ρ ≤ v, ‖𝐂(z)‖ ≤ ρ^{−1/2}. The rest of the proof of Lemma 2 does not change. In Lemma 3 let first 2ΣR_i < v. Then ∫(ν−πg) < 0 over one period, the functional is coercive on {w ∈ H^{1/2}(ℝ/vℤ), w ≥ 0}, and the minimizer w satisfies |{w > 0}| ≤ 2ΣR_i as before. For w ≥ H_i consider w as a periodic function on ℝ (Λ is the same operator) and compare it with the function z^+ of Lemma 3 on the line; (z^+−w)^+ has compact support. If 2ΣR_i ≥ v, take w = max_iH_i.

**Cosmetic.**
- C1 (T6): "Groups that do not contain I_0 are settled by Lemma T4": the statement (3.1) cannot be used for one group, because ∫_{ℝ∖Σ^♯}|F^𝒢|² is bounded only locally. Text: "For a group that does not contain I_0, steps (a), (b) in the proof of Lemma T4, with the present r ≥ A_1log(m+1)/h, give Ω with |Ω| ≤ (1+2b/h)|Σ_4|, which is not larger than (5)."
- C2 (T8, (F3)): after "By Markov's inequality (Step D)" add "(it needs norms ≥ 1; here ‖u_l‖ ≥ e^{L−2} ≥ K/e² ≥ 1 and e^M ≥ 1)".
- C3 (T8): after "put b_0 = b" add "(L, Γ_l, Y_2 and R′ are then omitted; groups without short intervals need no proof)".
- C4 (M, Lemma 1, *Meaning*; an addition, not a correction): "The integral bounds of T can be used in the same way. For the extremal pair P_SF = (1−δ)^{1/2}f, f ∈ L²(S), ‖f‖ = 1, ∫_{ℝ∖Σ}|f^|² = δ. Let S_1,…,S_n ⊂ S be classes of light clusters with ∫_{S_j}|f|² ≤ e^{D_j}δ, each bound proved for the ORIGINAL pair (for example T5 for n different values of h). Then ∫_{ℝ∖(S∖∪S_j)}|F|² ≤ δ(1+Σe^{D_j}), so E(S,Σ) ≤ E(S∖∪S_j,Σ)+max_jD_j^++log(n+1): the costs of the classes are not added."

## 9. Closing remarks

**(1) Does it answer the question of the sheet?** No, and the texts do not say so. *Proved without conditions:* a cut costs only the angle between two spaces (T1); two parts separated by a factor e^{−2C_0T} in the cell masses decouple (T2); all light clusters of one class can be removed, with a cost proportional to their MEASURE and with the geometric factor 1+b/h (T5), (1+b/h)(1+b_0/h)^{1/2} next to one long cluster (T7), (1+b_0/h_L)((1+b/h)(1+b_0/h))^{1/2} next to several (T9); gaps can be filled (T10); costs of different classes are not added (M, Lemma 1). *Only an implication:* M, Theorem 4. *False as stated (the text says so):* (DR) for all pairs on the circle. *Only numerical:* Sections 4 and 6 of T. *Open:* the passage to all measurable sets, (U)/(X2). Exactly missing is the case in which, at one scale, light clusters lie at a small distance from pieces of several intermediate classes; there no theorem of T gives a cost o(T), and M, Lemma 1 does not help because it needs a small content in the original pair. (DR) for generic v is not proved either.

**(2) Novelty and credit.** I made no new search of the literature. Known tools: Nazarov's inequality, the large sieve in the form of Selberg and of Montgomery–Vaughan, Kato's inequality, the obstacle problem for |d/dx| with the Lewy–Stampacchia inequality, Martin functions, Poisson–Jensen type estimates. The method "partial sums at the gaps, negative force −πh" is from line B ([U], Lemma R); T gives this credit. New in T are the use of the measure in the last step (T4), the zone Q (T6), the four functions with the weight ϵ and the comparison in discs (T8). New in M is Lemma 2 without any assumption on the number of pieces.

**(3) What was not checked.** Section 4 of T (numerics for the eigenvalues); T11, T12 (I read them and found no error, but they are not in my part and get no verdict here); the other files of the night folder; (FC) is taken as given. Lemma R of [U] and Lemmas 6, 8 of BOUND_FINAL_D were audited by me before (VALID) and are used as inputs. I did not open any blind file or another audit of these two texts.

*Own programs* in `EX/n131_T_audit_code/`: `check_T8.py` (geometric factors of T6, T8), `check_M3_T10.py` (M Lemma 3, T10, Section 6 of T), `check_M3_circle.py` (M Lemma 3 on the circle), `check_MF1.py` (supersolution of fix MF1), `check_T5_T9.py` (T5 against T9), `martin.py` (Martin functions); outputs in the files `.txt` of the same names.
