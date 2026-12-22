Curated by Paata Ivanisvili

# Statement only: all integer pairs with d ≤ 59 (Theorem 13)

Level 1. Prove or refute the statement below from this file alone. No proof and no method is indicated here. The definition of a *positive pair* (s,d) is that of `blind_statements_A2.md`, Section 1 (the same as in `blind_statements_A.md`).

## Claim

**Theorem 13.** (i) The pairs (s₁,60) are positive for all odd integers s₁ with 17 ≤ s₁ ≤ 43. (ii) (n,d) is positive for all integers 1 < n < d ≤ 59. (iii) (s,d) is positive for all real s and all integers d with 1 < s < d ≤ 57.

## What may be used as black boxes

- (s,d) is positive if s ≤ 14 or d−s ≤ 14 (`blind_statements_A5.md`). The pairs (15,76), (16,65), (49,65), (61,76) are positive.
- Theorem 3 of `blind_statements_A.md`: (i) if (s,d′) is positive and s < d < d′ (d an integer), then (s,d) is positive; (ii) if (s′,d′) is positive, d < d′ is an integer and 1 ≤ j ≤ d′−d is real with 1 < s′−j < d, then (s′−j,d) is positive.
- Duality (`blind_statements_A4.md`, Theorem 8): if (s,d) is positive, d−s > 1, and 2s−d ≥ 1, or s is an odd integer and the kernel is of the class 𝓛 defined there, then (d−s,d) is positive.
- Textbook facts: Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, Gauss' formula for ₂F₁ at 1, Fourier transform on ℝ, Sturm's theorem.
- A computer-assisted proof must use exact arithmetic (or rigorous error bounds) and must say precisely what is verified and why it implies the claim.

## Not claimed

- Nothing for d ≥ 60 beyond (i) and the pairs settled earlier.
