Curated by Paata Ivanisvili

# Hints for a blind reconstruction (level 2), target zygmund-union-2 (N132): only if level 1 fails

Read only after an attempt from `blind_statements_A.md`. The hints do not contain proofs.

## Theorem 1
H1. Reduce to disjoint pieces Λ_1, …, Λ_J with R(Λ_j) ≤ R and write f = g_1 + … + g_J with g_j ∈ L²_{Λ_j}. Compare f with the J functions
    obtained by multiplying g_j by powers of the J-th root of unity e^{2πi/J}. For J = 2 this is the parallelogram law for g + h and g − h.
H2. For one piece, a Hilbert–Schmidt estimate shows that ∫_E |g|² is close to μ(E)‖g‖² outside a subspace whose dimension depends only on R and
    the allowed error, not on E (this is the counting step in Nazarov's proof of his Theorem 3.6).
H3. H1 and H2 give a lower bound for ∫_E |f|² outside a finite-dimensional subspace, uniformly in E, exactly when μ(E) > 1 − 1/J. To pass to
    all f, use Nazarov's local estimate for functions whose translates are nearly linearly dependent (his Corollary 3.5′, periodic version):
    Let n ∈ ℕ, 0 < τ ≤ 1, κ, κ̃ > 0, Ẽ ⊂ 𝕋 with 0 < μ(Ẽ) < 1 and ν = μ(Ẽ ∖ (Ẽ + nτ)) > 0. If for every t ∈ (0,τ) some combination
    Σ_{k=0}^n a_k f(· + kt) with Σ|a_k|² = 1 has norm at most κ, and ∫_{𝕋∖Ẽ} |f|² ≤ κ̃², then there is Ẽ' ⊂ Ẽ with μ(Ẽ') ≥ ν/2 and
    ∫_{(𝕋∖Ẽ)∪Ẽ'} |f|² ≤ (A n³ μ(Ẽ)²/ν²)^{2n} (κ̃² + κ²), A absolute. Enlarge E step by step; choose the shifts so small that the
    intersections of n + 1 translates of the current set keep a measure above 1 − 1/J.
H4. The enlargement stops when the measure is close to 1; there, a Λ(4)-type inequality for unions of J spectra gives C(E,Λ) ≤ 2.

## Proposition 3
H5. The σ_j are step functions on the intervals [l/J, (l+1)/J) with values in the J-th roots of unity. Check how σ_j σ̄_l behaves under
    x ↦ x + 1/J, and what this says about its Fourier coefficients on Jℤ. Evaluate Σ_j σ_j.

## Proposition 4
H6. Bound λ_4(F) for a union of two sets with R ≤ R by the fourth-moment computation for each part, then combine.
