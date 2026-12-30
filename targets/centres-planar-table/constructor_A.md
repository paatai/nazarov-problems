Curated by Paata Ivanisvili

# Constructor A, N121: the seven open planar entries of the table

STATUS LINE: see Section 0.2 (ledger). Times are Pacific time, 29/30 December 2026.

## 0. Setting

### 0.1 Notation
K is a convex body in the plane (compact, convex, interior points). L = L(K) is its perimeter, w̄ = L/π its mean width, D its diameter, R its circumradius, o its circumcentre, g = c(K) its centroid, b = c(∂K) the centroid of its boundary (arc length measure), s = s(K) = (1/π)∫ h_K(u) u du its Steiner point. B is the closed unit disc with centre 0. Points are written (x,y).

"Contact points" are the points of K on the circumscribed circle; o is in their convex hull. The converse is also true: if K lies in a disc with centre o and o is in the convex hull of the points of K on the bounding circle, then this disc is the circumscribed disc.

---
# PART I. Boundary centroid and circumcentre (cases (2), (3), (4))

## I.1 Statement

For 0 < k < 1 put κ = arcsin k ∈ (0,π/2) and A(k) = 2√(1−k²) − 2k arccos k; this is ∫(y−k) ds over the arc {z ∈ ∂B : y ≥ k}.

**The curves x_τ.** Let 0<k<1 and −κ<τ<κ. If sin τ ≤ −k/2 put η = −sin τ. If sin τ > −k/2 let η = η(k,τ) ∈ (k/2,k) be the solution of
 (1.1)  cos τ − √(1−η²) = ∫_{−sin τ}^{η} c dy/√((k−y)²−c²),  c = η(k−η).
(Lemma I.1: there is exactly one.) Let x_τ(y) = √(1−y²) for η ≤ y ≤ k, and x_τ(y) = √(1−η²) + ∫_y^η c dy'/√((k−y')²−c²) for −sin τ ≤ y ≤ η. So the graph {(x_τ(y),y)} starts at the point (cos τ,−sin τ) of the unit circle, follows the arc of the catenary k − y = c·cosh((x−x*)/c), which is tangent to the circle at the height η, and then follows the circle up to the height k. In closed form the right side of (1.1) is c[arccosh((k+sin τ)/c) − arccosh(1/η)].

**The body K_k.** For τ = 0 the curve starts at (1,0). Let K_k be the convex body bounded by the chord [−1,1]×{0}, the curve {(x_0(y),y): 0≤y≤k}, its mirror image in the y-axis, and the arc {z∈∂B: y≥k}. K_k is contained in the upper half of B and contains (±1,0); so o = 0, R = 1, D = 2. Let
  m(k) = ∫_{∂K_k}(y−k) ds .

**Theorem I.** (a) For every 0<k≤0.78 and every convex body K with circumcentre 0 and circumradius 1
     ∫_{∂K}(y−k) ds ≤ m(k),
 with equality only for K = K_k.
(b) [case (4)] m has exactly one zero k₄ in (0,0.78]; k₄ = 0.38900467694…, and |c(∂K)−o| ≤ k₄ R for every K. Equality holds exactly for the bodies similar to K_{k₄}.
(c) [case (2)] |c(∂K)−o| ≤ (k₄/2) D for every K, k₄/2 = 0.19450233847…; equality exactly for the bodies similar to K_{k₄}.
(d) [case (3)] There is exactly one k₃ ∈ (k₄,0.78] such that c(∂K_{k₃}) = (0,k₃/2); k₃ = 0.77724677…. For every K
     |c(∂K)−o| ≤ C₃ w̄(K),  C₃ = π k₃/(2 L(K_{k₃})) = min_{k₄<k≤0.78} π k²/(4|m(k)|) = 0.23788257399…,
 with equality exactly for the bodies similar to K_{k₃}.

So in the three cases the constants are given by explicit functions of one parameter. (The convex hulls of (±1,0) and an arc, which are extremal for c(K), o and for s(K), o, are not extremal here: they give 0.388996… and 0.237793….)

In the whole of Part I: o = 0, R = 1, K ⊂ B. For a unit vector direction we may rotate K; so for (b)–(d) it suffices to bound the second coordinate b_y of b = c(∂K), and ∫_{∂K}(y−k)ds = L(K)(b_y−k).

## I.2 The curves x_τ

Let 𝒳(τ) be the set of all absolutely continuous x: [−sin τ,k] → ℝ with x(−sin τ) = cos τ and x(y) ≤ √(1−y²), and E(x) = ∫_{−sin τ}^k (k−y)√(1+x'(y)²) dy. The value x(k) is not prescribed.

**Lemma I.1.** (1.1) has exactly one solution η∈(k/2,k) if −k/2 < sin τ < k. We have x_τ ∈ 𝒳(τ), and E(x) ≥ E(x_τ) for all x∈𝒳(τ), with equality only for x = x_τ.

*Proof.* Write σ = sin τ. Let first σ > −k/2, and Φ(η) = ∫_{−σ}^η c dy/√((k−y)²−c²) − cos τ + √(1−η²), c = η(k−η), for k/2≤η<k; note c < k−η ≤ k−y. As c/√((k−η)²−c²) = η/√(1−η²),
  Φ'(η) = (k−2η) ∫_{−σ}^η (k−y)² ((k−y)²−c²)^{−3/2} dy < 0 for η>k/2.
For η→k we have c→0 and the integral c[arccosh((k+σ)/c) − arccosh(1/η)] → 0, so Φ → √(1−k²) − cos τ < 0, because |σ|<k. For η=k/2 we have c = k²/4 ≥ y(k−y), so the integrand, which is tan β with sin β = c/(k−y), is ≥ y/√(1−y²), with strict inequality for y≠k/2; hence Φ(k/2) > ∫_{−σ}^{k/2} y dy/√(1−y²) − cos τ + √(1−k²/4) = 0. So there is exactly one zero, and it is in (k/2,k).
*x_τ ∈ 𝒳(τ):* on [−σ,η] we have −x_τ' = tan β, sin β = c/(k−y), and for q(y)=√(1−y²) we have −q' = tan β°, sin β° = y. Now c − y(k−y) = (y−η)(y−(k−η)). So −x_τ' < −q' on (k−η,η) and −x_τ' > −q' for y<k−η. As x_τ=q at η, we get x_τ<q on [k−η,η)∩[−σ,η). As x_τ(−σ)=q(−σ), it follows that −σ<k−η, and on [−σ,k−η] the function q−x_τ is increasing and starts with 0. So x_τ≤q.
*Minimality:* let p(y) = (k−y)x_τ'/√(1+x_τ'²). Then p = −c on [−σ,η] and p = −y(k−y) on [η,k]; p is continuous, p(k)=0, and p' ≥ 0 on [η,k] since η≥k/2. (If σ≤−k/2, only the second formula occurs.) For x∈𝒳(τ) with E(x)<∞ let z = x−x_τ; z(−σ)=0 and z≤0 on [η,k]. By convexity of q↦√(1+q²)
  E(x)−E(x_τ) ≥ ∫ p z' dy = −c z(η) + [p z]_η^k − ∫_η^k p' z dy = −∫_η^k p'z dy ≥ 0 .
By strict convexity equality implies x'=x_τ' a.e. ∎

Let C(τ) = C_k(τ) = E(x_τ), and let β = β(τ)∈[0,π/2) be the angle with sin β = c/(k+sin τ), c = η(k−η). So (−sin β,cos β) is the direction of the curve x_τ at its starting point P = (cos τ,−sin τ).

**Lemma I.2.** C is continuously differentiable on (−κ,κ), and C'(τ) = D(τ) := (k+sin τ) cos(τ+β(τ)). Moreover
(i) 0 ≤ τ+β(τ) ≤ (κ+τ)/2 < κ; hence (k+sin τ) cos((κ+τ)/2) ≤ D(τ) ≤ k+sin τ;
(ii) if k≤0.78, then D is strictly increasing on {τ: |sin τ| ≤ 0.3, |τ|<κ}.

*Proof.* Let σ = sin τ > −k/2 and S = √((k+σ)²−c²) = (k+σ)cos β. The function η is continuously differentiable by the implicit function theorem. Differentiate (1.1): the terms with η' (from √(1−η²) and from the upper limit) cancel, and with I = ∫_{−σ}^η (k−y)²((k−y)²−c²)^{−3/2}dy we get
  (1.2)  c'(τ) I = −sin τ − tan β cos τ = −sin(τ+β)/cos β .
Now E(x_τ) = ∫_{−σ}^η (k−y)²((k−y)²−c²)^{−1/2}dy + ∫_η^k (k−y)(1−y²)^{−1/2}dy. Again the terms with η' cancel, and
  C'(τ) = (k+σ)² cos τ/S + c c' I = (k+σ)[cos τ/cos β − sin β sin(τ+β)/cos β] = (k+σ) cos(τ+β).
If σ<−k/2, then C(τ) = ∫_{−σ}^k (k−y)(1−y²)^{−1/2}dy, C' = k+σ, and β = −τ since c = −σ(k+σ). At σ=−k/2 both formulas agree.
(i) The curve x_τ stays in B and starts at P in the direction t=(−sin β,cos β); so 0 ≥ ⟨P,t⟩ = −sin(τ+β). As −x_τ' is nondecreasing in y, tan β is at most the mean slope (cos τ−cos κ)/(sin κ+sin τ) = tan((κ−τ)/2).
(ii) For σ<−k/2, D = k+σ. Let σ>−k/2, |σ|≤0.3. By (i) and (1.2) c'≤0. D = S cos τ − c sin τ, S' = ((k+σ)cos τ − cc')/S, hence
  D' = −σS + (k+σ)cos²τ/S − c cos τ − c' sin(τ+β)/cos β ≥ −σ₊(k+σ₊) + 1−σ² − k²/4 ≥ 1 − 0.09 − 0.153 − 0.324 > 0,
because S≤k+σ and c≤k²/4. D is continuous. ∎

## I.3 The position of the contact points, and three elementary facts

**Lemma I.3.** After a reflection in the y-axis, if necessary, K has contact points P₁ = (cos τ₁,−sin τ₁), P₂ = (−cos τ₂,−sin τ₂) with |τ₁| ≤ τ₂ ≤ π/2 (P₁=P₂=(0,−1) is possible).
*Proof.* Let q=(0,−q₀) be the lowest point of the y-axis in the convex hull of the contact points; q₀≥0 because 0 is in this hull. q lies on a segment between two contact points, one in x≥0 and one in x≤0, which have the form above with |τ_i|≤π/2 (if q is a contact point, then q=(0,−1), P₁=P₂=q). If cos τ₁+cos τ₂>0, the height of q is −sin(τ₁+τ₂)/(cos τ₁+cos τ₂) ≤ 0, so τ₁+τ₂≥0; the case τ₁=τ₂=−π/2 is impossible since then q=(0,1). By reflection we may assume τ₁≤τ₂. ∎

Fix such points and put σ_i = sin τ_i (so |σ₁|≤σ₂), τ = (τ₁+τ₂)/2 ∈ [0,π/2], δ = (τ₂−τ₁)/2 ∈ [0,π/2]. Then
 (1.3) P₁−P₂ = 2cos τ (cos δ, sin δ), σ₁+σ₂ = 2 sin τ cos δ, δ ≤ τ₂ ≤ π/2, δ ≤ π/2−τ.
Let h₊, −h₋ be the largest and the smallest height of points of K, and K = {−h₋≤y≤h₊, −x_L(y)≤x≤x_R(y)}, x_L, x_R concave. As P₁, P₂ are on the circle, x_R(−σ₁)=cos τ₁, x_L(−σ₂)=cos τ₂.

(F1) If y>|σ₁|, then x_R(y) ≤ √(1−y²) < cos τ₁ = x_R(−σ₁). So all maximum points of x_R are ≤|σ₁|; likewise all maximum points of x_L are ≤σ₂.

(F2) Let a curve γ join X and Y and lie on the closed side {⟨z−X,n⟩≤0} of the line XY, where n⊥XY has a nonnegative second coordinate, and let X,Y be in {y≤k}. Then ∫_γ (k−y)₊ds ≥ ∫_{[X,Y]}(k−y)ds. *Proof.* The orthogonal projection onto the line XY is 1-Lipschitz, does not decrease y at points of γ, and maps γ onto a set that contains [X,Y]. ∎

(F3) Let Ω ⊂ B∩{y≥k} be a convex set of the form {(x,y): x∈J, k≤y≤f(x)}. Then the integral of (y−k) over the part of ∂Ω in {y>k} is at most A(k). *Proof.* Rotate Ω about the line y=k. The result is a convex body {√((y−k)²+z²) ≤ f(x)−k}, since f−k is concave, and its surface area is 2π times this integral. It is contained in the convex body that is obtained in the same way from B∩{y≥k}, and the surface area is monotone for convex bodies. ∎

## I.4 The three estimates

**Proposition I.4.** Let 0<k≤0.78.
(A) If h₊≤k, then ∫_{∂K}(y−k)ds ≤ −k²−2k.
(B) If h₊>k and σ₂≥k, then ∫_{∂K}(y−k)ds ≤ A(k) − (k+σ₂)²/2 − V, where
   V = 2kσ₂/sin δ if σ₁≤−k,  and V = 2cos τ (k+sin τ cos δ) + (k+σ₁)²/2 if σ₁>−k.
  In both cases V≥2k, so the integral is at most A(k)−2k−2k².
(C) If h₊>k and σ₂<k, then ∫_{∂K}(y−k)ds ≤ Π(τ₁,τ₂) := A(k) − C(τ₁) − C(τ₂) − 2cos τ (k+sin τ cos δ).

*Proof.* The boundary arc of K from P₂ to P₁ through the lowest points lies below the line P₂P₁ (n=(−sin δ,cos δ)). If σ₁≥−k', where k'=min(k,h₊), then (F2) with k' gives
 (1.4)  ∫(k'−y)₊ds ≥ (k'+(σ₁+σ₂)/2)|P₁P₂| = 2cos τ (k'+sin τ cos δ) on this arc.

(A) Let s₀ = h₊ ≤ k; s₀≥0 and −σ₁≤s₀. The two arcs of ∂K from P₁ and from P₂ up to the height s₀ satisfy ∫(s₀−y)ds ≥ ∫(s₀−y)dy = (s₀+σ_i)²/2. With v = s₀+sin τ cos δ and (1.4), and with (a²+b²)/2≥((a+b)/2)²,
  ∫_{∂K}(s₀−y)ds ≥ 2v cos τ + v².
By (1.3) cos δ≥sin τ, so v≥s₀+sin²τ, and 2v cos τ+v² ≥ s₀²+2s₀(sin²τ+cos τ) ≥ s₀²+2s₀. As L(K)≥4 (Linhart's inequality w̄≥4R/π for d=2; see (e:lin) in Lemma 2.2 of the paper), ∫_{∂K}(k−y)ds ≥ s₀²+2s₀+4(k−s₀) = 4k−2s₀+s₀² ≥ 2k+k², because s₀²−2s₀ decreases on [0,1].

(B), (C). Let h₊>k and Ω = {(x,y'): k≤y'≤y for some (x,y)∈K}. Ω is convex and contained in B∩{y≥k}, so (F3) applies. If x_R has its largest maximum point y_M at a height >k, let M=(x_R(y_M),y_M) and say that there is an overhang on the right; then ∂Ω contains the vertical segment under M. Otherwise x_R is nonincreasing on [k,h₊]; put y_M=k, M=(x_R(k),k). Define y_{M'}, M' on the left in the same way. Between M and M' the upper boundary of K is also in ∂Ω. So
 (1.5)  ∫_{∂K}(y−k)ds ≤ A(k) − V_r − V_l,  V_r = ∫_{γ_r}(k−y)ds + (y_M−k)²/2, V_l = ∫_{γ_l}(k−y)ds + (y_{M'}−k)²/2,
where γ_r is the arc of ∂K from P₂ through the lowest points to M, and γ_l the arc from P₂ on the left side up to M' (these are the two arcs below M and M').

(O) *Observation.* Let an arc of ∂K be the graph of x_R over [y₁,y_M] with y₁<k, where x_R is nondecreasing if y_M>k, and let y_M−k≤k−y₁. Then ∫(k−y)ds + (y_M−k)²/2 ≥ (k−y₁)²/2. If y_M=k this is clear (ds≥dy). If y_M>k, then ρ=√(1+x_R'²) is nonincreasing, so (k−y)(ρ(y)−ρ(k))≥0 and ∫(k−y)ρdy ≥ ρ(k)∫(k−y)dy = ρ(k)[(k−y₁)²−(y_M−k)²]/2 ≥ [(k−y₁)²−(y_M−k)²]/2. The same is true for x_L.

*V_l:* by (O) with y₁=−σ₂ and (F1) (y_{M'}≤σ₂) we have V_l ≥ (k+σ₂)²/2 in all cases.

*V_r if σ₁>−k.* Then P₁ is below the level k, it is on γ_r, and the arc P₂→P₁ is in {y<k}; use (1.4) with k'=k for it. For the arc P₁→M use (O) with y₁=−σ₁; the condition holds: if there is an overhang, then k<y_M≤|σ₁|, so σ₁>k (because σ₁>−k) and y_M−k<k+σ₁. So V_r≥V.

*V_r if σ₁≤−k.* Then δ>0, and the segment P₂P₁ has a point X at the height k, |P₂X|=(k+σ₂)/sin δ. Let Z=(x_R(k),k). As X∈K, Z is to the right of X (or Z=X), so |P₂Z|≥|P₂X|, and γ_r contains the arc from P₂ to Z, which lies below the line P₂Z. By (F2) its contribution is at least (k+σ₂)|P₂Z|/2. Without an overhang V_r ≥ (k+σ₂)²/(2 sin δ) ≥ 2kσ₂/sin δ. With an overhang x_R is nondecreasing on [−σ₂,y_M] and, by concavity, for y>k its slope is at most (x_R(k)−x_R(−σ₂))/(k+σ₂) ≤ (x_R(k)+cos τ₂)/(k+σ₂); so ds/dy ≤ |P₂Z|/(k+σ₂) on the arc Z→M. As k<y_M≤|σ₁|≤σ₂,
 V_r ≥ (k+σ₂)|P₂Z|/2 − (|P₂Z|/(k+σ₂) − 1)(y_M−k)²/2 ≥ |P₂Z|/(2(k+σ₂))·[(k+σ₂)²−(σ₂−k)²] = 2kσ₂|P₂Z|/(k+σ₂) ≥ 2kσ₂/sin δ.

*V≥2k in (B).* If σ₁≤−k: σ₂=sin τ₂≥sin δ. Let σ₁>−k; V=(2k+σ₁+σ₂)cos τ+(k+σ₁)²/2 and σ₂≥k.
– σ₁≥0: cos²τ = (1+cos τ₁cos τ₂−σ₁σ₂)/2 ≥ (1−σ₁)/2, so cos τ≥(1−σ₁)/√2 and V ≥ (3k+σ₁)(1−σ₁)/√2+(k+σ₁)²/2. This is a concave quadratic polynomial in σ₁, equal to 3k/√2+k²/2>2k at 0 and to (1+k)²/2≥2k at 1.
– −k<σ₁=−r<0: for fixed τ₁ the derivative of (2k+σ₁+σ₂)cos τ with respect to τ₂, cos τ₂cos τ−½(2k+σ₁+σ₂)sin τ, decreases on [κ,π/2]; so V is a concave function of τ₂ and it suffices to check τ₂=κ and τ₂=π/2. For τ₂=κ, with d=k−r and κ−|τ₁|≤d/√(1−k²): V−2k ≥ (2k+d)(1−(κ−|τ₁|)²/8)+d²/2−2k ≥ d(1−3k²/(8(1−k²))) ≥ 0, as k≤0.78. For τ₂=π/2, cos τ=√((1+r)/2), and with φ(r)=(1+r)^{3/2}/√2−2r we get V−2k ≥ φ(r)−(k−r)(2−√2√(1+r)). Since φ'≤(3/(2√2))√1.78−2<−0.584 on [0,0.78], φ(r)≥φ(k)+0.584(k−r), and 2−√2√(1+r)≤2−√2<0.586; so V−2k ≥ φ(k)−0.002 ≥ φ(0.78)−0.002 > 0.11.

*(C).* As σ₂<k, by (F1) there is no overhang. The arc of ∂K from P₁ to M is the graph of x_R over [−σ₁,k]; this function belongs to 𝒳(τ₁) (a concave function that is upper semicontinuous on a closed interval is absolutely continuous there). So its contribution is ≥C(τ₁) by Lemma I.1, on the left we get ≥C(τ₂), and (1.4) with k'=k gives the last term. ∎

## I.5 The maximum of Π

**Lemma I.5.** Let 0<k≤0.78, τ₁+τ₂≥0, |sin τ_i|<k. Then Π(τ₁,τ₂)≤Π(0,0)=m(k), with equality only for τ₁=τ₂=0. If 0.33≤k≤0.39, then moreover Π(τ₁,τ₂) ≤ m(k)−1.6τ.

*Proof.* Π(0,0)=A(k)−2C(0)−2k=∫_{∂K_k}(y−k)ds by the definition of K_k. Let τ₁=τ−δ, τ₂=τ+δ, τ≥0; we may assume δ≥0, and then τ+δ<κ.
*First step:* for fixed δ, Π decreases in τ. The last term of Π is −(2k+σ₁+σ₂)cos τ=−2k cos τ−sin 2τ cos δ; so by Lemma I.2(i)
 −∂_τΠ = D(τ₁)+D(τ₂)−2k sin τ+2cos 2τ cos δ ≥ (2k+2 sin τ cos δ)cos κ−2k sin τ+2cos 2τ cos δ
    = 2cos δ·(1−2u²+u cos κ)+2k(cos κ−u),  u=sin τ∈[0,k).
If u≤cos κ, this is ≥2cos δ(1−u²)>0. If 0.33≤k≤0.39, then u<k, cos δ≥cos κ>0.92, and it is ≥2·0.92·(1−2·0.1521)+2·0.33·(0.92−0.39)>1.6. If u>cos κ, then k>1/√2, cos κ>0.625, δ<κ−τ<κ−(π/2−κ), so cos δ>sin 2κ=2k√(1−k²)>0.97, 1−2u²+u cos κ≥1−2k²+k√(1−k²)>0.27, and 2k(u−cos κ)≤2k(k−√(1−k²))<0.25; so −∂_τΠ>0.27.
*Second step:* Π(−δ,δ) decreases strictly in δ∈[0,κ): its derivative is D(−δ)−D(δ). If s=sin δ≤0.3, this is negative by Lemma I.2(ii) (for δ>0). If s>0.3, then by Lemma I.2(i) D(δ)−D(−δ) ≥ (k+s)cos κ−(k−s) = s(1+cos κ)−k(1−cos κ) ≥ 0.3·1.625−0.78·0.375 > 0. ∎

## I.6 Proof of Theorem I

*(a)* By Proposition I.4 and Lemma I.5 it remains to see that the bounds in (A) and (B) are smaller than m(k)=A(k)−2k−2C(0). The circular arc from (1,0) to the height k belongs to 𝒳(0), so C(0) ≤ ∫_0^k(k−y)dy/√(1−y²) = kκ−1+cos κ.
(B): A(k)−2k−2k²<m(k) means C(0)<k², and kκ−(1−cos κ)<k² is the inequality κ < sin κ+tan(κ/2), which is true because sin κ>2κ/π and tan(κ/2)>κ/2.
(A): −k²−2k<m(k) means 2C(0)<A(k)+k². As A(k)=2cos κ−πk+2kκ, we have A(k)+k²−2C(0) ≥ 2−πk+k² ≥ 2−0.78π+0.78²>0.15.
Equality in (a) is therefore possible only in case (C) with τ₁=τ₂=0 and with equality in every step of its proof: x_R=x_L=x_0 on [0,k] (Lemma I.1), the arc below is the segment [−1,1] (F2), and Ω=B∩{y≥k} (F3, strict monotonicity of the surface area). So K=K_k.

*(b)* For k<k' in (0,0.78] part (a) gives m(k) ≥ ∫_{∂K_{k'}}(y−k)ds = m(k')+(k'−k)L(K_{k'}) > m(k'). So m is strictly decreasing, and it is continuous since |m(k)−m(k')|≤2π|k−k'| by the same argument. The half-disc gives m(k)≥2−(π+2)k, so m>0 for k<2/(π+2)=0.38898…. Since C(0)≥∫_0^k(k−y)dy=k²/2, m(0.39)≤A(0.39)−0.78−0.1521<0.9290−0.9321<0. So there is exactly one zero k₄, and 0.3889<k₄<0.39. By (a) with k=k₄, b_y≤k₄ with equality only for K_{k₄}. As K may be rotated, this is (b).

*(c)* If D=2, (c) follows from (b); D(K_{k₄})=2. Let D<2, k=k₄D/2. We show ∫_{∂K}(y−k)ds<0. By Jung's theorem D≥√3, so 0.3368<k<0.39; and D≥|P₁−P₂|=2cos τ, so τ>0 and k≥k₄cos τ. We use Proposition I.4.
Case (A) is clear.
Case (C): K_k is contained in a half-disc, so L(K_k)≤2+π, and by (b) m(k) = ∫_{∂K_k}(y−k₄)ds+(k₄−k)L(K_k) ≤ (2+π)k₄(1−cos τ) ≤ 5.142·0.39·τ²/2 < 1.003τ². By Lemma I.5 the integral is ≤1.003τ²−1.6τ<0, since τ≤π/2.
Case (B): A'(k)=−2arccos k, arccos(0.3368)<1.2273, A(0.3889)<0.9315, A(0.3368)<1.0565. Hence A(k)≤1.0565 and A(k) ≤ 0.9315+2.4546·0.39(1−cos τ) ≤ 0.9315+0.9573(1−cos τ).
 (i) cos τ≥0.94: 2k+2k² ≥ 0.7778cos τ+0.3024cos²τ > 0.9315+0.9573(1−cos τ), because 0.3024x²+1.7351x−1.8888 is >0 for x≥0.94. So the integral is <0 by (B).
 (ii) cos τ<0.94, so τ>0.348, sin τ>0.341, and σ₁≤−k. Then τ₂=2τ−τ₁≥2τ+arcsin k>0.696+0.343=1.039, σ₂>0.861, V+(k+σ₂)²/2 ≥ 2·0.3368+(1.1978)²/2 > 1.39 > A(k).
 (iii) cos τ<0.94 and σ₁>−k. With v=k+sin τ cos δ we have V+(k+σ₂)²/2 ≥ 2v cos τ+v². By (1.3) cos δ≥sin τ; and δ=τ−τ₁<τ+arcsin 0.39<τ+0.4007. If 0.348<τ≤0.6, then cos δ≥cos 1.0007>0.539, v>0.3368+0.341·0.539>0.520, and 2v cos τ+v²>2·0.520·0.825+0.270>1.12. If τ≥0.6 and w=sin²τ≤0.7, then v≥0.3368+0.318, cos τ≥√0.3, and 2v cos τ+v²>0.717+0.428>1.14. If w≥0.7, then v²>1.036²>1.07. In all cases the sum is >A(k).

*(d)* K_k depends continuously on k. Let f(k)=b_y(K_k)−k/2. Then f(k₄)=k₄/2>0, and by (b) f(0.78)≤k₄−0.39<0. So there is k₃∈(k₄,0.78) with b_y(K_{k₃})=k₃/2; with L₃=L(K_{k₃}) this means m(k₃)=−k₃L₃/2. For every K, with I=∫_{∂K}y ds, part (a) gives
  I/L² ≤ k₃/L − k₃L₃/(2L²) = k₃/(2L₃) − (k₃L₃/2)(1/L−1/L₃)² ≤ k₃/(2L₃),
with equality only if K=K_{k₃}. As b_y/w̄=πI/L², this is (d). If k₃' is another number with the same property, both bodies K_{k₃}, K_{k₃'} maximize I/L², so they are equal and k₃=k₃'. Finally I/L² ≤ k/L−|m(k)|/L² ≤ k²/(4|m(k)|) for every k∈(k₄,0.78], with equality for K=K_{k₃}, k=k₃. ∎

**Remark.** The numerical values were computed with 30 digits (code_A/const34.py) and enclosed by interval arithmetic (code_A/enclose_partI.py). The proof itself uses no computer; the few decimal numbers in it are elementary.

---
# PART II. Steiner point and boundary centroid, relative to the mean width (case (6))

## II.1 Statement

Let G(φ) = ln((1+sin φ)/cos φ) = ∫_0^φ dθ/cos θ for 0≤φ<π/2.

**Theorem II.** The equation
 (2.0)  φ + 2 sin φ + cos φ·G(φ) = π
has exactly one solution φ₆ in (0,π/2), φ₆ = 0.90824286…. Let K₆ be the convex body that is bounded from below by a horizontal segment of length a₆ = 2(π−φ₆−sin φ₆) and from above by the convex arc whose radius of curvature at the point with the outer normal (sin θ,cos θ) is 1+cos φ₆/cos²θ, −φ₆≤θ≤φ₆. (This arc is the outer parallel curve at distance 1 of the catenary arc y = −cos φ₆·cosh(x/cos φ₆).) K₆ has perimeter 2π. For every convex body K in the plane
  |s(K)−c(∂K)| ≤ C₆ w̄(K),  C₆ = [(2−cos φ₆)(π−φ₆) − 3 sin φ₆]/(4π) = 0.05790233…,
with equality exactly for the bodies similar to K₆.

## II.2 The functional

Fix e=(0,1), u(θ)=(sin θ,cos θ); θ is the angle from e, clockwise. For a compact convex set K (segments are allowed, their boundary is counted twice) let S be its surface area measure on ℝ/2πℤ, i.e. S(A) is the length of the part of ∂K with outer normals u(θ), θ∈A. Then ∫dS=L, ∫u dS=0, and every measure S≥0, S≠0, with ∫u dS=0 belongs to such a set K, unique up to translation. Let N be nondecreasing with dN=S, N(θ+2π)=N(θ)+L, and M(θ)=N(θ)−Lθ/(2π). M is 2π-periodic and determined up to an additive constant. Put J(K)=L·⟨c(∂K)−s(K),e⟩.

**Lemma II.1.** ∫M sin θ dθ=∫M cos θ dθ=0 and J(K) = −½∫_0^{2π} M(θ)² cos θ dθ (for every choice of the constant).

*Proof.* The first claim: ∫cos θ dM=∫cos θ dS=0 and ∫sin θ dM=0; integrate by parts. So the right side does not depend on the constant. Both sides are continuous in K, so let K be a polygon. Let y(θ) be the height of the point of K with outer normal u(θ) (for θ not normal to an edge). Going clockwise along ∂K we have dy=−sin θ dN. As ∫x(θ)dθ = ∫(hu+h'u')dθ = 2∫hu dθ for the support points x(θ), s(K) is the mean of x(θ) over θ. Hence J=∫ȳ dN−(L/2π)∫y dθ=∫ȳ dM, where a bar means the mean of the two one-sided limits. From 0=∫d(yM)=∫ȳ dM+∫M̄ dy we get J=∫M̄ sin θ dN=∫M̄ sin θ dM+(L/2π)∫M sin θ dθ=½∫sin θ d(M²)=−½∫M²cos θ dθ. ∎

J is homogeneous of degree 2, and so is w̄². So Theorem II says: J(K)≤J₆:=(2−cos φ₆)(π−φ₆)−3 sin φ₆=0.72762… if L=2π, with equality only for K₆ (up to translation). Indeed w̄=2 if L=2π, and e may be the direction of c(∂K)−s(K).

*Existence.* The compact convex sets with 0∈K, L=2π, lie in a fixed disc; c(∂K) and s(K) are continuous functions on them (also at segments). So J has a maximum. By II.8 below J(K₆)=J₆>0.7276, and J=0 for segments. **From now on K is a maximizer of J among all sets with L=2π**, and S, N, M belong to it; dM=S−dθ. Let U=(−π/2,π/2) (upper normals) and D=(π/2,3π/2) (lower normals; there we write θ=π+ψ, |ψ|<π/2).

## II.3 First-order conditions

For every measure S'≥0 with ∫dS'=2π, ∫u dS'=0 (M' belongs to it)
 (2.1)  J(S')=J(S)−∫M(M'−M)cos θ dθ−½∫(M'−M)²cos θ dθ.
As (1−t)S+tS' is admissible, ∫M(M'−M)cos θ dθ≥0. Let W(θ)=∫_0^θ M cos θ'dθ' (2π-periodic by Lemma II.1). By parts ∫M cos θ(M'−M)dθ=−∫W d(S'−S), so ∫W dS'≤∫W dS=:2πm for all S'.

**Lemma II.2.** There are real numbers α, β, γ such that Δ(θ):=α+β cos θ+γ sin θ−W(θ)≥0 for all θ, and Δ=0 on supp S.
*Proof.* Let 𝒞⊂ℝ³ be the convex hull of the compact curve (sin θ,cos θ,W(θ)). It contains (0,0,m) and, by the last inequality, no point (0,0,m') with m'>m. Separate (0,0,m+ε) strictly from 𝒞: there is c∈ℝ³ with c·x<c₃(m+ε) on 𝒞; for x=(0,0,m) this gives c₃>0, say c₃=1. So W(θ)+c₁sin θ+c₂cos θ<m+ε for all θ; c₁, c₂ are bounded for ε→0. A limit gives W≤m−c₁sin θ−c₂cos θ. Integration against S gives equality S-a.e. ∎

If M is replaced by M+c, W is replaced by W+c sin θ. So we can choose the constant in M such that γ=0. Put B=−β. Then Δ is Lipschitz, with the one-sided derivatives
 (2.2)  Δ'(θ±)=B sin θ−M(θ±)cos θ.
By ∫M(M'−M)cos θ dθ=∫Δ dS' (as ∫(α+β cos θ)d(S'−S)=0 and ∫Δ dS=0), (2.1) becomes
 (2.3)  J(S')=J(S)−∫Δ dS'−½∫(M'−M)²cos θ dθ.
Moreover J=−½∫M W'dθ=½∫W dM=½∫W dS−½∫W dθ, and W=α−B cos θ−Δ, so
 (2.4)  2J(K)=∫_0^{2π}Δ(θ)dθ.

## II.4 The structure of a maximizer

**(a) S has no atoms in U.** At an atom θ₀∈U the function Δ has its minimum 0, so Δ'(θ₀−)≤0≤Δ'(θ₀+); but by (2.2) Δ'(θ₀+)−Δ'(θ₀−)=−S({θ₀})cos θ₀<0. So M is continuous and Δ is C¹ in U, and Δ=Δ'=0, i.e. M=B tan θ, on supp S∩U. Moreover S(U)>0; otherwise S(D)=0 by ∫cos θ dS=0, and K would be a segment.

**(b) supp S∩U is an interval I with end points θ₁<θ₂, and S=(1+B/cos²θ)dθ on I.** By (a) the set supp S∩U has no isolated points. Let (θ_a,θ_b) be a gap: θ_a,θ_b∈supp S∩U, S=0 between them. There P=M−B tan θ satisfies P'=−1−B/cos²θ, P(θ_a)=P(θ_b)=0 and ∫P cos θ dθ=−∫Δ'dθ=0. If B≥0 or B≤−1, then P is strictly monotone, which is impossible. If −1<B<0, then P changes its sign in the gap and vanishes at its ends, so P' has at least two zeros in the gap; as P'=0 only at ±β₀, cos²β₀=−B, there is only one gap and it contains ±β₀. Then an interval to the left of θ_a belongs to supp S, and there M=B tan θ, S=(1+B/cos²θ)dθ<0, a contradiction. So there is no gap. On I we have M=B tan θ and S=dM+dθ.

**(c) supp S∩D has at most three points.** If there were four, let I₁,…,I₄⊂D be disjoint neighbourhoods, and choose (x_i)≠0 such that η=Σx_i S|_{I_i} satisfies ∫dη=0, ∫u dη=0. For small |t| the measures S+tη are admissible, and M_{S+tη}−M=tM_η with M_η=0 outside D. So J(S+tη)=J(S)−t∫M M_η cos θ dθ+½t²∫_D M_η²|cos θ|dθ, and for one sign of t this is greater than J(S).
S(D)>0 because ∫cos θ dS=0. Let π+ψ₁,…,π+ψ_r (−π/2<ψ₁<…<ψ_r<π/2, 1≤r≤3) be the atoms in D and ℓ_j their masses.

**(d) Positions.** Put n(ψ)=M(π+ψ)+ψ for |ψ|<π/2; this is a step function with the jumps ℓ_j at ψ_j. With κ(x)=x+B tan x, (2.2) reads
 (2.5)  (d/dψ)Δ(π+ψ)=cos ψ·(n(ψ)−κ(ψ)).
Claim: (2.6)  n(ψ_j±)=κ(ψ_j)±ℓ_j/2.
*Proof.* Let θ_j=π+ψ_j. For small ε move the atom at θ_j to θ_j+ε and add a density ρ_ε, |ρ_ε|≤C|ε|, on a fixed compact interval inside I, where S has a positive density, such that the new measure S_ε satisfies ∫dS_ε=2π, ∫u dS_ε=0 (1, sin, cos are linearly independent on an interval). Then M_ε−M=∓ℓ_j+O(ε) between θ_j and θ_j+ε and O(ε) elsewhere. By (2.3) and since Δ=0 on I and at the other atoms,
 J(S_ε)−J(S)=−ℓ_jΔ(θ_j+ε)+½ℓ_j²|ε|cos ψ_j+O(ε²)≤0.
For ε↓0 and ε↑0 this gives Δ'(θ_j+)≥½ℓ_j cos ψ_j and Δ'(θ_j−)≤−½ℓ_j cos ψ_j. As Δ' jumps by ℓ_j cos ψ_j at θ_j, there is equality in both. Now use (2.5). ∎

## II.5 The multiplier B is positive

Suppose that B≤0, and put b=−B≥0. Let R₁=∫Δ over (θ₂,π+ψ₁), R₂=∫Δ over (π+ψ_r,2π+θ₁). By (2.4) 2J=R₁+R₂+∫_{ψ₁}^{ψ_r}Δ(π+ψ)dψ.

*Below.* Let Ψ(ψ)=π/2−ψ sin ψ−cos ψ; Ψ≥0 on [−π/2,π/2]. Between two consecutive atoms (2.5) gives Ψ−Δ(π+·)=const−n sin ψ+b cos ψ, a concave function of sin ψ, which is equal to Ψ≥0 at the atoms. So Δ(π+ψ)≤Ψ(ψ) on [ψ₁,ψ_r].

*On the right.* First let π/2∈supp S. Then Δ has a minimum at π/2, where it is differentiable with Δ'(π/2)=B; so B=0. If θ₂<π/2, then on (θ₂,π/2) M=−(θ−θ₂), Δ'>0, Δ(π/2)>0, a contradiction; so θ₂=π/2. The argument with Ψ works also on (−π/2,ψ₁), since Δ(π/2)=0. In this case we count the interval (−π/2,ψ₁) to the lower part and put R₁=0.
Now let π/2∉supp S. Then S=0 on (θ₂,θ₃), θ₃=π+ψ₁. Put q=θ₂, p=−ψ₁, χ=θ₃−θ₂=π−p−q∈(0,π). As M=B tan q−x at θ=q+x, integration of (2.2) gives
 (2.7)  Δ(q+x)=x sin(q+x)+cos(q+x)−cos q+B(1−cos x)/cos q, 0≤x≤χ.
Δ(θ₃)=0 and B≤0 give χ sin p≥cos p+cos q>0, so p>0. Let ε=π/2−p∈(0,π/2) and t=t(χ)=(χ−sin χ)/(1−cos χ). As q=π/2+ε−χ, the equation Δ(θ₃)=0 becomes
 (2.8)  b=sin(χ−ε)·(t cos ε−sin ε); in particular tan ε≤t(χ).
Integration of (2.7) with this value of B gives R₁=A₁(χ)cos ε+A₂(χ)sin ε,
 A₁=2(1−cos χ)−χ sin χ−t(χ)(χ−sin χ), A₂=χ(2+cos χ)−3 sin χ.
By (2.6), ℓ₁/2=κ(ψ₁)−n(ψ₁−)=χ+b(tan p+tan q), because n(ψ₁−)=M(θ₃−)+ψ₁=B tan q−χ−p. As cos p=sin ε and cos ε+sin ε tan q=cos(q−ε)/cos q=sin χ/sin(χ−ε), the horizontal extent of the first lower edge is
 ℓ₁cos p=2χ sin ε+2 sin χ(t cos ε−sin ε)=2(χ−sin χ)sin ε+2t sin χ cos ε.
It is at most ∫_D|cos θ|dS=∫_U cos θ dS=∫_I(cos θ−b/cos θ)dθ≤sin θ₂−sin θ₁≤1+sin q=1+cos(χ−ε). Hence
 (2.9)  X₁cos ε+X₂sin ε≤1, X₁=2t sin χ−cos χ, X₂=2χ−3 sin χ.

*Claim:* χ<1.6. The function t is increasing on (0,π): t'=1−(χ−sin χ)sin χ/(1−cos χ)², and χ sin χ<2−2cos χ because χ/2<tan(χ/2); also t'<1. Suppose χ≥1.6. Then 2χ>3 sin χ, so X₂>0, and X₁>1, since 2t sin χ>1+cos χ is equivalent to 2(χ−sin χ)>sin χ. So X₁cos ε+X₂sin ε is concave in ε∈[0,arctan t] and its minimum is at an end. At ε=0 it is X₁>1. At tan ε=t it is Y/√(1+t²), Y=t(2χ−sin χ)−cos χ. For χ=1.6, t=0.5833…, Y>1.31>1.16>√(1+t²); and Y'≥t'(2χ−sin χ)≥2.2t'>(√(1+t²))'. So Y>√(1+t²) for χ≥1.6. This contradicts (2.9).
So χ<1.6. On (0,1.6]: A₂'=2−2cos χ−χ sin χ≥0, A₂(0)=0, A₂''=sin χ−χ cos χ≤χ³/3, so 0≤A₂≤χ⁵/60; and A₁'=t²sin χ−A₂≥0, because A₂≥0 means t≥χ/3 and χ²sin χ/9≥χ⁵/60 for χ≤1.6. Therefore, with sin ε≤tan ε≤t,
 R₁≤A₁(1.6)+A₂(1.6)t(1.6)<0.109+0.155·0.584<0.2.
By reflection R₂<0.2 (or R₂=0). As ∫_{−π/2}^{π/2}Ψ dψ=π²/2−4<0.9349, we get 2J<1.335<2J₆, a contradiction. **So B>0.**

## II.6 There is only one lower edge

As B>0, ±π/2∉supp S (Δ would have a minimum 0 at ±π/2, but Δ'(±π/2)=±B≠0). So θ₂=max I<π/2, θ₁>−π/2, and the formulas n(ψ₁−)=κ(θ₂)−π, n(ψ_r+)=κ(θ₁)+π hold (M(θ₃−)=B tan θ₂−(θ₃−θ₂), and similarly on the left).

Suppose r≥2, and let ψ₁<ψ₂ be two consecutive atoms, with masses ℓ₁, ℓ₂; let n be the value of n(·) between them, δ=ψ₂−ψ₁∈(0,π), ψ̄=(ψ₁+ψ₂)/2, σ=δ−sin δ>0, H=2ℓ₁ℓ₂/(ℓ₁+ℓ₂).

**Step 1:** H sin²(δ/2)>σ. By (2.6) ℓ₁=2(n−κ(ψ₁)), ℓ₂=2(κ(ψ₂)−n). As Δ=0 at both atoms, (2.5) shows that n is the mean of κ over (ψ₁,ψ₂) with the weight cos ψ. The mean of tan ψ is tan ψ̄. So n−κ(ψ₁)=v₁+B(tan ψ̄−tan ψ₁), κ(ψ₂)−n=v₂+B(tan ψ₂−tan ψ̄), where v₁, v₂>0 are the values for B=0. H increases with ℓ₁ and with ℓ₂, so it suffices to prove Step 1 for ℓ_i=2v_i. With k(ψ)=ψ sin ψ+cos ψ (k'=ψ cos ψ), v₁=(k(ψ₂)−k(ψ₁))/(sin ψ₂−sin ψ₁)−ψ₁, v₁+v₂=δ, and
 4v₁v₂=δ²−(v₂−v₁)², v₂−v₁=2ψ̄−2(k(ψ₂)−k(ψ₁))/(sin ψ₂−sin ψ₁)=tan ψ̄·ϖ/sin(δ/2), ϖ=2 sin(δ/2)−δ cos(δ/2)>0
(use k(ψ₂)−k(ψ₁)=2ψ̄ cos ψ̄ sin(δ/2)+δ sin ψ̄ cos(δ/2)−2 sin ψ̄ sin(δ/2)). As H=4v₁v₂/δ and δ sin²(δ/2)−σ=cos(δ/2)ϖ,
 H sin²(δ/2)−σ=ϖ·[δ cos(δ/2)−ϖ tan²ψ̄]/δ.
Since |ψ̄|<π/2−δ/2, tan²ψ̄<cot²(δ/2), and δ cos(δ/2)−ϖ cot²(δ/2)=(δ−sin δ)cos(δ/2)/sin²(δ/2)>0.

**Step 2:** *a variation.* For small τ replace the two atoms by atoms of masses ℓ₁+τ, ℓ₂−τ at ψ₁(τ), ψ₂(τ) such that the vector sum of the two edges does not change (the vertex moves on an ellipse). By the implicit function theorem ψ_i(τ) are smooth, and differentiation of the constraint gives
 (2.10)  (ℓ₁+τ)ψ₁'=(ℓ₂−τ)ψ₂'=tan(δ/2).
The new measures are admissible, and only n(·) near and between the atoms changes. From J=const+½∫_{−π/2}^{π/2}(n(ψ)−ψ)²cos ψ dψ one obtains, with ℓ₁, ℓ₂, ψ_i depending on τ,
 dJ/dτ=−½tan(δ/2)[cos ψ₁(2n−ℓ₁−2ψ₁)+cos ψ₂(2n+ℓ₂−2ψ₂)]+n(sin ψ₂−sin ψ₁)−k(ψ₂)+k(ψ₁),
and since tan(δ/2)(cos ψ₁+cos ψ₂)=sin ψ₂−sin ψ₁ this is
 (2.11)  dJ/dτ=Z/cos(δ/2), Z=x sin(δ/2)−σ sin ψ̄, x=½(ℓ₁cos ψ₁−ℓ₂cos ψ₂).
As K is a maximizer, Z=0 and dZ/dτ≤0 for τ=0. We show dZ/dτ>0. By (2.10) x'=cos ψ̄/cos(δ/2), ψ̄'=tan(δ/2)/H, δ'=tan(δ/2)(ℓ₁−ℓ₂)/(ℓ₁ℓ₂). With x=σ sin ψ̄/sin(δ/2),
 dZ/dτ=tan(δ/2)·{cos ψ̄(1−σ/H)−ϱ sin ψ̄(ℓ₁−ℓ₂)/(ℓ₁ℓ₂)}, ϱ=2 sin²(δ/2)−½σ cot(δ/2).
Here ϱ≥0: with x₀=δ/2 this says (2x₀−sin 2x₀)cos x₀≤4 sin³x₀, and 2x₀−sin 2x₀=∫_0^{x₀}4 sin²≤4x₀sin²x₀, x₀cos x₀≤sin x₀. Next, Z=0 and ℓ₁cos ψ₁−ℓ₂cos ψ₂=(ℓ₁−ℓ₂)cos ψ̄ cos(δ/2)+(ℓ₁+ℓ₂)sin ψ̄ sin(δ/2) give
 (ℓ₁−ℓ₂)cos ψ̄ cos(δ/2) sin(δ/2)=−sin ψ̄·[(ℓ₁+ℓ₂)sin²(δ/2)−2σ],
and [...]≥2H sin²(δ/2)−2σ>0 by Step 1; so (ℓ₁−ℓ₂)sin ψ̄≤0. Finally H>σ by Step 1. So dZ/dτ>0, a contradiction. **Hence r=1**: K has exactly one edge with a lower normal, π+ψ₀, of length ℓ.

## II.7 Symmetry

By (2.6) and the formulas for n(ψ₀±), κ(ψ₀)=½(κ(θ₁)+κ(θ₂))=:t₀. The closing condition is
 (2.12)  ∫_I u(θ)dκ(θ)=ℓ u(ψ₀),
because S=dκ on I. Let ϑ be the inverse function of κ:(−π/2,π/2)→ℝ; it is odd and increasing, and strictly concave on [0,∞) since κ'=1+B/cos²x increases on [0,π/2) (here B>0 is used). With κ(θ_{1,2})=t₀∓T, (2.12) reads ∫_0^T[u(ϑ(t₀+s))+u(ϑ(t₀−s))]ds=ℓu(ψ₀). By reflection let t₀≥0, and suppose t₀>0. For s>0
 0<ϑ(t₀+s)+ϑ(t₀−s)<2ϑ(t₀):
the left inequality holds since |t₀−s|<t₀+s; the right one is strict concavity if s≤t₀, and if s>t₀, then ϑ(s+t₀)−ϑ(s−t₀)≤ϑ(2t₀)−ϑ(0)<2ϑ(t₀). Hence u(ϑ(t₀+s))+u(ϑ(t₀−s)) is a positive multiple of u(ϕ) with an angle ϕ∈(0,ϑ(t₀)), and so is the integral: 0<ψ₀<ϑ(t₀), κ(ψ₀)<t₀, a contradiction. So t₀=0, ψ₀=0 and θ₁=−θ₂.

(In words: on an arc with S=dκ the normal at the midpoint of the arc length is more inclined than the normal of the chord.)

## II.8 End of the proof

Let φ=θ₂=−θ₁. (2.7) holds for every B; with q=φ, p=−ψ₀=0, χ=π−φ the equation Δ(π)=0 gives −1−cos φ+B(1+cos φ)/cos φ=0, so **B=cos φ**. The arc has the length 2κ(φ)=2(φ+sin φ), and by (2.12) ℓ=∫_{−φ}^φ(cos θ+B/cos θ)dθ=2 sin φ+2cos φ G(φ). As the sum is 2π, φ satisfies (2.0). The left side q(φ) of (2.0) has the derivative 2+2cos φ−G(φ)sin φ; this is decreasing, positive at 0 and →−∞ at π/2; q(0)=0, q(π/2−)=2+π/2>π. So (2.0) has exactly one solution. Therefore the maximizer is unique up to translation, it is K₆, and by (2.0) ℓ=2(π−φ₆−sin φ₆)=a₆. By (2.4) and (2.7) (with B/cos φ=1, χ=π−φ)
 J(K₆)=∫_0^χ[x sin(φ+x)+cos(φ+x)−cos φ+1−cos x]dx=(2−cos φ₆)(π−φ₆)−3 sin φ₆=J₆.
Numerically φ₆=0.908242862…, J₆=0.727622250…. (For the existence part and II.5 only J₆>0.6675 is used.) ∎

**Remark.** For a maximizer 2J=∫Δ, and one also has the identity J=B∫dS/cos θ; it is not needed.
