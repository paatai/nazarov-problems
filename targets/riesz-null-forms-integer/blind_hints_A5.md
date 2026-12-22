Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 12: plan only, no coefficients, no certificate

Read this only after an attempt at level 1 with `blind_statements_A5.md`. Notation of `blind_hints_A.md`: B = VL, V = P∂_P−Q∂_Q+(P−Q)∂_R, L a finite sum Σβ(u,v)(P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v}, order 2H−1, powers of D/(PQR) up to K.

**Step 1.** Do not look for a kernel of order 15 that is positive in all dimensions. Take a kernel B₀ of order 15 and integrate it over one additional variable (the operation in the proof of Theorem 3(ii), j = 1). The result has order 14 and satisfies (A1), (A2).

**Step 2.** Expand on PQ = 1 in powers of C = P+Q−R. Compute the coefficients of the new kernel from those of B₀: they are weighted sums with positive weights. In terms of the polynomial Π(x,e) of order 15 (e = τ²/4, x = (n−1)/2) the condition "positive in all high dimensions" becomes: Σ_{i≥0}((1/2)_i/i!)·Π(x_n+i,e)/∏_{r=−K}^{H−1}((x_n+i+r)²+e) > 0 for all n ≥ 0, e > 0. Justify the expansion by replacing C by θC, θ < 1, and by absolute convergence for d > 2s. Give also lower bounds for small and large τ.

**Step 3.** The condition is implied by finitely many conditions on polynomials: Π(x,e) > 0 for all x ≥ x₀ (x₀ about 6), and positivity of finite sums (x_n+i ≤ about 12) for the finitely many n with x_n < x₀. All are linear in the unknown β. K = 1 and K = 2 are not enough, K = 3 is. Solve by linear programming on a grid with cutting planes (natural weights; add a weight that contains the leading terms of Π, so that Π is strictly positive at infinity; for odd n do not forget the limit e → 0, where the sum has a pole). Round and verify exactly.

**Step 4.** The weights (j/2)_i/i! for j ≥ 1 are positive combinations of shifted weights (1/2)_i/i!. So the same form gives every real order 15−j, 1 ≤ j ≤ 2.

**Step 5 (codimension).** Use the duality in the direction from the larger to the smaller order: find a kernel B∗ of order N−κ (κ = 15−j, N large) whose image under the duality is the kernel of Step 1. Such a B∗ is obtained from B₀ by a power of the wave operator ∂_P∂_Q+∂_Q∂_R+∂_R∂_P followed by an integration over additional variables. Then use Theorem 3(ii).
