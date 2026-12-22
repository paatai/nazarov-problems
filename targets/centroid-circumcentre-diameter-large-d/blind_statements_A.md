Curated by Paata Ivanisvili

# Statements for a blind reconstruction: the centroid and the circumcentre relative to the diameter (N121)

Statements only.

**Notation.** d ≥ 2; K ⊂ R^d is a convex body (compact, convex, with interior points), g its centroid, and B(o,R) the smallest ball that contains K. A *contact point* is a point of K on the sphere ∂B(o,R); it is known that o lies in the convex hull of the contact points. Let G_d be the supremum of |g−o|/diam K over all convex bodies K ⊂ R^d.
For d ≥ 2 let c_d ∈ (0,d/(d+1)) be the solution γ of the equation
 ∫_η^1(t−γ)t^{d−2}√(1−t²)dt = η^d/((d−1)d(d+1)), η = (d+1)γ/d.
(It may be used that there is exactly one solution, and that the left side minus the right side is positive for smaller γ and negative for larger γ.)

**Theorem 1.**
(a) Let d ≥ 3 and let k be an integer with 2 ≤ k ≤ d−1. Then G_d > √((k−1)/(2(k+1)))·(d−k+1)/(d−k+2). In particular G_d > (1/√2)·(d−1)/(d+3) for every d ≥ 3, and G_d > (d−2)/(2(d−1)) > c_d/2 for every d ≥ 5.
(b) There is an absolute constant C such that for every d ≥ 2 and every convex body K ⊂ R^d
 |g−o| ≤ (1/√2)(1 − 4/d + C d^{−3/2})·diam K.

(So G_d = (1/√2)(1−4/d)+O(d^{−3/2}). An error term o(1/d) in place of O(d^{−3/2}) would also be a useful result.)

**Theorem 2.** Let K_d ⊂ R^d be convex bodies, for infinitely many d, such that |g−o| ≥ (1/√2)(1−(4+η_d)/d)·diam K_d with η_d → 0. Then, as d → ∞,
(i) diam K_d = √2·(1+(1+o(1))/d)·R(K_d);
(ii) every set of contact points of K_d whose convex hull contains o has at least (½−o(1))d elements.

**Not claimed:** the value of G_d for any fixed d ≥ 3; the constant C; the best error term.

Standard facts may be used with a citation (Jung, Brunn–Minkowski, Grünbaum, Borell).
