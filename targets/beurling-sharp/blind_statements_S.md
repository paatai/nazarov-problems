Curated by Paata Ivanisvili

# Blind statements S: two very different degrees, and very lacunary sequences

Notation. 𝕋 = ℝ/2πℤ; ‖·‖ is the supremum norm; 𝒯_n are the real trigonometric polynomials of degree ≤ n; E_n(f) is the distance of f from 𝒯_n in C(𝕋); L_s(f) = {x: |f(x)| ≤ e^{−s}}; |·| is the length.

You may use without proof Theorem 2 of the sheet `problems/N148-*/problem.tex` (read only Theorem 2 and the definitions it needs, not Theorem 4, not "What remains").

**S1.** There is an absolute constant c > 0 such that: let ‖f‖ = 1, 0 < β ≤ 1, n, n′ ≥ 1, 5 ≤ ℓ ≤ 2n, βn′ ≤ ℓ′ ≤ 2n′, ℓ′ ≥ 8ℓ, E_{n′}(f) ≤ e^{−ℓ′}, m = |L_ℓ(f)|, m′ = |L_{ℓ′}(f)|. If 0 < m ≤ cβ² and m′ > 0, then log(1/m′) ≥ cβ·min(n′/n, 1/m).

**S2.** Let 0 < β ≤ 1, n₁ ≥ 480, βn₁ ≥ 5, ρ₀ = 1, d_j = ⌊ρ_{j−1}n_j/48⌋, ρ_j = (ρ_{j−1}/17)·exp(−(βn_j+2)/(2d_j)), and n_{j+1} ≥ max(2n_j, 144βn_j/ρ_j) for all j. Then ρ_j ≥ (ρ_{j−1}/17)·exp(−68β/ρ_{j−1}), and there is a real even f ∈ C(𝕋), ‖f‖ = 1, with E_n(f) ≤ e^{−βn_j} for all n ≥ n_j, and |f| ≤ e^{−βn_j} for |x| ≤ ρ_j, for all j ≥ 1. (Other absolute constants are as good.)

**S3 (consequence).** Let M_j be the largest possible length of {|f| ≤ e^{−βn_j}} over all f with ‖f‖ = 1 and E_n(f) ≤ e^{−βn_j} for n ≥ n_j, j ≥ 1. If n_{j+1}/n_j ≥ C/ρ_j, then for fixed β both bounds for 1/M_j are iterated exponentials of height j.
