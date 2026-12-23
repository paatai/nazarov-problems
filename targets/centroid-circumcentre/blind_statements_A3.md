Curated by Paata Ivanisvili

# Statement for a blind reconstruction (level 1), supplement A3: centroid and circumcentre, all convex bodies

Only definitions, hypotheses and the claim. Please prove or refute from this file alone. The files `blind_statements_A.md` and `blind_statements_A2.md` may be used; their theorems may be used as black boxes.

## Definitions

* d ≥ 3. A *convex body* K ⊂ R^d is a compact convex set with non-empty interior; |·| is the Euclidean norm.
* g(K) = |K|^{-1}∫_K x dx is the centroid. B(o,R) is the unique smallest ball that contains K; o = o(K) is the circumcentre, R = R(K) the circumradius.
* For 0 < γ < d/(d+1) let h = (d+1)γ/d. There is exactly one γ in this interval with
  ∫_h^1 (t−γ) t^{d−2} √(1−t²) dt = h^d / ((d−1)d(d+1)).
  This γ is called c_d. (Numerically c_3 = 0.59708…, c_4 = 0.68964…, c_5 = 0.74812…, c_10 = 0.87194….)

## Claim

**Theorem 10.** Let d ≥ 3. For **every** convex body K ⊂ R^d: |g(K)−o(K)| < c_d·R(K). The constant c_d cannot be replaced by a smaller one (this part is already in `blind_statements_A.md`, Theorem 3).

## Remarks

* For d = 2 the inequality |g−o| ≤ c_2R is a known theorem of Dutkevich (1976) and Scott (1989).
* The constructor's proof uses a rigorous finite computation (ball arithmetic) for the sign of one explicit function of one variable for each d. A blind reader may restrict attention to one dimension, for example d = 3, and may use rigorous interval arithmetic. A numerical attempt to refute the claim for d = 3 or d = 4 is also useful.
* Known before (Theorems 3 and 7 of the earlier files): the claim if g−o is orthogonal to a set P of contact points with o ∈ conv P, if K has a half-turn symmetry, or if diam K = 2R.

## Black boxes

Standard facts of convex geometry (existence and uniqueness of the smallest ball; o lies in the convex hull of finitely many points of K∩∂B(o,R)); linear algebra of indefinite quadratic forms; Theorems 1–4 of `blind_statements_A.md`, Theorem 7 of `blind_statements_A2.md`.

## Not claimed

Nothing is claimed about the pair (centroid, circumcentre) relative to the diameter or the mean width.
