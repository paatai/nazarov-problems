Curated by Paata Ivanisvili

# Blind statements (setting and claims only)

**Setting.** 𝕋ⁿ = (ℝ/2πℤ)ⁿ with normalised Lebesgue measure, ∫ and ‖·‖_p with respect to it. For m ∈ ℤⁿ let |m| be the Euclidean length, f̂(m) the Fourier coefficients, Δ the Laplace operator (Δe^{im·y} = −|m|²e^{im·y}). A trigonometric polynomial is a finite sum Σc_me^{im·y}, c_m ∈ ℂ.
γ_σ(η) = (2πσ)^{−n/2}e^{−|η|²/2σ} for η ∈ ℝⁿ, σ > 0. For 1 < r < 2 and an entire function K on ℂⁿ that is 2π-periodic in each real direction let N_σ(K) = (∫_{ℝⁿ}∫_{𝕋ⁿ}|K(y+iη)|^rγ_σ(η)dydη)^{1/r}.
For a trigonometric polynomial f put N*_σ(f) = sup{|∫_{𝕋ⁿ}f(y)K(y)dy| : K as above, N_σ(K) ≤ 1}.

**Statement 1.** Let 1 < r < 2, n ≥ 1, f ≠ 0 a trigonometric polynomial on 𝕋ⁿ. Then σ ↦ log N*_σ(f) is convex on (0,∞).

**Statement 2.** Let p > 2, r = p/(p−1), f ≠ 0 a trigonometric polynomial with ‖f‖_p = 1, k = Re∫|f|^{p−2}f̄(−Δf). Then N*_σ(f) ≤ 1 for all σ > 0, and N*_σ(f) ≥ 1−(p/2)kσ+O_f(σ²) for σ → 0. If f̂(m) = 0 for |m|² < d, then N*_σ(f) ≤ C_fe^{−(r/2)dσ} for all σ > 0.

**Statement 3.** Let p ≥ 2, n ≥ 1, d ≥ 0 and f a trigonometric polynomial on 𝕋ⁿ with f̂(m) = 0 for |m|² < d. Then Re∫|f|^{p−2}f̄(−Δf) ≥ (d/(p−1))∫|f|^p and ‖e^{tΔ}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p for all t ≥ 0.

**Statement 4.** The same for the standard Gaussian measure on ℝⁿ: if f is a finite sum of Hermite polynomials of degrees ≥ d and N is the number operator, then ‖e^{−tN}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p for all t ≥ 0, p ≥ 2.
