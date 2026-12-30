Curated by Paata Ivanisvili

# Statements for a blind reconstruction (setting and claims only)

**Matrix measures.** 𝕋 is the unit circle, |I| the normalized length of an arc I (|𝕋| = 1). *Arc* means a half-open arc {e^{2πit} : a ≤ t < b}, 0 < b − a ≤ 1; 𝕋 itself is an arc. An r×r *matrix measure* σ (r < ∞) is a countably additive map from the Borel sets of 𝕋 to the positive semidefinite complex r×r matrices. For bounded Borel f: 𝕋 → ℂʳ let ‖f‖_σ² = ∫⟨dσ f, f⟩; L²(σ) is the corresponding Hilbert space. For |z| < 1 let P_z[σ] = ∫ (1−|z|²)|ζ−z|⁻² dσ(ζ).

**The operators.** For r×r matrix measures σ, w and 0 < ρ < 1 let
  T_ρ f(ξ) = ∫ dσ(ζ) f(ζ) / (ξ − ρζ), T_ρ: L²(σ) → L²(w); its adjoint is T_ρ* g(ζ) = ∫ dw(ξ) g(ξ) / (ξ̄ − ρζ̄).

**Constants.**
  𝒜 = sup_{|z|<1} ‖P_z[σ]^{1/2} P_z[w]^{1/2}‖,
  𝔗_ρ = sup ‖T_ρ(1_I p)‖_w / ‖1_I p‖_σ over all arcs I and all p(ζ) = e₀ + ζ̄e₁, e₀, e₁ ∈ ℂʳ,
  𝔗_ρ* = sup ‖T_ρ*(1_I p)‖_σ / ‖1_I p‖_w over all arcs I and all p(ξ) = e₀ + ξe₁, e₀, e₁ ∈ ℂʳ
(only nonzero denominators; sup ∅ = 0).

**Theorem 1.** For every r there is a number C(r) such that for all r×r matrix measures σ, w on 𝕋 and all 0 < ρ < 1
  ‖T_ρ‖_{L²(σ)→L²(w)} ≤ C(r)(𝒜 + 𝔗_ρ + 𝔗_ρ*).

**Theorem 2.** Let U₁, U₂ be unitary operators on Hilbert spaces H₁, H₂, 1 ≤ r < ∞, A: ℂʳ → H₁, B: ℂʳ → H₂ linear, and let M_A(E) = A*1_E(U₁)A, M_B(E) = B*1_E(U₂)B (1_E(U) is the spectral projection). Put σ = M_A, w = M_B. The following are equivalent:
(a) there is a bounded X: H₁ → H₂ with XU₁ − U₂X = BA*;
(b) 𝒜 < ∞ and sup_{0<ρ<1}(𝔗_ρ + 𝔗_ρ*) < ∞.
If they hold, the least norm m of these X satisfies 𝒜 + sup_ρ 𝔗_ρ + sup_ρ 𝔗_ρ* ≤ 6m and m ≤ C(r)(𝒜 + sup_ρ 𝔗_ρ + sup_ρ 𝔗_ρ*).

*Remarks on the task.* The spectral measures are arbitrary (atoms, also common atoms, are allowed). The case r = 1 is, in essence, the known two-weight theorem for the Hilbert transform (published for the tests on indicators); a proof for r ≥ 2 must not use unrefereed results as black boxes. Level 1: no hints. A level-2 file with statements of the key lemmas exists and is given only on request.
