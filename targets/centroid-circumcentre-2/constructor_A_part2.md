Curated by Paata Ivanisvili

# N121, second target, part 2: the centroid and the circumcentre of a general convex body in dimensions 3 to 9

Problem id: N121. Constructor A. Started 22 December 2026, 05:30 PT.

**Status: PROVED for 3 ≤ d ≤ 9, computer-assisted** (complete proof below; some inequalities between elementary functions of three real variables are verified in ball arithmetic; not yet audited).
* **Theorem 4** answers item (1) of "What remains open" on the sheet N121 positively in dimensions 3, …, 9, in particular in R³: |g−o| < c_dR for every convex body, with the constant c_d of Theorem `t:go` of the sheet. No symmetry is assumed.
* It replaces Section 8 and the open item (1) in Section 9 of `constructor_A.md` (part 1; that file is unchanged). For d ≥ 10 item (1) stays open. Items (2) and (3) stay open (Section 13).

## 1. Claims

> **Notation.** K ⊂ R^d a convex body (compact, convex, with interior points), g its centroid, B(o,R) the smallest ball that contains K (o the circumcentre, R the circumradius).
> **The constant c_d** (same as on the sheet). Let θ_0 ∈ (0,π/2) be the solution of
> (1.1)  ∫_0^{θ_0} (cos φ − cos θ_0) cos^{d−2}φ dφ = cos^dθ_0/(d(d−1)),
> and c_d = d·cos θ_0/(d+1).
>
> **Theorem 4.** Let 3 ≤ d ≤ 9. Then |g−o| < c_dR for every convex body K ⊂ R^d. The constant c_d is optimal.

| d | cos θ_0 | c_d | old bound √((d−1)/(d+1)) |
|---|---|---|---|
| 3 | .796110 | .597083 | .70711 |
| 4 | .862052 | .689642 | .77460 |
| 5 | .897749 | .748124 | .81650 |
| 6 | .919797 | .788397 | .84515 |
| 7 | .934620 | .817792 | .86603 |
| 8 | .945192 | .840171 | .88192 |
| 9 | .953070 | .857763 | .89443 |

For d = 2 the analogous sharp bound (with equality cases) is the theorem of Dutkevich and Scott.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| Lemmas 0–8 | constants, monotonicity of W, flux inequality, ray conditions, properties of the weights, reduction to the conditions (A1)–(C1), neighbourhood of the equality case | [proved] ((I.1)–(I.5) in Lemmas 7 and 8 are verified by computer) |
| P | Proposition A (one contact point), 3 ≤ d ≤ 9 | [proved, computer-assisted]: the inequalities (A1)–(C1) and (I.1)–(I.5) are verified in ball arithmetic by `code_A/oc_far.py` and `code_A/oc_near.py` |
| T4 | Theorem 4 | [proved] from Proposition A; optimality [proved], also known from the target `centroid-circumcentre` |
| N1 | independent floating-point computation of the weights by Runge–Kutta (`code_A/check_rays_ode.py`) | [numerical], not used |
| N2 | random polytopes in R³ for Proposition A (`code_A/check_one_contact.py`) | [numerical], not used |
| N3 | end-to-end test of Lemmas 2, 3 and Section 7 for random (d,σ,a) and random convex polygons (`code_A/check_chain.py`) | [numerical], not used |

**Idea of the proof.** Fix a direction v. In polar coordinates with the centre o the inequality ⟨g−o,v⟩ ≤ c_dR is the inequality ∫_S h_θ(ρ_K(θ))dθ ≤ 0 for an explicit h. The contact points p_j satisfy Σλ_jp_j = 0. We write h as Σλ_jF_{p_j} with functions F_e that are *affine in e*, and we show ∫_S F_e(θ,ρ_K(θ))dθ ≤ 0 for each single contact point e. For one contact point the integral splits into integrals over the half-planes bounded by the line Re. In each half-plane we apply the divergence theorem to the field w(u)(h_σ−⟨x,v⟩)^+(x−e), where w is a function of the polar angle u only; K is starshaped with respect to e, so the flux is nonnegative. The weight w is chosen such that the inequality holds ray by ray. This leaves inequalities for explicit functions of (σ, a, u), where σ = ⟨e,v⟩ and a is the length of the projection of v to the plane.

## 3. Reduction to an integral over the sphere

Let o = 0 and R = 1. B is the closed unit ball, S the unit sphere. Then K ⊂ B, and 0 is a convex combination of points of K∩S (contact points): there are p_1,…,p_N ∈ K∩S and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. In particular 0 ∈ K. Let v be a unit vector and y = ⟨x,v⟩. We show ∫_K(y−c)dx < 0, where c := c_d. For v = g/|g| this gives |g| < c_d.

*Constants.* m = d−2, η = cos θ_0, κ = sin θ_0, c = dη/(d+1), N = η^d/(d(d−1)), δ = d(1−η), and
(3.1)  k = ((d−1)κ+1)/η  (called `g` in the programs).
Then (1.1) reads
(3.2)  ∫_0^{θ_0}(cos φ−η)cos^mφ dφ = N.

**Lemma 0.** (i) (1.1) has exactly one solution, and c_d is the constant of the sheet. (ii) For 3 ≤ d ≤ 9: δ < η and 1/k < c < η.

*Proof.* (i) Let C_j(θ) = ∫_0^θcos^jφ dφ and E(θ) = C_{m+1}(θ)−cos θ·C_m(θ)−cos^dθ/(d(d−1)). Then E'(θ) = sin θ·C_m(θ)+cos^{d−1}θ sin θ/(d−1) > 0, E(0) < 0, E(π/2) > 0. The sheet defines c_d as the solution γ = dη/(d+1) of ∫_η^1(t−γ)t^{d−2}√(1−t²)dt = η^d/((d−1)d(d+1)). With t = cos φ the left side is ∫_0^{θ_0}(cos φ−γ)cos^mφ sin²φ dφ. By jC_j(θ_0) = η^{j−1}κ+(j−1)C_{j−2}(θ_0) we have C_{m+1}−C_{m+3} = (C_{m+1}−η^dκ)/(d+1) and C_m−C_{m+2} = (C_m−η^{d−1}κ)/d. So the left side is (C_{m+1}−η^dκ)/(d+1)−(η/(d+1))(C_m−η^{d−1}κ) = (C_{m+1}−ηC_m)/(d+1), and the two equations agree.
(ii) δ < η means η > d/(d+1), and kc > 1 means d(d−1)κ > 1. Both follow from the table (and are asserted in the programs in ball arithmetic). ∎

*Polar coordinates.* For θ ∈ S put Y = ⟨θ,v⟩, and for 0 ≤ ρ ≤ 1
(3.3)  h_θ(ρ) = ρ^d(ρY−η),  h_θ'(ρ) = (d+1)ρ^{d−1}(ρY−c).
Let ρ_K(θ) = max{ρ: ρθ ∈ K} ∈ [0,1]. Since 0 ∈ K and ∫_0^ρ(tY−c)t^{d−1}dt = h_θ(ρ)/(d+1),
(3.4)  (d+1)∫_K(y−c)dx = ∫_S h_θ(ρ_K(θ))dθ.

If Y > η, then h_θ decreases on [0,c/Y] from 0 to h_min := h_θ(c/Y) < 0 and increases on [c/Y,1] to h_θ(1) = Y−η > 0. If Y ≤ η, then h_θ ≤ 0 on [0,1], with strict inequality for 0 < ρ < 1, and for ρ = 1 if Y < η.

## 4. One contact point

For θ ∈ S, θ ≠ ±v, let n(θ) = (θ−Yv)/√(1−Y²), a unit vector orthogonal to v. For e ∈ S let
σ = ⟨e,v⟩,  χ_e(θ) = ⟨n(θ),e⟩ ∈ [−1,1],  W_e(θ) = 1+χ_e(θ) ≥ 0.
For Y > η let M_θ(ρ) = 0 if ρ ≤ c/Y and M_θ(ρ) = (h_θ(ρ)−h_min)/(Y−η−h_min) if c/Y ≤ ρ ≤ 1; so 0 ≤ M_θ ≤ 1. Define

(4.1)  F_e(θ,ρ) = W_e(θ)h_θ(ρ)  if Y ≤ η;  F_e(θ,ρ) = W_e(θ)h_θ(ρ)−(χ_e(θ)+kσ)(Y−η)M_θ(ρ)  if Y > η.

For fixed (θ,ρ) this is an affine function of e, and χ_e(θ), σ are linear in e. Hence Σλ_jp_j = 0 gives

(4.2)  Σ_jλ_jF_{p_j}(θ,ρ) = h_θ(ρ).

**Proposition A.** Let 3 ≤ d ≤ 9, σ_1 = 0.36 for d ≤ 8 and σ_1 = 0.27 for d = 9. Let K ⊂ B be a convex body with 0 ∈ K and e ∈ K, |e| = 1. Let σ = ⟨e,v⟩.
(i) If σ ≥ −σ_1, then ∫_S F_e(θ,ρ_K(θ))dθ < 0.
(ii) If σ ≤ −σ_1, then ∫_S h_θ(ρ_K(θ))dθ < 0.

*Proof of the inequality of Theorem 4 from Proposition A.* If ⟨p_j,v⟩ ≤ −σ_1 for some j, apply (ii) to e = p_j. Otherwise apply (i) to every p_j, multiply by λ_j and add; use (4.2). In both cases ∫_S h_θ(ρ_K(θ))dθ < 0, and (3.4) gives ⟨g,v⟩ < c_d. ∎

*Two easy ranges.* (a) σ ≤ −δ. By the inequality of Minkowski and Radon (d+1)⟨g,v⟩ ≤ d·max_Ky+min_Ky ≤ d+σ ≤ d−δ = dη, that is ⟨g,v⟩ ≤ c. Equality would force max_Ky = 1 and K to be a cone with its base in {y = max_Ky}; but B∩{y = 1} is a point. So ⟨g,v⟩ < c, which is (ii).
(b) σ ≥ 1/k. Then F_e ≤ 0 everywhere: this is clear if Y ≤ η, or if Y > η and ρ ≤ c/Y. For Y > η and ρ ≥ c/Y, F_e(θ,·) is an affine function of h_θ(ρ) with the value W_eh_min ≤ 0 at ρ = c/Y and the value (1−kσ)(Y−η) ≤ 0 at ρ = 1. The integral is negative: directions θ close to e with ρ_K(θ) > 0 form a set of positive measure (join an interior point of K with e), there W_e(θ) > 0 (W_e → 1+√(1−σ²) as θ → e if σ < 1, and W_e ≡ 1 if σ = 1), and F_e(θ,ρ) < 0 for ρ > 0 and almost all these θ (if σ < η, then Y < η near e; if σ ≥ η, then kσ > 1, so the second value is negative for Y > η).
So from now on **−δ < σ < 1/k**. By Lemma 0, |σ| < η.

## 5. Half-planes and the flux inequality

Fix e with −δ < σ < 1/k. Every θ ∈ S∖{±e} is θ_u = sin u·e+cos u·ω with |u| < π/2 and ω ∈ S∩e^⊥, and dθ = cos^mu du dω. For fixed ω let
K_ω = {(s,r): r ≥ 0, se+rω ∈ K},  τ = ⟨ω,v⟩,  a = √(σ²+τ²) ≤ 1,
Y(u) = ⟨θ_u,v⟩ = σ sin u+τ cos u,  ρ(u) = ρ_K(θ_u),  W(u) = W_e(θ_u) = 1+(sin u−σY(u))/√(1−Y(u)²).
K_ω is a convex subset of the unit half-disc, it contains (0,0) and (1,0), and ρ(u) is its radial function; u = π/2 is the direction of e. If τ > 0, then Y(u) = a cos(u−u_0) with sin u_0 = σ/a, |u_0| < π/2. We call u_0 *the axis*. The number a is written `rho` in the programs.

**Lemma 1.** W is nondecreasing on (−π/2,π/2), and W ≥ 1−√(1−σ²). If a < 1, then W is strictly increasing and W > 0.

*Proof.* Let e' = e−σv and ω' = ω−τv be the projections to v^⊥. Then n(θ_u) is the direction of sin u·e'+cos u·ω', that is of ω'+tan u·e', and χ_e = ⟨n,e⟩ = ⟨n,e'⟩ = |e'|cos∠(n,e') with |e'| = √(1−σ²). The point ω'+tan u·e' moves on a line in the direction e', so cos∠(n,e') is nondecreasing in u. If a < 1, then v is not in the span of e and ω, so ω' and e' are linearly independent; then the cosine is strictly increasing and the angle is smaller than π. ∎

Put
(5.1)  h_σ = η−σ/d,  so that d·h_σ+σ = dη = (d+1)c.
We have c < h_σ (for σ ≥ 0 this means σ < dη/(d+1) = c, which follows from σ < 1/k < c; for σ < 0 we have h_σ > η > c) and |σ| < h_σ (for σ < 0 because |σ| < η < h_σ). For σ > −δ, h_σ < 1. For a ray u let
(5.2)  ρ*(ρ) = min(ρ,h_σ/Y(u)) if Y(u) > 0, ρ*(ρ) = ρ otherwise;  𝒜_u(ρ) = ρ^{d−1}(h_σ/(d−1)−ρY(u)/d).
𝒜_u(ρ*) ≥ 0, with strict inequality if ρ > 0, because ρ*Y ≤ h_σ.

**Lemma 2 (flux inequality).** Let w ≥ 0 be a bounded function on (−π/2,π/2) that is constant near ±π/2, piecewise C¹ with bounded derivative, with finitely many jumps, all of them upward. Write h_u for h_{θ_u}. Then
(5.3)  ∫ [ w(u)h_u(ρ*)+cos u·w'(u)𝒜_u(ρ*) ] cos^mu du ≤ 0,  ρ* = ρ*(ρ(u)).
If w has a jump of size J > 0 at u_J and liminf_{u↓u_J}ρ(u) > 0, then (5.3) is strict.

*Proof.* If K_ω has no interior points, then it lies in the line r = 0, because it contains (0,0) and (1,0); so ρ(u) = 0 for |u| < π/2 and the integral is 0. Let K_ω have interior points, and let first w be continuous. Consider in K_ω the vector field Z(x) = w(u)(h_σ−y)^+(x−e), where x = (s,r), e = (1,0), u is the polar angle of x (s = |x|sin u, r = |x|cos u) and y = σs+τr. The outward flux of r^mZ through ∂K_ω is nonnegative: on ∂K_ω∩{r > 0} we have ⟨x−e,ν⟩ ≥ 0 because e ∈ K_ω and K_ω is convex; on the line r = 0 the r-component of x−e is 0. Near the origin Z is bounded, so a small half-disc about 0 can be removed with an error that tends to 0. Hence ∫_{K_ω}r^{−m}div(r^mZ)·r^m ds dr ≥ 0. For Z = φ·(x−e) we have r^{−m}div(r^mZ) = 2φ+mφ+⟨∇φ,x−e⟩ = dφ+⟨∇φ,x−e⟩. In {y < h_σ} we have φ = w(h_σ−y), ⟨∇y,x−e⟩ = y−σ, ⟨∇w,x⟩ = 0 and ⟨∇w,e⟩ = w'(u)∂u/∂s = w'(u)cos u/|x|. So the weighted divergence is
d·w(h_σ−y)−w(y−σ)−(h_σ−y)w'cos u/|x| = (d+1)w(c−y)−(h_σ−y)w'cos u/|x|
by (5.1); it is 0 in {y > h_σ}. In polar coordinates r^m ds dr = ρ^{m+1}cos^mu dρ du = ρ^{d−1}cos^mu dρ du, and
∫_0^{ρ*}(d+1)(c−ρY)ρ^{d−1}dρ = −h_u(ρ*),  ∫_0^{ρ*}(h_σ−ρY)ρ^{d−2}dρ = 𝒜_u(ρ*).
This is (5.3). If w has upward jumps at u_J, replace w on [u_J,u_J+ε] by the linear interpolation between w(u_J−) and w(u_J+ε), and let ε → 0. The integral of the terms with w' over [u_J,u_J+ε] is at least (J+o(1))·inf 𝒜_u(ρ*)cos^{m+1}u ≥ 0, where the infimum is over (u_J,u_J+ε). So (5.3) holds, and the left side is at most −J cos^{m+1}u_J·liminf_{u↓u_J}𝒜_u(ρ*(ρ(u))). ∎

## 6. Ray conditions

Write F(u,ρ) = F_e(θ_u,ρ), and for a weight w as in Lemma 2
Φ_u(ρ) = w(u)h_u(ρ*)+cos u·w'(u)𝒜_u(ρ*),  ρ* = ρ*(ρ).
If F(u,ρ) ≤ Φ_u(ρ) for almost all u and all ρ ∈ [0,1], then Lemma 2 gives ∫F(u,ρ(u))cos^mu du ≤ 0. Let
(6.1)  𝒦 = 𝒦(σ) = sup_{0<y<η} y(η−y)/(h_σ/(d−1)−y/d) = d²(√α−√(α−η/d))²,  α = h_σ/(d−1).
(The closed form: substitute t = α−y/d; the function becomes d[2dα−η−dα(α−η/d)/t−dt], which is maximal at t = √(α(α−η/d)) ∈ (α−η/d,α). Here α > η/d because h_σ > η−η/d, as σ < η.)

**Lemma 3.** Let u be a point where w is differentiable, w = w(u) ≥ 0, w' = w'(u) ≥ 0, and put f = 1−kσ > 0. Then F(u,ρ) ≤ Φ_u(ρ) for all ρ ∈ [0,1] in each of the following cases.
(a) Y ≤ η, Y ≤ h_σ and w ≤ W.
(b) h_σ < Y ≤ η, and there is a number W_* with w ≤ W_* ≤ W and Φ_u(1) ≥ W_*(Y−η).
(b') Y ≤ η and w = w' = 0.
(c) Y > η, (c1) Φ_u(1) ≥ f(Y−η), and (c2) (w−W)^+𝒦 ≤ Y cos u·w'.
The same holds with h_θ in place of F_e, if W is replaced by 1 and f by 1; then w ≤ 1 implies (c2).

*Proof.* (a) Here ρ* = ρ, h_u(ρ) ≤ 0 and Φ−F = (w−W)h_u(ρ)+cos u·w'𝒜_u(ρ) ≥ 0.
(b) For ρ ≤ h_σ/Y as in (a). For ρ ≥ h_σ/Y (≥ c/Y) the function h_u is nondecreasing on [h_σ/Y,1], so F = Wh_u(ρ) ≤ W_*h_u(ρ) ≤ W_*(Y−η) ≤ Φ_u(1) = Φ_u(ρ).
(b') F = Wh_u ≤ 0 = Φ.
(c) *Range ρ ≤ c/Y.* Since c < h_σ, ρ* = ρ, and with y = ρY ∈ (0,c]: |h_u(ρ)| = ρ^d(η−y) and 𝒜_u(ρ) = ρ^{d−1}(h_σ/(d−1)−y/d), so |h_u(ρ)| ≤ (𝒦/Y)𝒜_u(ρ). Hence Φ−F = −(w−W)|h_u|+cos u·w'𝒜_u ≥ 0 by (c2).
*Range c/Y ≤ ρ ≤ min(1,h_σ/Y).* There F = Wh_min+A·(h_u(ρ)−h_min) with a constant A, because F is affine in h_u. Further 𝒜_u'(ρ) = ρ^{d−2}(h_σ−ρY). So by (3.3)
∂_ρ(Φ−F) = h_u'(ρ)·[ w−A+cos u·w'·(h_σ−ρY)/((d+1)ρ(ρY−c)) ].
The quotient (h_σ−ρY)/(ρ(ρY−c)) decreases in ρ and h_u' ≥ 0. So ∂_ρ(Φ−F) changes its sign at most once, from + to −, and Φ−F is at least the minimum of its values at the two end points. At ρ = c/Y it is ≥ 0 by the first range. At the right end point ρ_1 = min(1,h_σ/Y): Φ_u(ρ_1) = Φ_u(1) ≥ f(Y−η) = F(u,1) by (c1), and F(u,1) ≥ F(u,ρ_1) because A ≥ 0 (F(u,1) = f(Y−η) > 0 ≥ Wh_min).
*Range ρ ≥ h_σ/Y* (if h_σ < Y). Φ_u(ρ) = Φ_u(1) ≥ f(Y−η) = F(u,1) ≥ F(u,ρ).
For h_θ in place of F_e the same proof applies: h_θ = 1·h_θ is affine in h_θ with the values h_min, Y−η. ∎

*Remark.* Φ_u(1) equals w(Y−η)+cos u·w'(h_σ/(d−1)−Y/d) if Y ≤ h_σ, and
(6.2)  Φ_u(1) = −w(σ/d)(h_σ/Y)^d+cos u·w'·h_σ^d/(d(d−1)Y^{d−1}) if Y ≥ h_σ,
because h_u(h_σ/Y) = (h_σ/Y)^d(h_σ−η) and h_σ−η = −σ/d.

## 7. The weights

Fix ω. *Trivial half-planes.* If τ ≤ 0 or a ≤ η, then Y(u) ≤ η for all |u| < π/2 (if τ ≤ 0, then Y ≤ |σ| < η). So F = Wh_u ≤ 0, and h_u ≤ 0, and no weight is needed.

From now on τ > 0 and a > η. Put ϑ = arccos(η/a), u_1 = u_0−ϑ, u_2 = u_0+ϑ. Then Y > η exactly on (u_1,u_2), and −π/2 < u_1, u_2 < π/2, because cos ϑ = η/a > |σ|/a = |sin u_0|. If a ≥ h_σ put ϑ' = arccos(h_σ/a) and u_1' = u_0−ϑ', u_2' = u_0+ϑ'; they lie in (−π/2,π/2), because h_σ > |σ|. Put W_* = W(u_2). Since Y'cos u+Y sin u = σ,
(7.1)  (log(Y/cos u))' = σ/(Y cos u)  where Y > 0.

**Case A: 0 ≤ σ < 1/k.** Here h_σ ≤ η and f = 1−kσ ∈ (0,1]. Let u_R = u_2' ≥ u_2 (so Y(u_R) = h_σ). Define
* w = 0 on (−π/2,u_1];
* w = w_A(u) = (Y/cos u)^{d−1}(d(d−1)/h_σ^d)·f·∫_{u_1}^u(Y−η)cos^m on (u_1,u_2);
* w = W_*z(u) on (u_2,u_R), z(u) = (Y/cos u)^{d−1}[ (cos u_R/h_σ)^{d−1}+(d(d−1)/h_σ^d)∫_u^{u_R}(η−Y)cos^m ];
* w = W_* on [u_R,π/2).

By (7.1), cos u·w_A' = (d(d−1)/h_σ^d)Y^{d−1}f(Y−η)+(d−1)σw_A/Y ≥ 0 and cos u·z' = (d(d−1)/h_σ^d)Y^{d−1}(Y−η)+(d−1)σz/Y. By (6.2) this means
(7.2)  Φ_u(1) = f(Y−η) on (u_1,u_2),  Φ_u(1) = W_*(Y−η) on (u_2,u_R).

**Lemma 4.** 0 < z ≤ 1 and z' ≥ 0 on (u_2,u_R), and z(u_R) = 1.

*Proof.* z(u_R) = 1 and z > 0 are clear. If σ = 0 the interval is empty. Let σ > 0 and ξ = Y−h_σ ∈ [0,σ/d]; ξ decreases in u. Then Y−η = ξ−σ/d and cos u·z'·h_σ^d/(d(d−1)Y^{d−1}) = (Y−η)+z(σ/d)(h_σ/Y)^d = (σ/d)(h_σ/Y)^d(z−z*), z* = (1−dξ/σ)(1+ξ/h_σ)^d. As a function of ξ ∈ [0,σ/d), z* is strictly decreasing, because (log z*)' = −(d/σ)/(1−dξ/σ)+d/(h_σ+ξ) < 0 (as h_σ > σ). So z* is strictly increasing in u, and z*(u_R) = 1 = z(u_R). Since z'(u_R) = 0 < (z*)'(u_R), z > z* on some interval (u_R−ε,u_R). If z = z* at some point to the left, take the largest such point u_x < u_R; there z' = 0 < (z*)', so z < z* on the right of u_x, a contradiction. So z > z* and z' > 0 on (u_2,u_R). ∎

So w is nonnegative, nondecreasing and continuous except at u_2. Conditions to be verified:
(A1) w_A(u_2) < W_*z(u_2); equivalently f𝒢 < W_*Λ, where 𝒢 = ∫_{u_1}^{u_2}(Y−η)cos^m and Λ = cos^{d−1}u_R·h_σ/(d(d−1))+∫_{u_2}^{u_R}(η−Y)cos^m;
(A2) (w_A−W)^+𝒦 ≤ Y cos u·w_A' on (u_1,u_2).
If they hold, then F ≤ Φ on all rays: Lemma 3 (b') for u < u_1; (c) on (u_1,u_2); (b) on (u_2,u_R), since W_*z ≤ W_* ≤ W by Lemma 1; (a) for u > u_R, where Y ≤ h_σ ≤ η.

**Case B: −σ_1 ≤ σ < 0.** Write ς = −σ. Here h_σ = η+ς/d > η and f = 1+kς > 1.

*Edges.* Let (u_s,u_t) be an interval on which η < Y ≤ h_σ, and let 0 ≤ w_s ≤ f. Put
(7.3)  w(u) = f−(f−w_s)e^{−I(u)},  I(u) = (d(d−1)/h_σ)∫_{u_s}^u((Y−η)/cos).
Then w_s ≤ w ≤ f, cos u·w' = (d(d−1)/h_σ)(f−w)(Y−η) ≥ 0. Since h_σ/(d−1)−Y/d ≥ h_σ/(d(d−1)), the remark in Section 6 gives Φ_u(1) ≥ w(Y−η)+(f−w)(Y−η) = f(Y−η).

*If a ≤ h_σ:* w = 0 on (−π/2,u_1], (7.3) with u_s = u_1, w_s = 0 on (u_1,u_2), w = W_* on [u_2,π/2).

*If a > h_σ:* w = 0 on (−π/2,u_1]; (7.3) with w_s = 0 on the left edge (u_1,u_1'). For u ∈ [u_1',u_2'] put
(7.4)  w_I(u) = (Y/cos u)^{d−1}[ w(u_1')(cos u_1'/h_σ)^{d−1}+(d(d−1)/h_σ^d)·f·∫_{u_1'}^u(Y−η)cos^m ].
Then w_I(u_1') = w(u_1') and cos u·w_I' = (d(d−1)/h_σ^d)Y^{d−1}f(Y−η)−(d−1)ςw_I/Y, so by (6.2) Φ_u(1) = f(Y−η) for w = w_I. Moreover
(7.5)  w_I' ≥ 0 ⟺ w_I ≤ ŵ,  ŵ(u) = (df/(ςh_σ^d))Y^d(Y−η).
ŵ increases on [u_1',u_0], decreases on [u_0,u_2'], and ŵ(u_1') = ŵ(u_2') = f.

**Lemma 5.** There is u_m ∈ [u_0,u_2'] such that w_I ≤ ŵ, w_I' ≥ 0 on [u_1',u_m] and w_I > ŵ on (u_m,u_2']. We have u_m = u_2' if and only if w_I(u_2') ≤ f. If u_m < u_2', then w_I(u_m) = ŵ(u_m) ≥ f.

*Proof.* Let D = w_I−ŵ. D(u_1') = w(u_1')−f < 0. At a first zero of D in (u_1',u_0) we would have D' ≥ 0, but D' = −ŵ' < 0 there by (7.5). So D < 0 on [u_1',u_0) and D(u_0) ≤ 0. If u ∈ (u_0,u_2'] and D(u) ≤ 0, then D'(u) = w_I'−ŵ' > 0. Hence D cannot return to values ≤ 0 after it has been positive, and {D ≤ 0} is an interval [u_1',u_m] with u_m ≥ u_0. The remaining statements follow from ŵ(u_2') = f and the monotonicity of ŵ. ∎

Put w_m = w_I(u_m), and
* w = w_I on [u_1',u_m], w = w_m on [u_m,u_2']. If u_m < u_2', then on [u_m,u_2'] we have w_m = ŵ(u_m) ≥ ŵ(u), and by (6.2) Φ_u(1) = w_m(ς/d)(h_σ/Y)^d ≥ f(Y−η);
* on the right edge (u_2',u_2): if w_m ≥ f, then w = w_m, and Φ_u(1) = w_m(Y−η) ≥ f(Y−η); if w_m < f (so u_m = u_2'), then (7.3) with u_s = u_2', w_s = w_m;
* w = W_* on [u_2,π/2).

Again w is nonnegative, nondecreasing on (−π/2,u_2), and continuous except at u_2, and (c1) holds on (u_1,u_2). Conditions to be verified:
(B1) w(u_2−) < W_*;
(B2) (w−W)^+𝒦 ≤ Y cos u·w' for almost all u ∈ (u_1,u_2).
Then F ≤ Φ on all rays: (b') for u < u_1, (c) on (u_1,u_2), (a) for u > u_2 (there Y ≤ η < h_σ and w = W_* ≤ W).

*Simplification.* It is enough to verify (B2) for w_I on all of [u_1',u_2'], for the left edge, and, if w_I(u_2') ≤ f, for the right edge, together with (B1) in this last case. Indeed, let u_m < u_2'. Then w_I'(u_m) = 0, and (B2) at u_m gives w_m ≤ W(u_m). By Lemma 1, w = w_m ≤ W(u) for u ≥ u_m, and w(u_2−) = w_m ≤ W(u_m) < W(u_2) if a < 1.

**Case C: −δ < σ ≤ −σ_1, for the functional h_θ (part (ii)).** Use the weight of Case B with f = 1 and with W and W_* replaced by 1. If a ≤ h_σ, then w < 1 on (u_1,u_2) by (7.3), and there is nothing to verify. If a > h_σ, the condition is
(C1) w_I < 1 on [u_1',u_2'].
Then u_m = u_2' (otherwise w_I(u_m) ≥ f = 1), and by (7.3) w(u_2−) < 1. So w ≤ 1 everywhere, with a jump upwards at u_2, and h_u ≤ Φ_u on all rays by the last statement of Lemma 3.

## 8. Proof of Proposition A from the conditions

**Lemma 6.** Let −δ < σ < 1/k, and assume that the conditions (A1), (A2), or (B1), (B2), or (C1), whichever apply to σ, hold for all a ∈ (η,1). Then Proposition A holds for all K and e with ⟨e,v⟩ = σ.

*Proof.* The set of ω ∈ S∩e^⊥ with a = 1 has measure 0: then v = σe+τω, and σ² < 1, so ω is determined by v up to the sign (d ≥ 3). For all other ω we show
(8.1)  ∫F(u,ρ(u))cos^mu du ≤ 0, with strict inequality if K_ω has interior points
(with h_u in place of F in Case C). K has interior points, so K_ω has interior points for a set of ω of positive measure, and Proposition A follows by integration over ω.
*Trivial half-planes.* F = Wh_u ≤ 0 and W > 0 by Lemma 1. If K_ω has interior points, then ρ(u) > 0 on an interval of u, and h_u(ρ(u)) < 0 for almost all of these u. *Other half-planes.* F ≤ Φ and Lemma 2 give "≤". Let K_ω have interior points. If ρ(u_2) > 0, then K_ω contains the triangle with the vertices 0, ρ(u_2)θ_{u_2} and (1,0), so liminf_{u↓u_2}ρ(u) > 0, and since w has an upward jump at u_2, Lemma 2 gives strict inequality. If ρ(u_2) = 0, then ρ(u) = 0 for all u ≤ u_2: otherwise the triangle with the vertices 0, ρ(u)θ_u, (1,0) would contain a point ≠ 0 in the direction u_2. So only rays with u > u_2 contribute; there Y < η and F = Wh_u < 0 if ρ(u) > 0, and ρ(u) > 0 on an interval. ∎

It remains to verify (A1), (A2) for 0 ≤ σ < 1/k, (B1), (B2) for −σ_1 ≤ σ < 0 and (C1) for −δ < σ ≤ −σ_1, always for η < a < 1. (The case σ ≥ 1/k and the case σ ≤ −δ were treated in Section 4.)

## 9. The neighbourhood of the equality case

For σ = 0, a = 1 we have f = 1, W_* = 2, 𝒢 = 2N and Λ = N by (3.2), so (A1) becomes an equality (this is the figure of Section 11). Near this point (A1) and (B1) follow from derivatives. Let s_0 = 0.05 for d ≤ 8 and s_0 = 0.03 for d = 9, a_0 = √(1−κ²/50), and
𝒩 = {(σ,a): |σ| ≤ s_0, a_0 ≤ a ≤ 1}.
Let Y_c = cos(0.6θ_0), so η < Y_c < a_0, u_c = u_0+arccos(Y_c/a) and W_c = W(u_c). Then u_0 < u_c < u_2, and W ≥ W_c on [u_c,π/2) by Lemma 1. In 𝒩 we have a > h_σ.

*For σ ≥ 0* let M_A(σ,a) = (W_cΛ−f𝒢)/N.
*For σ = −ς ≤ 0* let K_c = W_cς/(df), Y_0 = η+K_c, Y_{i+1} = η+K_c(h_σ/Y_i)^d for i = 0,1,2, u_a = u_0+arccos(Y_3/a), and M_B(σ,a) = W_c(Y_3/Y_2)^d−w_I(u_a), with w_I from (7.4).

These are explicit analytic functions in a neighbourhood of 𝒩∩{±σ ≥ 0}. The program `oc_near.py` verifies in ball arithmetic:
(I.1) ∂_aM_A < 0 on 𝒩∩{σ ≥ 0};  (I.2) ∂_σ²M_A(σ,1) > 0 for 0 ≤ σ ≤ s_0;
(I.3) ∂_aM_B < 0 on 𝒩∩{σ ≤ 0};  (I.4) ∂_σ²M_B(σ,1) > 0 for −s_0 ≤ σ ≤ 0;
(I.5) f < W_c, f < W_c(h_σ/Y_2)^d and Y_3 < Y_c on 𝒩∩{σ ≤ 0}.

**Lemma 7.** M_A and M_B vanish at (0,1) together with their first derivatives in σ. Consequently M_A > 0 on 𝒩∩{σ ≥ 0, a < 1} and M_B > 0 on 𝒩∩{σ ≤ 0, a < 1}.

*Proof.* Let a = 1. Then Y = cos(u−u_0), sin u−σY = cos u_0 sin(u−u_0), so W = 1+√(1−σ²) for u > u_0; hence W_c = 2+O(σ²). By the substitution u → −u, 𝒢(σ,1) is even in σ, so 𝒢(σ,1) = 2N+O(σ²).
*M_A.* u_0 = σ+O(σ³), u_R = u_0+arccos(η−σ/d) = θ_0+σ+σ/(dκ)+O(σ²), cos u_R = η−κσ−σ/d+O(σ²). So cos^{d−1}u_R·h_σ = η^d−η^{d−1}σ[(d−1)(κ+1/d)+1/d]+O(σ²) = η^d(1−kσ)+O(σ²) by (3.1). The integral in Λ is O(σ²), because its interval and its integrand are O(σ). So Λ = N(1−kσ)+O(σ²) and W_cΛ−f𝒢 = 2N(1−kσ)−(1−kσ)2N+O(σ²) = O(σ²).
*M_B.* K_c = 2ς/d+O(ς²), Y_i = η+O(ς), and Y_3−Y_2 = K_c[(h_σ/Y_2)^d−(h_σ/Y_1)^d] = O(ς²). So the first term of M_B is 2+O(ς²). In (7.4): w(u_1') = O(ς²) and ∫_{u_1'}^{u_a}(Y−η)cos^m = 𝒢(−ς,1)+O(ς²) = 2N+O(ς²), because the omitted intervals and the integrand there are O(ς). Further Y_3 = η+2ς/d+O(ς²), u_a = −ς+θ_0−2ς/(dκ)+O(ς²), cos u_a = η+κς+2ς/d+O(ς²), Y_3/cos u_a = 1−κς/η+O(ς²); d(d−1)/h_σ^d = N^{-1}(1+ς/(dη))^{−d} = N^{-1}(1−ς/η)+O(ς²); f = 1+kς. So w_I(u_a) = 2(1−(d−1)κς/η)(1−ς/η)(1+kς)+O(ς²) = 2+2ς(k−((d−1)κ+1)/η)+O(ς²) = 2+O(ς²) by (3.1).
The last statement: by Taylor's formula and (I.2), (I.4) M_A(σ,1) ≥ 0 and M_B(σ,1) ≥ 0 in the ranges considered; by (I.1), (I.3) the values for a < 1 are strictly larger. ∎

**Lemma 8.** Let (σ,a) ∈ 𝒩, a < 1. If σ ≥ 0, then (A1) holds, and (A2) holds for u_c ≤ u < u_2. If σ < 0, then (B1) holds, and (B2) holds for u_c ≤ u < u_2.

*Proof.* σ ≥ 0: M_A > 0 means f𝒢 < W_cΛ, that is w_A(u_2) < W_cz(u_2) ≤ W_*z(u_2). For u ∈ [u_c,u_2): w_A(u) ≤ w_A(u_2) < W_c ≤ W(u) because w_A is nondecreasing and z ≤ 1.
σ < 0: the map T(Y) = η+K_c(h_σ/Y)^d is decreasing. f < W_c gives K_c > ς/d, so Y_0 > h_σ and Y_1 = T(Y_0) < Y_0; hence Y_2 = T(Y_1) > Y_1 and Y_3 = T(Y_2) < T(Y_1) = Y_2. The second inequality of (I.5) gives Y_3−η > ς/d, that is Y_3 > h_σ. With Y_3 < Y_c we get u_c < u_a < u_2'. By (7.5) and the definition of Y_3, ŵ(u_a) = (df/(ςh_σ^d))Y_3^dK_c(h_σ/Y_2)^d = W_c(Y_3/Y_2)^d < W_c. So M_B > 0 means w_I(u_a) < ŵ(u_a), hence u_a < u_m by Lemma 5. So w = w_I ≤ w_I(u_a) < W_c on [u_1',u_a]; on [u_a,u_m] w = w_I ≤ ŵ ≤ ŵ(u_a) < W_c, since ŵ decreases; on [u_m,u_2'] w = w_m < W_c; on the right edge w = w_m < W_c or w < f < W_c. Since W_c ≤ W(u) for u ≥ u_c and W_c ≤ W_*, both statements follow. ∎

What remains in 𝒩 are (A2) and (B2) for u_1 < u < u_c. They are verified directly (parts NP+ and NP− below).

## 10. The computation

*Arithmetic.* Ball arithmetic with 80 bits (library Arb, called through python-flint 0.9.0). Every inequality is decided for complete parameter boxes; a box is accepted only if the inequality holds for the balls. θ_0 is enclosed by bisection for the increasing function E of Lemma 0.

*`oc_near.py`.* σ-range divided into 1000 intervals, a-range [a_0,1] into 4. Derivatives are computed by power series arithmetic whose constant term is the ball of the interval; so the coefficients enclose the derivatives at all points of the interval. Results (lower bounds of ½∂_σ² in (I.2), (I.4), upper bounds in (I.1), (I.3)):

| d | (I.1) | (I.2) | (I.3) | (I.4) |
|---|---|---|---|---|
| 3 | −9.40 | 2.76 | −9.83 | .599 |
| 4 | −13.16 | 3.51 | −13.89 | .805 |
| 5 | −16.59 | 4.16 | −17.79 | .841 |
| 6 | −19.62 | 4.72 | −21.45 | .745 |
| 7 | −22.15 | 5.21 | −24.81 | .532 |
| 8 | −24.13 | 5.64 | −27.80 | .210 |
| 9 (s_0 = .03) | −28.13 | 6.20 | −32.53 | 1.020 |

*`oc_far.py`.* The parameter ranges are covered as follows (ϑ = arccos(η/a), so a = η/cos ϑ).

| part | condition | range |
|---|---|---|
| P | (A1), (A2) | 0 ≤ σ ≤ 1/k, 0 ≤ ϑ ≤ θ_0, outside 𝒩 |
| NE | (B1), (B2), a ≤ h_σ | 0 ≤ ς ≤ σ_1, η ≤ a ≤ min(h_σ,1) |
| NI | (B1), (B2), a ≥ h_σ | 0 ≤ ς ≤ σ_1, a = h_σ+(1−h_σ)ζ, 0 ≤ ζ ≤ 1, outside 𝒩 |
| PL | (C1), a ≥ h_σ | σ_1 ≤ ς ≤ δ, a = h_σ+(1−h_σ)ζ, 0 ≤ ζ ≤ 1 |
| NP+, NP− | (A2), (B2) for u_1 < u ≤ u_c | 𝒩∩{σ ≥ 0}, 𝒩∩{σ ≤ 0} |

The corners of the boxes are floating-point numbers; the ranges are enlarged by 10^{-12}, so that neighbouring ranges overlap. Boxes are bisected until everything is verified. In a box, (A1) or (B1) is checked once. For (A2), (B2), (C1) the u-interval is divided into cells [u',u''] (adaptive bisection), and for each cell one of the following sufficient inequalities is checked, for all u in the cell. Here W ≥ W(u') by Lemma 1, integrals are taken from closed antiderivatives of (Y−η)cos^m and (Y−η)/cos (a difference P(b)−P(a) for end points a, b that are known only as balls is evaluated at the mid points, and the error is bounded by the mean value theorem), and "left half" means u ≤ u_0, where Y increases.
* (A2): (1) left half: (u−u_1)C^m𝒦 ≤ Y cos^{d−1}u with C = max_{[u_1,u]}cos. This suffices because ∫_{u_1}^u(Y−η)cos^m ≤ (Y−η)(u−u_1)C^m and cos u·w_A' ≥ (d(d−1)/h_σ^d)Y^{d−1}f(Y−η). (2) w_A(u'') ≤ W(u'). (3) 𝒦∫_{u_1}^{u''}(Y−η)cos^m ≤ Y(Y−η)cos^{d−1}u. (4) (w_A(u'')−W(u'))𝒦 ≤ (d(d−1)/h_σ^d)Y^df(Y−η)+(d−1)σw_A(u').
* (B2) for w_I: let w̄ be the product of the value of (Y/cos u)^{d−1} = (τ+σ tan u)^{d−1} at u' and of the bracket in (7.4) at u''; w_I ≤ w̄ in the cell, since the first factor decreases and the second increases. Let ξ = (d(d−1)/h_σ^d)Y^{d−1}f(Y−η)−(d−1)ςw̄/Y ≤ cos u·w_I'. (1) w̄ ≤ W(u'). (2) w̄𝒦 ≤ Yξ. (3) left half: with C = min(cos u_1,cos u) and b = (d(d−1)/h_σ)max(1,Y/h_σ)^{d−1}f(u−u_1)/C we have w_I ≤ b(Y−η), and b𝒦 ≤ Yf·d(d−1)/h_σ−(d−1)ςb suffices. (4) (w̄−W(u'))𝒦 ≤ Yξ.
* (B2) on the edges, w̄ the value of (7.3) at u'': (1) w̄ ≤ W(u'). (2) left edge, left half: f(u−u_1)𝒦 ≤ CY(f−w̄). (3) (w̄−W(u'))𝒦 ≤ (d(d−1)/h_σ)(f−w̄)(Y−η)Y. In NI the right edge is accepted at once if f ≤ W(u_2') (if w_I(u_2') ≤ f, then w ≤ f ≤ W on the right edge, and f ≤ W(u_2') < W_* for a < 1 gives (B1)); otherwise it is treated with w_s = min(w_I(u_2'),f), which is correct if w_I(u_2') ≤ f; if w_I(u_2') > f there is nothing to check (Simplification in Section 7).
* (C1): w̄ < 1.

*Results.* All parts are verified for d = 3, …, 9 (`code_A/oc_near_output.txt`, `code_A/oc_far_output.txt`; numbers of boxes for d = 3: P 566, NE 70, NI 26716, PL 3682, NP+ 4, NP− 4; for d = 9: 676, 76, 30654, 4608, 4, 10). The whole computation takes about three minutes on one processor. To repeat it, run in `code_A/`:

    python3 oc_near.py 3,4,5,6,7,8 ; python3 oc_near.py 9 0.03 0.02 0.6 1000 4
    python3 oc_far.py 3,4,5,6,7,8  ; python3 oc_far.py 9 0.27 0.03 0.02 0.6

The arguments are d, (for `oc_far.py`) σ_1, then s_0, the number 0.02 in a_0² = 1−0.02κ², the number 0.6 in Y_c = cos(0.6θ_0). A run prints FAILED if some box cannot be verified.

*End of the proof of the inequality.* Sections 9 and 10 give all conditions of Lemma 6. So Proposition A holds, and with Section 4 the inequality |g−o| < c_dR. ∎

## 11. The constant is optimal (every d ≥ 3)

(Known from the target `centroid-circumcentre`; a short proof with the present notation.) Let Q = conv({(1,0),(−1,0)}∪{(s,r): s²+r² ≤ 1, r ≥ η}) ⊂ R×[0,∞), and for 0 < ε < 1
K_ε = {(s,r,z) ∈ R×R×R^{d−2}: (s,r) ∈ Q, |z| ≤ εr, s²+r²+|z|² ≤ 1}.
K_ε is convex, it lies in B and contains the points (±1,0,0); so o = 0 and R = 1. Put z = εz'. As ε → 0, the r-coordinate of the centroid of K_ε tends to ∫_Qr·r^m ds dr/∫_Qr^m ds dr. This limit is c_d: Q consists of the sector {r ≥ η|x|}∩{|x| ≤ 1} and two triangles congruent to T with the vertices (0,0), (κ,η), (1,0). In polar coordinates (3.3), (3.2) give (d+1)∫_{sector}(r−c)r^m = 2∫_0^{θ_0}(cos φ−η)cos^mφ dφ = 2N. The section of T at the height r has length 1−r/η, so ∫_Tr^j = η^{j+1}/((j+1)(j+2)) and
(d+1)∫_T(r−c)r^m = η^d/d−(d+1)cη^{d−1}/(d(d−1)) = η^d/d−η^d/(d−1) = −N.
The sum over the sector and the two triangles is 0. Hence |g(K_ε)−o| → c_d. ∎

This completes the proof of Theorem 4.

## 12. Independent numerical checks (not used in the proof)

1. `check_rays_ode.py` computes the smallest admissible weight by the Runge–Kutta method directly from Φ_u(1) = f(Y−η), without the closed forms of Section 7. On a grid of (σ,a) the difference (allowed value at u_2)−w(u_2) is 0 at (0,1) and positive elsewhere. The largest value of (w−W)|h_u(ρ)|/(cos u·w'𝒜_u(ρ)) (it must be < 1) is .272, .416, .551, .679, .801, .919, .946 for d = 3, …, 9.
2. `check_one_contact.py`: random and locally optimized convex polytopes in R³ with 0, e ∈ K. Neither integral of Proposition A was positive; for bodies near the extremal ones the first integral is close to 0.
3. `check_chain.py` (output `check_chain_output.txt`): for 1500 random (d,σ,a), 3 ≤ d ≤ 9, the weight w is built from the closed formulas of Section 7, and F ≤ Φ is tested on a grid of all rays and all ρ ∈ [0,1]: min(Φ−F) = 0 up to 10^{-15}. For 9000 random convex polygons K_ω the flux inequality (5.3) with the jump term holds up to quadrature errors (the largest positive value decreases by the factor 16 if the grid is refined by the factor 4), and ∫F cos^m < 0.
4. The table of Section 1 agrees with the sheet (c_3 = 0.59708…, c_4 = 0.68964…, c_5 = 0.74812…).

## 13. What stays open, and simple consequences

*Item (1) for d ≥ 10.* The proof uses the dimension only through the conditions (A1)–(C1). For d = 10 the weight of Section 7 just fails: near a = 1 condition (B2) needs ς < 0.22 and condition (C1) needs ς > 0.235. For d = 12, …, 16 the quotient of Section 12, 1. is larger than 1 already at (σ,a) = (0,1) (1.016 for d = 12). So this choice of w and of F_e is not good enough for large d. We have no example against |g−o| ≤ c_dR in any dimension.

*Item (2), consequences that are not sharp.* Let 3 ≤ d ≤ 9.
(a) By Jung's inequality R ≤ √(d/(2d+2))·diam K, so |g−o| < c_d√(d/(2d+2))·diam K; for d = 3 the constant is 0.3657. The bodies K_ε show that the best constant is at least c_d/2 (0.2985 for d = 3). In the plane the best constant is c_2/2 = 0.21394 (Eggleston). It is natural to ask whether it is c_d/2 for all d; we have no proof.
(b) |g−o| < (c_d/(2γ_d))·w̄(K), where w̄ is the mean width and γ_d the mean width of a segment of length 1. Indeed, for a unit vector u let t_j = ⟨p_j,u⟩ and let Λ_+ be the sum of the λ_j with t_j > 0. Since Σλ_jt_j = 0, w_K(u) ≥ max t_j−min t_j ≥ ½Σλ_j|t_j|·(1/Λ_++1/(1−Λ_+)) ≥ 2Σλ_j|t_j| (if not all t_j are 0), and the mean over u gives w̄(K) ≥ 2γ_dR.

*Item (3)* (boundary centroid with the incentre and with the circumcentre) stays open. Numerical experiments with random polytopes gave no value of |⟨c(∂K)−i,u⟩|/w_K(u) above (d−1)/d for d = 2, 3 (largest values .46 and .59).

## 14. Match with the question

The printed sources ask for one pair: Problem A25 of Croft–Falconer–Guy asks how far apart the centroids of a body and of its boundary can be, relative to a natural linear size. The concluding remarks of Nazarov–Ryabogin–Yaskin (2025) mention "other pairs of distinguished points and other notions of linear size", and name one further pair: the centroid and the circumcentre, in the plane, relative to the diameter (Eggleston) and to the circumradius (Scott). Theorem 4 is the analogue of the second of these results in dimensions 3 to 9. The incentre and the Steiner point are not named in the sources; they come from the restatement on the sheet and from the project.

After part 1 and part 2 the open items of the sheet are: item (1) for d ≥ 10 only; items (2), (3), (4) unchanged.

## 15. Literature and novelty

d = 2: Dutkevich 1976, Scott 1989 (circumradius), Eggleston 1969 (diameter), as quoted on the sheet. For d ≥ 3 we know no result on the pair (centroid, circumcentre) except those of the target `centroid-circumcentre`: the sharp constant for bodies with a half-turn symmetry or with two antipodal contact points, and √((d−1)/(d+1)) for all bodies. Theorem 4 is new as far as we can tell. The method (a functional that is affine in the contact point; the divergence theorem with a weight that depends on the angle only) is also not taken from a source that we know.

## 16. Where an auditor should attack

1. Section 4: (4.1) must be affine in e with coefficients that do not depend on e, and (4.2) uses Σλ_jp_j = 0 twice (for χ and for σ). Part (ii) is used for one contact point only and needs no sum.
2. Lemma 2: the sign of the flux, the boundary part on the line r = 0, the point 0, the jump.
3. Lemma 3 (c): the monotonicity of the quotient, the value of Φ_u at ρ_1, and that ρ* is constant for ρ ≥ h_σ/Y.
4. Section 7: the closed forms against (7.2); Lemma 5; the constant piece on [u_m,u_2'].
5. Lemma 7: the two first-order cancellations. They hold only for the value (3.1) of k.
6. Section 10: that the parts cover −σ_1 ≤ σ ≤ 1/k and −δ ≤ σ ≤ −σ_1 with all a ∈ [η,1]; the sufficient inequalities for cells; the code. A second implementation, for example with interval arithmetic in another language, would be the best test.

## 17. Proposed sheet text (LaTeX)

After Theorem `t:anti`:

```latex
\begin{theorem}[centroid and circumcentre, dimensions $3$ to $9$]\label{t:gall}
Let $3\le d\le9$. Then $|g-o|<c_dR$ for every convex body $K\subset\R^d$. The constant $c_d$ is sharp.
\end{theorem}
\noindent So $G_d=c_d$ for $3\le d\le9$, for instance $G_3=0.59708\ldots$; no symmetry is assumed. The proof is computer-assisted: some inequalities between explicit
elementary functions of three real variables were verified in ball arithmetic.

\smallskip\noindent\emph{Idea of the proof.} Let $o=0$, $R=1$, let $v$ be a unit vector, and let $p_j\in K$, $|p_j|=1$, $\lambda_j>0$, $\sum\lambda_j=1$, $\sum\lambda_jp_j=0$. With $\eta=\frac{d+1}dc_d$
and the radial function $\rho_K$ we have $(d+1)\int_K(\ip xv-c_d)\,dx=\int_{S^{d-1}}h_\theta(\rho_K(\theta))\,d\theta$, where $h_\theta(\rho)=\rho^d(\rho\ip\theta v-\eta)$. We write
$h_\theta=\sum\lambda_jF_{p_j}(\theta,\cdot)$ with explicit functions $F_e$ that are affine in $e$, and show that $\int F_e(\theta,\rho_K(\theta))\,d\theta<0$ for every single contact point $e$
with $\ip ev\ge-\sigma_1$ (if some $\ip{p_j}v\le-\sigma_1$, then $\int h_\theta(\rho_K)\,d\theta<0$ follows from this one point). For this we integrate over the half-planes bounded by the line $\R e$. In a
half-plane let $u$ be the polar angle and $\sigma=\ip ev$. The field $w(u)(\eta-\frac\sigma d-\ip xv)^+(x-e)$ with $w\ge0$ has a nonnegative flux through the boundary of the section of $K$, and $w$ can be chosen such that the
resulting inequality holds on each ray from $o$.
```

In "What remains open", item (1): "Is $|c(K)-o|\le c_dR$ for every convex body $K\subset\R^d$ if $d\ge10$?" In the text after Theorem `t:go`: "$c_3 = G_3$" instead of $0.5970<G_3<0.7072$. The folder of the programs is `targets/centroid-circumcentre-2/code_A`.

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. Hostile audit: VALID (`audit_hostile_A_part2.md`); there is no blind reconstruction of this proof. No statement was changed. R1–R4 are the remarks in its Section 7.

* **R1.** Section 7, "Simplification": where w_I′ < 0, condition (B2) for w_I cannot hold literally. Read: "w_I ≤ W or (w_I−W)𝒦 ≤ Y cos u·w_I′ at each point of [u_1′,u_2′]". This is what the argument needs and what the program checks.
* **R2.** Section 10, (B2), item (3): the bound w_I ≤ b(Y−η) uses cos t ≤ cos u for u_1 ≤ t ≤ u ≤ u_0. This holds because u_0 < 0 for σ < 0; so C = cos u_1.
* **R3.** Section 13 (b): w̄(K) ≥ 2γ_dR is a theorem of J. Linhart, Arch. Math. (Basel) 29 (1977), 558–560.
* **R4.** Item (1) is now settled for every d ≥ 3 (verified) by Theorem 10 of `../centroid-circumcentre/constructor_A3.md`. So the sentences "for d ≥ 10 item (1) stays open" (header, Sections 13, 14, 17) are outdated. Theorem 4 is a second, independent proof for 3 ≤ d ≤ 9.
* **References to the sheet** (added 11:51 PT). The sheet N121 was rewritten on 22 December 2026, 11:50 PT, and its labels changed. The constant c_d of "Theorem `t:go` of the sheet" is defined by equation (1) of the new sheet and in `../centroid-circumcentre/constructor_A.md`. The changes of the sheet proposed in this file refer to the old version.
