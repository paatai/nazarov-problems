Curated by Paata Ivanisvili

# Additional statements (level 1): variational formula and approximation for the pressure at the scale α = 1

These statements refine Theorems 1 and 2 of `blind_statements_A.md`, which may be used. Notation (F, U, Φ_T, p_1, I, J, c_1) as there.

## Definitions
- W is a complex white noise on ℂ: W(φ), φ ∈ L²(ℂ,dA), is complex linear in φ, the W(φ) are jointly Gaussian and centred, E W(φ)W(χ)‾ = ∫φχ̄ dA and E W(φ)W(χ) = 0. With K(z,w) = exp(zw̄−|z|²/2−|w|²/2), F̂(z) = π^{−1/2}W(K(z,·)) and F(z) = F̂(z)e^{|z|²/2} is a Gaussian entire function.
- For T ∈ ℕ let S_T = {0 < Re y < T} and F_{S_T}(z) = e^{|z|²/2}π^{−1/2}W(1_{S_T}K(z,·)), an entire function; almost surely it has no zeros on [0,T]. Φ(T) = −(1/2π)·(increment of a continuous branch of arg F_{S_T} along [0,T] from left to right).
- Let (φ_n)_{n≥1} be an orthonormal basis of L²(S_1), φ_{j,n}(y) = φ_n(y−j)exp(−i j Im y) for j ∈ ℤ, X_{j,n} = W(φ_{j,n}), X_j = (X_{j,n})_n ∈ 𝓧 = ℂ^ℕ. The X_j are independent with the law π = N_ℂ(0,1)^{⊗ℕ}. Φ(T) is a function of (X_0,…,X_{T−1}). P = π^{⊗ℤ}, σ is the shift.
- For a shift-invariant probability measure Q on 𝓧^ℤ with marginals Q_T on (X_0,…,X_{T−1}): h(Q) = lim_{T→∞}T^{−1}H(Q_T|P_T) ∈ [0,∞], H the relative entropy.

## Claims
**Theorem 4.** If h(Q) < ∞, the limit e(Q) = lim_{T→∞}T^{−1}E_QΦ(T) exists and is finite. For every θ ∈ ℝ and x ∈ ℝ
  p_1(θ) = max{θe(Q)−h(Q) : h(Q) < ∞}, I(x) = min{h(Q) : h(Q) < ∞, e(Q) = x},
and both extrema are attained.

**Theorem 5.** There is a constant C such that |p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{11}T^{−1/11} for all θ ∈ ℝ and all integers T ≥ 8.

**Proposition 11.** For δ > 0 there is a unique λ = λ(δ) > 0 such that s(k) = (1−λ(k−δ)e^{−k²/2})^{−1} is positive for all k ∈ ℝ and ∫_ℝ(k−δ)e^{−k²/2}s(k)dk = 0. With J_G(δ) = ∫_ℝ(s(k)−1−log s(k))dk one has J(δ) ≤ J_G(δ) for every δ > 0, J_G(δ) = (2/3)δ³+O(δ log δ) as δ → ∞, and J_G(δ) ~ 2√π δ² as δ → 0.

## What may be used
Theorems 1–3 of `blind_statements_A.md`; standard facts on relative entropy; the Gibbs variational principle for finite systems.

## What is not claimed
No closed formula; no uniqueness of the maximizing Q; no differentiability of p_1; no optimality of the exponents 11 and 1/11.
