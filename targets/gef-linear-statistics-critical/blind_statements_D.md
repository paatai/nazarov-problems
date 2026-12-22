Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): exactly when the rate function has a linear part; smoothness of the pressure for negative slopes

This sheet continues `blind_statements_A.md`, `blind_statements_B.md` and `blind_statements_C.md`. Their results (Theorems 1–4, 6, 7, Corollaries 5, 8) may be taken as proved (say so if you use them).

## Definitions (repeated)
- ζ_0, ζ_1, … independent standard complex Gaussian random variables (density π^{−1}e^{−|w|²}), F(z) = Σ ζ_k z^k/√k!, Ū(z) = log|F(z)| − |z|²/2 + γ/2, γ Euler's constant, dA Lebesgue measure on ℂ.
- p(s) = lim_{L→∞} L^{−2} log E exp(s ∫_{[0,L]²} Ū dA) for s > −2/π; p is finite and convex, p(0) = 0, p ≥ 0, p(−2/π) = lim_{s↓−2/π} p(s) < ∞; p'_−(s) ≤ p'_+(s) are its one-sided derivatives. By Theorem 7, p'_±(s) ≤ ½ log(1+πs/2) for −2/π < s < 0.
- Condition (A) for a bounded Borel function h with compact support, not almost everywhere 0: the distribution Δh is a function g ∈ L¹(ℂ), A_+ := ess sup(−g) < ∞, ∫ g_+ log(2+g_+) dA < ∞. (It holds for every h ∈ C²_0, h ≢ 0; then A_+ = max(−Δh).)
- P_+(θ) = ∫ p(θΔh/2π) dA for 0 ≤ θ ≤ 4/A_+, J_+(κ) = sup_{0≤θ<4/A_+} (θκ − P_+(θ)), κ_c ∈ (0,∞] the limit of the left derivative of P_+ at θ as θ ↑ 4/A_+. (J_+ is the rate function of r n̄(r,h)/r at speed r².)

## Claims
**Theorem 10.** There is an absolute constant C such that p'_±(s) ≥ −C (1 + log(1/(1+πs/2))) for −2/π < s < 0.

**Corollary 11 (sharp criterion).** Let h satisfy (A). Then κ_c < ∞ if and only if
  ∫_{Δh < −A_+/2} log( A_+/(A_+ + Δh) ) dA < ∞.
If this holds, then J_+(κ) = 4κ/A_+ − P_+(4/A_+) for κ ≥ κ_c and J_+'(κ) < 4/A_+ for κ < κ_c. If it does not hold, then J_+'(κ) < 4/A_+ for every κ > 0. In particular κ_c < ∞ if there are α > 0 and C with |{−Δh ≥ A_+ − x}| ≤ C x^α for all small x > 0; for example, if h ∈ C²_0 and −Δh is real-analytic in a neighbourhood of the set where it attains its maximum and this set has area 0.

**Theorem 12.** p is continuously differentiable on (−2/π,0), and its derivative is locally Lipschitz there.

**Corollary 13.** Let h satisfy (A) and let |{Δh = c}| = 0 for every c > 0. Then J_+ is strictly convex on (0,κ_c). (So J_+ is C¹ on (0,∞), strictly convex on (0,κ_c) and, if κ_c < ∞, affine on [κ_c,∞).)

## What may be used
The results of the sheets A, B, C; standard probability, complex and convex analysis; Hörmander's L² existence theorem for the ∂̄-equation on ℂ^n with a strictly plurisubharmonic weight.

## What is not claimed
- No value of the constant C; no asymptotics of p'(s) as s ↓ −2/π.
- No differentiability of p on (0,∞).
