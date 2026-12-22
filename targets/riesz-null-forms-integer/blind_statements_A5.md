Curated by Paata Ivanisvili

# Statement only: order and codimension 14 (Theorem 12)

Level 1. Prove or refute the statement below from this file alone. No proof and no method is indicated here. The definitions of a kernel of order s, of p_s, of (A1), (A2), (A3), and of a *positive pair* (s,d) are those of `blind_statements_A2.md`, Section 1 (the same as in `blind_statements_A.md`). The consequences of positivity are the Theorem 2 of `blind_statements_A.md`; they are not repeated here.

## Claim

**Theorem 12.** Let s > 1 be real and let d > s be an integer. If s ≤ 14 or d−s ≤ 14, then (s,d) is positive.

## What may be used as black boxes

- (s,d) is positive if s ≤ 13 or d−s ≤ 13 (verified: `AUDIT.md` of this folder and `targets/square-function-sio-direct/AUDIT.md`, Part 3).
- Theorem 3 of `blind_statements_A.md`: (i) if (s,d′) is positive and s < d < d′ (d an integer), then (s,d) is positive; (ii) if (s′,d′) is positive, d < d′ is an integer and 1 ≤ j ≤ d′−d is real with 1 < s′−j < d, then (s′−j,d) is positive.
- Duality (`blind_statements_A4.md`, Theorem 8(a)): if (s,d) is positive, d−s > 1 and 2s−d ≥ 1, then (d−s,d) is positive. More precisely: for every kernel B of order s with (A1), (A2) there is a kernel B′ of order d−s with (A1), (A2) (it is obtained from B by an explicit positive integral operator that does not depend on B) such that for all l and τ the multipliers of B′ in dimension d are those of B times |Γ((d−s+l+iτ)/2)/Γ((s+l+iτ)/2)|² and a positive constant.
- Textbook facts: Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, classical formulas for hypergeometric series, Fourier, Laplace and Mellin transform, Sturm's theorem.
- A computer-assisted proof must use exact arithmetic (or rigorous error bounds) and must say precisely what is verified and why it implies the claim.

## Not claimed

- Nothing for the pairs with min(s,d−s) > 14 beyond those settled earlier.
