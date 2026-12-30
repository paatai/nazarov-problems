Curated by Paata Ivanisvili

# N121 (planar convex bodies, distances between centres): blind reconstruction, part 1 (Theorems I and II)

Level 1. Input: `blind_inputs/n121_blind_statements_1.md` (md5 3babdd576474f2301968cd3bd4c6308f). Started: see `n121_blind_1_started.txt`.
Programs: `n121_blind1_code/`.

## Status table

| Claim | Verdict | Level |
|---|---|---|
| Lemma I.1 (existence and uniqueness of η) | PROVED | 1 |
| Theorem I (a) | PROVED (by hand, no computer) | 1 |
| Theorem I (b) | PROVED (digits of k₄: ball arithmetic, C1) | 1 |
| Theorem I (c) | PROVED | 1 |
| Theorem I (d) | PROVED (digits of k₃: ball arithmetic, C2) | 1 |
| Theorem II | PROVED (three explicit inequalities N1–N3 in ≤ 2 variables checked by ball arithmetic; the rest by hand) | 1 |

## Plan (level 1, written before the proofs)

**Numerical test (own optimizer, support numbers of polygons, SLSQP):** see Section N at the end; no contradiction found.

**Theorem I (a).** Let p₁ = (cos τ₁,−sin τ₁), p₂ = (−cos τ₂,−sin τ₂) be the contact points next to the bottom of the circle; 0 ∈ conv(contact points) gives τ₁+τ₂ ≥ 0.
 Cost of the part of ∂K from p_i up to the level k: at least q(τ_i) = value of the obstacle problem (curve x_τ); lower arc p₂p₁: at least the chord; part above the level k: at most A(k)
 (monotonicity of the surface area of convex bodies of revolution about the line y = k). So ∫(y−k)ds ≤ A(k) − T(τ₁,τ₂), T = q(τ₁)+q(τ₂)+chord term. Then min T = T(0,0)
 on {τ₁+τ₂ ≥ 0}. Separate treatment if a contact point lies outside the strip |y| < k.
**(b)–(d)** follow from (a): m(k) = max_K(∫y ds − kL) is convex with m' = −L(K_k); (d) by maximizing m(k)+kL−C₃L²/π over L.
**Theorem II.** L = 2π. D := ∫y(ds−dθ) = 2π(b_y−s_y). Slice by the height y: for a flat bottom D ≤ 2πΛ + 2∫₀^H sup_θ[(y−Λ(1+cos θ))/sin θ − θ]dy with Λ = H/2, and the right side is maximal at the height
 of K₆. For a general lower arc: shift the reference level to the mean height of the lower arc.

# PART I. THEOREM I

Throughout 0 < k ≤ 0.78, κ = arcsin k ≤ κ₀ := arcsin 0.78 = 0.8946…, J_k(K) := ∫_{∂K}(y−k)ds, J_k(K) = M(K)−kL(K), M = ∫_{∂K}y ds. For |τ| < κ: p_τ := (cos τ,−sin τ), ζ := k+sin τ > 0.

## I.1 The curves x_τ and the function q(τ)

**Lemma I.1.** Let −k/2 < sin τ < k. (1.1) has exactly one solution η ∈ (k/2,k). The function x_τ is C¹ and concave, x_τ(−sin τ) = cos τ, and x_τ(y) ≤ √(1−y²).
*Proof.* Put y₀ = −sin τ < k/2, c = η(k−η), G(η) := cos τ−√(1−η²)−∫_{y₀}^η c dy/√((k−y)²−c²). (k−y ≥ k−η > c for y ≤ η, since η < 1.) The integral is c·Δ, Δ := arccosh(ζ/c)−arccosh(1/η) > 0. Differentiation gives
 G'(η) = (2η−k)·D₀, D₀ := Δ + 1/√(1−η²) − ζ/√(ζ²−c²). (I.1)
v/√(v²−c²) is decreasing in v, equals 1/√(1−η²) at v = k−η, and ζ = k−y₀ > k−η. So D₀ > Δ > 0 and G is strictly increasing on (k/2,k). As η → k, c → 0 and cΔ → 0, so G(k−) = cos τ−√(1−k²) > 0.
For any η ∈ [k/2,k) let x(y) := √(1−η²)+∫_y^η c dy'/√((k−y')²−c²) and e(y) := x(y)−√(1−y²) on [y₀,η]; e(η) = 0 and e'(y) = y/√(1−y²)−c/√((k−y)²−c²). For y > 0, e'(y) has the sign of y(k−y)−c = (η−y)(y−(k−η)); for y ≤ 0, e' < 0.
For η = k/2: e' < 0 on [y₀,η), so e(y₀) > 0, i.e. G(k/2) = −e(y₀) < 0. Hence exactly one zero η of G. For this η, e(y₀) = 0 = e(η). If y₀ ≥ k−η, then e' > 0 on (y₀,η), impossible. So y₀ < k−η, e decreases on [y₀,k−η] and increases on
[k−η,η], hence e ≤ 0. x_τ' = −c/√((k−y)²−c²) is decreasing in y, at η it equals −η/√(1−η²), the slope of the circle; so x_τ is C¹ and concave. ∎
(For sin τ ≤ −k/2: η = −sin τ and x_τ(y) = √(1−y²).) In particular K_k is a convex body, K_k ⊂ B∩{y ≥ 0}, with contact points ±(1,0), so o(K_k) = 0, R = 1.

Let q(τ) := ∫(k−y)ds over the graph of x_τ, −sin τ ≤ y ≤ k.

**Lemma I.2.** Let x be an absolutely continuous function on [−sin τ,k], x(−sin τ) = cos τ, x(y) ≤ √(1−y²). Then ∫_{−sin τ}^k(k−y)√(1+x'²)dy ≥ q(τ), with equality only for x = x_τ.
*Proof.* p ↦ √(1+p²) is strictly convex, so the difference of both sides is ≥ ∫Π(x'−x_τ')dy, Π := (k−y)x_τ'/√(1+x_τ'²), with strict inequality unless x' = x_τ' a.e. On the catenary Π = −c, on the circle Π = −y(k−y); Π is continuous (c = η(k−η)), Π(k) = 0.
With δ = x−x_τ, δ(−sin τ) = 0: ∫Πδ' = −∫_η^kΠ'δ dy = −∫_η^k(2y−k)δ dy ≥ 0, because η ≥ k/2 and δ ≤ 0 on [η,k], where x_τ is the circle. ∎

**Lemma I.3.** q ∈ C¹(−κ,κ), and with c = η(k−η), ζ = k+sin τ:
 (a) q'(τ) = cos τ√(ζ²−c²) − c sin τ if sin τ > −k/2; q'(τ) = ζ if sin τ ≤ −k/2;
 (b) ζcos((κ+τ)/2) ≤ q'(τ) ≤ ζ; (c) q'(τ) > q'(−τ) for 0 < τ < κ;
 (d) k²/2 ≤ q(0) ≤ kκ−1+cos κ ≤ 0.532k².
*Proof.* (a) sin τ > −k/2: ∫v²dv/√(v²−c²) = F(v,c) := ½[v√(v²−c²)+c²arccosh(v/c)], F_v = v²/√(v²−c²), F_c = c·arccosh(v/c)−vc/√(v²−c²), and q = F(ζ,c)−F(k−η,c)+∫_η^k(k−y)dy/√(1−y²). By the implicit function theorem (I.1) η is C¹ in τ.
The η-derivative at fixed c vanishes, since F_v(k−η,c) = (k−η)/√(1−η²). So q' = F_v(ζ,c)cos τ+c'(τ)[F_c(ζ,c)−F_c(k−η,c)] = ζ²cos τ/√(ζ²−c²)+c'(τ)·c·D₀. From G(η(τ),τ) = 0: G_τ = −N, N := sin τ+c cos τ/√(ζ²−c²),
(2η−k)D₀η' = N, c' = −(2η−k)η' = −N/D₀. (I.2) So q' = ζ²cos τ/√(ζ²−c²)−cN = cos τ√(ζ²−c²)−c sin τ. For sin τ ≤ −k/2, q(τ) = ∫_{−τ}^κ(k−sin θ)dθ, q' = k+sin τ. At sin τ = −k/2 both formulas agree (η = k/2, c = k²/4, ζ = k/2).
(b) Let ω₀ ∈ (0,π/2), sin ω₀ = c/ζ. (a) reads q' = ζcos(ω₀+τ). x_τ'(−sin τ) = −tan ω₀. As x_τ is concave and lies in the disc, this slope is between the slope of the chord from p_τ to (√(1−η²),η), which is −tan((arcsin η−τ)/2), and the slope tan τ of the circle at p_τ:
 −τ ≤ ω₀ ≤ (arcsin η−τ)/2. So 0 ≤ ω₀+τ ≤ (arcsin η+τ)/2 ≤ (κ+τ)/2 < π/2. (For sin τ ≤ −k/2 (b) is trivial.)
(c) *Claim: q'' > 0 on (−κ,min(κ,½)).* For sin τ < −k/2, q'' = cos τ > 0. For sin τ > −k/2, by (a), (I.2):
 q'' = −c cos τ − sin τ√(ζ²−c²) + ζcos²τ/√(ζ²−c²) + N²/D₀ ≥ cos²τ − c cos τ − sin τ√(ζ²−c²).
If τ ≤ 0 this is ≥ cos τ(cos τ−k²/4) > 0. If 0 ≤ τ ≤ ½ it is ≥ cos²τ−sin τ(k+sin τ)−k²/4 = cos 2τ−k sin τ−k²/4 ≥ cos 1−0.78 sin ½−0.1521 > 0.5403−0.3740−0.1521 > 0. As q' is continuous, it is strictly increasing on (−κ,min(κ,½)]; this gives (c)
for τ ≤ ½. Let ½ < τ < κ (≤ 0.8947). By (b) and k±sin τ = sin κ±sin τ:
 q'(τ) ≥ 2sin((κ+τ)/2)cos((κ−τ)/2)·cos((κ+τ)/2), q'(−τ) ≤ k−sin τ = 2cos((κ+τ)/2)sin((κ−τ)/2),
and sin((κ+τ)/2)cos((κ−τ)/2) > sin(½)cos(0.2) > 0.46 > sin(0.2) > sin((κ−τ)/2).
(d) ds ≥ dy gives the lower bound; the circle arc is a competitor in Lemma I.2: q(0) ≤ ∫₀^κ(k−sin θ)dθ = kκ−1+cos κ. (kκ−1+cos κ)/k² = κ/sin κ − 1/(1+cos κ); its derivative (sin κ−κcos κ)/sin²κ − sin κ/(1+cos κ)² is ≥ 0,
because after multiplication by sin²κ(1+cos κ) it equals cos κ(2sin κ−κ(1+cos κ)), and 2tan(κ/2) ≥ κ. At κ₀ the value is 0.53192 < 0.532. ∎

## I.2 Geometry of the bodies

Let K have circumcentre 0 and R = 1; 0 ∈ conv P ⊂ K, P = K∩∂B (contact points).

**Contact points next to the bottom.** Let p₁ (p₂) be the first contact point met from (0,−1) on ∂B counterclockwise (clockwise). Write p₁ = (cos τ₁,−sin τ₁), p₂ = (−cos τ₂,−sin τ₂), τ_i ≤ π/2 (if (0,−1) ∈ P, then τ₁ = τ₂ = π/2). The arc from p₂ to p₁
through (0,−1) has length π−τ₁−τ₂ and contains no contact point inside; since 0 ∈ conv P, it is ≤ π: τ₁+τ₂ ≥ 0. (I.3) So also τ_i ≥ −π/2. By reflection in the y-axis we may assume τ₁ ≥ |τ₂|. Let s := (τ₁+τ₂)/2 ≥ 0, δ := (τ₁−τ₂)/2 ≥ 0. Then
|p₁−p₂| = 2cos s, sin τ₁+sin τ₂ = 2sin s cos δ, and the chord p₁p₂ has the cost
 χ(τ₁,τ₂) := ∫_{[p₁,p₂]}(k−y)ds = 2cos s(k+sin s cos δ). (I.4)
∂K is the union of the *lower arc* Λ from p₂ to p₁ (counterclockwise, through the lowest points) and the *upper arc* from p₁ to p₂. Let x_r(y) (concave) and x_l(y) (convex) be the right and left boundary functions of K, on [y_b,y_t]. If |τ₁| < π/2, the part of the upper arc
starting at p₁ is the graph of x_r for y ≥ −sin τ₁; the same for p₂ and x_l.

**Lemma I.4 (upper part).** Let y_t ≥ k and let C be the part of ∂K above the level k between a point z = (x_z,y_z) of the left boundary and a point w = (x_w,y_w) of the right boundary (y_z,y_w ≥ k), such that on [x_z,x_w] C is the graph of the upper boundary function f of K
(z and w leftmost and rightmost points of C). Then ∫_C(y−k)ds ≤ A(k) − ½(y_z−k)² − ½(y_w−k)², and equality implies {k ≤ y ≤ f(x), x_z ≤ x ≤ x_w} = B∩{y ≥ k}.
*Proof.* Ĉ := {(x,y): x_z ≤ x ≤ x_w, k ≤ y ≤ f(x)} is convex and lies in B^+ := B∩{y≥k} (the vertical segments below z and w are in B, since 0 < k). Rotate Ĉ and B^+ about the line y = k in ℝ³. As f−k ≥ 0 is concave, both are convex bodies; one contains the other, so the surface areas satisfy
S(rot Ĉ) ≤ S(rot B^+), with equality only if they coincide. S(rot B^+) = 2πA(k), S(rot Ĉ) = 2π[∫_C(y−k)ds+½(y_z−k)²+½(y_w−k)²]. ∎

**Lemma I.5 (lower arc).** (a) If the arc Γ ⊂ {y ≤ k} joins two points u,v and lies on the lower side of the (non-vertical) line uv, then ∫_Γ(k−y)ds ≥ ∫_{[u,v]}(k−y)ds, equality only for Γ = [u,v] if u, v ∈ {y < k}. (For a vertical line uv the inequality holds for both sides.)
(b) Let v: (0,h] → [0,∞) be non-increasing, X := ∫₀^h v dt. Then ∫₀^h t√(1+v²)dt ≤ ½h√(h²+X²).
*Proof.* (a) Orthogonal projection onto the line uv does not increase length, covers [u,v], and increases y (the normal pointing to the lower side has negative y-component), so it decreases k−y ≥ 0. (b) tv(t) ≤ ∫₀^t v, so ∫tv²dt ≤ ∫v(t)∫₀^t v = X²/2, and by the Cauchy–Schwarz
inequality ∫t√(1+v²)dt ≤ (∫t dt)^{1/2}(∫t(1+v²)dt)^{1/2} ≤ (h²/2)^{1/2}(h²/2+X²/2)^{1/2}. ∎

## I.3 Proof of (a)

For |τ₁|,|τ₂| < κ, τ₁+τ₂ ≥ 0 let T(τ₁,τ₂) := q(τ₁)+q(τ₂)+χ(τ₁,τ₂). T(0,0) = 2q(0)+2k, and by the definition of K_k: m(k) = A(k) − T(0,0).

**Lemma I.6.** T(τ₁,τ₂) ≥ T(0,0), with equality only for τ₁ = τ₂ = 0.
*Proof.* *Step 1: ∂_sT > 0 at fixed δ, for 0 ≤ s, s+|δ| < κ.* By (I.4) and Lemma I.3(b), with k+sin τ = 2sin((κ+τ)/2)cos((κ−τ)/2), i.e. q'(τ) ≥ sin(κ+τ)cos((κ−τ)/2):
 ∂_sT = q'(s+δ)+q'(s−δ)−2k sin s+2cos 2s cos δ ≥ Σ_± sin(κ+s±δ)cos((κ−s∓δ)/2) − 2sin κ sin s + 2cos 2s cos δ.
0 ≤ (κ−s∓δ)/2 ≤ κ−s and 0 < κ+s±δ < π, so the sum is ≥ cos(κ−s)·2sin(κ+s)cos δ. Put u = κ+s, v = κ−s; then |δ| < v, cos δ ≥ cos v ≥ cos κ₀ > 0.62, 2sin κ sin s = cos v−cos u, 2s = u−v:
 ∂_sT ≥ 2cos δ[sin u cos v+cos(u−v)] − cos v+cos u = 2cos δ[(sin u+cos u)cos v+sin u sin v] − cos v+cos u.
Here 0 < u < 2κ₀ < 1.7894 and u+v = 2κ. If u ≤ π/2: sin u+cos u ≥ 1, so ∂_sT ≥ 2cos²v−cos v+cos u ≥ cos v(2cos v−1) > 0. If u > π/2: v ≤ 2κ₀−u < 0.2186, cos v > 0.976, sin u+cos u > 0.759, cos u > −0.2170: ∂_sT > 2(0.976)²(0.759)−1−0.217 > 0.22 > 0.
*Step 2.* So T(τ₁,τ₂) ≥ T(δ,−δ), with equality only for s = 0. T(δ,−δ) = q(δ)+q(−δ)+2k has the δ-derivative q'(δ)−q'(−δ) > 0 for δ > 0 by Lemma I.3(c). ∎

Let now K be as in I.2, τ₁ ≥ |τ₂|, a := sin τ₁, y_t := max{y: (x,y) ∈ K}. 0 ∈ K, so y_t ≥ 0.

**Case A: y_t ≥ k, τ₁ < κ.** Then also |τ₂| < κ. x_r(−sin τ₁) = cos τ₁ and x_r ≤ √(1−y²), so by Lemma I.2 the part of ∂K from p₁ up to the level k costs ≥ q(τ₁). x_r is non-increasing on [k,y_t]: if τ₁ ≥ 0, then x_r(sin τ₁) ≤ cos τ₁ = x_r(−sin τ₁) and x_r is concave, so x_r is
non-increasing on [sin τ₁,y_t] ∋ k. (For p₂ with τ₂ < 0: the slope of the boundary at p₂ is inward since K ⊂ B.) The same holds on the left. So Lemma I.4 applies with y_z = y_w = k: ∫_{∂K∩{y≥k}}(y−k)ds ≤ A(k) (and = 0 if y_t = k). Λ lies in {y < k}, on the lower side of p₁p₂; Lemma I.5(a): its cost is ≥ χ.
Hence J_k(K) ≤ A(k)−T(τ₁,τ₂) ≤ m(k), and J_k(K) ≤ −T(0,0) = m(k)−A(k) if y_t = k. (I.5)
Equality J_k(K) = m(k) forces τ₁ = τ₂ = 0, Λ = [p₂,p₁] = [−1,1]×{0}, x_r = x₀ and x_l = −x₀ on [0,k] (Lemma I.2), and K ⊃ B∩{y≥k}: K = K_k.

**Case B: y_t ≥ k, τ₁ ≥ κ, i.e. a ≥ k.** We show J_k(K) < m(k), and J_k(K) < m(k)−A(k) if y_t = k.
*Right side.* From p₁ (height −a) up to the level k the cost is ≥ ∫_{−a}^k(k−y)dy = ½(k+a)². Let w = (x_w,y_w) be the highest point of the right boundary at which x_r attains its maximum over [k,y_t]. If y > a then x_r(y) < √(1−a²) = x_r(−a), so by concavity x_r(k) > x_r(y) if k < y; hence y_w ≤ a or y_w = k. On (k,y_w): 0 ≤ x_r' ≤ ϖ :=
(x_r(k)−x_r(−a))/(k+a) ≤ (√(1−k²)−√(1−a²))/(k+a) ≤ (a−k)/√(1−k²). So the part of the right boundary between the level k and w contributes ½(y_w−k)²+e_R with
 0 ≤ e_R = ∫_k^{y_w}(y−k)(√(1+x_r'²)−1)dy ≤ ¼(a−k)²ϖ² ≤ ¼(a−k)²(1−k)/(1+k) ≤ ¼(a−k)². (I.6)
*B1: τ₂ > −κ.* On the left the cost from p₂ up to the level k is ≥ ½(k+b)², b := sin τ₂ > −k; the left boundary between the level k and its leftmost point z in {y ≥ k} contributes ½(y_z−k)²+e_L, where y_z = k, e_L = 0 if τ₂ < κ (as in Case A) and e_L ≤ ¼(b−k)² if τ₂ ≥ κ (as on the right side).
Λ ⊂ {y<k} costs ≥ χ. Lemma I.4 gives J_k(K) ≤ A(k)+e_R+e_L−½(k+a)²−½(k+b)²−χ (without A(k), e_R, e_L if y_t = k). Since a+b = 2sin s cos δ, a−b = 2cos s sin δ,
 ½(k+a)²+½(k+b)²+χ = k²+2k sin s cos δ+½(a²+b²)+2k cos s+2sin s cos s cos δ.
δ = τ₁−s ≤ π/2−s gives cos δ ≥ sin s, so 2k sin s cos δ ≥ 2k sin²s ≥ 2k(1−cos s). Hence the sum is ≥ 2k+k²+½(a²+b²)+sin 2s cos δ (I.7), and with (I.6), (a−k)² ≤ a², Lemma I.3(d): sum − e_R − e_L ≥ 2k+k²+¼(a²+b²)+sin 2s cos δ ≥ 2k+1.25k² > 2k+2q(0). So J_k(K) < A(k)−T(0,0) = m(k).
*B2: τ₂ ≤ −κ.* Let υ := −τ₂ ∈ [κ,τ₁], u := sin υ ∈ [k,a]; p₂ = (−√(1−u²),u). Let z = (x_z,y_z) be the lowest point of the left boundary at which x_l attains its minimum over [k,y_t]. For y > u: x_l(y) ≥ −√(1−y²) > −√(1−u²) = x_l(u); so k ≤ y_z ≤ u and x_z ≤ −√(1−u²). Let Λ' be the part of ∂K from z through the
lowest points to p₁, h := y_z−k. For k < y < y_z, −x_l'(y) ≥ 0 is non-increasing in y (x_l is convex). So by Lemma I.5(b) the part of Λ' above the level k contributes ≤ ½h√(h²+X²), X = x_l(k)−x_z ≤ X_C := the same quantity for the chord [z,p₁] (Λ' is on its lower left side); this is ≤ the contribution of the part of [z,p₁]
above the level k. The rest of Λ', preceded by a horizontal segment on the level k (cost 0), costs at least the rest of [z,p₁] by Lemma I.5(a). Hence ∫_{Λ'}(y−k)ds ≤ ∫_{[z,p₁]}(y−k)ds = −|z−p₁|(k+½(a−y_z)). With Lemma I.4:
 J_k(K) ≤ A(k)−½h²+e_R−½(k+a)²−|z−p₁|(k+½t), t := a−y_z ∈ [0,1).
The horizontal distance of z and p₁ is ≥ √(1−u²)+√(1−a²) ≥ 2√(1−a²), so |z−p₁|² ≥ 4(1−a²)+(2a−t)² = 4−4at+t² ≥ (2−t)². Now (2−t)(k+½t) = 2k+t−kt−½t², ½(k+a)² = ½(2k+h+t)² ≥ 2k²+2kt+½t²+½h², and by (I.6) e_R ≤ ¼(h+t)² ≤ ½h²+½t. Adding up,
 A(k)−J_k(K) ≥ 2k+2k²+½h²+t(½+k) (I.8), and this is ≥ 2k+2k² > 2k+2q(0) = T(0,0). (If y_t = k, then h = 0, e_R = 0 and the same holds without A(k).) So J_k(K) < m(k).

**Case C: y_t < k.** L(K) ≥ 4: K contains a diameter of B or an inscribed triangle with angles α,β,γ ≤ π/2, whose perimeter is 2(sin α+sin β+sin γ) ≥ 4 (concave function on {α+β+γ = π, 0 ≤ α,β,γ ≤ π/2}, value 4 at the extreme points (π/2,π/2,0)). For every k' the body K_{k'} lies in the upper half of B, so L(K_{k'}) ≤ π+2.
If y_t = 0: J_k(K) ≤ −kL(K) ≤ −4k. By Lemma I.3(d), m(k) ≥ A(k)−2k−2(kκ−1+cos κ) = 2−(π+2)k > −4k, since k < 1. If 0 < y_t < k: Cases A, B at the level y_t give J_{y_t}(K) ≤ m(y_t)−A(y_t), so J_k(K) = J_{y_t}(K)−(k−y_t)L(K) ≤ m(y_t)−A(y_t)−4(k−y_t).
K_{y_t} (top height 1, contact points ±(1,0)) is in Case A for the level k, so m(k) ≥ J_k(K_{y_t}) = m(y_t)−(k−y_t)L(K_{y_t}) ≥ m(y_t)−(k−y_t)(π+2). Finally A(y_t) ≥ A(k)+2arccos(k)(k−y_t) > (π−2)(k−y_t), as A' = −2arccos and 2arccos 0.78 = 1.352… > π−2. So J_k(K) < m(k). ∎ (Theorem I(a))

## I.4 Proof of (b), (c), (d)

**Lemma I.7.** Write L_k := L(K_k) (4 ≤ L_k ≤ π+2). For 0 < k < k' ≤ 0.78: (k'−k)L_{k'} ≤ m(k)−m(k') ≤ (k'−k)L_k. So m is continuous and strictly decreasing, L_k is non-increasing, and ϕ(k) := 2m(k)+kL_k is strictly decreasing.
*Proof.* By (a), m(k) ≥ J_k(K_{k'}) = m(k')+(k'−k)L_{k'} and m(k') ≥ J_{k'}(K_k) = m(k)−(k'−k)L_k. Then ϕ(k')−ϕ(k) ≤ −2(k'−k)L_{k'}+k'L_{k'}−kL_k = −(k'−k)L_{k'}−k(L_k−L_{k'}) < 0. ∎
Checks C1, C2 (interval arithmetic, Section C): m(0.38900467694) > 0 > m(0.38900467695); ϕ(0.77724677) > 0 > ϕ(0.77724678); so m has exactly one zero k₄ and ϕ exactly one zero k₃ in (0,0.78], k₄ < k₃.

**(b)** Let K have o = 0, R = 1; rotate K so that b = c(∂K) = (0,b_y), b_y ≥ 0. By (a), L(K)(b_y−k₄) = J_{k₄}(K) ≤ m(k₄) = 0, with equality only for K_{k₄}. The general case follows by scaling. ∎

**(c)** Position as in (b), τ₁ ≥ |τ₂|, s = (τ₁+τ₂)/2, δ = (τ₁−τ₂)/2. If s = 0, then p₁ = −p₂, D = 2 and (b) gives the claim, with equality only for K_{k₄} (D(K_{k₄}) = 2). Let s > 0. D ≥ |p₁−p₂| = 2cos s and D ≥ √3 (Jung), so k' := k₄max{cos s,√3/2} ≤ (k₄/2)D. We show J_{k'}(K) < 0; then
b_y < k' ≤ (k₄/2)D. By Lemma I.7, m(k') ≤ (π+2)(k₄−k') =: E, and since (π+2)k₄/2 < 1.0001: E ≤ 1.0001s² and E ≤ (π+2)k₄(1−√3/2) < 0.27. Also 0.336 < k' ≤ k₄, κ' := arcsin k' < 0.4. If y_t < k', J_{k'}(K) < 0 is trivial. Let y_t ≥ k'.
*Case A* (τ₁ < κ'; so s < 0.4). In Step 1 of Lemma I.6, u ≤ 2κ' < 0.8, v < 0.4: ∂_sT ≥ cos v(2cos v−1)+cos u > 0.92·0.84+0.69 > 1.4. So J_{k'}(K) ≤ A(k')−T(τ₁,τ₂) ≤ m(k')−1.4s ≤ 1.0001s²−1.4s < 0.
*Case B1.* By (I.7) and the lines after it, with 2q(0) ≤ 1.064k'²: J_{k'}(K) ≤ m(k')+2q(0)−k'²−¼(a²+b²)−sin 2s cos δ ≤ E+0.064k'²−¼(a²+b²)−sin 2s cos δ. Here cos δ ≥ sin s, a² ≥ k'², and a²+b² = 2(sin²s cos²δ+cos²s sin²δ) ≥ 2sin⁴s. If s ≤ π/6: sin 2s cos δ ≥ 2sin²s cos s ≥ 2(0.911)(0.866)s² > 1.5s²
and 0.064k'² < ¼a², so J < 0. If s > π/6, with X = sin²s ∈ [¼,1]: 2X√(1−X)+½X² ≥ 0.43 > 0.27+0.064·0.152, so J < 0. (X√(1−X) is concave; so 2X√(1−X) ≥ min{0.433,0.75} on [¼,¾], and on [¾,1] it is ≥ 3(1−X), where 3(1−X)+½X² ≥ ½.)
*Case B2.* By (I.8): J_{k'}(K) ≤ m(k')+2q(0)−2k'²−t(½+k') < E−0.836t, and t ≥ a−u = sin τ₁−sin υ = 2sin s cos((τ₁+υ)/2) ≥ 2sin²s (τ₁ ≤ π/2). If s ≤ π/6: 0.836·2·0.911s² > 1.5s² > E. If s > π/6: 0.836·½ > 0.41 > 0.27 > E. So J < 0. ∎

**(d)** By (a), M(K) = J_k(K)+kL(K) ≤ m(k)+kL(K) for all K with o = 0, R = 1 and 0 < k ≤ 0.78. If m(k) < 0, i.e. k > k₄, put C(k) := πk²/(4|m(k)|). The quadratic polynomial (C(k)/π)L²−kL−m(k) in L has discriminant k²+4C(k)m(k)/π = 0, so it is ≥ 0:
 M(K) ≤ C(k)L(K)²/π, i.e. b_y = M/L ≤ C(k)·L/π = C(k)w̄(K). (I.9)
The centroid c(∂K_k) lies on the y-axis, and its height is k/2 iff M(K_k) = kL_k/2 iff m(k) = −kL_k/2 iff ϕ(k) = 0 iff k = k₃ (Lemma I.7, C2; k₃ ∈ (k₄,0.78]). For k = k₃: |m(k₃)| = k₃L_{k₃}/2, so C(k₃) = πk₃/(2L_{k₃}) = C₃. (I.9) with k = k₃ and rotation give |b−o| ≤ C₃w̄(K). Equality implies
J_{k₃}(K) = m(k₃), so K = K_{k₃} by (a) (up to rotation); conversely b_y(K_{k₃}) = k₃/2 = C₃L_{k₃}/π. Applying (I.9) with any k ∈ (k₄,0.78] to K_{k₃} gives C₃ ≤ C(k), so C₃ = min C(k). ∎ (Theorem I)

# PART II. THEOREM II

(Working notes first; the proof is in II.1–II.4.)

L = 2π, D := ∫y ds − ∫y dθ = 2π(b_y−s_y), θ = angle of the outer normal from the upward vertical. Claim D ≤ D₆ := 4πC₆ = 0.72762….
Tool: slices y = const; for each side w_Λ(t,θ) = [t−Λ(1+cos θ)]/sin θ − θ. Flat bottom: D ≤ B(H) := πH+2∫₀^H sup_θ w_{H/2}(t,θ)dt, B'(H) = ½(2π−L(H)).
General lower arc: split off the part M with slopes ≤ ϑ_*, reference level c = mean height of the end points of M; the steep parts are harmless if Λ ≤ (π/2−ϑ_*)tan ϑ_*.

Notes, continued (22:20). Complete scheme found: multipliers Λ (perimeter plus width) and ν (perimeter minus width) for the two identities 2e_T+Σ∫dy/τ_i+ℓ_M−W_M = 2π, Σ∫τ_i dy+ℓ_M+W_M = 2π (τ = tan(θ/2));
then D−D₆ ≤ B^ν(Λ)−2ν(π−ℓ_M)+R(ℓ_M)−D₆ with explicit B^ν, R. Two regions: ℓ_M large → D ≤ B⁰(Λ) ≤ D₆; ℓ_M smaller → strict inequality, to be checked for explicit functions of (Λ,ℓ) by ball arithmetic.

## II.1 Notation, K₆, and the identity

It suffices to treat bodies with L(K) = 2π (w̄ = 2) and to bound (c(∂K)−s(K))·e for e = (0,1) (rotate K). θ ∈ [−π,π] is the angle of an outer normal (sin θ,cos θ) with the upward vertical, y(θ) the height of the boundary point with this normal. s(K) is the curvature centroid:
s_y = (1/π)∫h cos θ dθ = (1/2π)∫y(θ)dθ (y(θ) = h cos θ−h' sin θ). So D(K) := ∫_{∂K}y ds−∫_{−π}^π y(θ)dθ = 2π(b−s)_y. Since L = 2π, D is translation invariant.
**Claim: D(K) ≤ D₆ := 4πC₆, with equality only for the translates of K₆.** This is Theorem II: (b−s)·e ≤ 2C₆ = C₆w̄ for every direction e.

**Lemma II.1.** ℒ(φ) := φ+2sin φ+cos φ·G(φ)−π has exactly one zero φ₆ in (0,π/2). L(K₆) = 2π, D(K₆) = D₆.
*Proof.* ℒ' = 2+2cos φ−sin φ G, ℒ'' = −2sin φ−cos φ G−tan φ < 0, ℒ(0) = −π < 0, ℒ(π/2−) = 2−π/2 > 0: a concave function with these end values has exactly one zero. The arc of K₆ has length 2φ₆+2sin φ₆ and width 2(sin φ₆+cos φ₆G) = 2(π−φ₆−sin φ₆) = a₆, so K₆ is closed and L = 2π.
Put C = cos φ₆ and the base on y = 0: on the arc y = 1−C+cos θ−C/cos θ, so D(K₆) = ∫_{−φ₆}^{φ₆}y·C cos^{−2}θ dθ = 2C[(1−C)tan φ₆+G−(C/2)(tan φ₆/C+G)] = sin φ₆(1−2C)+(2−C)CG, and CG = π−φ₆−2sin φ₆ gives (2−C)(π−φ₆)−3sin φ₆ = D₆. ∎

**Slices.** Let 0 = min y, H = max y on K, e_T ≥ 0 the length of the top edge. For i ∈ {right, left} and a.e. y ∈ (0,H) let θ_i(y) ∈ (0,π) be the angle between the upward vertical and the outer normal on the side i at height y; it is non-increasing in y. τ_i := tan(θ_i/2).
Let M be a subarc of ∂K containing all lowest points, from E_L (left, height e_L) to E_R (right, height e_R), and ϑ_* ∈ [0,π/2) such that the slope angles satisfy |α| ≤ ϑ_* on M, while θ_i(y) ≤ π−ϑ_* for y > e_i. Let ℓ be the length and W_M the horizontal extent of M,
α(s) ∈ [−ϑ_*,ϑ_*] the (non-decreasing) slope angle on M, s the arc length from E_L. Going down on a side, dx = cot θ_i|dy|, ds = |dy|/sin θ_i; 1/sin θ±cot θ = τ^{∓1}. Hence W_M = e_T+Σ_i∫_{e_i}^H cot θ_i dy and
 2e_T+Σ_i∫_{e_i}^H dy/τ_i+(ℓ−W_M) = 2π, (2.1) Σ_i∫_{e_i}^H τ_i dy+ℓ+W_M = 2π. (2.2)
Layer-cake: ∫₀^π(y(θ)−c)dθ over the right side = π(e_R−c)+∫_{e_R}^Hθ_R dy−∫₀^{e_R}(π−θ_R)dy; the same on the left. Σ_i∫₀^{e_i}(π−θ_i)dy = ∫_M|α||sin α|ds, ℓ−W_M = ∫_M(1−cos α)ds.
Fix c ∈ [0,H), ν ≥ 0, Λ := (H−c)/2, Λ⁺ := Λ+ν. D = ∫(y−c)ds−∫(y−c)dθ; subtract Λ·[(2.1)] and add ν·[(2.2)]. With t = y−c the result is
 D = 2πΛ−2ν(π−ℓ)+Σ_i{∫_{e_i−c}^{2Λ}w(t,θ_i)dt−π(e_i−c)}+∫_M(y−c)ds+∫_M α sin α ds−Λ⁺∫_M(1−cos α)ds, (2.3)
 w(t,θ) := t/sin θ−θ−Λ/τ+ντ = −(2Λ−t)/(2τ)+tτ/2−2arctan τ+ντ, τ = tan(θ/2). (The terms with e_T cancel: (H−c)e_T−2Λe_T = 0.)

## II.2 The pointwise maximum and the steep parts

Assume 0 < Λ, Λ⁺ = Λ+ν < 1. For t ≤ 2Λ let Ψ(t) = Ψ^ν_Λ(t) := sup{w(t,θ): 0 < θ ≤ π/2} (τ ∈ (0,1]), h := π+Ψ, B^ν(Λ) := 2πΛ+2∫₀^{2Λ}Ψ^ν_Λ dt.

**Lemma II.2.** (a) Ψ is convex in t, and h(t₂)−h(t₁) ≥ t₂−t₁ for t₁ < t₂. For t < 2Λ the supremum is attained exactly at τ² = x, the smaller positive root of (t+2ν)x²−(4−2Λ−2ν)x+(2Λ−t) = 0 (the only root in (0,1)).
(b) If ν = 0 and Λ = 1−cos φ, the maximizer is cos θ_*(t) = ½[(t−Λ)+√((t−Λ)²+4(1−Λ))], θ_*(0) = φ, h' = 1/sin θ_* is increasing and convex in t, h(0) = π−φ−sin φ.
(c) If Λ⁺ ≤ (π/2−ϑ_*)tan ϑ_*, then w(t,θ) ≤ Ψ(t) also for π/2 ≤ θ ≤ π−ϑ_*, strictly if the inequality for Λ⁺ is strict or θ = π/2, t < 2Λ. (d) B⁰(Λ) ≤ D₆ for 0 < Λ < 1, with equality only for Λ = Λ₆ := 1−cos φ₆.
*Proof.* (a) Ψ is a supremum of affine functions of t with slopes 1/sin θ ≥ 1. ∂_τw = (2Λ−t)/(2τ²)+t/2−2/(1+τ²)+ν has the sign of P(x) := (t+2ν)x²−(4−2Λ−2ν)x+(2Λ−t), x = τ²; P(0) > 0, P(1) = 4(Λ⁺−1) < 0, P is quadratic (or affine), so P has exactly one zero in (0,1), + before and − after it.
(b) ν = 0: ∂_θw·sin²θ = X²−(t−Λ)X−(1−Λ), X = cos θ; this gives θ_*, and at t = 0: X = 1−Λ. h' = 1/sin θ_* (envelope). cos θ_* = ½[z+√(z²+4(1−Λ))], z = t−Λ, is increasing and convex in t, with values in (0,1) for t < 2Λ, and X ↦ (1−X²)^{−1/2} is increasing and convex on (0,1). h(0) = π+w(0,φ).
(c) Let ϑ = π−θ ∈ [ϑ_*,π/2]. Then w(t,ϑ)−w(t,π−ϑ) = π−2ϑ−Λ⁺(cot(ϑ/2)−tan(ϑ/2)) = 2[(π/2−ϑ)−Λ⁺cot ϑ] ≥ 0, because (π/2−ϑ)tan ϑ is increasing on (0,π/2): its derivative times cos²ϑ is ½[(π−2ϑ)−sin(π−2ϑ)] > 0. For θ = π/2 (τ = 1) the maximum in (a) is not attained at τ = 1.
(d) Let ν = 0, H = 2Λ, B(H) := B⁰(H/2) = πH+2∫₀^HΨ⁰_{H/2}(t)dt. Ψ⁰_{H/2}(H) = sup_τ(Hτ/2−2arctan τ) = 0 (Λ < 1), and ∂_ΛΨ = −1/τ_*. So B'(H) = π−∫₀^H dt/τ_*(t). By (b) t = cos θ_*−(1−Λ)/cos θ_*+Λ, i.e. the slices θ_*(t) describe the arc with radius of curvature 1+cos φ/cos²θ, |θ| ≤ φ,
and by (2.1) (which holds for every body with L(K) on the right side; here e_T = 0, M horizontal) 2∫₀^Hdt/τ_* is the perimeter of the body with this arc and a horizontal base, 2(φ+sin φ)+2(sin φ+cos φ G(φ)) = 2(ℒ(φ)+π). So B'(H) = −ℒ(φ), cos φ = 1−H/2. By Lemma II.1, B increases for φ < φ₆ and decreases for φ > φ₆. For φ = φ₆ all inequalities used for
an upper bound of D are equalities for K₆ ((2.3) with ν = 0, c = 0, M = base, ρ_M = 0): B(H₆) = D(K₆) = D₆. ∎

**Lemma II.3 (choice of M).** Let Λ_M := (H−c_M)/2, c_M := (e_L+e_R)/2, y₀(ϑ) := (π/2−ϑ)tan ϑ, and let ϑ(y) be the inverse function of y₀ on [0,1). For every K at least one of the following holds:
 (S1) there is M with ϑ_* = ϑ(Λ_M+0.1) and 0 < Λ_M ≤ 0.7; (S2) there is M with ϑ_* = ϑ(Λ_M) and 0.7 ≤ Λ_M ≤ 0.9; (S3) there is M with ϑ_* = ϑ(0.9) and Λ_M ≥ 0.9.
*Proof.* Start with ϑ = 0 and M = the set of lowest points; increase ϑ to π/2 and let M grow continuously so that always {|α| < ϑ} ⊂ M ⊂ {|α| ≤ ϑ} (when there are edges of slope angle exactly ϑ, keep ϑ fixed and move the end points of M continuously along them). Along this path ϑ and c_M are non-decreasing and continuous, so
Δ_ν := y₀(ϑ)−ν−Λ_M is continuous and non-decreasing, and it is negative at the start. If Λ_M ≥ 0.9 for some M with ϑ = ϑ(0.9), (S3) holds. Otherwise Δ₀ > 0 at ϑ(0.9), so Δ₀ = 0 for some M₀ with y₀(ϑ₀) = Λ_{M₀} < 0.9. If Λ_{M₀} ≥ 0.7, (S2) holds. If Λ_{M₀} < 0.7 < 0.8, then ϑ₀ < ϑ(0.8), and at
ϑ(0.8) we have Λ_M ≤ Λ_{M₀} < 0.7, Δ_{0.1} > 0; so Δ_{0.1} = 0 for some M₁ with y₀(ϑ₁) = Λ_{M₁}+0.1 ≤ 0.8: (S1). (Λ_M > 0, since c_M < H.) ∎

## II.3 The middle part M

Let g := sin α(s) (non-decreasing, |g| ≤ σ := sin ϑ_*), u := (e_R−e_L)/2, w.l.o.g. u ≥ 0; ∫_M g ds = 2u, ḡ := 2u/ℓ ∈ [0,σ], Γ := ∫_M|g−ḡ|ds. For 0 ≤ Λ⁺ < 1 let j(α) := α−Λ⁺tan(α/2) (odd, increasing on |α| ≤ π/2), j_* := j(ϑ_*),
 J₁ := j'(ϑ_*)/cos ϑ_* = (1−Λ⁺/(1+cos ϑ_*))/cos ϑ_*, a := j_*+½σ(J₁−1+Λ⁺/2).

**Lemma II.4.** With c = c_M:
 ρ_M := ∫_M(y−c_M)ds+∫_Mα sin α ds−Λ⁺∫_M(1−cos α)ds ≤ Γ(a−ℓ/4)+ℓḡ²j_*/σ, and Γ ≤ ℓ(σ²−ḡ²)/σ. (2.4)
*Proof.* (i) Partial integration: ∫_M(c_M−y)ds = ∫₀^ℓ(s−ℓ/2)g ds = ∫(s−ℓ/2)(g−ḡ)ds. Let s₁ be the point where g−ḡ changes sign. As ∫(g−ḡ) = 0, this equals ∫|s−s₁||g−ḡ|ds; on [s₁,ℓ] and on [0,s₁] both factors are monotone in the same sense, so by Chebyshev's inequality it is
≥ ½(ℓ−s₁)·½Γ+½s₁·½Γ = ℓΓ/4. (ii) α sin α−Λ⁺(1−cos α) = j(α)g, and ∫j(α)g = ∫j(α)(g−ḡ)+ḡ∫j(α) ≤ j_*Γ+ḡ∫_Mj(α)ds. (iii) Let 𝒥(g) := j(arcsin g). 𝒥' = 1/X−Λ⁺/(X(1+X)), X = cos α, is decreasing in X: X²(1+X)²·d𝒥'/dX = −(1+X)²+Λ⁺(1+2X) ≤ −X² < 0. So 𝒥' is even, increasing in |g|,
between 𝒥'(0) = 1−Λ⁺/2 and J₁. Hence 𝒥(g) ≤ 𝒥(ḡ)+J₁(g−ḡ)₊−𝒥'(0)(ḡ−g)₊, and ∫_Mj(α)ds ≤ ℓ𝒥(ḡ)+½Γ(J₁−𝒥'(0)); 𝒥 is convex on [0,σ], 𝒥(0) = 0, so 𝒥(ḡ) ≤ ḡj_*/σ. With ḡ ≤ σ in the Γ-term, (2.4) follows. (iv) |x−ḡ| is convex in x, so on [−σ,σ] it is at most its linear interpolation
[(σ−x)(σ+ḡ)+(σ+x)(σ−ḡ)]/(2σ); integrate with x = g. ∎

**Lemma II.5.** Let Λ⁺ = Λ+ν = y₀(ϑ_*) or (ν = 0) Λ ≤ y₀(ϑ_*), M as above, and let h̲ satisfy ∫₀^u[h(t)−h(−t)]dt ≥ h̲u². For ℓ ≥ 0 put R(ℓ) := ℓσ·max{a−ℓ/4, j_*−ℓσh̲/4, 0}.
 (a) If c = c_M, Λ = Λ_M: D(K) ≤ B^ν(Λ)−2ν(π−ℓ)+R(ℓ). (b) If ν = 0 and c = c_M+g₀, g₀ ≥ 0, Λ = Λ_M−g₀/2 > 0: D(K) ≤ B⁰(Λ)+R(ℓ)+g₀(2h(0)−ℓ)−g₀², with h̲ = 1.
 (c) Admissible values: h̲ = 1; h̲ = ½(1+h'(0)); h̲ = 1/sin φ if ν = 0, Λ = 1−cos φ.
*Proof.* (a) By Lemma II.2(a),(c), w(t,θ_i) ≤ Ψ(t) in (2.3). So D ≤ B^ν(Λ)−2ν(π−ℓ)−Σ_i∫₀^{e_i−c}h dt+ρ_M, and e_i−c = ±u: Σ_i∫₀^{±u}h = ∫₀^u[h(t)−h(−t)]dt ≥ h̲u² = h̲ℓ²ḡ²/4. By Lemma II.4, ρ_M−h̲ℓ²ḡ²/4 ≤ (a−ℓ/4)₊ℓ(σ²−ḡ²)/σ+ℓḡ²j_*/σ−h̲ℓ²ḡ²/4. This is affine in ḡ² ∈ [0,σ²], so it
is ≤ the maximum of the values (a−ℓ/4)₊ℓσ at 0 and ℓσ(j_*−h̲ℓσ/4) at σ². (b) Now e_i−c = ±u−g₀ and ∫_M(y−c)ds = ∫_M(y−c_M)ds−g₀ℓ. 𝓗(x) := ∫₀^xh is convex with 𝓗'' ≥ 1: 𝓗(u−g₀)+𝓗(−u−g₀) ≥ 2𝓗(−g₀)+u², and 𝓗(−g₀) ≥ −h(0)g₀+½g₀². (c) h has slopes ≥ 1, and slopes ≥ h'(0) for t > 0. For ν = 0, h' is
convex (Lemma II.2(b)), so h'(t)+h'(−t) ≥ 2h'(0) = 2/sin φ. ∎

## II.4 End of the proof of Theorem II

For Λ ∈ (0,0.7], ϑ_* = ϑ(Λ+0.1) let a₀, j₀ be the numbers a, j_* formed with ν = 0 (Λ⁺ = Λ), and ℓ_A(Λ) := max{4a₀, 4 sin φ·j₀/σ}, cos φ = 1−Λ.
**Checks (ball arithmetic; Section C):**
 N1: B^{0.1}(Λ)−0.2(π−ℓ)+R(ℓ) < D₆ for 0 < Λ ≤ 0.7, 0 ≤ ℓ ≤ ℓ_A(Λ), with ν = 0.1, ϑ_* = ϑ(Λ+0.1), h̲ = ½(1+h'(0)).
 N2: B⁰(Λ)+R(ℓ) < D₆ for 0.7 ≤ Λ ≤ 0.9, 0 ≤ ℓ ≤ 3.2, with ν = 0, ϑ_* = ϑ(Λ), h̲ = 1; and R(ℓ) = 0 for ℓ ≥ 3.2.
 N3: B⁰(0.9)+R(ℓ)+¼(2h(0)−ℓ)₊² < D₆ for 0 ≤ ℓ ≤ 3.2, with ν = 0, Λ = 0.9, ϑ_* = ϑ(0.9), h̲ = 1; and R(ℓ) = 0, 2h(0) < ℓ for ℓ ≥ 3.2.

*Proof of the Claim.* Let L(K) = 2π. Use Lemma II.3.
(S3) Take c = H−1.8 = c_M+g₀ with g₀ = 2(Λ_M−0.9) ≥ 0. Lemma II.5(b) with Λ = 0.9 and g₀(2h(0)−ℓ)−g₀² ≤ ¼(2h(0)−ℓ)₊² give D < D₆ by N3 (for ℓ > 3.2: D ≤ B⁰(0.9) < D₆, Lemma II.2(d)).
(S2) Lemma II.5(a) with ν = 0 and N2 give D < D₆ (for ℓ > 3.2: D ≤ B⁰(Λ) < D₆, since Λ₆ = 0.385 < 0.7).
(S1), ℓ ≤ ℓ_A(Λ), Λ = Λ_M: Lemma II.5(a) with ν = 0.1 and N1 give D < D₆.
(S1), ℓ > ℓ_A(Λ): the same M may be used with ν = 0, because Λ < Λ+0.1 = y₀(ϑ_*). As in the proof of Lemma II.5, with h̲ = 1/sin φ,
 D(K) ≤ B⁰(Λ)+Γ(a₀−ℓ/4)+ℓḡ²(j₀/σ−ℓ/(4 sin φ)) ≤ B⁰(Λ) ≤ D₆.
*Equality.* D(K) = D₆ is possible only in the last case, and then Λ = Λ₆, Γ = 0 and ḡ = 0 (both coefficients are negative). So g ≡ 0: M is a horizontal segment, M = the bottom edge, c = 0, H = 2Λ₆. Moreover w(t,θ_i(t)) = Ψ⁰(t) for a.e. t ∈ (0,H), i = right, left; by Lemma II.2(c) (strict case) and (a), θ_i(t) = θ_*(t). These are the slices of K₆. Finally (2.1) for K and for
K₆ gives 2e_T = 2π−2∫₀^Hdt/τ_* = 0. So K is a translate of K₆. ∎ (Theorem II)

For general K: scaling to w̄ = 2 and rotation give |s(K)−c(∂K)| ≤ C₆w̄(K), with equality exactly for the bodies similar to K₆; C₆ = D₆/(4π) = 0.05790233889….

# SECTION C. The computer-assisted checks (what exactly is verified)

Ball arithmetic of Arb (python-flint 0.9.0): every quantity is an interval that contains the true value; a check succeeds only if the inequality holds for the whole interval.
*Part I* (`checkI.py`, output `checkI_output.txt`; 200 bits). m(k) = A(k)−2k−2q(0) and L(K_k) by the closed formulas (F(v,c) of Lemma I.3; catenary length √((k)²−c²)−√((k−η)²−c²)); η is enclosed by a sign change of the increasing function G of Lemma I.1 (bisection to 10^{−40}).
 C1: m(0.38900467694) = +2.44…·10^{−12}, m(0.38900467695) = −4.89…·10^{−11}. C2: ϕ(0.77724677) = +2.64…·10^{−8}, ϕ(0.77724678) = −2.51…·10^{−8}; C₃ ∈ [0.2378825724, 0.2378825755], and by (I.9) C₃ ≤ C(0.77724677) < 0.237882573996.
 Part (a) of Theorem I and part (c) use no computer (only the values cos 1, sin ½, arccos 0.78 etc. to 3 digits).
*Part II* (`checkII.py`, output `checkII_output.txt`; 80 bits). Boxes [Λ₁,Λ₂]×[ℓ₁,ℓ₂]. (i) Upper bound of B^ν on [Λ₁,Λ₂]: with r = 2Λ−t, Ψ is a supremum over τ of −r/(2τ)+(2Λ−r)τ/2−2arctan τ+ντ: convex in r, non-decreasing in Λ, and ≤ 0 (it is ≤ sup[(Λ+ν)τ−2arctan τ] = 0). So
 B^ν(Λ) ≤ 2πΛ₂+2∫₀^{2Λ₁}Ψ(r;Λ₂)dr ≤ 2πΛ₂+2·(trapezoidal sum, 160 intervals; 4000 for N3), Ψ evaluated exactly by the root formula of Lemma II.2(a). (ii) ϑ(Λ+ν) is enclosed by bisection at the end points (it is increasing); σ, j_*, a, ℓ_A are evaluated on the box. (iii) R(ℓ) and −2ν(π−ℓ) are bounded on [ℓ₁,ℓ₂].
 (iv) h'(0) = (1+x)/(2√x) (x = τ² at t = 0) is decreasing in Λ, so h̲ is taken at Λ₂. N1: 350 intervals in Λ of length 0.002, ℓ-step 0.01: largest upper bound of (left side − D₆) is −0.0075. N2: 100 intervals of length 0.002, ℓ-step 0.01: −0.0310. N3: ℓ-step 0.001: −0.0184.

# SECTION N. Numerical tests (own programs)

1. `constants.py`: k₄ = 0.38900467694047…, k₃ = 0.77724677512827…, C₃ = 0.23788257399577…, φ₆ = 0.90824286216434…, C₆ = 0.05790233889496…: agree with the statements.
2. `supopt.py`, `refine.py` (polygons with N equally spaced normals, variables = support numbers, SLSQP): best values for N = 40, 80, 120, 160: b_y: 0.386978, 0.388629, 0.388857, 0.388927 (limit claimed 0.389005); b_y/w̄: 0.236868, 0.237692, 0.237807 (0.237883; the run N = 160 did not converge);
 (b−s)_y/w̄: 0.057443, 0.057791, 0.057854, 0.057875 (0.057902). All values are below the claimed constants and converge to them. A search over the triples of contact points moves towards two antipodal contact points.
3. `testI.py`: 6000 random polygons (many near K_k): J_k(K)−m(k) < 0 for k = 0.05, 0.2, 0.389, 0.6, 0.777, 0.78, and no violation of (b), (c), (d).
4. `testII.py`: 20000 random polygons (many near K₆): D(K) < D₆; Lemma II.5(a) tested 269156 times (ν = 0, 0.1, 0.2, many ϑ_*): no violation, smallest slack 0.0002.

# RECORD

Level 1 throughout; no level 2 request. Project files read: OWN_VM_RULES.md, CHECK_BRIEF.md, blind_inputs/n121_blind_statements_1.md. Not opened: targets/centres-planar-table/, n121_audit*, the sheet of N121, papers of the repository on centres.
Points for an auditor: Part I: Lemma I.6 (Step 1), Case B2, part (c); Part II: identity (2.3), Lemma II.3 (choice of M), Lemma II.4, checks N1–N3. Quoted from memory: Jung's theorem, monotonicity of the surface area of convex bodies, Chebyshev's inequality.
Started Tue Dec 29 09:11:57 PM PST 2026; finished Tue Dec 29 10:10:39 PM PST 2026.
