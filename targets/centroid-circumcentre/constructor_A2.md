Curated by Paata Ivanisvili

# N121, supplement A2: centroid and circumcentre of convex bodies with diam K = 2R

Problem id: N121. Constructor A, second file (22 December 2026). `constructor_A.md` is unchanged; it is quoted as [A].

**Status: PROVED** (complete proof below, not yet audited). For 3 ≤ d < 1000 one step is a finite computation in ball arithmetic (`code_A2/two_contacts.py`, about 30 seconds), for d ≥ 1000 one elementary inequality in two bounded variables is checked in the same way (`code_A2/large_d.py`, one second). Everything else is by hand.

## 1. Claim

d ≥ 2; K ⊂ R^d a convex body; g its centroid; B(o,R) the smallest ball containing K; c_d ∈ (0, d/(d+1)) the constant of [A]:
 (Def)  ∫_h^1 (t−γ)t^{d−2}√(1−t²)dt = h^d/((d−1)d(d+1)), h = (d+1)γ/d, γ = c_d.

> **Theorem 7.** Let d ≥ 3 and let K ⊂ R^d be a convex body with **diam K = 2R(K)**. Then |g−o| < c_d·R(K). The constant c_d is optimal in this class for every d ≥ 3.

diam K = 2R means that K contains two antipodal points of its circumsphere. For d = 2 the inequality |g−o| ≤ c_2R holds for all K (Dutkevich 1976, Scott 1989). In [A] the bound c_dR was proved for bodies with a half-turn symmetry, and for the distance from g to a contact flat; for all bodies [A] has only √((d−1)/(d+1))R. So Theorem 7 removes the symmetry when there are two antipodal contact points. (In this class c_dR = (c_d/2)·diam K.) The two points may be *tilted* against the direction g−o; this was the open case described in [A], Section 11, evidence (1).

*Optimality.* The bodies K_ε in [A], Section 7 ("Optimality") lie in B(0,1), contain the points (±1,0), and |g−o| → c_d. ∎

## 2. Reduction to a planar problem

Let o = 0, R = 1, n = d−1, γ = c_d, h = (d+1)γ/d, ε = d(1−h). By [A], Lemma C (ii), ε < 9/10; so h > 7/10 and

(2.0)  γ > (d−1)/(d+1).

Points x, y ∈ K ⊂ B(0,1) with |x−y| = 2 are antipodal: ±p ∈ K, |p| = 1. Let g ≠ 0, v = g/|g|, and choose the sign of p such that s := ⟨p,v⟩ ≥ 0.

* s = 0: [A], Theorem 3 with the contact points ±p, σ = 0, gives |g| = ⟨g,v⟩ < c_d.
* s ≥ ε: [A], Lemma B with the point −p: (d+1)|g| ≤ d·h_K(v)−s ≤ d−ε = dh = (d+1)γ. If h_K(v) < 1 the second inequality is strict; if h_K(v) = 1, then K∩{⟨x,v⟩ = 1} = {v} and the first one is strict. So |g| < γ.
* **From now on 0 < s < ε.** Let c = √(1−s²) and φ = arcsin s ∈ (0,π/2).

Write ℓ(x,y) = sx+cy, I = [−1,1]×{0}, D₊ = {(x,y): x²+y² ≤ 1, y ≥ 0}, and for a compact convex set M with I ⊂ M ⊂ D₊
 Φ(M) = ∫_M(ℓ−γ)y^{d−2}dxdy.
For a unit vector ω ⊥ p let M_ω = {(x,y): y ≥ 0, xp+yω ∈ K}. M_ω is compact and convex, I ⊂ M_ω ⊂ D₊. With polar coordinates in p^⊥ and ⟨ω,v⟩ ≤ |v−sp| = c,

(2.1)  ∫_K(⟨x,v⟩−γ)dx = ∫_ω∫_{M_ω}(sx+⟨ω,v⟩y−γ)y^{d−2}dxdy dω ≤ ∫_ωΦ(M_ω)dω.

Φ(M_ω) = 0 if M_ω has no interior points (then M_ω = I), and M_ω has interior points for a set of ω of positive measure. So Theorem 7 follows from

**Proposition 8.** Let 0 < s < ε. Then Φ(M) < 0 for every compact convex M with interior points and I ⊂ M ⊂ D₊.

**A formula for triangles.** Let Δ = conv{(α,0),(β,0),t}, α < β, t = (t_1,t_2), t_2 > 0, and let ℓ̄ be the mean of ℓ(α,0) and ℓ(β,0). With the coordinates (1−τ)·(base point)+τt:

(2.2)  ∫_Δy^{d−2} = (β−α)t_2^n/(nd),  ∫_Δℓy^{d−2} = (β−α)t_2^n·(2ℓ̄/n+ℓ(t))/(d(d+1)).

For Δ = conv(I∪{t}), t ∈ D₊, t_2 > 0, we have ℓ̄ = 0 and ℓ(t) ≤ 1 < (d+1)γ/n by (2.0), so

(2.3)  Φ(conv(I∪{t})) = 2t_2^n·(ℓ(t)−(d+1)γ/n)/(d(d+1)) < 0.

## 3. The extremal sets

Let q(a) = (sin a, cos a), and for −π/2 < −a_2 ≤ a_1 ≤ π/2 let M(a_1,a_2) = conv(I ∪ {q(a): −a_2 ≤ a ≤ a_1}).

**Lemma E.** If Φ(M) ≥ 0 for some M as in Proposition 8, then Φ(M) ≤ Φ(M(a_1,a_2)) for some a_1 > −a_2.

*Proof.* M_γ := M∩{ℓ ≥ γ} has interior points, otherwise Φ(M) < 0. Note ℓ(−1,0) = −s < γ. Let G_2 be the ray from (−1,0) that forms the largest angle with I among the rays that meet M_γ, and q_L ∈ G_2∩M_γ. If s < γ define G_1 and q_R in the same way with the point (1,0). Let M₊ be the set of all points of D₊ that are not above G_2 and, if s < γ, not above G_1. Then M_γ ⊂ M₊.
*M₊∩{ℓ ≤ γ} ⊂ M:* on the segment from (−1,0) to q_L, which is in M, there is a point c_L with ℓ(c_L) = γ. If s < γ, there is such a point c_R on the segment from (1,0) to q_R. The points with y ≥ 0 that are not above G_1, G_2 form a triangle with base I; its apex has ℓ > γ, because the triangle contains M_γ and ℓ < γ at the ends of the base. So the part of this triangle with ℓ ≤ γ is conv{(−1,0),(1,0),c_R,c_L} ⊂ M. If s ≥ γ, the line ℓ = γ meets I in (γ/s,0), and the points with y ≥ 0, ℓ ≤ γ that are not above G_2 form the triangle conv{(−1,0),(γ/s,0),c_L} ⊂ M.
So M₊∖M ⊂ {ℓ > γ}, M∖M₊ ⊂ {ℓ < γ}, and Φ(M) ≤ Φ(M₊). Let q(−a_2), and q(a_1) if s < γ, be the second intersections of G_2, G_1 with the unit circle; if s ≥ γ let a_1 = π/2. If −a_2 < a_1, then M₊ = M(a_1,a_2). If −a_2 ≥ a_1, then M₊ is a triangle conv(I∪{t}), t ∈ D₊, and Φ(M) ≤ Φ(M₊) < 0 by (2.3), a contradiction. ∎

**The value.** Let e(a_1,a_2) = (d+1)Φ(M(a_1,a_2)). Note ℓ(q(a)) = cos(a−φ) and (d+1)γ/d = h. The rays from 0 decompose M(a_1,a_2) into the sector over the arc and the triangles conv{0,(1,0),q(a_1)}, conv{0,(−1,0),q(−a_2)}. By (2.2)

(3.1)  e(a_1,a_2) = ∫_{−a_2}^{a_1}cos^{d−2}a·(cos(a−φ)−h)da + cos^na_1·[(s/n+cos(a_1−φ))/d−h/n] + cos^na_2·[(−s/n+cos(a_2+φ))/d−h/n].

Put **h_± = h∓s/d**. Differentiation, with cos a·sin(a∓φ) = sin a·cos(a∓φ)∓s, gives

(3.2)  ∂e/∂a_1 = cos^{d−2}a_1(1−sin a_1)(cos(a_1−φ)−h_+), ∂e/∂a_2 = cos^{d−2}a_2(1−sin a_2)(cos(a_2+φ)−h_−).

As 0 < s < ε, we have 0 < h_+ < h < h_− < 1. Let ψ_1 = arccos h_+ > ψ_2 = arccos h_− > 0, a_1* = min(φ+ψ_1, π/2), a_2* = ψ_2−φ and
 **E = E_d(s) := e(a_1*,a_2*).**

**Lemma F.** If E < 0, then e(a_1,a_2) < 0 whenever −π/2 < −a_2 < a_1 ≤ π/2.

*Proof.* By (3.2), e(·,a_2) increases while |a_1−φ| < ψ_1 and decreases otherwise. So e(a_1,a_2) ≤ max{e(−a_2,a_2), e(a_1*,a_2)} if −a_2 ≤ a_1*, and e(a_1,a_2) ≤ e(−a_2,a_2) if −a_2 > a_1*. Here e(−a_2,a_2) < 0 by (2.3). In the same way e(a_1*,·) increases while |a_2+φ| < ψ_2 and decreases otherwise; at the lower end of its range, a_2 → −a_1*, its limit is the value of a triangle, negative by (2.3), if a_1* < π/2, and 0 if a_1* = π/2. In the second case the first interval −π/2 < a_2 < −φ−ψ_2 is not empty, because h_−−s = h−s(d−1)/d > (1−ε/d)−ε(d−1)/d = 1−ε > 0, i.e. ψ_2 < arccos s = π/2−φ; and e(π/2,a_2) < 0 on it, since the function is strictly decreasing there. So e(a_1*,a_2) < 0 or e(a_1*,a_2) ≤ E < 0. ∎

By Lemmas E and F, Proposition 8 and Theorem 7 follow from

> **Proposition 9.** E_d(s) < 0 for all d ≥ 3 and 0 < s < ε_d.

## 4. Two formulas for E, and a lower bound for small tilt

In this section s < γ. This is equivalent to h_+ > s = cos(π/2−φ), i.e. to φ+ψ_1 < π/2. So a_1* = φ+ψ_1, and (3.1) with a = φ+ψ gives

(4.1)  E = ∫_{−ψ_2}^{ψ_1}cos^{d−2}(φ+ψ)(cosψ−h)dψ − (1/(nd))·[h_+cos^n(φ+ψ_1)+h_−cos^n(φ−ψ_2)].

**Second formula.** Use the rays from (−1,0) instead of 0. The ray to q(a) has the length 2cosα, α = (π/2−a)/2, and
(d+1)∫_0^{2cosα}(ℓ−γ)r^{d−1}dr = (2cosα)^d(ℓ(q(a))−h_−), sin^{d−2}α(2cosα)^d·|dα| = cos^{d−2}a(1+sin a)|da|. The rest of M(a_1*,a_2*) is conv(I∪{q(a_1*)}), for which (2.3) applies. With w(ψ) = cos^{d−2}(φ+ψ)(1+sin(φ+ψ)):

(4.2)  E = ∫_{−ψ_2}^{ψ_1}(cosψ−h_−)w(ψ)dψ − (2/(nd))·(h+ns/d)·cos^n(φ+ψ_1).

**Normalisation.** Let a_0 = arccos h, r_0 = tan a_0 = √(1/h²−1). The set {h ≤ y ≤ √(1−x²), x ≥ 0} is the sector 0 ≤ a ≤ a_0 without the triangle {0 ≤ y ≤ h, 0 ≤ x ≤ r_0y}, and ∫_0^h(y−γ)y^{d−1}dy = h^d(h/(d+1)−γ/d) = 0. So (Def) is equivalent to

(4.3)  nd∫_0^{a_0}cos^{d−2}a(cos a−h)da = h^d.

Let z(X) = (1+X²)^{−1/2} and u(X) = ndh^{−d}∫_0^Xz(Y)^d(z(Y)−h)dY. Then u is odd, and with Y = tan a, (4.3) says u(r_0) = 1. u increases on [0,r_0] and decreases on [r_0,∞), so u ≤ 1 on [0,∞); u' = ndh^{−d}z^d(z−h) decreases on [0,r_0], so u is concave there and u(X) ≥ X/r_0.

**Decomposition.** Let T = s/c, X_i = tanψ_i, so z(X_1) = h_+, z(X_2) = h_−, X_2 < r_0 < X_1 and TX_1 < 1; κ_± = (h_±/h)^d. Substitute X = tanψ in (4.1): cos(φ+ψ) = c·z(X)(1−TX), dψ = z²dX. For **𝔇 := −ndE/(h^dc^{n−1})**

 𝔇 = c[κ_+(1−TX_1)^n+κ_−(1+TX_2)^n] − ∫_{−X_2}^{X_1}(1−TX)^{n−1}u'(X)dX.

Integrate by parts, use that u is odd, and write u = 1−(1−u) on [X_2,X_1]. With
 A = (1−TX_1)^{n−1}, B = (1+TX_2)^{n−1}, C = (1−TX_2)^{n−1}, v_i = 1−u(X_i) ≥ 0,
 η_1 = 1−(c−sX_1)κ_+, η_2 = (c+sX_2)κ_−−1
the result is the identity

(4.4)  𝔇 = (Bη_2−Aη_1) − (C−A) + Av_1 + Bv_2 + J_1 + J_2,
 J_1 = (n−1)T∫_{X_2}^{X_1}(1−TX)^{n−2}(1−u)dX ≥ 0, J_2 = (n−1)T∫_0^{X_2}[(1+TX)^{n−2}−(1−TX)^{n−2}]u dX.

The only negative term is −(C−A). All terms are of second order in s. Estimates (n ≥ 2):

* X_1−X_2 = (1/h_+²−1/h_−²)/(X_1+X_2) = 4hs/(d·h_+²h_−²(X_1+X_2)), and C−A ≤ (n−1)T(X_1−X_2)(1−TX_2)^{n−2}.
* With t = s/(dh) ∈ (0,1): κ_−+κ_+ = (1+t)^d+(1−t)^d ≥ 2+d(d−1)t², κ_−−κ_+ ≥ 2dt = 2s/h, κ_− ≥ 1+s/h, 1−s/h ≤ κ_+ ≤ 1. So η_2 ≥ (c+sX_2)(1+s/h)−1 and
 η_2−η_1 = c(κ_++κ_−)−2+s[X_2(κ_−−κ_+)−(X_1−X_2)κ_+] ≥ −2(1−c)+cns²/(dh²)+2s²X_2/h−s(X_1−X_2). Bη_2−Aη_1 = (B−A)η_2+A(η_2−η_1).
* B ≥ 1+(n−1)TX_2 and A ≤ 1/(1+(n−1)TX_1), so B−A ≥ (n−1)T[X_2+X_1/(1+(n−1)TX_1)].
* With X = √(1/z²−1), dX = −dz/(z³X), and d ≥ 3: v_2 = ndh^{−d}∫_h^{h_−}z^{d−3}(z−h)dz/X ≥ ns²/(2dh³r_0), v_1 = ndh^{−d}∫_{h_+}^hz^{d−3}(h−z)dz/X ≥ ns²h_+^{d−3}/(2dh^dX_1).
* u(X) ≥ X/r_0 and (1+y)^{n−2}−(1−y)^{n−2} ≥ 2(n−2)y for 0 ≤ y ≤ 1, so J_2 ≥ (2/3)(n−1)(n−2)T²X_2³/r_0.

Insert this in (4.4), drop J_1 and divide by s²: 𝔇/s² ≥ L_d(s), where with G = 4h/(d·h_+²h_−²(X_1+X_2))

(4.5)  L_d(s) = −((n−1)/c)G(1−TX_2)^{n−2} + ((n−1)/c)[X_2+X_1/(1+(n−1)TX_1)]·[c/h+X_2+sX_2/h−s/(1+c)] + A·[−2/(1+c)+cn/(dh²)+2X_2/h−G] + A·nh_+^{d−3}/(2dh^dX_1) + B·n/(2dh³r_0) + (2/3)(n−1)(n−2)X_2³/(c²r_0),

provided that the second bracket of the second term is ≥ 0. L_d is an explicit function that is continuous at s = 0.

## 5. Proof of Proposition 9 for 3 ≤ d < 1000

This is `code_A2/two_contacts.py` (ball arithmetic with 160 bits, python-flint; a comparison is accepted only if it holds for the whole balls). For each d the number h is enclosed by a sign change of the left side minus the right side of (4.3), which is a strictly decreasing function of h ([A], Lemma C (i)). The integrals are ∫_0^a cos^m t dt = sin a·cos^{m+1}a·₂F₁(1,(m+2)/2;3/2;sin²a). Let σ = s/ε.

**(i) 0 < σ ≤ 1/2.** Here s < 9/20 < γ, since γ > (d−9/10)/(d+1) ≥ 0.525 by [A], Lemma C (ii). L_d(s) > 0 is verified on 64 (or more) subintervals. The smallest lower bound of ε²L_d for 3 ≤ d < 1000 is 0.4246. So 𝔇 > 0 and E < 0.

**(ii) 1/2 ≤ σ ≤ S**, S ∈ [0.8, 0.97] chosen by the program. For fixed (a_1,a_2) and variable φ write e_φ(a_1,a_2) = (d+1)∫_{M(a_1,a_2)}(x sinφ+y cosφ−γ)y^{d−2}. Its first and second derivatives in φ are at most
 ρ := (d+1)∫_{D₊}√(x²+y²)·y^{d−2}dxdy = ∫_{−π/2}^{π/2}cos^{d−2}a da
in absolute value. *Let φ' < φ'' be two values with φ''−φ' ≤ ψ_2(φ')+ψ_2(φ''). Then for φ' ≤ φ ≤ φ''*

(5.1)  E(φ) ≤ max{E(φ'),E(φ'')}+ρ(φ''−φ')²/8.

Indeed, let (a_1,a_2) = (a_1*(φ),a_2*(φ)). A C² function f with |f''| ≤ ρ on an interval of length δ is at most the maximum of its values at the ends plus ρδ²/8. So it is enough that e_{φ'}(a_1,a_2) ≤ E(φ') and e_{φ''}(a_1,a_2) ≤ E(φ''). By (3.1) e_{φ'} is a function of a_1 plus a function of a_2, so the two variables can be treated separately, and by (3.2) for the angle φ' the inequality holds if a_1 ≥ φ'−ψ_1(φ') and a_2 ≥ −φ'−ψ_2(φ'), and similarly for φ''. ψ_2 decreases and ψ_1 increases with φ, and ψ_1 > ψ_2. The first condition for φ' is clear (a_1 ≥ φ or a_1 = π/2), the second one says φ−φ' ≤ ψ_2(φ)+ψ_2(φ'), which follows from the assumption. For φ'': a_1 = φ+ψ_1(φ) ≥ φ''−ψ_1(φ'') follows from the assumption (or a_1 = π/2), and a_2 = ψ_2(φ)−φ ≥ −φ''. 
The program evaluates E at points from σ = 1/2 to a point ≥ S and verifies that the right side of (5.1) is negative for neighbours (32954 points for all d together).

**(iii) S ≤ σ < 1.** For d = 3 the estimate E(φ) ≤ E(φ')+ρ(φ−φ') with the last point φ' (same argument, first derivative) is enough; it needs arcsin ε−φ' ≤ ψ_2(φ'). For d ≥ 4 the program checks φ+ψ_1 < π/2 and uses (4.2): the integrand is negative for ψ > ψ_2, and on [−ψ_2,ψ_2] it is at most (1−h_−)·2cos^{d−2}(max(φ−ψ_2,0)). So E < 0 if
 4ψ_2(1−h_−)cos^{d−2}(max(φ−ψ_2,0)) < (2/(nd))(h+ns/d)cos^n(φ+ψ_1),
which is verified on 16 subintervals of [S,1] with every monotone quantity taken at the unfavourable end.

Output: "d from 3 to 999 : ALL VERIFIED". ∎

## 6. Proof of Proposition 9 for d ≥ 1000

**Constants.** ε < 0.105: by [A], (6.1), with ε replaced by 0.105, it is enough that (2/3)·0.105^{3/2}·√(1+h_0)·(d−1)/√d > h_0, h_0 = 1−0.105/d; the left side is > 1.01 for d = 1000 and increases with d. Let q = 1−h = ε/d < 1.05·10^{−4}, σ = s/ε ∈ (0,1), so h_+ = 1−q(1+σ), h_− = 1−q(1−σ). Then s < 0.105 < γ, c > 0.99447, r_0² = q(2−q)/h² < 2.101·10^{−4}, r_0 < 0.0145. Put
 K = ndr_0³/3, x_i = X_i/r_0, ω = (n−1)Tr_0.

(6.1) *0.895 < K < 1.0002.* Let I(r) = arsinh r−r/√(1+r²). Then I'(r) = r²(1+r²)^{−3/2} ∈ [r²(1−3r²/2), r²], so ∫_0^{r_0}(z−h)dX = I(r_0) ∈ [(r_0³/3)(1−0.9r_0²), r_0³/3]. As h ≤ z ≤ 1 on [0,r_0], the equation u(r_0) = 1 gives ndI(r_0) ≤ 1 ≤ h^{−d}ndI(r_0). So K(1−0.9r_0²) ≤ 1 and K ≥ h^d ≥ 1−ε.

(6.2) *ω = (3/2)Kκσ with 0.9987 < κ < 1.0057.* Since s = σdq and q = r_0²h²/(2−q), ω = (n−1)σdr_0³h²/((2−q)c), so κ = ((n−1)/n)·h²/((1−q/2)c).

(6.3) *x_1 = √(1+σ)(1+t_1), x_2 = √(1−σ)(1+t_2) with |t_i| ≤ 2.1·10^{−4}; x_1²−1 ≥ σ, 1−x_2² ≥ σh, x_1−x_2 ≤ 2.0004σ/(x_1+x_2).* For z = 1−q' we have X² = q'(2−q')/(1−q')². So x_2² = (1−σ)·((2−q(1−σ))/(2−q))·(h²/h_−²) ∈ (1−σ)[1−2q,1+q] and x_1² = (1+σ)·((2−q(1+σ))/(2−q))·(h²/h_+²) ∈ (1+σ)[1−q,1+3q]. Next, 1−x_2² = (h_−²−h²)/(h_−²q(2−q)) = σ(2h+qσ)/(h_−²(2−q)) ≥ σh, and x_1²−1 = σ(2h−qσ)/(h_+²(2−q)) ≥ σ because 2h−q = 2−3q ≥ (1−q)²(2−q) ≥ h_+²(2−q). Finally x_1²−x_2² = 4h³σ/((2−q)h_+²h_−²) and h_+²h_−² = (h²−q²σ²)².

**Case 1: 0 < σ ≤ 3/4.** We bound the terms of (4.4).
* *Bη_2−Aη_1 ≥ 0.* From Section 4, η_2 ≥ cs/h+sX_2−(1−c) > 0 and η_1 ≤ cs/h+sX_1+(1−c). As A ≤ 1 ≤ B, BX_2−AX_1 ≥ −(X_1−X_2), so Bη_2−Aη_1 ≥ s{(B−A)c/h−(X_1−X_2)−(A+B)s/(1+c)}. Here x_1 ≥ 1 and ω ≥ 1.34σ give B−A ≥ 1−A ≥ 1−e^{−ωx_1} ≥ 1−e^{−1.34σ} ≥ 0.73σ; x_1+x_2 ≥ 1.41 gives X_1−X_2 ≤ 0.0145·2.0004σ/1.41 < 0.021σ; σ√(1−σ) ≤ 0.385 gives ωx_2 ≤ 0.582, A+B ≤ 1+e^{0.582} < 2.8, and s/(1+c) ≤ 0.0527σ. So the bracket is at least (0.72−0.021−0.148)σ > 0.
* C−A ≤ ω(x_1−x_2)e^{−(n−2)TX_2} ≤ 1.0016·ω(x_1−x_2)e^{−ωx_2}, as TX_2 < 0.0016.
* B ≥ 0.9998e^{ωx_2} (log(1+y) ≥ y−y²/2) and A ≥ 0.9977e^{−ωx_1} (log(1−y) ≥ −y−y² for 0 ≤ y ≤ 1/2, and (ωx_1)² ≤ 2.25, n−1 ≥ 998).
* For X ≤ r_0: z−h = ∫_X^{r_0}Y(1+Y²)^{−3/2}dY ≥ h³(r_0²−X²)/2. So v_2 ≥ nd∫_{X_2}^{r_0}(z−h)dX ≥ Kh³(1−x_2)²(1+x_2/2) ≥ σ²Kh⁵(1+x_2/2)/(1+x_2)².
* For r_0 ≤ X ≤ X_1: h−z ≥ h_+³(X²−r_0²)/2 and (z/h)^d ≥ κ_+ ≥ 1−s/h. So v_1 ≥ K(1−s/h)h_+³(x_1−1)²(x_1+2)/2 ≥ σ²K(1−s/h)h_+³(x_1+2)/(2(1+x_1)²).
* J_2 ≥ (2/3)((n−2)/(n−1))ω²x_2³, J_1 ≥ 0.

Together, 𝔇/(Kσ²) ≥ F with

(6.4)  F = −3.006κ/(x_1+x_2)·e^{−ωx_2} + 0.4985(1−0.1051σ)(x_1+2)/(1+x_1)²·e^{−ωx_1} + 0.9992(1+x_2/2)/(1+x_2)²·e^{ωx_2} + 1.498Kκ²x_2³,

ω = 1.5Kκσ. `code_A2/large_d.py` verifies F > 0.148 for all σ ∈ [0,3/4], K ∈ [0.895,1.0002], κ ∈ [0.9987,1.0057], |t_1|,|t_2| ≤ 2.1·10^{−4} (12000 boxes in (σ,K)).

**Case 2: 3/4 ≤ σ < 1.** In (4.2) drop the integral over [ψ_2,ψ_1], which is negative, and substitute X = tanψ; sin(φ+ψ) = z(s+cX). The integral over [−ψ_2,ψ_2] is
 c^{n−1}∫_{−X_2}^{X_2}(1−TX)^{n−1}z^d(z−h_−)(1+zs+zcX)dX ≤ c^{n−1}·2(1+s)cosh(ωx_2)·X_2³/3,
because for ±X together the factor (1−TX)^{n−1}(1+zs+zcX)+(1+TX)^{n−1}(1+zs−zcX) is at most (1+s)·2cosh((n−1)TX), z^d ≤ 1, and z−h_− ≤ (X_2²−X²)/2. So E < 0 if
 Kx_2³cosh(ωx_2) < c·((h+ns/d)/(1+s))·h_+^n·(1−TX_1)^n.
Here (h+ns/d)/(1+s) ≥ 1−q−s/d > 0.9997, h_+^n ≥ h_+^d ≥ 1−ε(1+σ) ≥ 1−0.105(1+σ), and (1−TX_1)^n ≥ 0.9932e^{−ωx_1} (as ωx_1 ≤ 2.135). So it is enough that

(6.5)  1.0002·x_2³cosh(ωx_2) < 0.9873(1−0.105(1+σ))e^{−ωx_1}, with ω = 1.5·1.0002·κσ.

(Both sides are monotone in K, so K = 1.0002 is the worst case.) Both sides decrease for σ ≥ 2/3 up to the factors 1+t_i. Values with κ = 1.0057: the left side at σ = 0.75, 0.8, 0.9 is < 0.146, 0.103, 0.035; the right side at σ = 0.8, 0.9, 1 is > 0.158, 0.121, 0.092. This proves (6.5) on [0.75,0.8], [0.8,0.9], [0.9,1]. (It is also verified by `large_d.py`.) ∎

This proves Proposition 9 and Theorem 7. ∎

## 7. What remains open, and a remark

* Open: |g−o| ≤ c_dR for all K, d ≥ 3. By Theorem 7 and [A], Theorem 3, a counterexample would have no two antipodal contact points and no half-turn symmetry, and every system of contact points with o in its convex hull would be tilted against g−o.
* The margin in Theorem 7 is not small: for a pair with ⟨p,v⟩ = s one has 𝔇 ≈ 1.05…1.25·(s/ε)² for small s, and the untilted value 0 is attained only in the limit of thin bodies. [numerical]
* The method does not extend directly to more contact points: the decomposition (2.1) into half-planes bounded by a common line uses that the two points and o are collinear.

## 8. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T7 | diam K = 2R ⟹ |g−o| < c_dR, d ≥ 3; optimal | [proved; for 3 ≤ d < 1000 with a finite computation in ball arithmetic] |
| P8, P9 | planar inequality; E_d(s) < 0 | [proved; same remark] |
| N | cross-checks (direct quadrature of E, exact 𝔇 against the bounds of Sections 4 and 6) | [numerical], not used |

## 9. Literature and novelty

Same sources as [A], Section 13. No result for the pair (centroid, circumcentre) in dimension ≥ 3 was found, in particular none for bodies whose diameter is twice the circumradius. *Verdict:* Theorem 7: NEW AS FAR AS WE CAN TELL (d ≥ 3).

## 10. Where an auditor should attack

1. Lemma E: M₊∩{ℓ ≤ γ} ⊂ M, also for s ≥ γ (this occurs only for d = 3, 0.5971 ≤ s < 0.6117).
2. (3.2) and Lemma F when a_1* = π/2.
3. The identity (4.4) and the signs in the estimates below it.
4. (5.1): the comparison e_{φ'}(a_1,a_2) ≤ E(φ').
5. Section 6: the constants in (6.1)–(6.4).

## Errata after the audit (22 December 2026, 05:29 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (hostile audit `audit_hostile_A2.md`, blind reconstruction `blind_reconstruction_A2.md`). No statement was changed. R1–R3 are the remarks 1–3 in `audit_hostile_A2.md`, Section 5.

* **R1.** Section 6, Case 1, second item: read "as TX_2 < 0.0007" in place of "as TX_2 < 0.0016". (e^{0.0016} is slightly larger than 1.0016. The correct bound is TX_2 = ωx_2/(n−1) ≤ 0.582/998 < 0.0007, so the printed factor 1.0016 is right.)
* **R2.** Section 5 (iii), d = 3: the program takes the point φ' = arcsin(Sε), not the last point of (ii). Both are allowed.
* **R3. Two simplifications.** For d ≥ 4 step (ii) of Section 5 is not needed: L_d(s) > 0 for small σ and the bound from (4.2) for the other σ cover (0,1] (audit, Section 3). For d ≥ 1000 the inequality (6.4) reduces to one variable and to a table with nine lines, so this part needs no computer (audit, Section 4).
* **R4. The range of the computation.** The blind reconstruction has a proof without a computer for all d ≥ 100. So only 3 ≤ d ≤ 99 depends on a computation. It also proves the inequality |c(M)| ≤ c_d for the centroid c(M) of every planar convex set M between the segment and the half disc (weight y^{d−2}); Theorem 7 follows from it directly, without [A], Theorem 3.
