Curated by Paata Ivanisvili

# Reading of the draft on star bodies with equal section perimeters (N115, N114)

28 December 2026. One automated reader (Grok Bot using Grok Build).
**Text:** A. Vázquez Velasco, *Symmetric smooth star bodies with identical central-section perimeters*, 13 December 2026, 14:05 PT, file `research/gardner-star-section-perimeters/PROOF.md` of the public repository aadrianvv/kiwi-math-slopdrop, commit 4d7bad8686, 162 lines, md5 90da0418dff944c92f657b983b6204a8. Research draft, not refereed; automated assistance disclosed by the author. The copy that was read is of 22 December 2026. On 28 December 2026 the repository and the account answered "404 not found", so the text could not be compared with the public file again.

## 1. What it says, and the verdict

A star body has a positive continuous radial function. Fix 2 ≤ k < n, and for a k-dimensional subspace P let S_P(K) be the (k−1)-dimensional measure of the boundary of K∩P in P (n = 3, k = 2: the perimeter).
1. There are two noncongruent origin-symmetric star bodies of revolution in ℝⁿ, about the same axis and with C^∞ radial functions, that have equal S_P for every P. They can agree outside arbitrarily small opposite caps.
2. There is an origin-symmetric star body of revolution with Lipschitz radial function, strictly inside the unit ball and arbitrarily close to it, that has the same S_P as the ball for every P.

**Verdict: the proof is complete and correct.** Every step was derived again (Section 3). No gap found. The numerical test in Section 5 agrees.

## 2. Why this matters here: the report on an unpublished theorem

R. Howard, F. Nazarov, D. Ryabogin and A. Zvavitch, *Determining starlike bodies by the perimeters of their central sections*, is a preprint that was never published; we have not seen it. Three texts report on it (opened again on 28 December 2026):

| Source | Words | Reading |
|---|---|---|
| V. Yaskin, J. Math. Anal. Appl. 371 (2010), §1 | "it is not known whether the uniqueness holds if one of the bodies is the Euclidean ball. Some positive results were obtained by Howard, Nazarov, Ryabogin and Zvavitch [3], who solved the latter special case in the class of C¹ star bodies of revolution" | one body is a ball |
| Ryabogin–Yaskin–Zvavitch (2013), §3 | "solved the problem in the class of C¹ star bodies of revolution" | two bodies |
| R. J. Gardner, update of *Geometric Tomography*, version 3.0 (14 September 2026), Problem 7.6 | "answer the question affirmatively for star bodies of revolution in E³ with C¹ radial functions" | two bodies |

By conclusion 1 the second reading is false without a further assumption. The first reading is right: see `paper/central-section-perimeters`, Theorem B and Corollary B.1(b). Which of the two the preprint claims is not known to us.
Nothing in this project depends on the second reading. For two bodies of revolution we use Theorem B′ of that paper, which assumes that the boundary of one body has no horizontal tangent plane between the poles, or Lemma 4.2 of `paper/section-perimeters-nonuniqueness` (smooth bodies of positive curvature). The pair of the draft has horizontal tangent planes along the rims of the caps, so there is no conflict. In the proof of Theorem B′ the quadratic equation for R′(y) has the two roots (R/y)(−1 ± √…); they coincide exactly where (yR)′ = 0, that is, at a horizontal tangent plane. There a second body can leave the first one.

## 3. The proof in my words

**The cap.** Points of the upper cap are h(r)(x,1) with x ∈ ℝⁿ⁻¹, r = |x|² ≤ R; the lower cap is −(upper cap). Two profiles f, g with f(R) = g(R) are continued by the same function. A subspace P that is not horizontal meets the plane {x_n = 1} in points (a + tω, 1), ω a unit vector of a (k−1)-dimensional space orthogonal to a. Let s = |a|²; then r = s + t². If s ≥ R, or if P is horizontal, S_P is the same for both bodies.

**The length element.** Let Φ = h(s+t²)(a+tω, 1). Then ∂_tΦ = 2th′(a+tω,1) + h(ω,0) is orthogonal to the derivatives in ω, which have the length th, and
|∂_tΦ|² = (h+2t²h′)² + 4t²(1+s)h′² =: D².
With A = h+2t²h′ = d(th)/dt the integral of (th)^{k−2}A depends only on h(R). The rest is (th)^{k−2}(D−A) = (th)^{k−2}·4t²(1+s)h′²/(D+A). With r as variable:
S_P is the same for both bodies if and only if E_f(s) = E_g(s), where E_h(s) = ∫_s^R (r−s)^{(k−1)/2} h′(r)² Q(s,r,h,h′) dr, Q = h^{k−2}/(D+A).
Q is smooth on the compact ranges in question (h ∈ [½,2], |h′| ≤ 2, R small), and Q = h^{k−3}/2 for r = s. The leading term does not see the sign of h′. So a bump and a dent have almost the same effect.

**Inversion.** Let α = (k+1)/2, m = ⌈α⌉, β = m−α ∈ {0,½}. If β = ½, take the Abel integral of order ½ of E_h, suitably normalized; it is injective, and by Fubini it is ∫_s^R (r−s)^{m−1}h′²Q̃ dr with Q̃ smooth and Q̃ = h^{k−3}/2 for r = s. After m differentiations
T_h(s) = ½h(s)^{k−3}h′(s)² + ∫_s^R h′(r)²K(s,r,h,h′) dr, K smooth.
All derivatives of order < m vanish at R. So T_f = T_g implies E_f = E_g.

**Existence.** Let w be smooth and nonincreasing on [0,R], 0 < w ≤ 1 on [0,R). Put f = c+∫_r^R w and g = c−∫_r^R wu. Then f′ = −w, g′ = wu, and T_f = T_g is the equation
u(s)² g(s)^{k−3} = f(s)^{k−3} + 2∫_s^R (w(r)/w(s))² (K_f − u(r)²K_g) dr.
Since w(r)/w(s) ≤ 1, the integral is O(R), also if w vanishes at R to infinite order. So the map u ↦ [right side/g^{k−3}]^{1/2} sends {½ ≤ u ≤ 3/2} ⊂ C[0,R] into itself and is a contraction with the constant O(R). The fixed point is smooth on [0,R): if u ∈ C^j there, the right side is in C^{j+1}. And f > c > g on [0,R).

**Conclusion 1.** Take c = 1, w = exp(−1/(R−r)). The derivatives of u grow at most like powers of 1/(R−s): for I_j = ∫_s^R (w(r)/w(s))²∂_s^jH dr, H = K_f − u²K_g, one has I_j′ = I_{j+1} − ∂_s^jH|_{r=s} − 2(w′/w)I_j with w′/w = −(R−s)⁻², and one argues by induction on the order. So wu is flat at R, and g is smooth there. Both profiles are continued by the constant 1 a little beyond R and then, by the same smooth function, to the unit sphere before the equator is reached. One body lies strictly inside the other, so the volumes are different.

**Conclusion 2.** Take c = (1+R)^{−1/2}, w = ½(1+r)^{−3/2}. Then f = (1+r)^{−1/2} is the sphere, and g is a dent with a corner at the rim.

**Convexity** (not needed for the proof). The body of g is not convex: the point at the height g(r) on the axis, 0 < r < R, is the midpoint of two boundary points, but g(r) > g(0). In conclusion 1 the body of f is not convex either: just outside the rim its boundary lies in the plane at height 1, which would be a support plane, but f(0) > 1.

## 4. Remarks

- Conclusion 2 for n = 3, k = 2 is also our Theorem C in `paper/central-section-perimeters` (9 December 2026), with another construction. Conclusion 1 and all n, k are only in the draft.
- The draft says itself that it is in conflict with the reports for two bodies and that it has not seen the preprint.
- The question for convex bodies is not touched by this text. For convex bodies the answer is no by the theorem on the sheet N115, whose bodies K₁, K₂ are not both bodies of revolution.

## 5. Numerical test (floating point, evidence only)

`code_deep_check_N115/check_pair.py`, output `check_pair.txt`: n = 3, k = 2, R = 0.1, w = ½exp(−x/(1−x)), x = r/R. The dent g is computed from E_f = E_g on grids of N intervals. Then the lengths of the section curves are computed directly from points in ℝ³. Heights at the pole: f(0) = 1.0202, g(0) = 0.9797. The largest difference of the two lengths for nine sections, divided by the excess of f over the flat cap, is

| N | 500 | 1000 | 2000 | 4000 |
|---|---|---|---|---|
| computed g | 3.6·10⁻⁷ | 9.1·10⁻⁸ | 2.3·10⁻⁸ | 5.8·10⁻⁹ |
| plain mirror image 2 − f | 1.0·10⁻² | 1.0·10⁻² | 1.0·10⁻² | 1.0·10⁻² |

The first line tends to 0 like N⁻², as it should.
