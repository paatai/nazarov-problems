Curated by Paata Ivanisvili

# Hints (level 2) for Theorems 4, 5, 6: plan only, no coefficients, no certificates

Read this only after an attempt at level 1 with `blind_statements_A2.md`. Notation of that file; δ = d−s.

**Step 1. The pairing.** For x = 0 the function BΦ of (y,z) ∈ ℝ^{2d} is homogeneous of degree −2d, so its integral over the unit sphere of ℝ^{2d} can be computed with any gauge.
 (a) A gauge that is symmetric in P,Q,R and the linear maps that move another vertex of the triangle to the origin (they preserve dydz): for symmetric Φ the pairing of B with Φ is ⅓ of the pairing of the vertex sum c_Bp_s, i.e. c_B times the pairing of T_s.
 (b) The gauge |y|² turns the pairing into an integral over the cylinder ℝ×S^{d−1} (t = log(|y|/|z|), angle). There T_s is the zonal harmonic of degree 1, constant in t; its pairing with Φ is a positive multiple of ψ̂_1(0).
 Check the absolute convergence near degenerate triangles: this is where a_j < δ/2 is used.

**Step 2. Multipliers of the test functions.** For a monomial P^{−a₁}Q^{−a₂}R^{−a₃}: expand (2cosh t−C)^{−a₃} in powers of C (all terms ≥ 0), Funk–Hecke for C^n, Beta integral in t, Gauss' formula for the sum. The result is a product of Gamma functions; for the symmetric functions S_a one gets a sum of three real parts.

**Step 3. Theorem 4(i).** The pairing of B and Φ on the cylinder equals, up to a positive factor, Σ_l dim(H_l)∫b_l(τ)ψ̂_l(τ)dτ, a sum of non-negative terms. To prove this although both functions are singular at one point, smooth one of them with the heat kernel of the cylinder (its multipliers are positive) and use monotone convergence on one side and dominated convergence on the other. With (A1) and ψ̂_1(0) = 0 the sum is 0.
**Theorem 4(ii).** Without (A2) the multipliers of B are positive measures: smooth B with the heat kernel, use Bochner's theorem, and let the smoothing parameter go to 0. The measures are supported where ψ̂_l vanishes.

**Step 4. Theorem 5.** (i) is the contrapositive of the black box (Theorem 3). (ii) For s = s₀: restrict to ℝ^{d₀}. For s ≥ s₀+1: integrate B over s−s₀ extra dimensions as in the black box; the result has order s₀, satisfies (A1) and the size condition, and is positive semi-definite in dimension d₀; by rigidity it is a multiple of T_{s₀}. Then compare the multipliers of B in dimension d with those of the integrated kernel.

**Step 5. Theorem 6.** Take exponents a_j whose pairwise differences are integers. Then all Gamma factors of Step 2 are one common positive factor times a **polynomial with rational coefficients** in X = (l−1)(l+d−1)/4 and e = τ²/4. The condition ψ̂_1(0) = 0 is one linear equation (X = 0, e = 0). Find the coefficients by linear programming on a grid of (l,e) with this equation as a constraint, refine the grid where the minimum is attained, and round to rational numbers. For the pairs of Theorem 6, 48, 27 and 7 coefficients are enough.
Verification in exact arithmetic: for each small l the polynomial in e has no zero in (0,∞) (Sturm; for l = 1 divide by e first); for all larger l at once: prove positivity for all real X ≥ X_{l₀}, e ≥ 0 by subdividing the quadrant into boxes and showing, after a homographic substitution, that all coefficients are non-negative.
