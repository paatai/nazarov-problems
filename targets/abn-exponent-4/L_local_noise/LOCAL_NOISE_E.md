Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/LOCAL_NOISE_E.md` (md5 ce055ef08ae12e033bd15b3796706f08). The fixes I1 to I8 of the hostile audit LN are carried out and marked [FIX LN-...]. Theorem E1 is not changed; a factor ½ in a remark, a misleading word and two sentences of Section 6 are corrected. [B] is `../D_bound/BOUND_FINAL_D.md`. Letters with two meanings (I9): M_n in Section 4 is not M = σ_2; L is the number of levels and in Section 4 the left part of F. See `../AUDIT.md`.

# N131, line E: a bound for the short clusters that does not depend on their number

Notation, definitions and tools as in one_set_D/BOUND_FINAL_D.md (called [B]). We repeat what is needed.

## 0. Definitions

e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. S, Σ are finite unions of bounded closed intervals. 𝓕(t) = 𝓕(t;S,Σ) is the class of all F ∈ PW_{tΣ} with |F| ≤ 1 on ℝ∖S, ∫_{ℝ∖S}|F|² ≤ 1, ‖F‖_2 ≤ C_1e^{C_1t} (C_1 from Lemma 4 of [B]). β is a *universal bound* for a union K of components of Σ if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every S; (κ,β) is an *admissible pair* of Σ if A_x(S,Σ) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every S. u_G is the Martin function of D_G = ℂ∖(ℝ∖G), u_G(z) = |Im z|+P[u_G](z), 0 ≤ u_G ≤ ½|G| on ℝ; P = Poisson integral in both half-planes. For z ∈ D_S let ω_z be the harmonic measure of D_S; on ℝ∖S it is absolutely continuous with respect to dx. X_S(x) = 1+(1/π)∫_Su_S(y)(x−y)^{−2}dy for x ∈ ℝ∖S.

**Clusters.** Σ = K_1∪…∪K_P, P ≥ 2, K_i unions of components of Σ with disjoint hulls. σ_i = length of the hull of K_i, dist = distance of the hulls. We number the clusters so that h := σ_1 ≥ M := σ_2 ≥ σ_3 ≥ … ≥ σ_P (ties in any order), and put for j ≥ 2
  **d_j = min_{i<j}dist(K_i,K_j)** (distance to the nearest longer cluster), X_j = dist(K_1,K_j) ≥ d_j.

## 1. Result

**Theorem E1.** (a) Let r = max_{j≥2}σ_j/d_j. Then
  β = ½(M(1+r)(M+rh))^{1/2}
is a universal bound for K_2∪…∪K_P, and (h−M,β) is an admissible pair of Σ.
(b) Let g > 0, c ≥ 0, 2 ≤ q ≤ P, cg ≤ M, and assume d_j ≥ g for 2 ≤ j ≤ q, σ_j ≤ c·min{d_j,g} for q < j ≤ P. Then the same holds with
  β = ½E·[log(1+M/g)+c−log(1+c)], E = ((g+M)(g+h))^{1/2}.

*Remarks.* The number of clusters does not enter. Short clusters may be arranged in any way: only the distance of each cluster to the nearest LONGER one counts. In (b) K_1,…,K_q have mutual distances ≥ g; "dust" with length/distance ratio at most c [FIX LN-I8: the text said "of relative density c"; the total measure of such dust can be close to that of the gap] costs only ½E(c−log(1+c)) ≤ ¼Ec² [FIX LN-I5: factor ½]. For P = 2 and c → 0 (b) is Theorem 1(b) of [B] with τ_* = M.

*Quoted from [B]:* **Lemma 5** (if sup{log|F_i(x)| : x ∈ ℝ, F ∈ 𝓕(t)} ≤ πt(β_S+o(1)) for t → ∞, and the same for Σ+[−η,η] with numbers β_{S,η} such that β_{S+[−η,η],η} → β_S for η → 0, then A_ξ(Σ,S) ≤ β_S uniformly for ξ ∈ K_i; bounds log|F(x)| ≤ πt(B_S(x)+o(1)), uniform in x ∈ S and continuous under S → S+[−η,η], give A_x(S,Σ) ≤ B_S(x)). **Lemma 6** (kernel K_ϱ: K_ϱ∗φ(x) is the mean of P[φ] over the disc |z−x| < ϱ; ∫K_ϱ = 1). **Lemma 8**: for Δ ≥ 0, s > 0: s|S|+∫_{ℝ∖S}min{s,½Δ(X_S−1)}dx ≤ (s(s+Δ))^{1/2}|S|. We write λ(ϱ) = 4ϱ/(3π) for the mean of |Im z| over |z−x| < ϱ, and Δ = h−M, e(x) = ½Δ(X_S(x)−1).

The bounds β in (a), (b) are linear in |S| and continuous under Σ → Σ+[−η,η] (all σ_i grow by 2η, the order is kept, all distances shrink by 2η). [FIX LN-I3: In (b) the numbers g and c have to be changed too. If q = P take g_η = g−2η, c_η = c. If q < P (so c > 0) let m_0 = min{g, d_j (j > q)}, θ = 2η/m_0, c_η = (c+θ)/(1−θ), g_η = min{g(1−θ), (M+2η)/c_η}. Then d_j−2η ≥ g−2η ≥ g_η for j ≤ q; c_ηg_η ≤ M+2η; and for j > q c_ηmin{d_j−2η,g_η} ≥ min{(c+θ)d_j,(c+θ)g,M+2η} ≥ σ_j+2η, because θd_j ≥ 2η, θg ≥ 2η. As cg ≤ M, g_η → g and c_η → c for η → 0, and β depends continuously on (g,c,h,M).] So by Lemma 5 it is enough to show, for fixed S and Σ,
 (1.1) limsup_{t→∞} sup{(πt)^{−1}log|F_i(x)| : F ∈ 𝓕(t), i ≥ 2, x ∈ ℝ} ≤ β|S|,
 (1.2) limsup_{t→∞} sup{(πt)^{−1}log|F_1(x)|−(h−M)u_S(x) : F ∈ 𝓕(t), x ∈ S} ≤ β|S|,
where F = ΣF_i, F_i the part with frequencies in tK_i.

## 2. Passage to the limit

**2.1. Localization.** *There is R_1 such that for every ε > 0, t ≥ t(ε), F ∈ 𝓕(t), all i and |x| ≥ R_1: |F_i(x)| ≤ e^{εt}.*
*Proof.* Let S_1 = S+(−1,1), w(x) = max_{i≥2}(log|F_i(x)|−½εt)^+, and let w̄ be equal to w on ℝ∖S_1, and on S_1 equal to the harmonic extension of w into S_1 plus πMt·u_{S_1}. By (4.8) of [B] for the first level (k = 1, W_0 = 0, r = ½, ε_1 = ½ε) and a small fixed ϱ we have K_ϱ∗w̄−w̄ ≥ −πλ(ϱ)t(ẽ−g_0)−C on {w̄ > 0}, where g_0 > 0 is the smallest distance of two clusters, ẽ ≥ 0 is bounded and ẽ(x) ≤ ¼g_0 for |x| ≥ R_2. Moreover w̄ ≤ C_4t. Choose φ ∈ C_c^∞(ℝ), 0 ≤ φ ≤ C_4, φ = C_4 on [−R_2,R_2], so flat that |K_ϱ∗φ−φ| ≤ ½πλ(ϱ)g_0 [K_ϱ∗φ−φ is bounded by λ(ϱ)·sup|∂_yP[φ]|, and ∂_yP[φ] → 0 uniformly if φ(x) = φ_0(x/N), N → ∞]. If sup(w̄−tφ) > 0, it is attained at some x_1, because w̄ is continuous and vanishes for large |x|; |x_1| > R_2 and w̄(x_1) > 0. There K_ϱ∗(w̄−tφ) ≤ w̄−tφ, so K_ϱ∗w̄−w̄ ≤ ½πλ(ϱ)g_0t, while it is ≥ ¾πλ(ϱ)g_0t−C; a contradiction for large t. So w̄ ≤ tφ, and w = 0 for |x| ≥ R_1, if φ = 0 for |x| ≥ R_1. [FIX LN-I2, R_1 does not depend on ε: For ϱ ≤ r/2 the factor (1−ϱ/r)^{−2} in ẽ is ≤ 4, so ẽ ≤ 4e off S_{3r}, where e belongs to S_1; choose R_2 with 4e ≤ ¼g_0 for |x| ≥ R_2, and φ with |∂_yP[φ]| ≤ ½πg_0. Then R_2, C_4, φ, R_1 depend only on S and Σ, and only t(ε) depends on ε and ϱ.] Outside S we have |F_1| ≤ 1+Σ_{i≥2}|F_i|, which gives the claim for i = 1. ∎

**2.2. Limit functions.** Let t_n → ∞, F^{(n)} ∈ 𝓕(t_n), and β_i^{(n)}(x) = (πt_n)^{−1}log^+|F_i^{(n)}(x)|. Let c_i be the centre of the hull of t_nK_i. The functions V_i^{(n)}(z) = (πt_n)^{−1}log^+|e(−c_iz)F_i^{(n)}(z)| are ≥ 0, subharmonic, V_i^{(n)} = β_i^{(n)} on ℝ, β_i^{(n)} ≤ C_4, and V_i^{(n)} ≤ P[β_i^{(n)}]+σ_i|Im z|. After passing to a subsequence V_i^{(n)} → V_i in L¹_loc(ℂ), V_i subharmonic (upper semicontinuous representative). Let β_i = V_i on ℝ. We use:
 (i) [FIX LN-I1; the text said "in L¹(ℝ)", which 2.1 does not give and which is not needed] β_i^{(n)} → β_i in L¹(−R,R) for every R and (subsequence) a.e. on ℝ; and sup_{|x|≥R_1}β_i^{(n)} → 0 by 2.1. Hence P[β_i^{(n)}] → P[β_i] boundedly and pointwise off ℝ, since for R ≥ R_1, y = Im z ≠ 0: |P[β_i^{(n)}−β_i](z)| ≤ (π|y|)^{−1}‖β_i^{(n)}−β_i‖_{L¹(−R,R)}+sup_{|x|≥R}β_i^{(n)}. These are the only uses of (i). [On a disc write V_i^{(n)} = ∫log|·−ζ|dν_n(ζ)+harmonic; the harmonic parts converge uniformly on smaller discs, ν_n → ν weakly, and ζ ↦ log|·−ζ| is a continuous map from the closed disc to L¹(−R,R). So the integrals converge in L¹(−R,R).]
 (ii) β_i is bounded, upper semicontinuous, β_i = 0 for |x| ≥ R_1 [FIX LN-I6: for all such x and not only for almost every x, since V_i(x) is the limit of its means over small discs and V_i ≤ P[β_i]+σ_i|Im z|; enlarge R_1 by 1]; V_i ≤ P[β_i]+σ_i|Im z| off ℝ.
 (iii) (Hartogs) limsup_n sup_Q(β_i^{(n)}−f) ≤ sup_Q(β_i−f) for compact Q ⊂ ℝ and continuous f.
 (iv) β_1 ≤ max_{i≥2}β_i a.e. on ℝ∖S, because |F^{(n)}| ≤ 1 there.
By (iii) and 2.1, (1.1) and (1.2) follow if we show for every such limit
 (2.1) β_i ≤ β|S| on ℝ for i ≥ 2, and β_1 ≤ β|S|+(h−M)u_S on S.

**2.3. The maximal clusters.** For x ∈ ℝ∖S let β(x) = max_iβ_i(x) and I(x) = {i : β_i(x) = β(x)}. For x with β(x) > 0, |I(x)| ≥ 2 (true for a.e. such x, see 3.3), let γ(x) be the minimum of the following numbers: dist(K_i,K_{i′}) for all i, i′ ∈ I(x) that are neighbours in the order of position within I(x); and, if 1 ∈ I(x), X_i−e(x) for i ∈ I(x), i ≥ 2. If i < i′ then dist(K_i,K_{i′}) ≥ d_{i′}. So there is j = j(x) ∈ I(x), j ≥ 2, with
 (2.2) γ(x) ≥ min{d_j, X_j−e(x)}.
I(x), γ(x), j(x) do not depend on any level; this is the point of the proof.

## 3. Levels

**3.1. Notation.** Let 0 = τ_0 < τ_1 < … < τ_L = M be a partition that contains all σ_i, i ≥ 2; 0 = ε_0 = ε_0′ < ε_1 < ε_1′ < … < ε_L′ small; δ > 0 small. W_0 = 0, U_0 = ℝ, and for k = 1,…,L
  A_k = {i ≥ 2 : σ_i ≥ τ_k}, b_i^k = (β_i−W_{k−1}−ε_k)^+ on ℝ for i ∈ A_k∪{1},
  α^k = max_{A_k∪{1}}b_i^k, w^k = max_{A_k}b_i^k, Z_k = {x ∈ ℝ : α^k(x) > 0},
  U_k ⊂ U_{k−1} a finite union of open intervals with pairwise disjoint closures contained in U_{k−1} [FIX LN-I4: otherwise ℝ∖U_k could have isolated points; cover the compact set below by finitely many intervals with closures in U_{k−1} and unite those whose closures meet] with {α^k ≥ ε_k′−ε_k}∪S ⊂ U_k, |U_k| ≤ |Z_k∪S|+δ,
  W_k(z) = W_{k−1}(z)+(τ_k−τ_{k−1})u_{U_k}(z).
So W_k is continuous on ℂ, W_k ≥ W_{k−1}, W_k is harmonic in D_{U_k}, and
 (3.1) W_k(z) = τ_k|Im z|+P[W_k](z) off ℝ.
*Induction hypotheses for k ≥ 2:*
 (3.2) β_i ≤ W_{k−1}+ε_{k−1}′ on ℝ for all i ≥ 2 with σ_i ≤ τ_{k−1};
 (3.3) β_i ≤ W_{k−1}+ε_{k−1}′ on ℝ∖U_{k−1} for all i ≥ 1.
U_k exists: α^k is upper semicontinuous with bounded support, so {α^k ≥ ε_k′−ε_k}∪S is compact; by (3.3) it is contained in the open set U_{k−1} (for S this holds by the choice of U_{k−1}). As W and ε increase and A_k decreases with k, Z_k ⊂ Z_{k−1}.

**3.2. The functions v_i^k** = (V_i−W_{k−1}−ε_k)^+, i ∈ A_k∪{1}. v_i^k = b_i^k on ℝ. *v_i^k is subharmonic in ℂ:* it is upper semicontinuous; in D_{U_{k−1}} it is subharmonic, and at the points of ℝ∖U_{k−1} it is 0 by (3.3), and v_i^k ≥ 0. By (ii) and (3.1)
 (3.4) v_i^k ≤ P[b_i^k]+(σ_i−τ_{k−1})|Im z| off ℝ.
*Maximum principle:* (MP) if v is subharmonic in ℂ, v ≤ C+σ|Im z|, and v ≤ φ a.e. on ℝ∖G with a bounded Borel function φ, G a finite union of intervals, then v(z) ≤ ∫φdω_z+σu_G(z) in D_G, where ω_z is the harmonic measure of D_G. [v is upper semicontinuous, so v−σu_G is at most the Perron solution for the boundary function v|_{ℝ∖G}, and ω_z is absolutely continuous on ℝ∖G.]

**3.3. Extension into S.** For x ∈ ℝ∖S put w̄^k = w^k; for x in the interior of S put w̄^k(x) = ∫w^kdω_x+(M−τ_{k−1})u_S(x), where ω_x is the harmonic measure of D_S. By (iv) and (3.2) α^k = w^k a.e. on ℝ∖S. (MP) and (3.4) give α^k ≤ ∫w^kdω_x+(h−τ_{k−1})u_S(x) on S, hence
 (3.5) b_i^k ≤ w̄^k (i ∈ A_k), b_1^k ≤ w̄^k+Δu_S a.e. on ℝ.
 (3.6) K_ϱ∗w̄^k−w̄^k ≥ −(M−τ_{k−1})λ(ϱ) a.e. on ℝ, for every ϱ > 0.
*Proof of (3.6).* Let V = P[w̄^k]+(M−τ_{k−1})|Im z| off ℝ, V = w̄^k on ℝ. Off ℝ V(z) = ∫w^kdω_z+(M−τ_{k−1})u_S(z) (in both half-planes both functions are harmonic with the same boundary values a.e., and their difference is bounded). So V is harmonic in D_S. Let v = max_{i∈A_k}v_i^k. By (MP) v ≤ V in D_S, and v = w^k = V on ℝ∖S. So at x ∈ ℝ∖S V(x) = v(x) is at most the mean value of v, hence of V, over small discs about x. At points of ℝ∖S that are not end points of S V is upper semicontinuous, since w^k is so on ℝ. V is bounded above near the end points of S. So, after a change of the values at the end points, V is subharmonic in ℂ. Take the mean over {|z−x| < ϱ}. ∎

*Two maximal clusters.* Let x_0 ∈ ℝ∖S with β_i^{(n)}(x_0) → β_i(x_0) for all i and β(x_0) > 0. As |ΣF_i^{(n)}(x_0)| ≤ 1, the largest of the numbers β_i^{(n)}(x_0) and the second largest one differ by O(1/t_n); so |I(x_0)| ≥ 2.

## 4. The balance at a point outside S

**Lemma E2.** *For a.e. x_0 ∈ ℝ∖S with α^k(x_0) > 0: liminf_{ϱ→0} λ(ϱ)^{−1}(K_ϱ∗w̄^k(x_0)−w̄^k(x_0)) ≥ γ(x_0)+τ_{k−1}.*

*Proof.* Take x_0 such that β_i^{(n)}(x_0) → β_i(x_0) for all i, x_0 is a Lebesgue point (with the right value) of w̄^k, u_S and all b_i^k, (3.5) holds at x_0, and α^k(x_0) = w^k(x_0) = w̄^k(x_0). Put η = ½(ε_k−ε_{k−1}′) > 0, τ = τ_{k−1}, I = I(x_0), m = |I| ≥ 2. Since α^k(x_0) > 0, (3.2) gives I ⊂ A_k∪{1}, and β(x_0) = α^k(x_0)+W_{k−1}(x_0)+ε_k. For i ∈ I b_i^k(x_0) = w̄^k(x_0), for the other i ∈ A_k∪{1} b_i^k(x_0) < w̄^k(x_0).

*Step 1 (the cut).* Let i_1,…,i_m be the elements of I in the order of position, L_l = F_{i_1}^{(n)}+…+F_{i_l}^{(n)}, M_n = max_ilog|F_i^{(n)}(x_0)|. We have |L_m(x_0)| ≤ 1+Σ_{i∉I}|F_i^{(n)}(x_0)| < ½e^{M_n} for large n; and L_l−L_{l−1} = F_{i_l}^{(n)}; so |L_l(x_0)| ≥ ½e^{M_n} for some 1 ≤ l ≤ m−1. Pass to a subsequence with fixed l. Let ζ be a point between the hulls of K_{i_l} and K_{i_{l+1}} (end points allowed) that is not an interior point of a hull, d_i^* = distance of ζ to the hull of K_i, L = the sum of all F_i^{(n)} with K_i to the left of ζ, R = F^{(n)}−L. Then |L(x_0)| ≥ ¼e^{M_n} for large n. For K_i, K_{i′} on different sides of ζ dist(K_i,K_{i′}) = d_i^*+d_{i′}^*.

*Step 2 (a holomorphic function).* Let 0 < 4ϱ < dist(x_0,S), D = {|z−x_0| < ϱ}, J = (x_0−2ϱ,x_0+2ϱ), H(z) = e(−ζt_nz)R(z) for Im z > 0, H(z) = −e(−ζt_nz)L(z) for Im z < 0, Φ(z) = (2πi)^{−1}∫_Je(−ζt_ns)F^{(n)}(s)(s−z)^{−1}ds. As in [B], 4.4: H−Φ is holomorphic in D, |Φ| ≤ C_2t_n in D (also for the boundary values on ℝ). Let
  q_n = ((πt_n)^{−1}log|H−Φ|−W_{k−1}−½(ε_k+ε_{k−1}′))^+ in D.
For large n q_n is subharmonic in D: this is clear in D∩D_{U_{k−1}}, and on the compact set Q = D̄∩ℝ∖U_{k−1} we have |H−Φ| ≤ Σ_i|F_i^{(n)}|+C_2t_n, where by (iii) and (3.3) limsup_n sup_Q(β_i^{(n)}−W_{k−1}) ≤ ε_{k−1}′ < ½(ε_k+ε_{k−1}′); so q_n = 0 on Q for large n.
At the centre: q_n(x_0) ≥ (πt_n)^{−1}(M_n−log 8)−W_{k−1}(x_0)−½(ε_k+ε_{k−1}′) → α^k(x_0)+η.

*Step 3 (upper bound).* Let D_+ = D∩{Im z > 0}. For K_i to the right of ζ and z ∈ D_+ (πt_n)^{−1}log|e(−ζt_nz)F_i^{(n)}(z)| ≤ P[β_i^{(n)}](z)−2d_i^*|Im z|. Let n → ∞; by (i) P[β_i^{(n)}] → P[β_i] boundedly on D_+. By (3.1) P[β_i]−W_{k−1} = P[β_i−W_{k−1}]−τ|Im z|, and β_i−W_{k−1} ≤ b_i^k+ε_k on ℝ for i ∈ A_k∪{1}, ≤ ε_{k−1}′ for the other i. Therefore limsup q_n ≤ q_+ on D_+, where
  q_+(z) = max_i[P[b_i^k](z)−(2d_i^*+τ)|Im z|+η]^+, i ∈ A_k∪{1}, K_i to the right of ζ.
The same holds on D_− with the clusters to the left. By the mean value property (dominated convergence)
 (4.1) α^k(x_0)+η ≤ ½mean_{D_+}q_++½mean_{D_−}q_−.

*Step 4 (only the maximal clusters count).* Let s_+ be the maximum of the numbers −(2d_i^*+τ), i ∈ I∖{1}, K_i right of ζ, and, if 1 ∈ I and K_1 lies right of ζ, of 2e(x_0)−(2d_1^*+τ); s_− is defined in the same way on the left. Claim:
 (4.2) mean_{D_±}q_± ≤ mean_{D_±}(P[w̄^k]+s_±|Im z|)+η+o(ϱ), ϱ → 0.
Since P[w̄^k] ≥ 0 and η > 0, P[w̄^k]+s_+|Im z|+η > 0 in D_+ for small ϱ; so it is enough to compare the terms without the positive part. For i ∈ I∖{1} b_i^k ≤ w̄^k. For i = 1 ∈ I b_1^k ≤ w̄^k+Δu_S and for z ∈ D ΔP[u_S](z) = Δ(|Im z|/π)∫_Su_S(s)|s−z|^{−2}ds ≤ (2e(x_0)+o(1))|Im z|. Let i ∉ I, f = w̄^k+Δu_S1_{i=1}−b_i^k ≥ 0 a.e.; f has at its Lebesgue point x_0 a value 2κ > 0, so B = {f < κ} has density 0 at x_0. If P[1_B](z) ≤ ½, then P[f](z) ≥ ½κ, and for small ϱ P[b_i^k](z)−(2d_i^*+τ)|Im z| ≤ P[w̄^k](z)+ΔP[u_S](z)−½κ ≤ P[w̄^k](z)+s_+|Im z|. The set of the other z ∈ D has the area o(ϱ²): choose N such that the part of B outside J_N = (x_0−Nϱ,x_0+Nϱ) contributes at most ¼ to P[1_B] in D; then P[1_{B∩J_N}] > ¼ at these z, and ∫_DP[1_{B∩J_N}]dA ≤ 2ϱ|B∩J_N| = o(ϱ²). There P[b_i^k]−(2d_i^*+τ)|Im z| ≤ P[w̄^k]+Cϱ. So these z change the mean value by o(ϱ). This proves (4.2).

*Step 5.* The mean of P[w̄^k] over D is K_ϱ∗w̄^k(x_0), that of |Im z| is λ(ϱ), over D_+ and over D_− too. So w̄^k(x_0) = α^k(x_0) ≤ K_ϱ∗w̄^k(x_0)+½(s_++s_−)λ(ϱ)+o(ϱ). If K_1 with 1 ∈ I lies right of ζ, then i_l ≠ 1 and ½(s_++s_−) is at most the maximum of −(dist(K_{i_l},K_{i_{l+1}})+τ) (only if i_{l+1} ≠ 1) and e(x_0)−(dist(K_1,K_{i_l})+τ); similarly on the left, and without the second term if 1 ∉ I. In all cases ½(s_++s_−) ≤ −(γ(x_0)+τ). ∎

## 5. The budgets and the bound for β_i

**5.1.** *For k = 1,…,L*
 (5.1) ∫_{Z_k∖S}(τ_{k−1}+max{γ(x),−M})dx ≤ (M−τ_{k−1})|S|.
*Proof.* w̄^k is bounded with compact support, so ∫(K_ϱ∗w̄^k−w̄^k)dx = 0. Outside Z_k∪S w̄^k = 0 a.e., and the integrand is ≥ 0. Divide by λ(ϱ), use (3.6) and Fatou's lemma on the set Z_k∪S of finite measure, Lemma E2 on Z_k∖S and (3.6) again: ∫_{Z_k∖S}max{γ+τ_{k−1},−(M−τ_{k−1})}dx−(M−τ_{k−1})|S| ≤ 0. ∎

**5.2. Induction.** Let i ∈ A_k∪{1}. On ℝ∖U_k b_i^k ≤ ε_k′−ε_k, that is, β_i ≤ W_{k−1}+ε_k′ ≤ W_k+ε_k′; for the other i (3.2) gives the same. This is (3.3) for k+1. If i ≥ 2 and σ_i = τ_k, then by (3.4) and (MP) (G = U_k) b_i^k ≤ ε_k′−ε_k+(τ_k−τ_{k−1})u_{U_k} on ℝ (at the points of ℝ∖U_k this is clear), so β_i ≤ W_k+ε_k′; for σ_i ≤ τ_{k−1} use (3.2). This is (3.2) for k+1. After the last step, for i ≥ 2,
 (5.2) β_i ≤ sup_ℝW_L+ε_L′ ≤ ½Σ_{k≤L}(τ_k−τ_{k−1})|U_k|+ε_L′ ≤ ½(M|S|+∫_{ℝ∖S}T(x)dx+Mδ)+ε_L′,
 T(x) := Σ_{k : x∈Z_k}(τ_k−τ_{k−1}) = τ_{k(x)}, k(x) = max{k : x ∈ Z_k} (T(x) = 0 if x ∉ Z_1).
*For a.e. x ∈ Z_1∖S: T(x) ≤ σ_i for every i ∈ I(x), i ≥ 2.* [As α^{k(x)}(x) > 0, (3.2) shows I(x) ⊂ A_{k(x)}∪{1}, so σ_i ≥ τ_{k(x)}.] In particular
 (5.3) T(x) ≤ σ_j, and γ(x) ≥ min{d_j, X_j−e(x)}, with j = j(x) from (2.2).

**5.3. Weights.** Let m_1,…,m_L ≥ 0. Multiply (5.1) by m_k and add. With γ̂ = max{γ,−M}
 (5.4) ∫_{Z_1∖S}Σ_{k≤k(x)}m_k(τ_{k−1}+γ̂(x))dx ≤ |S|Σ_km_k(M−τ_{k−1}).

**5.4. Case (a).** Let m_1 = r, m_k = 0 for k ≥ 2. Let x ∈ Z_1∖S, j = j(x). If d_j ≤ X_j−e(x), then rγ̂(x) ≥ rd_j ≥ σ_j ≥ T(x). Otherwise γ̂ ≥ max{X_j−e,−M}, and T−rγ̂ ≤ min{σ_j−rX_j+re, σ_j+rM} ≤ min{re,(1+r)M}, because rX_j ≥ rd_j ≥ σ_j and σ_j ≤ M. So with s = (1+r)M/r, by (5.4) and Lemma 8,
 M|S|+∫_{ℝ∖S}T dx ≤ M|S|+rM|S|+r∫_{ℝ∖S}min{e,s}dx ≤ |S|(M+rM−rs+r(s(s+Δ))^{1/2}) = |S|(rs(rs+rΔ))^{1/2} = |S|(M(1+r)(M+rh))^{1/2}.
Let δ → 0, ε_L′ → 0 in (5.2). This is (2.1) for i ≥ 2.

**5.5. Case (b).** Let μ be the measure on [0,M) with an atom c at 0 and the density (g+τ)^{−1} on (cg,M), and m_k = μ([τ_{k−1},τ_k)). Let x ∈ Z_1∖S, j = j(x), T = T(x), d = g if j ≤ q, d = min{d_j,g} if j > q; so d ≤ d_j ≤ X_j, d ≤ g. We have
 (5.5) T ≤ Σ_{k≤k(x)}m_k(τ_{k−1}+d)+ϑ, ϑ := μ([0,M))·max_k(τ_k−τ_{k−1}).
[As τ_{k−1} ≥ τ−max(τ_k−τ_{k−1}) for τ < τ_k, the sum plus ϑ is ≥ ∫_{[0,T)}(τ+d)μ(dτ). For j > q this is ≥ cd ≥ σ_j ≥ T. For j ≤ q d = g and it is cg+(T−cg)^+ ≥ T.] Put N = μ([0,M)) = c+log((g+M)/(g+cg)). By (5.3) γ̂ ≥ max{min{d,X_j−e},−M}, so d−γ̂ ≤ min{(d−X_j+e)^+,M+d} ≤ min{e,M+g}, and by (5.5)
  T ≤ Σ_{k≤k(x)}m_k(τ_{k−1}+γ̂)+N·min{e(x),M+g}+ϑ.
Integrate and use (5.4), Lemma 8 with s = M+g (s+Δ = h+g), and Σm_k(M−τ_{k−1}) ≤ ∫(M−τ)μ(dτ)+ϑ:
  M|S|+∫T dx ≤ |S|(M+∫_{[0,M)}(M−τ)μ(dτ)+N(E−(M+g)))+ϑ(|S|+|Z_1|).
Since ∫_{cg}^M(M−τ)(g+τ)^{−1}dτ = (M+g)(N−c)−(M−cg), the bracket is M+cM+(M+g)(N−c)−M+cg+NE−N(M+g) = NE. Refine the partition: ϑ → 0 (|Z_1| stays bounded, since Z_1 ⊂ [−R_1,R_1]). This is (2.1) for i ≥ 2 in case (b).

**5.6. The bound for β_1.** Let v = (V_1−W_L−ε_L′)^+. By (3.3) for k = L+1 it is 0 on ℝ∖U_L; as in 3.2 it is subharmonic in ℂ and v ≤ C+(h−M)|Im z|. By (iv) and (3.2) (k = L+1) v = 0 a.e. on ℝ∖S. (MP) with G = S gives v ≤ (h−M)u_S in D_S, and then on S (at an end point the value of v is the limit of its means over small discs). So β_1 ≤ sup W_L+ε_L′+(h−M)u_S on S. Together with the bound for sup W_L from (5.2), 5.4, 5.5 this is (2.1) for i = 1. ∎

## 6. How it is used

Let T be a set with |T| = 1 (in the role of Σ), M_T = 2max u_T = 1−d(T). (1) [FIX LN-I7; the text used two terms that are not defined here] If |S| = |T| = 1, 2max u_S ≤ M_T and M_T(h−M)+2β ≤ 1 for one choice of clusters of T (hulls of consecutive components), then A(S,T) ≤ (h−M)max u_S+β ≤ ½. (2) Lemma 3 of [B] (removal) can be applied before. (3) If a short cluster is too near to a longer one (σ_j > c·d_j), fill the gap between them; if it is far from all longer ones, it costs nothing, provided that it does not increase r, respectively c [FIX LN-I7].
