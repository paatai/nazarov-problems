Curated by Paata Ivanisvili

# Blind statements B — spectra of arbitrarily slow uniform growth (problem N161), level 1

Only definitions, hypotheses and conclusions. Prove or refute the statement from this file alone.

## Conventions

- Lebesgue measure on ℝ is |·|. For F ∈ L¹(ℝ), F̂(ξ) = ∫_ℝ F(t)e^{−itξ}dt.
- F *vanishes off* a measurable set S if F = 0 almost everywhere on ℝ∖S.
- The *spectrum* spec F of F ∈ L¹(ℝ) is the closure of {ξ ∈ ℝ : F̂(ξ) ≠ 0}.

## Statement

**Theorem 1′.** Let ω : (0,∞) → (0,∞) be a function with ω(R) → ∞ as R → ∞. There are a function F ∈ L¹(ℝ) ∩ L^∞(ℝ), F ≢ 0, a measurable set S ⊂ ℝ with |S| < ∞ and a number R_0 such that F vanishes off S and

|spec F ∩ (x−R, x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R_0.

Moreover F can be chosen real-valued, and so that spec F ∩ (−X, X) = ∅ for some X > 0.

**Remark (also to be proved).** The function ω cannot be bounded: if F ∈ L¹(ℝ), F ≢ 0, vanishes off a set of finite measure, then |spec F ∩ (−R, R)| → ∞ as R → ∞.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses.

## What is not claimed

Nothing about indicator functions F = 1_S, no smoothness of F, no explicit constants.

Report: proved (with your proof), false (with a proof of the opposite), or not reconstructed. State every extra hypothesis that you need.
