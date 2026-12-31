Curated by Paata Ivanisvili

*Final text of 31 December 2026: SHORT_CLUSTERS_FINAL_D.md (md5 2faa2841425baa170d36f117399aeaa3) with the fixes S1, S2, S5 of the hostile audit (reports/shortclusters_audit_hostile.md). Remarks S3: in (a) always r > 0; Remark (1) is meant for points outside of the longest cluster K_1. S4: Sections 2 to 5 of LOCAL_NOISE_E.md are used in the corrected form (`targets/abn-exponent-4`, part L). There is NO blind reconstruction of this text; it is not used on the sheet.*

# N131: contents of the short clusters when there are several long ones (sparse dust between blocks) (line D)

**Status.** 30 December 2026. Complete proof relative to `../one_set_E/LOCAL_NOISE_E.md` ("[E1]": Theorem E1 and its proof; notation and numbers of formulas are taken from there); no computer. The proof is the one of [E1] with the levels cut at the length l of the short clusters; Section 2 lists every place where the cut matters.
*What is new* [with the comparison S5 of the audit: `NOISE_FINAL_D.md`, Theorem 1 (`targets/abn-exponent-4`, part N), has a bound of this kind that contains τ/X; here a cluster near K_1 counts only with σ_j/d_j. If K_1 is far from all other clusters, that bound is better; one may use the minimum of the two bounds in Corollaries 2, 3]*.* In Theorem E1 the bound for ALL clusters except the longest one contains the second longest length M as a main term, so dust between two blocks got the bound of a block. Here the bound for the clusters of length ≤ l has the main term l; the long lengths h, M enter only multiplied with the relative density of the dust. The numbers of long and of short clusters do not enter.

## 0. Setting
Σ = K_1∪…∪K_P (P ≥ 2) a finite union of compact intervals, K_i unions of components with disjoint hulls, σ_i = |hull K_i|, h := σ_1 ≥ M := σ_2 ≥ σ_3 ≥ …, d_j = min_{i<j}dist(K_i,K_j) for j ≥ 2 (distance to the nearest longer cluster), X_j = dist(K_1,K_j) ≥ d_j. "β is a universal bound for K_j": A_η(Σ,S) ≤ β|S| uniformly for η ∈ K_j, for every finite union S.

## 1. Results
**Theorem 1.** *Let 0 < l ≤ M. Each of the following numbers is a universal bound for ALL clusters K_j, j ≥ 2, with σ_j ≤ l.*
 (a) β = ½((l+rM)(l+rh))^{1/2}, *if r ≥ 0 and min{σ_j,l} ≤ r·d_j for all j ≥ 2.*
 (b) β = ½E[log(1+l/g)+c−log(1+c)], E = ((g+M)(g+h))^{1/2}, *if g > 0, c ≥ 0, cg ≤ l, and for every j ≥ 2 d_j ≥ g or min{σ_j,l} ≤ c·min{d_j,g}.*
 (c) β = ½∫_0^l (E_G−G+D(τ))/(τ+D(τ)) dτ, *where G > 0 is arbitrary, E_G = ((G+M)(G+h))^{1/2}, D(τ) = min{G, min{d_j : j ≥ 2, σ_j ≥ τ}}.*
For l = M (a), (b) are Theorem E1.

**Corollary 2 (dust between blocks).** *Let the clusters be of two kinds: blocks with d_j ≥ g (K_1 is a block; any number, for example with mutual distances ≥ g), and dust with σ_j ≤ c·min{d_j,g}. Then for the dust*
 **2A_η(Σ,S) ≤ c·((g+M)(g+h))^{1/2}·|S| = ζ_B·(cg)·|S|, ζ_B = ((1+M/g)(1+h/g))^{1/2}.**
*Proof.* Let cg ≤ M: (b) with l = cg; the bracket is log(1+c)+c−log(1+c) = c. If cg > M, replace g by g′ = M/c < g: blocks have d_j ≥ g ≥ g′, and for dust σ_j ≤ cd_j and σ_j ≤ M = cg′. The bound becomes smaller. [S2] ∎
So the longest piece of dust (≤ cg) is multiplied only with the factor ζ_B of the blocks.

**Corollary 3 (minimal pairs contain little sparse dust).** *Let (S,T) be a minimal pair, |S| = |T| = 1, and let S be grouped into blocks and dust as in Corollary 2. Then the total mass of the dust is < c((g+M)(g+h))^{1/2}. More generally, for every grouping and every l the total mass of the clusters K_j, j ≥ 2, with σ_j ≤ l is < 2β, β from Theorem 1.*
*Proof.* Let W ≠ ∅ be the union of these clusters. 1 < 2A(S,T) ≤ 2β+2A(S∖W,T) ≤ 2β+|S∖W| (removal, [B], Lemma 3; S∖W has fewer components). ∎
*Example.* N solid pieces of length cd with gaps ≥ d between them and to the blocks, blocks with mutual distances ≥ d: Ncd < c((d+M)(d+h))^{1/2}, that is **N·d < ((d+M)(d+h))^{1/2}**: in a minimal pair sparse dust of this kind occupies at most the length ((d+M)(d+h))^{1/2}, whatever its density c is. In particular it cannot be spread over a long interval. (M = second longest cluster; if there is only one block, M = cd.)

## 2. Proof of Theorem 1
We fix S and use the limit functions β_i of [E1], 2.2 (not to be confused with the bound β). The numbers β in (a)–(c) are linear in |S| (after multiplication with |S|) and continuous under Σ → Σ+[−η,η], if l is replaced by l+2η (all σ_i grow by 2η, the order is kept, all distances shrink by 2η; r, c, g change by O(η); in (c) D converges at every τ that is not one of the σ_i). So by Lemma 5 of [B], as in [E1], Section 1, it is enough to show β_i ≤ β|S| on ℝ for i ≥ 2, σ_i ≤ l. We may assume that there is such an i. [S1:] In (b) let m_0 = min{g, d_j : j ≥ 2, d_j < g}, θ = 2η/m_0, c_η = (c+θ)/(1−θ) (c_η = c = 0, if all d_j ≥ g), g_η = min{g(1−θ), (l+2η)/c_η}. If d_j ≥ g, then d_j−2η ≥ g_η. Otherwise c_η·min{d_j−2η,g_η} ≥ min{(c+θ)d_j,(c+θ)g,l+2η} ≥ min{σ_j,l}+2η, because θd_j, θg ≥ 2η. Moreover c_ηg_η ≤ l+2η, and g_η → g, c_η → c, since cg ≤ l.

**The cut.** Let 0 = τ_0 < … < τ_L = l be a partition of [0,l] (not of [0,M]) that contains all σ_i ≤ l, i ≥ 2. A_k = {i ≥ 2 : σ_i ≥ τ_k}, b_i^k, α^k, w^k, Z_k, U_k, W_k for k = 1,…,L are defined as in [E1], 3.1. The clusters with σ_i > l belong to all A_k. Check of the steps:
 (3.1), (3.2), (3.4): unchanged; (3.2) says something only about clusters with σ_i ≤ τ_{k−1} ≤ l. (3.3): unchanged, for all i ≥ 1.
 3.3: w̄^k = ∫w^kdω_x+(M−τ_{k−1})u_S on S, with the same M = σ_2. α^k = w^k a.e. off S: by (iv) β_1 ≤ max_{i≥2}β_i there, and the i ≥ 2 that are not in A_k have σ_i ≤ τ_{k−1} (the partition contains all lengths ≤ l), so (3.2) applies to them. (3.5), (3.6) follow as before, since τ_{k−1} ≤ l ≤ M ≤ h and σ_i ≤ M for i ∈ A_k.
 Section 4 (Lemma E2) and (5.1) hold for each k ≤ L; they do not use τ_L = M.
 5.2: the induction gives (3.2) for k = L+1, that is, β_i ≤ sup_ℝW_L+ε_L′ for i ≥ 2, σ_i ≤ l; and
 (2.1) sup_ℝW_L ≤ ½Σ_{k≤L}(τ_k−τ_{k−1})|U_k| ≤ ½(l|S|+∫_{ℝ∖S}T(x)dx+lδ), T(x) = τ_{k(x)}, k(x) = max{k ≤ L : x ∈ Z_k} (T = 0 off Z_1).
 For a.e. x ∈ Z_1∖S and j = j(x) ([E1], (2.2)): **T(x) ≤ σ_j′ := min{σ_j,l}** [I(x) ⊂ A_{k(x)}∪{1}, so σ_j ≥ τ_{k(x)}; and τ_{k(x)} ≤ l], and γ(x) ≥ min{d_j,X_j−e(x)}.
 (5.4): for m_k ≥ 0, γ̂ = max{γ,−M}: ∫_{Z_1∖S}Σ_{k≤k(x)}m_k(τ_{k−1}+γ̂)dx ≤ |S|Σ_{k≤L}m_k(M−τ_{k−1}).
Lemma 8 of [B]: ∫_{ℝ∖S}min{s,e}dx ≤ ((s(s+h−M))^{1/2}−s)|S| for s > 0.

**(a)** r > 0 (let r ↓ 0 at the end, if r = 0). m_1 = r, the other m_k = 0. If d_j ≤ X_j−e(x), then rγ̂ ≥ rd_j ≥ σ_j′ ≥ T. Otherwise γ̂ ≥ max{X_j−e,−M} and T−rγ̂ ≤ min{σ_j′−rX_j+re, σ_j′+rM} ≤ min{re, l+rM}, because rX_j ≥ rd_j ≥ σ_j′. With s := (l+rM)/r
 l|S|+∫T ≤ l|S|+rM|S|+r∫min{e,s} ≤ |S|(l+rM−rs+r(s(s+h−M))^{1/2}) = |S|((l+rM)(l+rM+r(h−M)))^{1/2}. ∎(a)

**(b), (c)** *General weights.* Let G > 0, d_j′ := min{d_j,G}, and let μ ≥ 0 be a measure on [0,l) (an atom at 0 and a density) with
 (2.2) ∫_{[0,T)}(τ+d_j′)μ(dτ) ≥ T for all j ≥ 2 and all 0 < T ≤ min{σ_j,l}.
Then **2β = l+∫_{[0,l)}(M−τ)μ(dτ)+N(E_G−G−M), N = μ([0,l))**, is admissible. [m_k = μ([τ_{k−1},τ_k)). By (2.2) T(x) ≤ Σ_{k≤k(x)}m_k(τ_{k−1}+d_j′)+ϑ with ϑ = N·max_k(τ_k−τ_{k−1}). d_j′−γ̂ ≤ min{e, M+G}: if γ ≥ d_j, it is ≤ 0; otherwise γ̂ ≥ X_j−e ≥ d_j′−e and γ̂ ≥ −M. So T ≤ Σ_{k≤k(x)}m_k(τ_{k−1}+γ̂)+N·min{e,M+G}+ϑ. Integrate; use (5.4), Lemma 8 with s = M+G, s+h−M = G+h; refine the partition (|Z_1| stays bounded).]
 (b) G = g, μ = atom c at 0 + density (g+τ)^{−1} on (cg,l). (2.2): if d_j ≥ g, the left side is ≥ cg for T ≤ cg and = cg+(T−cg) for T > cg; if d_j < g, it is ≥ cd_j ≥ min{σ_j,l} ≥ T. N = c+log((g+l)/(g+cg)), and since ∫_{cg}^l(M−τ)(g+τ)^{−1}dτ = (M+g)(N−c)−(l−cg):
 2β = l+cM+(M+g)(N−c)−l+cg+N(E−g−M) = NE. ∎(b)
 (c) μ = density (τ+D(τ))^{−1}. (2.2): for τ ≤ T ≤ σ_j D(τ) ≤ d_j′, so the integrand is ≥ 1. And l+∫_0^l(M−τ+E_G−G−M)(τ+D)^{−1}dτ = ∫_0^l(E_G−G+D)(τ+D)^{−1}dτ. ∎(c)

## 3. Remarks
(1) The new bound can be combined with (0.2)–(0.4) of `ONE_SET_FINAL_D.md`: in every inequality of its Theorem 1 the content c(b) of a component b may be replaced by 2β from Theorem 1 with l = the length of the cluster that contains b, for every grouping.
(2) If the dust is not sparse (σ_j > c·d_j), one has to join clusters; Theorem 1 then applies to the larger clusters. The case that remains is dust whose relative gaps are small on MANY scales ("fat Cantor sets"); no bound that is uniform in the number of scales is known.
(3) No admissible pair for the longest cluster is claimed for l < M (for l = M: (h−M,β), [E1]).
(4) *Check [numerical, code_D/chkshort.py].* If S is an interval, the content of K_j is max_{K_j}u_Σ·|S|, so β ≥ max_{K_j}u_Σ is necessary. 54 500 random sets (3–8 clusters with inner gaps, several blocks, all clusters j ≥ 2 with l = σ_j): the smallest quotient β/max u_Σ is 1.003, 1.007, 1.002 for (a), (b), (c); no violation.
