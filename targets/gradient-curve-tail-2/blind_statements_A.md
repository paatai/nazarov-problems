Curated by Paata Ivanisvili

# Blind statements A — target `gradient-curve-tail-2` (problem N064)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting and normalizations
- ζ_0, ζ_1, … are independent standard complex Gaussian variables (E|ζ_k|² = 1); f(z) = Σ_{k≥0} ζ_k z^k/√(k!) is the Gaussian entire function; U(z) = log|f(z)| − ½|z|². The law of the random function |f(z)|e^{−|z|²/2}, hence of U, is invariant under translations of ℂ.
- For z ∈ ℂ let Γ_z be the trajectory Z(τ), τ ≥ 0, of dZ/dτ = −∇U(Z), Z(0) = z, run until it ends. Almost surely, for almost every z (and, for each fixed z, almost surely) it ends at a zero a_z of f after a finite travel time τ_z. ℓ_z ∈ (0,∞) is the arclength of Γ_z from z to a_z. The laws of ℓ_z and τ_z do not depend on z.

## Claims
**Theorem 1.** There are absolute constants c > 0 and R_0 such that for every R ≥ R_0 and every z ∈ ℂ

  P{ℓ_z > R} ≤ exp( −c R^{4/3} / (log R)³ ).

**Corollary 2.** With Λ(R) = −log P{ℓ_z > R}: Λ(R)/R → ∞ as R → ∞.

## What may be used
- F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007) 887–935, arXiv:math/0510654 (numbering of arXiv v3): any numbered statement with its exact hypotheses, in particular Theorem 1.2 (almost surely every basin is bounded by finitely many smooth gradient curves and has area π), Theorem 1.4 (the probability that some gradient curve joins the boundaries of the squares with centre 0 and half-sides R and 2R is at most Ce^{−cR(log R)^{3/2}}), and, from Section 12.2, P{τ_z > t} = e^{−2t} for t ≥ 0.
- Any other published theorem, quoted with number and exact hypotheses. Textbook facts of complex and real analysis, real algebraic geometry, and probability.

## Not claimed
The bound is not claimed to be sharp (the best known lower bound for the probability is of the form exp(−R^{3/2+o(1)})); no value of c; nothing about the order of Λ(R) beyond Corollary 2.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg, Section 12.2, Question 12.2: "Find the order of decay of the tails P{ℓ_z > R} as R → ∞." Before this result the best upper bound recorded on the sheet was CR⁴e^{−4R}, and the sheet names "a superlinear lower bound: is Λ(R)/R → ∞?" as the missing step. Say whether Theorem 1 supplies it, and whether anything in print does.
