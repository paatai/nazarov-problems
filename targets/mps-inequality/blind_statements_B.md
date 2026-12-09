# Blind reconstruction B — statements only (target mps-inequality, problem N138, second pass)

Allowed reading: the final paper `paper/mps-inequality/main.tex` (definitions: I = [−½, ½], e(x) = e^{2πix}, f_{Λ,a} = Σ_j a_j e(λ_j t) for
λ_1 < … < λ_N, W(a) = Σ_j |a_j|/j, ρ(Λ, a) = W(a)^{−1}∫_I |f_{Λ,a}|, C(1) = inf ρ over 1-separated Λ; the known cases; the questions of the last
section, in particular Question 7.1), `NOTE.md` §§1–3, and published literature (McGehee–Pigno–Smith, Konyagin, Nazarov, Ingham's inequality,
the survey arXiv:2311.17714). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Theorem A, two-block sets).** There is an absolute c > 0 (constructor: c = 1/313.5) such that for every finite 1-separated Λ = Λ₁ ∪ Λ₂
with Λ₁ < Λ₂ (every element of Λ₁ below every element of Λ₂), Λ₁ ⊂ α + ℤ and Λ₂ ⊂ β + ℤ for some reals α, β, and every a: ∫_I |f_{Λ,a}| ≥ c·W(a).
The bound is uniform in α, β, the sizes of the blocks and their sparsity (Λ_i need not be intervals of its coset).

**R2 (Theorem D, a protected run).** There is an absolute C (constructor: 260.1) such that for every finite 1-separated Λ and every lattice run
Γ ⊂ Λ (consecutive elements of Λ lying in one coset α + ℤ), with R(λ) the rank of λ in Λ: Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C ∫_I |f_{Λ,a}|, whatever the
other frequencies of Λ are.

**R3 (Corollary E).** If Λ is the union of k maximal lattice runs, then ρ(Λ, a) ≥ 1/(Ck); hence any family with ρ → 0 has k → ∞, and a
configuration with ρ(Λ, a) = ρ has at least 1/(Cρ) − 1 non-integer gaps.

Levels: Level 1 = R1 with some absolute constant; Level 2 = R1–R3 with absolute constants (not necessarily the constructor's).
