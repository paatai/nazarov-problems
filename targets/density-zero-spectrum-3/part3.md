
## 5. Geometry of the copies

**Lemma 4.** *Let the parameters be as in Lemma 3 and Q″ = ∪_{0≤k<N}∪_{1≤|m|≤M}(I_{k,m}+[−1,1]). Then:*
- (i) Q″ ⊂ {x : 3Ω ≤ |x| ≤ 3T/w};
- (ii) *the 2NM intervals I_{k,m}+[−1,1] (0 ≤ k < N, 1 ≤ |m| ≤ M) are pairwise disjoint;*
- (iii) |Q″ ∩ W| ≤ 40|W|/T + 16 *for every interval W;*
- (iv) |Q″| ≤ 8NM ≤ 2Λ/T.

*Proof.* The interval I_{k,m}+[−1,1] is [c_{k,m}−2, c_{k,m}+2], where c_{k,m} = i_k+λ_km. For m ≥ 1, c_{k,m} = (Λm−Ω) + k(1+κm). For m ≤ −1, c_{k,m} = (−Λ|m|−Ω) − k(κ|m|−1).
For fixed m the centres lie in an interval of length (N−1)(1+κ|m|) ≤ N(1+κM) ≤ Λ/4: for m ≥ 1 in [Λm−Ω, Λm−Ω+Λ/4], for m ≤ −1 in [−Λ|m|−Ω−Λ/4, −Λ|m|−Ω]. Call this the m-th group. Consecutive centres of one group are at distance 1+κ|m| or κ|m|−1, hence at least T−1 ≥ 15.
(i) For every point of Q″ we have |x| ≥ Λ−Ω−2 ≥ 3Ω and |x| ≤ ΛM+Ω+Λ/4+2 ≤ 2ΛM. Moreover ΛM ≤ 2ATΛ = 2T/w, because M ≤ AT+1 ≤ 2AT.
(ii) Inside a group the centres are at distance ≥ 15 > 4. The thickened groups have length ≤ Λ/4+4. Thickened groups of the same sign are separated by gaps ≥ Λ−Λ/4−4 ≥ Λ/2. Groups of different signs are separated by (−3Ω, 3Ω).
(iii) Let |W| = R. By the separations in (ii), W meets at most 2(2R/Λ+1) thickened groups. Suppose W meets p intervals of the m-th group. Their centres lie in W+[−2,2] and are ≥ T−1 apart, so (p−1)(T−1) ≤ |W∩𝒢_m|+4, where 𝒢_m is the thickened group. Hence p ≤ |W∩𝒢_m|/(T−1)+2. Each interval has length 4, and the sets W∩𝒢_m are disjoint. Therefore
|Q″∩W| ≤ 4R/(T−1) + 8(4R/Λ+2) ≤ 8R/T + 32R/Λ + 16 ≤ 40R/T + 16,
since Λ ≥ T.
(iv) There are 2NM intervals of length 4, and Λ ≥ 4NκM = 4NTM. ∎

## 6. Proof of Theorem 1

**6.1 Choices.** Let r = 130 and F_0 = ψ. Then F_0 ∈ C_c^∞(−1,1), ‖F_0‖_1 = 1, F̂_0 = ψ̂ and F̂_0(0) = 1. Integration by parts gives |F̂_0(x)| ≤ K_0|x|^{−r} for x ≠ 0, with K_0 = ‖ψ^{(r)}‖_1. Put w_0 = 1 and θ_0 = 0. Let T_1 be large; how large is fixed in 6.3–6.7, depending only on r and the fixed functions. Put T_{j+1} = T_j^6 and a_j = 4^j.

**6.2 The recursion.** For s ≥ 1 and j ≥ s put v_{s,s−1} = δ_s/2 and v_{s,j} = δ_s(2−2^{s−j}), where δ_s = T_s^{−1/2}. Let 𝒞_s be the set of copy intervals I^{(s)}_{k,m} (0 ≤ k < N_s, 1 ≤ |m| ≤ M_s) of stage s, and
θ_j = Σ_{s=1}^{j}Σ_{I∈𝒞_s}Φ_{I; v_{s,j−1}, v_{s,j}}.

Stage j ≥ 1 is Lemma 3 with the following data:
- G = F_{j−1}, T′ = T_{j−1}+1 (T′ = 1 for j = 1), K = K_{j−1}, w_* = w_{j−1};
- θ = θ_{j−1}, δ_0 = 1 for j = 1 and δ_0 = δ_{j−1}/2 for j ≥ 2;
- T = T_j, a = a_j, θ′ = θ_j.

Its parameters are denoted Ω_j, N_j, δ_j = T_j^{−1/2}, κ_j = T_j, A_j, M_j, Λ_j, w_j, and its pulse trains P_{j,k}. Put F_j = F_{j−1} − Σ_kP_{j,k}, K_j = K_{j−1} + CT_j‖ê_{j−1}‖_1 (the constant of Lemma 3(c)), and ê_j = F̂_j(1−θ_j).

*The hypotheses of Lemma 3 hold at every stage.*
- F_{j−1} ∈ C_c^∞ vanishes off [−T_{j−1}−1, T_{j−1}+1], by Lemma 3(a) at stage j−1.
- |F̂_{j−1}(x)| ≤ K_{j−1}(w_{j−1}|x|)^{−r}, by Lemma 3(c).
- T_j = T_{j−1}^6 ≥ max(4T_{j−1}+4, 16).
- *Cut-offs.* Let H_s = {x : 3Ω_s ≤ |x| ≤ 3T_s/w_s}. By Lemma 4(i), Q″_s ⊂ H_s. Since Ω_{s+1} ≥ T_{s+1}/w_s > T_s/w_s, the sets H_s are pairwise disjoint and lie further from 0 as s grows. The support of Φ_{I;v_{s,j−1},v_{s,j}} lies in I+(−2δ_s,2δ_s) ⊂ I+[−1,1] ⊂ Q″_s. By Lemma 4(ii) and the disjointness of the H_s, the summands of θ_j have pairwise disjoint supports. So θ_j ∈ C^∞ and 0 ≤ θ_j ≤ 1.
- The summand of (s, I) in θ_j equals 1 on I+[−v_{s,j−1}, v_{s,j−1}]. This set contains the support of the same summand in θ_{j−1}. So θ_j = 1 on supp θ_{j−1}. Since v_{j,j−1} = δ_j/2, θ_j = 1 on I+[−δ_j/2,δ_j/2] for I ∈ 𝒞_j. So θ_j is admissible as θ′.
- The transition widths of θ_{j−1} are v_{s,j−1}−v_{s,j−2}. They equal δ_s2^{s−j+1} for s < j−1 and δ_{j−1}/2 for s = j−1. All of them are ≥ δ_{j−1}/2. Indeed, for s < j−1, 2^{j−1−s} ≤ 4^{6^{j−1−s}−1} ≤ T_s^{(6^{j−1−s}−1)/2} = (T_{j−1}/T_s)^{1/2}, since T_s ≥ 16. Hence |θ_{j−1}^{(q)}| ≤ C_q(δ_{j−1}/2)^{−q}, the hypothesis of Lemma 3 with δ_0 = δ_{j−1}/2.
- In addition, supp θ_j ⊂ Q := ∪_{s≥1}Q″_s for every j. (6.0)

**6.3 Sizes.** Put ε_j = ‖ê_j‖_1 + ‖ê_j‖_∞; note ê_0 = ψ̂. For T_1 large we show by induction:
- (I1) 1/w_j ≤ T_j^{16} and N_j ≤ T_j^4 for j ≥ 1;
- (I2) K_j ≤ L and ‖F_j‖_1 ≤ L for j ≥ 0, where L = K_0 + 1 + (C+2)T_1ε_0;
- (I3) ε_j ≤ T_j^{−40} for j ≥ 1.

(I1) By Lemma 3(e), N_1 ≤ 3T_1 ≤ T_1^4 and 1/w_1 ≤ 10·16·27·T_1^7 ≤ T_1^{16}. For j ≥ 2, (I1) at stage j−1 gives N_j ≤ 3T_j/w_{j−1} ≤ 3T_jT_{j−1}^{16} = 3T_j^{1+8/3} ≤ T_j^4. Then 1/w_j ≤ 10·16^j·N_j³T_j⁴ ≤ 270·16^jT_j^{15} ≤ T_j^{16}, because T_j ≥ T_1^j ≥ 270·16^j if T_1 ≥ 4320.
(I2) By Lemma 3(b),(c), K_j ≤ K_{j−1} + CT_jε_{j−1} and ‖F_j‖_1 ≤ ‖F_{j−1}‖_1 + 2T_jε_{j−1}. The increments are ≤ (C+2)T_1ε_0 for j = 1. For j ≥ 2 they are ≤ (C+2)T_jT_{j−1}^{−40} = (C+2)T_{j−1}^{−34}, whose sum is ≤ 1 for T_1 large.
(I3) Lemma 3(d) at stage j gives
ε_j ≤ C(1+1/w_j)[N_j(K_{j−1} + δ_0^{−r}‖F_{j−1}‖_1)T_j^{1−r} + ε_{j−1}T_j^{1−r/2}].
- j = 1: δ_0 = 1, so ε_1 ≤ C·2T_1^{16}[3T_1(K_0+1)T_1^{1−r} + ε_0T_1^{1−r/2}] ≤ C′T_1^{17−r/2} = C′T_1^{−48} ≤ T_1^{−40}.
- j ≥ 2: δ_0^{−r} = 2^rT_{j−1}^{r/2} = 2^rT_j^{r/12}, so
ε_j ≤ C·2T_j^{16}[T_j^4·2^{r+1}L·T_j^{r/12+1−r} + T_{j−1}^{−40}T_j^{1−r/2}] ≤ C′L(T_j^{21−11r/12} + T_j^{17−r/2}) ≤ 2C′LT_j^{−48}.
This is ≤ T_j^{−40}, because L ≤ CT_1 and T_j ≥ T_1^6. Here C′ depends only on r and the fixed functions.

**6.4 Convergence.** By Lemma 3(b), Σ_k‖P_{j,k}‖_1 ≤ 2T_jε_{j−1}. This is ≤ 2T_{j−1}^{−34} for j ≥ 2. Also Σ_k‖P_{j,k}‖_∞ ≤ 2A_j‖ψ‖_∞ε_{j−1}. Since A_j = 4^jN_jT_j ≤ 4^jT_j^5, this is ≤ 2‖ψ‖_∞4^jT_{j−1}^{−10} for j ≥ 2. So F_j converges in L¹(ℝ) and uniformly to a function F ∈ L¹ ∩ L^∞.

**6.5 Support.** Let S = [−1,1] ∪ ∪_{j,k}{P_{j,k} ≠ 0}. By Lemma 3(a), |S| ≤ 2 + Σ_j 3/4^j = 3. Every F_j vanishes off S, and a subsequence converges almost everywhere. So F = 0 a.e. on ℝ∖S.

**6.6 Spectrum.** Every Q″_s is a finite union of compact intervals contained in H_s, and inf{|x| : x ∈ H_s} = 3Ω_s → ∞. So every bounded set meets only finitely many Q″_s, and Q is closed. Let x ∉ Q. By (6.0), θ_j(x) = 0, so F̂_j(x) = ê_j(x) and |F̂_j(x)| ≤ ε_j → 0. Since F_j → F in L¹, F̂_j(x) → F̂(x). Thus F̂ = 0 off the closed set Q, and spec F ⊂ Q. In particular spec F ∩ (−3Ω_1, 3Ω_1) = ∅.

*D*(Q) = 0.* Fix η ∈ (0,1) and s_0 with 40/T_{s_0} ≤ η. Let W be an interval of length R ≥ 1. The sets H_s^+ = H_s ∩ [0,∞) are disjoint intervals, ordered by s and each of length ≥ Λ_s. Those with s ≥ s_0 that meet W have consecutive indices s_a ≤ s ≤ s_b, and H_s^+ ⊂ W for s_a < s < s_b. For such middle s, Lemma 4(iv) gives |Q″_s| ≤ 2Λ_s/T_s ≤ η|H_s^+|, and the sum of these terms is ≤ ηR. For s ∈ {s_a, s_b}, Lemma 4(iii) gives |Q″_s ∩ W| ≤ 40R/T_s + 16 ≤ ηR + 16. Treat W ∩ (−∞,0] in the same way. Put c(η) = Σ_{s<s_0}|Q″_s| < ∞. Then
|Q ∩ W| ≤ c(η) + 2(ηR + 2(ηR+16)) = c(η) + 6ηR + 64.
So sup_x|Q∩(x−R,x+R)|/(2R) ≤ 3η + (c(η)+64)/(2R), hence D*(Q) ≤ 3η for every η, and D*(spec F) ≤ D*(Q) = 0.

**6.7 F ≢ 0.** At stage 1, ê_0 = F̂_0 = ψ̂, and the piece with i_{k_0} = 0 (k_0 = Ω_1) has ĝ_{1,k_0}(y) = ψ̂(y)χ(y)/ψ̂(w_1y). Let x_0 = λ_{1,k_0}, the centre of I^{(1)}_{k_0,1}. In F̂_1(x_0) = ψ̂(x_0) − Σ_kψ̂(w_1x_0)Σ_mĤ_{1,k}(x_0−λ_{1,k}m) the term k = k_0, m = 1 equals
ψ̂(w_1x_0)(ĝ_{1,k_0}(0) + D_{k_0}(0)) = ψ̂(w_1x_0)(1 + D_{k_0}(0)).
Here ψ̂(w_1x_0) ≥ ½, because w_1x_0 ≤ 2/A_1 ≤ 1, and |D_{k_0}(0)| ≤ CT_1^{1−r} (Step 3 of Lemma 3).
The other terms: x_0 is at distance ≥ T_1/2 from every other copy interval I^{(1)}_{k,m} with m ≠ 0 (centres of one group are ≥ T_1−1 apart, groups are ≥ Λ_1/2 apart), and at distance ≥ Λ_1−Ω_1−1 ≥ T_1/2 from every [i_k−1,i_k+1]. As in (4.3)–(4.4), their sum is ≤ C‖ψ̂‖_1T_1(T_1²/2)^{−r} + C‖ψ̂‖_1T_1^{1−r} ≤ CT_1^{1−r}. Also |ψ̂(x_0)| ≤ K_0Λ_1^{−r}.
Hence |F̂_1(x_0)| ≥ ¼ for T_1 large. And |F̂(x_0)−F̂_1(x_0)| ≤ Σ_{j≥2}‖F_j−F_{j−1}‖_1 ≤ Σ_{j≥2}2T_{j−1}^{−34} ≤ ⅛, so F̂(x_0) ≠ 0.

**6.8 Real-valued examples.** F̄ vanishes off S and its transform is \overline{F̂(−·)}, so spec F̄ = −spec F. Thus Re F and Im F vanish off S, and their spectra lie in Q ∪ (−Q). Upper Banach density is subadditive, so D*(Q ∪ (−Q)) ≤ 2D*(Q) = 0. At least one of Re F, Im F is nonzero. The normalization with 2π only dilates the spectrum. ∎
