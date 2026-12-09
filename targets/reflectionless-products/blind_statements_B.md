# Blind reconstruction B — statements only (target reflectionless-products, problem N060, second pass)

Allowed reading: the final paper `paper/reflectionless-products/main.tex` (20 pp.; definitions: the one-dimensional kernel k(t) = sign(t)|t|^{−β},
β = s − d + 1 ∈ (0, 1), restricted growth, hypothesis (H1), the field W_ν and the notion "k-reflectionless", the reduction from product
measures in ℝ^d to dimension 1, Theorem `thm:F`, Proposition `prop:G`, Problems `prob:halfline`, `prob:mixed`, `prob:full`), `NOTE.md` §§1–3,
the source `data/src/P111/main.tex`, and published literature (e.g. M. M. Fall, "Entire s-harmonic functions are affine", Proc. AMS 144 (2016),
or another precise Liouville theorem for the fractional Laplacian). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`,
every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Theorem B1).** ν = t_+^{β/2} dt is k-reflectionless (with the paper's definition, including restricted growth and (H1)). Consequently
(x_d)_+^{(s−d+1)/2} dm_d is reflectionless for the s-Riesz transform in ℝ^d, and Problem `prob:halfline` has a negative answer.
(Also check: among t_+^γ with β − 1 < γ < β, is γ = β/2 the only reflectionless exponent? The paper's Proposition `prop:G` excludes γ = β/2 − 1.)

**R2 (Theorem B2).** With c_β = sin(πβ/2)/π, the measure δ_{−1} + c_β t_+^{β/2} (1/(1 + t) + (2 − β)/(2β)) dt is k-reflectionless; so Problem
`prob:mixed` has a positive answer. (Constructor's key identity, for orientation: c_β ∫_0^∞ k(t − τ) τ^{β/2} (1 + τ)^{−1} dτ = −(1 + t)^{−β} for t > 0.)

**R3 (Theorem B3).** If ν ≠ 0 is k-reflectionless, supp ν ⊂ [0, ∞), and ∫^∞ τ^{−β} dν(τ) < ∞, then ν is a single atom.

**R4 (Theorem B4).** For λ > 1 and κ > β/2 let ν_{λ,κ} = Σ_{j∈ℤ} λ^{−jκ} δ_{λ^{−j}}. For every λ > 1 there is κ ∈ [β, 1 + β) such that ν_{λ,κ} is
k-reflectionless (purely atomic half-line examples; in ℝ^d: parallel hyperplanes accumulating at a hyperplane).

**R5 (Proposition B7).** If ν is a locally finite measure on ℝ with restricted growth and its field W_ν is constant Lebesgue-a.e., then
ν = c m_1 for some c ≥ 0.

Levels: Level 1 = R1 and R3; Level 2 = R1–R5.
