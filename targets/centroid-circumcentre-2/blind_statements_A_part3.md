Curated by Paata Ivanisvili

# N121, second target, part 3: statements for a blind reconstruction

Definitions, hypotheses and conclusions only.

## Notation

d ≥ 2 is the dimension. A *convex body* K ⊂ R^d is a compact convex set with interior points; |K| is its volume, |∂K| its surface area.
* c(∂K) is the centroid of ∂K with respect to the (d−1)-dimensional surface measure.
* h_L(u) = max{⟨x,u⟩: x ∈ L} for a compact set L and a unit vector u; w_K(u) = h_K(u)+h_K(−u) is the width of K in the direction u; diam K is the diameter.
* w̄(K) is the mean of w_K(u) over the unit sphere (rotation invariant probability measure); γ_d is the mean width of a segment of length 1.
* R is the radius of the smallest ball that contains K.
* r is the largest radius of a ball contained in K. An *incentre* of K is a point i with B(i,r) ⊂ K. (It need not be unique; the statements hold for every incentre.)

"The constant C in an inequality is optimal" means: for this d the inequality becomes false for some K (and i, u) if C is replaced by a smaller number.

## Statements

**Theorem 5.** Let K ⊂ R^d be a convex body, p ∈ K, and u a unit vector. Then
  d·⟨c(∂K)−p,u⟩ ≤ (d−1)·h_{K−p}(u) + d·|K|/|∂K| − dist(p,∂K).
There is equality for every cone with apex p and base in a hyperplane {x: ⟨x−p,u⟩ = b}, b > 0.

**Theorem 6.** Let K ⊂ R^d be a convex body, i an incentre of K, and u a unit vector. Then
  |⟨c(∂K)−i,u⟩| < ((d−1)/d)·w_K(u),
  |c(∂K)−i| < ((d−1)/d)·diam K,
  |c(∂K)−i| < (2(d−1)/d)·R,
  |c(∂K)−i| < ((d−1)/(dγ_d))·w̄(K).
All four constants are optimal for every d ≥ 2.

## Remark for the reader

Theorem 6 does not have to be deduced from Theorem 5. Any complete proof is welcome.
