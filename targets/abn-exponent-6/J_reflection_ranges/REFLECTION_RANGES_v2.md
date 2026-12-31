Curated by Paata Ivanisvili

**Version of the integrator, 30 December 2026.** The text that was audited is `audited/REFLECTION_RANGES_FINAL_A.md` (md5 19ba3bf8852a00f5ea49bce41a9bfd18). The fix F1 (Corollary 4, if K is only a hull) and the changes C1, C2 of the hostile audit are carried out with the texts of the auditor and marked [FIX JS-...]. Theorem J* is not changed. Both checks: Theorem J* (blind reconstruction at level 1, with a slightly different choice of the mirrors). **Hostile audit only: Corollaries 1 to 5.** POINT_REFLECTION_FINAL_A.md is POINT_REFLECTION_v2.md in `../../abn-exponent-4/P_point_reflection/`; NEAR_MIRRORS_FINAL_A.md, THICKENING_FINAL_A.md, MULTIPLIER_FINAL_D.md and ANY_PARTNER_FINAL_D.md are in `../../abn-exponent-5/G_far_unions/` (version 2 files). The programs of the constructor are in `code_constructor/`, together with the modules that they need (jq, jq2, flux, one_set_test) and jopt.py. The proofs use no program. The internal readings (reading_...md) are not published. See `../AUDIT.md`.

# N131: reflection to one point with different ranges of the left and right mirrors (Theorem J*) (fourth round, constructor A)

**Status.** 30 December 2026, version 3 (version 2: missing lines of proof in Corollaries 3, 4 added after an internal reading, reading_JSTAR.md; version 3: Corollary 5 added, checked by the same reader; Theorem J* unchanged). Complete proof, relative to Theorem P of POINT_REFLECTION_FINAL_A.md ("[P]"), exactly as Theorem J⁺⁺ of NEAR_MIRRORS_FINAL_A.md ("[J]"). No computer. The numbers in Section 3 are illustrations.

*What is new.* In J⁺⁺ the same range [h,1], h = ½−|x_1|, was used for the mirrors on both sides. If x_1 ≠ 0, one side may use longer mirrors, and then the forced weights are much smaller: for a far component on one side at the distance ≈ 1 (in units of the long component K) the cost at x_1 = 1/6 falls from .66β to .22β, at x_1 = −1/6 from .68β to .47β [FIX JS-C1; the first two numbers are .663, .220 in the example]. The points x_1 close to ±1/6 were the bottleneck of J⁺⁺.

## 0. Setting
As in [J], Section 0: K = [−½,½] is a component of T = K∪N∪F, T_0 = K∪N, T′ a finite union, |T′| = 1; F = K_1∪…∪K_n; a right component of F is ½+[p_i,q_i], a left one −½−[p_i,q_i]; β_i ≥ 0 with A_y(T,T′) ≤ β_i uniformly on K_i. For s > 0
    10| b_R(s) = max{β_i : i right, p_i ≤ s ≤ q_i}, B_R(s) = max{β_i : i right, q_i ≥ s}, b_R[s′,s″] = max{β_i : i right, p_i ≤ s″, q_i ≥ s′}; b_L, B_L for the left components; max ∅ = 0.
N_R, N_L are the parts of N on the right and on the left of K. The distance of a point y ∉ K is its distance from K. u_{T_0}, E_x, A^ℓ_x, admissible mirrors and steps as in [P], Section 0. (If J is the hull of some consecutive components of T, one may take K = J, N, F = components outside of J, lengths in units of |J|; β_i are the bounds for T itself: only |F| ≤ e^{πt(β_i+ε)} on K_i for the functions F of the pair (T,T′) is used, and T_0 is enlarged to J∪N.)

## 1. The theorem
Let 0 ≤ x_1 < ½, a = ½+x_1, a′ = ½−x_1 (a+a′ = 1). Let s_0 ∈ [0,2x_1] be a number such that T has no point with a distance in (0,s_0) on the RIGHT of K. Let
 (1.1) 0 < A ≤ a, 0 < A′ ≤ a′, A+A′ ≤ 2a′+s_0,
and suppose that all points of N_R have distances ≤ A and all points of N_L have distances ≤ A′. Let ℓ be the weight on ℝ∖T_0 with the values
 (1.2) at ½+s: r(s) = max{ b_R(s), b_L[s+A′, max{s,s_0}+1], B_R(s+A+A′), B_L(s+A+2A′) },
 (1.3) at −½−u: λ(u) = max{ b_L(u), b_R[u+A, u+1+s_0], B_L(u+A+A′), B_R(u+2A+A′) } (s, u > 0).
    20|
**Theorem J\*.** *A_x(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ) (exit from T_0) for x = x_1, for all x ∈ N, for x ∈ K with x ≥ max{x_1, A−x_1}, and for x ∈ K with x ≤ −x_1−A′.* The case x_1 < 0 is the mirror image (left and right exchanged).

**Corollary 1 (nothing near K on the right).** *If T has no point with a distance < 2x_1 on the right of K, and if N_R has distances ≤ ½+x_1, N_L distances ≤ ½−x_1, one can take s_0 = 2x_1, A = a, A′ = a′:*
 r(s) = max{ b_R(s), b_L[s+½−x_1, max{s,2x_1}+1], B_R(s+1), B_L(s+3/2−x_1) }, λ(u) = max{ b_L(u), b_R[u+½+x_1, u+1+2x_1], B_L(u+1), B_R(u+3/2+x_1) }.
**Corollary 2 (J⁺⁺).** *s_0 = 0, A = A′ = a′ gives Theorem J⁺⁺ for x_1 ≥ 0.*
**Corollary 3 (final bound).** *A(T,T′) ≤ max{max_iβ_i, sup_{x∈K}𝔟(x)}, where 𝔟(x) is the infimum of the bounds that Theorem J\* (or its mirror image) gives for A_x(T,T′).* [On F: β_i. A point of N is covered by every one of these bounds (if N is chosen differently for different x_1: a component that is not in N is bounded by β_i). From points to the supremum: Remark in Section 1 of [P] with ℓ = 0.]
**Corollary 4 (F on one side).** *If F has only right components and N_L = ∅, and −x < x′ < x, x ∈ (0,½], then every bound for A_{x′}(T,T′) is a bound for A_{−x}(T,T′); so in Corollary 3 only x ∈ [0,½) is needed.* [All mirrors c < 0 are left-admissible for T itself (φ = +∞ on T, φ = 0 off T): a point z < c is not in T, or it is in K, and then 2c−z ∈ K. The mirror c = (x′−x)/2 carries −x to x′. The first lines of the proof of Theorem P give the comparison for T_s = T+[−s,s]; and A_{x′}(T_s,T′) ≤ A_{x′}(T,T′)+ε_s, ε_s = |hull T′|·max_{T_s∖int T}u_{T_s} → 0, because |F| ≤ e^{πt(ε_s+o(1))} on T_s∖T if ∫_{ℝ∖T_s}|F|² ≤ 1; s → 0. [FIX JS-F1:] If K = J is only the hull of several components of T, the corollary holds for the bounds that Theorem J* gives for A_{x′}: let φ = +∞ on T_0 = J∪N, φ = β_i on K_i, φ = 0 elsewhere. All mirrors c < 0 are left-admissible for φ, because a point z < c lies in J (then 2c−z lies in J) or φ(z) = 0. With T_0 and this weight b in the place of T the same proof gives A_{−x}(T,T′) ≤ A^b_{−x}(T_0,T′) ≤ A^b_{x′}(T_0,T′) [ε_s → 0, because the components of F have a positive distance from T_0]; and since r, λ ≥ b, every bound of Theorem J* for A_{x′} is a bound for A^b_{x′}(T_0,T′). (For A_{x′}(T,T′) itself the statement would be false in this case; example in F1 of `audit_hostile_jstar.md`.)]

**Corollary 5 (far weights inside (0,s_0)).** *Let s_0 ∈ [0,2x_1], A ≥ s_0, [FIX JS-C2: the hypothesis A ≥ s_0 can be omitted, see 1.2 of the audit] and suppose only that N has no point with a distance in (0,s_0) on the right of K; components of F may be there. Theorem J\* remains true, if r is replaced on (0,s_0) by its monotone majorant r°(t) = sup{r(s) : t ≤ s < s_0}.* (r° is again an upper semicontinuous step function, r° ≥ r.) So a small component close to K may be treated as a part of F with its bound β_i; at x_1 it costs its own harmonic measure and, for x_1 > 0, the interval between K and this component. [Proof: (W3) holds for r° by definition; (W2) holds, because r° ≥ r; in (W1) only values r(u+v) with u+v > A ≥ s_0 occur. In 2.2 (α) z and its image are not in N ∪ K, so φ(z) = r°(s) ≤ r°(t) = φ(image); the rest of Section 2 does not use the free interval.]

*Relation to Theorem J⁺ of [P].* J⁺ has the ranges A = a, A′ = a′ for all x_1, but it needs arbitrarily long mirrors and the additional weights e_R, e_L that they force. Here the mirrors have v ≤ 1+s_0, and there are no additional weights.

## 2. Proof
As in [J] (β_i+2ε in the place of β_i, ε → 0 at the end) A_x(T,T′) ≤ A^ℓ_x(T_0,T′) for ℓ ≥ β_i on K_i, and by Theorem P of [P] it is enough to carry the points of ℝ∖T_0 and the points x in question to x_1 by admissible steps, with mirrors in a compact subset of ℝ∖{0} and with a number of steps that is bounded for bounded y. φ = +∞ on T_0, φ = ℓ off T_0.

**2.1. Inequalities.** For s, u > 0:
 (W1) λ(u) ≥ r(u+v) for A ≤ v ≤ 1+s_0; (W2) r(s) ≥ λ(s+v′) for A′ ≤ v′ ≤ 1; (W3) r(t) ≥ r(s) for 0 < t < s < s_0.
(W1): b_R(u+v) ≤ b_R[u+A,u+1+s_0]; b_L[u+v+A′,…] ≤ B_L(u+v+A′) ≤ B_L(u+A+A′); B_R(u+v+A+A′) ≤ B_R(u+2A+A′); B_L(u+v+A+2A′) ≤ B_L(u+A+A′).
(W2): b_L(s+v′) ≤ b_L[s+A′,s+1]; b_R[s+v′+A,…] ≤ B_R(s+v′+A) ≤ B_R(s+A+A′); B_L(s+v′+A+A′) ≤ B_L(s+A+2A′); B_R(s+v′+2A+A′) ≤ B_R(s+A+A′).
(W3): b_R(s) = 0 for s < s_0; [s+A′,s_0+1] ⊂ [t+A′,s_0+1]; B_R and B_L are nonincreasing. ∎

    40|**2.2. The mirrors.** *For v ∈ [A,1+s_0] the mirror c = v/2 is right-admissible; for v′ ∈ [A′,1] the mirror c = −v′/2 is left-admissible.*
*Right.* Let z > c = v/2. If z ∈ K, then v < 1 and v−z ∈ [v−½,c) ⊂ K. Let z = ½+s, s > 0; its image is v−½−s.
 (α) s < v−1 (only for v > 1). As z > c, s > (v−1)/2. The image is ½+t with t = v−1−s ∈ (0,s), and s < v−1 ≤ s_0; so z and the image are not in T, and φ(z) = r(s) ≤ r(t) by (W3).
 (β) v−1 ≤ s ≤ v: the image lies in K.
 (γ) s > v ≥ A: z ∉ N_R. The image is −½−u with u = s−v > 0; if it lies in N_L, there is nothing to show; otherwise φ(image) = λ(u) ≥ r(u+v) = φ(z) by (W1).
Points of N_R have s_0 ≤ s ≤ A, so they are in case (β).
*Left.* Let z < −v′/2. If z ∈ K, then −v′−z ∈ (−v′/2, ½−v′] ⊂ K. Let z = −½−u. If u ≤ v′, the image −v′+½+u lies in K; this is so on N_L. If u > v′, the image is ½+(u−v′); it lies in N_R, or φ(image) = r(u−v′) ≥ λ(u) = φ(z) by (W2). ∎

**2.3. The steps.** *Right points y = ½+s.*
 (i) s ≤ a′+s_0: the mirror with v = a+s ∈ [a,1+s_0] ⊂ [A,1+s_0] carries y to v−½−s = x_1.
    50| (ii) a′+s_0 < s ≤ 1+a+s_0: put v = max{A,s−a} and v′ = a′+s−v. Then v ≤ 1+s_0. If v = s−a, then v′ = a+a′ = 1; if v = A ≥ s−a, then v′ ≤ 1 and v′ > 2a′+s_0−A ≥ A′. So both mirrors are admissible. The first one carries y to z_1 = v−½−s; since v ≤ s+a′−A′ < s+a, z_1 < −v′/2 [2z_1+v′ = v+a′−1−s = v−a−s < 0], and the second one carries z_1 to −v′−z_1 = ½−a′ = x_1.
 (iii) s > 1+a+s_0: v = 1 carries y to −½−(s−1).
*Left points y = −½−u.*
 (i′) u ≤ a: the left mirror with v′ = a′+u ∈ [a′,1] carries y to −v′+½+u = x_1.
 (ii′) a < u ≤ 2+s_0−a: put v′ = max{A′,a+u−1−s_0} ≤ 1 and v = a+u−v′. If v′ = a+u−1−s_0, then v = 1+s_0. Otherwise v ≤ 1+s_0 and v > 2a−A′ ≥ 1−A′ ≥ A [2a ≥ 1; A+A′ ≤ a+a′ = 1]. The left mirror carries y to z_1 = ½+u−v′; z_1 > v/2, because 2z_1−v = 1+u−v′−a = a′+u−v′ > a′+a−1 = 0; the right mirror carries z_1 to v−z_1 = a−½ = x_1.
 (iii′) u > 2+s_0−a: v′ = 1 carries y to ½+(u−1).
The steps (iii), (iii′) reduce the distance by 1. All |c| lie between ½min{A,A′} and ½(1+s_0). This proves the statement for x_1; the points of N are carried by the same steps. Let x ∈ K, x > x_1, x ≥ A−x_1: the right mirror with v = x+x_1 ∈ [A,1) carries x to x_1. Let x ≤ −x_1−A′: the left mirror with v′ = −(x+x_1) ∈ [A′,1) carries x to x_1. ∎
[In (α) a point of F at a distance < s_0 on the right is excluded by the choice of s_0. (i) for s ≤ a′ uses only v ≤ 1.]

## 3. Numbers [numerical, code/jstar.py]
Cost (in units of β) of ONE short component (length .04) on the right with outer distance q, or of a component [p,q]; first number: x_1 = 0, second: the largest value over 0 ≤ x_1 ≤ .16, in brackets: J⁺⁺ at x_1 = ±.16. ([FIX JS-C1:] At x_1 = 1/6, q = 1: .220 instead of .663; at −1/6: .467 instead of .684.) The best bound for every x ∈ K, all statements of the theorem used: code/jstar2.py.
    60|q = 1: .336, .336 (.657, .678); [.6,1.06]: .539, .539 (.729, .735); [.6,.8]: .310, .310 (.543, .590); [.7,1.3]: .707, .707 (.800, .798); q = 1.5: .401, .56 (.789, .794); q = 2: .757, .766 (.845, .847).
The conditions (W1)–(W3), the admissibility and the steps were also checked on 600 random configurations (242 200 conditions, none violated). An optimization over all schemes with two ranges [A,B], [A′,B′] and the exact closure of the weights (code/jopt.py) gives nothing better for components on one side.
