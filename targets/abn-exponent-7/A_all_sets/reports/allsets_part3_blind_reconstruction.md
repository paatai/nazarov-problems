Curated by Paata Ivanisvili

# N131, all measurable sets, part 3 (block lemma): blind reconstruction

Reader: blind reconstructor, own machine. Started Wed Dec 30, 2026, 11:54 PM PST. Input: `blind_inputs/N131_allsets_level1_part3.md`, md5 eb8206804029500786496bf7e17caa9b (verified). Level 1.
**STATE: finished Thu Dec 31, 2026, 12:20 AM PST. Level 1, no level 2 request.**

*What I read for this task:* only the input file (and the two rule files, read for the previous task). None of the forbidden files, not the sheet N131, not targets/abn-exponent-*. *Earlier knowledge:* my own work of 30 December on other parts of N131 (see the headers of my reports); as far as I remember, the block lemma, (T4) and (Count) did not occur there.

| claim | verdict | level |
|---|---|---|
| Block lemma | **PROVED** with y_0 = c²η/10^5, all θ_0 ≤ y_0/256; (Count) is used also for pairs (S,Σ_j), Σ_j ⊂ Σ (see Section 0) | 1 |

## 0. Result

**Theorem.** Let c, η be the constants of (Count) and y_0 = c²η/10^5. There is an absolute T_0 such that for every maximizer with T ≥ T_0 and every h > 0 with n_S(h) ≥ T^{−y_0}N(h) one of the three numbers h′ ∈ {hT^{y_0}, hT^{1/64}, hT^{1/2}} satisfies N(h′) ≥ n_S(h)(h/h′)^{1/16}. The same with S and Σ exchanged. So the block lemma holds for this y_0 and all θ_0 ≤ y_0/256.

**How (Count) is read.** (Count) does not say that (S,Σ) is a maximizer; I read it as a statement on arbitrary pairs with |S| = 1, |Σ| = T. It is used twice: for the maximizer itself with a set Σ′ ⊂ Σ (Section 4), and with exchanged roles for a pair (S,Σ_j), where Σ_j ⊂ Σ arises from Σ by deleting clusters of small mass (Section 7). [If |Σ_j| < T, add an interval of length T−|Σ_j| very far away; nothing changes for the clusters in Σ_j.] (For the exchanged statement: pairs (S_j,Σ), S_j ⊂ S.) If (Count) is meant for the maximizing pair only, the second use is a **further hypothesis**; see Section 8.

**Map of the proof** (by contradiction: N(hT^y) < n_S(h)T^{−y/16} for y = y_0, 1/64, 1/2). (i) Most h-clusters of S could have tiny mass; a linear argument with one window shows that at least a part T^{−2y_0} of them has large mass (Lemma 1). (ii) (M) and (Count) bound the number of clusters with large mass, without a lower bound for their measure (Lemma 2). For S this gives: a part T^{−2θ_1} of all cells Q of length k_1/h in ξ contains at least T^{cy_2−2θ_1} separate pieces of Σ of length |Q|T^{−1/64} (Sections 4, 5). (iii) By (2.1) with y = ½ Σ is thin in these Q; so at some scale L_i it splits there into many short clusters (Section 6). (iv) For these clusters the windows Q are typical: their number is about |S_h|. So (Count) with exchanged roles gives R ≤ T^{small}R^{1−c} for the number R ≥ T^{c_3} of clusters in Q, a contradiction (Section 7).

## 1. Preliminaries

(1.1) For X ⊂ ℝ put N_X(l) = |X_l|/l; N = N_S. Components of X_l have lengths ≥ l; so there are at most N_X(l) of them, |X_{λl}| ≤ λ|X_l| for λ ≥ 1, and N_X is non-increasing. At most 2N_X(l) cells of a grid of length l meet X (take one point of X in every second cell). Different l-clusters have a distance ≥ l.
(1.2) (T4) with k/l in the place of l: N_Σ(k/l) ≤ 𝖬|S_l|, |Σ_{k/l}| ≤ k𝖬N(l).
(1.3) e^{−C_0T−C_0} ≤ δ ≤ e^{−κT}, by (N) and E ≥ κT.
(1.4) Let F^ = f^1_Σ. As f is extremal, P_S(f−F) = δf. So F = (1−δ)f on S, ∫_{ℝ∖S}|F|² ≤ δ, |F|² ≤ T, |f^|² ≤ 1.
(1.5) *∫_x|f|² ≥ ½κTδ|x| for every grid cell x ⊂ S, x ≠ S.* Proof. Let a be the integral, g = f1_{S∖x}. By P_S(f−F) = δf, ∫_{ℝ∖Σ}|g^|² = δ−2δa+∫_{ℝ∖Σ}|(f1_x)^|² ≤ δ−2δa+a; ‖g‖² = 1−a. By maximality E(S∖x,Σ) ≤ E(S,Σ)−κT|x|, that is δ(S∖x,Σ) ≥ δe^{κT|x|}. So (1−a)δe^{κT|x|} ≤ δ−2δa+a, hence a(1+δe^{κT|x|}) ≥ δ(e^{κT|x|}−1); and δe^{κT|x|} ≤ δe^{κT} ≤ 1. ∎

## 2. Constants, the contrary assumption, the sets Σ_j

y_2 = 1/64, c_3 = cy_2/2, θ_1 = 3y_0. τ = 1/(64M_0) with an integer M_0 such that y_0/200 ≤ τ ≤ y_0/100; i_2 = M_0, m = 32M_0, so i_2τ = y_2, mτ = ½. s_* = ⌈(m+2)/τ⌉. J = ⌈T^{3τ}⌉, B_2 = (log T)³, B = 20JB_2. "T large": larger than an absolute number; then B ≤ T^{4τ}. C denotes absolute constants, which may change.
Let n = n_S(h) ≥ T^{−y_0}N(h), and suppose that the Theorem fails for h:
 (2.1) N(hT^y) < nT^{−y/16} for y = y_0, 1/64, 1/2.
As N ≥ 1, n > T^{1/32}. In ξ let Q be the cells of a grid of length |Q| = k_1/h, L_i = |Q|T^{−iτ}, δ_1 = δ/|S_h|. For 0 ≤ j ≤ J let Σ_j be the union of the L_m-clusters K_0 of Σ with ∫_{K_0}|f^|² ≥ e^{jB_2}δ_1. So Σ ⊃ Σ_0 ⊃ … ⊃ Σ_J. Σ has at most N_Σ(L_m) ≤ N_Σ(k/(hT^{1/2})) ≤ 𝖬|S_{hT^{1/2}}| ≤ 𝖬T^{1/2}|S_h| clusters at the scale L_m. Hence
 (2.2) ∫_{ℝ∖Σ_j}|f^|²+e^{−2C_0T} ≤ (2+𝖬T^{1/2}e^{jB_2})δ ≤ Te^{jB_2}δ.

## 3. Clusters with small mass are not the majority; a counting lemma

**Lemma 1.** Let the h-clusters of S be divided into two classes 𝒟, ℳ with ∫_𝒟|f|² ≤ e^{2B}δ. Then #ℳ ≥ T^{−2y_0}n.
*Proof.* Put g = k/(hT^{y_0}). By (1.2), (2.1) |Σ_g| ≤ k𝖬N(hT^{y_0}) ≤ k𝖬nT^{−y_0/16}.
*Window.* s_p(y) = (sin(πgy/(2p))/(πgy/(2p)))^p has its spectrum in [−g/4,g/4], |s_p| ≤ 1 = s_p(0), |s_p(y)| ≤ (2p/(πg|y|))^p. Let φ = s_{p_1}s_{p_2}, p_1 = ⌊πgh/(2e)⌋ ≥ T^{1/2}, p_2 = ⌈2C_0T⌉, r = 2ep_2/(πg) ≤ ChT^{y_0}. Then φ has its spectrum in [−g/2,g/2], |φ| ≤ 1 = φ(0),
 (3.1) |φ(y)|² ≤ e^{−2p_1}(h/y)² for |y| ≥ h, |φ(y)|² ≤ e^{−4C_0T}(r/y)² for |y| ≥ r.
Let 𝒟_1 be the set of K ∈ 𝒟 with distance ≥ r from all clusters of ℳ. A cluster of ℳ has at most 2r/h+2 ≤ CT^{y_0} clusters at a distance < r, because the components of S_h are disjoint intervals of length ≥ h. Let 𝒟_2 = {K ∈ 𝒟_1 : |K| ≤ 1/(4|Σ_g|)}. By (M) for 𝒟 (its mass is ≤ e^{2B}δ ≤ ½) κT|𝒟| ≤ 2B+2; so #(𝒟_1∖𝒟_2) ≤ 4|Σ_g||𝒟| ≤ CB|Σ_g|/T.
For K ∈ 𝒟_2 let p_K be a point of the closure of K where |F| is maximal. By (1.4), (1.5) |F(p_K)|² ≥ (1−δ)²κTδ/2 ≥ Tδ. The function F(y)φ(y−p_K) has its spectrum in Σ_g, so |F(p_K)|² ≤ |Σ_g|∫|F(y)|²|φ(y−p_K)|²dy. We sum over K ∈ 𝒟_2 and put W(y) = Σ_K|φ(y−p_K)|². The points p_K have mutual distances ≥ h. By (3.1):
– W ≤ C; so ℝ∖S contributes at most C∫_{ℝ∖S}|F|² ≤ Cδ;
– on the clusters of ℳ all p_K have distances ≥ r, W ≤ Ce^{−4C_0T}(1+r/h) ≤ δ; contribution ≤ δ;
– on a cluster K_2 ∈ 𝒟 the terms with K ≠ K_2 have |y−p_K| ≥ h, their sum is ≤ Ce^{−2p_1}; contribution ≤ Ce^{−2p_1+2B}δ ≤ δ;
– the terms K = K_2 contribute ≤ Σ_{K∈𝒟_2}∫_K|F|² ≤ Σ|K||F(p_K)|² ≤ (4|Σ_g|)^{−1}Σ|F(p_K)|².
So Σ_{𝒟_2}|F(p_K)|² ≤ C|Σ_g|δ+¼Σ_{𝒟_2}|F(p_K)|², and #𝒟_2 ≤ C|Σ_g|/T. Together #𝒟_1 ≤ CB|Σ_g|/T ≤ CT^{4τ}(log T)^4T^{−y_0/16}n ≤ n/4, as 4τ ≤ y_0/25. If #ℳ < T^{−2y_0}n, then n ≤ #ℳ(1+CT^{y_0})+#𝒟_1 < n, a contradiction. ∎

**Lemma 2 (counting).** Let 𝒦 be a finite family of disjoint unions of cells of S, λ_K > 0, Σ_𝒦λ_K ≤ e^{B_0}δ, m_K = log(∫_K|f|²/λ_K), and 1 ≤ B_3 ≤ m_K ≤ 3C_0T, m_K ≤ G|K| for all K ∈ 𝒦. Then #𝒦 ≤ C(log T)((1+B_0/B_3)G/T+1). For Σ (with the masses ∫_K|f^|²) the same holds with G in the place of G/T.
*Proof.* Classes 2^i ≤ m_K < 2^{i+1}: at most C log T. Divide a class into two halves (up to one element); one of them, 𝒦′, has a mass ≤ ½. As ∫_K|f|² ≤ λ_Ke^{2^{i+1}}, (M) gives κT|∪𝒦′| ≤ B_0+2^{i+1}+2 ≤ (B_0/B_3+3)2^{i+1}, because 2^{i+1} ≥ B_3 ≥ 1. As |K| ≥ m_K/G ≥ 2^i/G, #𝒦′ ≤ 2(B_0/B_3+3)G/(κT). Sum over the halves and the classes. For Σ replace κT by κ. ∎

## 4. The clusters of S

Let D = hT^{y_2}. We use (Count) for the maximizer (S,Σ) with this D, g = f and Σ′ = Σ_J. By (2.2) Λ_0 ≤ Te^{JB_2}δ. (If the numbers Λ_K are given only for the clusters to which (Count) applies, put Λ_K = 0 for the others.) Put λ_K = Λ_K+δ|K|; then Σλ_K ≤ T²Λ_0+δ ≤ e^{2JB_2}δ. Let ℳ = {K : ∫_K|f|² > e^Bλ_K}, 𝒟 = the other h-clusters. ∫_𝒟|f|² ≤ e^{B+2JB_2}δ ≤ e^{2B}δ, so by Lemma 1 #ℳ ≥ T^{−2y_0}n ≥ T^{−θ_1}N(h).

*Most clusters of ℳ are good.* For a D-cell V let n_V = |(S∩3V)_h|/h. Then Σ_Vn_V ≤ 5N(h).
(a) Σ_K(|hull K|+h) = hN(h); so at most T^{−2θ_1}N(h) clusters have |hull K| > hT^{2θ_1}.
(b) If |hull K| ≤ hT^{2θ_1} and the centre of K is in V, then K ⊂ 3V; so V contains at most n_V such centres, and V or a neighbour meets S. There are at most 6N(D) such V. Those with n_V ≤ T^{6θ_1/η} contain together at most 6N(D)T^{6θ_1/η} ≤ 6nT^{−1/1024+6θ_1/η} ≤ T^{−2θ_1}N(h) such centres (note θ_1/η ≤ 3·10^{−9}).
(c) In the V with n_V > T^{6θ_1/η} there are at most CΣn_V^{1−η/2} ≤ CT^{−3θ_1}N(h) exceptional clusters.
All other clusters have |hull K| ≤ hT^{2θ_1} ≤ hn_K^η, and (Count) applies to them. So at least ½T^{−θ_1}N(h) clusters of ℳ are good; call the set of them ℳ_g.

*Counting.* For K ∈ ℳ_g let m_K = log(∫_K|f|²/λ_K) > B. By (1.4) ∫_K|f|² ≤ 2T|K|, and λ_K ≥ δ|K|; so m_K ≤ log(2T/δ) ≤ 3C_0T. Since C(log T)² ≤ B/2 ≤ m_K/2, (Count) gives m_K ≤ 2C|K|·G_K, where G_K is the infimum over Z of |Z|+|(Σ_J)_{k_1/D}∖Z|n_K^{1−c}. Let G_* = max G_K = G_{K_*} and n_* = n_{K_*} ≤ 3D/h+1 ≤ 4T^{y_2}. Lemma 2 with B_3 = B, B_0 = 2JB_2 ≤ B and G = 2CG_* gives ½T^{−θ_1}N(h) ≤ C(log T)(G_*/T+1). As N(h) ≥ n > T^{1/32}, the term 1 may be omitted. Since k_1/D = L_{i_2}:
 (4.1) |Z|+|(Σ_J)_{L_{i_2}}∖Z|·n_*^{1−c} ≥ G_* ≥ T^{1−θ_1}N(h)/(C log T) for every union Z of cells Q.

## 5. Rich cells

Let t_Q = |(Σ_J)_{L_{i_2}}∩Q|/|Q| and take for Z the union of the Q with t_Qn_*^{1−c} ≥ 1. Then (4.1) says Σ_Q|Q|min(1,t_Qn_*^{1−c}) ≥ G_*. If t_Q > 0, then Q or a neighbour meets Σ; by (1.1), (1.2) and k ≤ k_1 there are at most 6N_Σ(k_1/h) ≤ 6𝖬|S_h| such cells, of total length ≤ 6𝖬k_1N(h). The cells with t_Qn_*^{1−c} < T^{−2θ_1} contribute at most T^{−2θ_1}·6𝖬k_1N(h) ≤ G_*/2. So the set 𝒬_1 of the Q with t_Qn_*^{1−c} ≥ T^{−2θ_1} satisfies #𝒬_1 ≥ hG_*/(2k_1) ≥ T^{−2θ_1}|S_h|, and
 (5.1) |(Σ_J)_{L_{i_2}}∩Q| ≥ ¼T^{−2θ_1−(1−c)y_2}|Q| for Q ∈ 𝒬_1.
On the other hand, by (1.1), (1.2), (2.1)
 Σ_Q|(Σ∩Q)_{L_m}| ≤ 3|Σ_{L_m}| ≤ 3(k_1/k)|Σ_{k/(hT^{1/2})}| ≤ 3k_1𝖬N(hT^{1/2}) ≤ 3k_1𝖬N(h)T^{−1/32}.
So all cells Q except at most 3𝖬T^{−3θ_1}|S_h| satisfy
 (5.2) |(Σ∩Q)_{L_m}| ≤ T^{−1/32+3θ_1}|Q|.
Let 𝒬_2 be the set of the Q ∈ 𝒬_1 such that (5.2) holds for all cells that are at most s_*+1 cells away from Q. For large T #𝒬_2 ≥ ½#𝒬_1.

## 6. Choice of j, s, i; many good clusters of Σ_j

For Q ∈ 𝒬_2, 1 ≤ s ≤ s_*+1 let W_s = W_s(Q) be the union of the cells that are at most s cells away from Q, and R^{(j)}_i(s) = N_{Σ_j∩W_s}(L_i), i_2 ≤ i ≤ m. It is non-decreasing in s and i, non-increasing in j. By (5.1)
 (6.1) ¼T^{cy_2−2θ_1} ≤ R^{(J)}_{i_2}(1) ≤ R^{(j)}_i(s) ≤ (2s+2)T^{1/2} ≤ T.
*Choice of j.* Call j < J bad for Q if R^{(j+1)}_i(s) < (1−T^{−2τ})R^{(j)}_i(s) for some i, s. By (6.1) each pair (i,s) makes at most T^{2τ}log T numbers j bad; so at most CT^{2τ}log T ≤ J/2 are bad for Q. Hence there is one j that is not bad for all Q in a set 𝒬_3 ⊂ 𝒬_2 with #𝒬_3 ≥ ½#𝒬_2. We fix it and write R_i(s) for R^{(j)}_i(s).
*Choice of s.* For Q ∈ 𝒬_3 there is s ≤ s_* with
 (6.2) R_i(s+1) ≤ T^τR_i(s) for all i.
Otherwise Σ_i log(R_i(s_*+1)/R_i(1)) ≥ s_*τ log T ≥ (m+2)log T, against (6.1).
*Choice of i.* Let X = Σ_j∩W_s and ν_i = the number of components of X_{L_i}. Then |X_{L_{i−1}}| ≤ |X_{L_i}|+ν_iL_{i−1}. If ν_i ≤ ½R_{i−1}(s) for all i with i_2 < i ≤ m, then |X_{L_i}| ≥ ½|X_{L_{i−1}}| for all these i, and by (5.1), (5.2)
 2^{−m}·¼T^{−2θ_1−(1−c)y_2}|Q| ≤ |X_{L_m}| ≤ (2s_*+1)T^{−1/32+3θ_1}|Q|.
This is false for large T, because y_2+5θ_1 < 1/32. So there is an i ∈ (i_2,m] with ν_i > ½R_{i−1}(s). As |X_{L_i}| ≤ |X_{L_{i−1}}|, we have R_{i−1}(s) ≥ T^{−τ}R_i(s), and
 (6.3) ν_i ≥ ½T^{−τ}R_i(s).
*Good clusters.* All components of X_{L_i} except the first and the last one belong to L_i-clusters K ⊂ W_s of Σ_j. We discard
(a) the components longer than T^{3τ}L_i: at most T^{−3τ}R_i(s), as the sum of all lengths is R_i(s)L_i;
(b) the components that do not meet Σ_{j+1}: they have lengths ≥ L_i and are disjoint from (Σ_{j+1}∩W_s)_{L_i}, so there are at most R^{(j)}_i(s)−R^{(j+1)}_i(s) ≤ T^{−2τ}R_i(s) of them.
At least ¼T^{−τ}R_i(s) clusters remain. So some cell Q′ ⊂ W_s contains the centres of at least c_5T^{−τ}R_i(s) of them, c_5 = 1/(4(2s_*+1)). Let n_{Q′} = |(Σ_j∩3Q′)_{L_i}|/L_i. These clusters are shorter than |Q|, so they lie in 3Q′ ⊂ W_{s+1}, and
 (6.4) c_5T^{−τ}R_i(s) ≤ n_{Q′} ≤ R_i(s+1) ≤ T^τR_i(s).
By (6.1) n_{Q′} ≥ T^{c_3/2}; so their hulls are ≤ T^{3τ}L_i ≤ L_in_{Q′}^η, as 3τ ≤ ηc_3/2. The number of clusters with centre in Q′ that are exceptional in (Count) for Σ_j is at most Cn_{Q′}^{1−η/2} ≤ CT^{τ−ηc_3/4}R_i(s) ≤ ½c_5T^{−τ}R_i(s), as 2τ < ηc_3/4. Hence
 (6.5) at least ½c_5T^{−τ}R_i(s) of the L_i-clusters of Σ_j with centre in Q′ meet Σ_{j+1} and are good for (Count).

## 7. The clusters of Σ_j; end of the proof

There are ≤ C pairs (s,i), and ≤ C log T dyadic values for R_i(s). A cell Q′ belongs to at most 2s_*+1 cells Q. So there are fixed i and R, and a set 𝒬′ of q ≥ T^{−4θ_1}|S_h| different cells Q′, each with a family 𝒦(Q′) of at least ½c_5T^{−τ}R clusters as in (6.5), n_{Q′} ≤ 2T^τR. By (6.1) R ≥ ⅛T^{cy_2−2θ_1} ≥ T^{c_3}.
We use (Count) with exchanged roles for the pair (S,Σ_j), base length L_i, the grid of the Q as windows (|Q|/L_i = T^{iτ} ∈ [T^{1/64},T^{1/2}]), S′ = S, g = f^1_{Σ_j}, Z = ∅. The function on the x-line that belongs to g is f−u with û = f^1_{ℝ∖Σ_j}; off S it is −u, so Λ_0 ≤ Te^{jB_2}δ by (2.2). As k_1/|Q| = h, for K ∈ 𝒦(Q′)
 (7.1) log(∫_K|f^|²/Λ_K) ≤ C|K||S_h|n_{Q′}^{1−c}+C(log T)².
Let λ_K = Λ_K+δ|K|/T, so Σλ_K ≤ T²Λ_0+δ ≤ T⁴e^{jB_2}δ. For at least half of the Q′ ∈ 𝒬′ all λ_K, K ∈ 𝒦(Q′), are ≤ 2T⁴e^{jB_2}δ/q ≤ T⁵e^{jB_2}δ_1. Let 𝒦 be the union of these 𝒦(Q′).
A cluster K ∈ 𝒦 meets Σ_{j+1}, so it contains an L_m-cluster K_0 of Σ with ∫_{K_0}|f^|² ≥ e^{(j+1)B_2}δ_1 [K_0 ⊂ Σ_{j+1} ⊂ Σ_j, and (K_0)_{L_m} is an interval, so K_0 is contained in one L_i-cluster of Σ_j]. Hence m_K = log(∫_K|f^|²/λ_K) ≥ B_2−5log T ≥ B_2/2 =: B_3. As ∫_K|f^|² ≤ |K|, m_K ≤ log(T/δ) ≤ 3C_0T. Since C(log T)² ≤ B_3/2, (7.1) gives m_K ≤ G|K| with G = C|S_h|(T^τR)^{1−c}. All K are unions of grid cells of Σ. Lemma 2 for Σ with B_0 = jB_2+4log T (so 1+B_0/B_3 ≤ 5J) gives
 ¼c_5qT^{−τ}R ≤ #𝒦 ≤ C(log T)(JG+1) ≤ C(log T)T^{4τ}|S_h|R^{1−c}.
With q ≥ T^{−4θ_1}|S_h| we get T^{cc_3} ≤ R^c ≤ C(log T)T^{4θ_1+5τ}. But 4θ_1+5τ ≤ 13y_0 < c²/1000 < cc_3 = c²/128: a contradiction for T ≥ T_0. So (2.1) is false. ∎

## 8. Exchange of S and Σ; remarks

*Exchange.* S* = T^{−1}Σ, Σ* = −TS is a maximizer for the dilated, exchanged grids, |S*| = 1, |Σ*| = T, with the extremal function (1−δ)^{−1/2}T^{1/2}(f^1_Σ)(T·). (N), (M), (T4), (Count) are given for both sets, so they hold for this pair (masses change by factors 1−δ; in Lemma 2 choose the half with the old masses). The Theorem for (S*,Σ*) is the statement for Σ.

*Where the hypotheses enter.* n_S(h) ≥ T^{−y_0}N(h): only for #ℳ ≥ T^{−θ_1}N(h). (2.1): y = y_0 in Lemma 1, y = 1/64 in 4(b), y = ½ in (5.2) and for n > T^{1/32}.

*Two points where a shorter proof would have a gap.* (i) (M) says nothing on sets 𝒦 with |𝒦| ≤ 1/(κT), and (Count) has the error C(log T)². So (M)+(Count) give no contradiction if most h-clusters have small mass and small total measure; "most clusters have |K| ≤ C/n" is not enough. Lemma 1 is needed (it uses maximality through (1.5)). (ii) In (7.1) n_K must not count the clusters of Σ of small mass. If they were counted, one would only get R ≤ T^{small}·n_Σ^{1−c}, which is no contradiction when such clusters are in the majority. This is why (Count) is used for (S,Σ_j).

*If (Count) is allowed for the maximizing pair only,* the proof above is complete under the further hypothesis that (Count), exchanged, also holds for the pairs (S,Σ_j), 0 ≤ j < J. I have no proof without it. These pairs belong to the same class of unions of grid cells and are almost maximizers: δ(S,Σ_j) ≤ Te^{jB_2}δ by (2.2), so E(S,Σ_j)−κ|S||Σ_j| ≥ E(S,Σ)−κT−jB_2−log T, and jB_2 ≤ T^{4τ} with an arbitrarily small τ.

*No refutation can be expected:* if E ≤ (π+ε)|S||Σ|+C(ε) holds for all sets, there are no maximizers with E ≥ κT, κ > π, and large T, and the block lemma is empty.

*Not checked:* (N), (M), (T4), (Count) themselves. No computation was used.
