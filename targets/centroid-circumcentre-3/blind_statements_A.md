Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): boundary centroid, Steiner point, incentre, circumcentre

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* d ≥ 2. A *convex body* K ⊂ R^d is a compact convex set with interior points; |K| is its volume, |∂K| its surface area, |·| also the Euclidean norm.
* g(K) = |K|^{-1}∫_K x dx is the centroid, b(K) = |∂K|^{-1}∫_{∂K} x dS(x) the *boundary centroid* (S the surface measure).
* σ is the rotation invariant probability measure on the unit sphere of R^d. h_K(v) = max_{x∈K}⟨x,v⟩, w_K(v) = h_K(v)+h_K(−v) for unit vectors v. The mean width is w̄(K) = ∫w_K dσ; γ_d is the mean width of a segment of length 1.
* The *Steiner point* is s(K) = d∫h_K(u)u dσ(u).
* An *incentre* is the centre i of a ball B(i,r) ⊂ K of the largest possible radius. It need not be unique; the claims hold for every incentre.
* B(o,R) is the smallest ball that contains K (o circumcentre, R circumradius); diam K is the diameter.
* c_d is the constant defined as follows. For 0 < γ < d/(d+1) let h = (d+1)γ/d; c_d is the unique γ in this interval with ∫_h^1(t−γ)t^{d−2}√(1−t²)dt = h^d/((d−1)d(d+1)). (c_3 = 0.59708…, c_5 = 0.74812….)
* "Optimal" means: the constant cannot be replaced by a smaller one for the given d.

## Claims

**Theorem 1.** Let d ≥ 2. For every convex body K ⊂ R^d, every incentre i of K and every unit vector v:
(a) |⟨b(K)−i,v⟩| < ((d−1)/d)·w_K(v); (b) |b(K)−i| < ((d−1)/d)·diam K; (c) |b(K)−i| < (2(d−1)/d)·R; (d) |b(K)−i| < ((d−1)/(dγ_d))·w̄(K).
All four constants are optimal for every d ≥ 2.

**Theorem 2.** Let d ≥ 2. For every convex body K ⊂ R^d and every point x ∈ K: |s(K)−x| < w̄(K)/(2γ_d). In particular |s(K)−i| < w̄(K)/(2γ_d) for every incentre i, and for incentres the constant is optimal for every d ≥ 2.

**Theorem 3.**
(a) d = 2: |⟨s(K)−i,v⟩| < ½w_K(v), |s(K)−i| < ½diam K and |s(K)−i| < R for every convex body, every incentre and every unit vector v. The three constants are optimal.
(b) d = 2: |⟨s(K)−o,v⟩| < ½w_K(v), and ½ is optimal. Moreover |s(K)−o| ≤ diam K/(2π) ≤ R/π, and for the half-disc both are equalities.
(c) d ≥ 3: |⟨s(K)−o,v⟩| < w_K(v), and the constant 1 is optimal.

**Proposition 4.** Let Δ_d = sup|g(K)−o|/diam K over all convex bodies K ⊂ R^d.
(i) |g(K)−o| < diam K/√2 for all d and K. (ii) Δ_d → 1/√2 as d → ∞. (iii) Δ_d > c_d/2 for every d ≥ 5.

## Black boxes

Standard facts of convex geometry: support measures and their weak continuity, monotonicity of the surface area, the coarea formula, optimality conditions for the largest inscribed ball and the smallest circumscribed ball, Jung's theorem, continuity of the Steiner point.

## Remarks

* For (iii) of Proposition 4 finitely many dimensions may be checked by rigorous interval arithmetic.
* Priority: Theorem 1, then Theorem 3 (b), Theorem 2, the rest.

## Not claimed

The exact value of Δ_d for any d ≥ 3; the pair (boundary centroid, circumcentre); the Steiner point against the incentre or the circumcentre relative to the diameter or the circumradius for d ≥ 3.
