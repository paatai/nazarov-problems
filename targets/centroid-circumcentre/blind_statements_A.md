Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): centroid, incentre and circumcentre of a convex body in R^d

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* d ≥ 2. A *convex body* K ⊂ R^d is a compact convex set with non-empty interior. |·| is the Euclidean norm, B(x,ρ) the closed ball.
* g(K) = |K|^{-1}∫_K x dx is the centroid.
* An *incentre* of K is the centre i of a ball B(i,r) ⊂ K of the largest possible radius r = r(K) (the inradius). An incentre need not be unique; the claims hold for every incentre.
* B(o,R) is the unique smallest ball that contains K; o = o(K) is the circumcentre, R = R(K) the circumradius.
* For a unit vector v: h_K(v) = max_{x∈K}⟨x,v⟩, w_K(v) = h_K(v)+h_K(−v) (directional width). diam K is the diameter. The mean width is w̄(K) = ∫ w_K dσ, σ the rotation invariant probability measure on the unit sphere; γ_d is the mean width of a segment of length 1.
* **The constant c_d.** For 0 < γ < d/(d+1) let h = (d+1)γ/d. There is exactly one γ in this interval with
  ∫_h^1 (t−γ) t^{d−2} √(1−t²) dt = h^d / ((d−1)d(d+1)).
  This γ is called c_d. (This is part of the claims. Numerically c_2 = 0.42787…, c_3 = 0.59708…, c_4 = 0.68964…, c_5 = 0.74812…, c_10 = 0.87194….)

"Sharp" or "optimal" means: the constant cannot be replaced by a smaller one for the given d.

## Claims

**Theorem 1 (centroid and incentre, every d ≥ 2).** For every convex body K ⊂ R^d, every incentre i of K and every unit vector v:
(a) |⟨g(K)−i, v⟩| < ((d−1)/d)·w_K(v);
(b) |g(K)−i| < ((d−1)/d)·diam K;
(c) |g(K)−i| < (2(d−1)/d)·R(K);
(d) |g(K)−i| < ((d−1)/(dγ_d))·w̄(K).
All four constants are optimal for every d ≥ 2.

**Theorem 2 (incentre and circumcentre, every d ≥ 2).** For every convex body K ⊂ R^d and every incentre i:
|i−o(K)| < R(K) and |i−o(K)| < √((d−1)/(2d))·diam K. Both constants are optimal for every d ≥ 2.

**Theorem 3 (centroid and circumcentre: a sharp bound with a contact condition, every d ≥ 2).** Let K ⊂ R^d be a convex body with circumball B(o,R). Let p_1,…,p_m ∈ K∩∂B(o,R), λ_1,…,λ_m > 0 with Σλ_j = 1, v a unit vector and σ ≥ 0 such that ⟨p_j−o,v⟩ = −σR for all j and Σλ_j(p_j−o) = −σR·v. Then ⟨g(K)−o, v⟩ ≤ c_d·R, with strict inequality if d ≥ 3.
Consequences:
(a) If P ⊂ K∩∂B(o,R) is finite and o ∈ conv P (such sets P always exist), then the distance from g(K) to the affine hull of P is at most c_d·R.
(b) If K is invariant under the half-turn about some line (the isometry that fixes the line pointwise and is −identity on its orthogonal complement; for d = 2 this is the reflection in the line), then |g(K)−o| ≤ c_d·R.
The constant c_d is optimal in (a) and in (b) for every d ≥ 2.

**Theorem 4 (centroid and circumcentre, all bodies).** For every convex body K ⊂ R^d, |g(K)−o(K)| < √((d−1)/(d+1))·R(K). Consequently the optimal constant C_d in |g(K)−o(K)| ≤ C_d R(K) satisfies c_d ≤ C_d ≤ √((d−1)/(d+1)), and C_d = 1 − (1+o(1))/d as d → ∞.

**Proposition 5 (Steiner point and incentre, d ≥ 3).** Let s(K) be the Steiner point, s(K) = ∫∇h_K dσ (equivalently s(K) = |B(0,1)|^{-1}∫_{|u|=1} h_K(u)u du). For d ≥ 3 the trivial bound |⟨s(K)−i,v⟩| < w_K(v) has the optimal constant 1.

**Proposition 6 (the conjectured extremal bodies are not extremal for d ≥ 3).** For d = 3 let L_h = conv({p,−p} ∪ {x ∈ B(0,1): ⟨x,u⟩ ≥ h}) with orthogonal unit vectors p, u and 0 < h < 1. Then sup_h |g(L_h)−o(L_h)| < 0.58 < c_3, where o(L_h) = 0 and R(L_h) = 1.

## Black boxes

Standard facts of convex geometry (existence and uniqueness of the circumball, optimality conditions for the largest inscribed and the smallest circumscribed ball, divergence theorem on convex bodies, change of variables, Carathéodory's theorem). No theorem about distances between centres is needed.

## Not claimed

* It is not claimed that C_d = c_d for d ≥ 3 (for d = 2 this is the known planar theorem). This is stated only as a conjecture.
* Nothing is claimed about the boundary centroid, and nothing about the pair (centroid, circumcentre) relative to the diameter for d ≥ 3.
