Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): a reduction for the quantitative Zygmund theorem (N133)

Only definitions, known facts and claims. Please prove or refute the claims from this file alone. Do not open the other files of this target.

## Definitions

- 𝕋 = ℝ/ℤ, |·| is Lebesgue measure. For Λ ⊂ ℤ, R(Λ) = sup_{r≠0} card{(λ,λ′) ∈ Λ × Λ : λ − λ′ = r}. L²_Λ is the space of all f ∈ L²(𝕋) whose Fourier coefficients vanish outside Λ. For measurable E with |E| > 0, C(E,Λ) is the best constant in ∫_𝕋|f|² ≤ C(E,Λ)∫_E|f|² for f ∈ L²_Λ.
- An *arc* is a closed arc of 𝕋 of positive length less than 1. An *arc-set* is a non-empty finite union of arcs, or 𝕋. For an arc-set F ≠ 𝕋 the *components* are its maximal arcs c, with length ℓ_c; the *gaps* are the components (open arcs) of 𝕋 ∖ F. Each gap has two *neighbours*, the components next to it (they coincide if F has only one component).
- Let 0 < θ ≤ 1/16. A gap g of F with neighbours c, c′ is *θ-thin* if |g| ≤ θ(ℓ_c + ℓ_{c′}) (for one component: |g| ≤ 2θℓ_c). F is *θ-thick* if F ≠ 𝕋 and F has no θ-thin gap.
- The *θ-closure* cl_θ(F): add to F the closures of all its θ-thin gaps, and repeat this with the new set until there is no θ-thin gap or the set is 𝕋. Put cl_θ(𝕋) = 𝕋.

## Known facts that may be used

- **(F1)** If E′ ⊂ 𝕋 is measurable with |E′| > 0 and 1 ≤ R(Λ) ≤ R, there is a subspace V ⊂ L²_Λ with dim V ≤ 4R/|E′| and ∫_{E′}|g|² ≥ ½|E′|·‖g‖² for all g ∈ L²_Λ orthogonal to V.
- **(F2)** There is an absolute constant C₀ with the following property. Let f ∈ L²(𝕋), f ≠ 0, be defined and finite at every point, F ⊂ 𝕋 measurable, n ≥ 1, κ ≥ 0, 0 < δ ≤ 1. Suppose that for all s₀,…,s_n ∈ [0,4δ] there is a unit vector a ∈ ℂ^{n+1} with ‖Σ_k a_k f(· + s_k)‖₂ ≤ κ. Let J₁,…,J_M be arcs of length at most δ with |J_i ∩ F| ≥ ½|J_i|, and let almost no point lie in more than two of them. Then ∫_{∪J_i}|f|² ≤ C₀ⁿ(∫_F|f|² + κ²).
- **(F3)** If f is a trigonometric polynomial such that |f|² is not constant, and 0 < μ < 1, then some sublevel set F = {|f|² ≤ s} has measure μ. It is an arc-set up to finitely many points, and ∫_F|f|² ≤ ∫_E|f|² for every measurable E with |E| = μ. Trigonometric polynomials are dense in L²_Λ.

(F1), (F2) and (F3) are parts of a proof that was checked before; they need not be proved again.

## Claims

**Claim 0 (the closure).** The θ-closure is well defined, and cl_θ(F) is 𝕋 or θ-thick. If F ⊂ F′ are arc-sets, then cl_θ(F) ⊂ cl_θ(F′). If one starts with F and fills θ-thin gaps of the current set one at a time, in any order, until none is left, the final set is cl_θ(F).

**Claim 1 (growth).** There is an absolute constant C₁ such that for all 0 < θ ≤ 1/16, R ≥ 1, all Λ with 1 ≤ R(Λ) ≤ R and every θ-thick arc-set G there is an arc-set G₁ ⊃ G, depending only on G and θ, with |G₁| ≥ (1 + θ/16)|G| and

  ∫_{G₁}|f|² ≤ exp(C₁R/|G|) ∫_G|f|²  for all f ∈ L²_Λ.

**Claim 2 (reduction).** Let 0 < θ ≤ 1/16 and β ≥ 1. The following are equivalent.

(i) For every R ≥ 1 there is B_R < ∞ with log C(E,Λ) ≤ B_R|E|^{−β} for all Λ with 1 ≤ R(Λ) ≤ R and all measurable E with |E| > 0.

(ii) For every R ≥ 1 there is A_R < ∞ with ∫_{cl_θ(F)}|f|² ≤ exp(A_R|F|^{−β})∫_F|f|² for all Λ with 1 ≤ R(Λ) ≤ R, all f ∈ L²_Λ and all arc-sets F.

Quantitatively, (i) implies (ii) with A_R = B_R, and (ii) implies (i) with B_R = (C₂/θ)(A_R + R), C₂ absolute.

**Claim 3 (dense form).** Let 0 < ε ≤ 1, 0 < θ ≤ min(1/16, ε/8) and β ≥ 1. Then (ii) is equivalent to: for every R ≥ 1 there is A′_R < ∞ with ∫_H|f|² ≤ exp(A′_R|F|^{−β})∫_F|f|² for all Λ with 1 ≤ R(Λ) ≤ R, all f ∈ L²_Λ and all arc-sets F ⊂ H ⊂ cl_θ(F) with |H ∖ F| ≤ ε|F|. One can take A_R = (3/ε)A′_R.
