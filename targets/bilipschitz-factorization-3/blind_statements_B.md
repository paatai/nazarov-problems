Curated by Paata Ivanisvili

# N082, third folder: statements for a blind reconstruction (constructor B)

Setting and claims only. 𝔻 = {|z| < 1}, r𝔻 = {|z| < r}. q ∈ C^∞(𝔻̄) is real; all solutions are real and smooth in 𝔻. For a solution F and a positive solution φ of the same equation ΔF + qF = 0, Δφ + qφ = 0, a factorization F = φ·(U∘h) with a homeomorphism h of a domain onto a plane domain and U harmonic means that (F/φ)∘h^{−1} is harmonic. A homeomorphism h of a domain onto a plane domain is K-quasiconformal if h ∈ W^{1,2}_loc and |Dh|² ≤ K|det Dh| a.e. (|·| = operator norm; both orientations are allowed), and L-bi-Lipschitz if L^{−1}|z₁−z₂| ≤ |h(z₁)−h(z₂)| ≤ L|z₁−z₂|.

Known before (may be used if wanted; `problems/N082-*/problem.tex`, Part A): (A1) for every φ that is not constant in ½𝔻 and every L there is F such that no L-bi-Lipschitz h of ½𝔻 makes (F/φ)∘h^{−1} harmonic; (A3) for q = λ constant and small, one F against all φ with |φ−1| ≤ C₀|λ| for the constants 1+M|λ|.

**Statement 1 (one-sided bounds; φ is given before F).** Let φ > 0 be a solution in 𝔻 that is not constant in ½𝔻, and let 1 ≤ K < ∞, L < ∞. There is a solution F in 𝔻 such that for every K-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 for which (F/φ)∘h^{−1} is harmonic in 𝔻
 (a) ess sup_{½𝔻}|Dh| > L, and (b) ess sup_{h(½𝔻)}|D(h^{−1})| > L.
(One F for both (a) and (b).)

**Statement 1' (local form).** Let φ > 0 be a solution in 𝔻, D a disc with D̄ ⊂ 𝔻 in which φ is not constant, K, L as before. There are a compact set 𝖪 ⊂ D with 𝔻∖𝖪 connected and a solution F_𝖪 of ΔF+qF = 0 in a neighbourhood of 𝖪 such that no K-quasiconformal homeomorphism h of 𝔻 onto a plane domain with h(0) = 0, |h(½)| = 1 has the properties: (F_𝖪/φ)∘h^{−1} is harmonic in the interior of h(𝖪), and [|Dh| ≤ L a.e. in D or |D(h^{−1})| ≤ L a.e. in h(D)].

**Statement 2 (one F against all φ, constants close to 1).** Let q₀ ∈ C^∞(𝔻̄) be real and not identically 0 in ½𝔻. There are c > 0 and λ₀ > 0, depending on q₀ only, such that for every real λ with 0 < |λ| ≤ λ₀ there is a solution F of ΔF+λq₀F = 0 in 𝔻 with the following property: if φ is any positive solution of Δφ+λq₀φ = 0 in 𝔻 (it may depend on F; no bounds are assumed) and h is a homeomorphism of ½𝔻 onto a plane domain for which (F/φ)∘h^{−1} is harmonic, then h is not (1+c|λ|log(1/|λ|))-bi-Lipschitz.

**Statement 2' (one-sided, for the class of maps of the source).** With q₀ as in Statement 2 there are c > 0 and λ₀ > 0, depending on q₀ only, such that for 0 < |λ| ≤ λ₀ there is a solution F of ΔF+λq₀F = 0 in 𝔻 with the following property. Put κ = c|λ|log(1/|λ|). If φ is any positive solution of the same equation in 𝔻 and h is a (1+κ)-quasiconformal homeomorphism of 𝔻 onto 𝔻 with h(0) = 0 for which (F/φ)∘h^{−1} is harmonic in 𝔻, then ess sup_{½𝔻}|Dh| > 1+κ and ess sup_{h(½𝔻)}|D(h^{−1})| > 1+κ.

**Statement 3 (category).** Suppose that ΔF+qF = 0 has a positive solution in 𝔻. Let Sol be the space of all solutions in 𝔻 with locally uniform convergence, and let 𝒫 be {φ ∈ Sol: φ > 0, φ(0) = 1}, or {φ ∈ Sol: C^{−1} ≤ φ ≤ C} for a constant C for which this set has more than one element.
 (a) There is a dense G_δ subset 𝒮 of Sol such that for every F ∈ 𝒮 there is a dense G_δ subset 𝒫(F) of 𝒫 with the property: if φ ∈ 𝒫(F) and h is a quasiconformal homeomorphism (with any K) of 𝔻 onto a plane domain for which (F/φ)∘h^{−1} is harmonic, then ess sup_𝔻|Dh| = ∞ and ess sup_{h(𝔻)}|D(h^{−1})| = ∞.
 (b) If φ ∈ 𝒫 is fixed and not constant in any annulus {1−ϵ < |z| < 1}, then the set of the F ∈ Sol for which this conclusion holds for φ and all such h is a dense G_δ.

**Statement 4 (one F against all φ, scale-invariant smallness).** Let 0 < ε < ¼. Here q ∈ C^∞(𝔻) need not be bounded at the circle.
 (a) There are a real radial q ∈ C^∞(𝔻) with sup_𝔻(1−|z|²)²|q(z)| ≤ ε and (1−|z|²)²q(z) → 0 as |z| → 1, a radial solution φ₀ of Δφ₀+qφ₀ = 0 in 𝔻 with |φ₀−1| ≤ ε, and one solution F of ΔF+qF = 0 in 𝔻 such that for every solution φ with 0 < inf_𝔻φ ≤ sup_𝔻φ < ∞ and every quasiconformal homeomorphism h (with any K) of 𝔻 onto 𝔻 for which (F/φ)∘h^{−1} is harmonic in 𝔻: ess sup_𝔻|Dh| = ∞ and ess sup_𝔻|D(h^{−1})| = ∞. Moreover, for no such φ there is a bi-Lipschitz homeomorphism h of 𝔻 onto a plane domain for which (F/φ)∘h^{−1} is harmonic.
 (b) Let K, L, C < ∞. There are a real radial q ∈ C_c^∞(𝔻) with sup_𝔻(1−|z|²)²|q(z)| ≤ ε, a radial solution φ₀ with |φ₀−1| ≤ ε, and one solution F such that for every solution φ with C^{−1} ≤ φ ≤ C in 𝔻 and every K-quasiconformal homeomorphism h of 𝔻 onto 𝔻 with h(0) = 0 for which (F/φ)∘h^{−1} is harmonic in 𝔻: ess sup_𝔻|Dh| > L and ess sup_𝔻|D(h^{−1})| > L.

**Statement 5 (large potentials).** For every L < ∞ there is N₀ such that for N ≥ N₀, q ≡ −N² and F(x+iy) = sinh(Nx): for no positive solution φ of Δφ+qφ = 0 in 𝔻 there is an L-bi-Lipschitz homeomorphism h of ½𝔻 onto a plane domain for which (F/φ)∘h^{−1} is harmonic.

**Statement 6 (the map of the source, one F for all φ).** Let q ≢ 0 in ½𝔻, 1 < C < ∞, L < ∞. For a solution φ with C^{−1} ≤ φ ≤ C and u = F/φ (not constant) let h_φ be the homeomorphism of 𝔻 onto 𝔻 with h_φ(0) = 0 and ∂_z̄h_φ = μ_φ∂_zh_φ, μ_φ = ((1−φ²)/(1+φ²))·conj(u_z)/u_z. There is one solution F of ΔF+qF = 0 in 𝔻 such that for every solution φ with C^{−1} ≤ φ ≤ C in 𝔻: ess sup_{½𝔻}|Dh_φ| > L and ess sup_{h_φ(½𝔻)}|D(h_φ^{−1})| > L.

Questions for the reader: Are the statements correct as formulated? Give a proof or a counterexample for each. Which of them are already contained in (A1), (A3)?
