Curated by Paata Ivanisvili

# Statements for a blind reconstruction: the length of the gradient curve to the sink for the Gaussian entire function

This file contains statements only. Reconstruct a complete proof from the definitions and the allowed facts.

## Definitions
- ξ_0, ξ_1, … are independent standard complex Gaussian variables (density π^{−1}e^{−|u|²} on ℂ); f(z) = Σ_{k≥0}ξ_kz^k/√k!; U(z) = log|f(z)|−½|z|².
- For z ∈ ℂ let Γ_z be the solution of dZ/dτ = −∇U(Z), Z(0) = z, for τ ≥ 0. Almost surely it converges to a zero a_z of f at a finite time τ_z. Let ℓ_z = ∫_0^{τ_z}|∇U(Z(τ))|dτ be its length. The laws of τ_z and ℓ_z do not depend on z.

## Claim
**Theorem 1.** There are absolute constants c > 0 and R_0 such that for all R ≥ R_0 and all z ∈ ℂ
 P{ℓ_z > R} ≤ exp(−c R^{3/2}/log R).

**Corollary 2.** With the known bound P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10^{11} (fact 5 below), −log P{ℓ_z > R} = R^{3/2+o(1)} as R → ∞.

## Facts that may be used without proof
[NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935; numbers of arXiv:math/0510654v3.
1. [NSV], Lemmas 2.4–2.6: for w ∈ ℂ the function T_wf(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} has the law of f, and U(w+ζ) = log|T_wf(ζ)|−½|ζ|². In particular, for fixed w the coefficients ξ_k(w) in T_wf(ζ) = Σξ_k(w)ζ^k/√k! are independent standard complex Gaussian, and E ξ_0(w)ξ̄_0(w') has modulus e^{−|w−w'|²/2}.
2. [NSV], Theorem 1.2: almost surely every basin has area π and is bounded by finitely many gradient curves, and almost every point lies in a basin.
3. [NSV], Theorem 1.4: the probability that a gradient curve joins the boundaries of the squares with centre 0 and half-sides s and 2s is at most Ce^{−cs(log s)^{3/2}}, s ≥ 1.
4. P{τ_z > t} = e^{−2t} for t ≥ 0 ([NSV], §12.2; Theorem B(a) of the project's paper `paper/gradient-curve-tail/main.tex`).
5. For Corollary 2 only: Theorem D of the same paper, P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10^{11}.
6. Any standard theorem of analysis, geometry or probability, with a precise citation.

## Not claimed
- The exact power of log R in −log P{ℓ_z > R} (the results leave the window from R^{3/2}/log R to R^{3/2}(log R)^{1/4}).
- Explicit values of c and R_0.
