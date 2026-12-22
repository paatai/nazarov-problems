Curated by Paata Ivanisvili

# Statements only: positive three-point forms for large order and small codimension (Theorem 7)

Level 1. Prove or refute the statement below from this file alone. No proof and no method is indicated here. The definitions of a kernel of order s, of (A1), (A2), (A3), of c_B, and of a *positive pair* (s,d) are those of `blind_statements_A.md`, Section 1. The consequences of positivity are the Theorem 2 of that file; they are not repeated here.

## Claim

**Theorem 7.** Each of the following pairs (s,d) is positive:

| s | d |
|---|---|
| 49 | 65 |
| 61 | 76 |
| 101 | 115 |
| 201 | 214 |
| 401 | 412 |

Consequently, for each pair (s₁,d₁) of the table, (s,d) is positive for every real s with 1 < s ≤ s₁−1 and every integer d with s < d ≤ s+(d₁−s₁), and for s = s₁ and every integer d with s₁ < d ≤ d₁.

## What may be used as black boxes

- Theorem 3 of `blind_statements_A.md`: (i) if (s,d′) is positive and s < d < d′ (d an integer), then (s,d) is positive; (ii) if (s′,d′) is positive, d < d′ is an integer and 1 ≤ j ≤ d′−d is real with s′−j > 1, then (s′−j,d) is positive.
- Textbook facts: Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, Gauss' formula for ₂F₁ at 1, Fourier transform on ℝ.
- A computer-assisted proof must use exact rational arithmetic and must say precisely what is verified and why it implies the claim.

## Not claimed

- Nothing for pairs outside the ranges above and those of `blind_statements_A.md`; in particular, positivity for all s at a fixed codimension d−s ≥ 4 is not claimed.
