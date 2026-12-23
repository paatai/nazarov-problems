Curated by Paata Ivanisvili

# N121, second target, part 2: statement for a blind reconstruction

Definitions, hypotheses and conclusions only.

## Notation

d ≥ 3 is the dimension. A *convex body* K ⊂ R^d is a compact convex set with interior points.
* g = |K|^{-1}∫_K x dx is the centroid of K.
* B(o,R) is the smallest closed ball that contains K; o is the circumcentre and R the circumradius of K.

*The constant c_d.* There is exactly one θ_0 ∈ (0,π/2) with
  ∫_0^{θ_0}(cos φ−cos θ_0)·cos^{d−2}φ dφ = cos^dθ_0/(d(d−1)).
Put c_d = d·cos θ_0/(d+1). (c_3 = 0.59708…, c_4 = 0.68964…, c_5 = 0.74812…, c_9 = 0.85776….)

"The constant C in |g−o| < C·R is optimal" means: for this d the inequality becomes false for some K if C is replaced by a smaller number.

## Statement

**Theorem 4.** Let 3 ≤ d ≤ 9. For every convex body K ⊂ R^d
  |g−o| < c_d·R.
The constant c_d is optimal.

## Remarks for the reader

* No symmetry of K is assumed. The case d = 3 alone would already be a valuable reconstruction.
* A computer-assisted proof is acceptable, if every numerical inequality that is used is verified with rigorous error bounds (interval or ball arithmetic) and the program is saved with its output.
* The following is known and may be quoted (or reproved): the circumcentre o is a convex combination of points of K with distance R from o; the constant c_d is optimal (bodies that contain two antipodal points of the sphere |x−o| = R).
* The weaker inequality |g−o| < √((d−1)/(d+1))·R, and Theorem 4 for bodies that are invariant under a half-turn about a line, are known; they do not suffice.
