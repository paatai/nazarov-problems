Curated by Paata Ivanisvili

# Statements A3: a reduction for measurable sets and frequencies of bounded normalised spread

Statements only. Prove or refute each of them from this file alone.

## Setting and notation

n ≥ 2, N = n − 1, K > 0. For a list Λ of n real numbers H_Λ is the span of the functions e^{iλt}, λ ∈ Λ (with t^je^{iλt}, 0 ≤ j < k, if λ occurs k times). 𝓛_K is the set of all Λ with max Λ − min Λ ≤ KN. For measurable E ⊂ [0, 1], |E| > 0,

 κ(Λ, E) = min{∫_E|p|²dt : p ∈ H_Λ, p(0) = 1}, κ_*(δ) = inf{κ(Λ, E) : Λ ∈ 𝓛_K, E ⊂ [0, 1], |E| = δ} (0 < δ < 1).

A pair (Λ, E), Λ ∈ 𝓛_K, 0 < |E| < 1, is extremal if κ(Λ, E) = κ_*(|E|). Then p is its minimiser and m = ess sup_E|p|².

## Claims

**Theorem R.**
(a) For every δ ∈ (0, 1) there is an extremal pair with |E| = δ. For every extremal pair E = {t ∈ [0, 1] : |p(t)|² ≤ m} up to a null set.
(b) κ_* is increasing and locally Lipschitz on (0, 1), and κ_*′(δ) = m at every point δ of differentiability, for every extremal pair with |E| = δ.
(c) Suppose that for the given n and K every extremal pair satisfies |E|·m ≥ (2n − 1)∫_E|p|². Then for all bounded intervals I, all measurable E ⊂ I, |E| > 0, and all p(t) = Σ_{j=1}^nc_je^{iλ_jt} with real λ_j in an interval of length K(n − 1)/|I|: sup_I|p| ≤ C√n(4|I|/|E|)^{n−1} sup_E|p|, C an absolute constant.
(d) If (Λ, E) is extremal, m < 1 and max Λ − min Λ < KN, then |E|·m/∫_E|p|² = 1 + 2|Re p′(0)| and Re p′(0) ≤ 0.

## Black boxes that may be used

1. Nazarov 1993, Theorem 1.5: sup_I|p| ≤ (316|I|/|E|)^{n−1} sup_E|p| for n real frequencies and measurable E ⊂ I.
2. Theorem B of `blind_statements_A.md`: for fixed n the best constant in sup_I|p| ≤ G sup_E|p|, |E| = δ|I|, is (1 + o(1))2^{2n−3}δ^{−(n−1)} as δ → 0.

## Not claimed

The inequality |E|·m ≥ (2n − 1)∫_E|p|² for extremal pairs is not proved. So nothing is claimed about the constant for ratios |E|/|I| that are not small.
