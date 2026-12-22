Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), target zygmund-union-2 (problem N132)

Only definitions, hypotheses, claims and known facts. Please prove or refute from this file alone.

## Definitions
- 𝕋 = ℝ/ℤ with normalized Lebesgue measure μ; e_r(x) = e^{2πirx} for r ∈ ℤ.
- For Λ ⊂ ℤ: L²_Λ = {f ∈ L²(𝕋) : f̂(k) = 0 for all k ∉ Λ}; R(Λ) = sup_{r ≠ 0} #{(λ,λ') ∈ Λ² : λ − λ' = r}.
- For measurable E ⊂ 𝕋 with μ(E) > 0, C(E,Λ) ∈ [1,∞] is the best constant in ∫_𝕋 |f|² dμ ≤ C(E,Λ) ∫_E |f|² dμ for all f ∈ L²_Λ.
- For F ⊂ ℤ^r: R(F) is defined in the same way with differences in ℤ^r; functions f(z) = Σ_{k∈F} c_k z^k on 𝕋^r (finite sums, z^k = z_1^{k_1}⋯z_r^{k_r})
  are taken with the Haar probability measure P on 𝕋^r.

## Claims
**Theorem 1.** For all integers J ≥ 1, R ≥ 1 and every m ∈ (1 − 1/J, 1] there is a number F_{R,J}(m) < ∞ such that: if Γ_1, …, Γ_J ⊂ ℤ
satisfy R(Γ_j) ≤ R, Λ ⊂ Γ_1 ∪ … ∪ Γ_J, and E ⊂ 𝕋 is measurable with μ(E) ≥ m, then C(E,Λ) ≤ F_{R,J}(m).
(Only the existence of F_{R,J}(m), depending on J, R, m alone, is claimed; no explicit form.)

**Corollary 2.** For all J, R ≥ 1 and ε ∈ (0, 1/J) there is δ > 0, depending only on J, R, ε, such that
μ{x ∈ 𝕋 : |f(x)| < δ‖f‖₂} < 1 − 1/J + ε for all Λ as in Theorem 1 and all f ∈ L²_Λ.

**Proposition 3.** Let J ≥ 2 and let Γ ⊂ Jℤ be infinite with R(Γ) ≤ R. For x ∈ [0,1) and j = 1, …, J put σ_j(x) = e^{2πi j⌊Jx⌋/J}, and let
H_j = {σ_j g : g ∈ L²_Γ}. Then:
(a) H_1, …, H_J are mutually orthogonal closed subspaces of L²(𝕋);
(b) for every j, every measurable E ⊂ 𝕋 and every η > 0 there is a subspace V ⊂ H_j with dim V ≤ R/(4η²) and
    |∫_E |u|² dμ − μ(E)‖u‖²| ≤ η‖u‖² for all u ∈ H_j orthogonal to V;
(c) H_1 + … + H_J contains an infinite-dimensional space of functions that vanish on [1/J, 1).

**Proposition 4.** Let n ≥ 2, 0 < κ ≤ 1, r ≥ 1, R ≥ 1, and let F = Λ_1 ∪ Λ_2 ⊂ {0,…,n−1}^r with R(Λ_1), R(Λ_2) ≤ R, such that any two distinct
points of F differ in at least κr coordinates. Let γ = κ/(4(n−1) log 3). Then for f = Σ_{k∈F} c_k z^k with ‖f‖₂ = 1:
P(|f| ≤ ε) ≤ 32(1+R) ε^γ for 0 < ε ≤ 1, and ‖f‖₂² ≤ (2/P(E)) (64(1+R)/P(E))^{2/γ} ∫_E |f|² dP for every measurable E ⊂ 𝕋^r with P(E) > 0.

## Known facts that may be used
- (Zygmund; Nazarov 1993, Theorem 3.6) If R(Λ) < ∞, then C(E,Λ) < ∞ for every E of positive measure, and C(E,Λ) is bounded by a function of
  R(Λ) and μ(E) only.
- (For Proposition 4 only; verified elsewhere in this project) If F ⊂ {0,…,n−1}^r is such that any two distinct points differ in at least
  κr coordinates, λ_4(F) is the best constant in ‖f‖_4 ≤ λ‖f‖_2 for f = Σ_{k∈F} c_k z^k, and ‖f‖₂ = 1, then
  P(|f| ≤ ε) ≤ 8 λ_4(F)^4 ε^γ for 0 < ε ≤ 1, with γ as in Proposition 4.
