Curated by Paata Ivanisvili

# Blind reconstruction, part 4 (N121, second target): Theorems 7, 8, 9

22 December 2026. Started 10:10 PT. FIRST VERSION. Level 1.
**Read:** the rules, `blind_statements_A_part4.md` (md5 51e1014684b67e451377445e32ba3838), `centroid-circumcentre-3/blind_statements_A.md` (md5 410f471e235b7939943288f428500994), and my own `blind_reconstruction_A_part3.md` (quoted as [P3]). Nothing else in the two folders was listed or opened; the hints were not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 7 | NOT RECONSTRUCTED so far | – |
| Theorem 8(a) | NOT RECONSTRUCTED so far | – |
| Theorem 8(b), all d | **VALID**, complete proof | §2 |
| Theorem 8(c), all d | **VALID**, complete proof | §3 |
| Theorem 9, with the equality case | **VALID**, complete proof | §4 |

## 1. The basic configuration in the plane

Let o = 0. The set A = {x ∈ K: |x| = R} is compact and 0 ∈ conv A (this characterizes the smallest ball). Fix a unit vector; choose coordinates (x_1,x_2) such that it is e_1, and let a = h_K(e_1), b = h_K(−e_1). As 0 ∈ K, a, b ≥ 0 and w_K(e_1) = a+b. Points of the circle with x_2 ≥ 0 are called upper, those with x_2 ≤ 0 lower.

**Lemma 1.** Suppose (−R,0) ∉ A. After a reflection x_2 → −x_2, if necessary, there are a lower point P_2 = (−c,−(R²−c²)^{1/2}) ∈ A and an upper point P_1 = (p,(R²−p²)^{1/2}) ∈ A with 0 ≤ c ≤ b, c < R and −b ≤ p ≤ c.
*Proof.* Since 0 ∈ conv A, the half-plane x_1 ≤ 0 contains a point of A; by reflection we may assume that there is a lower one. Let P_2 be the lower point of A in {x_1 ≤ 0} with the smallest x_1 = −c. Then 0 ≤ c ≤ b and c < R. Let H be the closed half-plane bounded by the line ℝP_2 that contains (−R,0). If A∩H = {P_2}, then in 0 = Σλ_jP_j (λ_j > 0) the components orthogonal to ℝP_2 show that only P_2 occurs, which is impossible. So there is P_1 ∈ A∩H, P_1 ≠ P_2. It lies on the arc from P_2 through (−R,0) to −P_2 = (c,(R²−c²)^{1/2}). By the choice of P_2 it is not a lower point with x_1 < −c. So it is an upper point with x_1 = p ≤ c, and p ≥ −b because P_1 ∈ K. ∎

If (−R,0) ∈ A, then b = R ≥ a.

## 2. Theorem 8(b)

**d ≥ 2, the inequality with 1.** i is an interior point of K and o ∈ K. So |⟨i−o,u⟩| < w_K(u).

**d = 2.** We show i_1 ≤ (a+b)/2 (with −u in the place of u this gives the claim). B(i,r) ⊂ K gives i_1 ≤ a−r. If a ≤ b, then i_1 < a ≤ (a+b)/2. Let a > b; then (−R,0) ∉ A, and we take P_1, P_2 from Lemma 1. *Claim:* i_1 ≤ b+r. Then 2i_1 ≤ (a−r)+(b+r) = a+b.
Suppose i_1 > b+r. The points i ± re_2 lie in B(0,R), so |i_2 ± r| ≤ (R²−i_1²)^{1/2} < (R²−b²)^{1/2}. Since |p| ≤ b and c ≤ b, the second coordinates of P_1 − i and i − P_2 are larger than r, and so are the numbers i_1−p and i_1+c. Let n be the outer normal of a common supporting line of K and B(i,r), that is, ⟨x−i,n⟩ ≤ r on K. If n_1 ≤ 0 and n_2 ≥ 0, then ⟨P_1−i,n⟩ = (i_1−p)|n_1| + ((R²−p²)^{1/2}−i_2)n_2 > r(|n_1|+|n_2|) ≥ r, a contradiction. If n_1 ≤ 0 and n_2 ≤ 0, use P_2 in the same way. So n_1 > 0 for all these normals, and 0 is not in their convex hull. This contradicts the maximality of r. ∎

*Equality.* Let K = conv{(0,±1),(δ,±(1−δ²))} with small δ > 0. K lies in the unit disc and contains (0,±1), so o = 0. K lies in the strip 0 ≤ x_1 ≤ δ and contains a disc of radius δ/2, so r = δ/2 and i_1 = δ/2 = ½w_K(e_1).

**d ≥ 3, optimality.** Let M = conv({(0,±e)} ∪ {δ}×(1−δ²)B^{d−2}) ⊂ ℝ×ℝ^{d−2}, e a unit vector of ℝ^{d−2}, B^{d−2} its unit ball. As before the circumcentre of M is 0. Let K_ε = {(x,z): x ∈ M, |z| ≤ ε(1+x_1)} ⊂ ℝ^d. A ball in K_ε with centre (x,z) has radius at most ε(1+x_1). For every x in the relative interior of M and small ε there is a ball with centre (x,0) and radius ε(1+x_1)(1+ε²)^{−1/2}. So the first coordinates of the incentres of K_ε tend to δ = max x_1 for ε → 0. The circumcentre depends continuously on the body, so it tends to 0. As w_{K_ε}(e_1) = δ, the quotient tends to 1. ∎

## 3. Theorem 8(c)

For almost every θ let x(θ) ∈ K be the point with ⟨x(θ),θ⟩ = h_K(θ). Then x(θ) = ∇h_K(θ), and s(K) = ∫x(θ)dσ(θ). (Divergence theorem for the 1-homogeneous function h_K: ∫_Bh_K... = the two formulas have the same value.)

**The inequality with 1, all d.** ⟨s(K),u⟩ is the mean of ⟨x(θ),u⟩ ≤ h_K(u), and it is not equal to h_K(u), because the points x(θ) do not all lie in one hyperplane. So s(K) is an interior point of K. As o ∈ K, |⟨s(K)−o,u⟩| < w_K(u).

**d = 2.** We use the configuration of §1 and show s_1 < (a+b)/2. If a ≤ b, then s_1 < a ≤ (a+b)/2. Let a > b, so b < R. K = {(t,y): −b ≤ t ≤ a, f_−(t) ≤ y ≤ f_+(t)} with f_+ concave and f_− convex. For −b < t < a the set of the directions θ with x_1(θ) > t is an arc whose end points are the outer normals at (t,f_±(t)); its length is π + D(t), D(t) = arctan f_+′(t) − arctan f_−′(t) (for almost every t). Hence
 s_1 = a − ∫_{−b}^a(1 − (π+D(t))/(2π))dt = (a−b)/2 + (1/2π)∫_{−b}^aD(t)dt,
and the claim is
 (1) ∫_{−b}^aD(t)dt < 2πb.
Always D < π, and D is non-increasing. Let P_1, P_2 be as in Lemma 1. As f_+(t) ≤ (R²−t²)^{1/2} with equality at t = p, we have arctan f_+′(t) ≤ −arcsin(p/R) for t ≥ p. In the same way −arctan f_−′(t) ≤ arcsin(c/R) for t ≥ −c. Let m = max(p,−c) ∈ [−b,b]. Then
 (2) ∫_{−b}^aD dt ≤ π(b+m) + (R−m)(arcsin(c/R) − arcsin(p/R)).
Let Q(q) = π(b−q) − (R−q)(arcsin(b/R) − arcsin(q/R)) for |q| ≤ b. Q is concave: with R = 1, Q′(q) = −π + arcsin b − arcsin q + ((1−q)/(1+q))^{1/2} is decreasing. Q(b) = 0 and Q(−b) = 2πb − 2(R+b)arcsin(b/R) ≥ 0, because arcsin(b/R) ≤ πb/(2R) and b ≤ R. So Q ≥ 0. If m = p, the right side of (2) is at most π(b+p) + π(b−p) = 2πb, by c ≤ b and Q(p) ≥ 0. If m = −c, then −arcsin(p/R) ≤ arcsin(b/R), and the right side is at most π(b−c) + π(b+c) = 2πb by Q(−c) ≥ 0. This is (1) with ≤. *Strictness:* if m > −b, then D < π on (−b,m) gives <. If m = −b < 0, then c = b, p = −b, and Q(−b) > 0 because b < R. If b = 0, then c = p = 0 and f_± touch the circle at t = 0, so ±f_±(t) < R for t > 0 and D(t) < 0 for t > 0. ∎

*Optimality of ½ for d = 2.* The trapezoids conv{(0,±1),(δ,±(1−δ²))}: the outer normals of the two slanted sides tend to ±e_2 for δ → 0 (slope O(δ)), so the measure of the directions with x_1(θ) = δ tends to ½ and s_1/δ → ½, while w_K(e_1) = δ and o = 0.

*Optimality of 1 for d ≥ 3.* Let K = conv({0}×{±e} ∪ {δ}×(1−τ)B^{d−1}) ⊂ ℝ×ℝ^{d−1}, e a unit vector of ℝ^{d−1}, 0 < τ < 1 and δ² ≤ τ. Then K ⊂ B, o = 0, w_K(e_1) = δ. Fix τ, let δ → 0. For θ = (θ_1,θ′) with θ′ outside the closed normal cones N_± of conv({±e} ∪ (1−τ)B^{d−1}) at ±e, the point x(θ) belongs to {δ}×(1−τ)B^{d−1} for small δ. So s_1/δ tends to at least 1 − σ{θ: θ′ ∈ N_+∪N_−}. For τ → 0 the cones N_± shrink to the rays through ±e, and since d−1 ≥ 2 this measure tends to 0. So the quotient tends to 1. ∎

## 4. Theorem 9

Let o = 0, D = diam K, and assume s := s(K) ≠ 0. Choose the coordinates such that s = |s|e_1. In the plane s = (1/π)∫_0^{2π}h_K(φ)(cos φ,sin φ)dφ, so
 (3) π|s| = ∫_{−π/2}^{π/2}h_K(φ)cos φ dφ − J_K, J_K = ∫_{−π/2}^{π/2}h_K(φ+π)cos φ dφ.
As K ⊂ B(0,R), the first integral is at most 2R. Let R = 1.

*Lower bound of J_K.* If (−1,0) ∈ A, then h_K(φ+π) ≥ cos φ and J_K ≥ π/2. Otherwise let P_1 = (−sin β_1,cos β_1), P_2 = (−sin β_2,−cos β_2) be the points of Lemma 1; then |β_1| < π/2, 0 ≤ β_2 < π/2, and p ≤ c means β_1+β_2 ≥ 0. With the direction φ+π, that is −(cos φ,sin φ), we get ⟨P_1,·⟩ = sin(β_1−φ), ⟨P_2,·⟩ = sin(β_2+φ). Let ω = (β_1+β_2)/2 ∈ [0,π/2), ε = (β_1−β_2)/2; |ε| ≤ π/2−ω. For φ < ε use P_1, for φ > ε use P_2:
 J_K ≥ ∫_{−π/2}^{ε}sin(β_1−φ)cos φ dφ + ∫_ε^{π/2}sin(β_2+φ)cos φ dφ
 = ½[(π/2+ε)sin β_1 + (π/2−ε)sin β_2 + cos β_1 + cos β_2] = (π/2)sin ω cos ε + cos ω·k(ε) =: J(ω,ε), k(ε) = cos ε + ε sin ε.
k is even and increasing on [0,π/2], k(0) = 1. The distance of P_1 and P_2 is 2cos ω, so D ≥ 2cos ω. By Jung's theorem D ≥ √3.

*Claim:* J(ω,ε) ≥ 2 − D/2, with equality only for ω = ε = 0, D = 2. Let ω_0 ∈ [0,π/6] with 2cos ω_0 = D; so ω_0 ≤ ω ≤ π/2−|ε|. For fixed ε, J is concave in ω. So it is enough to look at the end points.
(i) ω = π/2−|ε|: J = (π/2)cos²ε + |ε|sin²ε + sin|ε|cos ε, and J − π/2 = sin|ε|(cos ε − (π/2−|ε|)sin|ε|) ≥ 0, because π/2−|ε| ≤ cot|ε|. And π/2 > 2 − √3/2 ≥ 2 − D/2.
(ii) ω = ω_0: we need N(ω_0) := (π/2)sin ω_0 cos ε + cos ω_0(1+k(ε)) ≥ 2. N is concave in ω_0 ∈ [0,π/6]. N(0) = 1+k(ε) ≥ 2 with equality only for ε = 0. N(π/6) = (π/4)cos ε + (√3/2)(1+k(ε)) > 2: if cos ε ≥ 0.35, then N(π/6) ≥ √3 + 0.27 > 2; if cos ε < 0.35, then |ε| > 1.21, k(ε) > k(1.21) > 1.48 and N(π/6) > 0.866·2.48 > 2. So N ≥ 2, with equality only for ω_0 = ε = 0.
If (−1,0) ∈ A, then J_K ≥ π/2 > 2 − D/2 as in (i).

So π|s| ≤ 2 − J_K ≤ D/2, that is |s| ≤ D/(2π), and D ≤ 2R gives |s| ≤ R/π.

*Equality.* If |s| = D/(2π), then ω = ω_0 = ε = 0, D = 2, P_1 = (0,1), P_2 = (0,−1), h_K = 1 on the directions |φ| < π/2, and h_K(φ+π) = |sin φ|. This is the support function of the half-disc {|x| ≤ 1, x_1 ≥ 0}. If |s| = R/π, then D/(2π) ≥ R/π, so D = 2R and we have the same case. Conversely for this half-disc (3) gives π|s| = 2 − 1 = 1 = R = D/2. ∎
