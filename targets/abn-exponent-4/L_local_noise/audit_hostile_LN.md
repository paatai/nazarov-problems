Curated by Paata Ivanisvili

# Hostile audit of n131_LN_audit_version/LOCAL_NOISE_E.md (Theorem E1: noise bound independent of the number of clusters)

Started 2026-12-30 14:06 PST. Audited file: md5 ce055ef08ae12e033bd15b3796706f08. Quoted source: n131_BOUND_audit_version/BOUND_FINAL_D.md, md5 ccfd41e94a2de12bdfe7d1784dcee6d8 ([B]; read, taken as valid; only the quotations are checked). No other report on this target was read. Conflict of interest, stated openly: I wrote the blind reconstruction of n131_E1 (Theorem 1 there is a relative of Corollary 2 of [B]).

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| **Theorem E1 (a)** | **VALID WITH FIXES** (I1, I2, I4, I6; all short, none changes the statement) |
| **Theorem E1 (b)** | **VALID WITH FIXES** (the same and I3) |
| Section 1 (reduction to (1.1), (1.2)) | VALID WITH FIXES (I3) |
| Section 2 (localization, limit functions) | VALID WITH FIXES (I1, I2, I6) |
| Section 3 (levels, (3.1)–(3.6)) | VALID WITH FIXES (I4, cosmetic) |
| Lemma E2 | VALID |
| Section 5 ((5.1)–(5.5), cases (a), (b), bound for β_1) | VALID |
| Remarks after Theorem E1 | right up to a factor 2 and one misleading word (I5, I8) |
| Section 6 | not auditable as written (I7); not used in the proof |

No gap in the logic, no counterexample. The number of clusters indeed does not enter.

## First pass (saved early; the points P1–P5 became the issues I1–I5 below)

No fatal error found in a first complete reading. Points noted for a closer look:
 - P1. Section 2.2 (i) claims convergence in L¹(ℝ); 2.1 gives only a uniform bound ≤ ε/π for |x| ≥ R_1, which is not integrable on an infinite range.
 - P2. Section 2.1: R_1 must not depend on ε although ϱ does (ϱ ≤ cε in [B], 4.1); to be checked.
 - P3. Section 1: continuity of (b) under Σ → Σ+[−η,η]: g and c have to be changed so that the hypotheses (cg ≤ M, σ_j ≤ c·min{d_j,g}) survive.
 - P4. U_k: "finite union of open intervals" must have disjoint closures (an isolated point of ℝ∖U_k is polar, u_{U_k} would not vanish there).
 - P5. Remark "dust costs E(c−log(1+c)) ≤ ½Ec²": a factor ½ is missing.

## Numerical attacks (code_n131_LN_hostile/; floating point, no part of a proof)

For S an interval A_η(Σ,S) = |S|u_Σ(η) exactly. So E1 implies the sharp necessary conditions (|S| = 1) max_{K_2∪…∪K_P}u_Σ ≤ β and max u_Σ ≤ ½(h−M)+β. u_Σ was computed for up to 200 intervals (collocation; the periodic and the two-interval values are reproduced to 5 digits or better).
 N1 (attack.py). K_1 of length h = 1…200, up to 20 clusters of length M = 1 at distance M/r, all gaps filled recursively with the longest clusters allowed by r (r = 0.3, 1, 3, 10; P ≤ 81): largest quotients 0.805 and 0.963; they saturate when P grows. No violation.
 N2 (climb.py). Hill climbing over 2–9 clusters (56 starts for each of the two quotients, 260 steps): the best quotients tend to 1 from below (0.99954), and only in the trivial limit "all distances → ∞", where β → M/2 is sharp.
 N3 (lem8b.py). Lemma 8 of [B] for 400 random S: equality for one interval (error 4·10^{−7}), strict for 2–4 components.
 N4. The two algebraic identities of 5.4, 5.5: exact to 10^{−15}.
 N5 (nonint.py). S with 1–3 components, three clusters, exponents from the smallest eigenvalue (t = 4, 8): at most 0.59 of the bound.
 N6 (dust.py). (b) with recursive dust σ = c·distance, up to 5 generations (193 intervals): the dust covers up to 87% of the gaps (c = 1), and the maximum of u_Σ grows only by 0.18–0.30 of the allowed ½E(c−log(1+c)); for c → 0 and many generations the quotient tends to about 1/π, as expected from capacities. The order c² is right.

## Table: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| Sect. 1, reduction to (1.1), (1.2) | Lemma 5 is quoted correctly; F = ΣF_i, so (1.1)+(1.2) give the bound for log abs(F) on S; order and disjointness survive for Σ+[−η,η] | right; continuity of (b): issue I3 |
| Lemmas 6, 8 | λ here = λ of [B] divided by π; Lemma 8 is used with the same X_S, Δ = h−M | right |
| 2.1 | (4.8) of [B] with k = 1, r = ½, τ_1 = min σ_i: A_1 = {i ≥ 2}, γ_1 = g_0; nothing in [B] 4.1–4.5 needs small r; K_ϱ∗φ−φ = ∫G·2∂_yP[φ], G ≥ 0, 2∫G = λ(ϱ), so ≤ λ(ϱ)sup abs(∂_yP[φ]); maximum principle at x_1 | right; R_1 independent of ε: issue I2 |
| 2.2 (i) | Riesz decomposition on a disc whose boundary has no limit mass; ζ ↦ log abs(·−ζ) ∈ L¹(−R,R) has compact range, so weak convergence gives norm convergence | right in L¹(−R,R) and a.e.; L¹(ℝ) not proved: issue I1 |
| 2.2 (ii)–(iv), (2.1) ⇒ (1.1), (1.2) | Hartogs with continuous f on compact Q; 2.1 for abs(x) ≥ R_1 | right (pointwise value 0 for abs(x) > R_1: I6) |
| 2.3, (2.2) | i < i′ ⇒ dist ≥ d_{i′}; the minimum γ is attained at a pair or at X_i−e | right; no strict order of lengths is used, so ties are harmless |
| 3.1, 3.2 | existence of U_k, Z_k ⊂ Z_{k−1}, v_i^k subharmonic (0 on ℝ∖U_{k−1}, W_{k−1} harmonic in D_{U_{k−1}}), (3.1), (3.4), (MP) | right; closures of U_k: I4 |
| 3.3, (3.5), (3.6) | α^k = w^k a.e. off S from (iv), (3.2); V = ∫w^kdω+(M−τ)u_S off ℝ by uniqueness; v ≤ V; finite exceptional set is polar | right |
| E2, Steps 1–3 | cut with 1 ≤ l ≤ m−1; H−Φ holomorphic; q_n = 0 on Q for large n by (iii) and (3.3); centre value α^k+η; limits of the half-disc bounds | right |
| E2, Step 4 | own estimate below (D1) | right |
| E2, Step 5 | nearest clusters on both sides; case i_{l+1} = 1: the next element of I∖{1} on the right is farther than K_1 | right |
| 5.1 | D2 below | right |
| 5.2 | (3.2), (3.3) for k+1; ΣΔτ_k·abs(Z_k∖S) = ∫T; I(x) ⊂ A_{k(x)}∪{1} | right |
| 5.3, 5.4, 5.5 | every min/max; identities also numerically (N4) | right |
| 5.6 | v = 0 a.e. off S from (iv) and (3.2) for k = L+1; (MP) with G = S | right |
| Remarks, Sect. 6 | see I5, I7, I8 | wording |

## The five points of MAIN_READY_LOCAL_NOISE.txt

(1) *A.e. convergence, Hartogs:* correct after I1. The representative matters: the levels U_k, (3.2), (3.3) are statements for every x, for the upper semicontinuous β_i = V_i on ℝ, and Hartogs' lemma is used for exactly this representative with the continuous functions W_{k−1}. (2) *Step 4:* correct, D1. (3) *Fatou:* correct, D2. (4) *T(x) ≤ σ_i for all i ∈ I(x), i ≥ 2:* correct: α^k(x) > 0 at the level k = k(x) means that the maximal value β(x) exceeds W_{k−1}(x)+ε_k, while (3.2) bounds β_i(x) by W_{k−1}(x)+ε′_{k−1} for σ_i ≤ τ_{k−1}. (5) *Algebra:* correct.

## The points that decide the validity (own derivation)

**D1 (Lemma E2, Step 4: only the maximal clusters count).** Put f_i := w̄^k+1_{i=1}Δu_S−b_i^k ≥ 0 a.e. (by (3.5)). So in D
 P[b_i^k] = P[w̄^k]+1_{i=1}ΔP[u_S]−P[f_i], ΔP[u_S](z) = (2e(x_0)+o(1))|Im z|.
For i ∈ I drop P[f_i] ≥ 0: the coefficient of |Im z| is −(2d_i^*+τ), resp. 2e(x_0)−(2d_1^*+τ). For i ∉ I f_i(x_0) = 2κ > 0. Let B = {f_i < κ}; |B∩(x_0−Nϱ,x_0+Nϱ)| = o(ϱ) for every fixed N. For z ∈ D the part of B outside this interval has P-mass ≤ (2/π)arctan(1/(N−1)) < 0.16 for N = 5. By Fubini ∫_DP[1_{B∩J_N}]dA ≤ 2ϱ|B∩J_N| = o(ϱ²). So P[1_B] ≤ ½ in D outside a set D′ of area o(ϱ²), and there P[f_i] ≥ ½κ, which is larger than every term O(|Im z|) = O(ϱ): the cluster i is below the reference function. In D′ it exceeds the reference function by at most Cϱ. So its effect on the mean over D_± is ≤ Cϱ·|D′|/ϱ² = o(ϱ). This is all that is needed after division by λ(ϱ). *The non-maximal clusters may be arbitrarily near to the cut ζ; they do not matter, because the density point argument beats every bounded slope.* This is the new point compared with (4.7) of [B], and it is correct. It needs the limit functions (for finite t the gap κ is not bounded below); so the detour through Section 2 is necessary.

**D2 (5.1, and why one γ serves all levels).** G_ϱ := λ(ϱ)^{−1}(K_ϱ∗w̄^k−w̄^k): ∫_ℝG_ϱ = 0 (w̄^k ∈ L¹, ∫K_ϱ = 1); G_ϱ ≥ 0 a.e. off Z_k∪S; G_ϱ ≥ −(M−τ_{k−1}) a.e.; |Z_k∪S| < ∞. Fatou along ϱ_m → 0 on Z_k∪S: ∫_{Z_k∪S}liminf G_{ϱ_m} ≤ 0. With E2 on Z_k∖S this is (5.1). The set I(x) of maximal clusters is defined by the β_i alone. At a level k with x ∈ Z_k all of I(x) is still active, because W_{k−1}(x)+ε_k < β(x), whereas the clusters that have been removed satisfy β_i ≤ W_{k−1}+ε′_{k−1}. So γ(x) is the same number in all budgets with x ∈ Z_k, and the weights m_k may be summed under one integral.

**D3 (the bound).** With d_j ≥ σ_j/r: T ≤ σ_j ≤ rd_j, and d_j ≤ γ̂+min{e,…} up to the cut at −M; so T ≤ rγ̂+r·min{e,(1+r)M/r}. This uses X_j ≥ d_j and nothing about other clusters. (5.1) for k = 1 and Lemma 8 give (a). For (b) the measure μ is chosen such that ∫_{[0,T)}(τ+g)dμ = max{T,cg} and μ({0})·d = cd ≥ σ_j for dust. I checked both pointwise inequalities on 4·10⁶ random parameter sets each (pointwise.py, minimum −2·10^{−13} = rounding in the cases of equality).

## Issues, with the complete text of the fixes

**I1 (to be fixed; not fatal). 2.2 (i): L¹(ℝ) is not proved.** 2.1 gives β_i^{(n)} ≤ ε/π for |x| ≥ R_1, which says nothing about ∫_{|x|≥R_1}β_i^{(n)}. *Replace (i) by:* "β_i^{(n)} → β_i in L¹(−R,R) for every R and (subsequence) a.e. on ℝ; and sup_{|x|≥R_1}β_i^{(n)} → 0 by 2.1. Hence P[β_i^{(n)}] → P[β_i] boundedly and pointwise off ℝ, since for R ≥ R_1, y = Im z ≠ 0: |P[β_i^{(n)}−β_i](z)| ≤ (π|y|)^{−1}‖β_i^{(n)}−β_i‖_{L¹(−R,R)}+sup_{|x|≥R}β_i^{(n)}." These are the only uses of (i) (in (ii) and in Step 3 of E2). [L¹(ℝ) is in fact true: by the kernel k of the proof of Lemma 5 in [B], ∫_{|x|≥L}|F_i|² ≤ C, and log⁺a ≤ ½a²; it is not needed.]

**I2 (to be fixed; one sentence). 2.1: R_1 must be independent of ε, but ϱ depends on ε** (in [B], 4.1, 2π(diam Σ+M)ϱ ≤ ½(ε_1−ε_0′) = ¼ε), and ẽ contains the factor 1+ε_B = (1−ϱ/r)^{−2}. Without independence β_i would not have compact support. *Add:* "For ϱ ≤ r/2 the factor (1−ϱ/r)^{−2} is ≤ 4, so ẽ ≤ 4e off S_{3r}, where e belongs to S_1; choose R_2 with 4e ≤ ¼g_0 for |x| ≥ R_2, and φ with |∂_yP[φ]| ≤ ½πg_0. Then R_2, C_4, φ, R_1 depend only on S and Σ, and only t(ε) depends on ε and ϱ."

**I3 (to be fixed; a few lines). Section 1: continuity of (b) under Σ → Σ+[−η,η].** The numbers g, c must be changed, too; with fixed g, c the hypotheses fail for every η > 0 if they hold with equality. *Add:* "If q = P take g_η = g−2η, c_η = c. If q < P (so c > 0) let m_0 = min{g, d_j (j > q)}, θ = 2η/m_0, c_η = (c+θ)/(1−θ), g_η = min{g(1−θ), (M+2η)/c_η}. Then d_j−2η ≥ g−2η ≥ g_η for j ≤ q; c_ηg_η ≤ M+2η; and for j > q c_ηmin{d_j−2η,g_η} ≥ min{(c+θ)d_j,(c+θ)g,M+2η} ≥ σ_j+2η, because θd_j ≥ 2η, θg ≥ 2η. As cg ≤ M, g_η → g and c_η → c for η → 0, and β depends continuously on (g,c,h,M)."

**I4 (cosmetic). 3.1:** U_k must be a finite union of open intervals *with pairwise disjoint closures contained in U_{k−1}*; otherwise ℝ∖U_k can have isolated points, where u_{U_k} > 0. Always possible: cover the compact set by finitely many intervals with closures in U_{k−1} and unite those whose closures meet.

**I5 (cosmetic). Remarks after E1:** the cost of dust is ½E(c−log(1+c)) ≤ ¼Ec²; the text has twice this value.

**I6 (cosmetic). 2.2 (ii):** β_i = 0 for *all* |x| ≥ R_1 (not only a.e.) is used in 3.1. *Add:* "V_i(x) is the limit of its means over small discs, and V_i ≤ P[β_i]+σ_i|Im z|; so β_i(x) = 0 if β_i = 0 a.e. near x (enlarge R_1 by 1)."

**I7 (not auditable). Section 6 (1):** "good", h(T), and the alternative "d(T) ≥ h(T)" are defined neither here nor in [B]. What follows from E1 is: if |S| = |T| = 1, 2max u_S ≤ M_T and M_T(h−M)+2β ≤ 1, then A(S,T) ≤ (h−M)max u_S+β ≤ ½. (3): a short cluster far from all longer ones costs nothing *only if it does not increase r, respectively c*; otherwise the cost is that of (a), (b).

**I8 (cosmetic). "Dust of relative density c":** c is a ratio length/distance, not a density. For every c > 0 the hypotheses allow dust whose measure in a gap tends to the whole gap (N6: 87% for c = 1 after 5 generations; the remainder is of Cantor type with ratio 1/(2+c)). The theorem is correct for such sets, but the word is misleading. *Better:* "dust with length/distance ratio at most c".

**I9 (cosmetic). Letters:** M_n = max log abs(F_i^{(n)}(x_0)) besides M = σ_2; L for the number of levels and for the left part of F; N for a mass besides (N) of [B].

## Closing paragraphs

**What the theorem gives, what stays open.** E1 is a lemma, not an answer to a question of a source (I was not given the sheet and did not open it). With [B] it gives A(S,Σ) ≤ (h−M)max u_S+β|S| ≤ (½(h−M)+β)|S| for every finite union S. So the exponent is π, that is A(S,Σ) ≤ ½|S||Σ|, whenever h−M+2β ≤ |Σ|. Example: P equal intervals, r = length/gap: 2β = M(1+r), so r ≤ P−1 is enough (this is Corollary 1 of the text E1 that I reconstructed), and now shorter intervals may be added everywhere as long as r, or c, does not grow. Open: clusters with large r (a short cluster very near to a longer one), and sets for which h−M+2β > |Σ| for every choice of clusters. β is sharp only in the limit of large distances (N2); in the tests N1 it is too large by a factor between 1.2 and 12.

**Novelty and credit (short search).** The tools are those of [B]; the new steps are the passage to limit functions and the density-point argument (D1), which make the relevant gap independent of the level. I found no published bound of this kind. Nearest: F. Nazarov, Algebra i Analiz 5 (1993), no. 4 (the exponential bound for all sets of finite measure, with an unspecified constant); O. Kovrijkine, Some results related to the Logvinenko–Sereda theorem (arXiv math/0012186), Theorem 2: a union of n intervals, with a constant that depends on n but not on the positions, and is not sharp. There the number n enters; in E1 the positions enter and the number does not. A two-query search cannot prove novelty.

**Not checked.** The proofs inside [B] (declared audited; I checked the quotations, the use of (4.8) with r = ½, and Lemma 8 numerically); the file blind_statements_LOCAL_NOISE.md (not in the folder); the claims of Section 6 that use undefined terms (I7).
