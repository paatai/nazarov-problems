# Blind reconstruction A — statements only (target lattice-lebesgue, problem N223)

Setting: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or `blind_statements_B.md`).
Notation: e(t) = e^{2πit}, 𝕋 = ℝ/ℤ. For finitely supported c : ℤⁿ → ℂ, ‖c‖_W = ∫_{𝕋ⁿ} |Σ_k c_k e(k·x)| dx; for finite A ⊂ ℤⁿ, ‖A‖ = ‖1_A‖_W.
Λ_λ(W) = ℤⁿ ∩ λW, L_λ(W) = ‖Λ_λ(W)‖, Q_N = {0, …, N−1}ⁿ. Conjecture (C) in dimension n: every bounded W ⊂ ℝⁿ containing a closed ball of
positive radius (no other regularity assumed) has L_N(W) ≥ c(W) lnⁿ N for all integers N ≥ N₀(W).

Known tools you may use without proof: invariance of ‖A‖ under integer translations and under A ↦ UA, U ∈ GL_n(ℤ); the McGehee–Pigno–Smith
inequality (Ann. of Math. 113 (1981)): ∫₀¹ |Σ_j u_j e(a_j t)| dt ≥ C₀ Σ_{j=1}^m |u_j|/j for integers a₁ < ⋯ < a_m (and with the reverse order);
Hanson's fibre inequality (arXiv:2003.01561, Thm 1.2): for finite A ⊂ ℤ × ℤ^{n−1} with nonempty fibres A_{m₁}, …, A_{m_J} (m₁ < ⋯ < m_J),
‖A‖ ≥ C₀ Σ_j ‖A_{m_j}‖/j; the bound ‖Q_N‖_ℤ ≤ 1 + ln N; Yudin's theorem (L_λ(K) ≳ lnⁿ λ for convex K containing a ball), with a precise reference
if you use it; Bertrand's postulate; standard character theory of finite abelian groups.

## Claims to reconstruct (prove or refute each, with your own proof)

**A1 (lattice reformulation).** Fix n ≥ 1. The following are equivalent:
(a) (C) in dimension n; (a′) the same with real λ ≥ λ₀(W) in place of integers N;
(b) (Q*_n): for every C ≥ 1 there are c(C) > 0 and N₀(C) such that ‖R‖ ≥ c(C) lnⁿ N whenever N ≥ N₀(C) and Q_N ⊂ R ⊂ [−CN, CN]ⁿ (R ⊂ ℤⁿ finite).
Moreover, if (b) fails, then (a) fails for some W = [0,1)ⁿ ∪ Z with Z ⊂ ℚⁿ countable (so |W △ [0,1)ⁿ| = 0).

**A2 (dimension descent).** (Q*_n) ⇒ (Q*_{n−1}) for n ≥ 2; hence (C) in dimension n implies (C) in dimension n − 1.

**A3 (coset restriction).** If Γ ≤ ℤⁿ has finite index, a ∈ ℤⁿ and c is finitely supported, then ‖c·1_{a+Γ}‖_W ≤ ‖c‖_W; and for q ≥ 1,
‖A ∩ (a + qℤⁿ)‖ = ‖{k ∈ ℤⁿ : a + qk ∈ A}‖.

**A4 (protrusions on few hyperplanes).** Let W₀ ⊂ W ⊂ ℝⁿ, W bounded, and suppose ‖ℤⁿ ∩ (tW₀ + b)‖ ≥ Φ(t) for all t ≥ t₀ and b ∈ ℝⁿ. If for an integer
N the set Λ_N(W) \ NW₀ is contained in the union of p affine hyperplanes, then L_N(W) ≥ Φ(N/q) for every prime q > p with N/q ≥ t₀.
Consequently, if p_N (the least number of affine hyperplanes covering Λ_N(W) \ NW₀) satisfies p_N ≤ N^{1−ε} for large N and W₀ is convex and contains
a ball, then L_N(W) ≥ c ε ⁿ lnⁿ N for large N (c depending on n and the inradius of W₀). Example: a disc together with arbitrary subsets of finitely
many lines satisfies (C).
