Curated by Paata Ivanisvili

# N121: the centroid, the incentre and the circumcentre of a convex body in R^d

Problem id: N121. Constructor A. Started 21 December 2026, 23:05 PT.

**Status: PROVED** (complete proofs below; not yet audited).
* The pair (centroid, incentre) is settled in every dimension: sharp constants for the directional width, the diameter, the circumradius and the mean width (Theorem 1).
* The pair (incentre, circumcentre) is settled in every dimension relative to the circumradius and the diameter (Theorem 2).
* The pair (centroid, circumcentre) relative to the circumradius: a sharp inequality in every dimension under a condition on the contact points of the circumball, which covers all bodies with a half-turn symmetry and, for every body, the distance from the centroid to the flat spanned by contact points (Theorem 3); an explicit bound for all bodies, of the right order as d → ∞ (Theorem 4). **Not proved:** that the constant c_d of Theorem 3 is the sharp constant for all bodies when d ≥ 3 (conjecture, Section 11).
* Lead 6 of the second sweep (conv({±p} ∪ cap) is extremal in every dimension) is **false** for d ≥ 3 (Proposition 6).

## 1. Claims

> **Notation.** d ≥ 2; K ⊂ R^d a convex body (compact, convex, interior points); g = g(K) centroid; B(i,r) ⊂ K a ball of the largest radius (i is *an* incentre); B(o,R) ⊃ K the smallest ball; h_K(v) = max_K⟨x,v⟩, w_K(v) = h_K(v)+h_K(−v); w̄ mean width; γ_d the mean width of a segment of length 1. For 0 < γ < d/(d+1) let h = (d+1)γ/d; **c_d** is the unique γ in this interval with
> (Def)  ∫_h^1 (t−γ)t^{d−2}√(1−t²) dt = h^d/((d−1)d(d+1)).
>
> **Theorem 1.** For all K, all incentres i and all unit vectors v: (a) |⟨g−i,v⟩| < ((d−1)/d)w_K(v); (b) |g−i| < ((d−1)/d)diam K; (c) |g−i| < (2(d−1)/d)R; (d) |g−i| < ((d−1)/(dγ_d))w̄(K). All constants are optimal for every d ≥ 2.
>
> **Theorem 2.** For all K and all incentres i: |i−o| < R and |i−o| < √((d−1)/(2d))·diam K. Both constants are optimal for every d ≥ 2.
>
> **Theorem 3.** Let p_1,…,p_m ∈ K∩∂B(o,R), λ_j > 0, Σλ_j = 1, v a unit vector, σ ≥ 0, with ⟨p_j−o,v⟩ = −σR for all j and Σλ_j(p_j−o) = −σRv. Then ⟨g−o,v⟩ ≤ c_dR, with strict inequality for d ≥ 3. Consequences: (a) if P ⊂ K∩∂B(o,R) is finite and o ∈ conv P (such P always exist), then dist(g, aff P) ≤ c_dR; (b) if K is invariant under a half-turn about a line, then |g−o| ≤ c_dR. The constant is optimal in (a) and (b) for every d ≥ 2.
>
> **Theorem 4.** For all K: |g−o| < √((d−1)/(d+1))·R. So the optimal constant C_d for all bodies satisfies c_d ≤ C_d ≤ √((d−1)/(d+1)), and C_d = 1−(1+o(1))/d.
>
> **Proposition 5.** For d ≥ 3 the trivial bound |⟨s(K)−i,v⟩| < w_K(v) for the Steiner point s(K) has the optimal constant 1.
>
> **Proposition 6.** For d = 3 the bodies L_h = conv({±p} ∪ {x ∈ B(0,1): ⟨x,u⟩ ≥ h}), p ⊥ u unit vectors, 0 < h < 1, have |g(L_h)| < 0.58 for all h, while c_3 > 0.59.

Values: c_2 = 0.427873, c_3 = 0.597083, c_4 = 0.689642, c_5 = 0.748124, c_10 = 0.871947, c_50 = 0.975495.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1–T4, P5, P6 | as above | [proved] |
| S | two sign checks c_2 > 0.37, c_3 > 0.59 | [proved, interval arithmetic; the first also by hand in Lemma C] |
| N | table of c_d, random tests of T1–T4 | [numerical], not used |
| C | C_d = c_d for all d ≥ 3 | conjecture; [numerical] support for d = 3 |

## 3. Two inequalities from the divergence theorem

**Lemma A.** Let K ⊂ R^d be a convex body and M a symmetric d×d matrix with trace 1 such that Mx ∈ K for all x ∈ K. Then for every unit vector v
 d⟨g,v⟩ ≤ (d−1)h_K(v) + ⟨Mg,v⟩.

*Proof.* Let φ(x) = h_K(v)−⟨x,v⟩, so φ ≥ 0 on K, and Y(x) = φ(x)(x−Mx). At almost every boundary point x (surface measure) there is a unique outer unit normal ν(x), and ⟨x,ν(x)⟩ = h_K(ν(x)) ≥ ⟨Mx,ν(x)⟩ because Mx ∈ K. So ⟨Y,ν⟩ ≥ 0 on ∂K and ∫_K div Y dx ≥ 0. Since div(x−Mx) = d−1,
 div Y = (d−1)φ(x) − ⟨v, x−Mx⟩ = (d−1)h_K(v) − d⟨x,v⟩ + ⟨Mx,v⟩.
Integrate over K and divide by |K|. ∎

**Lemma B.** If p ∈ K, then (d+1)⟨g,v⟩ ≤ d·h_K(v) + ⟨p,v⟩ for every unit vector v. The inequality is strict if K∩{⟨x,v⟩ = h_K(v)} is a single point.

*Proof.* The same argument with Y = φ(x)(x−p): the flux is ≥ 0 because p ∈ K, and div Y = dφ−⟨v,x−p⟩ = d·h_K(v)−(d+1)⟨x,v⟩+⟨p,v⟩. If equality holds, then φ⟨x−p,ν⟩ = 0 almost everywhere on ∂K; if φ > 0 on ∂K except for one point, then ⟨x−p,ν⟩ = 0 almost everywhere, which contradicts ∫_{∂K}⟨x−p,ν⟩ = d|K| > 0. ∎

## 4. Proof of Theorem 1

Let i = 0.

**Contact points.** *There are unit vectors n_1,…,n_m and μ_k > 0 with Σμ_k = 1, Σμ_kn_k = 0 and K ⊂ {⟨x,n_k⟩ ≤ r} for all k.* (Standard; proof for completeness.) Since B(0,r) ⊂ K, h_K ≥ r on the unit sphere. Let N = {n: h_K(n) = r}, a compact set. If 0 ∈ conv N, choose a representation of 0; h_K(n_k) = r gives the inclusion. If 0 ∉ conv N (including N = ∅), there are a unit vector u and δ > 0 with ⟨n,u⟩ ≤ −δ on N. On a neighbourhood of N we have ⟨n,u⟩ ≤ −δ/2, and outside of it h_K ≥ r+η with some η > 0. For 0 < ε < η/2 the body K−εu has the support function h_K(n)−ε⟨u,n⟩ ≥ r+min(εδ/2, η/2), so it contains a ball around 0 with radius > r, a contradiction.

**The matrix.** M := Σμ_k n_k⊗n_k is symmetric, positive semidefinite and has trace 1. For x ∈ K the numbers μ_k(1−⟨x,n_k⟩/r) are ≥ 0 and their sum is 1 (as Σμ_kn_k = 0), and

(4.1)  Σ_k μ_k(1−⟨x,n_k⟩/r)·(−r n_k) = Mx.

So Mx ∈ conv{−rn_k} ⊂ B(0,r) ⊂ K. By Lemma A, d⟨g,v⟩ ≤ (d−1)h_K(v)+⟨Mg,v⟩. As g is an interior point of K, all coefficients in (4.1) for x = g are positive, and the points −rn_k are not all equal because Σμ_kn_k = 0. So |Mg| < r (the ball is strictly convex), and

(4.2)  d⟨g,v⟩ < (d−1)h_K(v)+r ≤ (d−1)(h_K(v)+r) ≤ (d−1)w_K(v),

because d−1 ≥ 1 and h_K(−v) ≥ r. The same for −v proves (a).
(b): if g ≠ 0 take v = g/|g| and use w_K(v) ≤ diam K. (c): diam K ≤ 2R. (d): if x, y ∈ K and |x−y| = diam K, then w̄(K) ≥ w̄([x,y]) = γ_d·diam K.

**Optimality.** Write x = (x_1, y, z) ∈ R×R×R^{d−2} (no z if d = 2). For 0 < ε < 1/2 let
 K_ε = conv( B(0,ε²) ∪ F_ε ),  F_ε = {(1,y,z): |y| ≤ (1−ε)ε², |z| ≤ ε}.
K_ε ⊂ {|y| ≤ ε²}, so r(K_ε) = ε² and 0 is an incentre. The linear map T_ε(x_1,y,z) = (x_1, y/ε², z/ε) does not change first coordinates, and T_εK_ε is the convex hull of an ellipsoid that converges to the segment {0}×[−1,1]×{0} and of {1}×[−(1−ε),1−ε]×{|z| ≤ 1}. So T_εK_ε converges in the Hausdorff metric to
 K_0 = {(t,y,z): 0 ≤ t ≤ 1, |y| ≤ 1, |z| ≤ t},
which has interior points, and the first coordinate of g(K_ε) converges to that of g(K_0), which is ∫_0^1 t·t^{d−2}dt / ∫_0^1 t^{d−2}dt = (d−1)/d. On the other hand K_ε itself converges to the segment [0,e_1], so w_{K_ε}(e_1) → 1, diam K_ε → 1, R(K_ε) → 1/2, w̄(K_ε) → γ_d. Hence none of the four constants can be replaced by a smaller one. ∎

*Remark.* The proof gives more: (dg−Mg)/(d−1) ∈ K when i = 0, since ⟨dg−Mg,v⟩ ≤ (d−1)h_K(v) for all v.

## 5. Proof of Theorem 2

Let o = 0, R = 1. By the optimality condition for the smallest ball, 0 ∈ conv(K∩∂B(0,1)). As B(i,r) ⊂ K ⊂ B(0,1), |i| ≤ 1−r < 1. This is the first inequality.

**An identity.** Let q_1,…,q_k be points on a sphere of radius ρ around z, z = Σλ_jq_j with λ_j > 0, Σλ_j = 1. Then for each l: Σ_jλ_j|q_j−q_l|² = 2ρ²−2⟨Σλ_j(q_j−z), q_l−z⟩ = 2ρ². With D = max|q_j−q_l| the left side is at most (1−λ_l)D². Choosing l with λ_l ≥ 1/k we get, for k ≥ 2 (k = 1 is impossible if ρ > 0),

(5.1)  D² ≥ 2ρ²·k/(k−1).

**The second inequality.** By Carathéodory's theorem, 0 = Σ_{j=1}^kλ_jp_j with affinely independent p_j ∈ K∩∂B(0,1), λ_j > 0, k ≤ d+1. Let D = diam K.
*Case k ≤ d.* By (5.1), D² ≥ 2k/(k−1) ≥ 2d/(d−1), and |i| < 1 ≤ √((d−1)/(2d))·D.
*Case k = d+1.* S = conv{p_j} is a simplex with 0 in its interior. Let a ∈ (0,1) be the largest number with B(0,a) ⊂ S. The ball B(0,a) touches some facet F of S in a point z, |z| = a (a < 1 since S is a polytope in B(0,1)). z is the orthogonal projection of 0 to aff F, so all vertices of F have the distance √(1−a²) from z. As z ∈ F, (5.1) for the vertices with positive weights (at most d of them) gives D² ≥ 2(1−a²)·d/(d−1). Since B(0,a) ⊂ S ⊂ K, we have r ≥ a and |i| ≤ 1−r ≤ 1−a. Therefore |i|² ≤ (1−a)² < 1−a² ≤ ((d−1)/(2d))D².

**Optimality.** Let q_1,…,q_d be the vertices of a regular simplex of dimension d−1 inscribed in the unit sphere of R^{d−1} = {x_d = 0}; its edges have length √(2d/(d−1)) by (5.1) (equality for the regular simplex). Let K_ε = conv({q_1,…,q_d} ∪ B((1−ε)q_1, ε²)), 0 < ε < 1/2. K_ε ⊂ B(0,1), and 0 ∈ conv{q_j}, so o = 0 and R = 1. K_ε ⊂ {|x_d| ≤ ε²}, so (1−ε)q_1 is an incentre. Its distance from o is 1−ε. Moreover conv{q_j} ⊂ K_ε ⊂ conv{q_j}+B(0,ε²), so diam K_ε → √(2d/(d−1)). Both constants are optimal. ∎

## 6. The constant c_d

**Lemma C.** (i) Ξ_d(γ) := ∫_h^1(t−γ)t^{d−2}√(1−t²)dt − h^d/((d−1)d(d+1)), h = (d+1)γ/d, has exactly one zero c_d in (0, d/(d+1)). (ii) c_d > (d−9/10)/(d+1); equivalently d(1−h) < 9/10 for h = (d+1)c_d/d. (iii) For every ε > 0, c_d > (d−ε)/(d+1) for all sufficiently large d.

*Proof.* (i) With h' = (d+1)/d and h−γ = γ/d,
 Ξ_d'(γ) = −h'(γ/d)h^{d−2}√(1−h²) − ∫_h^1t^{d−2}√(1−t²)dt − h'h^{d−1}/((d−1)(d+1)) < 0.
Ξ_d is continuous on [0,d/(d+1)], Ξ_d(0) = ∫_0^1t^{d−1}√(1−t²)dt > 0, and Ξ_d(d/(d+1)) = −1/((d−1)d(d+1)) < 0.
(ii), (iii) Let 0 < ε < 1, γ_0 = (d−ε)/(d+1), h_0 = 1−ε/d. For t ∈ [h_0,1]: t−γ_0 ≥ h_0−γ_0 = h_0/(d+1), t^{d−2} ≥ h_0^{d−2}, √(1−t²) ≥ √(1+h_0)·√(1−t). So the integral in Ξ_d(γ_0) is at least (h_0^{d−1}/(d+1))·√(1+h_0)·(2/3)(ε/d)^{3/2}, and Ξ_d(γ_0) > 0 follows from
(6.1)  (2/3)ε^{3/2}·√(1+h_0)·(d−1)/√d > h_0.
Then c_d > γ_0. For fixed ε the left side tends to ∞, which proves (iii). For ε = 9/10: if d ≥ 4, then h_0 ≥ 0.775, (d−1)/√d ≥ 3/2, and the left side is ≥ (2/3)(0.8538)(1.3322)(1.5) > 1.13 > h_0; if d = 3, h_0 = 0.7 and the left side is > 0.85. For d = 2 use the closed form Ξ_2(γ) = (1−h²)^{3/2}/3 − (γ/2)(arccos h − h√(1−h²)) − h²/6 at γ_0 = 11/30, h_0 = 11/20: it is > 0.1941−0.0971−0.0505 > 0. ∎

(For d = 2, multiplying (Def) by 6 gives 2√(1−h²) = h²+2h·arccos h, γ = 2h/3: the equation of the known planar theorem of Dutkevich and Scott.)

**Lemma D (the model figure).** Let h = (d+1)c_d/d and M_h = conv( [−1,1]×{0} ∪ {(x,y): x²+y² ≤ 1, y ≥ h} ) ⊂ R². Then ∫_{M_h}y^{d−1}dxdy = c_d∫_{M_h}y^{d−2}dxdy.

*Proof.* Let γ = c_d. The horizontal chord of M_h at height y has the length 2√(1−y²) for y ≥ h and 2(1−by) for 0 ≤ y ≤ h, b = (1−√(1−h²))/h. Now ∫_0^h(y−γ)y^{d−1}dy = h^d(h/(d+1)−γ/d) = 0 and ∫_0^h(y−γ)y^{d−2}dy = h^{d−1}(h/d−γ/(d−1)) = −h^d/((d−1)d(d+1)), because γ = dh/(d+1). So ∫_{M_h}(y−γ)y^{d−2} = 2Ξ_d(γ) = 0. ∎

## 7. Proof of Theorem 3

Let o = 0, R = 1, γ = c_d, h = (d+1)γ/d, n = d−1.

**Step 0: large σ.** Let σ ≥ d(1−h). By Lemma B with p = p_1 and h_K(v) ≤ 1: (d+1)⟨g,v⟩ ≤ d·h_K(v)−σ ≤ d−σ ≤ dh = (d+1)c_d. If h_K(v) < 1, the second inequality is strict; if h_K(v) = 1, then K∩{⟨x,v⟩ = 1} = {v} and the first one is strict. So ⟨g,v⟩ < c_d. **From now on σ < d(1−h); by Lemma C (ii), σ < 9/10.**

**Step 1: a family of sections.** Put R' = √(1−σ²) > 0, a_j = p_j+σv. Then a_j ⊥ v, |a_j| = R', Σλ_ja_j = 0. Let C = conv{a_j} ⊂ v^⊥; so 0 ∈ C and C−σv ⊂ K. For λ > 0 let
 Ω_λ = {θ ∈ v^⊥: −σv+(θ+v)/λ ∈ K},  V(λ) = |Ω_λ|_n.
Ω_λ is compact and convex. (7.1) *If θ ∈ Ω_λ, a ∈ C and λ' > λ, then θ+(λ'−λ)a ∈ Ω_{λ'}*, because
 −σv+(θ+(λ'−λ)a+v)/λ' = (λ/λ')·[−σv+(θ+v)/λ] + (1−λ/λ')·[a−σv] ∈ K.
With a = 0: Ω_λ ⊂ Ω_{λ'}. (7.2) *K ⊂ B(0,1) gives |θ|² ≤ λ²−(1−σλ)² =: s(λ)² for θ ∈ Ω_λ.* Here s(λ)² = (1−σ²)λ²+2σλ−1 is increasing in λ > 0 and vanishes at λ_0 := 1/(1+σ); so Ω_λ = ∅ for λ < λ_0, and s is increasing on [λ_0,∞).

**Step 2: the key inequality.** *If λ_0 < μ ≤ λ < λ', then*
(7.3)  V(λ') ≥ V(λ) + (λ'−λ)·R'·V(μ)/s(μ).

*Proof.* Let δ = λ'−λ, s = s(μ), and M = R'^{−2}Σλ_ja_j⊗a_j, a positive semidefinite symmetric operator on v^⊥ with trace 1. For ξ ∈ v^⊥ with |ξ| ≤ 1 the numbers λ_j(1+⟨a_j,ξ⟩/R') are ≥ 0 with sum 1, and Σ_jλ_j(1+⟨a_j,ξ⟩/R')a_j = R'Mξ. So R'Mξ ∈ C. Let ξ(θ) = θ/max(s,|θ|). This is the gradient of the convex function that equals |θ|²/(2s) for |θ| ≤ s and |θ|−s/2 for |θ| ≥ s. So ξ is Lipschitz and monotone, |ξ| ≤ 1, and Dξ is symmetric and positive semidefinite almost everywhere. Let Φ(θ) = θ+δR'Mξ(θ). By (7.1), Φ(Ω_λ) ⊂ Ω_{λ'}.
Φ is injective: if Φ(θ) = Φ(θ'), then θ−θ' = −δR'M(ξ(θ)−ξ(θ')), so 0 ≤ ⟨ξ(θ)−ξ(θ'),θ−θ'⟩ = −δR'|M^{1/2}(ξ(θ)−ξ(θ'))|², hence M(ξ(θ)−ξ(θ')) = 0 and θ = θ'.
Jacobian: M·Dξ has the same characteristic polynomial as the positive semidefinite matrix (Dξ)^{1/2}M(Dξ)^{1/2}, so det DΦ = det(I+δR'M Dξ) ≥ 1+δR'·tr(M Dξ) ≥ 1, and for |θ| < s, where Dξ = I/s, this is ≥ 1+δR'/s. By the area formula
 V(λ') ≥ ∫_{Ω_λ}det DΦ ≥ V(λ)+(δR'/s)·|Ω_λ∩{|θ| < s}| ≥ V(λ)+(δR'/s)V(μ),
since Ω_μ ⊂ Ω_λ and Ω_μ ⊂ {|θ| ≤ s(μ)}. ∎

**Step 3: the first moment.** Let γ' = γ+σ, Λ = d/((d+1)γ') and w(λ) = λ^{−(d+2)}(1−γ'λ). On the part of K with ⟨x,v⟩ ≤ −σ the function ⟨x,v⟩−γ is negative. On the rest write x = −σv+τ(θ+v), τ > 0, θ ∈ v^⊥; dx = τ^{n}dτdθ and ⟨x,v⟩−γ = τ−γ'. With τ = 1/λ,

(7.4)  J := ∫_K(⟨x,v⟩−γ)dx ≤ ∫_0^∞(τ−γ')τ^{n}V(1/τ)dτ = ∫_{λ_0}^∞w(λ)V(λ)dλ.

(The integral converges absolutely: V(λ) ≤ κ_n s(λ)^n ≤ κ_nλ^n, where κ_n is the volume of the unit ball of R^n, so |w|V = O(λ^{−2}).) We must show J ≤ 0. Elementary integration and γ'Λ = d/(d+1) give

(7.5)  ∫_Λ^∞w dλ = Λ^{−(d+1)}(1/(d+1)−γ'Λ/d) = 0,
  ∫_Λ^∞w(λ)(λ−Λ)dλ = ∫_Λ^∞λ^{−(d+1)}(1−γ'λ)dλ = Λ^{−d}(1/d−γ'Λ/(d−1)) = −Λ^{−d}/((d−1)d(d+1)).

Moreover 1/Λ = h+σ+σ/d < 1+σ = 1/λ_0 because σ < d(1−h). So λ_0 < Λ < 1/γ'. Let N = sup{V(μ)/s(μ): λ_0 < μ ≤ Λ}; N < ∞ because V(μ) ≤ κ_ns(μ)^n and n ≥ 1.
* On (λ_0,Λ]: w > 0 and V ≤ N·s, so wV ≤ N·w·s.
* On [Λ,∞): U(λ) := V(λ)−N·R'(λ−Λ) is nondecreasing, by (7.3) and the definition of N. As w > 0 on [Λ,1/γ') and w < 0 on (1/γ',∞), w(λ)(U(λ)−U(1/γ')) ≤ 0, and by (7.5) ∫_Λ^∞wU ≤ U(1/γ')∫_Λ^∞w = 0.

Together with the second part of (7.5):
 J ≤ N·{ ∫_{λ_0}^Λw(λ)s(λ)dλ − R'Λ^{−d}/((d−1)d(d+1)) }.
Substitute λ = 1/(t+σ), t ∈ [h+σ/d, 1]; then s(λ) = √(1−t²)/(t+σ) and
 J ≤ N·{ ∫_{h+σ/d}^1(t−γ)(t+σ)^{d−2}√(1−t²)dt − √(1−σ²)(h+σ+σ/d)^d/((d−1)d(d+1)) }.
For t ≥ h, t+σ ≤ t(1+σ/h); the integrand is ≥ 0 on [h,1] since h > γ; and h+σ+σ/d ≥ h(1+σ/h). With (Def) the bracket is at most
 (1+σ/h)^{d−2}·h^d/((d−1)d(d+1))·{1−√(1−σ²)(1+σ/h)²}.
Since h ≤ 1, (1−σ²)(1+σ/h)⁴ ≥ (1−σ)(1+σ)⁵. The function log(1−σ)+5log(1+σ) has the derivative (4−6σ)/(1−σ²); it increases on [0,2/3] and decreases on [2/3,1), vanishes at 0 and is positive at 9/10 (0.1·1.9⁵ > 2.4). So (1−σ)(1+σ)⁵ ≥ 1 on [0,9/10], the bracket is ≤ 0, and J ≤ 0. This is ⟨g,v⟩ ≤ γ = c_d.

**Step 4: strictness for d ≥ 3.** Let J = 0. Then all inequalities above are equalities. In particular V = N·s almost everywhere on (λ_0,Λ). As V ≤ κ_ns^n with n ≥ 2 and s(λ) → 0 for λ → λ_0, we get N = 0, so V = 0 on (λ_0,Λ), U = V on [Λ,∞), and ∫_Λ^∞wV = 0 forces V to be constant, V = V_∞, on (Λ,∞). If V_∞ = 0, then K ⊂ {⟨x,v⟩ ≤ −σ} up to a null set and ⟨g,v⟩ ≤ −σ < c_d, a contradiction to J = 0. If V_∞ > 0, take λ' > λ > Λ and a ∈ C, a ≠ 0. By (7.1), Ω_{λ'} ⊃ Ω_λ ∪ (Ω_λ+(λ'−λ)a), and this set has larger volume than Ω_λ (a convex body and a proper translate of it are different, so their union has larger volume). So V is not constant, a contradiction. ∎

**Consequence (a).** Let P be as in (a) and L = aff P; o ∈ L. (P exists: o ∈ conv(K∩∂B(o,R)), and Carathéodory.) If g ∉ L, let v be the unit vector in the direction of the component of g−o orthogonal to L. Then ⟨p−o,v⟩ = 0 for p ∈ P, and o is a convex combination of points of P. Theorem 3 with σ = 0 gives dist(g,L) = ⟨g−o,v⟩ ≤ c_dR.

**Consequence (b).** Let T be the half-turn about the line ℓ and TK = K. By uniqueness T(o) = o and T(g) = g, so o, g ∈ ℓ. If g ≠ o let v = (g−o)/|g−o|, a direction of ℓ. Since o ∈ conv(K∩∂B(o,R)), some p ∈ K∩∂B(o,R) has ⟨p−o,v⟩ =: −σR ≤ 0. Then Tp ∈ K∩∂B(o,R) too, ⟨Tp−o,v⟩ = −σR, and ½(p−o)+½(Tp−o) = −σRv. Theorem 3 with p_1 = p, p_2 = Tp (or m = 1 if p = Tp) gives |g−o| = ⟨g−o,v⟩ ≤ c_dR.

**Optimality.** Let h = (d+1)c_d/d and let m: [−1,1] → [0,1] be the concave function with M_h = {(x,y): 0 ≤ y ≤ m(x)}. Let e be a unit vector in R^{d−1}, 0 < ε < π/2, Γ_ε = {z ∈ R^{d−1}: ⟨z,e⟩ ≥ |z|cos ε} (for d = 2 let Γ_ε be the half-line), and
 K_ε = {(x,z) ∈ R×R^{d−1}: z ∈ Γ_ε, |z| ≤ m(x)}.
K_ε is convex (|z| is convex, m is concave, Γ_ε is a convex cone), compact and has interior points. (x,|z|) ∈ M_h, so K_ε ⊂ B(0,1); and (±1,0) ∈ K_ε. So o = 0, R = 1, and P = {(±1,0)} is as in (a). K_ε is invariant under the half-turn about the line {0}×Re, so g is on this line. In polar coordinates z = yω, using Lemma D,
 ⟨g,(0,e)⟩ ≥ cos ε·∫_{M_h}y·y^{d−2}dxdy/∫_{M_h}y^{d−2}dxdy = c_d·cos ε.
This is the distance of g from o and from aff P. Let ε → 0. (For d = 2 one gets equality.) ∎

## 8. Proof of Theorem 4

Let o = 0, R = 1, g ≠ 0, γ := |g|, v = g/γ. Let 0 = Σλ_jp_j, λ_j > 0, Σλ_j = 1, p_j ∈ K∩∂B(0,1), s_j = ⟨p_j,v⟩ and σ = −min s_j. As Σλ_js_j = 0, σ ≥ 0.
*First inequality.* Lemma B with the point p_j for which s_j = −σ, and h_K(v) ≤ 1: (d+1)γ < d−σ; it is strict as in Step 0 of Section 7.
*Second inequality.* M := Σλ_jp_j⊗p_j has trace 1, and for x ∈ B(0,1) we have Mx = Σλ_j(1+⟨p_j,x⟩)p_j ∈ conv{p_j} ⊂ K. Lemma A gives dγ ≤ (d−1)+⟨Mg,v⟩ = (d−1)+γΣλ_js_j². From (s_j+σ)(1−s_j) ≥ 0 and Σλ_js_j = 0 we get Σλ_js_j² ≤ σ. So γ(d−σ) ≤ d−1.
Together (d+1)γ² < (d−σ)γ ≤ d−1.
The lower bound C_d ≥ c_d is the optimality part of Theorem 3. For every ε > 0 and large d, Lemma C (iii) gives C_d ≥ c_d > 1−(1+ε)/(d+1), and √((d−1)/(d+1)) = √(1−2/(d+1)) ≤ 1−1/(d+1). So (d+1)(1−C_d) → 1. ∎

## 9. Proof of Proposition 5

s(K) = ∫∇h_Kdσ is an average of points of K, so s(K) ∈ K. Since B(i,r) ⊂ K, the point i has at least the distance r from both supporting hyperplanes orthogonal to v; so |⟨s(K)−i,v⟩| ≤ w_K(v)−r < w_K(v). For the optimality write x = (x_1,y,z) ∈ R×R×R^{d−2}, d ≥ 3, and for 0 < r < 1, L > 0 let K = conv(B(0,r) ∪ {(1,y,z): |y| ≤ r/2, |z| ≤ L}). K ⊂ {|y| ≤ r}, so 0 is an incentre. For a direction n = (n_1,n_2,n') with n' ≠ 0, h_K(n) = max(r|n|, n_1+(r/2)|n_2|+L|n'|); for L > L(n) the maximum is the second expression (and strictly larger), so the first coordinate of ∇h_K(n) is 1. It is always in [−r,1]. By dominated convergence the first coordinate of s(K) tends to 1 as L → ∞, while w_K(e_1) = 1+r. Now let r → 0. ∎

## 10. Proof of Proposition 6

L_h ⊂ B(0,1) contains ±p, so o = 0 and R = 1. Let ρ = √(1−h²) and let D_h be the disc B(0,1)∩{⟨x,u⟩ = h}, of radius ρ.

*Sections.* For h ≤ t ≤ 1 the section of L_h at height t (= ⟨x,u⟩) is the disc B(0,1)∩{⟨x,u⟩ = t}, because the cap is contained in L_h and L_h ⊂ B(0,1). Let x ∈ L_h have the height t = sh with 0 ≤ s < 1. Then x lies on a segment [q,c] with q ∈ [−p,p] and c in the cap. This segment meets the plane {⟨x,u⟩ = h} in a point c' ∈ L_h∩{⟨x,u⟩ = h} = D_h, and x = (1−s)q+sc' since q has height 0. Conversely all such points are in L_h. So the section at height sh is, up to a translation, the Minkowski sum (1−s)[−p,p]+sρB², with the area πs²ρ²+4s(1−s)ρ.

*Moments.* The volume m and the first moment n with respect to the height are
 m = πρ²h/3+(2/3)ρh+π(2/3−h+h³/3) = (2π/3)(1−h)+(2/3)ρh,  n = πρ²h²/4+ρh²/3+πρ⁴/4 = πρ²/4+ρh²/3.
With x = √((1−h)/(1+h)) ∈ (0,1), h = (1−x²)/(1+x²), ρ = 2x/(1+x²), this gives
 n/m = [3πx(1+x²)+2(1−x²)²] / [4(1+x²)(πx(1+x²)+1−x²)].
0.58·(denominator)−(numerator) equals
 f(x) = 0.32−0.68πx+4x²+1.64πx³−4.32x⁴+2.32πx⁵ = (0.32−0.68πx+4x²)+x³(1.64π−4.32x+2.32πx²).
Both quadratic polynomials are positive: (0.68π)² < 4.57 < 5.12 = 4·4·0.32 and 4.32² < 19 < 4·1.64π·2.32π. So n/m < 0.58 for all h ∈ (0,1). L_h is symmetric with respect to the axis Ru (half-turn), so g(L_h) is on this axis and |g(L_h)| = n/m. (Numerically sup_h n/m = 0.566916, at h = 0.9113.) Finally c_3 > 0.59, because Ξ_3(0.59) > 0.002 (closed form, evaluated in interval arithmetic by `code_A/check_centres.py`) and Ξ_3 is decreasing. ∎

## 11. The remaining question for the pair (centroid, circumcentre)

**Conjecture.** C_d = c_d for every d ≥ 2, i.e. |g(K)−o(K)| ≤ c_dR(K) for all K. For d = 2 this is the theorem of Dutkevich (1976) and Scott (1989). By Theorem 3, the conjecture holds whenever g−o is orthogonal to some set of contact points with o in its convex hull, or K has a half-turn symmetry. What is missing is the case in which every such set is *tilted* against the direction v = g−o; Theorem 3 (a) then controls only the component of g−o orthogonal to the contact flat.
Evidence: (1) two antipodal contact points ±p with ⟨p,v⟩ = sin φ: the problem reduces to one dimension (fibres are half-planes bounded by Rp), and the exact maximal value of ∫(⟨x,v⟩−c_d) was evaluated for 2 ≤ d ≤ 400 and several φ; it is negative for φ ≠ 0, of order −φ². (2) d = 3: numerical maximisation of |g−o|/R over polytopes with 2, 3 or 4 prescribed contact points gave at most 0.5920 < c_3 = 0.5971, always with two contact points that are nearly antipodal and nearly orthogonal to g−o. [numerical]

## 12. Match with the sheet

Sheet N121, question: "Determine C_d(s) for the natural size functionals s …, and the analogous sharp bounds for other pairs of distinguished points (centroid, boundary centroid, circumcentre, incentre, …)"; "Still open: … other pairs of centres (incentre, circumcentre in higher dimensions, …)".
* (centroid, incentre): **answered completely in all dimensions** for directional width, diameter, circumradius and mean width. The constant (d−1)/d for the directional width is the same number as for the pair (Steiner point, centroid) on the sheet, with a different proof.
* (incentre, circumcentre): answered in all dimensions for circumradius and diameter.
* (Steiner point, incentre): directional width, d ≥ 3: only the trivial bound holds.
* (centroid, circumcentre): sharp constant c_d for bodies with a half-turn symmetry and for the distance to a contact flat; C_d ∈ [c_d, √((d−1)/(d+1))] for all bodies, for d = 3: [0.59708, 0.70711]. The first examples that show that thin bodies are better than conv({±p} ∪ cap) for d ≥ 3.
* Still open: C_d = c_d for d ≥ 3; the pair (centroid, circumcentre) relative to the diameter for d ≥ 3; pairs with the boundary centroid and the incentre or circumcentre (for the extremal bodies of Theorem 1 the boundary centroid has the same limit position, so (d−1)/d is a lower bound for the pair (boundary centroid, incentre)); the items on the mean width and the boundary centroid listed on the sheet.

## 13. Literature and novelty

Checked (Dutkevich, Scott and Baronti–Casini–Papini through the project's second literature sweep, the others directly): Eggleston, Compositio Math. 21 (1969), 125–136 (planar, diameter); Dutkevich, Math. Notes 19 (1976), 97–99, DOI 10.1007/BF01098739, and Scott, Quart. J. Math. 40 (1989), 111–117, DOI 10.1093/qmath/40.1.111 (planar, circumradius; the constant is OEIS A379565, whose defining equation agrees with (Def) for d = 2); Baronti–Casini–Papini, Geom. Dedicata 68 (1997), 157–168 (normed spaces: |g−o| ≤ R only); Nazarov–Ryabogin–Yaskin 2025 and Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635 (centroid and boundary centroid). Searches (22 December 2026): web and arXiv for incentre/incenter, Chebyshev centre, circumcentre, inscribed ball with centroid or centre of mass and convex body: no result on the pairs of Theorems 1 and 2 and no result for d ≥ 3 on the pair of Theorem 3.
*Verdict:* Theorems 1–4 and Propositions 5, 6: NEW AS FAR AS WE CAN TELL. For d = 2, Theorem 3 (a), (b) follow from Dutkevich and Scott. Jung's theorem enters Theorem 2 through (5.1), a standard argument. The trick of Lemma A (a trace-one matrix built from contact points that maps the body into the ball) is in the spirit of John's theorem; we did not find it in this context.

## 14. Where an auditor should attack

1. Lemma A: the sign of the flux and Mx ∈ K; in Section 4 the identity (4.1); in Section 8 the inclusion Mx ∈ conv{p_j}.
2. Section 7, Step 2: Φ(Ω_λ) ⊂ Ω_{λ'}, injectivity when M is singular, det(I+δR'MDξ) ≥ 1+δR' tr(MDξ).
3. Section 7, Step 3: that U is nondecreasing on [Λ,∞) for the supremum N over μ ≤ Λ, the two integrals (7.5), and the comparison of the case σ > 0 with (Def).
4. Section 5: the touching point z lies in the facet F, and |i| ≤ 1−a.
5. The optimality examples: incentres of the thin bodies (the slab argument), convergence of the centroids after rescaling.

## 15. Proposed sheet text (LaTeX)

```latex
\textbf{Centroid and incentre (every dimension).} Let $g$ be the centroid and $i$ an incentre (centre of a largest inscribed ball) of a
convex body $K\subset\R^d$, $d\ge2$. Then for every unit vector $u$
\[
|\langle g-i,u\rangle|<\tfrac{d-1}d\,w_K(u),\qquad |g-i|<\tfrac{d-1}d\,\mathrm{diam}\,K\le\tfrac{2(d-1)}d\,R(K),\qquad
|g-i|<\tfrac{d-1}{d\gamma_d}\,\overline w(K),
\]
and all constants are sharp. \emph{Proof.} Let $i=0$ and let $n_k$ be the contact normals of the inscribed ball $rB$, $\sum\mu_kn_k=0$,
$\sum\mu_k=1$. The matrix $M=\sum\mu_kn_k\otimes n_k$ has trace $1$ and maps $K$ into $rB$, since
$Mx=\sum\mu_k(1-\langle x,n_k\rangle/r)(-rn_k)$. The field $(h_K(u)-\langle x,u\rangle)(x-Mx)$ points outwards on $\partial K$; its divergence
gives $d\langle g,u\rangle\le(d-1)h_K(u)+\langle Mg,u\rangle<(d-1)h_K(u)+r\le(d-1)w_K(u)$. Sharpness: thin bodies.

\textbf{Incentre and circumcentre.} $|i-o|<R$ and $|i-o|<\sqrt{(d-1)/(2d)}\,\mathrm{diam}\,K$, both sharp in every dimension.

\textbf{Centroid and circumcentre.} Let $c_d$ be the root $\gamma$ of
$\int_h^1(t-\gamma)t^{d-2}\sqrt{1-t^2}\,dt=\frac{h^d}{(d-1)d(d+1)}$, $h=\frac{d+1}d\gamma$ ($c_2=0.4278\ldots$, $c_3=0.5970\ldots$). The distance
from the centroid to the flat spanned by contact points of the circumscribed ball whose convex hull contains the circumcentre is at
most $c_dR$, and $|g-o|\le c_dR$ if $K$ has a half-turn symmetry; the constant is sharp in every dimension (thin bodies for $d\ge3$, not the
hull of a cap and two antipodal points). For all bodies $|g-o|<\sqrt{(d-1)/(d+1)}\,R$. \emph{Open for $d\ge3$:} is $|g-o|\le c_dR$ for all $K$?
```

## Errata after the audit (22 December 2026, 02:45 PT; added when the result was recorded)

The text above is unchanged. F1–F7 are the numbers of `audit_hostile_A.md`, Section 4.

* **F1.** Proposition 6 proves the failure of Lead 6 for **d = 3 only**. In the header ("is **false** for d ≥ 3"), in Section 12 ("thin bodies are better than conv({±p} ∪ cap) for d ≥ 3") and in the sheet text of Section 15 ("not the hull of a cap and two antipodal points") read "d = 3". The report of the auditor has an argument for every d ≥ 3 (Section 5 there); nobody has confirmed it independently, so it is not claimed here and not on the sheet.
* **F2.** The *half-turn* about a line ℓ in R^d is the isometry that fixes ℓ pointwise and is −1 on ℓ^⊥ (for d = 2 the reflection in ℓ). An incentre need not be unique.
* **F3.** For d = 2 Theorem 3 (a), (b) are contained in the theorem of Dutkevich (1976) and Scott (1989); the sheet text has to say so.
* **F4.** The inequality of Minkowski and Radon alone (Lemma B) gives |g−o| < (d/(d+1))R and |⟨g−i,v⟩| < (d/(d+1))w_K(v). So Theorem 4 is a gain of second order in 1/d only.
* **F5, with a correction of the credits in Section 13.** In Theorem 2 the bound |i−o| < R is elementary, and the bound by the diameter is **known in substance**: B. V. Dekster, *An extension of Jung's theorem*, Israel J. Math. 50 (1985), 169–180, Lemma 1.3, proved r² ≥ R² − ((d−1)/(2d))(diam K)² (as quoted, for R = 1, in arXiv:2606.30241, remark at the end of Section 3; the original was not seen). With |i−o| ≤ R−r this gives |i−o| < √((d−1)/(2d))·diam K in every dimension. The case k = d+1 in Section 5 above proves the same inequality for r again. This was found only when the result was recorded; the constructor, the auditor and the blind reader had missed it. New as far as we can tell remains the sharpness of both constants for d ≥ 3.
* **F6.** Further literature: `audit_hostile_A.md`, Section 8, and the sheet N121.
* **F7.** Ledger, line S: Lemma C proves c_2 > 11/30 by hand. The bound c_2 > 0.37 comes from interval arithmetic and is not used.
