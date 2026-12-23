Curated by Paata Ivanisvili

# Hints (only for a reader who is stuck)

1. *Theorem 1 (a).* Take k contact points that form a regular simplex P in a subspace of dimension k−1, and all points of the unit ball over P whose remaining n = d−k+1 coordinates lie in a thin cone. The mean of |ξ|² over P is 1/(k+1). For the comparison with c_d take k = 3 and insert (d−2)/(d−1) into the equation for c_d.
2. *Theorem 1 (b), normalisation.* o = 0, R = 1, (diam K)² = 2(1+δ), u = (1−|x|²)/2, E the mean over K. Then |g|²/(diam K)² = ½−τ/(1+δ) with τ = E u+½E|x−g|²+½δ. Show τ ≥ 4/d−O(d^{−3/2}).
3. *Where the diameter enters.* For contact points p_j with Σλ_jp_j = 0, Σλ_j = 1: ⟨p_i,p_j⟩ ≥ −δ implies Σλ_jp_j⊗p_j ≤ δ·Id. So with b² = Σλ_j⟨x−g,p_j⟩² one gets τ ≥ E(u+b).
4. *The inequality E(u+b) ≥ 4/d.* For p ∈ K and φ ≥ 0: E⟨∇φ,p−x⟩ ≤ d·Eφ (divergence theorem). Use it for all contact points at once, with φ_j = u·h(b)·(⟨x−g,p_j⟩+A)², A ≈ 2/d, and add with the weights λ_j. The linear terms cancel. Choose h such that h(b)(b²+A²) = (2A−b)⁺.
5. *Errors.* ⟨g,p_j⟩ ≥ −C/d for all j; drop the few contact points with ⟨g,p_j⟩ > d^{−1/2}. Moments: reverse Hölder inequalities for concave functions on convex bodies.
6. *Theorem 2.* Near equality forces b ≈ δ. Then use item 4 with φ_j = u(⟨x−g,p_j⟩+δ)²; this gives (dδ−1)(d·E u−1) ≥ 1−o(1), while dδ+d·E u ≤ 4+o(1).
