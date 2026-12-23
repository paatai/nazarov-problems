Curated by Paata Ivanisvili

# Blind statements A — spectrum of uniform density zero (problem N161), level 1

Only definitions, hypotheses and conclusions. Prove or refute the statement from this file alone.

## Conventions

- Lebesgue measure on ℝ is |·|. For F ∈ L¹(ℝ), F̂(ξ) = ∫_ℝ F(t)e^{−itξ}dt. (With the factor 2π in the exponent the spectrum is dilated; the statement does not change.)
- F *vanishes off* a measurable set S if F = 0 almost everywhere on ℝ∖S.
- For F ∈ L¹(ℝ), F̂ is continuous. The *spectrum* spec F is the closure of {ξ ∈ ℝ : F̂(ξ) ≠ 0}.
- For a closed set Q ⊂ ℝ, its *uniform density* is D*(Q) = lim_{R→∞} sup_{x∈ℝ} |Q ∩ (x−R, x+R)|/(2R). (The limit exists by subadditivity.)

## Statement

**Theorem 1.** There are a function F ∈ L¹(ℝ) ∩ L^∞(ℝ), F ≢ 0, and a measurable set S ⊂ ℝ with |S| < ∞ such that F vanishes off S and D*(spec F) = 0. Moreover F can be chosen real-valued, and so that spec F ∩ (−X, X) = ∅ for some X > 0.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses.

## What is not claimed

- Nothing about indicator functions F = 1_S. In particular it is not claimed that a set S with 0 < |S| < ∞ and D*(spec 1_S) = 0 (or < 1) exists.
- No rate for the convergence to 0 in the definition of D*, no explicit constants, no explicit example.

Report: proved (with your proof), false (with a proof of the opposite), or not reconstructed. State every extra hypothesis that you need.
