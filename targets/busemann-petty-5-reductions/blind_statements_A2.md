Curated by Paata Ivanisvili

# Further statements to be proved or refuted (level 1)

Definitions as in `blind_statements_A.md`. In short: K = −K ⊂ ℝⁿ is a convex body with support function h_K and gauge ‖·‖_K, A_K(u) = |K ∩ u^⊥|, h_{ΠK}(x) = |x|·|K|x^⊥|, and K satisfies (1) with the constant C > 0:

h_K(u)·A_K(u) = C for all u ∈ S^{n−1}. (1)

For a solution put ψ(x) = h_{ΠK}(x) − C‖x‖_K. *Ellipsoid* means a linear image of the unit ball.

**Results from `blind_statements_A.md` that may be used here:** ψ ≥ 0 on ℝⁿ; ∫F(‖x‖_K)dD²ψ(x) = 0 for every F ∈ C^∞([0,∞)) with compact support that is constant near 0; K is an ellipsoid if and only if ψ = 0; if n = 3, C < 0.886|K|.

## Claims

For a positive definite symmetric matrix M = (m_{ij}) put Δ_M = Σm_{ij}∂_i∂_j. The function ‖x‖_K^{1−n} is locally Lipschitz on ℝⁿ∖{0}, and Δ_M(‖x‖_K^{1−n}) is there a locally finite signed Borel measure, denoted by μ_M.

**Theorem D** (n ≥ 3). Let K satisfy (1).
(D1) ∫Φ(‖x‖_K)ψ(x)dμ_M(x) = 0 for every continuous function Φ with compact support in (0,∞) and every positive definite M.
(D2) If there are a positive definite M and c > 0 with μ_M ≥ c|x|^{−n−1}dx on ℝⁿ∖{0}, then K is an ellipsoid.
(D3) Suppose that ½‖x‖_K² is of class C^{1,1} on ℝⁿ∖{0} (locally Lipschitz first derivatives), and that there are a positive definite quadratic form G₀ and a number θ ≥ 1 with θ² < (n+1)/n such that θ^{−1}G₀ ≤ D²(½‖x‖_K²) ≤ θG₀ for almost all x. Then K is an ellipsoid.

**Theorem E.** Let n ≥ 2 and let K satisfy (1). Then there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ √6·𝓔. If n = 3, there is an ellipsoid 𝓔 with 𝓔 ⊂ K ⊂ 1.3·𝓔.

## Published results that may be used without proof

The Brunn–Minkowski theorem; standard facts on convex functions, distributions and measures.

## Not claimed

Problem 5 itself (whether (1) implies that K is an ellipsoid for n ≥ 3) is not solved by these statements. The constants √6, 1.3 and (n+1)/n are not claimed to be the best possible.
