Curated by Paata Ivanisvili

# SKETCH: Problem 8 of Busemann and Petty for n = 7

22 December 2026, 15:20–15:45 PT. **No theorem for n = 7 is claimed.** Notation of `constructor_A3.md`. [proved] = complete short proof given here (not audited); [numerical] = floating point only. All values are lower bounds of E F (in units of log V) for the worst distribution of ρ in the cell; positive = closed. N-cells are counted 1–6 from below.

## 1. Where the method of n = 6 stops [numerical]

With the program of part 3 for n = 7: λ = 1.2, N-cell 2: −0.039; λ = 1.5, N-cell 3: −0.057. ("Plain", without Lemma 12: −0.044 at λ = 1.2.) Parts for λ = 1.2 (sum −0.039):

| energy | degree 2 of ω | C″ν₄²E y² | C″·(degree 2 of y) | δ | volume | broad effect |
|---|---|---|---|---|---|---|
| +0.106 | −0.033 | −0.045 | −0.028 | −0.007 | −0.038 | +0.006 |

C″ = 8.6 at λ = 1.2 (it would be (n+1)/2 = 4 for small t). The critical values are not very large sections, but a ≈ 1.2 with h/s₀ ≈ 1/a.

## 2. Tool A: the signs of the multipliers [proved]

**Lemma 13.** *Let y be an even function in L²(S^{n−1}) with mean 0, t = R y. With ν₂ = 1/(n−1), ν₄ = 3/((n−1)(n+1)), ν₆ = 15/((n−1)(n+1)(n+3)):*
 E t² ≤ (ν₄−ν₆)·E[t·y] + ν₄ν₆·E y² + (ν₂²+(ν₄−ν₆)ν₂−ν₄ν₆)·‖y₂‖².
*Proof.* R multiplies the degree k by (−1)^{k/2}ν_k, and ν_k decreases. So the claim is m²−(ν₄−ν₆)m ≤ ν₄ν₆ for m = (−1)^{k/2}ν_k, k ≥ 4, and equality for k = 2 with the last coefficient. For k = 4, 8, 12, …: 0 < m ≤ ν₄, the left side is convex in m, 0 at m = 0 and ν₄ν₆ at m = ν₄. For k = 6, 10, …: with μ = −m ∈ (0,ν₆] it is μ²+(ν₄−ν₆)μ ≤ ν₄ν₆. ∎

*How to use the term E[t·y].* Proposition 3 holds, with the same proof, if M is any bounded function on the sphere. So (H) may be replaced by
 (H′) a^{n+1}(1−x+P(x))+(1−x^{−n})/n ≤ δ+βt+C″(t²−(ν₄−ν₆)·t·y(ρ)) − γ(ρ), all functions at the same u, where x ≥ max(Ĥ(a),ρ/s₀).
The mean of the right side is at most δ+C″(ν₄ν₆E y²+c₂‖y₂‖²)−E γ(ρ). So **ν₄² is replaced by ν₄ν₆, a gain by the factor 5/(n+3)** (1/2 for n = 7), and pointwise it costs almost nothing: where t > 0 and ρ is large, x is large and the left side is very negative.
[numerical] n = 7, plain: λ = 1.2: −0.044 → −0.031; λ = 1.5: −0.051; λ = 1.05: −0.020. For n = 6 it closes λ = 1.1 without Lemma 12 (−0.003 → +0.002), but not λ ≤ 1.05.

After this the parts of degree 2 are the main loss (λ = 1.2: −0.050 and −0.048).

## 3. Tool B: a sharper bound for the parts of degree 2 [reduction proved, gain only estimated]

A function with few values cannot be close to a harmonic of degree 2. For f ∈ H₂, f(w) = Σλ_iw_i² with Σλ_i = 0, every moment E f^m is a polynomial with positive coefficients in the power sums p_j = Σλ_i^j, j ≥ 2; for given p₂ all |p_j| are largest for λ = (n−1,−1,…,−1). So
 E f⁴ ≤ κ₄(E f²)², κ₄ = (3+12m₄)n(n+2)/((n+4)(n+6)), m₄ = ((n−1)³+1)/(n²(n−1)); κ₄ = 4.56 for n = 6, 5.22 for n = 7.
*If ‖g₂‖ ≤ S and 0 ≤ θ < 1, then ‖g₂‖² ≤ E sup{2gτ−(1−θ)τ²−θτ⁴/(κ₄S²) : |τ| ≤ d₂^{1/2}S}.* (Same proof as Lemma 11, which is θ = 0: ‖f‖² ≥ E f⁴/(κ₄S²).)
This helps only if S is close to the true value of ‖g₂‖. With S = the supremum over the cell it was *worse* than θ = 0 (n = 6). So one needs cells for s = ‖ω₂‖. One parameter is enough: y₂ = b·ω₂+(y−bω−cQ−k)₂ for all b, c, k, and for a distribution with three values the last function can be made 0.
*Possible gain:* for a function with two values, the higher one on two opposite caps of total measure p, the share of the variance in degree 2 is (n = 7) 0.32, 0.50, 0.59, 0.64, 0.71, 0.69 for p = 0.03, 0.065, 0.093, 0.12, 0.2, 0.3 (computed; that two caps are extremal is not proved). The worst distributions have p = 0.12 (λ = 1.2) and p = 0.093 (λ = 1.5). **So a factor of about 0.6–0.65 is the best one can hope for, and the inequality with the fourth moment will give less, perhaps 0.7–0.8.**
[numerical, hypothetical] If the two losses of degree 2 are multiplied by a factor, with tool A, plain:

| n, λ | factor 1 | 0.7 | 0.5 |
|---|---|---|---|
| 7, 1.05 | −0.020 | −0.014 | −0.016 (parameters not adapted) |
| 7, 1.2 | −0.031 | −0.009 | −0.004 |
| 7, 1.5 | −0.051 | −0.018 | **+0.014** |
| 8, 1.05 | −0.044 | – | −0.033 |
| 8, 1.2 | −0.094 | – | −0.043 |

Lemma 12 is not contained in these numbers. In n = 6 it gave +0.006 at λ = 1.05 (Lévy) and +0.009 with two opposite caps (isoperimetric theorem in ℝP^{n−1}: C. Viana, J. Differential Geom., arXiv:1907.09445).

## 4. Tool C: γ may be negative for small ρ [numerical]

As h ≥ ρ, small values of h occur only where ρ is small. So M need not dominate for x < x₁, if one pays −γ(ρ) > 0 where ρ < x₁s₀. This reduces C″ from 8.6 to 6.0 (x₁ = 0.92) or 4.0 (x₁ = 0.95). Alone it does not help: at fixed λ, N the bulk of ρ can lie anywhere between 0.88s₀ and 0.955s₀, and the worst distribution moves below x₁. In cells for κ = σ{ρ < 0.93s₀}: −0.044 → −0.029 for κ ≤ 0.05, and no gain for κ ≥ 0.05.

## 5. What to do for n = 7, and the risk

1. A, then B with cells for ‖ω₂‖, then Lemma 12 (Lévy, or two caps), then C for the cells with small κ; tail cells if necessary.
2. **I do not expect that this is enough.** With a realistic factor in tool B the values are about −0.01 to −0.02 for all three λ, before Lemma 12. Lemma 12 gives less than +0.01, and it is weakest for large λ. So at λ ≈ 1.5 something is missing; at λ ≈ 1.2 it is borderline.
3. The most promising further gain is the coupling of the degrees: a function y in degree 6 costs little in E t² but has the energy 66 instead of 36. Lemma 13 does not use this; a semidefinite programme does (Section 6).
4. Near λ = 1 the argument of [A2], Section 6, must be repeated for n = 7 (not tried); the explicit local theorem (`volume-product-global/constructor_A5.md`) is far too small a neighbourhood to replace it.
5. For n = 10, λ = 1.2, C″ = 37 and the value is −0.38 even with tool A. So this route does not go beyond n = 7 or 8.

## 6. For the other groups

- *Semidefinite programme:* tool A is one choice of a term 2⟨b−1,σᵀg⟩ in Lemma 4.1 of `busemann-petty-5-linear/constructor_A2.md`; there the matrices M_l see the sign of ν_l automatically. The energy also grows with the degree (4(n+2) for k = 4, 6(n+4) for k = 6), so the programme can shift more weight to the cross term than Lemma 13 does. For Problem 8 the pointwise side should contain (H′): the two relations E[h a^{n+1}] = const and E h^{−n} ≤ const, with h ≥ max(ρ, q·χ_*(as)).
- *Large n:* in the position with (ρ^{n−1})₂ = 0, Lemma 13 reads E t² ≤ (ν₄−ν₆)E[t y]+ν₄ν₆E y², ν₄ν₆ = 45/((n−1)²(n+1)²(n+3)). So the a-part of the final inequality is of order n^{−5}‖y‖² instead of n^{−4}‖y‖², if E[t·y] is absorbed as in (H′). This may lower an explicit n₀.
