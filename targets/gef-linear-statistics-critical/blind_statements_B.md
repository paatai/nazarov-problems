Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): the pressure at the critical point −2/π and the linear part of the rate function

This sheet continues `blind_statements_A.md`. Theorems 1, 2, 3 of that sheet may be taken as proved (say so if you use them).

## Definitions (repeated)
- ζ_0, ζ_1, … are independent standard complex Gaussian random variables (density π^{−1}e^{−|w|²} on ℂ), F(z) = Σ_{k≥0} ζ_k z^k/√k!, 𝒵 is the zero set of F, dA is Lebesgue measure on ℂ, γ is Euler's constant.
- Ū(z) = log|F(z)| − |z|²/2 + γ/2 (so E Ū(z) = 0), Q_L = [0,L]², Z_L(s) = E exp(s ∫_{Q_L} Ū dA) ∈ (0,∞].
- p(s) = lim_{L→∞} L^{−2} log Z_L(s) for s > −2/π. By Theorem 1 the limit exists, p is finite and convex on (−2/π,∞), p ≥ 0, p(0) = 0, and p(s) = sup_{L>0} L^{−2} log Z_L(s) for −2/π < s < 0.
- h : ℂ → ℝ is of class C² with compact support, h ≢ 0; A_+ = max(−Δh) > 0; n̄(r,h) = Σ_{a∈𝒵} h(a/r) − (r²/π)∫h dA.
- P_+(θ) = ∫_ℂ p(θΔh/2π) dA for 0 ≤ θ < 4/A_+, P_+(4/A_+) = lim_{θ↑4/A_+} P_+(θ); κ_c ∈ (0,∞] is the limit of the left derivative of P_+ at θ as θ ↑ 4/A_+.
- J_+(κ) = sup_{0≤θ<4/A_+} (θκ − P_+(θ)); by Theorem 2, r^{−2} log P{r n̄(r,h) > κr} → −J_+(κ) for κ > 0.
- N(τ) = |{x ∈ ℂ : −Δh(x) ≥ A_+ − τ}| for τ > 0 (area).

## Claims
**Theorem 4 (the critical point −2/π).**
(a) There is an absolute constant C with p(s) ≤ C for −2/π < s < 0. Consequently p(−2/π) := lim_{s↓−2/π} p(s) is finite, and it equals sup_{L>0} L^{−2} log Z_L(−2/π).
(b) For −2/π < s < 0 the one-sided derivatives of p satisfy
  p'_−(s) ≤ p'_+(s) ≤ ½ log(1 + πs/2) + γ/2.
In particular p'_±(s) → −∞ as s ↓ −2/π.

**Corollary 5 (when the rate function has a linear part).** For every h as above P_+(4/A_+) < ∞. Moreover:
(a) If there are C_0, τ_0 > 0 with N(τ) ≤ C_0 τ for 0 < τ ≤ τ_0, then κ_c < ∞, and hence J_+(κ) = 4κ/A_+ − P_+(4/A_+) for all κ ≥ κ_c. The hypothesis holds if h ∈ C⁴ and all maximum points of −Δh are non-degenerate (the Hessian of −Δh is negative definite there).
(b) κ_c ≥ (1/2π) ∫_{Δh<0} |Δh| ( ½ log( A_+/(A_+ − |Δh|) ) − γ/2 ) dA. So κ_c = ∞ if ∫_{Δh<−A_+/2} log(1/(A_+ + Δh)) dA = ∞, in particular if −Δh = A_+ on a set of positive measure. If κ_c = ∞, then for every κ > 0 the supremum in the definition of J_+(κ) is attained at some θ < 4/A_+, and J_+ is not affine on any half-line [κ_0,∞).

## What may be used
Theorems 1–3 of `blind_statements_A.md`; standard Gaussian, complex and convex analysis; the definition and elementary properties of relative entropy.

## What is not claimed
- No value of p(−2/π) or κ_c; no differentiability of p.
- Nothing about κ_c when neither the hypothesis in (a) nor the one in (b) holds.
