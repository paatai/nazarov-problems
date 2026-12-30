Curated by Paata Ivanisvili

# Blind statements, second text: boundary centroid and circumcentre relative to R (setting and claims only)

**Setting.** K ⊂ ℝ^d is a convex body (compact, convex, with interior points); b is the centroid of ∂K with respect to the surface measure; B(o,R) is the smallest ball that contains K. Contact points are the points of K on ∂B(o,R); o is in their convex hull. B_d := sup |b−o|/R over all convex bodies in ℝ^d.
For n ≥ 2 let c_n be the solution γ ∈ (0,n/(n+1)) of ∫_h^1(t−γ)t^{n−2}(1−t²)^{1/2}dt = hⁿ/((n−1)n(n+1)), h = (n+1)γ/n. (There is exactly one; the left side is larger than the right side for smaller γ and smaller for larger γ.)
*May be used without proof:* B_d ≥ c_{d−1} for d ≥ 3 (thin cylinders over the extremal bodies of the pair centroid, circumcentre in ℝ^{d−1}); Brunn–Minkowski inequality, also for the surface area.

**Claim 5.** For every d ≥ 2 and every convex body K ⊂ ℝ^d: |b−o| < (d/(d+1))·R.

**Claim 6.** As d → ∞, B_d = 1−1/d−((9/8)^{1/3}+o(1))·d^{−4/3}, and c_{d−1} has the same expansion.

**Claim 7 (a lemma used for Claim 6).** Let p_1,…,p_m be unit vectors in ℝ^d and D_c = {y: ⟨y,p_j⟩ ≥ −c for all j}, c > 0; let π_c be the nearest point projection onto D_c. Let z be a random vector with E z = 0 and E|z|² ≤ σ², σ > 0. Then for every ε ∈ (0,¼], with a = √3σ(1−4ε²)^{−1/2}, there are c ∈ [εa,a] and x_0 ∈ ℝ^d such that E π_c(z−x_0) = 0 and P(z−x_0 ∈ D_c) ≥ c/a.
