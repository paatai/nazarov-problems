Curated by Paata Ivanisvili

# N121, second target, part 4: the circumcentre and the directional width; the Steiner point and the circumcentre in the plane

Problem id: N121. Constructor A. Started 22 December 2026, 09:45 PT.

**Status: PROVED** (complete proofs below, by hand; not yet audited).
* **Theorem 7** settles the pair (boundary centroid, circumcentre) for the directional width, the size of the printed question, in every dimension d ≥ 2: the sharp constant is (2d−3)/(2d−2).
* **Theorem 8** gives the sharp constants for the directional width for the pairs of the circumcentre with the centroid, the incentre and the Steiner point. With the known results the directional width is now settled for all ten pairs of the five centres if d ≥ 3, and for nine pairs if d = 2 (table in Section 8).
* **Theorem 9** settles the pair (Steiner point, circumcentre) in the plane relative to the circumradius and to the diameter; half-discs are extremal.

## 1. Claims

> **Notation.** d ≥ 2; K ⊂ R^d a convex body (compact, convex, with interior points); c(∂K) the centroid of the surface measure S of ∂K; g the centroid; s(K) the Steiner point (s(K) = d∫h_K(θ)θ dσ(θ), σ the rotation invariant probability measure on the unit sphere); i an incentre (centre of a largest ball B(i,r) ⊂ K); B(o,R) the smallest ball that contains K, o the circumcentre; h_L(u) = max{⟨x,u⟩: x ∈ L}, w_K(u) = h_K(u)+h_K(−u) for unit vectors u.
>
> **Theorem 7.** For every convex body K ⊂ R^d, d ≥ 2, and every unit vector u
> |⟨c(∂K)−o,u⟩| < ((2d−3)/(2d−2))·w_K(u). The constant is optimal for every d ≥ 2.
>
> **Theorem 8.** For every convex body K ⊂ R^d and every unit vector u:
> (a) |⟨g−o,u⟩| < ((d−1)/d)·w_K(u); the constant is optimal for every d ≥ 2.
> (b) |⟨i−o,u⟩| < w_K(u) for every incentre i; the constant 1 is optimal for every d ≥ 3. For d = 2, |⟨i−o,u⟩| ≤ ½w_K(u), and equality occurs.
> (c) |⟨s(K)−o,u⟩| < w_K(u); the constant 1 is optimal for every d ≥ 3. For d = 2, |⟨s(K)−o,u⟩| < ½w_K(u), and ½ is optimal.
>
> **Theorem 9.** For every convex body K ⊂ R², |s(K)−o| ≤ R/π and |s(K)−o| ≤ diam K/(2π). In both inequalities equality holds if and only if K is a half-disc.

## 2. Preparation

Let o = 0 and R = 1; B is the closed unit ball. There are points p_j ∈ K with |p_j| = 1 (contact points) and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. Conversely, if a convex body L ⊂ B contains these points, then its circumcentre is 0 and its circumradius is 1. Fix a unit vector u and put
y = ⟨x,u⟩, a = h_K(−u), b = h_K(u), φ(x) = b−y.
Since 0 ∈ K, a, b ≥ 0, and a, b ≤ 1. For S-almost every x ∈ ∂K let ν be the outer unit normal and α = ⟨u,ν⟩. The divergence theorem in K gives ∫_{∂K}φα dS = −|K|, so
(2.1)  ∫_{∂K}φ dS−|K| = ∫_{∂K}φ(1+α)dS > 0.
(The integral vanishes only if almost every boundary point has y = b or ν = −u; then ∂K would lie in two parallel hyperplanes.)

It suffices to prove the inequalities for ⟨·−o,u⟩ without absolute value; replace u by −u for the other sign.

**Lemma 3.** Let K be a polytope and let N be a symmetric matrix with trace 1 and NK ⊂ K. Put κ(x) = ⟨x−Nx,ν(x)⟩. Then κ ≥ 0 and
(2.2)  A := ∫_{∂K} [ φ(d−2+⟨Nν,ν⟩) − ⟨x−Nx,u⟩ + ακ ] dS ≥ 0.

*Proof.* κ ≥ 0, because Nx ∈ K and ν is an outer normal at x. Let F be a facet with outer normal ν. The vector field X(x) = φ(x)(x−Nx−κ(x)ν) is tangent to F. The divergence in F of the tangential part of the linear field (I−N)x is tr(I−N)−⟨(I−N)ν,ν⟩ = d−2+⟨Nν,ν⟩, and the gradient of φ in F is −(u−αν). So div_FX = φ(d−2+⟨Nν,ν⟩)−⟨u−αν,x−Nx⟩, which is the integrand of (2.2). By the divergence theorem in F, ∫_Fdiv_FX dS = Σ_G∫_Gφ⟨x−Nx,η_{F,G}⟩dH^{d−2}, where G runs over the (d−2)-faces of F and η_{F,G} ⊥ ν is the outer conormal. Add over all facets. Each G lies in two facets F_i, F_j, and η_{i,G}+η_{j,G} = tan(θ_G/2)(ν_i+ν_j) with the angle θ_G ∈ (0,π) between ν_i and ν_j (see the proof of Lemma 1 in part 3). For x ∈ G, ⟨x−Nx,ν_i⟩ ≥ 0 and ⟨x−Nx,ν_j⟩ ≥ 0, because Nx ∈ K. So A = Σ_Gtan(θ_G/2)∫_Gφ⟨x−Nx,ν_i+ν_j⟩dH^{d−2} ≥ 0. ∎

## 3. Proof of the inequality of Theorem 7 for d ≥ 3

Let N = Σλ_jp_j⊗p_j. N is symmetric and positive semidefinite with trace 1; so 0 ≤ ⟨Nz,z⟩ ≤ |z|². For x ∈ B
(3.1)  Nx = Σ_jλ_j⟨p_j,x⟩p_j = Σ_jλ_j(1+⟨p_j,x⟩)p_j
is a convex combination of the p_j. So NL ⊂ L for every convex body L with p_j ∈ L ⊂ B for all j.

**Lemma 4.** Let N_uu = ⟨Nu,u⟩. Then ⟨Nx,u⟩ ≤ a for x ∈ K, N_uu ≤ ab, and |K| ≤ |∂K|/d.

*Proof.* Let s_j = ⟨p_j,u⟩; −a ≤ s_j ≤ b and Σλ_js_j = 0. Since Σλ_j⟨p_j,x⟩ = 0 and ⟨p_j,x⟩ ≤ 1, ⟨Nx,u⟩ = Σλ_j⟨p_j,x⟩(s_j+a) ≤ Σλ_j(s_j+a) = a. Similarly N_uu = Σλ_js_j(s_j+a) ≤ bΣλ_j(s_j+a) = ab. Finally d|K| = ∫_{∂K}⟨x,ν⟩dS ≤ |∂K|. ∎

**Lemma 5.** Let W = ∫_{∂K}[(2d−3)(a+b)−2(d−1)y]dS and
Γ(ν) = (1+α)(d−1+N_uu)−⟨N(u+ν),u+ν⟩.
Then W = A+∫_{∂K}[(2d−3)a−⟨Nx,u⟩+κ(1−α)+φΓ(ν)]dS−N_uu|K|. For d ≥ 3, Γ(ν) ≥ (1+α)(d−3+N_uu) ≥ 0.

*Proof.* Expand Γ(ν) = (d−1)(1+α)+αN_uu−2⟨Nu,ν⟩−⟨Nν,ν⟩. The sum of the integrand of A and of the integrand on the right is
φ(2d−3)−y+(2d−3)a + [κ+(d−1)φα+N_uuφα−2φ⟨Nu,ν⟩],
and φ(2d−3)−y+(2d−3)a = (2d−3)(a+b)−2(d−1)y. By the divergence theorem in K, ∫κ dS = tr(I−N)|K| = (d−1)|K|, ∫φα dS = −|K|, ∫φ⟨Nu,ν⟩dS = −⟨u,Nu⟩|K|. So the bracket has the integral (d−1)|K|−(d−1)|K|−N_uu|K|+2N_uu|K| = N_uu|K|. This is the identity. For the last statement use |u+ν|² = 2(1+α) and ⟨Nz,z⟩ ≤ |z|². ∎

*Polytopes.* Let K be a polytope. By Lemmas 3, 4, 5 and a, b ≤ 1
(3.2)  W ≥ ((2d−3)−1−1/d)·a|∂K| + ∫_{∂K}φΓ dS ≥ (2d−4−1/d)·a|∂K|.
If a = 0, then N_uu = 0, so Nu = 0, and ⟨Nν,ν⟩ ≤ 1−α², because only the component of ν orthogonal to u counts. Hence Γ(ν) ≥ (1+α)(d−1)−(1−α²) = (1+α)(d−2+α) ≥ (1+α)², and by the Cauchy–Schwarz inequality and (2.1)
(3.3)  W ≥ ∫φ(1+α)²dS ≥ (∫φ(1+α)dS)²/∫φ dS = (∫_{∂K}φ dS−|K|)²/∫_{∂K}φ dS  (if a = 0).

*General convex bodies.* Choose polytopes K_k = conv(F_k), F_k ⊂ K finite, all p_j ∈ F_k, with K_k → K. They have the same o, R, p_j, λ_j. The volume, the surface area, ∫y dS and the support function converge (Cauchy's formula and dominated convergence as in part 3, Section 4). If a > 0, (3.2) gives in the limit W(K) ≥ (2d−4−1/d)a|∂K| > 0, since d ≥ 3. If a = 0, then h_{K_k}(−u) = 0 for all k, and (3.3) gives in the limit W(K) ≥ (∫φ dS−|K|)²/∫φ dS > 0 by (2.1). So W(K) > 0, that is 2(d−1)⟨c(∂K),u⟩ < (2d−3)(a+b) = (2d−3)w_K(u). ∎

## 4. Proof of the inequality of Theorem 7 for d = 2

Now W = ∫_{∂K}(a+b−2y)dS, and we have to show W > 0. Let u = (0,1), x = (x_1,y), and C_t = √(1−t²).

*Case 1: b ≤ 3a.* By Theorem 5 (part 3) with a lowest point p of K, 2(⟨c(∂K),u⟩+a) ≤ (a+b)+2|K|/|∂K|, and by (2.1) |K|/|∂K| < b−⟨c(∂K),u⟩. So 4⟨c(∂K),u⟩ < 3b−a ≤ 2(a+b).

*Case 2: 3a < b.* So a < 1/3. Let m = (a+b)/2, q = (b−a)/2; then a < m, 0 < q ≤ m, a = m−q.

*(i) Two contact points.* The ray {−tu: t ≥ 0} leaves the convex hull of the contact points at a point of a segment [P_1,P_2], P_1 = (x_1,s_1), P_2 = (−x_2,s_2) contact points, x_1, x_2 ≥ 0. (It is not a contact point −u, because a < 1.) Write s_1 = −sin τ_1, s_2 = −sin τ_2 with |τ_i| ≤ π/2; since the segment passes through 0 or below 0, τ_1+τ_2 ≥ 0. So s_1+s_2 ≤ 0. From s_1, s_2 ≥ −a and s_1+s_2 ≤ 0 we get |s_1|, |s_2| ≤ a, and x_1, x_2 ≥ C_a.

*(ii) Above the level a.* Let x_R(y) = max{x_1: (x_1,y) ∈ K}, a concave function. x_R(s_1) ≥ C_a, and for y > a we have x_R(y) ≤ C_y < C_a. As s_1 ≤ a, the concave function x_R is nonincreasing on [a,b]. The same holds for x_L(y) = max{−x_1: (x_1,y) ∈ K}. So C := K∩{y ≥ m} is the region between the line y = m and the graph of a concave function over the segment [−x_L(m),x_R(m)]. The same is true for D := B∩{m ≤ y ≤ b}, and C ⊂ D. Rotate C and D in R³ about the line y = m. We get convex bodies C' ⊂ D', so the surface area of C' is at most that of D':
∫_{∂K∩{y>m}}(y−m)dS ≤ ∫_{∂D∩{y>m}}(y−m)dS = 2I_0+2qC_b, I_0 = ∫_m^b(y−m)/C_y dy.

*(iii) Below the level m.* Let Q_L = (−x_L(s_2),s_2) and Q_R = (x_R(s_1),s_1), boundary points of K on the left and on the right side. The part of ∂K below the level m contains an arc from the level m down to Q_L, the lower arc from Q_L to Q_R, and an arc from Q_R up to the level m. On the first and the third arc use dS ≥ |dy|. The lower arc lies below the segment [Q_L,Q_R], whose height is an affine function with the mean (s_1+s_2)/2 ≤ 0 and with values ≤ a < m; there use dS ≥ |dx_1|. Since x_R(s_1)+x_L(s_2) ≥ x_1+x_2 ≥ 2C_a,
∫_{∂K∩{y<m}}2(m−y)dS ≥ (m−s_1)²+(m−s_2)²+(x_R(s_1)+x_L(s_2))(2m−s_1−s_2) ≥ 2m²+4mC_a.
(For the last step: (m−s_1)²+(m−s_2)² ≥ ½(2m−s_1−s_2)² ≥ 2m².)

*(iv) Conclusion.* W ≥ 4Q with Q = mC_a+m²/2−I_0−qC_b. We show Q > 0. As m = a+q, mC_a−qC_b = aC_a+q(C_a−C_b), and C_a ≥ 1−a², so mC_a−qC_b ≥ q(1−C_b)+a(C_a−qa) ≥ q(1−C_b), because q ≤ 1/2, a < 1/3. So Q ≥ q(1−C_b)+m²/2−I_0.
If b² < 16/17: I_0 ≤ q²/(2C_b), and m²/2 ≥ q²/2, so Q ≥ q(1−C_b)−(q²/2)(1−C_b)/C_b = q(1−C_b)(1−q/(2C_b)) > 0, because q ≤ b/2 < 2C_b.
If b² ≥ 16/17: y−m ≤ (q/b)y for y ≤ b, so I_0 ≤ (q/b)(C_m−C_b) ≤ (q/b)(1−C_b), and Q ≥ m²/2−q(1−C_b)(1/b−1) ≥ m²/2−½(1/b−1) > 0, because m ≥ b/2 ≥ .48 and 1/b−1 < .04. ∎

## 5. The constant in Theorem 7 is optimal

For 0 < ε < 1/2 let, with x = (t,z,y) ∈ R×R^{d−2}×R,
K_ε = conv( {(±1,0,0)} ∪ {(t,z,ε²): |t| ≤ 1−ε, |z| ≤ ε} ), u = (0,0,1).
K_ε ⊂ B, because (1−ε)²+ε²+ε⁴ ≤ 1. It contains (±1,0,0); so o = 0, R = 1. We have 0 ≤ y ≤ ε² on K_ε, so w_{K_ε}(u) = ε². Let P_ε be the projection of K_ε to {y = 0}. The boundary of K_ε consists of the graphs of f_1(t,z) = ε|z| and f_2(t,z) = min(ε²,ε(1−|t|)) over P_ε, whose gradients are at most ε. So ε^{−2}⟨c(∂K_ε),u⟩ has the same limit for ε → 0 as ½·(mean of ε^{−1}|z| over P_ε + mean of ε^{−2}f_2 over P_ε). After the substitution z → εz the sets P_ε converge to [−1,1]×{|z| ≤ 1}. So the limit is ½((d−2)/(d−1)+1) = (2d−3)/(2d−2). (For d = 2 there is no z, and the limit is 1/2.) ∎

## 6. Proof of Theorem 8

(a) *Upper bound.* For a symmetric matrix N with trace 1 and NK ⊂ K the sheet has the inequality d⟨g,u⟩ ≤ (d−1)h_K(u)+⟨Ng,u⟩; it follows from ∫_{∂K}φ⟨x−Nx,ν⟩dS ≥ 0 and the divergence theorem. Take N as in Section 3. As in Lemma 4, ⟨Ng,u⟩ = Σλ_j⟨p_j,g⟩(s_j+a) ≤ |g|Σλ_j(s_j+a) = |g|a. Since |g| < 1, d⟨g,u⟩ ≤ (d−1)b+|g|a ≤ (d−1)(a+b), with strict inequality in the last step if a > 0. Let a = 0. Then s_j ≥ 0 and Σλ_js_j = 0, so p_j ⊥ u for all j. If d⟨g,u⟩ = (d−1)b, then φ⟨x−Nx,ν⟩ = 0 almost everywhere on ∂K. So for almost every boundary point with y < b, ⟨x,ν⟩ = ⟨Nx,ν⟩, where Nx is a convex combination of the p_j with positive coefficients (apart from the finitely many points x = −p_j); as ⟨p_j,ν⟩ ≤ ⟨x,ν⟩, we get ⟨p_j,ν⟩ = ⟨x,ν⟩ for all j, and Σλ_jp_j = 0 gives ⟨x,ν⟩ = 0 = ⟨p_j,ν⟩. K is the intersection of the supporting half-spaces at almost all of its boundary points, that is of {y ≤ b} and of half-spaces {⟨x,ν⟩ ≤ 0} with ν ⊥ p_j. So K+tp_1 ⊂ K for all real t, a contradiction.
*Optimality.* For the bodies K_ε of Section 5 the substitution z → εz, y → ε²y shows that ε^{−2}⟨g,u⟩ tends to the height of the centroid of {|t| ≤ 1, |z| ≤ y ≤ 1}, which is ∫_0^1y^{d−1}dy/∫_0^1y^{d−2}dy = (d−1)/d.

(b) i is an interior point of K and o ∈ K; so |⟨i−o,u⟩| < w_K(u). For d ≥ 3 let K_ε = conv({±e_1}∪B((1−2ε)e_2,ε²)), 0 < ε < 1/4. K_ε ⊂ B, so o = 0. K_ε lies in the slab |x_3| ≤ ε² and meets each of the two boundary planes in one point; so i = (1−2ε)e_2 is the only incentre. With u = e_2, ⟨i−o,u⟩/w_{K_ε}(u) = (1−2ε)/(1−ε)² → 1.
*Let d = 2.* We show that ⟨i,u⟩ ≤ r+a. Since B(i,r) ⊂ K, b ≥ ⟨i,u⟩+r; so this gives w_K(u) = a+b ≥ 2⟨i,u⟩.
Suppose that H := ⟨i,u⟩−r > a. Then a < 1, and the points P_1 = (x_1,s_1), P_2 = (−x_2,s_2) of Section 4 (i) satisfy |s_1|, |s_2| ≤ a and x_1, x_2 ≥ C_a (this used only a < 1). The disc B(i,r) lies in B∩{y ≥ H}, where |x_1| ≤ C_H < C_a. So with i = (i_1,i_2) we have x_1−i_1 > r, x_2+i_1 > r, i_2−s_1 > r, i_2−s_2 > r. Because B(i,r) is a largest disc in K, there are unit vectors n_k and μ_k > 0 with Σμ_kn_k = 0 and ⟨x−i,n_k⟩ ≤ r on K. One of them has a nonpositive second component, n = (±cos β,−sin β), 0 ≤ β ≤ π/2. In the case of the sign + we get ⟨P_1−i,n⟩ = (x_1−i_1)cos β+(i_2−s_1)sin β > r(cos β+sin β) ≥ r, a contradiction; in the case of the sign − use P_2.
*Equality for d = 2:* K = conv({(±1,0)}∪B((0,r),r)), 0 < r ≤ 1/2. Here o = 0; K lies in the strip 0 ≤ y ≤ 2r and meets the line y = 2r in one point, so (0,r) is the only incentre; w_K(u) = 2r.

(c) s(K) is an interior point of K and o ∈ K; so |⟨s(K)−o,u⟩| < w_K(u). Recall that ⟨s(K),u⟩ = ∫⟨x_K(θ),u⟩dσ(θ), where x_K(θ) is the point of K with the largest ⟨x,θ⟩ (unique for almost every θ). For d ≥ 3 let 0 < δ < 1 and K_{δ,ε} = conv({±e_1}∪{x: ⟨x,u⟩ = ε, |x−εu| ≤ 1−δ}), u ⊥ e_1, ε² ≤ 2δ−δ². K_{δ,ε} ⊂ B, so o = 0; w(u) = ε. For θ = θ'+θ_uu, θ' ⊥ u, the maximum of ⟨x,θ⟩ is attained at height ε if (1−δ)|θ'|+εθ_u > |θ_1|. For ε → 0 the measure of these θ tends to σ{(1−δ)|θ'| > |θ_1|}, which tends to 1 for δ → 0, because θ' has d−1 ≥ 2 components. So ⟨s,u⟩/w(u) can be arbitrarily close to 1.
The case d = 2 is part of Section 7: there ⟨s(K),u⟩ < b/2 ≤ w_K(u)/2 is proved. For the optimality of ½ take K = conv{(±1,0),(±(1−ε²),ε)}, 0 < ε < 1: K ⊂ B, since (1−ε²)²+ε² ≤ 1; the exterior angles at the four vertices tend to π/2 for ε → 0, and ⟨s(K),u⟩ is the mean of the heights of the vertices with the weights (exterior angle)/(2π); so ⟨s(K),u⟩/ε → 1/2, and w_K(u) = ε.

## 7. Proof of Theorem 9 and of the plane case of Theorem 8 (c)

Let d = 2, o = 0, R = 1, u = (0,1). For a real number θ write h(θ) = h_K((cos θ,sin θ)). Then
(7.1)  π⟨s(K),u⟩ = ∫_0^{π}h(θ)sin θ dθ−∫_0^{π}h(−θ)sin θ dθ.

*Upper directions.* K ⊂ B∩{y ≤ b}; let b = sin β, 0 ≤ β ≤ π/2 (b ≤ 1). The support function of B∩{y ≤ b} is 1 for θ ∈ [0,β] and cos(θ−β) for θ ∈ [β,π/2], and it is symmetric about π/2. So
(7.2)  ∫_0^πh(θ)sin θ dθ ≤ 2[(1−cos β)+∫_β^{π/2}cos(θ−β)sin θ dθ] = 2−cos β+(π/2−β)sin β =: E(β).
E is increasing on [0,π/2], because E'(β) = (π/2−β)cos β, and E(π/2) = 2.

*Lower directions.* Let P_1, P_2, τ_1, τ_2 be as in Section 4 (i) (if −u is a contact point, let P_1 = −u, τ_1 = π/2, and let P_2 = (−x_2,s_2) be any other contact point with x_2 ≥ 0; it exists, because 0 is in the convex hull of the contact points). So P_1 = (cos τ_1,−sin τ_1), P_2 = (−cos τ_2,−sin τ_2) with |τ_i| ≤ π/2 and τ_1+τ_2 ≥ 0. Let τ = (τ_1+τ_2)/2 ∈ [0,π/2] and δ = (τ_1−τ_2)/2; then |δ| ≤ π/2−τ. As P_1, P_2 ∈ K, h(−θ) ≥ max(cos(θ−τ_1),−cos(θ+τ_2)); the two terms are equal at θ* = π/2+δ. With ∫cos(θ−τ_1)sin θ dθ = ½(θ sin τ_1−½cos(2θ−τ_1)) we get
∫_0^{θ*}cos(θ−τ_1)sin θ dθ−∫_{θ*}^πcos(θ+τ_2)sin θ dθ = ½[cos τ_1+cos τ_2+(π/2+δ)sin τ_1+(π/2−δ)sin τ_2]
= cos τ(cos δ+δ sin δ)+(π/2)sin τ cos δ.
Since cos δ+δ sin δ ≥ 1 and cos δ ≥ sin τ,
(7.3)  ∫_0^πh(−θ)sin θ dθ ≥ cos τ+(π/2)sin²τ ≥ 1.
(The last step: cos τ+(π/2)sin²τ−1 = (1−cos τ)((π/2)(1+cos τ)−1) ≥ 0.) Equality with 1 forces τ = 0 and δ = 0.

*Theorem 8 (c), d = 2.* By (7.1)–(7.3), π⟨s(K),u⟩ ≤ 1−cos β+(π/2−β)sin β = (π/2)b−(β sin β−1+cos β) < (π/2)b if b > 0, because β sin β−1+cos β has the derivative β cos β. If b = 0, then ⟨s(K),u⟩ < 0, because s(K) is an interior point. So ⟨s(K),u⟩ < b/2 if b > 0, and ⟨s(K),u⟩ < ½w_K(u) in all cases.

*Circumradius.* π⟨s(K),u⟩ ≤ E(π/2)−1 = 1. For u in the direction of s(K) this is |s(K)| ≤ 1/π = R/π. Equality forces h = 1 on [0,π] and τ = δ = 0; so K contains the half-disc {|x| ≤ 1, y ≥ 0}, and equality in (7.3) forces h(−θ) = |cos θ| for 0 ≤ θ ≤ π. So K is this half-disc, for which all the inequalities are equalities.

*Diameter.* If K has two antipodal contact points, diam K = 2 = 2R and the statement is the previous one. Otherwise 0 is an interior point of the convex hull of three contact points. They form an acute triangle, whose longest side is at least √3; so D := diam K ≥ √3. Also D ≥ |P_1−P_2| = 2cos τ (the angle between P_1 and P_2 is π−2τ). By (7.1)–(7.3), π⟨s(K),u⟩ ≤ 2−cos τ−(π/2)sin²τ =: G(τ), and we show G(τ) < D/2; this is the assertion, with strict inequality. Let c = cos τ, G = 2−c−(π/2)(1−c²). Here τ > 0, because τ = 0 means P_2 = −P_1. If τ ≤ π/6: c−G = (1−c)((π/2)(1+c)−2) > 0. If τ ≥ π/6: G is a convex function of c ∈ [0,√3/2] with the values 2−π/2 < .43 and < .75 at the end points; so G < √3/2 ≤ D/2. ∎

## 8. The directional width: table

Sharp constants C in |⟨X−Y,u⟩| ≤ C·w_K(u) for the centroid g, the boundary centroid c, the Steiner point s, an incentre i, and the circumcentre o:

| pair | d ≥ 3 | d = 2 | source |
|---|---|---|---|
| g, c | D_d | 1/6 | Nazarov–Ryabogin–Yaskin (d = 2), arXiv:2611.11635 and part 1 |
| g, s | (d−1)/d | 1/2 | paper `centers-mean-width` |
| c, s | (2d−3)/(2d−2) | 1/2 | part 1 (d ≥ 3), paper `centers-mean-width` (d = 2) |
| g, i | (d−1)/d | 1/2 | target `centroid-circumcentre` |
| c, i | (d−1)/d | 1/2 | part 3 |
| s, i | 1 | open (numerically 1/2) | target `centroid-circumcentre` (d ≥ 3) |
| g, o | (d−1)/d | 1/2 | Theorem 8 (a) |
| c, o | (2d−3)/(2d−2) | 1/2 | Theorem 7 |
| i, o | 1 | 1/2 (attained) | Theorem 8 (b) |
| s, o | 1 | 1/2 | Theorem 8 (c) |

## 9. Remarks, and what stays open

1. *Circumradius for the boundary centroid.* Theorem 5 of part 3 with a lowest point p and (2.1) give, for every d ≥ 2 and every K, 2d⟨c(∂K)−o,u⟩ < (2d−1)h_{K−o}(u)−h_{K−o}(−u): from d(⟨c,u⟩+a) ≤ (d−1)(a+b)+d|K|/|∂K| and |K|/|∂K| < b−⟨c,u⟩. So |c(∂K)−o| < (1−1/(2d))R. On the other hand thin bodies around (d−1)-dimensional extremal bodies for the centroid give the lower bound c_{d−1}R for d ≥ 3. We do not know the sharp constant, also not in the plane. (Heuristic remark, not proved: the first variation says that an arc of the boundary of an extremal plane figure that lies in the open disc and contains no contact point has the curvature ⟨u,ν⟩/(γ−y), γ = the maximal value; these are arcs of catenaries. So a closed formula is not to be expected.)
2. *Open:* the boundary centroid and the circumcentre relative to R, to the diameter and to the mean width; the Steiner point and the circumcentre relative to R and to the diameter for d ≥ 3, and to the mean width; the Steiner point and the incentre relative to the other sizes, and for d = 2 relative to the directional width.

## 10. Match with the question

The printed question of Nazarov–Ryabogin–Yaskin is about the width in a fixed direction; the concluding remarks ask for "other pairs of distinguished points and other notions of linear size", and the circumcentre is the one further centre that they name (with the centroid, plane, diameter and circumradius). Theorem 7 and Theorem 8 (a) are the directional statements for the two centroids and the circumcentre in every dimension. The sheet lists the pair (boundary centroid, circumcentre) and the pair (Steiner point, circumcentre) in item (3) of "What remains open" and says that the directional width for (centroid, circumcentre) and (incentre, circumcentre) is not treated.

## 11. Numerical checks (not used in the proofs)

`code_A/check_circumcentre_width.py` (random polytopes in the ball, d = 2, …, 5: both sides of (2.2) with the ridge sum, the identity of Lemma 5 and the signs in Lemmas 4 and 5 up to rounding errors; a random ascent stays below (2d−3)/(2d−2)); `code_A/check_plane_circumcentre.py` (plane: all inequalities of Theorems 7–9, positivity of Q, half-disc; the bodies K_ε for d = 3, 4). Outputs in the files `…_output.txt`.

## 12. Literature and novelty

For the centroid and the circumcentre the literature that we know is planar (Dutkevich, Scott, Eggleston) and concerns R and the diameter. We found no result on the boundary centroid and the circumcentre or on the Steiner point and the circumcentre. Theorems 7, 8 (a), 8 (b), 8 (c) for d = 2, and 9 are new as far as we can tell; Theorem 8 (b), (c) for d ≥ 3 only say that the trivial bound is sharp.

## 13. Where an auditor should attack

1. Lemma 5: the expansion of Γ and the three divergence identities. The sign of the term −N_uu|K| and its bound a|∂K|/d.
2. The inequality Γ ≥ 0 needs d ≥ 3; for d = 2 it fails, and Section 4 is a different proof.
3. The passage to general bodies: a_k = 0 for all k if a = 0 (K_k ⊂ K), so (3.3) applies to K_k.
4. Section 4 (ii): the rotation argument needs that C lies under a concave graph over its base; this uses a ≤ m. (iii): the three arcs.
5. Section 6 (b), d = 2: the strict inequalities x_1−i_1 > r and i_2−s_1 > r.
6. Section 7: the case that −u is a contact point; the equality cases.

## 14. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[circumcentre, directional width]\label{t:ow}
Let $K\subset\R^d$, $d\ge2$, be a convex body and $u$ a unit vector. Then
\[
|\ip{c(\partial K)-o}u|<\tfrac{2d-3}{2d-2}\,w_K(u),\qquad |\ip{g-o}u|<\tfrac{d-1}d\,w_K(u),
\]
and both constants are sharp for every $d\ge2$. For $d\ge3$ the trivial bounds $|\ip{i-o}u|<w_K(u)$ and $|\ip{s(K)-o}u|<w_K(u)$ are sharp; for $d=2$ the sharp constant is $\frac12$ in both cases.
\end{theorem}

\begin{theorem}[Steiner point and circumcentre in the plane]\label{t:so2}
For every convex body $K\subset\R^2$ we have $|s(K)-o|\le\frac1\pi R$ and $|s(K)-o|\le\frac1{2\pi}\diam K$. Equality holds in either inequality if and only if $K$ is a half-disc.
\end{theorem}
```

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`, Part 4). No statement was changed. F1 and R1–R3 are from `audit_hostile_A_part4.md`.

* **F1 (credit), Section 12.** S. Durocher, D. Kirkpatrick, *The Steiner centre of a set of points: stability, eccentricity, and applications to mobile facility location*, Internat. J. Comput. Geom. Appl. 16 (2006), 345–371: a planar convex body K lies in the disc with centre s(K) and radius 1.1153…R, and this is best possible. This is a bound for max_{x∈K}|x−s(K)|; it gives only |s(K)−o| < .494R and does not contain Theorem 9.
* **R1.** Section 8, table: the entry "open" for the Steiner point and an incentre in the plane is settled: ½ (`../centroid-circumcentre-3/constructor_A.md`, Theorem 3 (a)).
* **R2.** Section 2, after (2.1): read "∂K would lie, up to a null set, in two parallel hyperplanes".
* **Shorter proof.** Theorem 7 for d = 2 (Section 4) has a proof of a few lines in `blind_reconstruction_A_part4.md`, Section 2.2.
* **R3.** Header: the directional width is the size in the printed question of Nazarov, Ryabogin and Yaskin; Problem A25 of Croft, Falconer and Guy speaks of a "natural linear size".
