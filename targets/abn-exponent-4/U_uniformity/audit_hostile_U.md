Curated by Paata Ivanisvili

# N131, uniformity.md (line B): hostile audit

Target: `n131_U_audit_version/uniformity.md`, md5 c926a6576ec0b3c802dc2427d4abeefb; `constructor_B.md` there (md5 96a7c302…), Parts V and VI only. Started: Wednesday 30 December 2026, 15:25 PT. No blind report and no other audit of this text was opened.

STATUS: FINAL, 15:42 PT, 30 December 2026. **All audited statements are VALID** (U4 and U13 conditional on (FC), as the text says). No gap; small additions R1 to R13 with complete texts.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **(1) Lemma R** | VALID (constants depend on the numbers only through log(m+1), N, log t) |
| **(2) Proposition U11** | VALID |
| **(3) Theorems U7, U10**, example of sharpness | VALID (U10: one line for ε = 1, R5) |
| **(4) Theorem U12**, corollaries (a), (b) | VALID |
| **(5) U9, U1, U2** | VALID, unconditional |
| **(5) U13** with the example | VALID, conditional on (FC) |
| **(6) Theorem U4**, Lemma D | VALID, conditional on (FC); the order of the constants in 5.0 is consistent |

## 2. Lemma R (item 1)

Notation: S = ∪L_i ∪ ∪J_i, m = p+q, r = A_1 log(m+1)/h, t = 2+m+N+(b+h)W+b/h. I recomputed every constant.

| Step | What I checked | Result |
|---|---|---|
| a priori | (N): E ≤ log 130+66·mb·W ≤ At², since m ≤ t, bW ≤ t | correct |
| (a), Step B of Part VI | gaps > g_0 = A_2(E+1)²/r on both sides of a group: μ = 1 on its hull, μ′ on two intervals of length g_0, ∫\|μ^{(n)}\| ≤ 2g_0(An²/g_0)^n, so \|k(s)\| ≤ Ag_0e^{−a(g_0\|s\|)^{1/2}} for \|s\| ≥ r. Far part on (ξ−2r,ξ+2r): ≤ A(g_0r)^{3/4}e^{E/2−a(g_0r)^{1/2}} ≤ 1, because g_0r = A_2(E+1)². Near part ≤ 1, since (ξ−3r,ξ+3r) does not meet Σ^♯ | correct; **no constant depends on m, q or N** |
| hull | H = half-length of the hull of the group ≤ m(b+g_0); Hr ≤ m(A_1(b/h)log(m+1)+A_2(E+1)²) ≤ At^A | correct |
| (b), Step C | types: Λ Φ ≤ πb; e_{c_j}G_j has spectrum in (−∞,−h/2], e_{c_j}H_j in [h/2,∞): the two inequalities for γ, χ; Γ ≤ Φ+log m from Σ_j‖G_j‖² ≤ m²e^{2Φ} | correct; the number m enters only as log m |
| Step D, identity | ⟨w′,w⟩ = ⟨u′,u⟩−⟨u′,g⟩+⟨g′,w⟩; own estimate \|∂_yγ−∂_yχ\| ≤ (12+8)√m‖u′‖/‖u‖²+2‖g′‖/‖u‖ for ‖u‖ ≥ 4√m | correct |
| Step D, derivatives | ‖g′‖ ≤ A√m(E+1+Hr)/r (interior estimate, window 2r); ‖u′‖ ≤ An²‖u‖/r, n ≤ A(E+1+Hr+log(m+1)): Taylor on \|ζ\| ≤ 2r, Cauchy on \|ζ\| = 4r, factor (4Hr)^{1/2}e^{E/2+16πHr}; Markov in L²: ‖p′‖ ≤ (n²/2r)‖p‖ (own: Σ_{k<n}k(k+1)(2k+1)/2 = n²(n²−1)/4) | correct |
| choice of K | sum ≤ A√m·n²/(rK) ≤ (A/A_3)·(1/r)/(1+1/(rh)) ≤ (A/A_3)h ≤ (π/2)h | correct, A_3 absolute; log K ≤ A log t |
| **case ‖u(ξ)‖ < K** | Φ ≤ ½log(4K²+8) ≤ log K+1, Γ ≤ log K+1; then V_0 ≤ max(log K+1, log K+1−log m+κ) = log K+3 < λ = log K+log m+4, so V = 0 | correct |
| gluing | κA_4/r = (log m+2)A_4h/(A_1log(m+1)) ≤ πh/4 for all m ≥ 1, since (log m+2)/log(m+1) ≤ 2.9; so ΛV ≤ −¾πh+¼πh on B′; ∫ΛV = 0 gives \|B′\| ≤ 2b\|Σ_4\|/h | correct |
| (8.2) | v ≤ Φ ≤ λ+1 off Ω, Λv ≤ πb′ (only the J_i), u_Ω ≤ ½\|Ω\| | correct; b′ and not b in front: this is the point of the lemma |
| **(c) L² norm on ℝ** | μ′ lives on ≤ 2m intervals of length ≤ h/3; near part ≤ 1 off the ϱ-neighbourhood, far part ≤ e^{E/2}‖k1_{\|s\|≥ϱ}‖_1 ≤ 1 (Young) for hϱ = A_5(E+1+log(m+1))²; covering number (W+2Nϱ)/(2r)+2N ≤ At^A; on each interval ‖F_J(ξ)‖ ≤ m·max e^v (own, Cauchy–Schwarz over groups and pieces) | correct |
| (8.1) | 2λ ≤ A log t, \|Σ_4\| ≤ W+8A_1N log(m+1)/h | correct |

**Answer to the question of the task:** yes, the constants depend on the numbers of intervals only through log(m+1), N and log t. The case m = 1 is allowed (log 2 > 0).

*Small additions (texts):*
- **R1.** "Drop the F_k that vanish identically (the gaps become only longer); then no G_j, H_j vanishes. H is the half-length of the hull of the group; in Step D |∪S_k| ≤ 2H is used."
- **R2.** "On an interval (ξ−r,ξ+r) we have ‖F_J(ξ)‖ ≤ m max e^{v}, the maximum over the at most m groups; the factor m² is contained in At^A."

## 3. Proposition U11 (item 2)

| Step | What I checked | Result |
|---|---|---|
| multipliers | k = ⌈T_*⌉+2, kβ ≤ (T_*+3)/4 ≤ T_* because T_* ≥ 1: spec φ_w ⊂ [−1/(2h),1/(2h)], ψ_u = transform of a B-spline supported in [−b″/2,b″/2]; on w: sinc ≥ e^{−π²y²/5}, \|y\| ≤ β/2, so φ_w² ≥ e^{−kπ²β²/10}; outside R_0w: (2e)^{−2k}, 2k ≥ 2T_*+4 | correct |
| splitting | S∩R_0w ⊂ S∩Rw ⊂ ∪L∪∪J; j, l, g; f_u = ψ̌_u∗(j+l) is supported in neighbourhoods of radius b″/2 ≤ h/4: distances ≥ h/2, lengths ≤ 2b, 2b′; disjoint, so the part near the J_i is ψ̌_u∗j | correct |
| m | intervals with distances ≥ h that meet an interval of length R_0hT_*: ≤ R_0T_*+2 | correct |
| Σ_u^♯ | contains Σ^+∩R_0u: needs 1/(2h) ≤ R_0T_*/(2b″) (true, b″ ≤ h/2) and a ≥ 1/(2h) (true for C ≥ ½/log 3); components have length ≥ 2a; \|Σ_u^♯\| ≤ 2M (two one-sided translates) | correct |
| Lemma R for f_u | with 2b, 2b′, h/2, W ≤ 2M, N ≤ M/a: D_R = 2πb′(1+8b/h)(2M+2A_0(M/a)log(m+1)/h)+A_0log t_u. Since a = C log(2+T_*)/h and m+1 ≤ R_0T_*+3, (M/a)log(m+1)/h ≤ M for C = C(ε) large | correct: the logarithm of m is absorbed by the enlargement a |
| log t_u | M ≤ RT_*/b″+a; N ≤ CT_*h/b″+1; (b+h)M ≤ C(1+T_*)²(b+h)/b″; b/h ≤ (b+h)/b″ | log t_u ≤ C log(2+T_*+(b+h)/b″): correct |
| sum over u | Σψ_u² ≥ e^{−kε/10}; on R_0u∖Σ_u^♯ we are off Σ^+; outside R_0u the factor e^{−2T_*} | correct |
| off Σ^+ | G^ = F^∗φ_w^ = (F^1_{ℝ∖Σ})∗φ_w^ there | correct |
| sum over w | Σ_w‖φ_w(F^1_{ℝ∖Σ})^∨‖² ≤ Cδ, Σ_w‖g_w‖² ≤ C(δ+e^{−2T_*}), Σ_w‖G_w‖² ≤ C; e^{−2T_*} ≤ δ | correct |
| end | loss e^{kε/5} ≤ e^{εT_*+C}; the part of ∪J_i outside S adds ≤ δ | (8.3) correct |

*Small additions (texts):*
- **R3.** "If Σ∩U is empty, then Σ_u^♯ is empty and ‖ψ_uj^‖² ≤ ∫|f_u^|² is trivial (Lemma R needs N ≥ 1). (Σ∩U)+[−a,a] is a union of intervals of length ≥ 2a in a bounded set, so it has finitely many components, also for an arbitrary measurable Σ."
- **R4.** The displayed estimates of D_R and log t_u above should be added after "Lemma R gives …": they show where a = C log(2+T_*)/h is needed.

## 4. Theorems U7, U10 and the example (item 3)

| Step | What I checked | Result |
|---|---|---|
| U7, multipliers | k = ⌈E⌉+2, kβ ≤ (E+3)/4 ≤ E+1 for every E ≥ 0; spectrum of Fφ_w in Σ+[−kβ/(2ℓ),kβ/(2ℓ)], a translate of a part of Σ+[0,(E+1)/ℓ]; tails (2e)^{−2k} ≤ e^{−2E−4} | correct |
| U7, inequality | definition of δ for the pair (S∩Rw,Σ^+): ‖Fφ_w‖² ≤ D(∫_{ℝ∖S}\|F\|²φ_w²+∫_{ℝ∖Rw}\|F\|²φ_w²); sum over ALL w: e^{−kε/10} ≤ CD(e^{−E}+e^{−2E}) ≤ 2CDe^{−E} | E(1−ε/10) ≤ log D+C, and 1/(1−ε/10) ≤ 1+ε: correct |
| U7, degenerate cases | \|Σ^+\| = ∞ possible: then D = ∞, trivial; S∩Rw a null set: E = 0; the maximum is a supremum; Σ+[0,c] is measurable (union of intervals of length c) | correct |
| U7, exchange | δ(S,Σ) = δ(Σ,−S) | correct; no use of (N) |
| U10 | W of length τb/2 meets one interval; (O) for an interval of length b against Σ^+; \|Σ^+\| ≤ \|Σ\|+2RN(E+1)/(τb); absorption of E | correct for ε < 1; for ε = 1 the factor 1−ε is 0, see R5 |
| U10, scope | S may have infinitely many pieces, \|S\| < ∞; the piece lengths may be anything ≤ b | correct |
| Corollary U8 (not in the list; read) | as U7 with k = ⌈C_0T⌉+2; Proposition 13(b) for (S∩W,Σ^+) needs only that Σ^+ lies in K intervals of length ≤ K\|Σ^+\| | correct, conditional on (FC) |

**The example (own proof with explicit constants).** Let θ = πρ/2 and p(x) = e((N−1)(x−ρ/2)/2)·T_{N−1}(cos(π(x−ρ/2))/cos θ), T_n the Chebyshev polynomial; p has the frequencies 0,…,N−1. Outside of the arc [0,ρ] |cos(π(x−ρ/2))| ≤ cos θ, so |p| ≤ 1; at x = ρ/2 |p| = cosh((N−1)arcosh(1/cos θ)) ≥ ½e^{(N−1)θ}, because arcosh(1/cos θ) = artanh(sin θ) ≥ θ. As |p(x)|² ≤ N∫_𝕋|p|², we get ∫_{𝕋∖[0,ρ]}|p|² ≤ 4N e^{−πρ(N−1)}∫_𝕋|p|².
*Transfer to ℝ:* let ψ ∈ L², ‖ψ‖ = 1, ψ^ smooth with compact support, ∫_{|y|>1/2}|ψ|² ≤ η, and φ(x) = q^{−1/2}e(x/4)ψ((x−q/2)/q). For large q φ ∈ PW_{[0,1/2]}, F = pφ ∈ PW_Σ, ‖F‖² = ∫_𝕋|p|² (disjoint shifts), and ∫_{ℝ∖S}|F|² ≤ ∫_{𝕋∖[0,ρ]}|p|²+o(1)+η‖p‖_∞² (q → ∞). So
 **liminf_{q→∞}E(S,Σ) ≥ πρ(N−1)−log(4N)**, while πb|Σ| = πρN/2.
For 1 ≤ τ ≤ cN/log N we have ρ = 1/(1+τ) ≥ 1/(2τ), ρN ≥ (log N)/(2c), and πρ(N−1)−log(4N) > (π+ε)ρN/2+C(ε) for ε ≤ 1, small c and N ≥ N(ε). So the conclusion of U10 fails there: the example is correct, and "sharp up to a logarithm" is justified.
*Numerically* (`combs.py`, exact values): ρ = .5, N = 7: E = 1.71, 4.47, 9.18, 9.355 for q = 2, 4, 8, 14, limit 9.355; πb|Σ| = 5.50, πρ(N−1) = 9.42. ρ = .3, N = 12: E = 8.931 for q = 14, limit 8.931, πb|Σ| = 5.65. (πρ(N−1)−E)/log(2+N) = .52, .66, .63 for ρ = .1, N = 10, 30, 90.

*Small additions (texts):*
- **R5 (U10).** "Use the argument with ε′ = ε/12 in the place of ε: (1+ε′)(π+ε′)/(1−ε′) ≤ π+ε."
- **R6 (example).** The proof above may replace "φ extremal for [0,q]"; it gives the constant log(4N).

## 5. Theorem U12 and its corollaries (item 4)

| Step | What I checked | Result |
|---|---|---|
| (8.4) | U11 with T_* = E+1, h = τb, b′ = b, no L_i, all w, ε = ¼; F extremal (it exists: P_SP_Σ is Hilbert–Schmidt), F^ = 0 off Σ, so the δ of U11 is δ(S,Σ) = e^{−E} ≥ e^{−T_*}. b″ = τb/2, (b+h)/b″ = 2(1+τ)/τ; b·a = C(τ)log(2+E). 1−δ ≤ Ce^{(E+1)/4+D}δ gives E ≤ C+E/4+D (for δ ≥ ½ trivial) | correct; only the constants of U11 enter, not the number of pieces |
| (a) | \|(Σ∩U)+[0,a]\| ≤ \|Σ\|+Na; so E ≤ C(τ)[b\|Σ\|+(N+1)log(2+E)], and E ≤ x+y log(2+E) implies E ≤ C(x+y log(2+x+y)) | correct |
| (a), second form | b = \|S\|/Q, b\|Σ\| = T/Q; log(2+N+T/Q) ≤ C log(2+T) needs N ≤ CT; for N > T the bound follows from (N) | correct with R7 |
| (b), continuity in x | E_x = E(S∩(−∞,x),Σ) is finite, nondecreasing, continuous: \|‖P_{S_x}P_Σ‖−‖P_{S_y}P_Σ‖\| ≤ (\|S∩(x,y)\|\|Σ\|)^{1/2}, and ‖P_{S_x}P_Σ‖ < 1; E_x → 0 for x → −∞, E_x → E for x → ∞. So E > X gives an x with E_x = X−1 ≥ 1 | correct |
| (b), contradiction | S_x lies in the same intervals; U11 with T_* = X: M ≤ θ(τ)C(τ)X/b; 1−δ ≥ ½; X−1 ≤ C+X/4+C(τ)θX+C(τ)log X. Order: C(τ) (from U11, ε = ¼), then θ(τ) with C(τ)θ ≤ ¼, then X_0(τ) | correct |
| (b), hypothesis | needed for the windows of length 2RX/(τb) and the enlargement C log(2+X)/(τb): both have the form in the statement after enlarging C(τ) (the hypothesis for a longer enlargement is stronger) | correct |
| Cantor remark | S at the scale b: pieces b, distances ≥ τb; Σ between the scales (log X)/b and X/b: relative measure ≤ C((log X)/X)^{1−dim} | correct if both sets have their Cantor structure at these scales; this should be said (R8) |

*Own numbers* (`combs.py`, `cantor.py`, exact values): Cantor sets with ratio 3: E = 9.768, 11.720, 12.630 for T = 4, 16, 64; ratio 4: 3.966, 4.369, 4.396 for T = 2, 8, 32; ratio 3, T = 32: 5.358. They agree with the text. S = Q pieces of length 1 with gaps 1, Σ = N pieces: E/(b|Σ|+N log(2+N+b|Σ|)) ≤ .47 in 8 cases, and no growth with Q.

*Small additions (texts):*
- **R7 (Corollary (a)).** "If N > T, then E ≤ C_0T+C ≤ C N log(2+T) by (N); so we may assume N ≤ T in the second form."
- **R8 (after Corollary (b)).** "This applies to Cantor type sets if for one number X the set S has a gap structure at the scale b and Σ is of Cantor type between the scales (log X)/b and X/b."

## 6. U9, U13, U1, U2 (item 5)

**U9 (coarse–fine area): VALID.** (7.1) with ε = 1 and exchanged roles for the pair (S_x,Σ), then (N): E_x ≤ 2C_0|S_x+[0,(E_x+1)/r]|·max_U|Σ∩U|+C′, C′ absolute. If E_x ≤ s−1, the first set is contained in S+[0,s/r], so E_x ≤ 2C_0G+C′. So E_x avoids (2C_0G+C′,s−1], an interval of length ≥ 1 if C ≥ C′+2. E_x is continuous and nondecreasing in x and tends to 0 at −∞, so it stays below. Correct; T does not occur. (|S+[0,s/r]| = ∞ is allowed: then G = ∞ or Σ is a null set.)

**U13: VALID, conditional on (FC)** (through Proposition 13(b) of A, checked in audit E2).

| Step | What I checked | Result |
|---|---|---|
| L_i | filling gaps < h between the I_i: no J_i lies in such a gap (distance ≥ h from both sides); length ≤ K·K+(K−1)h ≤ 2K² | correct |
| U11 | T_* = C_0T+C ≥ E; b″ = b′ since b′ ≤ h/2; windows of length RT_*/b′ and a = C log(2+T_*)/h: this is (H) | correct |
| D | b′(1+2K²/h)·2M ≤ 2C²θT(h+2K²) ≤ C_KθT; log((b+h)/b′) ≤ log(3K²)+θT from b′ ≥ e^{−θT} | correct |
| order | ε → ε′ = ε/(4C_0) in U11 → R, C(ε′) (they occur in (H)) → θ(ε,K) → C | correct, but it should be written (R9) |
| comparison | f = F1_{S_1}: f^ = −((F−f)^) off Σ, so ∫_{ℝ∖Σ}\|f^\|² ≤ ∫_{ℝ∖S_1}\|F\|² ≤ (1+e^{D′})δ; ‖f‖² ≥ ½ or E ≤ D′+log 4 | correct |
| E(S_1,Σ) | \|S_1\| ≥ ε/C_0: S_1 in K intervals of length ≤ (KC_0/ε)\|S_1\|, Prop. 13(b) with exchanged roles; otherwise (N): ≤ εT+C | correct |
| example | h = 1/K, b′ = c: K²T = (K²c/C)\|U\|, K\|U\|c, and K\|U\|a/T = CK²(log(2+T)/T)\|U\| are each ≤ θ\|U\|/(4K) for c ≤ c(ε,K), T ≥ C(ε,K) | correct |

Nothing is used about |S″| except |S″| ≤ |S| = 1. So "case (b)" at one scale is settled under (FC), as the text says.

**U1 (localization): VALID.** kβ ≤ (C_0T+3)/(4C_0+12) ≤ T/4 for T ≥ 1; φ_w² ≥ e^{−kπ²β²/10} ≥ e^{−εT/2} on w; outside Rw φ_w² ≤ (2e)^{−2k}(Rℓ/(2|x−c_w|))^{2k}; (N) for S∩Rw against Σ+[0,T/ℓ]; poor windows: factor e^{εT/2} twice; δ ≥ c_0e^{−C_0T} absorbs e^{−2C_0T}; number of the other windows ≤ 2C_0(R+1)|Σ+[0,T/ℓ]|/(ε|Σ|), because each point lies in at most R+1 of the intervals Rw. If |Σ+[0,T/ℓ]| = ∞, take S′ = S. Consequences (a), (b): correct ((a) with ℓ = |S|, Σ+[0,|Σ|] ≤ 2N|Σ|).

**U2 (quantitative reduction): VALID.** Taylor remainder on w in L²: ≤ (Mℓ^M/M!)(πB|Σ|)^M‖G_j‖_{L²(w)}-type bound, so the sum of the squares is ≤ NM²(πeB|Σ|ℓ/M)^{2M} = NM²(e^{−X}/M)^{2M} ≤ NM²e^{−4C_0T} ≤ e^{−2C_0T} for T ≥ C; number of coefficients NM ≤ εT/(8Λ)+N; (TN) on w∖S, |w∖S| ≥ θℓ: factor (2/θ)e^{2ΛNM}, 2ΛNM ≤ εT/4+2ΛN ≤ εT/2 for N ≤ εT/(8Λ); |S*| ≤ |S|/(1−ε/4); number of windows ≤ 2πeBTe^X, X = 16C_0ΛN/ε. Correct. *Consequence:* the second replacement needs that S* lies in the intervals of S, enlarged by 2ℓ: true, since every window of S* meets S.

*Small addition (text):*
- **R9 (U13).** "Order of the constants: ε, then ε′ = ε/(4C_0) and the constants R, C of U11 for ε′ (they are the constants in (H)), then θ = θ(ε,K), then the final C."

## 7. Theorem U4 with Lemma D (item 6): VALID, conditional on (FC)

*Quoted tools.* (NT): Proposition "largeF" of the paper abn-constant, ∫_F|p|² ≥ 2^{−9n(1−|F|)}∫|p|² for |F| ≥ 1/3: quoted correctly. (Z): Tijdeman's bound 3(N′−1)+4rΩ: correct form. Theorem 5(ii) of round 3: checked in audit E2.

**7.1. Order of the constants (5.0).** I went through every "small" and "large":
ε → ε_1, κ, θ_1 → Λ_1, μ → c_1 → Q, Q_2 → η_5 → q_1 → η_3 → η_2 → σ → C_5 → μ′ → c_3 → B_* → **α** → **θ** → **n_0**.
- *α must be small against:* κ²θ_1c_1 (V4); η_5/(q_1c_1), η_2/(q_1c_1) (5.4, since ℓ ≤ c_1α); θ_1c_3/(Q²μ′q_1) and η_5c_3/(Qμ′q_1) (Lemma D: Q²M′ ≪ θ_1b_3/q and 2N_0h ≤ b_4, where b_3 ≈ c_3T/α); θ_1/(B_*C_6Q) (5.7). None of these numbers depends on α. In particular B_* counts blocks of length c_3n, so it does not depend on α.
- *θ must be small against:* ε_1α/(Λ_1C_κ) (5.2), ε_1α/C (5.3: 4^be^{C_3b} ≤ Ce^{ε_1T/4}, b ≤ C_κ(θT/α+1)), θ_1α/(QC_κ), c_1α (2b/n ≤ ℓ).
- *n_0* after α, θ; for n < n_0 T < αn_0 is bounded and (N) suffices.
There is no circle. The only delicate point is that C_5 depends on σ, hence on q_1 and κ, but not on α; so μ′ and c_3 may be chosen before α. This is true: ℓ = c_1α enters (V5) and (5.4) only through "α small".

**7.2. Steps.**

| Step | What I checked | Result |
|---|---|---|
| 5.1, (V1) to (V3) | Ĝ_v(m) = v^{−1/2}f^(m/v); means (own computation) ≤ (1+κ)²n·log(1+κ)/κ+C_κlog n ≤ (1+κ)²n+C_κ, 3ρ²/κ, C_κθn+1; probabilities > κ/2, and failures ≤ κ/16 each | correct |
| (5.1) | density of u = \|y\|/v is ≤ 4/(κ\|y\|); at most κ\|y\|+2 integers k ≥ 1 | correct |
| (V4) | Σρ_k > 1−θ_1, all ρ_k < 1−2θ_1 gives Σ_{k≠k′}ρ_kρ_{k′} ≥ (1−θ_1)θ_1; expected number of bad windows ≤ 80α²/(κθ_1ℓ), ℓ ≥ c_1α/2 | correct |
| (V5) | #𝒥 ≤ 16α/ℓ ≤ Q_2; \|qy/v\| ≥ η_3/2 > η_2, so the case "near 0" does not occur; sum = κ/16 exactly | correct; 𝒥 depends on S only, not on v |
| 5.2 | K blocks of length ≤ 2Kn, 2πeKnℓ/M ≤ 2πeKc_1/μ = e^{−(A+1)/(2μ)}; (TN) with order KM+#Λ′; 2Λ_1Kμ = ε_1/4 | (5.2) correct |
| 5.3 | (m−m_j)h_j uniform on an interval of length > 1, mean of log\|1−e(x)\| over it ≥ −C; Markov for 2b log 2−log\|𝔮\|²; 𝒬P = 2^b unimodular terms; lower bound of ‖P_1‖ by (NT) for P′ | (5.3) correct |
| 5.4 | J(a) exists: otherwise \|S∩v(w+k)\| < (4v+2)ℓ/16 ≤ (3/8)vℓ < (1−2θ_1)vℓ; Dirichlet for ≤ Q_2 numbers; \|β_a−β_{a′}\| ≤ 4η_5 < ½, so the norm equals the difference | (5.4) correct |
| Lemma D (i) | class with ≥ θ_1b_3/q points of Z; 𝔭 real-analytic of order ≤ N_0; \|𝔭\|²−λ² has order ≤ 2Q²M′ and frequencies ≤ 8πη_5; measure ≥ (number of integers)−(number of components); .5−.08−.25 = .17 > 0 leaves room for 6Q²M′+2 | correct (add the case \|𝔭\| ≡ λ, R10) |
| (ii) | T_h acts on e(−kβ_a)·{deg < M′} as z_a(1+nilpotent), so L_j(T_h) is the projection onto the class j; \|z_a−z_{a′}\| = 2\|sin π(β_a−β_{a′})h\| ≥ 4\|β_a−β_{a′}\|h ≥ σ; on Γ_j \|W\| ≥ (σ/3)^{N_0}; own coefficient bound (Qσ/3)N_0(8/σ)^{N_0} ≤ QN_0(12/σ)^{N_0} | correct |
| (iii) | k′ = (m−m_r)/q ∈ [−1,b_4+1]; e(−(m−m_r)t_a) = e(−(m−m_r)j_a/q)e(−k′β_a) for integers m; factor N_0² and q, Q, 1/θ_1 absorbed by e^{2N_0} and C | correct; C_5 depends on θ_1, σ only |
| 5.6 | Taylor in m on a block, squares summed over integers: own bound in R11; ℓb_3 ≤ c_1c_3T, so the error is QM′²e^{−(A+4)T} ≤ Cδ; 2N_0log C_5 ≤ ε_1T/4+C | (5.6) correct |
| 5.7 | gap of length ≥ 1/(2Q); b_φ ≤ C_6QT ≥ 1, so blocks of integers become intervals; \|Σ^♯\| ≤ (1+2θ_1)#Λ+2θ_1n; ‖F‖² ≥ 1/20; 𝕋∖E^♭ is covered at most twice by [−d/4,1+d/4]∖E^♭ | correct |
| end | 3ε_1+(π+ε_1)(1+ε/20) ≤ π+.37ε for ε_1 = ε/20 | correct |

**7.3. Why randomness of v is needed (own remark).** If two arcs had the same β_a but different j_a, p could vanish on a whole residue class mod q; (V5) excludes this for all q ≤ q_1 at once, with a separation η_2 that does not depend on α. This is the heart of Lemma D, and it is correct.

*Small additions (texts):*
- **R10 (Lemma D (i)).** "If |𝔭|²−λ² vanishes identically, then |𝔭| = λ on ℝ and the bound is trivial; otherwise (Z) applies."
- **R11 (5.6).** "On a block u with first element s_0 let E = H_a−(Taylor polynomial at s_0 of degree < M′). Then |E(m)| ≤ (b_3^{M′−1/2}/(M′−1)!)‖H_a^{(M′)}‖_{L²(u)} for m ∈ u, hence Σ_{m∈u}|E(m)|² ≤ (M′b_3^{M′}/M′!)²‖H_a^{(M′)}‖²_{L²(u)}, and the sum over all blocks is ≤ M′²(2πeℓb_3/M′)^{2M′}‖g_a‖²."
- **R12 (5.1).** "The mean in (V1) contains the term (C/κ)∫_{Σ∩{|y|≥1/2}}dy/|y| ≤ C_κlog n; it is absorbed because log(1+κ) ≤ κ−κ²/6 for 0 < κ ≤ 1."

- **R13 (notation).** Λ_1 denotes both the number log(2C_1/θ_1) and the set Λ∖Λ′; rename the number.

*Also read:* Proposition U5: correct, conditional on (FC_𝕋). Section 6, (X1), (X2): the implications are correct; nothing is claimed about the hypotheses.

## 8. Issues

**Fatal:** none. **Gap:** none. **To be fixed:** nothing that changes a statement or a constant's dependence. Small additions with complete texts: R1, R2 (Lemma R), R3, R4 (U11), R5, R6 (U10 and the example), R7, R8 (U12), R9 (U13), R10 to R13 (U4). The most useful ones for a reader are R4 (constants in U11), R5 (ε = 1 in U10) and R9 (order of the constants in U13).

**A correction of my own tools.** The exact program used in my audit E2 of near_intervals.md and many_intervals.md computed the smallest eigenvalue with 7 inverse iterations. This understates E = log(1/δ) if the two smallest eigenvalues are close (up to .17 for the Cantor sets here). I replaced it by a block iteration with 6 vectors (`exact.py` in the code folder of this report; agreement with 200 iterations to .001) and repeated all three tests of that audit. The reported numbers do not change: −2.0006 (Theorem 12), .806, .812, .940 (Theorem 15), .380 (Theorem 17).

## 9. What the text settles, what stays open; novelty; not checked

(1) **The statement (U), one constant for all measurable pairs, is not proved here, and the text says so.** Unconditional results: Lemma R, U1, U2, U7, U9, U10, U11, U12 with (a), (b). In particular "an unbounded number of separated pieces" (open on the sheet) is settled against sets with N components if the relative distance is ≥ C(ε)N, and this condition is sharp up to log N. Conditional on (FC): U4 (dust of small measure), U13 (tight part plus isolated pieces in both sets, at one scale). *Not covered:* pairs in which both sets have a non-negligible part outside every family of K long intervals, spread over many scales; exponent exactly π for such pairs. What is missing is stated correctly in Section 6 of the text: (X1) together with (FC), or (X2) alone.
(2) **What it needs.** (FC) is A(S,Σ) ≤ |S||Σ|/2 for all finite unions. U4 and U13 have no value for the exponent before (FC) is proved; the other results do not depend on it.
(3) **Novelty.** Turán's lemma on blocks of integers with separated phases (Lemma D), the removal lemma with b′ in front of W (Lemma R, U11) and the localization inequality U7 without a-priori estimate are new as far as I know; no new literature search was made (last one: 30 December 2026, see `n131_E2_audit_hostile.md`). Kovrijkine's theorem for N intervals is quoted as on the sheet (I did not look at the source).
(4) **Not checked:** Parts I to IV and VII to X of constructor_B.md; Theorem 14 (used only in Section 2 of the text, a refuted form of an idea, and in the discussion of (TB)); the conjecture (TB); the constructor's programs (I recomputed seven of the Cantor values and two of the U13 values, 6.94 for q = N = 3 and 4: they agree; E([0,1],[0,3]) is 6.805, the text says ≈ 6.9).
