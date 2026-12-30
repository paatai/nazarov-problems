Curated by Paata Ivanisvili

# N013, blind statements K (two claims; nothing here says how they are proved)

**Setting.** 𝕋 is the unit circle, r ≥ 1. A matrix measure of size r is a countably additive function on the Borel sets of 𝕋 with values in the positive semidefinite r×r matrices; ‖f‖²_σ = ∫⟨dσ f, f⟩ for f: 𝕋 → ℂʳ. An arc is a half-open arc of 𝕋 or 𝕋 itself. For matrix measures σ, w of size r and 0 < ρ < 1 put
 T_ρf(ξ) = ∫ dσ(ζ)f(ζ)/(ξ − ρζ), T_ρ*g(ζ) = ∫ dw(ξ)g(ξ)/(ξ̄ − ρζ̄), 𝒜 = sup_{|z|<1} ‖P_z[σ]^{1/2} P_z[w]^{1/2}‖,
where P_z[σ] = ∫ (1−|z|²)/|ζ−z|² dσ(ζ). Let 𝔱_ρ, 𝔱_ρ* be the least numbers with
 ‖T_ρ(1_I e)‖_w ≤ 𝔱_ρ ‖1_I e‖_σ and ‖T_ρ*(1_I e)‖_σ ≤ 𝔱_ρ* ‖1_I e‖_w for all arcs I and all CONSTANT vectors e ∈ ℂʳ.

**Claim K1.** There is a constant C(r), which depends only on r, such that for all matrix measures σ, w of size r and all 0 < ρ < 1
 ‖T_ρ‖_{L²(σ)→L²(w)} ≤ C(r)(𝒜 + 𝔱_ρ + 𝔱_ρ*).
(One can take a power of r. The dependence on r is not important for the check.)
Known: for r = 1 this is in substance the two-weight theorem for the Hilbert transform (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen). Verified in this project: the same inequality if one tests on all functions 1_I(e₀ + ζ̄e₁) and 1_I(e₀ + ξe₁) (Theorem 1 of `blind_statements_S.md`). The new point is that constant vectors are enough also for r ≥ 2.

**Claim K2.** (i) There is an absolute constant c > 0 such that for every r ≥ 2 there are matrix measures σ, w of size r with finite disjoint supports, 𝒜 ≤ 1 and 𝔱_ρ + 𝔱_ρ* ≤ 1 for all ρ < 1, but lim_{ρ→1} ‖T_ρ‖ ≥ c log r.
(ii) There are unitary operators U₁, U₂ with pure point spectrum on Hilbert spaces H₁, H₂ and Hilbert–Schmidt operators A: ℓ² → H₁, B: ℓ² → H₂ such that the operator valued measures σ(E) = A*1_E(U₁)A, w(E) = B*1_E(U₂)B satisfy the tests above for all arcs and all e ∈ ℓ² with constants that do not depend on ρ, but there is no bounded operator X with XU₁ − U₂X = BA*.
May be used: M. Goldberg, Proc. AMS 130 (2002), 529–531, Theorem 1 (also Nazarov, Pisier, Treil, Volberg, J. reine angew. Math. 542 (2002)): for every r there are a function f ∈ L²([0,1); ℂʳ) and positive semidefinite r×r matrices A_I, I dyadic, with Σ_{J⊆I} A_J ≤ |I|·1 for all I and Σ_I⟨A_I⟨f⟩_I, ⟨f⟩_I⟩ ≥ c(log r)²‖f‖².

If a claim is false, give a counterexample. If it is true, give a complete proof. Results on weighted inequalities for matrix measures must be proved, not quoted.
