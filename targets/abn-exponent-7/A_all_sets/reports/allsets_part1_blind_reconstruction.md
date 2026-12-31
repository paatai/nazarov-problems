Curated by Paata Ivanisvili

# N131, all measurable sets, part 1 (Theorems A, B, C): blind reconstruction, level 1

STATUS: FINAL, 11:54 PM PT (30 December) to 12:08 AM PT, 31 December 2026. No level 2 request. Read: `blind_inputs/N131_allsets_level1_part1.md` (md5 5bb1d06f6c046de37560674206016fd9) only. From my earlier work on N131 (finite unions, reflection theorem, thickening) nothing is used here; I knew Nazarov's inequality, the Turan-Nazarov lemma for exponential sums and the reproducing kernel language.

## 0. Verdicts
| Claim | Verdict | Level |
|---|---|---|
| Theorem C | **PROVED** (Section 2) from (N), (T10), (BL) and Theorems A, B; (H) enters only through (T10) | 1 |
| Theorem A | **PROVED** (Section 3), even with 𝖬 = C(log T)², C absolute | 1 |
| Theorem B | **PROVED** (Section 4), even with C(ε_5)K_0²(log T)^8 | 1 |

Plan. Let F be the extremal function of (S,Σ), δ = ∫_{ℝ∖S}|F|². Maximality gives κ′|R|T ≤ log(1+δ^{-1}∫_R|F|²) for every union R ⊂ S of grid cells.
A: localize F to a cell of length l with a window of bandwidth k/l; compare ∫_{S∩I}|F|² with ∫_{I*∖S}|F|² and count.
B: Σ meets only m = 𝖬K_0 cells of length k/h_M; between two neighbouring scales of their distances F is locally an exponential sum with ≤ m terms; Turan-Nazarov lemma; so S has neither dust nor holes at such a scale.
C: (BL) can be iterated: N_S(h) ≥ (h_0/h)^{1/8}N_S(h_0) for h ≥ h_0. With A this gives g_1 ≤ poly(T)·h_0^7, and in the same way h_1 ≤ poly(T)·g_0^7. With B and (T10) this is a contradiction.

## 1. Preliminaries
*Convention.* The cells of a grid have equal length; after the dilation the x-cells have the length η.
**1.1. Neighbourhoods.** Let S be a finite union of intervals. S_{λh} = S_h+(−(λ−1)h/2,(λ−1)h/2) for λ ≥ 1, and every component of S_h has a length ≥ h; so |S_{λh}| ≤ λ|S_h|. Hence |S_h| is continuous and nondecreasing, N_S(h) = |S_h|/h is nonincreasing, and
(1.1) |S_{h′}|−|S_h| = ∫_h^{h′}n_S(t)dt.
**1.2. The extremal function.** P_SQ_Σ is a Hilbert–Schmidt operator (norm² |S||Σ|), so there is F with F^ = 0 off Σ, ‖F‖ = 1, ∫_{ℝ∖S}|F|² = δ := δ(S,Σ) = e^{−E}.
**1.3. Maximality.** Let (S,Σ) be a maximizer, |S| = 1, |Σ| = T. For every union R ⊂ S of x-cells
(1.2) κ′|R|T ≤ log(1+δ^{−1}∫_R|F|²) ≤ δ^{−1}∫_R|F|².
*Proof.* Let S′ = S∖R. δ(S′,Σ) ≤ ∫_{ℝ∖S′}|F|² = δ+∫_R|F|², so E(S′,Σ) ≥ E(S,Σ)−log(1+δ^{−1}∫_R|F|²). (S′,Σ) belongs to the class, so E(S′,Σ)−κ′(1−|R|)T ≤ E(S,Σ)−κ′T. (For R = S: κ′T ≤ E = log(1+δ^{−1}(1−δ)).) ∎
Moreover κ′T ≤ E ≤ C_0T+C_0 by (N).
**1.4. Exchange.** (Σ,S) is a maximizer of the exchanged class. So every statement on maximizers holds with S and Σ exchanged, if it is written in a form that is invariant under dilations; |S_h|/|S| and |Σ_g|/|Σ| correspond to each other, h/|S| to g/|Σ|.

## 2. Theorem C (from A, B, (BL), (T10), (N))
**2.1. Reduction to maximizers.** Suppose that Theorem C is false for some ε ∈ (0,1]. Let κ′ = κ+ε. For every Λ_0 there are S, Σ with E(S,Σ)−κ′|S||Σ| ≥ Λ_0. As ‖P_SQ_Σ−P_{S′}Q_{Σ′}‖² ≤ 2|S△S′||Σ|+2|S′||Σ△Σ′| (Hilbert–Schmidt norm) and δ(S,Σ) > 0 by (N), E is continuous with respect to approximation in measure; so there are finite unions S′, Σ′ of cells of two finite grids with E(S′,Σ′)−κ′|S′||Σ′| ≥ Λ_0−1. In the class of these grids and T_1 = |S′||Σ′| a pair with the largest value of E−κ′|S||Σ| has the value ≥ Λ_0−1 > 0, so it is a maximizer, and by (N) C_0T+C_0 ≥ E ≥ Λ_0−1. Hence *there are maximizers (for κ′) with arbitrarily large T*. I show that this is impossible: T ≤ T_0(κ′) for every maximizer. In the following T is large, depending on κ′, and |S| = 1, |Σ| = T.
**2.2. A very small starting scale.** Let ε_5 = min(κ′−κ,1)/40, h_1 = sup{h: |S_h| ≤ 1+ε_5}, g_1 = sup{g: |Σ_g| ≤ (1+ε_5)T}, q = exp(−T^{c_*/2}). *h_1 ≤ q or g_1 ≤ qT.* Otherwise (T10) with 20ε_5 in the place of ε gives κ′T ≤ E ≤ (κ+20ε_5)T+C ≤ ½(κ+κ′)T+C, which is false for large T. By 1.4 we may assume **h_1 ≤ q**.
**2.3. Lemma 2.1 (iteration of (BL)).** Let θ_0 = y_0/256. For every maximizer with T ≥ T_0 and every h_0 > 0 with n_S(h_0) ≥ T^{−θ_0}N_S(h_0):
N_S(h) ≥ T^{−1}(h_0/h)^{1/8}N_S(h_0) for all h ≥ h_0. The same holds for Σ.
*Proof.* Let 𝒲 = {h ≥ h_0: N_S(h) ≥ (h_0/h)^{1/8}N_S(h_0)}, a closed set with h_0 ∈ 𝒲. *Claim: (H,HT]∩𝒲 ≠ ∅ for every H ∈ 𝒲.* The claim gives the lemma: for h ≥ h_0 let H be the largest element of 𝒲∩[h_0,h] and H′ ∈ 𝒲∩(H,HT]; then h < H′ ≤ hT, and N_S(h) ≥ N_S(H′) ≥ (h_0/H′)^{1/8}N_S(h_0) ≥ T^{−1/8}(h_0/h)^{1/8}N_S(h_0).
*Proof of the claim.* Suppose H ∈ 𝒲, (H,HT]∩𝒲 = ∅. Then
(2.1) N_S(h) < (H/h)^{1/8}N_S(H) for H < h ≤ HT.
Let 𝒬 = {h ∈ [h_0,H]: n_S(h) ≥ T^{−θ_0}N_S(h)} ∋ h_0, h_2 = sup 𝒬, and choose h_3 ∈ 𝒬 with h_2 ≤ 1.01h_3. On (h_2,H] ∂_h|S_h| = n_S(h) < T^{−θ_0}|S_h|/h, and |S_{h_2}| ≤ 1.01|S_{h_3}| by 1.1. So
(2.2) |S_h| ≤ 1.01|S_{h_3}|(h/h_3)^{T^{−θ_0}} for h_3 ≤ h ≤ H.
By (BL) there is h′ ∈ [h_3T^{y_0},h_3T] with N_S(h′) ≥ n_S(h_3)(h_3/h′)^{1/16} ≥ T^{−θ_0}N_S(h_3)(h_3/h′)^{1/16}. Put y = h′/h_3 ≥ T^{y_0}.
*Case h′ ≤ H.* Then |S_{h′}| = h′N_S(h′) ≥ T^{−θ_0}y^{15/16}|S_{h_3}| ≥ T^{15y_0/16−θ_0}|S_{h_3}|, but by (2.2) |S_{h′}| ≤ 1.01·T^{T^{−θ_0}}|S_{h_3}| ≤ 2|S_{h_3}|. This is a contradiction for large T.
*Case h′ > H.* Then H < h′ ≤ h_3T ≤ HT, so H/h_3 < T and by (2.2) |S_H| ≤ 2|S_{h_3}|, that is N_S(h_3) ≥ ½(H/h_3)N_S(H). With z = h′/H ∈ (1,y], H/h_3 = y/z:
N_S(h′) ≥ ½T^{−θ_0}(y/z)y^{−1/16}N_S(H) = ½T^{−θ_0}y^{15/16}z^{−1}N_S(H).
By (2.1) N_S(h′) < z^{−1/8}N_S(H). So ½T^{−θ_0}y^{15/16} < z^{7/8} ≤ y^{7/8}, that is T^{y_0/16} ≤ y^{1/16} < 2T^{θ_0} = 2T^{y_0/256}, which is false for large T. ∎
**2.4. From S to Σ.** Theorem B with K_0 = 2: h_2^S := sup{h: |S_h| ≤ 2} ≤ e^Λh_1, Λ := C_3(log T)^{12} ≥ 1. By (1.1) ∫_{h_1}^{h_2^S}t·n_S(t)dt/t = 2−(1+ε_5) ≥ 0.9; so there is h_0 ∈ [h_1,e^Λh_1] with |S_{h_0}| ≤ 2 and h_0n_S(h_0) ≥ 0.9/Λ. Hence n_S(h_0) ≥ (0.45/Λ)N_S(h_0) ≥ T^{−θ_0}N_S(h_0). As N_S(h_0) ≥ 1/h_0, Lemma 2.1 gives
(2.3) N_S(h) ≥ T^{−1}h_0^{−7/8}h^{−1/8} for all h ≥ h_0.
If ν cells of a grid of length h meet S, then |S_h| ≤ 2hν, so N_S(h) ≤ 2ν, and by Theorem A N_S(h) ≤ 2𝖬|Σ_{k/h}|/T. Thus |Σ_{k/h}|/T ≥ (2𝖬T)^{−1}h_0^{−7/8}h^{−1/8} > 2 for h_0 ≤ h < h_* := (4𝖬T)^{−8}h_0^{−7}. (h_* > h_0, because h_0 ≤ e^Λq ≤ q^{1/2} is smaller than every power of 1/T.) So g_1 ≤ k/h for all these h, that is
(2.4) g_1 ≤ k/h_* = k(4𝖬T)^8h_0^7 ≤ T^{10}h_0^7 ≤ T^{10}e^{7Λ}h_1^7.
**2.5. From Σ to S.** By (2.4) g_1 is smaller than every power of 1/T as well. The same argument for Σ (1.4): there is g_0 ∈ [g_1,e^Λg_1] with |Σ_{g_0}| ≤ 2T and n_Σ(g_0) ≥ T^{−θ_0}N_Σ(g_0); N_Σ(g_0) ≥ T/g_0; Lemma 2.1 gives N_Σ(g) ≥ g_0^{−7/8}g^{−1/8} for g ≥ g_0; Theorem A gives N_Σ(g) ≤ 2𝖬|S_{k/g}|. So |S_{k/g}| > 2 for g_0 ≤ g < (4𝖬)^{−8}g_0^{−7}, and
(2.5) h_1 ≤ k(4𝖬)^8g_0^7 ≤ T^2e^{7Λ}g_1^7.
**2.6. End.** (2.4) and (2.5): h_1 ≤ T^{72}e^{56Λ}h_1^{49}, so 48·log(1/h_1) ≤ 72log T+56Λ ≤ C(log T)^{12}. But log(1/h_1) ≥ log(1/q) = T^{c_*/2}. This is false for large T. ∎ **Theorem C: PROVED (level 1)**, from (N), (H), (T10), (BL) and Theorems A, B; Theorem B is needed only for K_0 = 2, and any power of log T there would do.

## 3. Theorem A (with 𝖬 = C(log T)², C absolute)
It is enough to show for S: *at most C(log T)²D cells of a grid of length l meet S, D := |Σ_{k/l}|/|Σ| ≥ 1* (1.4; this form is invariant under dilations). |S| = 1.
**3.0. l < η.** S has 1/η cells, each meets ≤ 3η/l cells of length l; so the number is ≤ 3/l. And |Σ_{k/l}| ≥ k/l ≥ C_2T/l, so D ≥ C_2/l. From now on l ≥ η.
**3.1. Windows.** Let n = ⌊k/32⌋, ψ(x) = (sin(πa_0x)/(πa_0x))^{2n}, a_0 = k/(4λn), χ = 1_{[−λ,λ]}∗ψ/∫ψ. Then χ^ = 0 off [−k/(4λ),k/(4λ)], 0 ≤ χ ≤ 1. As ψ(x) ≤ (8π|x|/λ)^{−2n} and ∫ψ ≥ cλ/k, for k ≥ k_0: χ ≥ ½ on [−λ/2,λ/2] and χ(x) ≤ e^{−c_1k}(λ/|x|)² for |x| ≥ 3λ/2, with an absolute c_1 > 0.
**3.2. Notation.** I_j (j ∈ ℤ): the cells of length l in their order, x_j the common end point of I_j and I_{j+1}; χ_j the window with λ = 2l and the centre x_j: χ_j ≥ ½ on I_j∪I_{j+1}, χ_j ≤ e^{−c_1k}(2l/|x−x_j|)² for |x−x_j| ≥ 3l. G_j = χ_jF ∈ PW_{Σ_{k/l}}. R_j = union of the x-cells Q ⊂ S whose left end point is in I_j; R_j ⊂ I_j∪I_{j+1}, S = ⊔R_j. Let m_j = |R_j|, a_j = δ^{−1}∫_{R_j}|F|², o_j = δ^{−1}∫_{I_j∖S}|F|², t_j = δ^{−1}∫_{|x−x_j|≥3l}χ_j²|F|², o_j^* = t_j+Σ_{i=j−2}^{j+3}o_i. We have Σo_j = 1, and Σt_j ≤ Cδ^{−1}e^{−2c_1k} ≤ Ce^{C_0T+C_0−2c_1C_2T} ≤ 1, if C_2 is large (absolute). So Σ_jo_j^* ≤ 7. If I_j meets S, then R_j or R_{j−1} is not empty; so at most 2ν cells meet S, ν = #{j: m_j > 0}.
**3.3. Two local estimates.** (i) δ^{−1}‖G_j‖² ≤ o_j^*+2Σ_{|i−j|≤3}a_i, and |F|² ≤ 4|G_j|² ≤ 4DT‖G_j‖² on R_j (|G_j|² ≤ |Σ_{k/l}|‖G_j‖²). So a_j ≤ 4DTm_j(o_j^*+2Σ_{|i−j|≤3}a_i). By (1.2) κ′m_jT ≤ a_j, hence
(3.1) o_j^*+2Σ_{|i−j|≤3}a_i ≥ κ′/(4D) ≥ 3/(4D) whenever m_j > 0.
(ii) Let μ_j = |S∩{|x−x_j| < 3l}| ≤ Σ_{|i−j|≤3}m_i. (N) for this set and Σ_{k/l} gives ‖G_j‖² ≤ e^{C_0μ_jDT+C_0}·δo_j^*, so
(3.2) a_j ≤ 4e^{C_0μ_jDT+C_0}o_j^*.
**3.4. Counting.** (a) The number of j with o_j^* ≥ 1/(4D) is ≤ 28D. For all other j with m_j > 0 (3.1) gives an i, |i−j| ≤ 3, with a_i ≥ 1/(28D). So ν ≤ 28D+7#𝒥, 𝒥 = {i: a_i ≥ 1/(28D)}.
(b) If i ∈ 𝒥 and μ_i ≤ 1/(DT), then (3.2) gives o_i^* ≥ c/D; the number of these i is ≤ CD. If μ_i > 1/(DT), there is i′, |i′−i| ≤ 3, with m_{i′} ≥ 1/(7DT). So #𝒥 ≤ CD+7#ℬ, ℬ = {i: m_i ≥ 1/(7DT)}.
(c) *Big cells.* At most D indices have m_i ≥ 1/D. Call i ∈ ℬ with m_i < 1/D *good*, if m_{i′} ≤ 2m_i for |i′−i| ≤ 3. If i ∈ ℬ is not good and m_i < 1/D, go to an i′ with |i′−i| ≤ 3, m_{i′} > 2m_i, and so on. After at most log_2(7T)+1 steps one arrives at a good index or at an index with m ≥ 1/D. So #ℬ ≤ C log T·(D+#{good indices}).
(d) *Good indices.* Let 1/(7DT) ≤ μ ≤ 1/D and let 𝒢 be the set of the good i with μ ≤ m_i < 2μ. For i ∈ 𝒢 μ_i ≤ 28μ. (1.2) for R = ∪_{i∈𝒢}R_i, |R| ≥ μ#𝒢, and (3.2) give
κ′μ#𝒢·T ≤ log(1+Σ_{i∈𝒢}a_i) ≤ log(1+28e^{28C_0μDT+C_0}) ≤ C(μDT+1), so #𝒢 ≤ C(D+1/(μT)) ≤ CD.
There are ≤ C log T dyadic values μ, so the number of good indices is ≤ CD log T.
Altogether #ℬ ≤ CD(log T)², #𝒥 ≤ CD(log T)², ν ≤ CD(log T)². ∎ **Theorem A: PROVED (level 1)**, with (log T)² instead of (log T)^4. (The letter 𝖬 may be taken as in the statement.)
*Remark.* The point in (d) is that Σ_{i}a_i over many cells is bounded by *one* exponential, because Σo_i^* ≤ 7; so many cells of the same size cannot all pay for themselves.

## 4. Theorem B (in the stronger form log(h_M/h_1) ≤ C(ε_5)K_0²(log T)^8)
By 1.4 only S. Let ε = ε_5/10, m = max(⌈𝖬K_0⌉,⌈(log T)²⌉) ≤ C(log T)^4T^{1/4}, L = log(h_M/h_1). *Claim:* L ≤ C_4m², C_4 = C_4(ε_5), for T ≥ T_0(ε_5). Suppose L > C_4m². The constants are chosen in the order ε; C_8, C_9, C_11 (absolute); C_5 = 12C_8; C_6 = C_7 = 4log(C_11/ε)+10; C_4.
**4.1. A free range of scales.** |S_{h_M}| = K_0. By Theorem A (second part, l = g := k/h_M) Σ meets at most m cells of a grid of length g; let ζ_1 < ζ_2 < … be their centres. The interval [g,k/h_1] has the logarithmic length L, and there are < m numbers ζ_{i+1}−ζ_i; so there are g ≤ w_1 < w_2 ≤ k/h_1 with log(w_2/w_1) ≥ L/m ≥ C_4m and no ζ_{i+1}−ζ_i in (w_1,w_2). Join neighbours with ζ_{i+1}−ζ_i ≤ w_1 to groups. The hull Γ_γ of a group has a length ≤ mw_1, different hulls have distances ≥ w_2−g ≥ w_2/2. Let ξ_γ be the centre of Γ_γ, F_γ the part of F with frequencies in Γ_γ, F_γ = e(ξ_γx)G_γ. So F = ΣF_γ (≤ m terms), and
(4.1) |G_γ(x+iy)| ≤ e^{πmw_1|y|}T^{1/2} (|Σ| = T, ‖F_γ‖ ≤ 1).
**4.2. Scales.** h = 1/(mw_1) ≤ h_M/(mk), r = εh/(C_5K_0mT), h″ = e^{−C_6m}r/T. As w_2/w_1 ≥ e^{C_4m} and e^m exceeds every fixed power of T, h″ ≥ 10k/(εw_2) ≥ 10h_1/ε for a large C_4. S consists of 1/η cells, so |S_t| ≤ 1+t/η and h_1 ≥ ε_5η = 10εη; so h″ ≥ 100η. Choose a multiple h′ of η in [h″/2,h″]; the intervals I′ of a grid of length h′ are unions of x-cells. h′ ≥ 5h_1/ε, h′ ≥ 8/w_2. Let 𝒞 be the union of all I′ that contain an x-cell of S.
*It is enough to show |𝒞| ≤ 1+5ε.* Then S_{εh′} is contained in 𝒞+(−εh′/2,εh′/2), 𝒞 has at most |𝒞|/h′ components, so |S_{εh′}| ≤ (1+ε)(1+5ε) < 1+ε_5 and h_1 ≥ εh′ ≥ 5h_1, a contradiction.
**4.3. Bad cells.** Let τ = e^{−C_7m}δ^{1/2}. Let I be a cell of a grid of length h, x_I its centre, and let γ be such that |F_γ(y)| ≥ τ for some y ∈ ℝ, |y−x_I| ≤ h. By (4.1) and Jensen's formula in the disc B(y,9h) G_γ has at most (9π+½log T+C_7m+½E)/log 3 ≤ C_8T zeros in B(y,3h) ⊃ B(x_I,2h). Let 𝓑_I be the union of the intervals [Re z−3r,Re z+3r] over all these γ and zeros z ∈ B(x_I,2h); |𝓑_I| ≤ 6rmC_8T = εh/(2K_0). Call I′ ⊂ 𝒞 *bad* if its centre x′ is in 𝓑_I, I the h-cell with x′ ∈ I. As h′ ≤ r, the bad I′ with x′ ∈ I have a total length ≤ 2|𝓑_I| ≤ εh/K_0. All these I lie in S_{4h}, |S_{4h}| ≤ K_0; so there are ≤ K_0/h of them, and *the bad cells have a total length ≤ ε.*
**4.4. Good cells: F is an exponential sum.** Let I′ ⊂ 𝒞 be not bad, x′ its centre. Call γ *active* if |F_γ(y′)| ≥ τ for some y′ ∈ [x′−r,x′+r]. Then G_γ has no zero in B(x′,3r) (such a zero would be in B(x_I,2h), and x′ would be in 𝓑_I). The function U = log(eT^{1/2})−log|G_γ| is ≥ 0 and harmonic in B(x′,3r), U(y′) ≤ C_8T; by Harnack's inequality |∇U| ≤ C_9T/r in B(x′,r). So |(log G_γ)′| ≤ C_9T/r there, and since h′ ≤ e^{−C_6m}r/T, |G_γ(x)−G_γ(x′)| ≤ 2C_9e^{−C_6m}|G_γ(x′)| on I′. If γ is not active, |F_γ| ≤ τ on I′. So on I′
(4.2) F = p+err, p(x) = Σ_{γ active}c_γe(ξ_γx), c_γ = G_γ(x′), |err| ≤ 2C_9e^{−C_6m}Σ|c_γ|+mτ.
Let 𝖠 = Σ|c_γ|². I′ contains an x-cell Q ⊂ S, and (1.2) for R = Q gives sup_{I′}|F|² ≥ κ′Tδ. So Σ|c_γ| ≥ ½(κ′Tδ)^{1/2} and
(4.3) 𝖠 ≥ Tδ/(2m), |err|² ≤ e^{−C_6m}𝖠 (for T ≥ T_0).
The ξ_γ have distances ≥ w_2/2 and h′ ≥ 8/w_2; by the Montgomery–Vaughan form of Hilbert's inequality ∫_{I′}|p|² ≥ (h′−2/w_2)𝖠 ≥ ½h′𝖠. And |p|² ≤ m𝖠.
**4.5. Three types of good cells.** Let ϑ = |S∩I′|/h′.
*Type 1: ϑ ≤ 1/(16m).* From ½h′𝖠 ≤ ¼𝖠h′+m𝖠|{x ∈ I′: |p|² ≥ 𝖠/4}| this set has the measure ≥ h′/(4m); at least 3h′/(16m) of it is outside of S, and there |F|² ≥ 𝖠/8. So ∫_{I′∖S}|F|² ≥ ch′𝖠/m ≥ c′h′Tδ/m². As ∫_{ℝ∖S}|F|² = δ, the cells of type 1 have a total length ≤ Cm²/T.
*Type 2: 1/(16m) < ϑ < 1−ε.* The Turan–Nazarov lemma (sup_{I′}|p| ≤ (C|I′|/|e|)^{m−1}sup_e|p| for measurable e ⊂ I′; the L² form follows from it) for e = I′∖S, |e| ≥ εh′: ∫_{I′}|p|² ≤ (C_11/ε)^{2m}∫_e|p|² ≤ (C_11/ε)^{2m}(2∫_e|F|²+4e^{−C_6m}∫_{I′}|p|²), so ∫_{I′}|p|² ≤ 4(C_11/ε)^{2m}∫_{I′∖S}|F|² by the choice of C_6. On I′ |F|² ≤ 4m𝖠, so ∫_{S∩I′}|F|² ≤ 8m∫_{I′}|p|² ≤ 32m(C_11/ε)^{2m}∫_{I′∖S}|F|². Let R be the union of S∩I′ over all cells of type 2. (1.2): κ′|R|T ≤ log(1+32m(C_11/ε)^{2m}) ≤ C(ε)m. The total length of these cells is ≤ 16m|R| ≤ C(ε)m²/T.
*Type 3: ϑ ≥ 1−ε:* total length ≤ |S|/(1−ε) ≤ 1+2ε.
Altogether |𝒞| ≤ 1+3ε+C(ε)m²/T ≤ 1+5ε for T ≥ T_0(ε_5), because m² ≤ C(log T)^8T^{1/2}. By 4.2 this is a contradiction. ∎ **Theorem B: PROVED (level 1).**

## 5. What is used, and remarks
*Not in the input file, used as known theorems:* the Turan–Nazarov lemma for exponential sums with real frequencies and measurable sets; the Montgomery–Vaughan form of Hilbert's inequality; Jensen's formula, Harnack's inequality; existence of an extremal function for a compact operator.
*Reading of the statement.* "Grid" is read as a partition into intervals of equal length. This is used for R_j, I′ and for h_1 ≥ ε_5η. No further hypothesis is needed.
*Where maximality is used:* only through (1.2) (removal of cells) and E ≥ κ′T. Adding cells is never used.
*Structure of Theorem C.* (BL) says that S is sparse (dimension ≤ 1/8 after iteration) on all scales above its starting scale h_1. By Theorem A this forces the starting scale g_1 of Σ to be ≤ T^{C}h_1^{7−o(1)}, and the same with S and Σ exchanged; both together are impossible, unless log(1/h_1) ≤ C(log T)^{12}. The exponent 1/16 in (BL) is not critical: with an exponent α in the place of 1/16 the same proof works for α < ½ (the final exponent β > α must satisfy (1−β)/β > 1), if θ_0 is small enough.
*Open for the whole programme (not a part of this task):* (BL) itself, and (H), (T10), which are taken from the input.

End: 12:08 AM PT, 31 December 2026.
