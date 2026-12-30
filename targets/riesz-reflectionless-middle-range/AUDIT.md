Curated by Paata Ivanisvili

# AUDIT — target `riesz-reflectionless-middle-range` (problems N052(a), N047; d = 3; Part I: text R10, 30 December 2026, PT)

**Subject.** Question 1.2(a) of Jaye and Nazarov (J. Eur. Math. Soc. 2019): let s be not an integer, and let μ ≥ 0 be a measure on ℝ^d with μ(B(x,r)) ≤ r^s for all balls that is reflectionless for the s-Riesz transform. Is μ = 0? Known in this project for d = 3 before this target: yes for 1 < s < 4/3 + η₃ and for 2 − η(3) < s < 2; both numbers are positive and not explicit.

## Verdict (30 December 2026): VERIFIED (one hostile audit and complete blind reconstructions passed); computer-assisted. N047 and N052 stay PARTIAL.

> **Theorem 1 (R10).** There is ε₀ > 0 such that for |s − 7/5| < ε₀ the only reflectionless measure μ ≥ 0 on ℝ³ with μ(B(x,r)) ≤ r^s for all x and r is μ = 0.
> **Corollary.** For these s there is C = C(s) with sup_{ℝ³}|R^sμ| ≤ C·sup_{supp μ}|R^sμ| for all μ = ρ dx, ρ ≥ 0 continuous with compact support (the maximum principle of Eiderman and Nazarov).

**What is settled for d = 3 now:** 1 < s < 4/3 + η₃, |s − 7/5| < ε₀, 2 − η(3) < s < 2. **What is open for d = 3:** 4/3 + η₃ ≤ s ≤ 7/5 − ε₀ and 7/5 + ε₀ ≤ s ≤ 2 − η(3). None of the numbers η₃, ε₀, η(3) is explicit. Nothing new for d ≥ 4.

**The computer-assisted part.** One statement is proved with a computer: a symmetric 4×4 matrix M(p), an explicit function of two real variables (a, b), b ≥ 0, is positive definite for all (a,b) ≠ (0,0), (1,0), and an explicit function H is positive. Everything else is proved by hand. The statement was verified with interval arithmetic by three programs that were written independently (see below).

## Claims and verdicts

| Part | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem R (`reduction_R9_S3.md`, Sections 1 to 5) | a kernel with three points and an origin with certain bounds (M) and a positivity property (P) implies μ = 0 | VALID WITH FIXES (Fix 1: a border R/16 in the definition of the majorant) | PROVED as stated (with the corrected border), level 1, other reader: `blind_reconstruction_theoremR.md` |
| Theorem 2 (`constructor_R_NR1.md`, Sections 2 to 5) | positivity of the matrix M(p) implies the result for this s: exact square, local form in the half-space, null Lagrangians | VALID (Fix 2 cosmetic) | PROVED: (B1) exact square, (B2) matrix ⇒ positivity, (B4) the kernel satisfies (M) and (P) |
| certificate for s = 7/5 (Section 6) | H > 0 and M(p) positive definite, limits at x, 0, ∞ included | VALID; program read line by line, run repeated; second program, written from the formula (4.3) only: 0 failures (Fixes 3, 4 cosmetic) | (B3) PROVED with an own rigorous program |
| Theorem 1 (Section 7) | openness in s | VALID (compactness) | (B4) PROVED by another argument: explicit fields for s near 7/5 |
| Corollary | maximum principle | VALID | not given to the reader; it is the argument of Eiderman and Nazarov (sheet N047) |

## Three verifications of the matrix inequality

| Program | Method | Cells or boxes | Failures |
|---|---|---|---|
| `code_R_certificate/verify_M.cpp` (constructor) | intervals with directed rounding; Taylor polynomials of order 8 with Lagrange remainder; interval Cholesky at the corners of rectangles | 25,494 cells, 1,212,214 rectangles | 0 |
| `code_audit_R10/indep_verify.cpp` (auditor, written from formula (4.3) only) | Taylor models with rounding to nearest and an error account; other coordinates for the quotients, other partition; floating point Cholesky with a safety term | 6,653 cells, 839,993 rectangles | 0 |
| `code_blind_R10/cert.cpp` (blind reader, who did not know the proof) | exact expansion of the scaled matrix into 4,561 monomials; own elementary functions; degree 7 in three charts; Gershgorin after a congruence | 9,286 boxes and 24 limit strips | 0 |

The first program was run by the constructor, by a second member of the group and by the auditor, with the same numbers. The integrator ran the third program again (same numbers, 1.8 minutes on one processor), and the second one (same numbers). The smallest eigenvalue of the scaled matrix is about 5·10⁻⁵ (not rigorous); the test is not vacuous (changed data are rejected). All programs assume IEEE arithmetic with correct rounding; the third one uses no functions of the standard library in the enclosures.

## Fixes, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| audit 1 | definition of the majorant: (I) abs(x₂) ≥ R/8 and abs(x₁) ≥ R/16, (IIa) abs(x₂) ≥ R/8 and abs(x₁) < R/16. With the border R/8 the statement (2.1) is false | `reduction_R9_S3.md` (corrected version). The constructor had found this before the audit |
| audit 2 | bound for the potential kernel if the ratio of the moduli lies between 2 and 16 | `ERRATA_R10.md`, 2 |
| audit 3 | the smallest eigenvalues in Section 6.4 | `ERRATA_R10.md`, 3 |
| audit 4 | the compiler must not move operations across a change of the rounding mode | `ERRATA_R10.md`, 4 |
| blind reader | (B2) needs the additional hypothesis e + j₀ < s + 1. It was missing in the statement for the blind reader only: in the text it follows from (H2), since e + j₀ < A − 2s < 2 < s + 1 | `ERRATA_R10.md`, 5 |
| blind reader | for s ≠ 7/5 the same fields do not satisfy the inequality near x; they have to be changed with s | `ERRATA_R10.md`, 6. The proof of Theorem 1 uses compactness only and is not affected |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_R_NR1.md` | f92344fab2581644120324667c7377a3 | main text (audited version, unchanged; Fixes 2 to 4 are in `ERRATA_R10.md`) |
| `reduction_R9_S3.md` | 67672df613cbf3cb38187957c3ab990b | Theorem R, corrected version (Fix 1 is carried out). Section 8 of the working file (several weights, a decoupled criterion; added later) is left out here: it was NOT CHECKED |
| `reduction_R9_S3_v1_audited.md` | 197fe3ea8360c313472ffb40651d6401 | the audited version, before Fix 1 |
| `ERRATA_R10.md` | ee81b0580a2a7d4672a58bd9ccddc25f | corrections and additions of the constructor after the checks |
| `MAIN_READY_R10.txt` | 634a254ee97793d2ae3f1513decdf031 | delivery note of the constructor |
| `blind_statements_R10.md` | d9dc4f2a3281521db02a9d248ad42653 | statements (B1) to (B4) as given to the blind reader |
| `blind_statement_theoremR.md` | 2480ee7fb6cece42719a830f1bdf6eec | Theorem R as given to the second blind reader |
| `audit_hostile_R10.md` | 7be544d937d28680e6a01ffb470a2759 | hostile audit; programs `code_audit_R10/` |
| `blind_reconstruction_R10.md` | 98374d30822625e126a9b0bf22fea676 | blind reconstruction of (B1) to (B4); programs `code_blind_R10/` |
| `blind_reconstruction_theoremR.md` | e81f579030e4a1e1fab8795ebed48489 | blind reconstruction of Theorem R |
| `constructor_H_check_R10.md` | e083dcd3aef46481f365555edb607c50 | derivation of the main formulas and run of the program by another member of the group; `code_H_check_R10/` |
| `code_R_certificate/cert_s1400.txt` | d51d7a58dc2b6d21bb629ecef30ae0d0 | **the certificate**: 309 terms, exponents with three decimals, coefficients with nine decimals |
| `code_R_certificate/verify_M.cpp` | bb9112cbdb96d1f4875c37c3ea700385 | program of the constructor; logs `log_s1400_0.txt` to `log_s1400_3.txt` |
| `code_audit_R10/indep_verify.cpp` | 40db8c551e39d81290733c5dec827fba | program of the auditor |
| `code_blind_R10/cert.cpp` | c56d55f7842a8518d0a5d10ce43e6687 | program of the blind reader (with `ival.h`, `gen.py`, `growth.py`) |

In `code_audit_R10/direct_Q.py` only spaces around the sign for the matrix product were added, and in the two programs of `code_H_check_R10/` the first line. Search programs (semidefinite optimization, scans) stayed in the working folder; no proof depends on them.

## Used from other targets

Theorem R uses two facts of the final paper `paper/reflectionless-cubic-identity`: Theorem 5 (small scales: μ(B(x,r)) = o(r^t) for almost every x and every t < 2) and the main proposition there (the square function bound with κ = 2(σ − s) < 2(2 − s), for all centres by translation). The openness in s uses the lemma on limits of the same paper. The Corollary uses the argument of Eiderman and Nazarov and Theorem E of `paper/riesz-max-principle`. These facts were read, not audited again; both readers quote them correctly (compared by the integrator).

## Points that decide the validity (for a further reader)

1. *Absolute convergence.* At the scale R the kernel has the size R^{−A}, A = s + s′ + 2e = 4.21. At infinity μ(B(0,R)) ≤ R^s gives R^{3s−A}, so A > 3s = 4.2 is needed; near the origin, a typical point of the support, one gets R^{t+2s−A} with t < 2, so A < 2 + 2s = 4.8 is needed. Pairs of close points are paid for by the square function bound. After this the triple integral of the kernel is 0 by Fubini, without a limit procedure. The margins 0.01 for A and 0.005 for σ < 2 are small, but nothing else is needed.
2. *The exact square.* For s′ > 2 the potential extends to a half-space of dimension 4 without a defect on the boundary, and without the weight abs(y)^{−e} the quadratic form is the integral of one square. So positivity becomes a question at every single point.
3. *The matrix inequality.* See the table above.
4. *Order of the constants.* First s = 7/5, s′, e, the function H and the fields; then σ, D, the exponents of the majorant; then t < 2; ε₀ comes last, by compactness.

## Times (PT, 30 December 2026)

Text R10 ready: 10:20. Hostile audit: 10:37 to 11:20. Blind reconstruction of Theorem R: 10:37 to 10:43. Blind reconstruction of (B1) to (B4): 10:38 to 11:13. Integration: from 11:24.

**Independence.** Constructor (R, with parts by S3, G, H), hostile auditor, two blind readers and integrator are different readers. The blind readers saw the statements and the data only. All checks were made by automated readers.

## Known and new

*Question.* That (a) is open for 1 < s < d − 1 is said by Jaye and Nazarov (arXiv:1309.6661, 1507.08329, 1604.02014), Prat and Tolsa (arXiv:1502.01483) and Jaye, Nazarov, Reguera and Tolsa (arXiv:1602.02821); Tolsa's survey of 2026 (arXiv:2607.16457) lists the integer case as open. No paper on an s in the middle of (1,2) for d = 3 was found (short searches of the auditor and of the integrator, 30 December 2026).
*Tools.* Positive symmetrization over three points: Melnikov; for 0 < s < 1 Mateu, Prat and Verdera. Reflectionless measures: Jaye and Nazarov. Extension to a half-space: Caffarelli and Silvestre. Identities of Pohozaev type for it: Ros-Oton and Serra. Null Lagrangians with a pointwise matrix inequality found by semidefinite optimization: a known technique for integral inequalities. Interval arithmetic.
*New, as far as we can tell:* the combination, in particular the exact square for s′ > 2 and the weight abs(y)^{−e} with a typical point of the measure as the origin.

## Status

N052 and N047: `partial`, unchanged. Part II of this record (all s with 1 < s ≤ 7/5 in ℝ³, text R11) follows when its checks are finished.

## Recorded (Part I)

30 December 2026, 11:50 PT. Published in commit 0cd3f8770 (11:47 PT). Entered: `problems.yaml` (N052, N047; the targets of both entries are unchanged), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N052 and N047 stay **partial**; no count changed.
