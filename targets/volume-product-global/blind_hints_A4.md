Curated by Paata Ivanisvili

# Hints for the statements in `blind_statements_A4.md`

1. Let 𝓡 be the spherical Radon transform (mean over S∩u^⊥), λ_k its multipliers, E_k = k(k+n−2), r = ρ_K^{n−1}/Eρ_K^{n−1}, a = 𝓡r. For a solution h_Ka is constant. The assumption in (a) says that r has no harmonic part of degree 2.
2. With φ = log ρ_K, ψ = log h_K, d = ψ−φ ≥ 0: 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ almost everywhere (pair the gradient of h_K, a point of K, with the gradient of the gauge, a point of K°). Integrate against the weight ra; the right side is then diagonal in spherical harmonics. Which degrees have the good sign?
3. ae^d is a constant times r^{−1/(n−1)}. Multiply by r−1 and take the mean.
4. For n = 3, 4, 5 the numbers E_k|λ_k| are not bounded. Bound E|∇r|² with (Δ+n−1)e^{−φ} ≥ 0, tested with e^φrd, and use a part t·E|∇r|² of it.
5. Criterion that comes out, with R ≥ max ρ_K/min ρ_K, t ≥ 0, η = 1−(n−1)tR^{n−1}(1+R^{1/2}(nR²−1)) > 0: K is a ball if (n−1)|λ_6|Rⁿ < 1 and R·[(n−1)|λ_k|+(R^{n−1}−1)R·E_k(|λ_k|−t)_+/η] < 1 for k = 6, 10, 14, … .
6. Lemma 9: maximize E[ρ_{K₀}^{n−1}(w)|Tw|^{−1}] over the positive definite T with det T = 1 and s_max ≤ e^{x₀}s_min, and show that the maximum is not attained where s_max = e^{x₀}s_min. Gaussian integrals.
