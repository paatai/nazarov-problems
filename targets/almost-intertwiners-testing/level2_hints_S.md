Curated by Paata Ivanisvili

# Level 2 (only on request): statements of the key lemmas, no proofs

Notation: 𝒟 a dyadic grid of arcs (top 𝕋), P^ the parent of P, σ^(A) = ∫_A V*dσV with V(ζ)c = c₀ + ζ̄c₁ (a 2r×2r matrix), M[c] = ⟨Mc,c⟩, m^_P = Σ_{A⊇P}(|P|/|A|)²σ^(A) (invertible on ran σ^(𝕋)), Y_P = 1 − m^_P^{-1}σ^(P).
For f ∈ L²(σ): f_P = coefficient vector of the projection of f onto {1_P(c₀ + ζ̄c₁)}; g_P = m^_P^{-1}Σ_{A⊇P}(|P|/|A|)²σ^(A)f_A (Poisson average); y_P = f_P − g_P.
1. Σ_P m^_P[g_P − g_{P^}] ≤ ‖f‖².
2. If Λ_P ≥ 0 and Σ_{P⊆S}Λ_P ≤ B Σ_{A⊇S}(|S|/|A|)³σ^(A) for all S, then ΣΛ_P[g_P] ≤ C_r B‖f‖².
3. If Λ_P ≥ 0 and 𝕃_P[z] := Σ_{Q⊆P}Λ_Q[Y_QY_{Q^}⋯Y_P z] ≤ B σ^(P)[z] for all P, z, then ΣΛ_Q[y_Q] ≤ C_r B‖f‖².
4. The sum over larger arcs is Σ_{P⊇Q}a_{P,Q}f_P with a_{P,Q}c = B[Q]T(1_{P∖P[Q]}(c₀+ζ̄c₁)); write f_P = g_P + y_P.
