Curated by Paata Ivanisvili

# N121, third target: the boundary centroid and the Steiner point against the incentre and the circumcentre; the diameter

Problem id: N121. Constructor A. 22 December 2026, started 08:55 PT.

**Status: PROVED** (complete proofs below, not yet audited). Everything is by hand except Proposition 4 (iii), which uses a few sign checks in ball arithmetic.

* (boundary centroid, incentre): **settled in every dimension** for the directional width, the diameter, the circumradius and the mean width (Theorem 1).
* (Steiner point, incentre): settled in every dimension relative to the mean width (Theorem 2), and in the plane for all four sizes (Theorem 3 (a)).
* (Steiner point, circumcentre): settled in every dimension relative to the directional width; in the plane also relative to the circumradius and the diameter (Theorem 3 (b), (c)).
* (centroid, circumcentre) relative to the **diameter**, d ≥ 3: **not settled.** The constant c_d/2, which the extremal bodies for the circumradius suggest, is wrong for every d ≥ 5 (Proposition 4).

## 1. Claims

> **Notation.** d ≥ 2; K ⊂ R^d a convex body (compact, convex, interior points); |K| volume, |∂K| surface area; g centroid of K; b = |∂K|^{−1}∫_{∂K}x dS the *boundary centroid*; σ the rotation invariant probability measure on the unit sphere; s(K) = d∫h_K(u)u dσ(u) the *Steiner point*; B(i,r) ⊂ K a ball of the largest possible radius (i is *an incentre*, it need not be unique); B(o,R) the smallest ball that contains K; h_K(v) = max_K⟨x,v⟩, w_K(v) = h_K(v)+h_K(−v); w̄(K) = ∫w_K dσ the mean width; γ_d = ∫|⟨u,e⟩|dσ(u) the mean width of a segment of length 1 (γ_2 = 2/π). A constant is *optimal* if it cannot be replaced by a smaller one for the given d. c_d is the constant of `targets/centroid-circumcentre/` (c_3 = 0.59708…, c_4 = 0.68964…).
>
> **Theorem 1 (boundary centroid and incentre).** Let d ≥ 2. For every convex body K ⊂ R^d, every incentre i and every unit vector v
> (a) |⟨b−i,v⟩| < ((d−1)/d)·w_K(v); (b) |b−i| < ((d−1)/d)·diam K; (c) |b−i| < (2(d−1)/d)·R; (d) |b−i| < ((d−1)/(dγ_d))·w̄(K).
> All four constants are optimal for every d ≥ 2.
>
> **Theorem 2 (Steiner point, mean width).** Let d ≥ 2. For every convex body K ⊂ R^d and **every point** x ∈ K: |s(K)−x| < w̄(K)/(2γ_d). In particular |s(K)−i| < w̄(K)/(2γ_d) for every incentre i, and here the constant is optimal for every d ≥ 2.
>
> **Theorem 3 (Steiner point against incentre and circumcentre).**
> (a) d = 2: |⟨s(K)−i,v⟩| < ½w_K(v), |s(K)−i| < ½diam K, |s(K)−i| < R. All constants are optimal.
> (b) d = 2: |⟨s(K)−o,v⟩| < ½w_K(v), and ½ is optimal; |s(K)−o| ≤ diam K/(2π) ≤ R/π, with equality in both for the half-disc.
> (c) d ≥ 3: the trivial bound |⟨s(K)−o,v⟩| < w_K(v) has the optimal constant 1.
>
> **Proposition 4 (centroid and circumcentre, diameter).** Let Δ_d = sup |g−o|/diam K over all convex bodies K ⊂ R^d.
> (i) |g−o| < diam K/√2 for all d and K. (ii) Δ_d → 1/√2 as d → ∞. So 1/√2 is the best constant that is valid in all dimensions. (iii) Δ_d > c_d/2 for every d ≥ 5.

(For d ≥ 3 the trivial bound |⟨s(K)−i,v⟩| < w_K(v) for the Steiner point and the incentre is optimal; this is known, sheet N121.)

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1, T2, T3 | as above | [proved] |
| P4 (i), (ii) | as above | [proved] |
| P4 (iii) | as above | [proved; for 5 ≤ d ≤ 20 with ball arithmetic, `code_A/diameter.py`] |
| N | table in Section 6; random tests of T1–T3 (`code_A/check_theorems.py`) | [numerical], not used |
| O | the exact value of Δ_d for any d ≥ 3 | open |

## 3. Proof of Theorem 1

Let i = 0 and let ν(x) be the outer unit normal of K at x; it exists for almost all x ∈ ∂K with respect to the surface measure S.

**Step 1.** *For every convex body K with 0 ∈ K*

(3.1)  d∫_{∂K}⟨x,v⟩dS ≤ (d−1)h_K(v)|∂K| + ∫_{∂K}⟨v,ν⟩⟨x,ν⟩dS.

*Proof.* The integrands are continuous functions of the pair (x,ν), and the image of S under x ↦ (x,ν(x)) depends weakly continuously on K (support measures). So we may assume that K is a polytope. Let φ(x) = h_K(v)−⟨x,v⟩ ≥ 0 and Y(x) = φ(x)x. In a facet F with the normal ν the divergence of the tangential part of Y is
 Σ_e⟨D_eY,e⟩ = (d−1)φ(x) − ⟨v−⟨v,ν⟩ν, x⟩ = (d−1)h_K(v) − d⟨x,v⟩ + ⟨v,ν⟩⟨x,ν⟩ (e runs through an orthonormal basis of the directions of F).
By the divergence theorem in F its integral is Σ_G∫_G⟨Y,η_{F,G}⟩; G runs through the (d−2)-dimensional faces of F (vertices if d = 2), and η_{F,G} is the unit vector in the directions of F that is normal to G and points out of F. Every G lies in exactly two facets F, F'. If α ∈ (0,π) is the angle between their normals ν, ν', then η_{F,G} = (ν'−ν cos α)/sin α, and therefore η_{F,G}+η_{F',G} = tan(α/2)(ν+ν'). As 0 ∈ K, ⟨Y,ν⟩ = φ⟨x,ν⟩ ≥ 0 and ⟨Y,ν'⟩ ≥ 0 on G. So the sum over all facets is ≥ 0, which is (3.1). ∎
(For smooth K the sum is ∫H⟨Y,ν⟩dS with the sum H ≥ 0 of the principal curvatures.)

**Step 2.** As B(0,r) ⊂ K, ⟨x,ν⟩ = h_K(ν) ≥ r almost everywhere on ∂K. We have ∫⟨x,ν⟩dS = d|K| and ∫ν dS = 0. So

(3.2)  ∫⟨v,ν⟩⟨x,ν⟩dS = d|K| − ∫(1−⟨v,ν⟩)⟨x,ν⟩dS ≤ d|K| − r∫(1−⟨v,ν⟩)dS = d|K| − r|∂K|.

**Step 3.** |K| < r|∂K|: for 0 ≤ t ≤ r let K_t = {x ∈ K: dist(x,∂K) ≥ t}. No point of K has a distance > r from ∂K, so |K| = ∫_0^r|∂K_t|dt by the coarea formula, and |∂K_t| < |∂K| for 0 < t < r, because K_t is a convex body contained in the interior of K.

**Conclusion.** By (3.1), (3.2) and Step 3, d⟨b,v⟩ < (d−1)h_K(v)+(d−1)r, that is

(3.3)  ⟨b−i,v⟩ < ((d−1)/d)·(h_K(v)−⟨i,v⟩+r).

Since r ≤ h_K(−v)+⟨i,v⟩, this is ⟨b−i,v⟩ < ((d−1)/d)w_K(v), and the same for −v gives (a). For (b)–(d) take v = (b−i)/|b−i| if b ≠ i, and use w_K(v) ≤ diam K ≤ 2R and γ_d·diam K ≤ w̄(K) (K contains a segment of length diam K).

**Optimality.** Write points as (x_1,y,z) ∈ R×R×R^{d−2} (no z if d = 2). For 0 < ε < ½ let
 K_ε = conv(B(0,ε²) ∪ {(1,y,z): |y| ≤ (1−ε)ε², |z| ≤ ε}).
K_ε lies in the slab |y| ≤ ε², so r = ε² and 0 is an incentre. Let Q_ε ⊂ R^{d−1} be the projection of K_ε along the y-axis. The part of ∂K_ε over any Borel set A ⊂ Q_ε has at least the area 2|A|, and by the monotonicity of the surface area |∂K_ε| ≤ |∂(Q_ε×[−ε²,ε²])| = 2|Q_ε|+2ε²|∂Q_ε|. For d ≥ 3, |Q_ε| ≥ cε^{d−2} and |∂Q_ε| ≤ Cε^{d−3}; for d = 2, |Q_ε| ≥ 1 and |∂Q_ε| = 2 (two points). So |∂K_ε| = 2|Q_ε|(1+O(ε)), and the first coordinate of b(K_ε) differs from that of the centroid of Q_ε by O(ε). After the substitution z → εz the sets Q_ε converge to {0 ≤ x_1 ≤ 1, |z| ≤ x_1} (to [0,1] if d = 2), so the first coordinate of b(K_ε) tends to ∫_0^1t·t^{d−2}dt/∫_0^1t^{d−2}dt = (d−1)/d. On the other hand K_ε converges to the segment [0,e_1], so w_{K_ε}(e_1) → 1, diam K_ε → 1, R → ½ and w̄(K_ε) → γ_d. ∎

*Remark.* So b and g satisfy the same four sharp inequalities with respect to an incentre, with the same extremal sequence. The boundary centroid cannot be treated by the vector field that is used for g: it needs the tangential divergence (Step 1) and an upper bound for the last integral in (3.1).

## 4. Proof of Theorem 2

Let x = 0 ∈ K, s(K) ≠ 0 and v = s(K)/|s(K)|. Put λ = 1/(dγ_d). As ⟨s(K),v⟩ = d∫h_K(u)⟨u,v⟩dσ and w̄(K) = 2∫h_K dσ, we have to show

(4.1)  I := ∫h_K(u)(λ−⟨u,v⟩)dσ(u) > 0.

I does not change if h_K is replaced by its mean over all rotations that fix v (for d = 2: over the identity and the reflection in Rv). This mean is the support function of a compact convex set K̄ ∋ 0 that is invariant under these maps. So it is a function H(β) ≥ 0 of the angle β ∈ [0,π] between u and v, and H is the restriction to [0,π] of the support function of a planar convex set that is symmetric with respect to an axis. Therefore μ := H''+H is a nonnegative measure on (0,π), H'(0+) ≥ 0 and H'(π−) ≤ 0. Up to a positive factor

 I = ∫_0^πH(β)W(β)dβ, W(β) = (λ−cos β)sin^{d−2}β.

Let G(β) = ∫_{π/2}^β sin(β−t)W(t)dt. Then G''+G = W and G(π/2) = G'(π/2) = 0. Integration by parts gives

(4.2)  I = H(π)G'(π) − H'(π−)G(π) − H(0)G'(0) + H'(0+)G(0) + ∫_{(0,π)}G dμ.

*Claim: G'(0) = 0, G(0) > 0, G'(π) > 0, and G > 0 on [0,π] except at π/2.* So all terms of (4.2) are ≥ 0.

* With J_m = ∫_0^{π/2}sin^mt dt we have γ_d = 1/((d−1)J_{d−2}), so λ = (d−1)J_{d−2}/d, and G'(0) = −∫_0^{π/2}cos t·W(t)dt = −λ/(d−1)+J_{d−2}/d = 0. (Here ∫_0^{π/2}cos²t sin^{d−2}t dt = J_{d−2}/d.)
* G(0) = ∫_0^{π/2}sin t·W(t)dt = λJ_{d−1}−1/d = (π/2−1)/d > 0, since J_{d−1}J_{d−2} = π/(2(d−1)).
* On (π/2,π) W > 0; so G > 0 on (π/2,π], and G'(π) = −∫_{π/2}^πcos t·W(t)dt > 0.
* λ < 1: λ = π/4 for d = 2, and J_{d−2} ≤ 1 for d ≥ 3. Let t_0 = arccos λ. For t_0 ≤ β < π/2, G(β) = ∫_β^{π/2}sin(t−β)W(t)dt > 0. On (0,t_0) we have G''+G = W < 0. Suppose that G has a zero or a negative value in (0,t_0). Since G(0), G(t_0) > 0, either G has a zero that is a local minimum, where G'' ≥ 0 = G and hence W ≥ 0, a contradiction; or G < 0 on an interval (α_1,α_2) of length ℓ < π/2 and G(α_1) = G(α_2) = 0. In the second case multiply G''+G = W by χ(β) = sin(π(β−α_1)/ℓ) and integrate: (1−π²/ℓ²)∫Gχ = ∫Wχ < 0, but the left side is > 0. Contradiction.

So I ≥ 0. If I = 0, then μ is concentrated at π/2 and H(π) = H'(π−) = 0. Hence H = 0 on [π/2,π], i.e. h_{K̄}(u) = 0 whenever ⟨u,v⟩ ≤ 0. As h_K ≥ 0 is continuous, h_K(u) = 0 for all these u, and K ⊂ {tv: t ≥ 0} has no interior points. This proves (4.1).

*Optimality for the incentre.* For the bodies K_ε of Section 3, i = 0, K_ε → [0,e_1], so s(K_ε) → e_1/2 and w̄(K_ε) → γ_d. ∎

## 5. Proof of Theorem 3

Let d = 2 in (a) and (b), v = e_2 and h = h_K(v). For −h_K(−v) ≤ t ≤ h let [L(t),R(t)]×{t} be the section of K at the height t; R and ω := R−L are concave, L is convex. For almost every unit vector u there is exactly one point x(u) ∈ K with ⟨x(u),u⟩ = h_K(u), and s(K) = ∫x(u)dσ(u).

**Lemma A.** *If ω is nonincreasing on [T,h], −h_K(−v) ≤ T ≤ h, then ⟨s(K),v⟩ ≤ (h+T)/2. The inequality is strict if T > −h_K(−v).*

*Proof.* We show ⟨x(u),v⟩+⟨x(−u),v⟩ ≤ h+T for almost all u = (a,c); by symmetry let a > 0, c ≥ 0. If t_1 := ⟨x(−u),v⟩ ≤ T, this is clear. Let t_1 > T. The heights of x(u) and x(−u) are the maximum points of the concave functions H_+(t) = aR(t)+ct and H_−(t) = −aL(t)−ct. H_− is nondecreasing on [T,t_1], and H_++H_− = aω is nonincreasing there; so H_+ is nonincreasing on [T,t_1], hence on [T,h], and ⟨x(u),v⟩ ≤ T. Now average over u. If u → v, then ⟨x(u),v⟩ → h and ⟨x(−u),v⟩ → −h_K(−v); this gives the strict inequality for T > −h_K(−v). ∎

**(a)** Let i = 0. *ω is nonincreasing on [r,h].* Let h > r. As B(0,r) is a largest ball in K, there are unit vectors n_k = (a_k,b_k) and μ_k > 0 with Σμ_kn_k = 0, K ⊂ {⟨x,n_k⟩ ≤ r} and rn_k ∈ K. Since h > r, no n_k is equal to v. If a_k > 0, the concave function R is at most (r−tb_k)/a_k, with equality for t = rb_k; so the slopes of R on [r,h] are at most −b_k/a_k. In the same way, if a_j < 0, the slopes of L on [r,h] are at least b_j/|a_j|. Both kinds of indices exist: Σμ_ka_k = 0, and if all a_k were 0, all n_k would be equal to −v. Let m = Σ_{a_k>0}μ_ka_k = Σ_{a_j<0}μ_j|a_j| > 0, c_+ = max_{a_k>0}b_k/a_k and c_− = max_{a_j<0}b_j/|a_j|. Then 0 = Σμ_kb_k ≤ m(c_++c_−), because the terms with a_k = 0 are negative. So the slopes of ω on [r,h] are at most −(c_++c_−) ≤ 0.
Lemma A with T = r (note h ≥ r > −h_K(−v)) gives ⟨s(K)−i,v⟩ < (h+r)/2 ≤ ½w_K(v), as r ≤ h_K(−v). This holds for every v. The other two inequalities follow as in Section 3. For the bodies K_ε of Section 3 (d = 2), |s(K_ε)| → ½, w_{K_ε}(e_1) → 1, diam K_ε → 1 and R → ½; so the constants are optimal.

**(b)** Let o = 0, R = 1, β = h_K(−v) ≥ 0, and let P be the set of points of K on the unit circle; 0 ∈ conv P. The lowest point of conv P on the axis Re_2 has a height ≤ 0. So there are p_1 = (cos α_1, sin α_1) and p_2 = (−cos α_2, sin α_2) in P, α_1, α_2 ∈ [−π/2,π/2] (perhaps p_1 = p_2 = −e_2), such that this point is on [p_1,p_2]. If p_1 ≠ p_2, its height is sin(α_1+α_2)/(cos α_1+cos α_2) ≤ 0; so in both cases

(5.1)  α_1+α_2 ≤ 0, and α := −min(α_1,α_2) ≥ max(|α_1|,|α_2|), sin α ≤ β.

*Directional width.* *ω is nonincreasing on [T,h], T = min(β,h).* This is trivial if β ≥ h. Let β < h; then p_1 ≠ p_2. Suppose the claim is false. By concavity there is t_0 ∈ (β,h] such that ω is strictly increasing on [−β,t_0] (take the first maximum point of ω). The heights s_1, s_2 of p_1, p_2 satisfy |s_j| ≤ β < t_0 by (5.1). Let s_1 ≤ s_2 (the other case is symmetric). With ρ_0 = √(1−t_0²) we get R(s_1) = √(1−s_1²) > ρ_0 ≥ R(t_0) and L(s_2) = −√(1−s_2²) < −ρ_0 ≤ L(t_0). As R is concave and s_1 ≤ s_2 < t_0, R(s_2) ≥ R(t_0). So ω(s_2) > ω(t_0), a contradiction.
Lemma A gives ⟨s(K),v⟩ ≤ (h+T)/2 ≤ ½w_K(v). It is strict if T > −β. Otherwise β = 0; then no point of P has a negative height, so 0 is a convex combination of points of P of height 0, and ±e_1 ∈ K. Let u = (cos ψ, sin ψ), 0 < ψ < π/4. The height t ≥ 0 of x(u) satisfies cos ψ·√(1−t²)+t sin ψ ≥ ⟨e_1,u⟩ = cos ψ, i.e. t ≤ sin 2ψ. A point of K with a height t > 0 has a scalar product ≤ cos ψ·√(1−t²)−t sin ψ < cos ψ = ⟨−e_1,−u⟩ with −u, so x(−u) has the height 0. So ⟨x(u),v⟩+⟨x(−u),v⟩ < h for small ψ, and again the inequality is strict.
½ is optimal: for K = {x_1²+x_2² ≤ 1, 0 ≤ x_2 ≤ w}, o = 0, and as w → 0, x(u) has the height w for all u with u_2 > 0 except for a set of measure O(w), and the height 0 if u_2 < 0. So ⟨s(K),e_2⟩/w → ½.

*Diameter and circumradius.* Let D = diam K. For d = 2, s(K) = (1/π)∫h_K(u)u dθ. Since h_K(u) ≤ 1 and h_K(−u) ≥ h_P(−u),
 ⟨s(K),v⟩ = (1/π)∫_{u_2>0}(h_K(u)−h_K(−u))u_2dθ ≤ (2−V)/π, V = ∫_0^πmax(⟨p_1,−u⟩,⟨p_2,−u⟩) sin θ dθ, u = (cos θ, sin θ).
*Claim: V ≥ 2−D/2.* This gives |s(K)| ≤ D/(2π), and D ≤ 2 = 2R.
By reflection let α_1 = −α ≤ α_2 (α as in (5.1)), and let δ = (α−α_2)/2, ψ = (α+α_2)/2. By (5.1) δ, ψ ≥ 0 and ψ+δ = α ≤ π/2. The central angle between p_1 and p_2 is π−2δ, so D ≥ |p_1−p_2| = 2cos δ; also D ≥ √3 by Jung's theorem. We have ⟨p_1,−u⟩ = −cos(θ+α), ⟨p_2,−u⟩ = cos(θ+α_2), and the second one is the larger one exactly for θ ≤ π/2−ψ. With cos(θ+ψ∓δ) = cos(θ+ψ)cos δ ± sin(θ+ψ)sin δ we get

(5.2)  V = cos δ·∫_0^π|cos(θ+ψ)|sin θ dθ + sin δ·∫_0^πsin(θ+ψ)sin θ dθ = cos δ·(cos ψ+ψ sin ψ) + (π/2) sin δ cos ψ.

∂V/∂ψ = cos ψ cos δ·(ψ−(π/2) tan δ tan ψ), and ψ/tan ψ is decreasing; so for fixed δ this derivative has at most one change of sign, from + to −, and V is at least the minimum of its values at the end points ψ = 0 and ψ = π/2−δ.
At ψ = π/2−δ: V = π/2+cos δ(sin δ−δ cos δ) ≥ π/2 > 2−√3/2 ≥ 2−D/2.
At ψ = 0: V = cos δ+(π/2) sin δ, a concave function of δ. For δ ∈ [π/6,π/2] it is at least min(√3/2+π/4, π/2) > 2−√3/2. For δ ∈ [0,π/6] the concave function 2cos δ+(π/2)sin δ has the values 2 and √3+π/4 > 2 at the end points; so V ≥ 2−cos δ ≥ 2−D/2.
This proves the claim. For the half-disc K = {x_1²+x_2² ≤ 1, x_2 ≥ 0}: o = 0, R = 1, D = 2, h_K(u) = 1 for u_2 ≥ 0 and h_K(u) = |u_1| for u_2 ≤ 0, so ⟨s(K),e_2⟩ = (2−1)/π. Both inequalities are equalities.

**(c)** s(K) is an interior point of K and o ∈ K, so |⟨s(K)−o,v⟩| < w_K(v). Let p ⊥ v be a unit vector, 0 < w < 1, ρ = √(1−w²) and
 K_w = conv({p,−p} ∪ {x+wv: x ⊥ v, |x| ≤ ρ}).
K_w lies in the unit ball and contains ±p, so o = 0 and R = 1; its width in the direction v is w. Let u be a unit vector with the component u' ⊥ v. If ρ|u'|+w⟨u,v⟩ > |⟨p,u⟩|, then x(u) has the height w. For w → 0 this holds eventually for every u for which u' is not parallel to p. As d ≥ 3, these are almost all u. So ⟨s(K_w),v⟩/w → 1. ∎

## 6. The diameter: proof of Proposition 4, and what is open

**(i)** g is an interior point of K ⊂ B(o,R), so |g−o| < R, and R ≤ √(d/(2(d+1)))·diam K < diam K/√2 by Jung's theorem.

**A construction.** Let k ≥ 2, d ≥ k, and let P ⊂ R^{k−1} be the regular simplex with the vertices q_1,…,q_k on the unit sphere; so ⟨q_i,q_j⟩ = −1/(k−1) for i ≠ j, |q_i−q_j|² = 2k/(k−1) and P = {ξ: ⟨ξ,q_j⟩ ≥ −1/(k−1) for all j}. Let Q ⊂ R^{k−1}×R be a convex body in the unit ball, Q = {(ξ,y): ξ ∈ P, 0 ≤ y ≤ m(ξ)} with a concave function m ≥ 0. For a unit vector e ∈ R^{d−k+1} and small ε > 0 let
 K_ε = {(ξ,z) ∈ R^{k−1}×R^{d−k+1}: (ξ,|z|) ∈ Q, ⟨z,e⟩ ≥ |z|cos ε}.
This is a convex body in the unit ball that contains the points (q_j,0), and 0 is in their convex hull; so o = 0 and R = 1. As ε → 0, diam K_ε → diam Q, and in polar coordinates in R^{d−k+1}

(6.1)  liminf_{ε→0}⟨g(K_ε),e⟩ ≥ ∫_Qy^{d−k+1}dξdy/∫_Qy^{d−k}dξdy.

**(ii)** Fix k ≥ 2 and 0 < a < 1, let H = √(1−a²) and Q = conv(P×{0} ∪ aP×{H}). The points (aq_j,H) are on the unit sphere, and |(q_i,0)−(aq_j,H)|² = 2−2a⟨q_i,q_j⟩ ≤ 2k/(k−1); so diam Q = √(2k/(k−1)). The section of Q at the height y ∈ [0,H] is (1−(1−a)y/H)P, and its volume is between a^{k−1}|P| and |P|. So for d → ∞ the right side of (6.1) tends to H. Hence liminf Δ_d ≥ √(1−a²)·√((k−1)/(2k)). Let a → 0 and k → ∞, and use (i).

**(iii)** Let k = 3, η = √3/2 and Q = conv(P×{0} ∪ {(ξ,y): |ξ|²+y² ≤ 1, y ≥ η}). The cap has the radius √(1−η²) = ½ at the height η, and P contains the disc of radius ½; so Q is of the form above. For a point x = (ξ,y) of the cap |x−(q_j,0)|² ≤ 2−2⟨ξ,q_j⟩ ≤ 3, and two points of the cap have a distance ≤ 1; so diam Q = √3. For y = sη, 0 ≤ s ≤ 1, the section of Q is (1−s)P+s·½B², where B² is the unit disc (at the height η the section of Q is the disc ½B², because Q lies in the unit ball; a point of Q at a height sη, s < 1, lies on a segment from a point of P×{0} to a point of the cap, and this segment meets the height η in a point of ½B²×{η}). It has the area (1−s)²|P|+s(1−s)·½per(P)+s²π/4, |P| = 3√3/4, per(P) = 3√3; for y ≥ η it is a disc with the area π(1−y²). Let I_q = ∫_Qy^qdξdy and r_d = I_{d−2}/I_{d−3}. By (6.1) Δ_d ≥ r_d/√3. By the Cauchy–Schwarz inequality r_d is nondecreasing in d. `code_A/diameter.py` verifies in ball arithmetic that 2r_d/√3 > c_d for 5 ≤ d ≤ 19 (for d = 5, 6 by the sign of the function whose zero defines c_d, for d ≥ 7 because 2r_d/√3 > d/(d+1) > c_d) and that r_20 > √3/2. So for d ≥ 20, Δ_d ≥ r_20/√3 > ½ > c_d/2. For example Δ_5 > 0.3905, while c_5/2 = 0.3740…. ∎

**What is open.** The value of Δ_d for every d ≥ 3. The numbers below are numerical lower bounds from (6.1) (`code_A/contact_simplices.py`): the best Q over a regular contact simplex with k vertices (k = 2: value c_d/2; k = 3: caps cut by planes through the edges of the triangle, optimised; k = 4: a family of caps, not fully optimised).

| d | k = 2 (= c_d/2) | k = 3 | k = 4 |
|---|---|---|---|
| 3 | **0.2985** | 0.2529 | – |
| 4 | **0.3448** | 0.3432 | 0.264 |
| 5 | 0.3741 | **0.3924** | 0.361 |
| 6 | 0.3942 | **0.4247** | 0.413 |
| 8 | 0.4201 | 0.4647 | **0.469** |
| 10 | 0.4360 | 0.4885 | **0.501** |

The best number of contact points grows with d. For k ≥ 3 the best Q found is not a horizontal cap but a cap cut by facets through the faces of the simplex; its parameters are the solution of a system of transcendental equations. So I do not expect a formula for Δ_d that is uniform in d. Conceivable, but not proved, are Δ_3 = c_3/2 = 0.29854… and Δ_4 = c_4/2 = 0.34482…; for d = 4 the gap to the next candidate is only 0.5 per cent. By Theorem 7 of `targets/centroid-circumcentre/constructor_A2.md`, |g−o| < (c_d/2)·diam K if diam K = 2R; what is missing is the case diam K < 2R.

## 7. Match with the sheet

Sheet N121, "What remains open", items (2), (3).
* Item (3), "The boundary centroid against the incentre …": **answered completely** in every dimension (Theorem 1). "The Steiner point against the incentre, except for the directional width in dimension d ≥ 3": the mean width in every dimension and all sizes in the plane (Theorems 2, 3 (a)); still open: diameter and circumradius for d ≥ 3. "The Steiner point against the circumcentre": directional width in every dimension, circumradius and diameter in the plane (Theorem 3 (b), (c)); still open: the mean width, and circumradius and diameter for d ≥ 3. Still open: the boundary centroid against the circumcentre.
* Item (2), the diameter: not answered; Proposition 4 shows that the answer changes its form with the dimension.

## 8. Literature and novelty

Searched on 22 December 2026, 09:37 PT, after the proofs were found (web and arXiv): boundary/surface centroid with incentre, Steiner point with incentre or circumcentre, mean width.
* Boundary centroid: only the pair (centroid, boundary centroid) — Nazarov–Ryabogin–Yaskin 2025, Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635. |K| ≤ r|∂K| is standard (e.g. arXiv:2401.03593, Proposition 2).
* Steiner point in the plane: S. Durocher and D. Kirkpatrick, Int. J. Comput. Geom. Appl. 16 (2006), 345–371, prove that max_{x∈K}|s(K)−x| ≤ 1.1153…R, sharp, and that s is Lipschitz with the constant 4/π; I found no bound for |s(K)−o| there (I searched the text of Durocher's thesis, UBC 2006, which contains these results).
* A segment has the smallest mean width among the sets of given circumradius (Linhart 1977); Theorem 2 has the same extremal set, but it is a different statement.
*Verdict:* Theorems 1–3 and Proposition 4 (ii), (iii): NEW AS FAR AS I CAN TELL. Proposition 4 (i) is immediate from Jung's theorem. The proofs of Theorem 1 and of Theorem 3 are short, so an unnoticed earlier source is possible.

## 9. Where an auditor should attack

1. Section 3, Step 1: the sign of tan(α/2)(ν+ν'), the divergence in a facet, the passage to general K. Step 2: h_K(ν) ≥ r and 1−⟨v,ν⟩ ≥ 0.
2. Section 4: the boundary terms in (4.2) and G ≥ 0 on [0,t_0].
3. Section 5 (a): the slopes of R and L beyond the height r. (b): (5.1), the reduction to p_1, p_2, and (5.2).
4. Section 6 (iii): the shape and the diameter of Q.

## 10. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[boundary centroid and incentre]
Let $b=c(\partial K)$ be the boundary centroid and $i$ an incentre of a convex body $K\subset\R^d$, $d\ge2$. Then for every unit vector $u$
\[
|\ip{b-i}u|<\tfrac{d-1}d\,w_K(u),\qquad|b-i|<\tfrac{d-1}d\,\diam K,\qquad|b-i|<\tfrac{2(d-1)}d\,R,\qquad|b-i|<\tfrac{d-1}{d\gamma_d}\,\overline w(K),
\]
and all four constants are sharp for every $d\ge2$.
\end{theorem}
\noindent\emph{Proof.} Let $i=0$ and let $B(0,r)$ be the largest ball. The tangential divergence of the field $(h_K(u)-\ip xu)\,x$ on $\partial K$ has a nonnegative
integral, because the field points outwards and $K$ is convex. This gives $d\int\ip xu\,dS\le(d-1)h_K(u)|\partial K|+\int\ip u\nu\ip x\nu\,dS$. Since $\ip x\nu\ge r$ and
$\int\nu\,dS=0$, the last integral is $d|K|-\int(1-\ip u\nu)\ip x\nu\,dS\le d|K|-r|\partial K|<(d-1)r|\partial K|$; the last step is $|K|<r|\partial K|$. So
$d\ip bu<(d-1)(h_K(u)+r)\le(d-1)w_K(u)$. The thin bodies of Theorem~\ref{t:gi} show that the constants are sharp.

\begin{theorem}[Steiner point, incentre and circumcentre]
\textup{(a)} $|s(K)-x|<\overline w(K)/(2\gamma_d)$ for every $x\in K\subset\R^d$, $d\ge2$; for incentres $x=i$ the constant is sharp. \textup{(b)} In the plane
$|\ip{s(K)-i}u|<\frac12w_K(u)$ and $|\ip{s(K)-o}u|<\frac12w_K(u)$, both sharp, and $|s(K)-o|\le\frac1{2\pi}\diam K\le\frac R\pi$ with equality for the half-disc.
\textup{(c)} For $d\ge3$ the trivial bound $|\ip{s(K)-o}u|<w_K(u)$ is sharp.
\end{theorem}
```

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`). No statement was changed; the auditor required no fix. Remarks:

* Proposition 4 (iii) has a proof by hand for every d ≥ 5: `blind_reconstruction_A.md`, Section 3. So no statement of this file depends on a computation.
* Theorem 3 (b): equality holds only for half-discs (Theorem 9 of `../centroid-circumcentre-2/constructor_A_part4.md`).
* Section 6: for d = 2 the constant is known, Δ_2 = c_2/2 (H. G. Eggleston, Compositio Math. 21 (1969), 125–136).
* Section 7 is partly out of date: the directional width is now settled for all pairs with the circumcentre (part 4 of `../centroid-circumcentre-2`).
* Section 4: a shorter proof of Theorem 2 is in `blind_reconstruction_A.md`, Section 1; the sheet describes that proof.
