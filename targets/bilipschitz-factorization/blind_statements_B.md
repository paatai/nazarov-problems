# Blind statements B — bilipschitz-factorization (N082), second pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_B.md`, `code_B/`, `audit_hostile_B.md` or `code_hostile_B/`. You may read
`targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, the first-pass audit and blind reports, `AUDIT.md` up to and including the first-pass
verdict, and the final paper `paper/bilipschitz-factorization/main.tex` ("[P]").

Owner directive: do not optimize constants; qualitative statements with any explicit (or merely existing) constants are enough.

## Setting
As in subsection subsec:firstproof of [P]: λ ∈ ℝ ∖ {0}; φ a positive solution of Δφ + λφ = 0 in the unit disc 𝔻 with
0 < inf φ ≤ sup φ < ∞ (for instance the solution of Lemma 3.3 of Nazarov–Polterovich–Sodin); the functions 𝓔_j and the NPS map h_F of [P];
F_δ = Re Σ_{j=1}^N (e^{iα}/j) δ^{−j} 𝓔_j with N ≥ 1, α ∈ ℝ, δ > 0, and h_δ = h_{F_δ}; z* ∈ 𝔻 and s > 0 with D(z*, s) ⊂ 𝔻; the local scale
factor λ_δ = δ^{−1} max_{|z−z*|≤δ} |h_δ(z) − h_δ(z*)| (Remark rem:missing of [P]); the model map of Proposition E(a) of [P]; Problem prob:lip of [P].

## Statements
- **R1 (lower bound for λ_δ).** There are δ₀ > 0 and c₀ > 0, depending only on λ, sup|μ| (the Beltrami bound of the construction), s and
  max |∇φ|/φ on D(z*, s/2), such that for every N ≥ 1, every α ∈ ℝ and every 0 < δ < δ₀: λ_δ ≥ c₀. No bound on |Dh_δ| is assumed.
- **R2 (the Beltrami coefficient near z*, uniformly in N).** For C₁δ ≤ |z − z*| ≤ r₁ (suitable C₁, r₁ independent of N and α), the Beltrami
  coefficient of the NPS map agrees with that of the model map of Proposition E(a) (centred at z*, of order N − 1) up to an error
  O(δ/|z − z*| + |z − z*|), with the O-constant independent of N and α.
- **R3 (negative answer to Problem prob:lip for the NPS map).** If moreover φ(z*) ≠ 1, then for every L < ∞ there are N, α and δ_i → 0 such that
  |Dh_{δ_i}| ≤ L a.e. on D(z*, s) fails. Consequently, for 0 < |λ| small, q ≡ λ and φ from NPS Lemma 3.3,
  sup_F ‖Dh_F‖_{L^∞(½𝔻)} = ∞ over the admissible F (F/φ non-constant): the NPS construction does not give the one-sided bound (Lip) of [P].

## What to report
For each Ri: proved / false / not reconstructed; extra hypotheses; which lemmas of [P] you use (they were audited in the first pass).
Priority: R1, R3, R2. Numerical evidence (for example of the scale factor at several N) is welcome but not a proof.
