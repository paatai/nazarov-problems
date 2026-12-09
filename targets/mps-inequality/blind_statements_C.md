# Blind statements C — mps-inequality (N138), third pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_C.md` or any audit
of it. You may use the verified results of the earlier passes (`AUDIT.md`, first and second pass; the final paper
`paper/mps-inequality/main.tex`, version 2, in particular its Theorem A, Theorem D, Corollary E and the lemmas they use), with citations.

**Setting.** I = [−1/2, 1/2], e_x(t) = e^{2πixt}. For a finite 1-separated set Λ = {λ_1 < … < λ_N} ⊂ ℝ and coefficients a = (a_λ), put
f = Σ a_λ e_λ, R(λ) = the rank of λ in Λ, W(a) = Σ |a_λ|/R(λ), and ‖x‖ = dist(x, ℤ). Nazarov's question (critical length Δ = 1): is
∫_I |f| ≥ c W(a) with an absolute c > 0?

**R1 (slowly twisted sets).** Suppose ‖λ_k − λ_i‖ ≤ κ log(k/i) for all 1 ≤ i < k ≤ N. Then ∫_I |f| ≥ c_G(κ) W(a), where c_G(κ) > 0 depends only on
κ for κ small; the claim is c_G(10⁻³) ≥ 1/166.9 (and c_G(5·10⁻³) ≥ 1/687). (Every gap may be non-integer; e.g. λ_j = n_j + κ log j for
increasing integers n_j with n_{j+1} − n_j ≥ 1.)

**R2 (slowly twisted segments are protected).** Let Λ be finite and 1-separated and Γ = {γ_1 < … < γ_m} consecutive elements of Λ with ranks
ℓ+1, …, ℓ+m, with ‖γ_k − γ_i‖ ≤ κ log((ℓ+k)/(ℓ+i)) for 1 ≤ i < k ≤ m. Then Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C_H(κ) ∫_I |f| for all coefficients
(on all of Λ), with C_H(κ) depending only on κ for κ small; the claim is C_H(10⁻³) ≤ 583.7.

**R3 (fast twist changes are necessary).** Call a gap λ_{l+1} − λ_l κ-fast if ‖λ_{l+1} − λ_l‖ > κ log(1 + 1/l). If Λ has b κ-fast gaps, then
W(a) ≤ (b+1) C_H(κ) ∫_I |f|. Consequently, if ∫_I |f| ≤ ρ W(a), then Λ has at least 1/(C_H(κ)ρ) − 1 κ-fast gaps.

For each Ri report: proved (with your proof and your constant), false (with a counterexample), or not reconstructed; state any extra
hypothesis. Exact constants are part of the claim, but a proof with a worse explicit constant counts as a reconstruction of the qualitative
statement (say so).
