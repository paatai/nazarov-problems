Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): smooth linear statistics of zeros of the Gaussian entire function at the critical scale t ≍ r

## Definitions
- ζ_0, ζ_1, … are independent standard complex Gaussian random variables (density π^{−1}e^{−|w|²} on ℂ), F(z) = Σ_{k≥0} ζ_k z^k/√k! is the Gaussian entire function, 𝒵 its zero set (zeros counted with multiplicity). dA is Lebesgue measure on ℂ.
- Ū(z) = log|F(z)| − |z|²/2 + γ/2, γ Euler's constant; then E Ū(z) = 0 for every z.
- Q_L = [0,L]² ⊂ ℝ² = ℂ, and Z_L(s) = E exp(s ∫_{Q_L} Ū dA) ∈ (0,∞], s ∈ ℝ.
- h : ℂ → ℝ is of class C² with compact support, h ≢ 0. A_+ = max(−Δh) > 0, A_− = max Δh > 0.
- n(r,h) = Σ_{a∈𝒵} h(a/r) and n̄(r,h) = n(r,h) − E n(r,h) = n(r,h) − (r²/π)∫h dA.

## Claims
**Theorem 1 (the pressure).**
(a) For every s > −2/π the limit p(s) = lim_{L→∞} L^{−2} log Z_L(s) exists and is finite. For s < −2/π the limit is +∞.
(b) p is convex on (−2/π,∞), p(0) = 0 and p ≥ 0.
(c) For every s < 0, s ≠ −2/π, p(s) = sup_{L>0} L^{−2} log Z_L(s). (Here p(s) = +∞ for s < −2/π.)

**Theorem 2 (the critical scale).** Let
  P_+(θ) = ∫_ℂ p(θΔh(x)/2π) dA(x),  0 ≤ θ < 4/A_+.
For every κ > 0
  lim_{r→∞} r^{−2} log P{ r n̄(r,h) > κr } = −J_+(κ),  J_+(κ) = sup_{0≤θ<4/A_+} (θκ − P_+(θ)).
The function J_+ is finite, convex, continuous and strictly increasing on (0,∞), J_+(κ) → 0 as κ → 0, J_+(κ) ≤ 4κ/A_+ for all κ, and J_+(κ)/κ → 4/A_+ as κ → ∞. The same holds with ≥ in place of >.
For the other sign, lim_{r→∞} r^{−2} log P{ r n̄(r,h) < −κr } = −J_−(κ), where J_− is the function J_+ of −h; it involves A_− in place of A_+.

**Theorem 3 (spread deviation and linear part).** Put P_+(4/A_+) = lim_{θ↑4/A_+} P_+(θ) ∈ [0,∞], let κ_c ∈ (0,∞] be the limit of the left derivative of P_+ at θ as θ ↑ 4/A_+, and let p*(m) = sup_{s>−2/π}(sm − p(s)), m ∈ ℝ. Let D be an open disc containing supp h.
(a) If κ_c < ∞, then P_+(4/A_+) < ∞ and J_+(κ) = 4κ/A_+ − P_+(4/A_+) for all κ ≥ κ_c. For κ < κ_c the supremum in Theorem 2 is attained at some θ < 4/A_+.
(b) For every κ > 0
  J_+(κ) = min { ∫_D p*(m(x)) dA(x) + (4/A_+)μ : m ∈ L¹(D), μ ≥ 0, (1/2π)∫_D m Δh dA + μ = κ },
and the minimum is attained; it is attained with μ = 0 if κ ≤ κ_c (κ < ∞), and with μ = κ − κ_c if κ > κ_c.

## What may be used
Standard large deviation theory (Cramér's theorem, the Gärtner–Ellis theorem), standard Gaussian and complex analysis, and the following theorem of Seip and Wallstén (K. Seip, J. Reine Angew. Math. 429 (1992) 91–106; K. Seip, R. Wallstén, ibid. 107–113) in the special case of square lattices: if L² > π, then L·ℤ² is a set of interpolation for the Fock space; equivalently, there is c_L > 0 such that for every finite subset {z_1,…,z_N} of a translate of L·ℤ² all eigenvalues of the Hermitian matrix (exp(z_j z̄_k − |z_j|²/2 − |z_k|²/2))_{j,k} are at least c_L.

## What is not claimed
- No closed formula for p or J_±; no differentiability of p; no statement on whether p(−2/π) or κ_c is finite for a given h.
- No rate of convergence.
- Nothing for t ≪ r or t ≫ r (that is, for κ depending on r).
