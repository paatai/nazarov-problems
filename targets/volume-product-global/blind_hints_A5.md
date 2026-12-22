Curated by Paata Ivanisvili

# Hints for the statements in `blind_statements_A5.md`

1. Let 𝓡 be the spherical Radon transform, r = ρ_K^{n−1}/Eρ_K^{n−1}, a = 𝓡r. The assumption in (a) says that a−1 has only parts of degree ≥ 4, where the multipliers of 𝓡 are at most 3/((n−1)(n+1)). Normalize Eh_K = 1; the density of S_K (relative to the unit sphere) is s = c₁aⁿ⁺¹.
2. Arithmetic–geometric mean inequality for the radii of curvature: D = Δh+(n−1)h−(n−1)s^{1/(n−1)} ≥ 0 as a measure. Test it with h−min h.
3. The total mass of D is at most (n−1)(1−c₁^{1/(n−1)}); find c₁ from E[hs] = Eρⁿ.
4. d = log(h/ρ) ≥ 0. Bound Ed by E|∇h|²: 1−e^{−d} ≤ ⟨∇log h,∇log ρ⟩ almost everywhere, multiply by h, write log ρ = log h−d and integrate by parts with D again.
5. All terms are of second order in h−1 except one factor max(1−h); count the powers of n.
