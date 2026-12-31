Curated by Paata Ivanisvili

# Hostile audit of n131_night_audit_version/B/uniformity.md, Sections 10 and 12 (Lemma R′, U15, U16; Lemma U17, Theorem U18)

Started 2026-12-30 18:19 PST. Audited file: md5 cf1a2995e82892ba447740ad400c12e5. Rules: briefs/CHECK_BRIEF.md. No blind report was opened. Sections 1–9, 11 were audited before (n131_U_audit_hostile.md) and are used here as stated there.

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| Lemma R′ (10.1) | VALID, unconditional |
| Claim U15 (10.2), (10.3) | VALID, unconditional |
| Claim U16 | VALID WITH FIXES (V1, one line); needs (FC) |
| Lemma U17 (12.1) | VALID WITH FIXES (V2, one line), unconditional |
| Step 1 (payment) | VALID WITH FIXES (V6, one clause; V7) |
| Step 2 (causes of growth) | VALID, given (MS) |
| **Step 3 (no loops), all exponents x, also x > 1** | **VALID** |
| Step 4 (conclusion, log* rounds) | VALID WITH FIXES (V3, V4, V5, V8) |
| **Theorem U18: (MS) and (FC) ⇒ exponent π+ε for range ≤ exp(T^c)** | **VALID WITH FIXES (V3–V8)**, as an implication; (MS) is OPEN (V9) |
| (MS′) of the common log, 17:46 (2), enough? | **YES** (1.1); "one loop" needs the largest h_1; the caution there can be dropped (1.2) |

## 1. Which weaker form of (MS) is enough? (saved early, for the constructors)

Notation of the text: A(h) = |S_h|, TB(g) = |Σ_g|, n_S, n_Σ, p, growth scale = {h n_S(h) ≥ 4(ε/R)A(h)}. All statements of this section are proved here.

**1.1. (MS′) is enough: YES.** Step 2 gives, for growth scales, (a) B(p/h) ≥ p^{-2}A(h)/h, (b) A(p/g) ≥ p^{-2}TB(g)/g. Let h_1 be the LARGEST growth scale of S with A(h_1) > p^8h_1. By (a) B(p/h_1) ≥ p^6, so Σ has a growth scale ≤ p/h_1; g_2 = the largest one, B(g_2) ≥ ¼B(p/h_1), so TB(g_2)/g_2 ≥ ¼p^{-3}T·A(h_1). By (b) A(p/g_2) ≥ ¼p^{-5}T·A(h_1) > 2, so S has a growth scale ≤ p/g_2; h_3 = the largest one, A(h_3) ≥ (1/16)p^{-5}T·A(h_1) > A(h_1), so h_3 > h_1. If A(h_3) ≤ p^8h_3 ≤ p^9/g_2, then wT ≤ TB(g_2) ≤ 4p^{11}, which is false. So h_3 contradicts the choice of h_1. If TB(g_1) > p^8g_1 for a growth scale g_1 of Σ, (b) gives a growth scale h ≤ p/g_1 of S with p^9/g_1 ≥ A(h) ≥ ¼p^{-2}TB(g_1)/g_1, again wT ≤ 4p^{11}. Step 4 is unchanged. ∎
*Correction to the log:* "one loop gives a contradiction" is true only for this choice of h_1 (or after repeating the loop): h_3 > h_1 is possible, and then A(h_3) ≥ cp^{-5}T·A(h_1) alone is no contradiction.

**1.2. The caution in the log (17:46) can be dropped: line C's formula implies (MS′).** Let u_S be the solution of Λu = 1 on S, u = 0 off S (mean exit time; u_S ≤ |S|/2).
*Lemma F.* For ANY finite union S of intervals, any h > 0, and all h-clusters K of S there are numbers g_K ≥ 0 with
  sup_{S∩K}u_S ≤ ½|S∩K|(1+g_K), Σ_Kg_K ≤ |S|/h.
*So sup_{S∩K}u_S ≤ (R/ε)|S∩K| for all h-clusters except at most (ε/R)|S|/h ≤ (ε/R)A(h)/h. No condition on lengths or distances of the long clusters, no square root.*
*Proof.* g_K := (1/π)∫_{S∖K}u_S(y)dist(y,K)^{-2}dy. On S∩K the function u_S1_K satisfies Λ(u_S1_K) = 1+(1/π)∫_{S∖K}u_S(y)(x−y)^{-2}dy ≤ 1+g_K; the maximum principle and u_{S∩K} ≤ ½|S∩K| give the first claim. Next to K there are two intervals of length h without points of S, one on each side. For y ∈ S∖K let z_K be the one on the side of y: dist(y,K)^{-2} ≤ (1/h)∫_{z_K}(y−z)^{-2}dz. For fixed y these intervals z_K are disjoint. So Σ_{K∌y}(1/π)dist(y,K)^{-2} ≤ κ(y)/h, κ(y) = (1/π)∫_{ℝ∖S}(y−z)^{-2}dz. Hence Σ_Kg_K ≤ (1/h)∫_Su_Sκ = (1/h)∫_S(G_Sκ)(x)dx (G_S = Green function of S, symmetric), and G_Sκ ≤ 1, because Λ1_S = κ on S (probability to leave S by a jump). ∎ [For G_Sκ ≤ 1 use min(κ,n) and n → ∞. Checked with 60 random sets, code_n131_U18_hostile/fubini.py.]
*Consequence.* If content(K) ≤ p|Σ_{p/h}|·sup_{S∩K}u_S+D_0/2 for the h-clusters K [C, 17:42, (2)], then (MS′) holds with p² in the place of p. *The trick:* do not estimate one K; sum over K and use the symmetry of the Green function.
*Small test of C's formula itself (cform.py; no proof, random search and no maximization).* Limit regime t → ∞ with fixed shapes, as in the late rounds; x in a SHORT component that no mirror reaches (next to one long interval at distance .02 or .1, between two long ones, last of three short ones), 304 random Σ with 2–4 components: exponent/(|Σ|u_S(x)) ≤ 0.96, for Σ = one interval 0.97–1.10 (exact value 1, fitted at t = 14…30). So no Σ worse than the interval was found. Dusty Σ at the dual scale (first round) is not tested here.

**1.3. Weaker forms that are enough (they can be combined).**
(W1) *A small part of the clusters suffices.* It is enough that at every growth scale at least n_S(h)/p of the h-clusters satisfy (12.2) (instead of all but (ε/R)A(h)/h), with the additive term ½wTp^{-3}. Change in Step 1: rule (F) with the part p^{-2} in the place of ε/R and the floor D_0 = wTp^{-3} (≤ CR²p² steps, total cost ≤ wT). Then at a growth scale ≥ p^{-2}A(h)/h clusters are good and have content > D_0, and (12.4), (12.5) hold with p^{-5} in the place of p^{-2}; Step 3 gives A(h) ≤ p^{14}h if T ≥ p^{60}.
(W2) *Only growth scales with A(h) > p^{14}h, only short clusters.* At a growth scale n_S(h) ≥ 4(ε/R)A(h)/h, and at most (ε/R)A(h)/h clusters are longer than (R/ε)h. So K may be assumed to have length ≤ (R/ε)h, and by Lemma F also g_K ≤ R/ε, i.e. K is "far" from the long clusters in the averaged sense.
(W3) *Only the sum of the two loss exponents counts.* Let (12.2) hold with (σ/h)^{ω_S} for S and (τ/g)^{ω_Σ} for Σ, ω_S, ω_Σ < 1 fixed. If ω_S+ω_Σ ≤ 1, the loop closes (Q(h) = A(h)h^{−ω_Σ}; Q(h_3) ≥ (1/16)p^{-6}T(σ_1/h_1)^{1−ω_S−ω_Σ}Q(h_1); p ≤ T^{c}, c depends on the exponents). Result: A(h) ≤ p^{M}h at growth scales, M = 4/(1−ω_S), instead of p^8h. E.g. (MS′) for S and ANY power gain over the linear loss for Σ. With ω_Σ = 1 the loop is empty.
(W4) *Only final pairs.* (MS) is used only for pairs from which nothing can be removed in Step 1. So one may assume: for all h and D ≥ D_0 the h-clusters of content ≤ D have total measure ≤ 4D/(wT), in both sets.
(W5) *From the second round on* all lengths and gaps of Σ are ≥ Te^{−R_j} with e^{3R_j} ≤ T^{1/2}. Then |Σ_a| ≤ 2|Σ| for all a that occur, and content(K) ≤ p|S∩K|(A(h)/h)^{ω}T+D_0/2 with ANY fixed ω < 1 is enough.
**Not enough:** (12.2) with |Σ_{p/h}| in the place of |Σ_{p/σ}| and a power loss (σ/h)^{ω}, ω > 0: then A = T^{2/3}h^{1/3}, B(1/h) = (A/h)^{1/2} (ω = ½) is consistent with (12.4), (12.5), and the loop does not close (B's caution is right here).

## 2. Section 10 and Lemma U17: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| R′, parts (a), (b) of Lemma R | they use only "F_k has its spectrum side in I_k"; Σ_k‖F_k‖² = e^{2Φ} ≤ e^{2λ+2} off Ω, abs(Ω) ≤ (1+2b/h)(W+8Nr) | right (Lemma R: audited before) |
| R′, L² bound off Ω | F_k = F∗μ_k^: at distance ≥ ϱ from Σ^♯ norm ≤ 1+1; number of windows ≤ (W+2Nϱ)/r+2N ≤ t^A, because W/r ≤ hW/(A_1 log 2) ≤ t | right |
| R′, last step | (N) for (S_k,Ω): only the measure of S_k enters | right |
| U15, multipliers | k ≤ 4T_*, on w the argument is ≤ (π/8)T_*^{−1/2}, so φ_w² ≥ c; spectrum in [−k/(8hT_*), …] ⊂ [−1/(2h),1/(2h)]; tails (2e)^{−2k} | right |
| U15, number of cells in V_w | (n−1)h ≤ R_0hT_* | n ≤ R_0T_*+1, right |
| U15, Σ^♯ = Σ+[−a,a] | every component has length ≥ 2a, so N·log(m+1)/h ≤ C abs(Σ^♯); finitely many components for every measurable Σ with finite abs(Σ^♯) | right |
| U15, sum over w | overlap CT_*^{1/2}, factor m ≤ CT_*, e^{−2T_*} ≤ δ | right; T_*^{3/2} goes into the logarithm |
| (10.3) | extremal F, S∖S_𝒥; exchange of roles | right |
| U16, class of S at position p | cells of Σ left: positions q ≤ p, 2·2^qT^{1/2}μ_(q) of them, fattened length ≤ C_Ka | cost as stated |
| U16, separation of Σ_1 | μ_D = 0 on Σ_1, = 1 on the dust: T/K−T/(8K) > T/(2K); abs(κ_1) ≤ C_KT(4Kk/(πTx))^k, R_1 = R_1(K) | right |
| U16, U15 for u | leak ≤ 2δ, but ‖u‖ may be small, and abs(S^+)·abs(Σ_D) may be huge, so the RELATIVE leak has no lower bound e^{−CT} | **V1**, one line |
| U16, sums | Σ_pΣ_{q≤p}2^{−(p−q)}μ_(q) ≤ 2; at most C(c√T+log T) positions, each with C_K(p+log T) | ≤ εT/2 for c ≤ c(ε,K), right |
| U16, end | S′ in 2^{p_0} intervals; the dust of Σ with positions < p_0 stays and is arbitrary: allowed in Prop. 13(b) | right, needs (FC) |
| U17, two windows | facts (i)–(iv) of T6 with r′ = abs(Σ)/(8N): far part e^{−a(g_0r′)^{1/2}} with g_0r′ = A_2(E+1)²; derivatives cost n²/(r′h), 1/(r′h) = 8N/(h·abs(Σ)) ≤ 8t | right |
| U17, comparison function | off O′ L ≤ M+c = w̄; in O′ Λ(L−w̄−πΔu_{O′}) ≤ πb_0−πb−πΔ = 0 | right |
| U17, zone Q | Lemma 8 of [B] with 2Δ, s = h/4: abs(O′∪Q) ≤ (1+8Δ/h)^{1/2}abs(O′), abs(O′) ≤ 2abs(Σ) | right |
| U17, gluing | κA_4/r ≤ πh/4 needs r = A_1log t/h only here; off O″ Y = Γ+c+3 > w̄; ∫ΛV = 0 gives abs({V>0}∖O″) ≤ (4b/h)abs(O″) | right |
| U17, abs(O″) | ẽ is convex in the gaps of O′, so every component of O′∪Q contains one of O′; if r′ > r, then abs(O′+(−2r,2r)) ≤ 2.5abs(Σ) | right; N·a does not occur |
| U17, groups without I_0 | T4 has to be used with Σ^♯ = Σ_a (not Σ), else N(Σ)·a appears | **V2**, one line |
| use of U17 in U18 | none (it is only a "known case" of (MS)) | – |

**V1 (to be fixed; one line). U16, use of U15 for u.** U15 assumes δ ≥ e^{−T_*} for ‖F‖ = 1. *Add to U15:* "The proof uses the lower bound only in e^{−2T_*}‖F‖² ≤ δ. So (10.2) holds for every F ≠ 0 with δ replaced by any number δ′ ≥ ∫_{ℝ∖S}|F|²+∫_{ℝ∖Σ}|F^|² with δ′ ≥ e^{−T_*}‖F‖²." *In U16:* "apply this to u with δ′ = 2δ, T_* = C_0T+C; ‖u‖ ≤ 1."
**V2 (to be fixed; one line). U17.** *Add:* "For a group 𝒢 without I_0 the function f1_𝒢 has ∫_{ℝ∖Σ_a}|(f1_𝒢)^|² ≤ t^A (bounded on windows off Σ+[−3r′,3r′], and L²-norm ≤ 2 at distance ≥ ϱ); Lemma T4 with Σ^♯ = Σ_a, whose number of components is ≤ |Σ_a|/(2a), gives D ≤ C|G∩I_k|(1+b/h)|Σ_a|+C log t."

*Test of 1.1 and 1.3 (loop2.py; exponent model A = T^{a(x)}, B = T^{b(y)}, all scales h = T^{−x}, −4 ≤ x ≤ 4, largest pair (a,b) allowed by the rules).* The loop closes for (ω_S,ω_Σ) = (½,½), (0,0), (0,.9), (.9,.1), (.7,.3); it does not close for (.7,.7) and for losses (½,½), (0,.3) with |Σ_{p/h}|. This agrees with 1.1, (W3), "Not enough" and Remark (b) of the text.

## 3. Theorem U18: step – what I checked – result (in the order of the task)

**Answer to the main question.** Steps 1–3 are true for ARBITRARY measurable S, Σ, at scales h ≥ h_0, g ≥ g_0. The theorem itself needs that the sets do not grow below h_0, g_0 (4.1); for finite unions with range ≤ exp(T^c) this holds automatically. No step is wrong; the text needs V3–V9.

| point of attack | what I checked (derived again) | result |
|---|---|---|
| First reduction (Step 1) | removing h-clusters of content ≤ D: E(S,Σ) ≤ E(S′,Σ)+D+log(1+t), log t ≤ CR ≤ D_0; (P) steps: cost ≤ 2D ≤ ½wT·(removed relative measure); (F) steps: A(h) falls by 1−ε/R, stays ≥ e^{−R}, CR scales, so ≤ CR³/ε steps of cost 2D_0; every step removes whole clusters, so the process stops | right, total ≤ 2wT; "relative" to which measure: V6 |
| Order of the removals | contents always for the current pair and its own extremal function; (12.3) and (MS) are used only for the final pair | right, no order is needed |
| Clusters for measurable sets | S_h has at most abs(S_h)/h components, for every measurable S and h ≥ h_0; Steps 1–3 use only scales h ≥ h_0 = e^{−R}, g ≥ g_0 | right; exact class of measurable sets: 4.1 |
| (12.3) | ∫_{D_0}^∞min{1,4D/(wT)}D^{−2}dD = (4/(wT))(1+log(wT/(4D_0))), wT/D_0 = CR⁴/ε | right |
| Exceptional clusters (Step 2) | ≥ 4(ε/R)A/h clusters, minus (ε/R)A/h from (MS), minus (ε/R)A/h of content ≤ D_0 (each occupies length ≥ h in S_h) | ≥ 2(ε/R)A/h remain, right |
| (12.4), (12.5) | 1 = ∫_{S∩K}dx/abs(S∩K), sum over the good K, ≤ CR dyadic σ, p absorbs CR²log(R/(εw))/(εw) | right |
| Growth scale | A(2h) ≤ A(h)+hn_S(h); between growth scales A grows by ≤ (1+4ε/R)^{CR}; below θe^{−R}, θ = ε/R, A(h) ≤ (1+θ)abs(S); for h ≥ hull(S) every h is a growth scale, harmless | right, needs R ≥ C log(1/ε): V7 |
| Loop (Step 3) | every inequality with its power of p; A(h_3) > p^8h_3 (else wT ≤ 4p^{11}); entry for Σ | right |
| Exponents x > 1 | nowhere used: x ∈ [0,1]. The trivial growth B(g) ≥ g/T is not enough for (12.4): TB(g_2)/g_2 ≥ ¼Tp^{−3}w, so g_2 is never a trivial growth scale | right; T's question is settled |
| Floor D_0 | C log t ≤ CR ≤ ½D_0 needs T ≥ CR⁵/(εw), true for T ≥ p^{40} | right |
| Step 4, thickening, windows | ≤ p^{10} components, U7 twice, fattening ≤ CTp^{−20} and ≤ Cp^{−20} | right after V5 |
| Range of scales in the rounds | R_{j−1} = C log(R_j/(ε_jw_j)) | only with the range of Σ measured relative to T: **V3** |
| (MS) in the later rounds | R_{J−1} ≈ Cc·log T, R_{J−2} ≈ C log log T, …: p_j < log T at the latest from the third round on | right as a hypothesis; the known lemmas have log t ≥ log T: **V4** |
| Costs over the rounds | Σ_j(2w_j+C_0w_j+Cε_j)T ≤ CεT; U7: Π(1+ε_j)², Σ_jC log(2/ε_j) ≤ CJ²; J ≤ log*R+C(ε) | right; the area may FALL: V8 |
| Bounded complexity, (FC) | used once, at the end, for ≤ (K(ε)/ε²)^C intervals; Theorem 5(ii) has a constant c(M,N,ε), so here c(ε) | right |

**The point that decides the validity (own derivation).** Put q = A(h)h^{−1/2} for S, r = TB(g)g^{−1/2} for Σ. (12.4) says: r-value at g = p/σ_1 is ≥ T·p^{−2}q(h_1)σ_1^{−1/2}·(σ_1/p)^{1/2} = Tp^{−5/2}q(h_1): the unknown σ_1 cancels. (12.5) says in the same way q(p/τ_2) ≥ p^{−5/2}r(g_2): τ_2 cancels. Going from p/σ_1 down to the last growth scale g_2 changes B by a factor ≤ 4 and only increases g^{−1/2}; the same for h_3. So q(h_3) ≥ (1/16)p^{−5}T·q(h_1), whatever the positions of the scales are. A growth scale exists below p/σ_1 (below p/τ_2) because B(p/σ_1) ≥ p² > 2 (A(p/τ_2) ≥ T^{1/2}p^{−5} > 2), and this uses only σ_1 ≤ A(h_1), τ_2 ≤ TB(g_2) and ω = ½ < 1. This is why no position, no order and no range of exponents enters. ∎

## 4. Issues of Section 12, with the exact text of the fixes

**V3 (to be fixed; without it the log* rounds do not run). Range of Σ.** "All lengths, gaps and hulls lie between e^{−R} and e^{R}" gives R ≥ log T in EVERY round, because hull(Σ) ≥ |Σ|. Then R_1 = C log p is impossible, and the rounds stop at R ≈ log T. *Write:* "The lengths and gaps of the components of S and the hull of S lie between e^{−R} and e^{R}, those of Σ between Te^{−R} and Te^{R}." Steps 1–3 do not change (≤ CR dyadic scales for each set, TB(g) ≥ Te^{−R}, at most e^{R} components). In Theorem U18 the two normalizations differ only by R → R+log T.

**V4 (to be fixed; an addition). The logarithm in the later rounds.** At the latest from the third round on p_j = (R_j/(ε_jw_j))^C is smaller than log T (R_{J−1} ≈ Cc·log T, R_{J−2} ≈ C log log T); so (MS) then allows NO factor log T in front of |S∩K|, and a factor T^{small} only in the first round. *Add after (MS):* "A removal lemma with fattening a = C log t/h, log t ≤ C(log T+R), has the form (12.2) in every round. If 6R ≥ log T, then log t ≤ CR ≤ p. If 6R < log T, then for h ≥ (ε/R)e^{−R} and T ≥ C(ε) a ≤ C(log T+R)(R/ε)e^{R} ≤ ½Te^{−R}; all components of Σ are longer than Te^{−R}, so |Σ_a| ≤ 2|Σ|. The same with S and Σ exchanged."

**V5 (to be fixed). Step 4, order of filling and fattening.** The gaps are filled BEFORE U7; the fattening can then make a gap arbitrarily short, and W, U can cut a component. *Replace "Fill the gaps … in the place of R" by:* "Now S, Σ have at most p^{10} components, of lengths ≥ wp^{−8}, ≥ wTp^{−8}. Apply U7 to S with ℓ = p^{20}, then to Σ with r = Tp^{20}; take all components that meet the windows W, U instead of S∩W, Σ∩U (this enlarges the sets; the components have length ≤ 2|S|, ≤ 2|Σ|). The fattenings ≤ CTp^{−20}, ≤ Cp^{−20} add at most CTp^{−10}, Cp^{−10}. Then fill all gaps shorter than p^{−30}, Tp^{−30}. If now |S| < w or |Σ| < wT, (N) finishes. So the lengths are ≥ wp^{−8}, the gaps ≥ p^{−30}, the hull ≤ p^{C}; for Σ the same times T; R_1 = C log p."

**V6 (to be fixed; one clause). (P).** "relative measure" = measure divided by the measure of the set at the BEGINNING of the round. (With the current measure one gets the factor 1+log(1/w) in the cost.)

**V7 (cosmetic). Range of h.** *Add:* "R ≥ C log(1/(εw)), θ = ε/R ≤ 1/8, dyadic h ∈ [θe^{−R},e^{R}]. Below, |S+[0,θe^{−R}]| ≤ (1+θ)|S|; for h ≥ hull(S) h is a growth scale with A(h) ≤ 2h."

**V8 (to be fixed; one sentence). The area can fall from round to round** (|S*||Σ*| ≥ w_j²T_j only). *Add:* "J ≤ log*R+C(ε), and Π_{j≤J}w_j² = ε^{2J+2}2^{−J(J+1)} ≥ T^{−1/2} for T ≥ C(ε). So T_j ≥ T^{1/2} and p_j ≤ (CT^{c}4^{J}/ε²)^C ≤ T_j^{1/40} in every round, if c is small."

**V9 (to be fixed; claims). U18 is an implication.** (MS) is open, and pairs with R > T^{c} are not covered. *Replace the last sentence of the header by:* "Section 12, Theorem U18: (FC) and one removal lemma (MS), which is open, imply the exponent π+ε for all pairs with range of scales ≤ exp(T^{c})."

**V10 (common log, 17:46 (1)). T's passes do not replace Step 1 if (MS) is used as stated.** The exceptional clusters are not specified and depend on the current pair: a cluster may be exceptional when its scale is treated and good, with a small price, for the final pair; then (12.4) does not follow. *Condition under which the passes work:* the exceptional clusters are determined by the geometry of S alone, and no cluster becomes good later. Otherwise keep the rules (P), (F).

**4.1. The exact class of measurable sets (addition, proved).** *(MS) and (FC) imply: for ε > 0 there are c, C > 0 with C(S,Σ) ≤ Ce^{(π+ε)T}, T = |S||Σ|, for ALL measurable S, Σ with |S+[0,|S|e^{−T^c}]| ≤ (1+cε)|S| and |Σ+[0,|Σ|e^{−T^c}]| ≤ (1+cε)|Σ|. No condition on hulls, large gaps or numbers of components.*
*Proof.* |S| = 1, |Σ| = T, h_0 = ½e^{−T^c}, g_0 = Th_0. By U7 for S with ℓ = (C_0T+C)/g_0 and then for Σ with r = (C_0T+C)/h_0: E(S,Σ) ≤ (1+cε)²E(S′,Σ′)+C(ε), S′ = union of the components of S_{h_0} that meet an interval of length C(ε)ℓ, Σ′ = the same for Σ_{g_0} and C(ε)r. Fill the gaps shorter than h_0, g_0: the new sets lie in S_{2h_0}, Σ_{2g_0}. All lengths, gaps, hulls are now in the range R = 2T^{c} (V3). Apply U18. ∎
*So what is missing for (U) besides (MS) is only: sets that still grow below the relative scale e^{−T^c}.*

## 5. Closing paragraphs

**What is proved, what is open.** Unconditional: Lemma R′, U15, Lemma U17, Lemma F of this report. With (FC): U16. With (FC) and (MS): exponent π+ε for all pairs with range of scales ≤ exp(T^c), more precisely for the class of 4.1. So the question of the sheet (one constant for all measurable pairs) is NOT answered. Open: (1) (FC); (2) (MS), or, by Section 1, the weaker statement: *at a growth scale h of a final pair a part ≥ 1/p of the h-clusters K with length ≤ (R/ε)h and g_K ≤ R/ε satisfies content(K) ≤ p|S∩K||Σ_{p/h}|+D_0/2* (for S and for Σ); (3) sets that still grow below the relative scale e^{−T^c}.

**What constructors should note.** T8/T9 as they stand (loss (b_0/h)^{1/2} in front of |Σ_a|, a = C log t/h) do not give (MS), and for clusters of length up to A(h) this form is not enough for the loop ("Not enough" in 1.3). The version with two gluing lengths is needed, or C's formula with Lemma F.

**Novelty and credit.** No new search. Rule of payment: line C (common log, 17:01). Lemma F is the usual symmetry argument for Green functions; I know no reference for this form.

**Not checked.** Sections 1–9, 11 (audited before), Theorem T8/T9, Proposition 13(b) of A and Theorem 5(ii) of round 3 (audited in E2), (N), (FC), (MS).
