Curated by Paata Ivanisvili

# Blind statements: boundary centroid and circumcentre in ℝ^d, d ≥ 3 (setting and claims only)

**Setting.** K ⊂ ℝ^d is a convex body (compact, convex, with interior points); b the centroid of ∂K with respect to the surface measure, g the centroid of K, B(o,R) the smallest ball that contains K. Contact points are the points of K on the sphere ∂B(o,R); o lies in their convex hull. B_d := sup |b−o|/R and Δ_d := sup |b−o|/diam K over all convex bodies in ℝ^d.
For n ≥ 2 let c_n be the solution γ ∈ (0,n/(n+1)) of ∫_h^1(t−γ)t^{n−2}(1−t²)^{1/2}dt = hⁿ/((n−1)n(n+1)), h = (n+1)γ/n.
*May be used without proof:* |g−o| ≤ c_nR for every convex body in ℝⁿ, n ≥ 2, with the best constant c_n; |g−o| ≤ ½c_n·diam K for n = 2, 3; c_n = 1−(1+o(1))/n; for the supremum G_n of |g−o|/diam in ℝⁿ: G_n ≥ (1/√2)(n−1)/(n+3) for n ≥ 3; Jung's theorem; Brunn–Minkowski inequalities, also for the surface area.

**Claim 1.** For every d ≥ 3: B_d > c_{d−1}, and there is a convex body with |b−o| = B_dR.

**Claim 2.** For every d ≥ 3: B_d ≤ (d²−d+√(2d))/(d²+1). Hence d(1−B_d) → 1 as d → ∞.

**Claim 3.** (a) Δ_d = (1/√2)(1−4/d)+O(d^{−3/2}) as d → ∞. (b) If K_d ⊂ ℝ^d are convex bodies with |b−o| ≥ (1/√2)(1−(4+η_d)/d)·diam K_d and η_d → 0 (d → ∞), then diam K_d = √2(1+(1+o(1))/d)R(K_d), and every set of contact points with o in its convex hull has at least (½−o(1))d elements. (c) For d = 3 and d = 4 the supremum Δ_d is attained, and Δ_d > ½c_{d−1}.

**Claim 4.** Let K be a convex body with o = 0, R = 1 and b = B_dv, |v| = 1. For a point x let y(x) = ⟨x,v⟩, λ = B_d. A contact point p is called superfluous if 0 is in the convex hull of finitely many contact points different from p.
(a) No contact point with y < (d−1)λ/(d+3) is superfluous. There are at least one and at most d+1 contact points that are not superfluous.
(b) Let q be an exposed point of K with y(q) < λ that is not a contact point, or is a superfluous contact point. Then K has exactly one outer unit normal n at q, and ⟨n,v⟩ > 0.
(c) Let P be the set of all contact points that are not superfluous. Then K and conv(P∪{x ∈ K: y(x) ≥ λ}) have the same supporting hyperplane for each outer normal n with ⟨n,v⟩ < 0.
