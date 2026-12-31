Curated by Paata Ivanisvili

# N131, night statements (thickening, multiplier, far unions): blind reconstruction

STATUS: FINAL, 6:19 to 6:47 PM PT, 30 December 2026. No level 2 request. Read: `blind_inputs/n131_night_THICKENING.md` (md5 5c9514df35ffd0f78c4aea64ef91ebc1), `n131_night_MULTIPLIER.md` (md5 bfb5160bbe18ec3d89a1e96b74b216de), `n131_night_FAR_UNION.md` (md5 a07b7671b92ad9255d5545b14ccb2251), my own earlier reports; of BOUND only the statements (as in my report A5).

## 0. Verdicts
| Statement | Verdict | Level |
|---|---|---|
| Thickening lemma | **PROVED**, with the better constant 2 instead of K_0 = 3.71 (Section 1) | 1 |
| Multiplier, Theorem 1 | **PROVED** (2.1 to 2.4) | 1 |
| Multiplier, Corollary 2 | **PROVED** (2.5); the case of one interval is used as a known fact | 1 |
| Multiplier, Lemma 3 | **PROVED** (2.6, 2.7) from my reflection theorem R4 | this step 1; R4 is level 2 |
| Far unions, Lemma 2 | **PROVED** (Section 3) | 1 |
| Far unions, Theorem A | **PROVED** (4.1 to 4.4) | 1, with [BOUND, Theorem 1(c)] as a black box |
| Far unions, Theorem A′ | **PROVED** (4.1 to 4.4) | 1, as for A |
| Far unions, Theorem B | **PROVED** (4.1 to 4.3, 4.5) | 1, with [BOUND, Theorem 1(d)] as a black box |

## 1. The thickening lemma
Intervals of T that touch are united; components of T that are single points do not matter (P ⊂ int T, as v > 0). For x ∈ ℝ∖T let D(x) = ∂_yu(x+i0).
**(1.1)** ∫_{ℝ∖T}(D(x)−1)dx = |T|, and D(x) ≥ 1. *Proof.* In the upper half-plane u−y is bounded and harmonic with the boundary values u|_ℝ, so u(z) = y+(1/π)∫_Tu(s)y|z−s|^{−2}ds, and D(x) = 1+(1/π)∫_Tu(s)(x−s)^{−2}ds for x ∉ T. Let f be holomorphic in the upper half-plane with Re f = u; f′ = u_x−iu_y, and f′(z)+i = O(|z|^{−2}) at ∞. Near the end points of T f′ = O(|z−e|^{−1/2}). By Cauchy's theorem ∫_ℝ(f′(x+i0)+i)dx = 0; the imaginary part is ∫_ℝ(1−u_y(x+i0))dx = 0. By symmetry u_y = 0 on int T, so |T| = ∫_{ℝ∖T}(D−1). ∎
**(1.2)** *If x ∈ ℝ∖T, ξ ∈ ℝ, then u(ξ) ≤ 2|ξ−x|D(x).* *Proof.* Let x = 0, ξ > 0. For z = a+ib, b > 0, and real s ≠ 0: s²/|z−s|² ≤ |z|²/b² (the minimum of |1−z/s|² over real s is b²/|z|²), and |z|²/b² ≥ 1. So
u(z) = b+(1/π)∫u(s)b|z−s|^{−2}ds ≤ (|z|²/b)(1+(1/π)∫u(s)s^{−2}ds) = (|z|²/b)D(0).
On the two rays |arg z| = π/4 this gives u(z) ≤ √2|z|D(0) = 2Re z·D(0) (u is symmetric). In the sector |arg z| < π/4 u is subharmonic, u = O(1+|z|), and 2D(0)Re z is harmonic. By the Phragmén–Lindelöf principle (opening π/2, critical growth |z|²) u ≤ 2D(0)Re z in the sector; take z = ξ. ∎
**Proof of the lemma, with 2 instead of K_0.** Let 0 < δ < v/2, E = (P+[−δ,δ])∖T. For x ∈ E there is ξ ∈ P with |x−ξ| ≤ δ, so D(x) ≥ v/(2δ) > 1 by (1.2). By (1.1) (v/(2δ)−1)|E| ≤ |T|, that is |E| ≤ 2δ|T|/(v−2δ). The function k ↦ kδ|T|/(v−kδ) increases, and K_0 > 2; so the lemma follows for δ < v/K_0. And |P+[−δ,δ]| ≤ |T|+|E|. ∎ **PROVED (level 1).**
*Check:* 250 random sets T (1 to 6 intervals): no violation of (1.2) nor of the lemma with the constant 2 (the largest quotient |E|/bound was 0.054).

## 2. Removal by a multiplier (file MULTIPLIER)
**2.1. One cluster.** Let 0 < c < b, γ = β/J(c,b), and let V be −β on [−c,c], −γ∫_{|y|}^b((b²−s²)/(s²−c²))^{1/2}ds for c < |y| < b, 0 for |y| ≥ b, and V(z) = γ|Im z|+P[V|_ℝ](z) (Poisson integral in the half-planes). *V is continuous and subharmonic in ℂ.* Proof: in the upper half-plane let h(z) = −iγ((z²−b²)/(z²−c²))^{1/2}, the branch with h(∞) = −iγ (the root is > 0 on the imaginary axis). On |x| < c and |x| > b the root is > 0, h = −iγ|…|^{1/2}; on c < x < b h = γ|…|^{1/2}, on −b < x < −c h = −γ|…|^{1/2}. So the function with V_x−iV_y = h, V(±b) = 0 has the boundary values above (γJ(c,b) = β), and V_y(x+i0) ≥ 0 on ℝ, integrable singularities. h+iγ = O(z^{−2}) at ∞, so V−γ|Im z| is bounded. Hence V is this function, and ΔV = 2V_y(x+i0)dx ≥ 0. ∎
**2.2. The function V*.** Let V = ΣV_i(·−m_i), V_i for c_i, b_i, β_i. V is subharmonic, V = −ψ on ℝ, V−γ|Im z| is bounded. Let D = ℂ∖(ℝ∖int S_1), V* = V on ℝ∖int S_1 and V*(z) = γu_{S_1}(z)+E^{S_1}_zV(X_τ) in D. V−V* is subharmonic and bounded above in D with the boundary values 0, so V ≤ V*. V* is continuous; it is harmonic in D, and at the points of ℝ∖int S_1 V* = V ≤ mean value of V ≤ mean value of V*. So V* is subharmonic in ℂ. V* = γ|Im z|+P[V*|_ℝ], and V*|_ℝ is continuous with compact support; so V* is uniformly continuous near ℝ: for ε_1 > 0 there is r > 0 with |V*(z)−V*(y)| ≤ ε_1 for y ∈ ℝ, |z−y| ≤ r. For x ∈ int S_1: −V*(x) = E^{S_1}_xψ(X_τ)−γu_{S_1}(x).
**2.3. The multiplier.** As in my report on F1 (`n131_FAR_blind_reconstruction.md`, 1.3; Hörmander's L² theorem with the weight πtV*, base point x instead of 0): there are entire functions Φ_t with frequencies in [−tε,tε], Φ_t(x) = 1 and
|Φ_t(y)| ≤ C(1+|y−x|)^{−2}exp(πt(V*(y)−V*(x)+2ε_1)), y ∈ ℝ, t ≥ 1.
(The type is πtγ+πη with η = 2ε−γ > 0, so it is ≤ 2πtε. C does not depend on x ∈ S_1.)
**2.4. Proof of Theorem 1.** Let F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² = 1, G = FΦ_t ∈ PW_{tT_ε}. On ℝ∖S V* = −ψ ≤ 0. C_i does not meet S_1 (I_i∩S_0 = ∅), so on C_i V* = −ψ ≤ −β_i, while |F|² ≤ C exp(2πt(β_i+ε_1)). So ∫_{ℝ∖S_0}|G|² ≤ C exp(2πt(−V*(x)+3ε_1)), and with B_0 = A_x(S_0,T_ε)
|F(x)|² = |G(x)|² ≤ C exp(2πt(B_0+ε_1))∫_{ℝ∖S_0}|G|² ≤ C exp(2πt(B_0−V*(x)+4ε_1)). ∎ **Theorem 1: PROVED (level 1).**
**2.5. Corollary 2.** Take S_1 = S_0 = K. The case of one interval: A_x(K,T′) ≤ |T′|u_K(x) for all finite unions T′ (by the transplantation theorem quoted in the NOISE statements the set tT′ may be replaced by an interval; or by my report [R], 3.4: for x_0 ∈ K, x ∉ K the centre (x+x_0)/2 is admissible). |T_ε| ≤ |T|+2ε#T and u_K(x) = (¼−x²)^{1/2}, so A_x(S,T) ≤ (|T|+2ε#T−γ)u_K(x)+E^K_xψ(X_τ) for every ε > γ/2. Let ε → γ/2. ∎ **Corollary 2: PROVED (level 1)**, with the case of one interval as a known fact.
**2.6. Enlargement of S costs little.** Notation of [R] = `n131_R_blind_reconstruction.md`: p_{s,w}(v) = sup{|Σv_jF_j(w)| : F ∈ PW_{tT}, ∫_{ℝ∖S_s}|F|² ≤ 1}, S_s = S+[−s,s].
**Lemma 2.1.** There are s_0 > 0, C, depending on S, T, such that for 0 < s ≤ s_0, ε > 0, t ≥ t(s,ε): p_{s,w}(v) ≤ e^{(C√s+ε)t}p_{0,w}(v) for all w ∈ ℂ, v.
*Proof.* Let 4s_0 be smaller than all gaps of S and than 1. Let ∫_{ℝ∖S_s}|F|² ≤ 1. By Nazarov's inequality log|F| ≤ C_1t for |Im z| ≤ 1 (C_1 uniform for s ≤ s_0, monotonicity). A point x′ ∈ S_s∖S has a distance ≤ s from an end point of S_s, and next to this end point there is an interval of the length s_0 outside of S_s. There |F| ≤ e^{εt/4} up to a set of the measure e^{−εt/2}. A Brownian motion from x′ reaches the distance s_0 before it hits the rest of this interval with a probability ≤ C((s+e^{−εt/2})/s_0)^{1/2} (Beurling). As log|F| is subharmonic, log|F(x′)| ≤ (ε/4+C√s)t+o(t). So ∫_{ℝ∖S}|F|² ≤ 1+|S_s∖S|e^{2(ε/4+C√s)t+o(t)}. ∎
**Corollary 2.2 (reflection without enlargement).** If (2c−S)∩(−∞,c) ⊂ S, then sup_{x≤c,v}log(p_{0,2c−x}(v)/p_{0,x}(v)) ≤ o(t) for t → ∞ (no subsequence, s = 0).
*Proof.* Otherwise there are κ > 0 and t_n → ∞ for which the left side is ≥ κt_n. Choose s_0 with C√(2s_0) ≤ κ/4. By [R], Theorem 5.10, for a subsequence and some s_* ∈ (s_0,2s_0): p_{0,2c−x} ≤ p_{s_*,2c−x} ≤ e^{o(t)}p_{s_*,x} ≤ e^{κt/4+o(t)}p_{0,x}, a contradiction. ∎
**2.7. Lemma 3.** Let c = ½. The part of S in (½,∞) lies in (½,3/2], its reflection 1−x lies in [−½,½) ⊂ K ⊂ S. So c = ½ satisfies the assumption of Corollary 2.2. For y ∈ S, y > ½, the point x = 1−y is in K, and p_{0,y}(e) ≤ e^{o(t)}p_{0,1−y}(e) ≤ exp(πt(B+o(1))), uniformly. This is A_y(S,T) ≤ B. ∎ **Lemma 3: PROVED**; it uses the reflection theorem R4 (own proof, level 2).

## 3. Far unions: Lemma 2
Let L(s) = log cot(π(1−s)/4), R(s) = (π/2)s(1−s)^{−1/2}; L(0) = R(0) = 0. With φ = π(1−s)/4: L′(s) = (π/4)/(sin φ cos φ) = (π/2)/sin(π(1−s)/2) = (π/2)/cos(πs/2), and R′(s) = (π/2)(1−s/2)(1−s)^{−3/2}. So L′ ≤ R′ on [0,1) is equivalent to cos(πs/2) ≥ (1−s)^{3/2}/(1−s/2). The function cos(πs/2) is concave on [0,1] with the values 1 and 0 at the end points, so cos(πs/2) ≥ 1−s; and (1−s)^{1/2} ≤ 1−s/2. This gives the inequality, and L ≤ R by integration. ∎ **Lemma 2: PROVED (level 1).**
**3.1. Consequence.** For the clusters K_1 (hull length h_1) and K_2 (hull length M ≤ h_1) at the distance X, [BOUND, Theorem 1(c)] with τ_* = 0 (g = X, s = M/(X+M)) gives with Lemma 2: β(0) ≤ ((X+h_1)/(X+M))^{1/2}·((X+M)/π)·(π/2)·(M/(X+M))·((X+M)/X)^{1/2} = ½M(1+h_1/X)^{1/2}. So
(3.1) (h_1−M, ½M(1+h_1/X)^{1/2}) is an admissible pair of K_1∪K_2, and ½M(1+h_1/X)^{1/2} is a universal bound for K_2.
[BOUND, Theorem 1(d)]: (3.2) A*_+(K_i)·((X+h_1)(X+M))^{1/2}/X is a universal bound for K_i, i = 1, 2.

## 4. Far unions: Theorems A, A′, B
**Idea.** Remove the far cluster by the multiplier of Section 2 with a radius b that is *much larger* than the distance. The level ψ(x) that is left at the points of S_0 is smaller than β by a factor 1−g with g ~ log(R/c)/log(b/c), while the thickening of T is only γ/2 ~ β/(2b log(b/c)). So the thickening can be made negligible against the gain, and one level of the thickening lemma suffices for every partner T.
**Proposition 4.1.** Let S = S_0∪K be a finite union, K ⊂ I = [m−c,m+c], I∩S_0 = ∅, |x−m| ≥ R > c for x ∈ S_0, β a universal bound for K as part of S, H = |hull S|, b > R, γ = β/J(c,b), v > γ. Then for all finite unions T with |T| = 1, uniformly for x ∈ S_0:
(4.1) A_x(S,T) ≤ Hv+(1−g)β+A*(S_0)·v/(v−γ), g = J(c,b)^{−1}∫_c^R((b²−s²)/(s²−c²))^{1/2}ds.
*Proof.* Let P = {ξ ∈ T: u_T(ξ) ≥ v}, a compact subset of int T and a finite union of closed intervals (u_T is real analytic on int T; single points do not matter). 
*Step 1 (low frequencies).* (|hull S|,0) is an admissible pair of S, so A_ξ(T,S) ≤ Hu_T(ξ) ≤ Hv uniformly for ξ ∈ T∖P. Let F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² = 1, f = F1_S. Off tT f^ = −(F1_{ℝ∖S})^, so ∫_{ℝ∖tT}|f^|² ≤ 1 and |f^|² ≤ C exp(2πt(Hv+ε′)) on t(T∖P). Put G = (f^1_{tP})^∨ ∈ PW_{tP}, N² = 1+Ct·exp(2πt(Hv+ε′)). Then ‖f−G‖ ≤ N, ∫_{ℝ∖S}|G|² ≤ N², and |F−G|² ≤ Ct(1+N)² on ℝ. So A_x(S,T) ≤ Hv+max(0,A_x(S,P)).
*Step 2 (removal of K for the partner P).* As |P| ≤ 1, A_y(S,P) ≤ β on K. Use 2.3, 2.4 with the function V itself instead of V* (then no S_1 is needed, and every x ∈ S_0 is allowed, uniformly): for ε > γ/2 A_x(S,P) ≤ A_x(S_0,P_ε)−V(x) = A_x(S_0,P_ε)+ψ(x), and ψ(x) ≤ γ∫_R^b(…)ds = (1−g)β, because ψ decreases in |x−m|. Moreover A_x(S_0,P_ε) ≤ A*(S_0)|P_ε|, and by Section 1 |P_ε| ≤ v/(v−2ε). Let ε → γ/2. ∎
**4.2. Elementary bounds** (b ≥ 2c): J(c,b) ≤ b·arccosh(b/c); J(c,b) ≥ ∫_c^{b/2} ≥ (√3/2)b·arccosh(b/(2c)); ∫_c^R ≥ (b²−R²)^{1/2}arccosh(R/c). So g ≥ (1−R²/b²)^{1/2}arccosh(R/c)/arccosh(b/c). For y ≥ 1: arccosh(1+y) ≥ log(1+2y), arccosh y ≤ log 2y.
**4.3. Goodness is an open condition here.** Put S^h = S+[−h,h] = S_0^h∪K^h. For h → 0+ A*(S_0^h) → A*_+(S_0) ≤ ½|S_0|, and A*_+(G^h) → A*_+(G); hull lengths, |C^h| and distances converge. All bounds below are uniform in T and continuous in these quantities, and at h = 0 they are *strictly* smaller than ½|S|. So A*(S^h) < ½|S| for small h, that is A*_+(S) ≤ ½|S|. Hence it is enough to do the computation for h = 0 with A*(S_0) replaced by ½|S_0|. By scaling h_0 = |hull S_0| = 1. Let a = |S_0| ≤ 1, X = the distance.
**4.4. Theorems A and A′.** Let q = |C| ≤ 1, X ≥ 2 (X ≥ 4 for A).
*Points of C.* By (3.1) with K_1 = S_0, K_2 = C (|C| ≤ h_0) β = ½q(1+1/X)^{1/2} is a universal bound for C. Theorem A: β ≤ ½q(5/4)^{1/2} < 0.5591q < 0.5625q ≤ ½(q+a), since a ≥ q/8. Theorem A′: β ≤ ½q(3/2)^{1/2} < 0.6124q < 0.625q ≤ ½(q+a), since a ≥ q/4.
*Points of S_0 (X ≥ 2 suffices).* (4.1) with c = q/2, R = X+c, H = 1+X+q ≤ 2X (H > 3), Hv = 0.03q, b = 100H/q, β ≤ 0.6124q.
– *Thickening:* b/(2c) = 100H/q² ≥ 300, arccosh(300) > 6.39, so γ ≤ 0.6124q·q/(0.866·6.39·100H) ≤ 0.00111q²/H and γ/v ≤ 0.037q. So ½a·v/(v−γ) ≤ ½a+½a·0.037q/0.963 ≤ ½a+0.0193q.
– *Gain:* let L = log(4X/q) ≥ log 8. arccosh(R/c) = arccosh(1+2X/q) ≥ L; arccosh(b/c) ≤ log(400H/q²) ≤ log(800X/q²) = L+log(200/q) ≤ 2L+log 25, because log(1/q) ≤ L−log 8; R/b ≤ 1/100. L/(2L+log 25) increases with L, so g ≥ 0.9999·log 8/(2log 8+log 25) > 0.281. So (1−g)β ≤ 0.719·0.6124q < 0.4404q.
Sum: A_x(S,T) ≤ ½a+(0.03+0.4404+0.0193)q < ½a+0.49q < ½|S|. ∎ **Theorems A and A′: PROVED.**
**4.5. Theorem B.** Let q = |G|, M = |hull G|, 10^{−5} ≤ q ≤ M ≤ 1, X ≥ 10.
*Points of G.* By (3.2) β = ½q((X+1)(X+M))^{1/2}/X ≤ ½q·1.1 = 0.55q is a universal bound for G; 0.55q < 0.5625q ≤ ½(q+a), since a ≥ q/8.
*Points of S_0.* (4.1) with K = G, c = M/2, R = X+c, H = 1+X+M ≤ 1.2X, Hv = 0.01q, b = 2·10⁷H.
– *Thickening:* b/(2c) = b/M ≥ 2.2·10⁸, arccosh > 19.8, γ ≤ 0.55q/(0.866·19.8·2·10⁷H) ≤ 1.61·10^{−9}q/H, γ/v ≤ 1.61·10^{−7} ≤ 0.0161q, since q ≥ 10^{−5}. So ½a·v/(v−γ) ≤ ½a+0.0081q.
– *Gain:* L = log(4X/M) ≥ log 40; arccosh(R/c) = arccosh(1+2X/M) ≥ L; arccosh(b/c) ≤ log(8·10⁷H/M) ≤ L+log(2.4·10⁷) < L+17; R/b ≤ 10^{−7}. So g ≥ 0.9999·log 40/(log 40+17) > 0.178 and (1−g)β < 0.4522q.
Sum: A_x(S,T) ≤ ½a+(0.01+0.4522+0.0081)q < ½a+0.471q < ½|S|. ∎ **Theorem B: PROVED.**
**4.6. Remarks.** (1) Used as black boxes: [BOUND, Theorem 1(c), (d)] through (3.1), (3.2). Used from this report: Sections 1, 2, 3. (2) The ratios 8 and 4 are needed only at the points of C (or G). The lower bound 10^{−5} in Theorem B is used only for the thickening; it is not sharp (b may be taken larger, the gain g decreases only like 1/log b). For an interval C no lower bound is needed, because c = |C|/2, and then log(R/c) is large as well. (3) A numerical evaluation of (4.1) with exact J for the parameters above (grid in q, M, X; a = 1) gives at most ½a+0.459q (A′), ½a+0.386q (A), ½a+0.466q (B). With K_0 = 3.711 of the statement instead of my constant 2 the same parameters still give at most ½a+0.473q (A′ and A) and ½a+0.472q (B). (4) *Attempt to refute (not a part of the proof):* slopes of log(1/δ(S,tT)) at finite t (c from 10 to 16) for 542 random configurations, S_0 = [0,1] or an interval with a small gap, C at the distances 2, 2.5, 4, T with 1 to 3 intervals: the largest slope relative to interval/interval was 0.948.

## 5. A by-product for the reflection theorem
Lemma 2.1 and Corollary 2.2 improve my Theorem 5.10 in [R] (R4): for ℓ = 0 the reflection inequality holds for S itself (s = 0) and for t → ∞ without a subsequence. The proof is three lines from Theorem 5.10.

End: 6:47 PM PT, 30 December 2026.
