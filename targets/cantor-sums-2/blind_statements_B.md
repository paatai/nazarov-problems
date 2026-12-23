Curated by Paata Ivanisvili

# Statements only — explicit rectangles of pairs and pairs of Pisot numbers below the thickness line (problem N190)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- For 0 < a < 1/2 let C_a = {(1−a) Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}} ⊂ [0,1], the central Cantor set of ratio a. Its Hausdorff dimension is d_a = log 2/log(1/a), and its thickness is τ(a) = a/(1−2a).
- C_a + λC_b = {x + λy : x ∈ C_a, y ∈ C_b}. Leb is Lebesgue measure on ℝ.
- A Pisot number is a real algebraic integer θ > 1 all of whose other conjugates have modulus < 1.
- All decimals in the rectangles are exact:
  Q₁ = [0.2808, 0.2818] × [0.3769, 0.3779],
  Q₂ = [0.28077, 0.28079] × [0.37608, 0.37610],
  Q₃ = [0.282565, 0.282605] × [0.37549, 0.37552].

## Claims

**Theorem C.**
- (i) For all (a, b) ∈ Q₁ ∪ Q₂ ∪ Q₃: d_a + d_b > 1, τ(a)·τ(b) < 1, C_a + C_b contains the interval [0.001, 1.999], and C_a + λC_b contains a nondegenerate interval for every real λ ≠ 0.
- (ii) Let θ = (3 + √17)/2 and let ρ be the real root of x³ − 2x² − x − 2. Then θ and ρ are Pisot numbers, log θ/log ρ is irrational, (θ−2)(ρ−2) > 1, that is, τ(1/θ)·τ(1/ρ) < 1, and (1/θ, 1/ρ) ∈ Q₂. In particular there is no λ ≠ 0 with Leb(C_{1/θ} + λC_{1/ρ}) = 0.
- (iii) For n ≥ 6 let θ_n be the largest real root of xⁿ(x² − 3x − 2) + 1. Then θ_n is a Pisot number of degree n + 2, (1/θ_n, 1/ρ) ∈ Q₂, and log θ_n/log ρ is irrational. In particular there are infinitely many pairs of Pisot numbers (1/a, 1/b) with log b/log a ∉ ℚ, d_a + d_b > 1 and τ(a)·τ(b) < 1 for which C_a + λC_b contains a nondegenerate interval for every λ ≠ 0.

A weaker interval in (i), for example [0.7, 1.3] in place of [0.001, 1.999], is enough for all applications; please say which one you prove.

A computer-assisted proof must use exact rational (or rigorous interval) arithmetic, must cover **all** real pairs (a, b) of the rectangles, not only a grid of pairs, and must state precisely what the computation verifies and why this implies the claim.

## Not claimed

- Nothing about pairs outside the three rectangles, about (1/a, 1/b) = (3, 4), or about (1 + √2, q) with q = 5, 6, 7.
- No statement about the natural measures on C_a + λC_b.
