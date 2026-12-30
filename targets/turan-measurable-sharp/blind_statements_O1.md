Curated by Paata Ivanisvili

# N129, statement O1 for a blind reconstruction (setting and claims only; no proof, no hint)

## Setting
Let h > 0, d = 2π/h, and let N ≥ 1 be an integer. Let 𝒫 be the set of all functions p(t) = e^{iat} P(e^{iht}), t real, where a is real and P is a polynomial of degree at most N with complex coefficients. T_N is the Chebyshev polynomial of degree N, T_N(cos θ) = cos Nθ. |·| of a set is the Lebesgue measure.

For 0 < β ≤ L < ∞ let C_N(L, β) be the smallest number C such that sup_I |p| ≤ C · sup_E |p| for all p ∈ 𝒫, all intervals I of length L and all measurable sets E ⊂ I with |E| = β.

## Claims
**Claim 1.** If L ≤ d and β ≥ 2L − d, then C_N(L, β) = T_N( sin(π(2L − β)/(2d)) / sin(πβ/(2d)) ).

**Claim 2.** If L ≤ d and β ≤ 2L − d, then C_N(L, β) = T_N( 1 / sin(πβ/(2d)) ).

**Claim 3.** If L > d, let K = ⌈L/d⌉ and x = max{ β/(Kd), 1 − (L − β)/((K − 1)d) }. Then C_N(L, β) = T_N( 1 / sin(πx/2) ).

**Claim 4.** In all cases C_N(L, β) ≤ T_N(2L/β − 1). In particular
sup_I |p| ≤ T_N(2|I|/|E| − 1) · sup_E |p|
for all p ∈ 𝒫, all bounded intervals I and all measurable sets E ⊂ I with |E| > 0.

## Known results that may be quoted
The case L = d: S. Tikhonov, P. Yuditskii, *Sharp Remez inequality*, Constr. Approx. 52 (2020), 233–246, Theorem 1.2 (if |P| ≤ 1 on a set of arguments of measure at least 2π − s, 0 < s < 2π, then |P| ≤ T_N(1/cos(s/4)) on the unit circle). The classical inequality of Remez for algebraic polynomials.

## Task
Prove or refute each claim. Say for each claim whether the proof is complete.
