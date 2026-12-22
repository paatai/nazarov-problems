Curated by Paata Ivanisvili

# N121, second target, part 2: hints for a blind reconstruction (use only if blocked)

Notation as in `blind_statements_A_part2.md`; o = 0, R = 1, S the unit sphere, v a unit vector, m = d−2, η = cos θ_0, κ = sin θ_0; p_j ∈ K∩S, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0.

**Hint 1 (polar coordinates).** (d+1)∫_K(⟨x,v⟩−c_d)dx = ∫_S h_θ(ρ_K(θ))dθ with the radial function ρ_K and h_θ(ρ) = ρ^d(ρ⟨θ,v⟩−η).

**Hint 2 (one contact point at a time).** Look for functions F_e(θ,ρ), e ∈ S, that are affine in e and satisfy Σλ_jF_{p_j}(θ,·) = h_θ. Then it suffices to prove ∫_S F_e(θ,ρ_K(θ))dθ ≤ 0 for one contact point e. A choice that works: let n be the unit vector in the direction of θ−⟨θ,v⟩v; take F_e = (1+⟨n,e⟩)h_θ if ⟨θ,v⟩ ≤ η, and for ⟨θ,v⟩ > η subtract a term proportional to ⟨n,e⟩+k⟨e,v⟩ with k = ((d−1)κ+1)/η, such that F_e(θ,1) = (1−k⟨e,v⟩)h_θ(1). If ⟨e,v⟩ is smaller than a negative constant, then h_θ itself can be used with this single contact point.

**Hint 3 (flux).** Let σ = ⟨e,v⟩. In a half-plane bounded by the line Re let u be the polar angle with respect to o. For a function w(u) ≥ 0 the field w(u)(η−σ/d−⟨x,v⟩)^+(x−e) has a nonnegative flux through the boundary of the section of K. Write this in polar coordinates.

**Hint 4 (ray by ray).** Choose w as the solution of a linear differential equation of first order such that the inequality of Hint 3 dominates F_e on every ray; w may jump upwards. The inequality is an equality only for σ = 0 in the half-plane that contains v. Near this case use first and second derivatives.
