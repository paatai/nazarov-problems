Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/NEAR_MIRRORS_FINAL_A.md` (md5 dac6f6dfa8a4090f042deaecfc3e2849). Valid as it stands (hostile audit D3); nothing is changed. **This text has the hostile audit only; there is no blind reconstruction of it.** "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, "POINT_REFLECTION_FINAL_A.md" in `../../abn-exponent-4/P_point_reflection/`, "weighted_reflection.md" in `../../abn-exponent-4/R_reflection/`; the other texts of this line are in this folder. The programs named code/... and code_D/... are not in this folder. See `../AUDIT.md`.

# N131: reflection to one point with near mirrors only (Theorem J⁺⁺) (fourth round, constructor A)

**Status.** 30 December 2026. Complete proof, relative to Theorem P of POINT_REFLECTION_FINAL_A.md ("[P]"). No computer. The numbers in Section 3 are numerical illustrations and are not used.

*What is new compared with Theorem J⁺ of [P].* The far mirrors (functions e_R, e_L) are not needed, and the forced weights are the exact images of the far components and not monotone majorants. For far components on ONE side the exit weights become much smaller at distances between 1 and 2 (in units of the long component).

## 0. Setting
As in [P], Sections 0 and 2: K = [−½,½], T = K∪N∪F; N = components whose points have distance ≤ ϱ from K (both sides, any such set), F = K_1∪…∪K_n the other components; a right component of F is ½+[p_i,q_i], a left one −½−[p_i,q_i]. T_0 = K∪N; T′ a finite union, |T′| = 1; β_i ≥ 0 with A_y(T,T′) ≤ β_i uniformly on K_i. Admissible mirrors and steps, A^ℓ_x, u_S, E_x as in [P], Section 0. (If q_i ≤ ϱ, K_i belongs to N; but a component may also be treated as a component of F when it lies near K.) For s > 0:
 b_R(s) = max{β_i : i right, p_i ≤ s ≤ q_i}, B_R(s) = max{β_i : i right, q_i ≥ s}, for 0 < v ≤ v′: b_R[s+v,s+v′] = max{β_i : i right, p_i ≤ s+v′, q_i ≥ s+v}; b_L, B_L for the left components; max ∅ = 0.
    10|
## 1. The theorem
**Theorem J⁺⁺.** *Let x_1 be a number with |x_1| ≤ ½−ϱ, h = ½−|x_1| > 0 (so h ≥ ϱ), and let ℓ be the weight on ℝ∖T_0 with the values*
 (1.1) at ½+s: r(s) = max{ b_R(s), B_R(s+2h), b_L[s+h,s+1], B_L(s+3h) },
 (1.2) at −½−u: λ(u) = max{ b_L(u), B_L(u+2h), b_R[u+h,u+1], B_R(u+3h) }   (s, u > 0).
(a) *A_{x_1}(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ) (exit from T_0). The same bound holds for A_x(T,T′), x ∈ N.*
(b) *If 1/6 ≤ x_1 ≤ ½−ϱ, the same bound holds for A_x(T,T′), x ∈ [x_1,½]; if 1/6 ≤ −x_1 ≤ ½−ϱ, it holds for x ∈ [−½,x_1].*

*Proof.* As in [P], Section 3 (replace β_i by β_i+2ε and let ε → 0 at the end), A_x(T,T′) ≤ A^ℓ_x(T_0,T′) for every weight ℓ ≥ β_i on K_i. By Theorem P of [P] it is enough to carry the points of ℝ∖T_0 (and the points x in question) to x_1 by admissible steps, with a number of steps and with mirrors that are bounded for bounded y. Let φ = +∞ on T_0, φ = ℓ off T_0.

**1.1. Two inequalities.** (1.3) λ(u) ≥ r(u+v) and r(u) ≥ λ(u+v) *for u > 0, h ≤ v ≤ 1.*
    20|The four terms of r(u+v): b_R(u+v) ≤ b_R[u+h,u+1], because h ≤ v ≤ 1; B_R(u+v+2h) ≤ B_R(u+3h); b_L[u+v+h,u+v+1] ≤ B_L(u+2h), because v+h ≥ 2h; B_L(u+v+3h) ≤ B_L(u+2h). The second inequality is the first one with left and right exchanged. ∎

**1.2. The mirrors.** *For v ∈ [h,1] the mirror c = v/2 is right-admissible, and c = −v/2 is left-admissible.*
Let c = v/2 ≤ ½ and z > c. If z ∈ K, then 2c−z ∈ [v−½,c) ⊂ K. Let z = ½+s, s > 0; 2c−z = v−½−s < c. If s ≤ v, this point lies in K; this is the case for all z ∈ N, since s ≤ ϱ ≤ h ≤ v. If s > v, then z ∉ T_0, and 2c−z = −½−u with u = s−v > 0; if this point lies in N, there is nothing to show, otherwise φ(2c−z) = λ(u) ≥ r(u+v) = φ(z) by (1.3). So φ(2c−z) ≥ φ(z) in all cases. The left mirrors in the same way. ∎

**1.3. The steps.** Put a = ½+x_1, a′ = ½−x_1; h = min(a,a′), a, a′ ≤ 1. Let y = ½+s, s > 0.
(i) s ≤ a′: the right mirror with v = a+s ∈ [h,1] carries y to v−½−s = x_1.
(ii) a′ < s ≤ 1+a: let v = max{h,s−a} ∈ [h,1]. As s > a′ ≥ h, u := s−v satisfies 0 < u ≤ a. The right mirror carries y to −½−u, and then the left mirror with v′ = a′+u ∈ [h,1] carries −½−u to −v′+½+u = x_1.
(iii) s > 1+a: the right mirror with v = 1 carries y to −½−(s−1), and s−1 > 0. 
    30|For the points y = −½−u the same statements hold with left and right, a and a′ exchanged. So every step of type (iii) reduces the distance from K by 1, and after at most |y|+1 such steps (i) or (ii) (or its mirror image) applies. All mirrors lie in the compact set {h/2 ≤ |c| ≤ ½}. This proves (a) for x_1; a point of N has distance ≤ ϱ ≤ h from K and is carried to x_1 by (i) (or its mirror image).
(b) Let 1/6 ≤ x_1 ≤ x ≤ ½. The right mirror with v = x+x_1 carries x to x_1. Here h = ½−x_1 ≤ 2x_1 ≤ v ≤ 1. ∎

**Corollary 1.** *Let ϱ ≤ 1/3, and let 𝔅 be the maximum of the bounds (a) over |x_1| ≤ 1/6. If 𝔅 ≤ ½|T| and β_i ≤ ½|T| for all i, then A(T,T′) ≤ ½|T||T′|.* [All points of K with |x| > 1/6 are covered by (b) with x_1 = ±1/6. Remark in Section 1 of [P], applied to the class of T without weight.] For |x_1| < 1/6 one may also use the smaller one of the two bounds of Theorem J⁺(a) and of Theorem J⁺⁺; at x_1 = ±1/6 the smaller one of Theorem J⁺⁺ and Theorem J⁺(c).

**Corollary 2 (additional weights near K).** *Let g ≥ 0 be an upper semicontinuous step function on ℝ∖T_0 that vanishes at all points with a distance > h from K. Theorem J⁺⁺ holds also with max{ℓ,g} in the place of ℓ, as a bound for A^{max{ℓ,g}}_{x}(T_0,T′).* [In 1.2 a point z ∉ T_0 with g(z) > 0 and z > c has s ≤ h ≤ v, so its image lies in K; at the image points a larger φ does no harm.] So ghost zones of width ≤ h next to K and near the components of N cost only their own harmonic measure, for every T′.

    40|## 2. One small far component
Let F be ONE component on the right with p_1 = p, q_1 = q and bound β, x_1 = 0 (h = ½, ϱ ≤ ½). Then ℓ = β on K_1, on the right for s < q−1, on the left for p−1 ≤ u ≤ q−½ and for u < q−3/2, and ℓ = 0 elsewhere. In particular there is no additional weight if q ≤ ½. For exits from K and with P(s) = (2/π)arctan((s/(1+s))^{1/2}), P(s) = 0 for s ≤ 0, the cost at x_1 = 0 is, up to the harmonic measure of K_1 and up to O((q−p)^{1/2}),
 (2.1) β·c⁺(q), c⁺(q) = P(q−½)+P(q−3/2).
[For q ≤ 1: P(q−½). For 1 < q ≤ 3/2: right P(q−1), left P(q−½)−P(q−1). For q > 3/2 the part u < q−3/2 on the left is added; q−3/2 < q−1.] 

*If N is not empty,* the exit is from T_0: E^{T_0}_0ℓ = E^K_0ℓ̂, ℓ̂ = ℓ off N, and on N ℓ̂(z) = E^{T_0}_zℓ ≤ β; so (2.1) has to be increased by at most β·P_0(exit from K into N). [Example: q = .6, N = [−.99,−.605]: .233β instead of .186β.]
*For several components on one or on both sides* ℓ is the maximum of the weights of the single components, so the cost is at most the sum of the single costs.

## 3. Numbers [numerical, code/jq2.py]
c⁺(q) for a component on one side; in brackets the factor of Theorem J⁺: q = ½: 0; .6: .186; .8: .285; 1: .333; 1.2: .363 (.610); 1.35: .379 (.679); 1.5: .392 (.725); 1.75: .675 (.777); 2: .753 (.811); 2.5: .828 (.855); 3: .866 (.883); 5: .928 (.933). With the bound β = |hull T′|·max_{K_1}u_T ≈ |hull T′|·½X(q)|K_1|, X(q) = (q+½)/(q(q+1))^{1/2}, a one-sided far component closes for q ≤ 3/2 if |hull T′| ≤ 2.45. The mirror conditions were also checked on random sets (211 200 conditions, none violated).
