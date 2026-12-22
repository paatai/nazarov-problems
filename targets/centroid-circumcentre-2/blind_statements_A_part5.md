Curated by Paata Ivanisvili

# N121, second target, part 5: statement for a blind reconstruction

Definitions, hypotheses and conclusions only.

## Notation

d ≥ 2 is the dimension. A *convex body* K ⊂ R^d is a compact convex set with interior points.
* g is the centroid of K.
* B(o,R) is the smallest ball that contains K; o is the circumcentre, R the circumradius.
* w̄(K) is the mean width: the mean over all unit vectors u (rotation invariant probability measure σ on the unit sphere) of the width max_{x∈K}⟨x,u⟩−min_{x∈K}⟨x,u⟩.
* γ_d = ∫|⟨e,u⟩|dσ(u) for a unit vector e; this is the mean width of a segment of length 1.
* diam K is the diameter.

## Statement

**Theorem 11.**
(a) Let d ≥ 20. For every convex body K ⊂ R^d
  |g−o| < ((d−1)/(2(d+1)γ_d))·w̄(K).
(b) Let d ≥ 4. The same inequality holds for every convex body K ⊂ R^d with diam K = 2R.
(c) For every d ≥ 2 and every C < (d−1)/(2(d+1)γ_d) there is a convex body K ⊂ R^d with diam K = 2R and |g−o| > C·w̄(K).

## Remarks for the reader

* The following may be quoted: o is a convex combination of points of K with distance R from o; the inequality of Minkowski and Radon −(K−g)/d ⊂ K−g; |g−o| < √((d−1)/(d+1))·R for every convex body K ⊂ R^d; for d = 4 and diam K = 2R, |g−o| < .68965·R (Theorem on two antipodal contact points on the sheet N121).
* The number 20 has no special meaning. A proof for all d larger than some explicit number would also be a valuable reconstruction of (a).
