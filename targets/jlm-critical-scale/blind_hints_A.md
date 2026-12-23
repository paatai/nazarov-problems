Curated by Paata Ivanisvili

# Level 2 hints (plan of the proof and statements of the key lemmas, no proofs)

**Objects.** Let W be a complex white noise on ℂ and K(z,w) = exp(zw̄−|z|²/2−|w|²/2). Realize F by F̂(z) = F(z)e^{−|z|²/2} = π^{−1/2}∫K(z,y)dW(y). For a Borel set Σ let F_Σ be the entire function obtained by integrating over Σ only. Then F_{Σ∪Σ'} = F_Σ+F_{Σ'} for disjoint sets, with independent summands, and Var F̂_Σ(z) ≤ exp(−dist(z,Σ)²). A *cell* is a sector with its arc γ of {|z| = r}, or a vertical strip with its segment γ of ℝ, |γ| ≥ 8. Δ_γ arg f is the increment of the argument along γ. Then n(r) = (1/2π)Δ arg F over the circle and Φ_T = −(1/2π)Δ_{[0,T]}arg F.

**Step 1, estimates for one cell** (constants absolute, independent of the size of the cell and of r).
- (small balls) if D(w,2) ⊂ Σ: P{max_{D(w,1)}|F̂_Σ| ≤ e^{−t}} ≤ exp(−ct²/log t); and P{min_J|F̂_Σ| < δ} ≤ Cδ^{3/4} for an arc J ⊂ γ of length ≤ 1, with a product bound for several well separated arcs.
- (increments) for an arc J ⊂ γ of length ≤ R, after the natural recentring, P{|Δ_J arg F_Σ| ≥ m} ≤ C exp(−cm²/log m) for m ≥ CR².

**Step 2, key lemma (the leak).** Let Σ' ⊂ Σ be cells of the same kind, γ' the arc of Σ', D = Δ_{γ'}arg F_Σ−Δ_{γ'}arg F_{Σ'}. Then P{|D| ≥ m} ≤ C exp(−cm^{1.1}), uniformly in the cells. Hence log E e^{λ|D|} ≤ C(1+λ)^{11}. (Only the ends of γ' matter. Treat separately: the part within m^{0.45} of an end; the event that |F_{Σ'}| is very small at many places further away; the event that it is small at few places.)

**Step 3, independent blocks.** Cut γ into N equal arcs with cells Σ_k and let 𝓔 = Δ_γ arg F_Σ−Σ_kΔ_{γ_k}arg F_{Σ_k}. Then log E e^{λ|𝓔|} ≤ C(1+λ)^{11}N and Var 𝓔 ≤ CN. For strips 𝓔 is symmetric and log E e^{λ𝓔} ≤ Cλ²(1+|λ|)^9N. (Binary tree of cells: the leaks of one level are independent; Hölder's inequality between levels with geometrically growing weights.)

**Step 4, large deviations without differentiability.** Let Z_{t,ℓ} approximate Z_t so that limsup_t t^{−1}log E e^{λt|Z_t−Z_{t,ℓ}|} → 0 as ℓ → ∞ for every λ, and let Λ_ℓ(θ) = lim_t t^{−1}log E e^{θtZ_{t,ℓ}} be finite and differentiable on ℝ. Then Λ = lim_ℓΛ_ℓ = lim_t t^{−1}log E e^{θtZ_t} exists, and if Λ* is finite on ℝ, Z_t satisfies the large deviation principle with rate Λ*. Apply this with blocks of fixed length ℓ to Φ_T/T and to (n(r)−r²)/r. As r → ∞ the law of a block on the circle tends to that of a strip, so the two limits are p_1 and 2πp_1. The reflection z ↦ z̄ makes p_1 even.

**Step 5, finiteness and large δ.** Lower bound for P{n(r) ≥ r²+δr}: change the variances of the Taylor coefficients with index < r²+ar, a ≈ δ, so that the weights σ_k²r^{2k}/k! become constant on a window around r²; compute the relative entropy and the mean of n; the variance of circular means of log|F| is O(1/r). Upper bound: Jensen's formula between the radii r and (r²+δr)^{1/2}, and the density of F at M ≈ 4√s·r equidistant points of the circle.

**Step 6, small δ.** By Step 3 for strips, p_1(θ)/θ² → v/2 as θ → 0, where v = lim Var Φ_T/T; compare with Var n(r) ~ c_1r to get v = c_1/2π, and take Legendre transforms.
