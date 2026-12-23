Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), part 2: centroid and circumcentre relative to the mean width

Only definitions, hypotheses and claims. Please prove or refute from this file alone (`blind_statements_A.md` may be read for the notation).

## Definitions

* d ≥ 2. A *convex body* K ⊂ R^d is a compact convex set with interior points; g(K) is its centroid; B(o,R) the unique smallest ball that contains K (o circumcentre, R circumradius); diam K the diameter.
* w_K(u) = max_K⟨x,u⟩−min_K⟨x,u⟩ for a unit vector u; the mean width w̄(K) is the mean of w_K over the unit sphere; γ_d is the mean width of a segment of length 1 (γ_2 = 2/π, γ_3 = 1/2).
* κ_d = (d−1)/(2(d+1)γ_d).

## Claims

**Theorem 5.**
(a) Let d ≥ 4 and let K ⊂ R^d be a convex body with diam K = 2R. Then |g(K)−o| < κ_d·w̄(K).
(b) There is an absolute constant d_0 such that |g(K)−o| < κ_d·w̄(K) for every convex body K ⊂ R^d with d ≥ d_0.
(c) For every d ≥ 2, κ_d cannot be replaced by a smaller constant, not even for bodies with diam K = 2R.
(d) For d = 2 there is a convex body with |g(K)−o| > κ_2·w̄(K), κ_2 = π/12.

**Proposition 6.** There is an absolute constant c_0 > 0 (independent of the dimension) with the following property. Let K ⊂ R^d be compact and convex, d ≥ 2, let p_1,…,p_k ∈ K be unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let v be a unit vector, 0 < ε ≤ 1, and x ∈ K with |x| ≤ 1, ⟨x,v⟩ ≥ 1−ε/1000, and ⟨p_j,v⟩ ≥ −(1−ε) for all j. Then w̄(K) ≥ 2γ_d(1+c_0ε).

## Black boxes

* (Minkowski, Radon) (d+1)⟨g(K),v⟩ ≤ d·max_K⟨x,v⟩+⟨p,v⟩ for p ∈ K and unit vectors v.
* (Linhart 1977) w̄(K) ≥ 2γ_dR(K), with equality only for segments.
* For (a), d = 4 and 5: if diam K = 2R, then |g(K)−o| < c_dR with c_4 < 0.6897 and c_5 < 0.7482 (Theorem 7 of `targets/centroid-circumcentre/blind_statements_A2.md`).
* Standard facts on Gaussian vectors; strict monotonicity and additivity of the mean width.

## Priority

Proposition 6 and Theorem 5 (b); then (a), (c), (d).

## Not claimed

An explicit value of d_0 or c_0; Theorem 5 (b) for small d; anything for d = 3 except (c); the sharp constant for d = 2.
