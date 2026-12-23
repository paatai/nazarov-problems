Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): all bounded h, the Gaussian part of the pressure, one formula for all t

This sheet continues `blind_statements_A.md` and `blind_statements_B.md`. Theorems 1–3, Theorem 4(a) and Corollary 5 of those sheets may be taken as proved (say so if you use them).

## Definitions (repeated)
- ζ_0, ζ_1, … independent standard complex Gaussian random variables (density π^{−1}e^{−|w|²}), F(z) = Σ ζ_k z^k/√k!, 𝒵 its zero set, dA Lebesgue measure on ℂ, γ Euler's constant, Ū(z) = log|F(z)| − |z|²/2 + γ/2.
- p(s) = lim_{L→∞} L^{−2} log E exp(s ∫_{[0,L]²} Ū dA) for s > −2/π; p(−2/π) = lim_{s↓−2/π} p(s) < ∞; p(s) = +∞ for s < −2/π.
- For a bounded Borel function h : ℂ → ℝ with compact support, n(r,h) = Σ_{a∈𝒵} h(a/r) and n̄(r,h) = n(r,h) − (r²/π)∫h dA.
- Condition (A) for h: the distribution Δh is a function g ∈ L¹(ℂ); A_+ := ess sup(−g) < ∞; ∫ g_+ log(2+g_+) dA < ∞.
- If (A) holds: P_+(θ) = ∫ p(θΔh/2π) dA for 0 ≤ θ ≤ 4/A_+, J_+(κ) = sup_{0≤θ<4/A_+} (θκ − P_+(θ)), and κ_c ∈ (0,∞] is the limit of the left derivative of P_+ at θ as θ ↑ 4/A_+.

## Claims
**Theorem 6 (all bounded h).** Let h : ℂ → ℝ be a bounded Borel function with compact support, not almost everywhere 0.
(a) If (A) holds, then for every κ > 0, lim_{r→∞} r^{−2} log P{r n̄(r,h) > κr} = lim_{r→∞} r^{−2} log P{r n̄(r,h) ≥ κr} = −J_+(κ). J_+ is finite, convex, continuous and strictly increasing on (0,∞), J_+(κ) → 0 as κ → 0, J_+(κ) ≤ 4κ/A_+, and J_+(κ)/κ → 4/A_+ as κ → ∞.
(b) If (A) does not hold, then lim_{r→∞} r^{−2} log P{r n̄(r,h) > κr} = 0 for every κ > 0.

**Theorem 7 (Gaussian part of the pressure).** Let φ(τ) = τ log τ − τ + 1 for τ > 0, φ(0) = 1, and p_G(s) = π^{−1} φ(1 + πs/2) for s ≥ −2/π. Then s ↦ p(s) − p_G(s) is convex on (−2/π,∞), and it vanishes at 0 together with its derivative. Consequently p is strictly convex, p ≥ p_G, and the one-sided derivatives satisfy p'_±(s) ≤ ½ log(1+πs/2) for −2/π < s < 0 and p'_±(s) ≥ ½ log(1+πs/2) for s > 0.

**Corollary 8.** Let h satisfy (A), h not almost everywhere 0.
(a) J_+ is continuously differentiable on (0,∞); J_+'(κ) < 4/A_+ for κ < κ_c, and J_+'(κ) = 4/A_+ for κ ≥ κ_c if κ_c < ∞.
(b) J_+(κ) ≤ sup_{0≤θ≤4/A_+} ( θκ − π^{−1} ∫ (1+θΔh/4) log(1+θΔh/4) dA ) for κ > 0.
(c) κ_c ≥ (1/4π) ∫ Δh · log(1 + Δh/A_+) dA.

**Corollary 9 (one formula for all t).** Let h ∈ C²_0 be real, h ≢ 0, σ² = ζ(3)/16π, M_+ = max h. For c > 0 (c < ‖h‖_{L¹}/π if M_+ = 0) let J_h(c) = −lim_{r→∞} r^{−4} log P{r n̄(r,h) > cr³}. Put 𝓡(r,t) = r² J_+(t/r) for 0 < t ≤ r² and 𝓡(r,t) = r⁴ J_h(t/r³) for t > r². If M_+ > 0, then for every ϵ > 0 there are r_0, t_0 such that
  | log P{r n̄(r,h) > t} + 𝓡(r,t) | ≤ ϵ 𝓡(r,t) for all r ≥ r_0 and t ≥ t_0.
If M_+ = 0, the same holds for t_0 ≤ t ≤ (1−ϵ) r³ ‖h‖_{L¹}/π.

## What may be used
Theorems 1–3, Theorem 4(a) and Corollary 5; standard probability, complex and convex analysis. For Corollary 9 also the following results of the project (verified):
- if r → ∞, t → ∞, t/r → 0: log P{r n̄(r,h) > t} = −(1+o(1)) t²/(2σ²‖Δh‖²_{L²}); and J_+(κ) ~ κ²/(2σ²‖Δh‖²_{L²}) as κ → 0;
- if r → ∞, t/r → ∞, t/r³ → 0: log P{r n̄(r,h) > t} = −(1+o(1)) 4rt/A_+;
- the limits J_h(c) exist, J_h is positive and continuous, and J_h(c) ~ 4c/A_+ as c → 0;
- if M_+ > 0 and t/r³ → ∞: log P{r n̄(r,h) > t} = −(1+o(1)) (t²/(2M_+²r²)) log(t/r³), and J_h(c) ~ (c²/(2M_+²)) log c as c → ∞.

## What is not claimed
- Nothing about the correct speed when (A) fails.
- No differentiability of p, no closed formula.
