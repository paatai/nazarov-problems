Curated by Paata Ivanisvili

# N121, the diameter: sketch of the ideas (22 December 2026, started 10:40 PT)

Question: the best constant Δ_d in |g−o| ≤ Δ_d·diam K for convex bodies K ⊂ R^d, d ≥ 3 (g centroid, o circumcentre). Main case: d = 3.

**What was known when I started.** Δ_d ≥ c_d/2 (bodies with diam K = 2R). For d ≥ 5, Δ_d > c_d/2 (`targets/centroid-circumcentre-3/constructor_A.md`, Proposition 4); so the formula c_d/2 can be true for d = 3 and d = 4 only. |g−o| < c_dR for 3 ≤ d ≤ 9 (`targets/centroid-circumcentre-2/constructor_A_part2.md`, Theorem 4).

**Numerics first (d = 3).** Contact points p_j on the unit sphere with 0 in their convex hull, D = max|p_i−p_j|, K ⊂ B(0,1) ∩ ⋂B(p_j,D); gradient ascent over polytopes (`code_A/sup_given_contacts.py`). Quotient sup|g|/((c_3/2)D): regular triangle 0.84; thin triangles (β = π minus the largest central angle): 0.95 for β = 0.1, 0.91–0.93 for β = 0.2, 0.87–0.88 for β = 0.3; four contact points always less than three. So the conjecture Δ_3 = c_3/2 has room everywhere except at D = 2, and there the quotient decreases linearly in β, while D/2 = cos(β/2) decreases only quadratically.

**Ideas.**
1. *Shift of the circumball* (Eggleston's idea for d = 2: if o is not on a chord between two contact points, move the centre away from g, cut K by the smaller ball; |g−o| grows, the diameter does not). In R³ this works if o can move in the direction −g inside the convex hull of the contact points. It says nothing if g−o is orthogonal to the plane of three contact points; and the inequality that is needed (a surface integral over K∩S against |K|) fails for needles. Dropped.
2. *One contact point at a time* (the method of the proof of |g−o| < c_dR). The gain for D < 2 is there, but the constant is too small near D = 2.
3. *Pairs of contact points with a certificate b(x) that is linear in the midpoint.* Feasible in principle, but the certificate must be singular near the chord. Dropped.
4. **Survives.** Take one chord [p,q] between two contact points and integrate over the half-planes that are bounded by the line pq. In each half-plane the planar problem is explicit (a convex set between the chord and an arc). The half-planes are coupled by Ball's theorem: the square roots of the masses of the sections are the radial function of a convex set G in the plane orthogonal to pq. G contains (1/√3) times the projections of all points of K. So G is not thin, and a fixed part of the mass sits in half-planes where the planar bound is far from optimal.
5. *Opposite direction.* A body with |g−o| > (c_3/2)·diam K would need three contact points with a largest central angle strictly between 120° and 180°, or a quadruple. The numerics exclude this with a margin of 5 per cent or more for β ≥ 0.1. For d = 4 the regular triangle comes as close as 0.5 per cent, so there idea 4 is too weak.

**Plan.** (a) Reduction to three contact points p_1,p_2,p_3 with −av ∈ conv{p_i}, a ≥ 0, v = g/|g|; five parameters. (b) Pairs that are nearly antipodal: a separate lemma, by hand for the smallest angles. (c) Everything else: a covering of the five-dimensional parameter set in interval arithmetic; the criterion holds with a factor ≈ 2 to spare.
