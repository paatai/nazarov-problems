# Blind statements B — poincare-cube-lp (N205), second pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_B.md`, `code_B/`, `audit_hostile_B.md` or `code_hostile_B/`. You may
read `targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, `AUDIT.md` (up to and including the first-pass verdict) and the paper
`paper/poincare-cube-lp/main.tex` (κ_p^G at line 98; Problem prob:gauss at lines 511–522).

## Notation
γ_n is the standard Gaussian measure on ℝ^n, Z ~ γ_1, δ = 2 − p. W^{1,p}(γ_n) = {u ∈ W^{1,1}_loc(ℝ^n) : u, |∇u| ∈ L^p(γ_n)}.
For u ∈ L^p(γ_n): Ent_p(u) = ∫|u|^p dγ_n − |∫u dγ_n|^p (≥ 0 by Jensen) and Φ_p(u) = ∫|∇u|^p dγ_n − Ent_p(u). The inequality
(G) is Φ_p(u) ≥ 0. The nondecreasing Gaussian rearrangement of u is the nondecreasing function u^♯ : ℝ → ℝ with u^♯_# γ_1 = u_# γ_n.

## Statements
- **R1 (dimension reduction).** For 1 < p < ∞ and u ∈ W^{1,p}(γ_n): u^♯ ∈ W^{1,p}(γ_1) and ∫|(u^♯)′|^p dγ_1 ≤ ∫|∇u|^p dγ_n.
  Consequently the best constant in (G) is the same in every dimension n and is attained (as an infimum) over nondecreasing
  functions of one variable. (Sign-changing u allowed.)
- **R2 (one-dimensional inequality near p = 2).** There is p₀ < 2 such that Φ_p(ψ) ≥ 0 for every p ∈ [p₀, 2) and every
  ψ ∈ W^{1,p}(γ_1). (Claimed: p₀ = 2 − 10⁻⁶ explicitly; and, with a non-explicit δ₀ > 0, the stronger
  Ent_p(ψ) ≤ (1 − 0.00285 δ) E|ψ′|^p for p ∈ [2 − δ₀, 2).) Any p₀ < 2, explicit or not, counts.
- **R3 (answer to Problem prob:gauss).** (G) holds for all n ≥ 1, all φ ∈ W^{1,p}(γ_n) and all p ∈ [p₀, 2).
- **R4 (mean-zero derivative).** If 1 < p ≤ 2, p ≥ 1.769, ψ ∈ W^{1,p}(γ_1) and E ψ′(Z) = 0, then Φ_p(ψ) ≥ 0.
- **R5 (affine functions).** For p ∈ [1.9, 2) and every a ∈ ℝ: 1 + |a|^p − E|a + Z|^p ≥ 0.0228 δ (that is, Φ_p(a + x) ≥ 0.0228 δ).

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; constants. Priority: R1, R3 (from R1 and R2),
R2, R5, R4. For R1, state precisely which Gaussian isoperimetric and coarea results you use, with their hypotheses. Numerical
tests (for example of the one-dimensional infimum of E|ψ′|^p / Ent_p(ψ) near p = 2) only as evidence.
