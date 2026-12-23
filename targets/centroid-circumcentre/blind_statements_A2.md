Curated by Paata Ivanisvili

# Statement for a blind reconstruction (level 1), supplement A2: centroid and circumcentre, bodies with diam K = 2R

Only definitions, hypotheses and the claim. Please prove or refute from this file alone (the first blind file `blind_statements_A.md` may be used; its Theorem 3 may be used as a black box).

## Definitions

* d ≥ 3. A *convex body* K ⊂ R^d is a compact convex set with non-empty interior; |·| is the Euclidean norm.
* g(K) = |K|^{-1}∫_K x dx is the centroid. B(o,R) is the unique smallest ball that contains K; o = o(K) is the circumcentre, R = R(K) the circumradius; diam K is the diameter.
* For 0 < γ < d/(d+1) let h = (d+1)γ/d. There is exactly one γ in this interval with
  ∫_h^1 (t−γ) t^{d−2} √(1−t²) dt = h^d / ((d−1)d(d+1)).
  This γ is called c_d. (Numerically c_3 = 0.59708…, c_4 = 0.68964…, c_5 = 0.74812…, c_10 = 0.87194….)

## Claim

**Theorem 7.** Let d ≥ 3 and let K ⊂ R^d be a convex body with diam K = 2R(K). Then |g(K)−o(K)| < c_d·R(K). For every d ≥ 3 the constant c_d is optimal in this class: it cannot be replaced by a smaller one.

## Remarks

* diam K = 2R(K) holds if and only if K contains two antipodal points of its circumsphere.
* The claim is for every d ≥ 3. The constructor's proof uses a rigorous finite computation for 3 ≤ d < 1000. A blind reader may restrict attention to one dimension (for example d = 3), or may use rigorous interval arithmetic for a one-variable inequality.

## Black boxes

Standard facts of convex geometry; Theorem 3 of `blind_statements_A.md` (the case in which the contact points are orthogonal to g−o).

## Not claimed

* Nothing is claimed about bodies with diam K < 2R(K), and nothing about d = 2 (for d = 2 the inequality |g−o| ≤ c_2R is a known theorem of Dutkevich and Scott for all convex bodies).
