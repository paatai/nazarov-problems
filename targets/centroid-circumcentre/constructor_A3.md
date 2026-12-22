Curated by Paata Ivanisvili

# N121, supplement A3: the sharp constant for |centroid − circumcentre|/R for all convex bodies

Problem id: N121. Constructor A, third file (22 December 2026). `constructor_A.md` and `constructor_A2.md` are unchanged; they are quoted as [A] and [A2].

**Status: PROVED for every d ≥ 3** (complete proof below, not yet audited). The last step, the sign of one explicit function of one variable for each d, is a finite computation in ball arithmetic: `code_A3/one_sided.py` for 3 ≤ d < 1000 (about 5 minutes), and `code_A3/large_d_one_sided.py` for all d ≥ 1000 at once, after a rescaling (half a minute). Everything else is by hand.

## 1. Claim

d ≥ 2; K ⊂ R^d a convex body, g its centroid, B(o,R) the smallest ball containing K; c_d ∈ (0,d/(d+1)) is the constant of [A]:
 (Def)  ∫_h^1 (t−γ)t^{d−2}√(1−t²)dt = h^d/((d−1)d(d+1)), h = (d+1)γ/d, γ = c_d.

> **Theorem 10.** Let d ≥ 3. Then |g(K)−o(K)| < c_d·R(K) for **every** convex body K ⊂ R^d. The constant c_d is optimal.

So the conjecture C_d = c_d of [A], Section 11, is true in every dimension. (c_3 = 0.597083, c_4 = 0.689642, c_5 = 0.748124, c_10 = 0.871947.) For d = 2 the inequality |g−o| ≤ c_2R is the theorem of Dutkevich (1976) and Scott (1989). Optimality is proved in [A], Section 7. Theorem 10 contains Theorem 7 of [A2]; the proof below does not use [A2] except for two formulas.

**Main idea.** Fix a direction v and let y = y_h+y_vv. The indefinite form 𝔹(y,y') = ⟨y_h,y'_h⟩−ρy_vy'_v, with an explicit ρ = ρ(d), selects contact points p_j (a point x of conv P that is extremal for 𝔹) and cuts K by cones into convex pieces K_j ∋ 0, p_j. In the piece K_j a direction u of large height satisfies 𝔹(p_j,u) ≥ 0. Half-planes bounded by the line Rp_j reduce ∫_{K_j}(⟨x,v⟩−γ)dx ≤ 0 to a *one-sided* planar inequality with a single contact point, and this to one inequality in one variable.

## 2. Constants and facts

n = d−1, γ = c_d, h = (d+1)γ/d, ε = d(1−h), r_0 = √(1/h²−1), a_0 = arccos h. By [A], Lemma C (ii), 0 < ε < 9/10. By [A2], (4.3), (Def) is equivalent to

(2.1)  nd∫_0^{a_0}cos^{d−2}a·(cos a−h)da = h^d.

Put

(2.2)  κ = (1/n − h^n(1−√(1−h²))/d)/(1−h),  ρ = κ−1.

For |s| < 1 let φ = arcsin s, T = s/√(1−s²), ψ_*(s) = arctan(ρT). Let s_max ∈ (0,1) be the number with ρT = r_0. For −ε < s < γ let ψ_1(s) = arccos(h−s/d) and

(2.3)  𝔈(s) = ∫_{ψ_*}^{ψ_1}cos^{d−2}(φ+ψ)(cosψ−h)dψ − (h−s/d)cos^n(φ+ψ_1)/(nd).

𝔈(0) = 0 by (2.1). (ρ is chosen so that 𝔈'(0) = 0, see Section 7.) We use the following facts about these numbers; they are verified in Section 7 (3 ≤ d < 1000) and Section 8 (d ≥ 1000).

* (F0) ρ > 0, ε < h. (F1) κε² < 1. (F2) r_0² < ρ; equivalently κh² > 1. (F3) s_max < γ.
* (F4) κsd(t_s−h) < 1−κs² and (F5) nt_s < dh−s for 0 < s ≤ s_max, where t_s = (1+ρ²T²)^{−1/2}.
* (F6) 𝔈(s) < 0 for −min(ε,s_max) ≤ s ≤ s_max, s ≠ 0 (for s = −ε: the limit value).
* (F7) If s_max < ε (for instance d = 3): for −ε < s ≤ −s_max the expression (2.3) with ψ_* replaced by −a_0 is negative.

Notation: S is the unit sphere. For a fixed unit vector v and y ∈ R^d: y_v = ⟨y,v⟩, y_h = y−y_vv,
 𝔹(y,y') = ⟨y,y'⟩−κy_vy'_v = ⟨y_h,y'_h⟩−ρy_vy'_v,  𝒦 = {y: y_v ≤ 0, |y_h|² ≤ ρy_v²}.
𝔹 is non-degenerate; 𝒦 is a closed convex cone with interior {y_v < 0, 𝔹(y,y) < 0}.

## 3. Selection of the contact points

**Lemma G.** Let v ∈ S, P ⊂ S finite, 0 ∈ conv P and p_v > −ε for all p ∈ P. There are finitely many different points p_j ∈ P, numbers λ_j > 0 and vectors a_j (j ∈ J ≠ ∅) such that
(a) 𝔹(a_j,a_j) > 0, and the vectors n_j = a_j/𝔹(a_j,a_j)^{1/2} are pairwise different;
(b) 𝔹(n_i,p_j) ≤ 𝔹(n_j,p_j) for all i, j ∈ J, 𝔹(n_j,p_j) > 0 and Σ_iλ_i𝔹(a_i,p_j) = 0;
(c) for every u ∈ S with u_v ≥ h: Σ_jλ_j𝔹(a_j,u) ≥ 0, and 𝔹(a_j,u) ≥ 0 implies 𝔹(p_j,u) ≥ 0;
(d) −ε < ⟨p_j,v⟩ < κ^{−1/2}.

*Proof.* Three remarks. Let x ∈ 𝒦∖{0}; then x_v < 0 and |x_h| ≤ √ρ|x_v|.
(3.1) *If u ∈ S and u_v ≥ h, then 𝔹(x,u) ≥ 0:* 𝔹(x,u) ≥ −|x_h||u_h|+ρ|x_v|u_v ≥ √ρ|x_v|(√ρu_v−|u_h|) ≥ 0, since |u_h|/u_v ≤ r_0 < √ρ by (F2).
(3.2) *On E_x = {y: 𝔹(x,y) = 0} the form 𝔹 is positive semidefinite, and 𝔹(y,y) = 0 for y ∈ E_x only if y ∈ Rx.* Indeed ρ|x_v||y_v| = |⟨x_h,y_h⟩| ≤ √ρ|x_v||y_h|, so ρy_v² ≤ |y_h|². Equality with y_h ≠ 0 forces y_h = tx_h, |x_h|² = ρx_v², and then y_v = tx_v; if y_h = 0, then y_v = 0. (If 𝔹(x,x) < 0, then Rx∩E_x = {0} and 𝔹 is positive definite on E_x.)
(3.3) *If p ∈ S and 𝔹(x,p) ≤ 0, then κp_v² < 1 or p_v < 0, unless 𝔹(x,x) = 0 and p = −x/|x|.* If p_v ≥ 0, then ρ|x_v|p_v ≤ −⟨x_h,p_h⟩ ≤ √ρ|x_v||p_h|, so ρp_v² ≤ |p_h|² = 1−p_v². Equality (with p_v > 0) forces |x_h|² = ρx_v² and p_h = −tx_h with t > 0, and then p_v = −tx_v, p = −tx.

*Case 1: conv P contains an interior point of 𝒦.* Let x be a point of the compact set conv P∩𝒦 at which −𝔹(y,y) is maximal; 𝔹(x,x) < 0, so x is an interior point of 𝒦. For y ∈ conv P and small t > 0 the point x+t(y−x) is in conv P∩𝒦, so −𝔹(x+t(y−x),x+t(y−x)) ≤ −𝔹(x,x), and t → 0 gives 𝔹(x,y) ≥ 𝔹(x,x). Write x = Σ_{j∈J}λ_jp_j with different p_j ∈ P, λ_j > 0, Σλ_j = 1. Then 𝔹(x,p_j) = 𝔹(x,x) for all j ∈ J. Let a_j = p_j−x ∈ E_x. If a_j = 0, then 1−κx_v² = 𝔹(x,x) < 0 and p_{j,v} = x_v < −κ^{−1/2} < −ε by (F1), which is excluded. So 𝔹(a_j,a_j) > 0. As no p_j equals x, |x| < 1; a ray from x meets S once, so the n_j are different. (b) 𝔹(n_i,p_j) = 𝔹(n_i,a_j) ≤ 𝔹(a_j,a_j)^{1/2} = 𝔹(n_j,p_j) by the Cauchy–Schwarz inequality on E_x, and Σλ_ia_i = 0. (c) Σλ_ja_j = 0 and 𝔹(p_j,u) = 𝔹(a_j,u)+𝔹(x,u); use (3.1). (d) 𝔹(x,p_j) = 𝔹(x,x) < 0; use (3.3).

*Case 2: conv P∩int 𝒦 = ∅.* The two convex sets are separated by a linear function. As 𝒦 is a cone and 0 ∈ conv P, there is ζ ≠ 0 with ⟨ζ,·⟩ ≥ 0 on conv P and ⟨ζ,·⟩ ≤ 0 on 𝒦. Write ⟨ζ,y⟩ = 𝔹(x_0,y). Testing with y = (y_h,−1), |y_h| ≤ √ρ, we get √ρ|x_{0,h}|+ρx_{0,v} ≤ 0, i.e. x_0 ∈ 𝒦∖{0}. Let 0 = Σλ_jp_j with different p_j ∈ P, λ_j > 0. Since 𝔹(x_0,p_j) ≥ 0, all these numbers are 0, p_j ∈ E_{x_0}. If p_j ∈ Rx_0, then 𝔹(x_0,x_0) = 0 and κp_{j,v}² = 1; p_j = x_0/|x_0| has the height −κ^{−1/2} < −ε and is excluded, so p_j = p_* := −x_0/|x_0|. Let J be the set of all j with p_j ≠ p_*; it is not empty. Put a_j = p_j. (a) holds by (3.2); unit vectors with n_i = n_j are equal. (b) is the Cauchy–Schwarz inequality for the semidefinite form 𝔹 on E_{x_0}; moreover Σ_{i∈J}λ_ip_i is 0 or −λ_*p_*, a multiple of x_0, and 𝔹(x_0,p_j) = 0. (c) Σ_{j∈J}λ_j𝔹(p_j,u) is 0 or (λ_*/|x_0|)𝔹(x_0,u) ≥ 0 by (3.1). (d) (3.3), as p_j ≠ p_*. ∎

## 4. The pieces

Let o = 0, R = 1, and let P ⊂ K∩S be finite with 0 ∈ conv P. We prove for **every** unit vector v

(4.1)  J_v(K) := ∫_K(⟨x,v⟩−γ)dx < 0.

This gives ⟨g,v⟩ < γ for all v, i.e. |g| < γ. If some y ∈ K has ⟨y,v⟩ ≤ −ε, then by [A], Lemma B, (d+1)⟨g,v⟩ ≤ d·h_K(v)+⟨y,v⟩ ≤ d−ε = (d+1)γ; one of the inequalities is strict (if h_K(v) = 1, then K∩{⟨x,v⟩ = 1} = {v} and the first one is). So let ⟨y,v⟩ > −ε on K, and take p_j, λ_j, a_j, n_j from Lemma G. Let
 𝒞_j = {u ∈ R^d: 𝔹(n_j,u) ≥ 𝔹(n_i,u) for all i ∈ J},  K_j = K∩𝒞_j.
The 𝒞_j are closed convex cones that cover R^d, and 𝒞_i∩𝒞_j lies in the hyperplane 𝔹(n_i−n_j,·) = 0. So J_v(K) = Σ_jJ_v(K_j). K_j is convex, 0 ∈ K_j, and p_j ∈ K_j by (b). By (b) some i has 𝔹(n_i,p_j) < 0 < 𝔹(n_j,p_j), so −p_j ∉ 𝒞_j. Moreover

(4.2)  *u ∈ 𝒞_j∩S, u_v ≥ h ⟹ 𝔹(p_j,u) ≥ 0.*

Indeed Σ_iλ_i𝔹(a_i,a_i)^{1/2}𝔹(n_i,u) ≥ 0 by (c), so the largest of the numbers 𝔹(n_i,u), which is 𝔹(n_j,u), is ≥ 0; use the second part of (c).

Fix j, p = p_j, s = ⟨p,v⟩. For a unit vector ω ⊥ p let τ = ⟨ω,v⟩ and M_ω = {(x,y): y ≥ 0, xp+yω ∈ K_j}. With polar coordinates in p^⊥

(4.3)  J_v(K_j) = ∫_ω∫_{M_ω}(sx+τy−γ)y^{d−2}dxdy dω.

M_ω is compact and convex, M_ω ⊂ D₊ = {x²+y² ≤ 1, y ≥ 0}, M_ω∩{y = 0} = [0,1]×{0}. For u = cosχ·p+sinχ·ω we have u_v = s cosχ+τ sinχ and 𝔹(p,u) = cosχ−κsu_v = (1−κs²)cosχ−κsτ sinχ. So (4.2) says that M_ω satisfies the condition (C) of the next proposition.

**Proposition 11.** Let −ε < s < κ^{−1/2}, s²+τ² ≤ 1, ℓ(x,y) = sx+τy, u_χ = (cosχ,sinχ). Let M ⊂ D₊ be compact and convex with M∩{y = 0} = [0,1]×{0} such that

(C) if M contains a positive multiple of u_χ, 0 < χ < π, and ℓ(u_χ) ≥ h, then (1−κs²)cosχ ≥ κsτ sinχ.

Then Φ(M) := ∫_M(ℓ−γ)y^{d−2}dxdy ≤ 0, and Φ(M) < 0 if M has interior points and (s,τ) ≠ (0,1).

*Proof of Theorem 10 from Proposition 11.* Some K_j has interior points; for it M_ω has interior points for all ω in a non-empty open set, and (s,τ) = (0,1) only for ω = v, a single point of a sphere of dimension d−2 ≥ 1. So J_v(K_j) < 0; for the other pieces J_v(K_i) ≤ 0. ∎

## 5. Proof of Proposition 11: the extremal sets

Let M have interior points. A direction u_χ is *a direction of M* if M contains a positive multiple of it; the directions of M form an interval of χ that begins at 0. For a direction u with ℓ(u) ≤ h and 0 < ϱ ≤ 1

(5.1)  (d+1)∫_0^ϱ(rℓ(u)−γ)r^{d−1}dr = ϱ^d(ϱℓ(u)−h) ≤ 0.

**(i) If ℓ(u) ≤ h for all directions of M, then Φ(M) < 0,** by (5.1) in polar coordinates (equality in (5.1) needs ϱ = 1, ℓ(u) = h, which holds for at most two directions). This is the case

* if τ ≤ 0: then ℓ(u_χ) ≤ s cosχ ≤ max(s,0) < κ^{−1/2} < h for χ ≤ π/2, and ℓ(u_χ) ≤ |s| < ε < h for χ > π/2, s < 0;
* if s ≥ s_max: suppose ℓ := ℓ(u_χ) ≥ h for a direction of M. Let v' be a unit vector of R³ whose first two coordinates are (s,τ). (C) says κsℓ ≤ cosχ; and cosχ = ⟨e_1,u_χ⟩ ≤ sℓ+√(1−s²)√(1−ℓ²), as s and ℓ are the inner products of v' with the unit vectors e_1 and u_χ. So

(5.2)  ρTℓ ≤ √(1−ℓ²), i.e. ℓ ≤ t_s,

 and t_s ≤ (1+r_0²)^{−1/2} = h.

**From now on −ε < s < s_max, τ > 0, and ℓ(u) > h for some direction of M.** By (F3), s < γ. The set of all χ ∈ (0,π) with ℓ(u_χ) ≥ h is an interval, because ℓ(u_χ) = |(s,τ)|cos(χ−χ_v) and |(s,τ)| ≤ 1. For 0 < χ_1 ≤ χ_2 < π let N(χ_1,χ_2) be the union of the unit segments [0,u_χ], χ_1 ≤ χ ≤ χ_2, and of the triangle conv{0,(1,0),u_{χ_1}}. By [A2], (2.2),

(5.3)  V(χ_1,χ_2) := (d+1)Φ(N(χ_1,χ_2)) = ∫_{χ_1}^{χ_2}sin^{d−2}χ·(ℓ(u_χ)−h)dχ+𝒯(χ_1), 𝒯(χ) = sin^nχ·[(s/n+ℓ(u_χ))/d−h/n],

(5.4)  (d+1)Φ(conv{0,(1,0),ϱu_χ}) = ϱ^nsin^nχ·[(s/n+ϱℓ(u_χ))/d−h/n].

**Lemma H.** *If Φ(M) ≥ 0, there are χ_1 ≤ χ_2 such that u_{χ_2} is a direction of M, ℓ(u_{χ_2}) ≥ h and (d+1)Φ(M) ≤ V(χ_1,χ_2).*

*Proof.* M_γ := M∩{ℓ ≥ γ} has interior points, otherwise Φ(M) < 0. Since ℓ(0) = 0 < γ and ℓ(1,0) = s < γ, neither 0 nor (1,0) is in M_γ. M° := conv({0,(1,0)}∪M_γ) ⊂ M and M∖M° ⊂ {ℓ < γ}, so Φ(M) ≤ Φ(M°). Let χ_m < π be the largest angle of a point of M_γ, q_L ∈ M_γ a point with this angle. All points of M_γ have y > 0 and x < 1; let G be the ray from (1,0) through a point q_R ∈ M_γ that forms the largest angle with the direction of 0 (i.e. the supporting ray of M_γ from (1,0) for which M_γ and 0 lie on the same side of its line). Let R' be the set of points of the sector {0 ≤ χ ≤ χ_m} on this side of G; it is convex, its boundary consists of [0,1]×{0}, a part of the ray of q_L and a part of G. Let M'' = R'∩D₊. Then M° ⊂ M''. On the ray of q_L and on G the function ℓ increases from a value < γ and reaches γ at points c_L ∈ [0,q_L], c_R ∈ [(1,0),q_R], which are in M°. (If the two rays meet in a point t, then t is not between 0 and q_L, so ℓ(t) ≥ γ; if they do not meet, then ℓ > 0 on the recession directions of R'.) So R'∩{ℓ ≤ γ} = conv{0,(1,0),c_R,c_L} ⊂ M°, M''∖M° ⊂ {ℓ > γ} and Φ(M°) ≤ Φ(M'').
Let u_{χ_1} be the second intersection of the line of G with the unit circle. *If χ_1 < χ_m,* then M'' = N(χ_1,χ_m). If ℓ(u_{χ_m}) ≥ h, take χ_2 = χ_m. If not, lower χ_2 from χ_m as long as ℓ(u_{χ_2}) < h and χ_2 > χ_1; the integrand in (5.3) is negative there, so V(χ_1,χ_2) increases. We stop with ℓ(u_{χ_2}) = h, or with χ_2 = χ_1, i.e. at the triangle conv{0,(1,0),u_{χ_1}}, which is treated below. *If χ_1 ≥ χ_m,* then M'' is a triangle conv{0,(1,0),ϱu_{χ_m}}, ϱ ≤ 1. For a triangle conv{0,(1,0),ϱu_χ} with Φ ≥ 0, (5.4) gives ϱℓ(u_χ) ≥ (dh−s)/n = h+(h−s)/n > h, so ℓ(u_χ) > h; and (5.4) increases with ϱ where it is ≥ 0, so (d+1)Φ ≤ 𝒯(χ) = V(χ,χ). In all cases χ_2 ≤ χ_m, so u_{χ_2} is a direction of M. ∎

## 6. Proof of Proposition 11: reduction to one variable

It remains to show: **V(χ_1,χ_2) < 0 (≤ 0 if (s,τ) = (0,1)) whenever χ_1 ≤ χ_2, ℓ(u_{χ_2}) ≥ h and (1−κs²)cosχ_2 ≥ κsτ sinχ_2.** With Lemma H and (C) this proves Proposition 11.

Put X = cotχ, z(X) = sinχ = (1+X²)^{−1/2}, X_i = cotχ_i, X_2 ≤ X_1, and θ = κs/(1−κs²) (the denominator is > 0). The condition is X_2 ≥ θτ. As ℓ(u_χ) = z(X)(sX+τ), dχ = −z²dX,

(6.1)  V = W_τ(X_1;X_2) := ∫_{X_2}^{X_1}z^d(z(sX+τ)−h)dX + z_1^n[(s/n+z_1(sX_1+τ))/d−h/n], z_1 = z(X_1).

(6.2)  ∂W_τ/∂τ = ∫_{X_2}^{X_1}z^{d+1}dX+z_1^d/d ≥ z(X_2)^d/d > 0, because (z^d)' = −dXz^{d+2} and |X|z ≤ 1.

**The central slice τ = c := √(1−s²).** Put χ = π/2−φ−ψ; then ℓ(u_χ) = cosψ, sinχ = cos(φ+ψ), and (1−κs²)cosχ ≥ κsc·sinχ means ψ ≥ ψ_*(s), because cosχ−κs·cosψ = c·sinψ−ρs·cosψ. For a start angle ψ_2 and an end angle ψ ≥ ψ_2 the value (6.1) is
 w(ψ) = ∫_{ψ_2}^ψcos^{d−2}(φ+ψ')(cosψ'−h)dψ'+cos^n(φ+ψ)[(s/n+cosψ)/d−h/n], w'(ψ) = cos^{d−2}(φ+ψ)(1−sin(φ+ψ))(cosψ−h+s/d)
([A2], (3.2)). So on [ψ_2,π/2−φ) the function w is at most the maximum of w(ψ_2) and w(ψ_1), ψ_1 = arccos(h−s/d) (ψ_1 < π/2−φ because s < γ). For ψ_2 = ψ_* we have w(ψ_1) = 𝔈(s).

**(a) 0 < s < s_max.** *Step 1: W_τ(X_1;X_2) ≤ W_τ(X_1;θτ).* Let χ_h be the largest χ with ℓ(u_χ) ≥ h and χ_v ∈ (0,π/2) the angle of (s,τ). Then χ_h ≥ χ_v, so cosχ_h ≤ s/|(s,τ)| ≤ s/h < κsh by (F2), as |(s,τ)| ≥ ℓ(u_{χ_2}) ≥ h. So u_{χ_h} violates the condition, i.e. cotχ_h < θτ ≤ X_2, and the integrand of (6.1) is ≥ 0 on [θτ,X_2].
*Step 2: increase τ to c.* Let τ' run from τ to c and consider W(τ') := W_{τ'}(X_1;θτ') as long as θτ' ≤ X_1. By (6.2), with z_* = z(θτ') and ℓ_* = z_*(sθτ'+τ'), the height at the start point,
 dW/dτ' ≥ z_*^d/d−θz_*^d(ℓ_*−h).
The start point satisfies cosχ = κsℓ_*, so ℓ_* ≤ t_s as in (5.2), and dW/dτ' ≥ 0 by (F4). If θc ≤ X_1, we get W_τ(X_1;θτ) ≤ W_c(X_1;θc) ≤ max{w(ψ_*),𝔈(s)}. If θτ' = X_1 for some τ' ≤ c, we get W_τ(X_1;θτ) ≤ z_1^n[(s/n+ℓ_*)/d−h/n]. This number, and also w(ψ_*), is negative, since n·ℓ_* ≤ nt_s < dh−s by (F5). With (F6), V < 0.

**(b) s = 0.** θ = 0, X_2 ≥ 0, the integrand of (6.1) is ≥ 0 on [0,X_2]. By (6.2) V ≤ W_τ(X_1;0) ≤ W_1(X_1;0) ≤ max{w(0),𝔈(0)} with w(0) = (1/d−h/n) = −(1−ε)/(nd) < 0 and 𝔈(0) = 0. The second inequality is strict if τ < 1.

**(c) −ε < s < 0.** Now θ < 0 and X_2 ≥ θτ ≥ θc. By (6.2) V = W_τ(X_1;X_2) ≤ W_c(X_1;X_2). In the central slice the start angle ψ_2 satisfies ψ_2 ≥ ψ_* and cosψ_2 = z(X_2)(sX_2+c) ≥ ℓ(u_{χ_2}) ≥ h, so ψ_2 ∈ [−a_0,a_0]; the integrand of w is ≥ 0 there, so we may replace ψ_2 by ψ̂ = max(ψ_*,−a_0). If |s| ≤ s_max, then ψ̂ = ψ_* and V ≤ max{w(ψ_*),𝔈(s)}; if s_max < |s| < ε, then ψ̂ = −a_0 and V ≤ max{w(−a_0), value in (F7)}. In both cases w(ψ̂) = cos^n(φ+ψ̂)[(s/n+cosψ̂)/d−h/n] ≤ cos^n(φ+ψ̂)·(s−(1−ε))/(nd) < 0. By (F6), (F7), V < 0. ∎

With (F0)–(F7), which are proved in Sections 7 and 8, this proves Proposition 11 and Theorem 10. ∎

## 7. Verification of (F0)–(F7) for 3 ≤ d < 1000

This is `code_A3/one_sided.py` (python-flint, balls with 200 bits; a comparison is accepted only if it holds for the whole balls).

* h is enclosed by a sign change of the difference of the two sides of (2.1), a decreasing function of h ([A], Lemma C (i)). ∫_0^acos^mt dt = sin a·cos^{m+1}a·₂F₁(1,(m+2)/2;3/2;sin²a).
* (F0)–(F3) are comparisons of numbers. (F4), (F5) are checked on 200 subintervals of [0,s_max]. (F7) is checked on 64 subintervals whenever s_max < ε is not excluded (for d = 3).
* (F6). *𝔈(0) = 𝔈'(0) = 0 exactly.* The first is (2.1). By (3.1) of [A2] with a_1 = φ+ψ_1 and the derivative of the lower limit a_s = φ+ψ_*,

(7.1)  𝔈'(s) = ∫_{a_s}^{a_1}cos^{d−2}a(sin a−T cos a)da + cos^na_1·(1/n+sin a_1−T cos a_1)/d − cos^{d−2}a_s·(cosψ_*−h)·a_s'(s), a_s' = 1/c+ρ/(c(c²+ρ²s²)).

 For s = 0: a_s = 0, a_1 = a_0, a_s' = 1+ρ = κ, and 𝔈'(0) = (1−h^n)/n+h^n(1/n+√(1−h²))/d−κ(1−h) = 0 by (2.2).
 *Second derivative.* With μ(a) = cos^{d−2}a(1−sin a), S_1 = sinψ_1, w = c²+ρ²s², q = cos^{d−2}a_s(cosψ_*−h), q_a = −(d−2)cos^{d−3}a_s·sin a_s·(cosψ_*−h)−cos^{d−2}a_s·sinψ_*, q_s = cos^{d−2}a_s·sinψ_*/c,

(7.2)  𝔈'' = (1/d)·[μ(a_1)(dS_1/c+1)²/(dS_1) − (cos^da_1+d∫_0^{a_1}cos^{d−1})/c³] − [q_a·a_s'²+2q_s·a_s'+q·a_s'' − c^{−3}∫_0^{a_s}cos^{d−1}],
 a_s'' = s/c³+ρ(s/(c³w)−(2ρ²−2)s/(cw²)).

 (The program uses (7.1) and (7.2). They were also compared with difference quotients of (2.3) in 200-bit arithmetic.)
 *Method.* 𝔈'' < 0 is verified on a neighbourhood [−s_1,s_1'] of 0, so 𝔈 < 0 there for s ≠ 0. Outside, for an interval [s,s+D] and U ≥ max(0,sup𝔈'') on it, 𝔈(t) ≤ 𝔈(s)+𝔈'(s)(t−s)+U(t−s)²/2 ≤ max{𝔈(s), 𝔈(s)+𝔈'(s)D+UD²/2}, and the program verifies that both numbers are negative (in the other direction for s < 0); near s = −ε, where 𝔈'' is unbounded, it uses 𝔈(t) ≤ 𝔈(s)+D·sup|𝔈'| in the same way.

Output: "d from 3 to 999 : ALL VERIFIED". Typical values of (ε, ρ, s_max): d = 3: 0.61167, 1.04318, 0.58891; d = 10: 0.40858, 0.51376, 0.49792; d = 100: 0.20224, 0.20518, 0.29649. ∎

## 8. Verification of (F0)–(F7) for d ≥ 1000

**Parameters.** By [A2], Section 6 ("Constants"), ε < 0.105 and q := 1−h = ε/d < 1.05·10^{−4}. Put
 β = r_0² = 1/h²−1, ε_1 = dβ/2, η = 1/(n−1) = 1/(d−2), K = ndr_0³/3.
Then β = q(2−q)/h² < 2.11·10^{−4}, ε ≤ ε_1 = ε(1+h)/(2h²) < 0.1051 and η < 1.003·10^{−3}.

**Rescaling.** For −ε ≤ s < γ let c = √(1−s²), T = s/c, ω = (n−1)Tr_0 and D(ω) = −nd𝔈(s)/(h^dc^{n−1}). Substitute tanψ = r_0x in (2.3), as in [A2], Section 4: cos(φ+ψ) = c·z(1−Tr_0x), z = (1+βx²)^{−1/2}, and Tr_0x = ηωx. With x_1 = tanψ_1/r_0 and x_* = ρT/r_0

(8.1)  D = c·((h−s/d)/h)^d·(1−ηωx_1)^{1+1/η} − ∫_{x_*}^{x_1}(1−ηωx)^{1/η}G(x)dx,  G(x) = ndh^{−d}r_0z^d(z−h).

With A = 1+β = h^{−2} and B = 1+βx² we have z−h = β(1−x²)/(√A√B(√A+√B)) and (z/h)^d = (A/B)^{d/2}, so

(8.2)  G(x) = 3K(1−x²)·(√A√B(√A+√B))^{−1}·exp(ε_1·[log(1+β)−log(1+βx²)]/β),

and (2.1) says ∫_0^1G dx = 1, which determines K. From ndr_0³ = 3K and dr_0² = 2ε_1 we get ν := 1/((n−1)r_0) = (1+η)·2ε_1/(3K). So T = νω, s = νωc, 1/d = β/(2ε_1), s/ε_1 = (1+η)(2/(3K))ωc, and with ς = s/(dh) = (s/ε_1)β√A/2

(8.3)  x_1² = (1/(h−s/d)²−1)/β = 1+(s/ε_1)A^{3/2}(1−ς/2)/(1−ς)².

D(0) = 0 and D'(0) = 0, because 𝔈(0) = 𝔈'(0) = 0. On the other hand x_* is proportional to ω, x_* = C_*ω, and differentiating (8.1) at ω = 0 (where x_1 = 1 and G(1) = 0) we get D'(0) = −ν√A−(1+η)+C_*G(0)+∫_0^1xG(x)dx. So

(8.4)  C_* = (1+η+ν√A−∫_0^1xG(x)dx)/G(0).

Now D is an explicit function of ω and of the three parameters ε_1, β, η; the dimension does not occur any more.

**(F6).** x_1² ≥ 0 means s ≥ −ε, and x_* ≤ 1 means s ≤ s_max. `code_A3/large_d_one_sided.py` divides 0 ≤ ε_1 ≤ 0.1051 into 24 intervals, takes for β and η the full intervals [0,2.11·10^{−4}], [0,1.003·10^{−3}] and verifies
 D''(ω) ≥ 0.079 for |ω| ≤ 0.36,  D(ω) ≥ 0.014 for all other ω with x_1² ≥ 0 and x_* ≤ 1
(28617 cells; intervals of ω of length 0.004 and 0.003). With D(0) = D'(0) = 0 this gives D > 0 for all ω ≠ 0 in the range, which is (F6). The integrals are enclosed by the composite midpoint rule with an enclosure of the second derivative; the factors 2/(√A√B(√A+√B)), exp(ε_1([log(1+β)−log(1+βx²)]/β−(1−x²))) and (1−ηωx)^{1/η}e^{ωx} differ from 1 by at most an explicit small number δ, and the error δ∫|·| is added. D'' is computed by differentiating (8.1) twice under the integral sign.

**The other facts.** The program gives the enclosures 0.919 ≤ K ≤ 1.0005 and 0.413 ≤ C_* ≤ 0.466. Since ρ = x_*r_0/T = C_*(n−1)r_0² we get ρ > r_0² (F2) and 0 < ρ ≤ 0.466·2ε_1 < 0.098; so κ < 1.098, κε² < 1 (F1), ε < h (F0). ρT = r_0 means T = ν/C_*, so T ≤ 1.0011·0.2102/(3·0.919·0.413) < 0.185 and s_max < 0.185 < γ (F3). (F4): κsd(t_s−h) ≤ κsε < 0.022 < 1−κs². (F5): nt_s ≤ d−1 < d−ε−s = dh−s. Finally T = ν/C_* ≥ 2ε_1/(3·1.0005·0.466) > 1.42ε_1 gives s_max > 1.39ε_1 > ε, so (F7) is empty. ∎

## 9. Remarks

* *d = 2.* (F3) fails for d = 2; there the theorem is known.
* *Where the sharpness sits.* Equality in the limit occurs only for s = 0, τ = 1, i.e. for thin bodies around a half-plane bounded by a line through two antipodal contact points orthogonal to v. The number ρ is forced: for contact points of small height s the cone 𝒞_j has to begin at the angle ρs+O(s²) from v, for both signs of s.
* *Checks that are not used in the proof.* (1) `code_A3/test_cells.py` builds the pieces for random contact sets and random bodies in R³ (150 trials) and R⁴ (60 trials) and computes ∫_{K_j}(⟨x,v⟩−γ)dx for each piece: always negative. (2) `one_sided.py` was also run for 1000 ≤ d ≤ 2200: verified. (3) For d = 3000 and 20000 the values and second derivatives of (8.1) were compared with (2.3). (4) (7.1), (7.2) were compared with difference quotients.

## 10. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T10 | |g−o| < c_dR for all convex bodies, every d ≥ 3; c_d optimal | [proved, with a finite computation in ball arithmetic] |
| LG, P11 | selection lemma; one-sided planar inequality | [proved; P11 under (F0)–(F7)] |
| F | (F0)–(F7) for every d ≥ 3 | [proved, ball arithmetic] |
| N | tests of the decomposition and of the formulas | [numerical], not used |

## 11. Literature and novelty

Same sources as [A], Section 13; no result for the pair (centroid, circumcentre) in dimension ≥ 3 was found. *Verdict:* Theorem 10: NEW AS FAR AS WE CAN TELL (d ≥ 3). For d = 2 the theorem is due to Dutkevich and Scott. The decomposition by an indefinite quadratic form was not found in this context.

## 12. Match with the sheet

Sheet N121 asks for "the analogous sharp bounds for other pairs of distinguished points". For the pair (centroid, circumcentre) and the circumradius the question is now answered completely: C_d = c_d in every dimension. This replaces "Open for d ≥ 3: is |g−o| ≤ c_dR for all K?" in [A], Section 15.

## 13. Where an auditor should attack

1. Lemma G, Case 2, when x_0 is on the boundary of 𝒦 (𝔹(x_0,x_0) = 0): the point p_*.
2. (4.2), and p_j ∈ 𝒞_j, −p_j ∉ 𝒞_j.
3. Lemma H: R'∩{ℓ ≤ γ} ⊂ M°, and that χ_2 is a direction of M, so that (C) can be used.
4. Section 6 (a), Step 2: dW/dτ' and the case θτ' = X_1; Step 1: cotχ_h < θτ.
5. (7.1), (7.2) and the use of the Taylor bound in `one_sided.py`.
6. Section 8: (8.1)–(8.4), and the enclosures in `large_d_one_sided.py` (relative factors, D'').

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified for every d ≥ 3 (`AUDIT.md`, Supplement A3). No statement was changed. R1–R4 are the remarks in `audit_hostile_A3.md`, Section 7.

* **R1.** Section 1: the text uses more of [A2] than "two formulas": (2.2), (3.1), (3.2), (4.3), the substitution of Section 4 and the bound ε < 0.105 of Section 6. All are elementary.
* **R2.** Section 5 (i): add the trivial cases ℓ(u_χ) ≤ 0 for χ > π/2, s ≥ 0, τ ≤ 0, and ℓ(1,0) = s < h for χ = 0.
* **R3.** Section 9: "Equality in the limit occurs only for s = 0, τ = 1, i.e. for thin bodies …" is a remark without proof. The computation shows it for the planar problem, not for sequences of bodies.
* **R4.** The range of the computation: the program of the auditor treats all d ≥ 100 in one computation; so only 3 ≤ d ≤ 99 has to be checked dimension by dimension.
