Curated by Paata Ivanisvili

# Level 2 hints (plan of the proof and statements of the key lemmas, no proofs)

**Objects.** X_r = 2πr²n̄(r,h) = ∫Δh(z/r)Ū(z)dA(z). F̂ = Fe^{−|z|²/2}. For ε ≥ 0: ψ_ε(v) = ½log(|v|²+ε²)+γ/2 and p_ε(s) = lim L^{−2}log E exp(s∫_{Q_L}ψ_ε(F̂)dA), so p = p_0. White noise: F̂(z) = π^{−1/2}∫K(z,y)dW(y), |K(z,y)| = e^{−|z−y|²/2}; F̂_Σ is the integral over Σ only, so F̂ = ΣF̂_{Σ_k} for a partition, with independent summands.

**Step 1 (negative s).** For s < 0, ε ≥ 0 and disjoint A, B: E exp(s∫_{A∪B}ψ_ε(F̂)) ≥ E exp(s∫_Aψ_ε(F̂))·E exp(s∫_Bψ_ε(F̂)). (Write (x+ε²)^{−β/2} as a Laplace transform; Fischer's inequality for determinants.) So p_ε(s) is a supremum over L, and p_ε(s) ↑ p(s) as ε ↓ 0, also where p(s) = ∞.

**Step 2 (threshold).** Finiteness for s > −2/π: Jensen's inequality over a lattice of covolume slightly larger than π, and the interpolation theorem. Infinity for s < −2/π: suppress the first ϱ²+3ϱ^{3/2} Taylor coefficients to the size e^{−ϱ} and use Jensen's inequality.

**Step 3 (regularized functionals).** With ψ_ε, ε > 0, replace F̂ on each square of side ℓ by F̂_Q, Q the square. The error has log E exp(λ|error|) ≤ C(λ,ε)·area/ℓ for every λ. So S_r = ∫[(Δh)_+(z/r)ψ_{ε_1}(F̂)−(Δh)_−(z/r)ψ_{ε_2}(F̂)]dA satisfies a large deviation principle at speed r² with rate the Legendre transform of θ ↦ ∫[p_{ε_1}(θ(Δh)_+)+p_{ε_2}(−θ(Δh)_−)], finite for all θ. No differentiability of p_ε is needed: approximate by sums of independent blocks of fixed size, whose generating functions are analytic.

**Step 4 (independent copy).** For δ > 0 there is C_δ with ψ_ε(b) ≤ E log|b+C_δεξ|+γ/2+δ, and E log|b+κξ| ≤ ½log(|b|²+κ²). If F' is an independent copy, (F+κF')/√(1+κ²) is again a Gaussian entire function. Consequences: p(s) exists for s > 0 and p_ε(s) → p(s); and P{X_r > xr²} ≥ c(τ)P{S_r > (x+2τ)r²} with ε_1 = ε, ε_2 = C_δε. Let ε → 0: the rate functions of S_r have upper limit ≤ sup_{0≤θ<2/(πA_+)}(θx−∫p(θΔh)). (The linear part appears here by itself, because p_{ε_2}(s) → ∞ for s < −2/π.)

**Step 5 (upper bound).** With σ = exp(−r^{1.2}) one has ∫_{D(0,R_0r)}(log(|F̂|²+σ²)^{1/2}−log|F̂|)dA ≤ 1 outside an event of probability e^{−r^{2.3}}: a well of depth T in one unit disc costs T²/log³T. Then: average over translates of a grid of side r^{0.9} to remove corridors of width r^{0.7}; decouple the squares by the white noise; in one square use p(s) = sup for s < 0 and Step 4 for s > 0.

**Step 6 (linear part).** p'(0) = 0. J_+ is a Legendre transform on a half-open interval; for the minimum formula take subgradients m(x) ∈ ∂p(θ_0Δh(x)/2π), and for κ > κ_c the limit θ_0 ↑ 4/A_+ together with μ = κ−κ_c.
