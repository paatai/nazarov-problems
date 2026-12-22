Curated by Paata Ivanisvili

# Blind statements A — semi-one-sided uniqueness, sparse initial segments of Taylor series (problem N134), level 1

Only definitions, hypotheses and conclusions. Prove or refute each statement from this file alone.

## Conventions

- 𝕋 = ℝ/ℤ with normalized Lebesgue measure; |F| is the measure of F ⊂ 𝕋; e(x) = e^{2πix}. 𝕋 is identified with the unit circle by x ↦ e(x).
- H² is the Hardy space of the unit disc: h(z) = Σ_{k≥0} ĥ(k)z^k, ‖h‖² = Σ|ĥ(k)|² = ∫_𝕋|h|² < ∞ (boundary values).
- *Setting (S).* n ≥ 1 and N ≥ 0 are integers, K = {k_1 < k_2 < … < k_n} is a set of n integers with 1 ≤ k_1 and k_n ≤ N, F ⊂ 𝕋 is measurable, β = 1 − |F|, 0 < ρ ≤ 1, and h ∈ H² satisfies
  ‖h‖ ≤ 1, ∫_F |h|² ≤ ρ², and ĥ(k) = 0 for all 0 ≤ k < N with N − k ∉ K.
  (So below N only the coefficients at the positions N − k_1, …, N − k_n may be different from 0. Nothing is assumed about the coefficients at positions ≥ N.)
- *Condition (G) for a finite set {k_1 < … < k_r} of positive integers:* for every j with 1 ≤ j < r, the number gcd(k_{j+1},…,k_r) does not divide k_j. (For r = 0 and r = 1 the condition is empty and holds.)

## Statements

**Theorem 1.** In the setting (S) assume that β < 1/2 and that K satisfies (G). Then

|ĥ(N)| ≤ √2 (3nρ^{1−2β})^{1−β}.

**Corollary 1.** The hypothesis (G) holds in each of the following cases, so the bound of Theorem 1 holds for them if β < 1/2:
(a) k_1 | k_2 | … | k_n (for instance k_j = 2^j, that is, the positions N − 2, N − 4, …, N − 2^n);
(b) for some prime p the exponents of p in k_1, k_2, …, k_n are strictly increasing.
In particular, for these K and |F| ≥ 3/4: |ĥ(N)| ≤ 5nρ^{3/8}.

**Theorem 2.** In the setting (S) let m ≥ 1 be an integer such that mβ < 1 and no element of K is divisible by m. Then |ĥ(N)| ≤ √2 ρ^{1−mβ}.

**Theorem 3 (combination).** In the setting (S) let m ≥ 1 be an integer with mβ < 1/2 such that K_m = {k ∈ K : m | k} is non-empty and satisfies (G). Let r = #K_m. Then

|ĥ(N)| ≤ √2 (3rρ^{1−2mβ})^{1−mβ}.

**Theorem 4 (sets F of measure close to 1 suffice for the uniqueness problem).** For δ ∈ (0,1/2], C ≥ 1, ϑ > 0 let L(δ;C,ϑ) be the following statement:

> for all integers n ≥ 1, N ≥ 0, all h ∈ H² with ‖h‖ ≤ 1 such that at most n of the coefficients ĥ(k), 0 ≤ k < N, are different from 0, all measurable F ⊂ 𝕋 with |F| ≥ 1 − δ and all 0 < ρ ≤ 1 with ∫_F|h|² ≤ ρ², one has |ĥ(N)| ≤ Cⁿρ^ϑ.

For f ∈ L²(ℝ) let f̂(ξ) = ∫ f(x)e^{−2πiξx}dx, ℝ_− = (−∞,0), and for a, b > 0

α_f(a) = inf{∫_{ℝ∖E}|f|² : |E| ≤ a}, β_f(b) = inf{∫_{ℝ_−∖Σ}|f̂|² : Σ ⊂ ℝ_−, |Σ| ≤ b}.

*Claim:* if L(δ;C,ϑ) holds for some δ ∈ (0,1/2], C ≥ 1, ϑ > 0, then for every constant C_Q > 16 log C/(δϑ) the following is true: every f ∈ L²(ℝ) for which there are a_k → ∞ and b_k → ∞ with e^{C_Q a_k b_k}(α_f(a_k) + β_f(b_k)) → 0 vanishes identically.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses. In particular Jensen's inequality for H² (log|h(0)| ≤ ∫_𝕋 log|h| for h ∈ H², h ≢ 0) and F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (English translation: St. Petersburg Math. J. 5 (1994), 663–717), Lemma 2.1.

## What is not claimed

- Nothing is claimed for arbitrary sets K. In particular L(δ;C,ϑ) is *not* claimed for any δ, C, ϑ, and the uniqueness problem itself (does some absolute C_Q work?) is *not* answered.
- Theorems 1–3 are not claimed for β ≥ 1/2 (Theorems 1, 3 with β replaced by mβ) or mβ ≥ 1 (Theorem 2).
- No statement about the best constants or exponents.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that you need.
