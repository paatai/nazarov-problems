# Blind reconstruction B — statements only (target density-zero-spectrum, problem N161, second pass)

Allowed reading: the final paper `paper/density-zero-spectrum/main.tex` (15 pp.; definitions — Riesz skeletons Λ = {Σ_j ε_j k_j : ε_j ∈
{−A_j, …, A_j}, finitely many non-zero}, conditions (S1), (S2), the smear W, D*, Theorem `thm:B`, the periodization argument, Remark `rem:fast`,
Problems `prob:dioph`, M1–M3), `NOTE.md` §§1–3, and published literature (Weyl, Pisot–Hardy theorem, Eggleston, Kolmogorov three-series /
martingale convergence). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (criterion).** For any Riesz skeleton (arbitrary k_j > 0, A_j ∈ ℕ), assume (H): there is no real β ≠ 0 with Σ_j ‖β k_j‖ < ∞ (‖·‖ the
distance to ℤ). Then for every real α ≠ 0 and N ≥ 1 the set αΛ_{≥N} + ℤ is dense in ℝ (Λ_{≥N}: sums using only indices j ≥ N); hence
Λ + [−W, W] + cℤ = ℝ for every c > 0 and W > 0.

**R2 (Problem `prob:dioph` has a positive answer).** Let W > 0, A ∈ ℕ, θ = p/q > 4A + 1 rational in lowest terms with q ≥ 2 (e.g. A = 1,
θ = 11/2), k_j = Wθ^j, A_j = A. Then Λ satisfies (S1) and (S2), and Λ + [−W, W] + cℤ = ℝ for every c > 0.

**R3 (sharpness).** (a) For θ = (5 + √29)/2 (a Pisot number), A_j = 1, k_j = Wθ^j, (S1) holds but Λ + [−W, W] + cℤ ≠ ℝ (indeed not of full
measure) for c = Wθ. (b) Integer θ fails. (c) If Σ_j A_j k_j/k_{j+1} < ∞, then for some c > 0 the set Λ + [−W, W] + cℤ misses a set of
positive measure (a periodization gap), so no such skeleton answers Problem `prob:dioph`.

**R4 (non-Pisot ratios; random ratios).** Every non-Pisot real θ > 4A + 1 works in R2; and for independent bounded random ratios
k_{j+1}/k_j ∈ [a, a + κ] (a > 4A + 1, suitable κ) the conclusion of R2 holds almost surely.

**R5 (product-type candidates).** With (S1) for A_j = 1 and smear W′ = Σ_{j≥0} W_j < ∞, f_0 ∈ PW_{W_0} ∖ {0}, real a_j ∈ PW_{W_j}, φ_j ∈ ℝ, and
F_J(t) = f_0(t) Π_{j=1}^J (1 + a_j(t) cos(2πk_j t + φ_j)): if sup_J ‖F_J‖_2 < ∞, then F_J converges a.e. to a limit F with F ≠ 0 a.e., and
F_J → F weakly in L²; hence no limit of such products vanishes on a set of positive measure.

Levels: Level 1 = R1, R2; Level 2 = R1–R5.
