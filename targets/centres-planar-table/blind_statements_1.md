Curated by Paata Ivanisvili

# N121 (planar convex bodies, distances between centres): statements for a blind reconstruction, part 1 (Theorems I and II)

### 0.1 Notation
K is a convex body in the plane (compact, convex, interior points). L = L(K) is its perimeter, w̄ = L/π its mean width, D its diameter, R its circumradius, o its circumcentre, g = c(K) its centroid, b = c(∂K) the centroid of its boundary (arc length measure), s = s(K) = (1/π)∫ h_K(u) u du its Steiner point. B is the closed unit disc with centre 0. Points are written (x,y).

"Contact points" are the points of K on the circumscribed circle; o is in their convex hull. The converse is also true: if K lies in a disc with centre o and o is in the convex hull of the points of K on the bounding circle, then this disc is the circumscribed disc.

---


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

In Theorem I: o = 0, R = 1, K ⊂ B. For a unit vector direction we may rotate K; so for (b)–(d) it suffices to bound the second coordinate b_y of b = c(∂K), and ∫_{∂K}(y−k)ds = L(K)(b_y−k).


(Lemma I.1, needed for the definition of x_tau: (1.1) has exactly one solution eta in (k/2,k) if -k/2 < sin tau < k. This is part of what has to be proved.)

Let G(φ) = ln((1+sin φ)/cos φ) = ∫_0^φ dθ/cos θ for 0≤φ<π/2.

**Theorem II.** The equation
 (2.0)  φ + 2 sin φ + cos φ·G(φ) = π
has exactly one solution φ₆ in (0,π/2), φ₆ = 0.90824286…. Let K₆ be the convex body that is bounded from below by a horizontal segment of length a₆ = 2(π−φ₆−sin φ₆) and from above by the convex arc whose radius of curvature at the point with the outer normal (sin θ,cos θ) is 1+cos φ₆/cos²θ, −φ₆≤θ≤φ₆. (This arc is the outer parallel curve at distance 1 of the catenary arc y = −cos φ₆·cosh(x/cos φ₆).) K₆ has perimeter 2π. For every convex body K in the plane
  |s(K)−c(∂K)| ≤ C₆ w̄(K),  C₆ = [(2−cos φ₆)(π−φ₆) − 3 sin φ₆]/(4π) = 0.05790233…,
with equality exactly for the bodies similar to K₆.
