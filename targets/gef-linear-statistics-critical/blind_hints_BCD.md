Curated by Paata Ivanisvili

# Hints (level 2) for the statement sheets B, C, D
Open only if you are stuck at level 1. Plan and key lemmas, no proofs. F̂ = F·e^{−|z|²/2}, ψ_ε(v) = ½log(|v|²+ε²).

## Sheet B
**Theorem 4(a).** (1) *Gram determinants.* If N points z_j are separated by δ_0 and a disc of area πN is cut into N cells of area π with z_j within distance C_0 of its cell, then det(E F̂(z_i)F̂(z_j)‾) ≥ e^{−CN}. (Bound the determinant from below by the first N coefficients; Vandermonde; compare point charges with the uniform charge of their cells.) (2) Let S be minus the mean of log|F̂| over a unit disc. |F̂| ≤ e^{1/4−S}, so (1) bounds P{S(z) ≥ s_z on a fine grid} by e^{Cn²}exp(−2Σ_Λ(s_z)_+) for every set Λ with one grid point near each cell. (3) Choose Λ to exploit differences of neighbouring values; the sum over all integer profiles (s_z) is then ≤ C^{n²}/(distance of s to −2/π).
**Theorem 4(b).** Tilted law of slope s in a disc; multiply the first n ≈ (area)/π coefficients by e^{−a}; Gibbs inequality; Jensen's inequality for the mean of |F̂|².
**Corollary 5.** κ_c is an integral of |p'(−2/π+c·(A_++Δh))|; use (a) for finiteness and (b) for divergence.

## Sheet C
**Two inequalities.** (i) For w ≥ 0, log E exp(−∫w log|F̂|) has increasing differences in w: write the powers as Laplace transforms; the density of the auxiliary variables satisfies the FKG lattice condition. (ii) For b, w ≥ 0, E exp(∫b log|F̂|−∫w log|F̂|) ≤ E exp(∫b log|F̂|)·E exp(−∫w log|F̂|): under a Gaussian weight e^{−Σu_i|V_i|²} the covariance decreases, and b-integrals are subharmonic along V'+e^{iφ}Y.
**Theorem 6.** Upper bound: (ii), then for the negative part add the level sets of w in increasing order and use (i) against constant weights; for the positive part regularize log. Lower bound and part (b): the zero set is stationary, so P{n̄(r,h) > κ} ≥ c r^{−2}P{n̄(r,h*φ_δ) > κ'} up to e^{−Kr²}; apply Theorem 2 to h*φ_δ and let δ → 0. If the rates for h*φ_δ stay bounded below, Δ(h*φ_δ) is uniformly integrable and bounded below.
**Theorem 7.** Polar coordinates in coefficient space: scaling of the coefficients (all a ∈ ℝ), Gibbs inequality at s' with the tilted law of slope s; regularize log and choose ε so that the set {|F̂| ≲ ε} does not matter.
**Corollary 9.** Subsequences; the five known regimes.

## Sheet D
**A variance inequality.** If V is plurisubharmonic, V(e^{iφ}ζ) = V(ζ), and f is invariant in the same way, then Var(f) ≤ E⟨(∂∂̄V)^{−1}∂̄f,∂̄f⟩ for the law with density ∝ e^{−V} (Hörmander's theorem; invariant entire functions are constant). The tilted laws of slope s < 0 are of this type.
**Theorem 10.** (1) For f = ∫(w_1−w_2)log|F̂| with bumps w_1, w_2 of radius 4 and R the variance is ≤ C log R: solve ∂̄ψ = −(w_1−w_2) with compact support; the bound is E∫|ψ|² against the zero counting measure; Gronwall along e^{tf}. Hence E[|F̂(z)|²e^{−2f_R(z)}] ≤ R^C, f_R the mean of log|F̂| over radius R. (2) log(1+∫_{D(0,R)}|F̂|²) has variance ≤ C, also after tilting; the mean of |F̂|² is 1+πs/2 =: τ; so discs of radius τ^{−3} carry a fixed amount of |F̂|² with high probability. (3) Combine: f_R ≥ −C log(1/τ) with high probability. (4) A bound for E(f_R)_−² from Theorem 4(a) and monotonicity.
**Theorem 12.** The same variance inequality for ∫_Dlog|F̂|; compare each bump of radius R with a radial weight on good circles, where log|F̂| is not small.
