Curated by Paata Ivanisvili

# N121: blind reconstruction A2, level 1 (bodies with diam K = 2R)

- Statement: `blind_statements_A2.md`, md5 `7e16ccb08218201117b1351bfd401736`. No other file of the target folders was read; Theorem 3 of the first statements file was not used. No hints were used.
- First version: 22 December 2026, 05:07 PT (all proofs complete, before any search of the literature).

## 1. Verdict

| Claim | Verdict |
|---|---|
| c_d is well defined (exactly one γ) | VALID, Lemma 1 |
| Theorem 7: \|g(K) − o(K)\| < c_d R(K) for every d ≥ 3 | **VALID**. Proof without computer for d ≥ 100; for 3 ≤ d ≤ 99 a rigorous computation in one variable (ball arithmetic, own program, 10 seconds) |
| c_d is optimal for every d ≥ 3 | VALID, Section 2 |
| Remark: diam K = 2R if and only if K contains two antipodal points of its circumsphere | VALID (triangle inequality) |

No correction of the statement is needed.

**Route.** (1) Cut K by the half-planes bounded by the line through the two contact points. This gives a planar extremal problem with the weight r^{d−2}. (2) The extremal planar sets are bounded by two chords and an arc. (3) At the optimum the divergence theorem turns the functional into an integral over the arc only. So the theorem is equivalent to the inequality Λ(a) < 0 below, in one variable. The equation that defines c_d says Λ′(0) = 0. (4) For d ≥ 100 the inequality follows from a comparison of two integrals by a change of variables; for d ≤ 99 it is computed.

**Notation.** γ = c_d, h = (d+1)γ/d, k = d−1, κ = 1/((d−1)d(d+1)), ε = 1−h, E = d(1−h).

## 2. Reduction to a planar problem

**Lemma 1.** For 0 < h < 1 and γ = dh/(d+1) let Φ(h) = ∫_h^1 (t−γ)t^{d−2}√(1−t²)dt − κh^d. Φ is strictly decreasing, Φ(0+) > 0 and Φ(1) < 0. So c_d exists and is unique.

*Proof.* Φ′(h) = −(h−γ)h^{d−2}√(1−h²) − (d/(d+1))∫_h^1 t^{d−2}√(1−t²)dt − dκh^{d−1} < 0, because h > γ. The values at the ends are clear. ∎

Let 𝔻⁺ = {(z,r): r ≥ 0, z²+r² ≤ 1}, e = (1,0), and let 𝒬 be the class of the convex compact sets Q with interior points and [−e,e] ⊂ Q ⊂ 𝔻⁺. Let dμ = r^{d−2}dz dr, and let c(Q) be the centroid of Q for μ.

**Proposition 2.** |c(Q)| ≤ c_d for every Q ∈ 𝒬. For Q_h = conv([−e,e] ∪ {(z,r) ∈ 𝔻⁺: r ≥ h}) we have c(Q_h) = (0,c_d).

*The second sentence.* Q_h is symmetric in z. The half-width of Q_h at the height r is √(1−r²) for r ≥ h and 1 − r/h + (r/h)√(1−h²) for r ≤ h. We have ∫_0^h(r−γ)r^{d−1}dr = h^{d+1}/(d+1) − γh^d/d = 0 and ∫_0^h(r−γ)r^{d−2}dr = h^d(1/d − d/(d²−1)) = −κh^d. So ∫_{Q_h}(r−γ)dμ = 2Φ(h) = 0. The first sentence is proved in Sections 3 and 4.

**Proposition 2 implies the theorem.** Let o(K) = 0, R(K) = 1 and diam K = 2. Two points of K at distance 2 lie in the unit ball B, so they are ±p with |p| = 1. For a unit vector θ ⊥ p let Q_θ = {(z,r): r ≥ 0, zp+rθ ∈ K}. Q_θ is convex and [−e,e] ⊂ Q_θ ⊂ 𝔻⁺. For a unit vector u put a = ⟨p,u⟩ and β(θ) = ⟨θ,u⟩; then a²+β(θ)² ≤ 1 and
∫_K(⟨x,u⟩−γ)dx = ∫_{S^{d−2}} ∫_{Q_θ}(az+β(θ)r−γ)dμ dθ.
If Q_θ has interior points, the inner integral is μ(Q_θ)·(⟨(a,β),c(Q_θ)⟩−γ). It is negative if a²+β² < 1, by Proposition 2. If |a| < 1, then a²+β(θ)² = 1 for at most two θ, a null set, because d ≥ 3. If |a| = 1, then β = 0 and ⟨(a,0),c(Q_θ)⟩ < |c(Q_θ)| ≤ γ, because the r-coordinate of a centroid is positive. So the left side is negative for every u. With u = g/|g| this gives |g(K)| < c_d. ∎

**Optimality.** Fix p and a unit vector u ⊥ p, and let Λ_η be the closed convex cone of the vectors in p^⊥ that make an angle ≤ η with u. Let K_η = {zp+y: y ∈ Λ_η, (z,|y|) ∈ Q_h}. If (z,r) ∈ Q_h and 0 ≤ r′ ≤ r, then (z,r′) ∈ Q_h; so K_η is convex, because |y| is a convex function. K_η is a convex body, ±p ∈ K_η ⊂ B; so o(K_η) = 0, R = 1 and diam K_η = 2. Its centroid is c_d times the mean of θ over the cap S^{d−2} ∩ Λ_η. As η → 0, |g(K_η)| → c_d. ∎

## 3. The planar problem

Let Q ∈ 𝒬. By reflection in the r-axis we may assume that c(Q) = |c(Q)|(a,b) with a = cos θ₀, b = sin θ₀, 0 < θ₀ ≤ π/2 (b > 0 is clear). Let L(z,r) = az+br−γ. We have to show ∫_Q L dμ ≤ 0.

For 0 ≤ θ₁ ≤ θ₂ ≤ π let P_i = (cos θ_i, sin θ_i), let Q(θ₁,θ₂) be the convex hull of ±e and of the arc from P₁ to P₂, and V(θ₁,θ₂) = ∫_{Q(θ₁,θ₂)}L dμ.

**Lemma 3 (comparison).** ∫_Q L dμ < 0, or ∫_Q L dμ ≤ ∫_{Q*}L dμ, where Q* is some Q(θ₁,θ₂) or a triangle with the vertices −e, e, P, P ∈ 𝔻⁺.

*Proof.* If L ≤ 0 on Q, the first case holds. Otherwise Q has points with L > 0, and L(−e) = −a−γ < 0. Let ℓ = {L = 0}.

*L(e) < 0.* Then Q ∩ ℓ is a segment [m₁,m₂], where m₁ comes first on ∂Q if one starts at e counterclockwise. Let H₁ be the closed half-plane bounded by the line em₁ that contains m₂, H₂ the one bounded by the line (−e)m₂ that contains m₁, and Q* = 𝔻⁺ ∩ H₁ ∩ H₂. The part of Q* in {L ≤ 0} is the quadrilateral with the vertices e, m₁, m₂, −e, which is contained in Q. If y ∈ Q and L(y) > 0, then the segments from ±e to y meet ℓ in points of [m₁,m₂], so y ∈ H₁ ∩ H₂. So Q ∩ {L > 0} ⊂ Q*, and the inequality follows. The two lines meet in 𝔻⁺ (then Q* is a triangle) or not (then Q* = Q(θ₁,θ₂)).

*L(e) ≥ 0.* Then ℓ meets [−e,e] in a point m₀. Let m₂ be the other end point of Q ∩ ℓ, H₂ as before (the half-plane that contains e), and Q* = 𝔻⁺ ∩ H₂ = Q(0,θ₂). Its part in {L ≤ 0} is the triangle −e, m₀, m₂ ⊂ Q, and Q ∩ {L > 0} ⊂ H₂ as before. ∎

**Lemma 4 (derivatives).**
∂V/∂θ₁ = (1−cos θ₁) sin^{d−2}θ₁ · [dh − a − d cos(θ₁−θ₀)]/(d(d+1)),
∂V/∂θ₂ = (1+cos θ₂) sin^{d−2}θ₂ · [d cos(θ₂−θ₀) − dh − a]/(d(d+1)).

*Proof.* Near the chord eP₁ use x = e+λ(P(θ)−e). The Jacobian is λ|det(P−e,P′)| = λ(1−cos θ), and r = λ sin θ. So ∂V/∂θ₁ = −(1−cos θ₁)sin^{d−2}θ₁ ∫_0^1 λ^{d−1}[(1−λ)L(e)+λL(P₁)]dλ, and the integral is [L(e)+dL(P₁)]/(d(d+1)) = [a+d cos(θ₁−θ₀)−dh]/(d(d+1)). The other formula is the same for −e, with L(−e) = −a−γ. ∎

**Lemma 5 (triangles).** For a triangle T with the vertices −e, e, P one has c(T) = ((d−1)/(d+1))P, and (d−1)/(d+1) < γ. So ∫_T L dμ < 0.

*Proof.* In the coordinates x = λ₁e−λ₂e+λP, λ₁+λ₂+λ = 1, the weight is proportional to λ^{d−2}. The mean of λ₁−λ₂ is 0 and the mean of λ is ∫λ^{d−1}(1−λ)/∫λ^{d−2}(1−λ) = (d−1)/(d+1). Let a = 0 and v(θ) = V(θ,π−θ). By Lemma 4, v′(θ) has the sign of h − sin θ. For sin θ_h = h, Q(θ_h,π−θ_h) = Q_h and v(θ_h) = 0. So v(π/2) < 0. This is the triangle with the apex (0,1), hence (d−1)/(d+1) < γ. ∎

**Lemma 6 (the maximum).** If a ≥ E, then V ≤ 0. If 0 ≤ a < E, let α₂ = arccos(h+a/d), α₁ = arccos(h−a/d), θ₂* = θ₀+α₂, θ₁* = max(0,θ₀−α₁). Then V(θ₁,θ₂) ≤ max(0,V*), V* = V(θ₁*,θ₂*).

*Proof.* If a ≥ E = d−dh, then ∂V/∂θ₂ ≤ 0, so V(θ₁,θ₂) ≤ V(θ₁,θ₁) ≤ 0 by Lemma 5 (for θ₁ = 0, π the set is a segment). Let a < E. As h = (d+1)γ/d > (d−1)/d ≥ 2/3 and a/d < 1/3, both α_i are in (0,π/2), and α₂ ≤ α₁. V increases in θ₂ if and only if |θ₂−θ₀| < α₂. So V(θ₁,θ₂) ≤ max(V(θ₁,θ₁),V(θ₁,θ₂*)) for θ₁ < θ₂*, and V(θ₁,θ₂) ≤ V(θ₁,θ₁) for θ₁ ≥ θ₂*. V increases in θ₁ if and only if |θ₁−θ₀| > α₁; for θ₁ ≤ θ₂* this means θ₁ < θ₀−α₁. So V(θ₁,θ₂*) ≤ V*. ∎

Note that θ₁* = 0 if and only if a ≥ h−a/d, that is a ≥ γ.

**Lemma 7 (only the arc counts).** Let 0 < a < E. Then
(d−1)a V* = Λ(a) := ∫_{θ₁*−θ₀}^{α₂}(b cos s+a sin s)^{d−1}(cos s−γ) sin s ds.
For a = 0 we have V* = 0.

*Proof.* Let u = (a,b), u^⊥ = (−b,a) and X = r^{d−1}L u^⊥. The derivatives of r and L in the direction u^⊥ are a and 0. So div X = (d−1)a r^{d−2}L and (d−1)aV* = ∮ r^{d−1}L⟨u^⊥,n⟩ over ∂Q(θ₁*,θ₂*). On [−e,e] we have r = 0. On the chord eP₁ the integral is proportional to ∫_0^1λ^{d−1}[(1−λ)L(e)+λL(P₁)]dλ = [L(e)+dL(P₁)]/(d(d+1)), which is 0 for θ₁ = θ₀−α₁ (if θ₁* = 0 there is no chord). In the same way the chord (−e)P₂ gives 0. On the arc the point with the polar angle θ₀+s is n = cos s·u+sin s·u^⊥, with r = b cos s+a sin s, L = cos s−γ and ⟨u^⊥,n⟩ = sin s. For a = 0 the set is Q_h and V* = 2Φ(h) = 0. ∎

So Proposition 2 follows from

> **(∗)** Λ(a) < 0 for 0 < a < E.

For a < γ, with t = cos s, τ = a/b and φ_±(t) = (t ± τ√(1−t²))^k(t−γ):

Λ(a) = b^k { ∫_{h+a/d}^1 φ₊(t)dt − ∫_{h−a/d}^1 φ₋(t)dt }.  (1)

## 4. Proof of (∗) for d ≥ 100

Let r = r(t) = √(1−t²) and W(t) = t^{k−1}(t−γ), h ≤ t ≤ 1. Then t−γ = (t−h)+h/(d+1), W(h) = h^k/(d+1), and W is increasing and convex on [h,1], since W″ = (k−1)t^{k−3}[kt−(k−2)γ] > 0. The equation Φ(h) = 0 says

k∫_h^1 rW dt = h^{k+1}/(d(d+1)).  (2)

**4.1. Bounds for E.** (a) E ≤ 1.0401 d^{−1/3} < 0.2241. (b) E ≥ 0.829 d^{−1/3}.

(a) In (2) use t^{k−1} ≥ h^{k−1} and r ≥ √(1+h)√(1−t) ≥ √(2h)√(1−t). As ∫_h^1√(1−t)dt = (2/3)ε^{3/2} and ∫_h^1√(1−t)(t−h)dt = (4/15)ε^{5/2}, we get h² ≥ (2√2/3)kdε^{3/2}√h[h+(2/5)(d+1)ε] ≥ (2√2/3)kdε^{3/2}h^{3/2}(1+0.4E), so (2√2/3)(1−1/d)(1+0.4E)d^{1/2}E^{3/2} ≤ 1. If E ≥ 3/d, then (1−1/d)(1+0.4E) ≥ 1. If E < 3/d, then d^{1/2}E^{3/2} < 0.06. So d^{1/2}E^{3/2} ≤ 3/(2√2) < 1.0607 in both cases.
(b) In (2) use t^{k−1} ≤ 1 and r ≤ √2√(1−t): h^d ≤ (2√2/3)kdε^{3/2}[h+0.4(d+1)ε] ≤ (2√2/3)d^{1/2}E^{3/2}(1+0.4E). As h^d ≥ 1−E, d^{1/2}E^{3/2} ≥ 1.0606(1−E)/(1+0.4E) ≥ 0.755.

**4.2.** W(1)/W(h) = (d+1)(1−γ)/h^k = (1+E)/h^k ≤ (1+E)/(1−E) ≤ 1.578. Let m₂ = ∫_h^1r³W dt/∫_h^1rW dt. Since r³ ≥ (1+h)^{3/2}(1−t)^{3/2} and r ≤ √2√(1−t), m₂ ≥ (1/1.578)(6/5)ε(1−ε/2)^{3/2} ≥ 0.759ε. Hence k²m₂ ≥ 0.759(k/d)²dE ≥ 0.6166 d^{2/3} ≥ 13.2.

**4.3. The function ξ.** Let 0 < a < E. Then b ≥ 0.9745, τ = a/b ≤ 0.23 and τ−a = τ(1−b) ≤ 0.0255τ. Let

τ̂(t) = τ − (τ−a)r(t)²/m₂,  ξ(t) = (k/(tW(t)))∫_t^1 τ̂ rW dy  (h ≤ t ≤ 1).

As r² ≤ 2ε, 0.93τ ≤ τ̂ ≤ τ. By the choice of m₂, ∫_h^1τ̂rW = a∫_h^1rW, and (2) gives ξ(h) = a/d. Also ξ(1) = 0, and since tW = t^k(t−γ),

−ξ′ = k(ξ+τ̂r)/t + ξ/(t−γ) > 0.  (3)

So 0 ≤ ξ ≤ a/d. *Upper bounds.* By convexity W(y) ≤ W(t)+(W(1)−W(t))(y−t)/(1−t), so
∫_t^1rW dy ≤ (2√2/3)(1−t)^{3/2}[(3/5)W(t)+(2/5)W(1)] ≤ (2√2/3)·1.232·(1−t)^{3/2}W(t). Therefore

ξ ≤ (2√2/3)·1.232·kτ(1−t)^{3/2}/t, and ξ ≤ 0.413 kτr³,  (4)

the second one because (1−t)^{3/2} ≤ r³/(1+h)^{3/2}.

*t+ξ(t) < 1 for h ≤ t < 1.* This holds at t = h, since a < E. Otherwise let t₀ be the smallest t with ξ(t) = 1−t. Then ξ′(t₀)+1 ≥ 0, so −ξ′(t₀) ≤ 1. With y = 1−t₀ = ξ(t₀), (4) gives kτ√y/t₀ ≥ 3/(2√2·1.232) ≥ 0.86. As r(t₀) ≥ √(1+h)√y ≥ 1.413√y, kτr/t₀ ≥ 1.21 and −ξ′(t₀) ≥ 0.93·1.21 > 1 by (3), a contradiction.

**4.4. The main inequality.** For h ≤ t < 1:

φ₊(t+ξ)(1+ξ′) < φ₋(t−ξ)(1−ξ′).  (5)

*Proof.* Let r_± = r(t±ξ), N₊ = t+ξ+τr₊, N₋ = t−ξ−τr₋. All factors in φ_± are positive: t−ξ−γ ≥ h/(d+1)−ε > 0 since E+2ε < 1, and N₋ ≥ 1−2ε−0.23·2√ε > 0.9. Put P = −ξ′. Then (5) holds if P > tanh Θ, Θ = ½log(φ₊(t+ξ)/φ₋(t−ξ)). (If P ≥ 1, (5) is trivial.) Let r̄ = (r₊+r₋)/2 and w = τ(r₋−r₊)/(2t). Then N_± = t(1−w) ± (ξ+τr̄), so

Θ = k artanh Z + artanh(ξ/(t−γ)),  Z = (ξ+τr̄)/(t(1−w)).

By concavity r̄ ≤ r. As r₋²−r₊² = 4tξ and r₋ ≥ r, 0 ≤ w ≤ 2τξ/r ≤ 0.826kτ²r² by (4). Next, kτr ≤ k(E/b)√(2E/d) ≤ √2·1.0607/0.9745 ≤ 1.54, so w ≤ 0.826·1.54·0.23·√(2ε) ≤ 0.02. Let Y = (ξ+τr)/t. Then kY ≤ (E+1.54)/h ≤ 1.77, Y ≤ 0.018, Z ≤ Y/(1−w) and artanh Z ≤ Z(1+Z²). Since w ≤ 0.02,

k artanh Z ≤ kY(1+δ),  δ = 1.021w+1.07Y².

From τr ≤ tY ≤ Y we get w ≤ 0.826kY², so δ ≤ (0.844/k+1.07/k²)(kY)² ≤ 0.0087(kY)² and kY(1+δ) ≤ 1.82. The function (x−tanh x)/x³ is decreasing on (0,∞) [this is 3 tanh x ≤ x(2+sech²x), or (3/2)sinh 2x ≤ x(2+cosh 2x), which holds for each coefficient of the power series]. At x = 1.82 it is larger than 0.1444. Hence

tanh(k artanh Z) ≤ kY + 0.0087(kY)³ − 0.1444(kY)³ ≤ kY − 0.135(kY)³.

On the other hand k(ξ+τ̂r)/t = kY − k(τ−a)r³/(m₂t), and τ−a = τ³b²/(1+b) ≤ τ³/2. So the last term is at most kτ³r³/(2m₂t) ≤ (kY)³/(2k²m₂) ≤ 0.038(kY)³. Therefore tanh(k artanh Z) < k(ξ+τ̂r)/t. With tanh(x+y) ≤ tanh x+tanh y for x, y ≥ 0 and (3),

tanh Θ ≤ tanh(k artanh Z)+ξ/(t−γ) < −ξ′ = P. ∎

**4.5. Conclusion.** The maps t ↦ t±ξ(t) send h to h±a/d and 1 to 1. Integrate (5) over [h,1] and substitute: ∫_{h+a/d}^1φ₊ < ∫_{h−a/d}^1φ₋. As E < γ, (1) applies, and Λ(a) < 0. ∎

*Remark (where the inequality comes from).* Let d → ∞ with a = Ad^{−1/3}. Then (∗) becomes ∫_0^{β₂}σe^{Aσ}dσ < ∫_0^{β₁}σe^{−Aσ}dσ with β³ = 3, β₁² = β²+2A, β₂² = β²−2A. This has a short proof: put X = Aβ and Aσ = x√(1∓2x/3), 0 ≤ x ≤ X. The integrands become x(1−x)e^{x√(1−2x/3)} and x(1+x)e^{−x√(1+2x/3)}, and √(1−2x/3)+√(1+2x/3) ≤ 2 ≤ (2/x) artanh x. Section 4 is a finite version of this substitution. The function ξ is needed because the first order in a has to cancel exactly.

## 5. Proof of (∗) for 3 ≤ d ≤ 99

Put a = sin ψ, b = cos ψ and G(ψ) = V*/κ = d(d+1)Λ(a)/a, G(0) = 0. All enclosures are computed in ball arithmetic (library Arb, 120 bits; integrals of entire functions by its rigorous quadrature). Program: `code_blind_A2/verify_small_d.py`, output `verify_small_d_output.txt`.

*Step 0.* Φ(h⁻) > 0 > Φ(h⁺) with h⁺−h⁻ = 2·10^{−14}. By Lemma 1, h ∈ (h⁻,h⁺). *Step 1.* E < γ for d ≥ 4. For d = 3, γ = 0.5970… < E = 0.6116….

*Step 2: 0 < a ≤ 0.2E.* V* is the value at a critical point in (θ₁,θ₂), so dV*/dψ = ∫(bz−ar)dμ over Q(θ₁*,θ₂*). With ∫r dμ = [S₁^d+S₂^d+d∫_{θ₁}^{θ₂}sin^kθ dθ]/(d(d+1)) and ∫z dμ = [S₂^k(1+cos θ₂)−S₁^k(1−cos θ₁)]/(d(d+1)), S_i = sin θ_i, this gives

−G′(ψ) = (d−1)a H(a),  H(a) = (F(a)−F(−a))/a + d∫_{−(α₁+ψ)}^{α₂−ψ}cos^k y dy,  F(a) = cos^k(α₁+ψ)(b−sin α₁).

(F(−a) = cos^k(α₂−ψ)(b−sin α₂), since a ↦ −a exchanges α₁ and α₂.) The quotient is the integral of F′ over [−a,a], divided by a. The program bounds F′ from below on 48 cells and finds H ≥ 0.179 on [0,0.2E] for all d. So G < 0 there.

*Step 3: 0.2E ≤ a ≤ E.* Λ(a) = M(ψ)−M(−ψ), M(ψ) = ∫_0^{α(ψ)}cos^k(s−ψ)(cos s−γ)sin s ds, cos α(ψ) = h+(sin ψ)/d. On each cell the program uses the mean value form with
M′(ψ) = −(cos ψ/d)cos^k(α−ψ)(cos α−γ)+k∫_0^α cos^{k−1}(s−ψ)sin(s−ψ)(cos s−γ)sin s ds.
On the last cell, M(ψ) is bounded by the integral up to α(ψ_left), because the integrand is not negative. For d = 3 and a ≥ γ the upper limit in M(−ψ) is π/2−ψ. Result: Λ < 0 on all cells, with 9 to 13 cells for each d.

*Overlap.* The same program also verifies all d from 100 to 400 (`verify_overlap_100_400_output.txt`). This is a check of Section 4; the proof does not need it.

## 6. Tests

- The values c_3 = 0.597082…, c_4 = 0.689641…, c_5 = 0.748123…, c_10 = 0.871947… agree with the statement.
- Lemma 7 was compared with the sum of the two triangles and the sector: 12 digits agree for d = 3, 4, 7, 10, 30, 200, also for d = 3 and a > γ.
- `control_program.py`: with a slightly wrong value of h (0.005 too small for d = 3, 0.002 for d = 10, 0.0001 for d = 60) the program of Section 5 stops with an error, as it must. At 40 random pairs (d,a) its enclosures of G agree with the original formula, evaluated with another library, up to 5·10^{−11}; H agrees with difference quotients of G.
- `check_large_d.py`: every estimate of Section 4 was compared with the true value for d = 100, 150, 300, 1000, 10⁴, 10⁶. For example k²m₂ = 22.7 for d = 100 (used: 13.2), kY ≤ 1.51 (used: 1.77), and −ξ′−tanh Θ ≥ 0.20(kY)³ in all cases (proved: 0.097).
- `test_direct.py`: random planar sets and a local search stay below c_d and approach it at symmetric sets; 20 000 random hulls in ℝ³ with two antipodal points: |g| ≤ 0.569; thin bodies: 0.59703 for the half-opening 0.01.
- *An outside check of the constant.* For d = 2 the same equation gives c_2 = 0.427873397…, the known planar constant (decimal expansion in the Encyclopedia of Integer Sequences, A379565). The program also verifies (∗) for d = 2.

## 7. Literature (searched after the proofs were written)

- *Plane.* H. G. Eggleston, Compositio Math. 21 (1969), 125–136: the largest distance of centroid and circumcentre is 0.2140… times the diameter; by his Corollary 1 the extremal set has the circumradius diam/2, so this is c_2 R. Yu. G. Dutkevich, Mat. Zametki 19 (1976), 161–164: |g−o| ≤ 0.4278…·R, sharp. P. R. Scott, Quart. J. Math. Oxford 40 (1989), 111–117: the same constant. (Abstracts and the first pages were read.)
- *Dimension d ≥ 3.* I found no sharp bound for the distance of centroid and circumcentre, also not in the class diam K = 2R. Searches: arXiv (centroid with circumcentre, circumradius, enclosing ball), three web searches. No result showed text from this repository.

So Theorem 7 is new as far as I can tell.

## 8. Remarks for the record (optional)

1. The computer part can be limited to 3 ≤ d ≤ 99. For d ≥ 100 the proof in Section 4 is complete without a computation.
2. Theorem 3 of the first file is not needed. The case p ⊥ g−o is a = 0, where V* = 0.
3. The proof gives a slightly stronger, planar statement: Proposition 2, for the weight r^{d−2} and all convex sets between the segment and the half disc. Equality holds there for Q_h. So c_d is the exact constant of the planar problem, and strict inequality in Theorem 7 comes only from the integration over θ.

FINAL VERSION, 22 December 2026, 05:10 PT.
