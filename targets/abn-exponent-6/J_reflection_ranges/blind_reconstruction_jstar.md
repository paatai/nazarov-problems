Curated by Paata Ivanisvili

# N131, Theorem J* and the two statements on flux and thickening: blind reconstruction, level 1

STATUS: FINAL, 8:46 to 8:54 PM PT, 30 December 2026. No level 2 request. Read: `blind_inputs/N131_jstar_thickening_blind_L1.md` (md5 523e3cc9fbfea49014cdca02da1d33bd) and my own earlier reports on N131.

## 0. Verdicts
| Claim | Verdict | Level |
|---|---|---|
| Theorem J* | **PROVED** (Section 1), with the known tool of the statement | 1 |
| Statement 1 (flux inequality, constant 1 optimal) | **PROVED** (Section 2), all three assertions | 1 |
| Statement 2 (thickening) | **PROVED** (Section 3) from Statement 1 | 1 |

Plan. J*: list the admissible mirrors for the given ℓ and carry every point to x_1. Statement 1: a family of Green identities with an explicit kernel g_t for t in the gaps, then an average over t; the general set is compared with one gap by monotonicity. Statement 2: Statement 1 in the complementary intervals of P.

## 1. Theorem J*
**1.1. Notation.** φ = +∞ on T_0, φ = ℓ off T_0; R(s) = φ(½+s), L(u) = φ(−½−u) for s, u > 0. Note a+a′ = 1, B_R and B_L are nonincreasing. *Right mirror ϱ:* c = ½+ϱ/2, ϱ ≥ −1; it maps ½+σ to ½+(ϱ−σ). So the image of ½+σ is on the right at the distance ϱ−σ if σ < ϱ, in K if ϱ ≤ σ ≤ ϱ+1, and on the left at the distance u = σ−ϱ−1 if σ > ϱ+1; a point y ∈ K goes to 1+ϱ−y. *Left mirror ϱ:* c = −½−ϱ/2, the mirror image of this; y ∈ K goes to −1−ϱ−y.
**Lemma 1.1.** (a) All right mirrors ϱ ∈ [A−1,s_0] are right-admissible. (b) All left mirrors ϱ ∈ [A′−1,0] are left-admissible.
*Proof.* (a) Let z > c. If z ∈ K, then ϱ < 0 and 2c−z ∈ [½+ϱ,c) ⊂ K. Let z = ½+σ, σ > 0. For ϱ ≤ σ ≤ ϱ+1 the image is in K, where φ = ∞.
*σ > ϱ+1, u = σ−ϱ−1 > 0:* we need L(u) ≥ R(u+ϱ+1). As u+ϱ+1 > A, the point z is not in N, so R(u+ϱ+1) is the maximum of four numbers; if −½−u ∈ N, L(u) = ∞. Otherwise
– b_R(u+ϱ+1) ≤ b_R[u+A,u+1+s_0], because u+A ≤ u+ϱ+1 ≤ u+1+s_0;
– b_L[u+ϱ+1+A′,…] ≤ B_L(u+ϱ+1+A′) ≤ B_L(u+A+A′); – B_R(u+ϱ+1+A+A′) ≤ B_R(u+2A+A′);
– B_L(u+ϱ+1+A+2A′) ≤ B_L(u+A+A′).
The right sides are ≤ L(u).
*0 < σ < ϱ (so 0 < ϱ ≤ s_0), σ > ϱ/2:* we need R(ϱ−σ) ≥ R(σ), where 0 < ϱ−σ < σ < s_0. T has no right points with distances in (0,s_0), so on (0,s_0) b_R = 0 and R(s) = max{b_L[s+A′,s_0+1],B_R(s+A+A′),B_L(s+A+2A′)} is nonincreasing.
(b) Let z < c. Points of K go to K. Let z = −½−σ. For σ ≤ ϱ+1 the image is in K (ϱ ≤ 0). Let s = σ−ϱ−1 > 0; we need R(s) ≥ L(s+ϱ+1). As s+ϱ+1 > A′, z ∉ N. If ½+s ∉ N:
– b_L(s+ϱ+1) ≤ b_L[s+A′,max{s,s_0}+1], because s+A′ ≤ s+ϱ+1 ≤ s+1;
– b_R[s+ϱ+1+A,…] ≤ B_R(s+A+A′); – B_L(s+ϱ+1+A+A′) ≤ B_L(s+A+2A′); – B_R(s+ϱ+1+2A+A′) ≤ B_R(s+A+A′). ∎
**1.2. One step to x_1.** (i) A right point ½+s with A−a ≤ s ≤ a′+s_0 (that is 0 < s ≤ a′+s_0) goes to x_1 by the right mirror ϱ = s−a′ ∈ [A−1,s_0]. (ii) A left point −½−u with 0 < u ≤ a goes to x_1 by the left mirror ϱ = u−a ∈ [A′−1,0] (A′ ≤ a′ = 1−a). (iii) y ∈ K, y ≥ max{x_1,A−x_1}, goes to x_1 by the right mirror ϱ = x_1+y−1: ϱ ≥ A−1, ϱ ≤ x_1−½ ≤ 0 ≤ s_0, and y ≥ c because y ≥ x_1. In particular y = ½ is allowed, since A−x_1 ≤ a−x_1 = ½. (iv) y ∈ K, y ≤ −x_1−A′, goes to x_1 by the left mirror ϱ = −1−y−x_1: ϱ ≥ A′−1, ϱ ≤ −½−x_1 ≤ 0, and y ≤ c because y ≤ x_1.
**1.3. All other points.** *Right points with s > a′+s_0.*
– *s ≤ A:* the right mirrors ϱ ∈ [A−1,s_0] with ϱ−s ≥ −1 lead to the points ½+ϱ−s of K; the smallest one is −½+A−s ≥ −½. As A+A′ ≤ 2a′+s_0, we have A+A′−a′ ≤ a′+s_0 < s, that is −½+A−s < −x_1−A′. So ϱ = A−1 leads to a point of K as in (iv).
– *A < s ≤ a+1+s_0:* the mirrors lead to the left points with all distances u > 0 in [s−s_0−1,s−A]. This interval contains a number u ∈ (0,a]; then (ii).
– *s > a+1+s_0:* ϱ = s_0 leads to the left point with u = s−s_0−1 < s.
*Left points with u > a.* – *u ≤ 1:* ϱ = u−1 ∈ [A′−1,0] (u > a ≥ ½ ≥ A′) leads to y = ½ ∈ K; then (iii). – *u > 1:* ϱ = 0 leads to the right point with s = u−1.
In a cycle right → left → right the distance decreases by at least 2, so the number of steps is bounded for bounded points. All mirrors have ϱ ∈ [−1,s_0], a compact set.
**1.4. End.** ℓ is ≥ 0, bounded, has a bounded support and is upper semicontinuous: each of its terms is a maximum of numbers β_i over conditions p_i ≤ …, q_i ≥ … that are closed in s, respectively u. ℓ ≥ b_R(s) ≥ β_i at ½+s ∈ K_i, and in the same way on the left. By 1.2, 1.3 all points of ℝ∖T_0 are carried to x_1 ∈ int K, and so are the points of N (1.2, 1.3 do not use that the point is off T_0) and the points of K in (iii), (iv). The known tool gives A_x(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ) for x_1 and all these x. ∎ **Theorem J*: PROVED (level 1)**, with the known tool.
*Remarks.* The assumption A+A′ ≤ 2a′+s_0 is used only for right points with a′+s_0 < s ≤ A. The assumption s_0 ≤ 2x_1 is not used (for s_0 = 2x_1 the inequality A+A′ ≤ 2a′+s_0 = 1 already follows from A ≤ a, A′ ≤ a′). *Brute-force check:* 6000 random configurations: no violation of admissibility for random mirrors of Lemma 1.1, all test points are carried to x_1; a control with the mirror ϱ = s_0+¼ gives violations, as it should.

## 2. Statement 1 (flux through the gaps)
By reflection let W = (p−δ,p), and let p = 0. For x > 0 write X(−x) for X_T(−x). E′ = {x ∈ (0,δ): −x ∉ T}, |E′| = m, s = δ−m > 0.
**2.1. One Green identity for each t.** Let t > 0 with −t in the interior of ℝ∖T, σ = √t, ζ = (z+t)^{1/2} (Re ζ > 0 off (−∞,−t]), and
g_t(z) = (1/π)[2σRe(1/ζ)−log|(ζ+σ)/(ζ−σ)|].
g_t is harmonic in the upper half-plane. On (−∞,−t): ζ = iη, g_t = 0 and ∂_yg_t = (σ/(πη))(1/η²−1/(σ²+η²)) > 0. On (−t,∞)∖{0} ∂_yg_t = 0 (symmetry), and g_t = (1/π)log|z|+(smooth) near 0. At ∞ g_t = O(|z|^{−3/2}), ∇g_t = O(|z|^{−5/2}), because log((ζ+σ)/(ζ−σ)) = 2σ/ζ+O(ζ^{−3}). For x > 0, ξ = (x+t)^{1/2} > σ: g_t(x) = (2/π)[σ/ξ−artanh(σ/ξ)] < 0. For 0 < x < t:
(2.1) g_t(−x) = k(1−x/t), k(r) = (2/π)[r^{−1/2}−artanh(r^{1/2})], a decreasing function of r ∈ (0,1).
Green's formula for u = u_T and g_t in the upper half-plane (half discs around 0 and −t removed; the arcs at ∞ give O(R^{−1/2}); the half disc at 0 gives u(0), because u is continuous and ∇u bounded near 0; the one at −t gives 0, because u = O(y) there and ∇g_t = O(|z+t|^{−3/2}); at the end points of T ∇u = O(|z−e|^{−1/2})) says
u(0) = ∫_ℝg_t∂_yu dx−∫_{(−∞,−t)}u∂_yg_t dx. Since ∂_yu = 0 on int T, ∂_yu = X on ℝ∖T, u∂_yg_t ≥ 0, g_t = 0 on (−∞,−t) and g_t < 0 on (0,∞):
(2.2) u(0) ≤ ∫_{E′∩(0,t)}k(1−x/t)X(−x)dx.
**2.2. The case of one gap: the weight λ_0.** Let λ_0(t) = (δ/2)(s/m)^{1/2}t^{−3/2}(δ−t)^{−1/2} on (s,δ). As −(d/dt)((δ−t)/t)^{1/2} = (δ/2)t^{−3/2}(δ−t)^{−1/2}, ∫_s^δλ_0 = (s/m)^{1/2}((δ−s)/s)^{1/2} = 1. *Claim:*
(2.3) K_0(x) := ∫_x^δλ_0(t)k(1−x/t)dt = (s/m)^{1/2} for s ≤ x < δ.
*Proof.* For 0 < x < t
(2.4) k(1−x/t) = (2/π)t^{3/2}[x^{−1}(t−x)^{−1/2}−∫_x^ty^{−2}(t−y)^{−1/2}dy].
Indeed the derivatives in x of both sides are (1/π)t^{3/2}x^{−1}(t−x)^{−3/2}, and for x → t the difference of both sides tends to 0. Let M(x) = ∫_x^δt^{3/2}λ_0(t)(t−x)^{−1/2}dt = (δ/2)(s/m)^{1/2}∫_x^δ((δ−t)(t−x))^{−1/2}dt = (πδ/2)(s/m)^{1/2}, a constant. By (2.4) and Fubini's theorem K_0(x) = (2/π)[M(x)/x−∫_x^δM(y)y^{−2}dy] = (2/π)(πδ/2)(s/m)^{1/2}·(1/δ) = (s/m)^{1/2}. ∎
**2.3. The general case.** For t ∈ (0,δ) let N(t) = |E′∩(0,t)|; then t = |(0,t)∖E′|+N(t) ≤ s+N(t). For x < t in E′: t−x ≥ N(t)−N(x), so
1−x/t = (t−x)/t ≥ (N(t)−N(x))/(s+N(t)) = 1−x*/t*, x* = s+N(x), t* = s+N(t).
As k decreases, k(1−x/t) ≤ k(1−x*/t*). Multiply (2.2) by λ(t) = λ_0(s+N(t)) and integrate over t ∈ E′. t ↦ s+N(t) maps the Lebesgue measure on E′ to the one on (s,δ), so ∫_{E′}λ = 1, and
u(0) ≤ ∫_{E′}X(−x)[∫_{E′∩(x,δ)}λ(t)k(1−x/t)dt]dx ≤ ∫_{E′}X(−x)K_0(s+N(x))dx = (s/m)^{1/2}∫_EX_T dx.
(Fubini: E′ has a positive distance from 0, |k(1−x/t)| ≤ C(t−x)^{−1/2} ≤ C(t*−x*)^{−1/2}, so the inner integral converges absolutely and is bounded; X is integrable on E.) ∎
**2.4. Consequence and sharpness.** m·u(p) ≤ (sm)^{1/2}∫_EX ≤ ((s+m)/2)∫_EX = (δ/2)∫_EX. For T = [−s,R], p = 0, δ > s: u = ((x+s)(R−x))^{1/2}, X(x) = |x−(R−s)/2|·((−s−x)(R−x))^{−1/2}; for R → ∞ u(0)/√R → √s and R^{−1/2}∫_EX → ½∫_0^mη^{−1/2}dη = √m. So the quotient tends to (s/m)^{1/2}, for every s, m: the constant 1 is optimal. ∎ **Statement 1: PROVED (level 1).**

## 3. Statement 2 (thickening)
P is closed and contained in int T (v > 0). Let (α,β) be a component of ℝ∖P; so α, β ∈ P or ±∞. 𝒩∩(α,β) consists of the points of (α,β)∖T with a distance ≤ δ from α or from β.
– *β−α > 2δ* (or one of them infinite): up to null sets 𝒩∩(α,β) is the union of the disjoint sets W∖T, W = (α,α+δ) (if α is finite), W = (β−δ,β) (if β is finite). – *β−α ≤ 2δ:* let c be the midpoint; 𝒩∩(α,β) = (α,β)∖T, and up to the point c this is the union of W∖T, W = (α,c) and W = (c,β), of lengths ≤ δ.
Each W is an interval next to a point p ∈ P ⊂ int T, of a length δ_W ≤ δ. By the second inequality of Statement 1 v|W∖T| ≤ u_T(p)|W∖T| ≤ (δ_W/2)∫_{W∖T}X_T dx ≤ (δ/2)∫_{W∖T}X_T dx (trivial if |W∖T| = 0). The sets W∖T are disjoint and cover 𝒩 up to a null set; the sum gives v|𝒩| ≤ (δ/2)∫_𝒩X_T dx.
X_T ≥ 1 on ℝ∖T and ∫_{ℝ∖T}(X_T−1)dx = |T| (my report `n131_D3_blind_reconstruction.md`, (1.1); there D = X_T). So ∫_𝒩X_T ≤ |𝒩|+∫_{ℝ∖T}(X_T−1) = |𝒩|+|T|. Hence (v−δ/2)|𝒩| ≤ (δ/2)|T|, and for δ < 2v |P+[−δ,δ]| ≤ |T|+|𝒩| ≤ |T|(1+δ/(2v−δ)) = |T|·2v/(2v−δ). ∎ **Statement 2: PROVED (level 1).**
*Remark.* This improves my constant in the D3 report (2δ/(v−2δ) there, δ/(2v−δ) here) by a factor of about 4 for small δ/v.

## 4. Numerical checks (not a part of the proofs)
Statement 1: 6097 random cases (T with 1 to 6 intervals): u_T(p)/((s/m)^{1/2}∫_EX_T) ≤ 0.993; for T = [−1,R], p = 0, δ = 3 the quotient is 0.877, 0.985, 0.99985, 1.00000 for R = 10, 10², 10⁴, 10⁶. (2.3): K_0 is constant and equal to (s/m)^{1/2} to six digits for three pairs s, m. Statement 2: 299 random cases, v|𝒩|/((δ/2)∫_𝒩X_T) ≤ 0.988. Theorem J*: see the end of Section 1.

End: 8:54 PM PT, 30 December 2026.
