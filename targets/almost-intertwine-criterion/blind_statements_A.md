Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N013, existence of almost intertwiners)

Prove or refute the statements from the definitions. Do not open other files of this folder.

## Setting
U₁, U₂ are unitary operators on Hilbert spaces H₁, H₂ (any spectral type), K: H₁ → H₂ is bounded. Equation (1): XU₁ − U₂X = K, X: H₁ → H₂ bounded.
S_n = Σ_{k=0}^{n−1}U₂^{−k−1}KU₁^k, n ≥ 1; s = sup_n‖S_n‖ ∈ [0,∞]; R_t = Σ_{k≥0}t^kU₂^{−k−1}KU₁^k for 0 < t < 1.
For a nonnegative r×r matrix measure M on 𝕋: T_n(M) = (∫ζ^{l−k}dM(ζ))_{0≤l,k<n} (an nr×nr matrix). ρ = spectral radius. For linear A: ℂʳ → H₁, B: ℂʳ → H₂: M_A(E) = A*1_E(U₁)A, M_B(E) = B*1_E(U₂)B.

## Claims
**Theorem 1.** (a) (1) has a bounded solution if and only if s < ∞. The least norm m of the solutions satisfies m ≤ s ≤ 2m. If s < ∞, every weak limit point X of −(1/n)Σ_{k=1}^nS_k is a solution, and all solutions are X+Y with YU₁ = U₂Y.
(b) (1) has a bounded solution if and only if sup_{0<t<1}‖R_t‖ < ∞.
(c) Let K = BA* have finite rank. Then ‖S_n‖² = ρ(T_n(M_A)T_n(M_B)). So (1) has a bounded solution if and only if sup_nρ(T_n(M_A)T_n(M_B)) < ∞, and then m² ≤ sup_nρ(T_n(M_A)T_n(M_B)) ≤ 4m².

**Corollary 2.** Let a ∈ H₁, b ∈ H₂ have the scalar spectral measures μ, ν. There is a bounded X with XU₁ − U₂X = (·,a)b if and only if sup_nρ(T_n(μ)T_n(ν)) < ∞.
