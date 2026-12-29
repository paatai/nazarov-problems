Curated by Paata Ivanisvili

# N013: which commutators occur? A criterion for every rank

Constructor's file, version A. Problem N013 (Nazarov–Volberg 2002, §7, item 1): what can be said about an operator X that intertwines two (singular) unitary operators up to a compact operator, in particular up to an operator of rank one? The sheet describes such operators and characterizes the asymptotic equality of the averaged wave operators. It left one item open: "for commutators of rank ≥ 2, conditions on the spectral measures for the existence of the operator that can be tested". Theorem 1 gives such a condition for every rank and every spectral type.

## Setting
U₁, U₂ are unitary operators on Hilbert spaces H₁, H₂ (no assumption on the spectral type), K: H₁ → H₂ is a bounded operator. We look for bounded operators X: H₁ → H₂ with

(1) XU₁ − U₂X = K.

Put S_n = Σ_{k=0}^{n−1}U₂^{−k−1}KU₁^k, n ≥ 1, and s = sup_n‖S_n‖ ∈ [0,∞]; for 0 < t < 1 put R_t = Σ_{k≥0}t^kU₂^{−k−1}KU₁^k.
For a nonnegative r×r matrix measure M on 𝕋 let T_n(M) = (∫ζ^{l−k}dM(ζ))_{0≤l,k<n}, an nr×nr nonnegative matrix. ρ(·) is the spectral radius. If A: ℂʳ → H₁, B: ℂʳ → H₂ are linear, then M_A(E) = A*1_E(U₁)A and M_B(E) = B*1_E(U₂)B are the matrix spectral measures.

## Claims
**Theorem 1.** *(a) (1) has a bounded solution if and only if s < ∞. The least norm m of the solutions satisfies m ≤ s ≤ 2m. If s < ∞, every weak limit point X of the operators −(1/n)Σ_{k=1}^nS_k is a solution, and all solutions are X+Y with YU₁ = U₂Y.*
*(b) (1) has a bounded solution if and only if sup_{0<t<1}‖R_t‖ < ∞.*
*(c) Let K = BA* have finite rank (every operator of rank ≤ r has this form with A, B defined on ℂʳ). Then ‖S_n‖² = ρ(T_n(M_A)T_n(M_B)). So (1) has a bounded solution if and only if*
sup_nρ(T_n(M_A)T_n(M_B)) < ∞,
*and then m² ≤ sup_nρ(T_n(M_A)T_n(M_B)) ≤ 4m².*

So for commutators of finite rank the existence of X is decided by the Fourier coefficients of the two matrix spectral measures M_A, M_B, and only by them.

**Corollary 2 (rank one).** *Let a ∈ H₁, b ∈ H₂ have the scalar spectral measures μ, ν. There is a bounded X with XU₁ − U₂X = (·,a)b if and only if sup_nρ(T_n(μ)T_n(ν)) < ∞.*

**Known part.** (a) is a special case of a theorem of C. Badea, Studia Math. 150 (2002), 273–293, arXiv:math/0501154, Theorems 2.1 and 2.3 and Corollary 2.2 (there for power bounded operators and isometries); the principle that the partial sums decide is in M. Lin, R. Sine, J. Operator Theory 10 (1983), 153–166. The proof below is short and self-contained. The form (c) with block Toeplitz matrices was not found in the literature. For self-adjoint operators and for kernels of Hilbert–Schmidt type there are the criteria of Rosenblum (1969) and Kapustin (2015), which are quoted on the sheet; they are formulated for the regularized operators, not for the spectral measures.

## Proof
(a) If X solves (1), then U₂^{−k−1}KU₁^k = U₂^{−k−1}XU₁^{k+1} − U₂^{−k}XU₁^k. The sum telescopes: S_n = U₂^{−n}XU₁^n − X. So s ≤ 2‖X‖.

Let s < ∞. We have
S_kU₁ − U₂S_k = Σ_{j=0}^{k−1}(U₂^{−j−1}KU₁^{j+1} − U₂^{−j}KU₁^j) = U₂^{−k}KU₁^k − K.
Let Y_n = −(1/n)Σ_{k=1}^nS_k; ‖Y_n‖ ≤ s. Then
Y_nU₁ − U₂Y_n = K − (1/n)Σ_{k=1}^nU₂^{−k}KU₁^k = K − (1/n)(U₂S_{n+1} − K),
because U₂S_{n+1} = Σ_{k=0}^nU₂^{−k}KU₁^k. The last term has norm at most (s+‖K‖)/n → 0. Bounded sets of operators are relatively compact in the weak operator topology, and X ↦ XU₁ − U₂X is continuous in it. So every weak limit point X solves (1) and ‖X‖ ≤ s. In particular there is a solution, m ≤ s (the infimum of the norms is attained by the same compactness), and s ≤ 2m by the first part. Two solutions differ by an operator Y with YU₁ = U₂Y.

(b) If X solves (1), then R_t = Σ_{k≥0}t^k(U₂^{−k−1}XU₁^{k+1} − U₂^{−k}XU₁^k) = −X+(1−t)Σ_{k≥1}t^{k−1}U₂^{−k}XU₁^k, so ‖R_t‖ ≤ 2‖X‖. Conversely let ‖R_t‖ ≤ s′ for all t. Then
−(R_tU₁ − U₂R_t) = Σ_{k≥0}t^k(U₂^{−k}KU₁^k − U₂^{−k−1}KU₁^{k+1}) = K − (1−t)Σ_{k≥1}t^{k−1}U₂^{−k}KU₁^k = K − (1−t)R_t′, where R_t′ = Σ_{k≥0}t^kU₂^{−k−1}KU₁^{k+1} = R_tU₁.
So −(R_tU₁ − U₂R_t) → K in norm as t → 1, and every weak limit point of −R_t solves (1).

(c) Let 𝒜_n: (ℂʳ)ⁿ → H₁, 𝒜_n(c_k) = Σ_{k<n}U₁^{−k}Ac_k and ℬ_n: (ℂʳ)ⁿ → H₂, ℬ_n(c_k) = Σ_{k<n}U₂^{−k−1}Bc_k. Since 𝒜_n*h = (A*U₁^kh)_k, we get ℬ_n𝒜_n* = Σ_kU₂^{−k−1}BA*U₁^k = S_n. The block (l,k) of 𝒜_n*𝒜_n is A*U₁^lU₁^{−k}A = ∫ζ^{l−k}dM_A, so 𝒜_n*𝒜_n = T_n(M_A), and in the same way ℬ_n*ℬ_n = T_n(M_B). Hence ‖S_n‖² = ‖S_n*S_n‖ = ρ(𝒜_nℬ_n*ℬ_n𝒜_n*) = ρ(ℬ_n*ℬ_n𝒜_n*𝒜_n) = ρ(T_n(M_B)T_n(M_A)) = ρ(T_n(M_A)T_n(M_B)), since ρ(CD) = ρ(DC). Now apply (a). ∎

## Remarks
1. For singular U₁, U₂ and rank one the condition of Corollary 2 is equivalent to the boundedness of the two-weight Cauchy transform from L²(μ) to L²(ν), and so to the Poisson–A₂ condition together with the testing conditions on arcs (the theorems quoted on the sheet). For rank ≥ 2 the condition of Theorem 1(c) is not a testing condition on arcs; it asks for a uniform bound of finite matrices whose entries are the Fourier coefficients of M_A and M_B.
2. The necessary condition ρ(T_1(M_A)T_1(M_B)) < ∞ is empty, and n → ∞ is needed: for μ = ν = δ_1, T_n is the matrix of ones, ρ(T_n²) = n².

## Ledger
Theorem 1 and Corollary 2: [proved] here. Part (a): known (Badea 2002).
