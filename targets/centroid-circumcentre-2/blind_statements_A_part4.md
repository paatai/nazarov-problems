Curated by Paata Ivanisvili

# N121, second target, part 4: statements for a blind reconstruction

Definitions, hypotheses and conclusions only.

## Notation

d ≥ 2 is the dimension. A *convex body* K ⊂ R^d is a compact convex set with interior points.
* g is the centroid of K; c(∂K) is the centroid of ∂K with respect to the (d−1)-dimensional surface measure.
* h_K(u) = max{⟨x,u⟩: x ∈ K} and w_K(u) = h_K(u)+h_K(−u) for unit vectors u; diam K is the diameter.
* s(K) = d∫h_K(θ)θ dσ(θ) is the Steiner point; σ is the rotation invariant probability measure on the unit sphere.
* An *incentre* of K is the centre i of a ball B(i,r) ⊂ K of the largest possible radius r (not necessarily unique).
* B(o,R) is the smallest ball that contains K; o is the circumcentre.

"The constant C is optimal" means: for this d the inequality becomes false for some K (and u) if C is replaced by a smaller number.

## Statements

**Theorem 7.** For every convex body K ⊂ R^d, d ≥ 2, and every unit vector u
  |⟨c(∂K)−o,u⟩| < ((2d−3)/(2d−2))·w_K(u).
The constant is optimal for every d ≥ 2.

**Theorem 8.** For every convex body K ⊂ R^d, d ≥ 2, and every unit vector u:
(a) |⟨g−o,u⟩| < ((d−1)/d)·w_K(u); the constant is optimal for every d ≥ 2.
(b) |⟨i−o,u⟩| < w_K(u) for every incentre i; the constant 1 is optimal for every d ≥ 3. For d = 2, |⟨i−o,u⟩| ≤ ½w_K(u), and equality occurs for some K and u.
(c) |⟨s(K)−o,u⟩| < w_K(u); the constant 1 is optimal for every d ≥ 3. For d = 2, |⟨s(K)−o,u⟩| < ½w_K(u), and the constant ½ is optimal.

**Theorem 9.** For every convex body K ⊂ R²
  |s(K)−o| ≤ R/π and |s(K)−o| ≤ diam K/(2π).
In each of the two inequalities equality holds if and only if K is a half-disc.

## Remark for the reader

Theorem 7 is the main statement. The cases d ≥ 3 and d = 2 may need different proofs. The following may be quoted: o is a convex combination of points of K with distance R from o; Theorem 5 of `blind_statements_A_part3.md`.
