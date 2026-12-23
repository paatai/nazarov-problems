Curated by Paata Ivanisvili

# Blind statements A — target `jlm-constants-2` (problem N076)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting and normalizations
- ζ_0, ζ_1, … are independent standard complex Gaussian variables (density π^{−1}e^{−|w|²} on ℂ, so E|ζ_k|² = 1); F(z) = Σ_{k≥0} ζ_k z^k/√(k!) is the Gaussian entire function (GEF).
- n(r) is the number of zeros of F in the open disc {|z| < r} (counted with multiplicity; almost surely all zeros are simple). E n(r) = r².
- For p ≥ 0, p ≠ 1, let ψ(x) = x log x − x + 1 (ψ(0) = 1) and

  Z_p = ∫_0^∞ (ψ(p) − ψ(x))_+ dx .

 (Equivalently, Z_p = |∫_p^{q} x log x dx| where: q = e if p = 0; for p ∈ (0,1) ∪ (1,e), q ≠ p is the solution of q(log q − 1) = p(log p − 1); q = 0 if p ≥ e. So Z_0 = e²/4. This equivalence is elementary and part of the claim.)

## Claims
**Theorem 1 (1 < α < 2).** For every α ∈ (1,2) and every δ > 0

  lim_{r→∞} r^{−(3α−2)} log P{n(r) − r² > δr^α} = lim_{r→∞} r^{−(3α−2)} log P{n(r) − r² < −δr^α} = −(2/3)δ³ .

Consequently L(α,δ) := lim_{r→∞} r^{−(3α−2)} log P{|n(r) − r²| > δr^α} exists and equals −(2/3)δ³ for all α ∈ (1,2), δ > 0.

**Theorem 2 (α = 2, tail version).** For every p ∈ [0,1): lim_{r→∞} r^{−4} log P{n(r) ≤ pr²} = −Z_p. For every p > 1: lim_{r→∞} r^{−4} log P{n(r) ≥ pr²} = −Z_p. Consequently

  L(2,δ) := lim_{r→∞} r^{−4} log P{|n(r) − r²| > δr²} = −min(Z_{1−δ}, Z_{1+δ}) for 0 < δ < 1, and L(2,δ) = −Z_{1+δ} for δ ≥ 1.

## What may be used
Textbook complex analysis and probability. For comparison only (not needed): S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, Theorem 6, gives P{n(r) = ⌊pr²⌋} = exp(−Z_p r⁴ + O(r² log² r)) for fixed p ≥ 0, p ≠ 1; S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, Theorem 5.2, gives P{n(R) = R² + bR^a} = exp(−(2|b|³/3)R^{3a−2}(1+o(1))) for fixed b ≠ 0 and 4/3 < a < 2 (point probabilities, not uniform in b or p). They may be used as black boxes with exactly these hypotheses.

## Not claimed
Nothing at α = 1 (neither existence nor value of L(1,δ)); nothing for α < 1; no error terms or uniformity in δ, p or α; no statement at p = 1.

## Question on the sheet (for the match)
F. Nazarov, M. Sodin, ICM 2010, Section 1.4.3: "It would be good to improve precision of Theorem 1.3 in other cases. For instance, to show that for α ≤ 2 and for δ > 0 there exists the limit lim_{r→∞} log P{|n(r)−r²| > δr^α}/r^{φ(α)} and to find its value", with φ(α) = 3α − 2 for 1 ≤ α ≤ 2. Say for which α Theorems 1 and 2 answer it, and whether the range 1 < α ≤ 4/3, or the tail versions, are in print.
