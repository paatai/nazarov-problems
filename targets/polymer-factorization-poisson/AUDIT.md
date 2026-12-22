Curated by Paata Ivanisvili

# AUDIT — target `polymer-factorization-poisson` (N215: factorization formula for Brownian polymers in a Poisson environment, with rates; 21 December 2026, PT)

## Files
| file | md5 |
|---|---|
| `constructor_A.md`, audited version (finished 21:53 PT) | c832a5ddd3b8c1b1b715716abd0c6fbd |
| `constructor_A.md`, with the section "Errata after the audit" | a94ea5ad4203aa2ee5f4d954e2b3d871 |
| `audit_hostile_A.md` | 986e258eba2bc92181acd3b8cc26c967 |
| `blind_statements_A.md` | ff566573cf92b9689ad10db0b2c43209 |
| `blind_reconstruction_A.md` | 0f12c9e8af69230da738ad058deebeea |

`code_audit_A/` is evidence only.

## Claims
Brownian directed polymer in a space-time Poisson environment (unit intensity, tube of unit volume), d ≥ 3, λ = e^β − 1, whole L² region λ² < γ_d.
- **Theorem 1:** with point-to-line limits tilted by a = (y−x)/(t−s) the factorization formula holds at all endpoints with L¹ error ≤ C(t−s)^{−(d−2)/(d+2)}.
- **Theorem 2:** for |y−x| ≤ t−s the untilted formula has L¹ error ≤ C(t−s)^{−(d−2)/(d+2)} + C(|y−x|/(t−s))^{(d−2)/d}; hence a polynomial rate for |y−x| ≤ (t−s)^σ, every σ < 1, and the full range |y−x| = o(t−s).
- **Theorem 3:** for β ≠ 0 the untilted formula fails along every ballistic ray: the L¹ error converges to c(a) > 0.

## Verdict (21 December 2026, 23:38 PT): VERIFIED (partial result for N215)
- **Hostile audit A** (22:43–22:53 PT; final version 23:18 PT): Theorems 1, 2, 3 VALID; no mathematical error. Required fixes G1–G4 concern scope, credit and wording only.
- **Blind reconstruction A, level 1** (statements only; 22:27–22:44 PT): Theorems 1, 2 with consequences (a), (b), and 3 VALID, with complete own proofs. Different tools: a heat kernel bound for Δ + λ²v from the ground state transform and Nash's inequality instead of the chain expansion; the two ends are decoupled in L¹ without Hölder's inequality; c(a) > 0 from the positive definiteness of v.

## Fixes
G1 (scope: only the Poisson environment), G2 (credit: the statements without a rate follow from Vargas 2006, Theorem 2.9, shear invariance and Cameron–Martin), G3 (a square was missing in words), G4 (exponents not optimized): all listed in "Errata after the audit" of `constructor_A.md` and used on the sheet.

## Known and new
Known: the formula without a rate for |y−x| = O(√(t−s)) (Vargas 2006), hence for |y−x| = o(t−s) by shear invariance (Comets–Cosco survey); claims without rates in the whole weak-disorder region in an unrefereed preprint of December 2026 (DOI 10.5281/zenodo.24847035); the Gaussian case with the same exponents (`targets/continuous-factorization`). New as far as we can tell: the rates, with exponents independent of β, for the Poisson environment, and Theorem 3.

## Open
Fields correlated in time; non-Gaussian fields other than this Poisson environment; weak disorder outside the L² region.

## Not recorded
The appendix of `audit_hostile_A.md` contains better exponents ((d−2)/4 instead of (d−2)/(d+2) for d ≤ 5, and |a|^{1/2} instead of |a|^{1/3} for the tilt in d = 3), with short proofs that would also apply to the Gaussian case. They have had one author and no second reader, so they are not on the sheet.

Recorded on the sheet N215 (partial) at 23:38 PT, 21 December 2026.
