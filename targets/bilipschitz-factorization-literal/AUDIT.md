Curated by Paata Ivanisvili

# AUDIT: the printed question of N082 (a C¹ or bi-Lipschitz map h in F = φ·(U∘h))

**Status: verified (passed hostile audit and blind reconstruction), 29 December 2026.** The answer to the printed question is yes: there are absolute constants ε₀ and C such that for every real q with ‖q‖ ≤ ε₀ and every solution F ≢ 0 of ΔF + qF = 0 in 𝔻 one can write F = φ·(U∘h) with U harmonic in 𝔻, h a C¹ diffeomorphism of 𝔻 onto 𝔻, h(0) = 0, φ positive, ‖Dh − I‖ ≤ C‖q‖ and |φ − 1| ≤ C‖q‖.

| Text | Check | Result |
|---|---|---|
| `constructor_C.md` (first proof), with `constructor_C_errata.md` | hostile audit `audit_hostile_C.md` | VALID (Theorems T1, T2, Proposition P3.3) |
| `../bilipschitz-factorization-3/constructor_A.md` (second proof), with `constructor_A_errata.md` | hostile audit `../bilipschitz-factorization-3/audit_hostile_A.md` | VALID; eight cosmetic points |
| `blind_statements_C.md`, Statements 1 and 1′ | blind reconstruction `blind_reconstruction_C.md`, level 1 (only the statements were read), finished 20:25 PT | PROVED, by a third, shorter proof |

What is *not* answered: the version in which φ is a positive solution of the same equation, chosen before or after F. For it there are negative results only (`../bilipschitz-factorization-3/constructor_B.md`; hostile audit `audit_hostile_B.md` and blind reconstruction `blind_reconstruction_B.md` there: valid, all eight statements proved at level 1).

The question is answered in the case that the source names: it writes "a positive function φ" and does not ask that φ solves the equation; ‖q‖ is small there, too (Section 3 of the source). See `source_comparison.md` and the sheet N082.
