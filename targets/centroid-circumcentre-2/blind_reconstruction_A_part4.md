Curated by Paata Ivanisvili

# Blind reconstruction, part 4 (N121, second target): Theorems 7, 8, 9

22 December 2026. Started 10:10 PT. First version with Theorems 8(b), 8(c), 9: 10:50 PT; all proofs on file 11:02 PT. FINAL VERSION, 11:09 PT. Level 1.
**Read:** the rules, `blind_statements_A_part4.md` (md5 51e1014684b67e451377445e32ba3838), `centroid-circumcentre-3/blind_statements_A.md` (md5 410f471e235b7939943288f428500994), and my own `blind_reconstruction_A_part3.md` (quoted as [P3]). Nothing else in the two folders was listed or opened; the hints were not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 7, all d ≥ 2, with optimality | **VALID**, complete proof | §2 |
| Theorem 8(a), all d ≥ 2, with optimality | **VALID**, complete proof | §3, §2.3 |
| Theorem 8(b), all d | **VALID**, complete proof | §4 |
| Theorem 8(c), all d | **VALID**, complete proof | §5 |
| Theorem 9, with the equality case | **VALID**, complete proof | §6 |

No correction of the statements is needed. d ≥ 3 and d = 2 need different proofs in Theorems 7 and 8(a). The main tool for d ≥ 3 is a linear map M with trace 1 that sends B(o,R) into K (Lemma 1); for d = 2 it is the monotonicity in Lemma 3.

## 1. Tools

Let o = 0 and A = {x ∈ K: |x| = R}. A is compact and 0 ∈ conv A (this characterizes the smallest ball). Fix a unit vector u and coordinates with u = e_1. Let a = h_K(e_1), b = h_K(−e_1). As 0 ∈ K ⊂ B(0,R), 0 ≤ a, b ≤ R and w_K(e_1) = a+b. For each of the points z = c(∂K), g, i, s(K) it is enough to bound z_1 from above; −u in the place of u gives the other half.

**Lemma 1 (the map M).** Write 0 = Σλ_jP_j with P_j ∈ A, λ_j > 0, Σλ_j = 1 (a finite sum), and let Mx = R^{−2}Σλ_j⟨P_j,x⟩P_j. Then M is symmetric, positive semidefinite, tr M = 1, and Mx ∈ K for every x with |x| ≤ R. Let p_j be the first coordinate of P_j and Λ = Σ_{p_j<0}λ_j. Then Λ < 1 and
 (1.1) ⟨Mx,e_1⟩ ≤ 2bΛ for |x| ≤ R; (1.2) M_11 := ⟨Me_1,e_1⟩ ≤ ab/R².
*Proof.* As Σλ_jP_j = 0, Mx = Σλ_j(1+s_j)P_j with s_j = ⟨P_j,x⟩/R² ∈ [−1,1], and Σλ_j(1+s_j) = 1. So Mx ∈ conv A ⊂ K. The first coordinate of Mx is Σλ_js_jp_j ≤ Σλ_j|p_j| = 2Σ_{p_j<0}λ_j|p_j| ≤ 2bΛ, because Σλ_jp_j = 0 and p_j ≥ −b. For the same reason not all p_j are negative. From (p_j+b)(a−p_j) ≥ 0 we get Σλ_jp_j² ≤ ab. ∎

**Lemma 2 (d = 2).** Suppose (−R,0) ∉ A. After a reflection x_2 → −x_2, if necessary, there are points P_2 = (−c,−(R²−c²)^{1/2}) and P_1 = (p,(R²−p²)^{1/2}) in A with 0 ≤ c ≤ b, c < R and −b ≤ p ≤ c.
*Proof.* Call points of the circle with x_2 ≤ 0 lower. Since 0 ∈ conv A, A has a point with x_1 ≤ 0; by reflection we may assume that there is a lower one. Let P_2 be the lower point of A in {x_1 ≤ 0} with the smallest first coordinate −c. Then 0 ≤ c ≤ b and c < R. Let H be the closed half-plane bounded by ℝP_2 that contains (−R,0). If A∩H = {P_2}, then in 0 = Σλ_jP_j the components orthogonal to P_2 show that only P_2 occurs; this is impossible. So there is P_1 ∈ A∩H, P_1 ≠ P_2, on the arc from P_2 through (−R,0) to −P_2 = (c,(R²−c²)^{1/2}). By the choice of P_2 it is not a lower point with first coordinate < −c. So it has x_2 > 0 and first coordinate p ≤ c, and p ≥ −b. ∎

**Lemma 3 (d = 2).** Let a > b. Write K = {−b ≤ t ≤ a, f_−(t) ≤ x_2 ≤ f_+(t)} (t = x_1), f_+ concave, f_− convex, ℓ = f_+−f_−. Then f_+ is strictly decreasing, f_− strictly increasing and ℓ strictly decreasing on [b,a].
*Proof.* b < a ≤ R, so (−R,0) ∉ A and we have P_1, P_2 as in Lemma 2. For b < t < a: f_+(t) ≤ (R²−t²)^{1/2} < (R²−p²)^{1/2} = f_+(p), because |p| ≤ b < t. Since f_+ is concave and p < t, it is strictly decreasing on [t,a]. In the same way f_−(t) > f_−(−c), −c < t. ∎

If a ≤ b, then z_1 < a ≤ (a+b)/2 for each of the four points (they are interior points of K; for s(K) see §5). So for d = 2 we may always assume a > b. Then m := (a+b)/2 is the midpoint of [b,a].

## 2. Theorem 7

Let c = c(∂K), k = |K|/|∂K|, let E be the mean over ∂K with respect to S, and ψ(x) = a−x_1 ≥ 0 on K.

### 2.1. The inequality for d ≥ 3

**Step 1.** (2.1) a − ⟨Mc,e_1⟩ ≤ E[ψ(d−1+⟨Mν,ν⟩)] + (d−1)k.
*Proof.* For 0 < λ < 1 let A_λ = (1−λ)I+λM, a symmetric positive definite matrix. By Lemma 1 A_λK ⊂ K. As in [P3, §1, Step 1], the nearest point map f_λ: ∂K → ∂(A_λK) is onto and 1-Lipschitz, so
 ∫_{∂(A_λK)}ψ dS ≤ ∫_{∂K}ψ(f_λ(x))dS ≤ ∫_{∂K}(ψ(x) + dist(x,A_λK))dS.
On the left substitute A_λx. The surface element is multiplied by det(A_λ)|A_λ^{−1}ν| = 1 − λ(d−2+⟨Mν,ν⟩) + O(λ²), and ψ(A_λx) = ψ(x) − λ⟨Mx−x,e_1⟩.
On the right let x be a point with a unique supporting hyperplane, y = ⟨x−Mx,ν⟩; y ≥ 0 because Mx ∈ K. We have A_λ^{−1}(x−λyν) = x + λ(x−Mx−yν) + O(λ²), and x−Mx−yν is orthogonal to ν. As ∂K is differentiable at x, this point has distance o(λ) from K. So dist(x,A_λK) ≤ λy + o(λ). Also dist(x,A_λK) ≤ |x−A_λx| ≤ 2Rλ. Divide by λ, let λ → 0 and use dominated convergence:
 −∫[ψ(d−2+⟨Mν,ν⟩) + ⟨Mx−x,e_1⟩]dS ≤ ∫⟨x−Mx,ν⟩dS = ∫_Kdiv(x−Mx)dx = (d−1)|K|.
Since −∫⟨Mx−x,e_1⟩dS = |∂K|(a−⟨Mc,e_1⟩) − ∫ψ dS, this is (2.1). ∎

**Step 2.** The divergence theorem for ψe_1 and ψMe_1 gives E[ψν_1] = −k and E[ψ⟨Me_1,ν⟩] = −M_11k. Since M ≤ I and |ν+e_1|² = 2(1+ν_1),
 ⟨Mν,ν⟩ = ⟨M(ν+e_1),ν+e_1⟩ − 2⟨Me_1,ν⟩ − M_11 ≤ 2(1+ν_1) − 2⟨Me_1,ν⟩ − M_11.
Hence E[ψ⟨Mν,ν⟩] ≤ 2Eψ − 2k + 2M_11k. Moreover k = −E[ψν_1] ≤ Eψ. Insert this in (2.1); for d ≥ 3
 a − ⟨Mc,e_1⟩ ≤ (d+1)Eψ + (d−3)k + 2M_11k ≤ (2d−2)Eψ + 2M_11k.
As Eψ = a−c_1, we get
 (2.2) (2d−2)c_1 ≤ (2d−3)a + ⟨Mc,e_1⟩ + 2M_11k.
By (1.1), (1.2) and dk = E[h_K(ν)] ≤ R, the last two terms are at most 2bΛ + 2ab/(dR) ≤ (2Λ+2/d)b. If b > 0, this is smaller than (2+2/3)b < 3b ≤ (2d−3)b, so (2d−2)c_1 < (2d−3)(a+b).
If b = 0, then all p_j = 0, Me_1 = 0, and ⟨Mν,ν⟩ ≤ 1−ν_1² = 2(1+ν_1) − (1+ν_1)². So the right side of (2.2) can be diminished by E[ψ(1+ν_1)²]. This number is positive, because ν_1 > −1 and ψ > 0 on the part 0 < x_1 < a of ∂K. ∎

### 2.2. The inequality for d = 2

Let a > b. We show ∫_{∂K}(x_1−m)ds < 0. On the graph of f_+ over (b,a): (t−m)(1+f_+′²)^{1/2} ≤ t−m for t < m and ≤ (t−m)(1+|f_+′|) for t > m. As ∫_b^a(t−m)dt = 0, this graph contributes at most (a−m)(f_+(m)−f_+(a)). In the same way the graph of f_− contributes at most (a−m)(f_−(a)−f_−(m)), and the vertical segment at x_1 = a (possibly a point) contributes (a−m)ℓ(a). The sum is (a−m)ℓ(m). The part of ∂K in {x_1 ≤ b} connects (b,f_+(b)) and (b,f_−(b)), so its length is at least ℓ(b), and there x_1−m ≤ b−m = −(a−m). Together ∫_{∂K}(x_1−m)ds ≤ (a−m)(ℓ(m)−ℓ(b)) < 0 by Lemma 3. So c_1 < m = ½w_K(e_1). ∎

### 2.3. Optimality (also for Theorem 8(a))

*d ≥ 3.* Let 0 < ρ ≤ ½, 0 < δ ≤ ρ/2, C = conv({0} ∪ {δ}×ρB^{d−2}) ⊂ ℝ×ℝ^{d−2}, J = [−(1−ρ²),1−ρ²], and write points as (s,x_2,y) ∈ ℝ×ℝ×ℝ^{d−2}. Let
 K = conv({(0,±1,0)} ∪ {(s,x_2,y): (s,y) ∈ C, x_2 ∈ J}).
As (1−ρ²)²+ρ²+δ² ≤ 1, K ⊂ B(0,1); K contains (0,±1,0), so o = 0, R = 1. b = 0, a = δ = w_K(e_1). The section of K at height x_2 is C for x_2 ∈ J and is contained in C for all other x_2 ∈ [−1,1], since 0 ∈ C. So up to a relative error O(ρ²) in the volume K is J×C.
C is a (d−1)-dimensional cone with apex 0 and height δ, so the mean of s over C is ((d−1)/d)δ. For ρ → 0 this gives g_1/δ → (d−1)/d.
For fixed ρ and δ → 0: the base {s = δ} of C has the (d−2)-dimensional area ρ^{d−2}|B^{d−2}|, the lateral surface of C has the area (1+δ²/ρ²)^{1/2}ρ^{d−2}|B^{d−2}|, and the mean of s over it is ((d−2)/(d−1))δ. The parts of ∂K with |x_2| ≥ 1−ρ² have together at most the area 2ρ²|∂C|+4|C|, by monotonicity, and |C| = O(δ). So for δ → 0 and then ρ → 0
 c_1/δ → ½(1+(d−2)/(d−1)) = (2d−3)/(2d−2). ∎
*d = 2.* Let K = conv{(0,±1),(δ,±(1−δ²))}. Again o = 0, b = 0, a = δ. For δ → 0 the two vertical sides carry all but O(δ) of the length and have almost the same length, so c_1/δ → ½; and g_1/δ → ½. ∎

## 3. Theorem 8(a)

**d ≥ 3.** Let X(x) = Mx−x. For x ∈ ∂K, ⟨X(x),ν⟩ = ⟨Mx,ν⟩−h_K(ν) ≤ 0. So
 0 ≥ ∫_{∂K}ψ⟨X,ν⟩dS = ∫_Kdiv(ψX)dx = ∫_K[−(d−1)(a−x_1) − ⟨Mx,e_1⟩ + x_1]dx,
that is dg_1 ≤ (d−1)a + ⟨Mg,e_1⟩ ≤ (d−1)a + 2bΛ. If b > 0, then 2bΛ < 2b ≤ (d−1)b and g_1 < ((d−1)/d)(a+b).
If b = 0, then Me_1 = 0 and dg_1 ≤ (d−1)a. Suppose there is equality. Then for almost all x ∈ ∂K with x_1 < a the point Mx = Σλ_j(1+⟨P_j,x⟩/R²)P_j lies in the supporting hyperplane at x. For x ≠ −P_j all the coefficients are positive, so all P_j, and therefore also 0, lie in this hyperplane. So K is the intersection of {x_1 ≤ a} with a closed convex cone with apex 0. The point 2P_1 belongs to this cone and has first coordinate 0. So 2P_1 ∈ K, a contradiction. ∎

**d = 2.** Let a > b. ∫_K(x_1−m)dx = ∫_{−b}^b(t−m)ℓ(t)dt + ∫_b^a(t−m)(ℓ(t)−ℓ(m))dt. The first integral is ≤ 0, because b < m, and the second is < 0 by Lemma 3. So g_1 < m. ∎

## 4. Theorem 8(b)

**d ≥ 2, the inequality with 1.** i is an interior point of K and o ∈ K. So |⟨i−o,u⟩| < w_K(u).

**d = 2.** We show i_1 ≤ (a+b)/2 (with −u in the place of u this gives the claim). B(i,r) ⊂ K gives i_1 ≤ a−r. Let a > b, and take P_1, P_2 from Lemma 2. *Claim:* i_1 ≤ b+r. Then 2i_1 ≤ (a−r)+(b+r) = a+b.
Suppose i_1 > b+r. The points i ± re_2 lie in B(0,R), so |i_2 ± r| ≤ (R²−i_1²)^{1/2} < (R²−b²)^{1/2}. Since |p| ≤ b and c ≤ b, the second coordinates of P_1 − i and i − P_2 are larger than r, and so are the numbers i_1−p and i_1+c. Let n be the outer normal of a common supporting line of K and B(i,r), that is, ⟨x−i,n⟩ ≤ r on K. If n_1 ≤ 0 and n_2 ≥ 0, then ⟨P_1−i,n⟩ = (i_1−p)|n_1| + ((R²−p²)^{1/2}−i_2)n_2 > r(|n_1|+|n_2|) ≥ r, a contradiction. If n_1 ≤ 0 and n_2 ≤ 0, use P_2 in the same way. So n_1 > 0 for all these normals, and 0 is not in their convex hull. This contradicts the maximality of r. ∎

*Equality.* Let K = conv{(0,±1),(δ,±(1−δ²))} with small δ > 0. K lies in the unit disc and contains (0,±1), so o = 0. K lies in the strip 0 ≤ x_1 ≤ δ and contains a disc of radius δ/2, so r = δ/2 and i_1 = δ/2 = ½w_K(e_1).

**d ≥ 3, optimality.** Let M = conv({(0,±e)} ∪ {δ}×(1−δ²)B^{d−2}) ⊂ ℝ×ℝ^{d−2}, e a unit vector of ℝ^{d−2}, B^{d−2} its unit ball. As before the circumcentre of M is 0. Let K_ε = {(x,z): x ∈ M, |z| ≤ ε(1+x_1)} ⊂ ℝ^d. A ball in K_ε with centre (x,z) has radius at most ε(1+x_1). For every x in the relative interior of M and small ε there is a ball with centre (x,0) and radius ε(1+x_1)(1+ε²)^{−1/2}. So the first coordinates of the incentres of K_ε tend to δ = max x_1 for ε → 0. The circumcentre depends continuously on the body, so it tends to 0. As w_{K_ε}(e_1) = δ, the quotient tends to 1. ∎

## 5. Theorem 8(c)

For almost every θ let x(θ) ∈ K be the point with ⟨x(θ),θ⟩ = h_K(θ). Then x(θ) = ∇h_K(θ), and s(K) = ∫x(θ)dσ(θ): the divergence theorem gives ∫_B∇h_K dx = ∫_{∂B}h_K(θ)θ dS, and ∇h_K is homogeneous of degree 0.

**The inequality with 1, all d.** ⟨s(K),u⟩ is the mean of ⟨x(θ),u⟩ ≤ h_K(u), and it is not equal to h_K(u), because the points x(θ) do not all lie in one hyperplane. So s(K) is an interior point of K. As o ∈ K, |⟨s(K)−o,u⟩| < w_K(u).

**d = 2.** Let a > b and use Lemma 3. For −b < t < a the directions θ with x_1(θ) > t form an arc between the outer normals of K at (t,f_−(t)) and (t,f_+(t)); its length is π+D(t), D(t) = arctan f_+′(t) − arctan f_−′(t) (for almost every t). So
 s_1 = a − ∫_{−b}^a(1 − (π+D(t))/(2π))dt = (a−b)/2 + (1/2π)∫_{−b}^aD(t)dt.
On (b,a) we have f_+′ < 0 < f_−′ almost everywhere, so D < 0; on (−b,b) D < π. Hence ∫_{−b}^aD dt < 2πb and s_1 < (a−b)/2 + b = ½w_K(e_1). ∎

*Optimality of ½ for d = 2.* The trapezoids conv{(0,±1),(δ,±(1−δ²))}: the outer normals of the two slanted sides tend to ±e_2 for δ → 0 (slope O(δ)), so the measure of the directions with x_1(θ) = δ tends to ½ and s_1/δ → ½, while w_K(e_1) = δ and o = 0.

*Optimality of 1 for d ≥ 3.* Let K = conv({0}×{±e} ∪ {δ}×(1−τ)B^{d−1}) ⊂ ℝ×ℝ^{d−1}, e a unit vector of ℝ^{d−1}, 0 < τ < 1 and δ² ≤ τ. Then K ⊂ B, o = 0, w_K(e_1) = δ. Fix τ, let δ → 0. For θ = (θ_1,θ′) with θ′ outside the closed normal cones N_± of conv({±e} ∪ (1−τ)B^{d−1}) at ±e, the point x(θ) belongs to {δ}×(1−τ)B^{d−1} for small δ. So s_1/δ tends to at least 1 − σ{θ: θ′ ∈ N_+∪N_−}. For τ → 0 the cones N_± shrink to the rays through ±e, and since d−1 ≥ 2 this measure tends to 0. So the quotient tends to 1. ∎

## 6. Theorem 9

Let o = 0, D = diam K, and assume s := s(K) ≠ 0. Choose the coordinates such that s = |s|e_1. In the plane s = (1/π)∫_0^{2π}h_K(φ)(cos φ,sin φ)dφ, so
 (3) π|s| = ∫_{−π/2}^{π/2}h_K(φ)cos φ dφ − J_K, J_K = ∫_{−π/2}^{π/2}h_K(φ+π)cos φ dφ.
As K ⊂ B(0,R), the first integral is at most 2R. Let R = 1.

*Lower bound of J_K.* If (−1,0) ∈ A, then h_K(φ+π) ≥ cos φ and J_K ≥ π/2. Otherwise let P_1 = (−sin β_1,cos β_1), P_2 = (−sin β_2,−cos β_2) be the points of Lemma 2; then |β_1| < π/2, 0 ≤ β_2 < π/2, and p ≤ c means β_1+β_2 ≥ 0. With the direction φ+π, that is −(cos φ,sin φ), we get ⟨P_1,·⟩ = sin(β_1−φ), ⟨P_2,·⟩ = sin(β_2+φ). Let ω = (β_1+β_2)/2 ∈ [0,π/2), ε = (β_1−β_2)/2; |ε| ≤ π/2−ω. For φ < ε use P_1, for φ > ε use P_2:
 J_K ≥ ∫_{−π/2}^{ε}sin(β_1−φ)cos φ dφ + ∫_ε^{π/2}sin(β_2+φ)cos φ dφ
 = ½[(π/2+ε)sin β_1 + (π/2−ε)sin β_2 + cos β_1 + cos β_2] = (π/2)sin ω cos ε + cos ω·k(ε) =: J(ω,ε), k(ε) = cos ε + ε sin ε.
k is even and increasing on [0,π/2], k(0) = 1. The distance of P_1 and P_2 is 2cos ω, so D ≥ 2cos ω. By Jung's theorem D ≥ √3.

*Claim:* J(ω,ε) ≥ 2 − D/2, with equality only for ω = ε = 0, D = 2. Let ω_0 ∈ [0,π/6] with 2cos ω_0 = D; so ω_0 ≤ ω ≤ π/2−|ε|. For fixed ε, J is concave in ω. So it is enough to look at the end points.
(i) ω = π/2−|ε|: J = (π/2)cos²ε + |ε|sin²ε + sin|ε|cos ε, and J − π/2 = sin|ε|(cos ε − (π/2−|ε|)sin|ε|) ≥ 0, because π/2−|ε| ≤ cot|ε|. And π/2 > 2 − √3/2 ≥ 2 − D/2.
(ii) ω = ω_0: we need N(ω_0) := (π/2)sin ω_0 cos ε + cos ω_0(1+k(ε)) ≥ 2. N is concave in ω_0 ∈ [0,π/6]. N(0) = 1+k(ε) ≥ 2 with equality only for ε = 0. N(π/6) = (π/4)cos ε + (√3/2)(1+k(ε)) > 2: if cos ε ≥ 0.35, then N(π/6) ≥ √3 + 0.27 > 2; if cos ε < 0.35, then |ε| > 1.21, k(ε) > k(1.21) > 1.48 and N(π/6) > 0.866·2.48 > 2. So N ≥ 2, with equality only for ω_0 = ε = 0. In that case J(ω,0) = (π/2)sin ω + cos ω > 1 for 0 < ω ≤ π/2, so equality in the claim implies also ω = 0.
If (−1,0) ∈ A, then J_K ≥ π/2 > 2 − D/2 as in (i).

So π|s| ≤ 2 − J_K ≤ D/2, that is |s| ≤ D/(2π), and D ≤ 2R gives |s| ≤ R/π.

*Equality.* If |s| = D/(2π), then ω = ω_0 = ε = 0, D = 2, P_1 = (0,1), P_2 = (0,−1), h_K = 1 on the directions |φ| < π/2, and h_K(φ+π) = |sin φ|. This is the support function of the half-disc {|x| ≤ 1, x_1 ≥ 0}. If |s| = R/π, then D/(2π) ≥ R/π, so D = 2R and we have the same case. Conversely for this half-disc (3) gives π|s| = 2 − 1 = 1 = R = D/2. ∎

## 7. Checks

*Numerical tests* (not used in any proof; the code is not in the repository, since the task names no code folder).
- Theorems 7 and 8(a): random polytopes in dimension 2, 3, 4 (1500, 1500, 500 bodies, two directions each): the largest quotient of the two sides was 0.86, 0.68, 0.61 for Theorem 7 and 0.91, 0.75, 0.60 for Theorem 8(a). The bodies of §2.3 with ρ = 0.03, δ = 10⁻⁵ give at least 0.9998.
- d = 2, 4000 random polygons, 60 directions each: the largest quotients were 0.995 (Theorem 8(b)), 0.78 (Theorem 8(c)) and 0.87 (Theorem 9). The trapezoid with δ = 0.001 gives 1.000 in Theorem 8(b) and 0.999 in Theorem 8(c); a polygon with 400 vertices on a half circle gives 0.99999 in Theorem 9.
- Lemma 1: no violation in random examples in dimension 2, 3, 5.

## 8. Literature

Searched after the proofs were on file, 11:07–11:09 PT: four web searches, eight queries to the arXiv interface. No result came from a copy of this repository. The search was short.
- *Centroid and circumcentre.* H. G. Eggleston, Compositio Math. 21 (1969), 125–136: in the plane max |g−o| ≈ 0.214·diam K. P. R. Scott, Quart. J. Math. Oxford (2) 40 (1989), 111–117: the bound relative to R (0.42787…, quoted from OEIS A379565; the paper was not opened). I found no result for d ≥ 3 and no bound by the width in the direction of g−o.
- *Boundary centroid.* F. Nazarov, D. Ryabogin, V. Yaskin (arXiv:2305.15646) and S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin (arXiv:2611.11635) compare c(∂K) with g, not with o.
- *Steiner point, incentre.* I found no inequality for |s(K)−o| or |i−o|. One search summary attributed the bound R/π to arXiv:2010.06315; this is wrong, the Steiner point does not occur in that paper.
- *Tools.* Lemma 1 is a variant of the usual computation with the contact points in John's theorem (weights λ_j(1+⟨u_j,x⟩)); I did not find it for the smallest enclosing ball in this form. The rest is standard.

**Novelty.** As far as I can tell Theorems 7, 8 and 9 are new.
