Curated by Paata Ivanisvili

# AUDIT — target `riesz-reflectionless-middle-range` (problems N052(a), N047; d = 3; Part I: text R10, Part II: text R11, Part III: texts R12 and R13; 30 December 2026, PT)

Part I is unchanged except for the title and this line. **Its lists of the settled and of the open s are replaced by those in Part II, and these by Part III.** Parts I and II are unchanged apart from the title and this line; on 31 December 2026 the final state of the hostile audit of R10 and a remark on a numerical table were entered in Part I.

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

The first program was run by the constructor, by a second member of the group and by the auditor, with the same numbers. The auditor also ran a hardened variant (another compiler in strict floating point mode, the allowance for exp, log, sqrt, sin, cos enlarged from 2^(−50) to 2^(−44), and 10^(−6) subtracted in every positivity test): verified, 25,494 cells, 1,274,234 rectangles, 0 failures (Step 14 of his report, 11:43 PT). So effects of the compiler or of the library cannot matter. The integrator ran the third program again (same numbers, 1.8 minutes on one processor), and the second one (same numbers). The smallest eigenvalue of the scaled matrix is about 5·10⁻⁵ (not rigorous); the test is not vacuous (changed data are rejected). All programs assume IEEE arithmetic with correct rounding; the third one uses no functions of the standard library in the enclosures.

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
| `audit_hostile_R10.md` | 7fcd8b21f3d82b00261c6e7e76be5940 | hostile audit, final version of 11:43 PT (until 31 December 2026 the state of 11:20 PT was here, md5 7be544d937d28680e6a01ffb470a2759, in which the hardened run was announced but not finished); programs `code_audit_R10/` |
| `blind_reconstruction_R10.md` | 98374d30822625e126a9b0bf22fea676 | blind reconstruction of (B1) to (B4); programs `code_blind_R10/` |
| `blind_reconstruction_theoremR.md` | e81f579030e4a1e1fab8795ebed48489 | blind reconstruction of Theorem R |
| `constructor_H_check_R10.md` | e083dcd3aef46481f365555edb607c50 | derivation of the main formulas and run of the program by another member of the group; `code_H_check_R10/`. The numerical table in its Section 4(b) has too large values near s = 1.5, see the note at the end of this file; it is not used in a proof |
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

Text R10 ready: 10:20. Hostile audit: 10:37 to 11:20 (verdicts), last tests 11:43. Blind reconstruction of Theorem R: 10:37 to 10:43. Blind reconstruction of (B1) to (B4): 10:38 to 11:13. Integration: from 11:24.

**Independence.** Constructor (R, with parts by S3, G, H), hostile auditor, two blind readers and integrator are different readers. The blind readers saw the statements and the data only. All checks were made by automated readers.

## Known and new

*Question.* That (a) is open for 1 < s < d − 1 is said by Jaye and Nazarov (arXiv:1309.6661, 1507.08329, 1604.02014), Prat and Tolsa (arXiv:1502.01483) and Jaye, Nazarov, Reguera and Tolsa (arXiv:1602.02821); Tolsa's survey of 2026 (arXiv:2607.16457) lists the integer case as open. No paper on an s in the middle of (1,2) for d = 3 was found (short searches of the auditor and of the integrator, 30 December 2026).
*Tools.* Positive symmetrization over three points: Melnikov; for 0 < s < 1 Mateu, Prat and Verdera. Reflectionless measures: Jaye and Nazarov. Extension to a half-space: Caffarelli and Silvestre. Identities of Pohozaev type for it: Ros-Oton and Serra. Null Lagrangians with a pointwise matrix inequality found by semidefinite optimization: a known technique for integral inequalities. Interval arithmetic.
*New, as far as we can tell:* the combination, in particular the exact square for s′ > 2 and the weight abs(y)^{−e} with a typical point of the measure as the origin.

## Status

N052 and N047: `partial`, unchanged. Part II of this record (all s with 1 < s ≤ 7/5 in ℝ³, text R11) follows when its checks are finished.

## Recorded (Part I)

30 December 2026, 11:50 PT. Published in commit 0cd3f8770 (11:47 PT). Entered: `problems.yaml` (N052, N047; the targets of both entries are unchanged), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N052 and N047 stay **partial**; no count changed.

---

# Part II: text R11, all 1 < s ≤ 7/5 in ℝ³ (30 December 2026, PT)

## Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed); computer-assisted. N047 and N052 stay PARTIAL.

> **Theorem 3 (R11).** There is ε₀ > 0 such that for every s with 1 < s < 7/5 + ε₀ the only reflectionless measure μ ≥ 0 on ℝ³ with μ(B(x,r)) ≤ r^s for all x and r is μ = 0.
> **Corollary.** For these s the maximum principle of Eiderman and Nazarov holds in ℝ³.

**Which part comes from where.** 1 < s ≤ 4/3: Theorem 1 of `paper/reflectionless-cubic-identity` (direct proof there). 1.333 ≤ s ≤ 7/5: the new certificate. 7/5 < s < 7/5 + ε₀: openness in s; ε₀ is not explicit. The first two ranges overlap, so no number η is needed to join them.

**What is settled for d = 3 now:** 1 < s < 7/5 + ε₀ and 2 − η(3) < s < 2. **What is open for d = 3:** 7/5 + ε₀ ≤ s ≤ 2 − η(3). Nothing new for d ≥ 4.

**The computer-assisted part.** The matrix M(p;s) depends on two real variables and on s. It is an explicit function; the exponents and coefficients of the 309 terms are affine functions of s. It is verified with interval arithmetic that M(p;s) is positive definite and that H(p;s) > 0 for all p and for *all* s in [1.333, 1.4]; s is an interval variable, no sample values are used. Everything else is proved by hand and unchanged against Part I: the kernel, Theorem R and Theorem 2 are applied for each s separately. *(More exactly: some conditions on the exponents of the 309 terms are checked by computer, too, in exact arithmetic; paper, Section 6.1.)*

## Claims and verdicts

| Part | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| `constructor_R_NR2.md`, Section 2 | the functions satisfy all conditions of Theorem 2 and of Theorem R for every s in [1.333, 1.4] | VALID: used for each s separately; exact test at both ends of the interval; values at 200 random points (p,s) computed independently | PROVED (C1), exact fractions |
| Section 3 | H > 0 and M(p;s) positive definite for all p and all these s, limits at x, 0, ∞ included | VALID (Fix 1 cosmetic): program read line by line, complete run repeated, own program with the variable s | PROVED (C1), own rigorous program, limits included |
| Section 4 | the ranges fit together; openness at 7/5 | VALID: 4/3 lies inside [1.333, 1.4]; compactness at 7/5 | PROVED (C2); at 7/5 by another argument: the scaled matrices converge uniformly for s ↓ 7/5 |
| Corollary | maximum principle | VALID, as in Part I (Theorem E of `riesz-max-principle` was used as proved) | not given to the reader |

## Verifications of the matrix inequality for all s in [1.333, 1.4]

| Program | Method | Cells or boxes | Failures |
|---|---|---|---|
| `code_R_certificate/verify_S.cpp` (constructor) | intervals with directed rounding; Taylor's formula of order 2 in s with an interval for the second derivative, Taylor polynomials of order 8 in the plane; interval Cholesky at the eight corners of boxes in (plane, s) | 25,494 cells, 212,792 after divisions, 18,393,115 boxes | 0 |
| `code_blind_R11/cert11.cpp` (blind reader; own expansion `gen11.py`) | exact expansion into monomials with coefficients that are polynomials in s; own elementary functions; order 7 in (two coordinates, s); Gershgorin after a congruence | 68,666 boxes and 116 limit strips | 0 |
| `code_audit_R11/indep_verify_S.cpp` (auditor; written from the formulas (4.3) and (2.1) only) | polynomials of degree 8 in the plane and 3 in s with one number for all errors; rounding to nearest with explicit error terms, no rounding modes; own partition | 6,653 cells, 147,987 after divisions, 4,682,625 boxes | 0 |

In all programs s is an interval variable. The integrator ran the first program (17 minutes on one processor) and the second one (2.5 minutes) again: the same numbers, 0 failures. He also ran the final version of the third program (4 minutes): the same numbers, 0 failures. The integrator also evaluated the matrix directly from the formula of the paper with 60 digits at random points (p,s) (`paper/reflectionless-middle-range/code/check_matrix.py`; evidence only): positive, smallest eigenvalue of the scaled matrix about 1·10⁻⁴ near the three special points; in the middle region, where the matrix is not scaled, about 1·10⁻⁶. The verification of the constructor needs very small boxes there (41 halvings at most). This is a matter of cost, not of validity.

## Fixes

| Fix | Content | Where |
|---|---|---|
| audit 1 (cosmetic) | in `verify_S.cpp` the square of the half-length of the s-interval is rounded once and then used as if it were exact (relative error 2⁻⁵² in the term of second order in s; no influence on the result) | carried out in the program that belongs to the paper, `paper/reflectionless-middle-range/code/verify_S.cpp`; complete run of the corrected program: 0 failures, the same numbers of cells and boxes (finished 13:37 PT, md5 68fe6ce17cac053748a4f063e3c7d4da). The audited program in this folder is unchanged |
| audit 2 (addition) | the second rigorous program is to be mentioned, and how far the same functions can be used beyond 7/5: see the by-product below | here, and in the paper, Section 6.4 |
| blind reader | no correction | |

**By-product of the hostile audit (Step 9 of the report; not used in the statements).** The functions are defined also for s > 7/5. The auditor's program verifies the matrix inequality also for all s in [1.4, 1.401], and the conditions on the exponents hold there. So ε₀ = 0.001 is possible in Theorem 3. The integrator ran the program for this interval as well (0 failures) and checked the conditions exactly. The other two programs were not applied to this interval. At s = 1.402 the matrix is not positive definite near infinity (smallest eigenvalue about −5·10⁻⁴; auditor and integrator, numerically). *(Corrected by paper audit 2: at s = 1.402 it fails only for |p| between about 2.1 and 8.4; for |p| ≥ 9 and in the limit it is positive definite, numerically.)*

The corrections of Part I are repeated in Section 5 of `constructor_R_NR2.md`; they do not change anything here.

## The paper

New draft `paper/reflectionless-middle-range` (13 pages; two paper audits pending). *(Final since 15:50 PT on 30 December 2026: version 1.1, 14 pages, two independent paper audits.)* It contains complete proofs of Theorem 3 and of the Corollary, except for facts quoted from the final papers `reflectionless-cubic-identity` (the range s ≤ 4/3, small scales, the square function bound, limits) and `riesz-max-principle` (Theorem E). Which proof was taken:

- *Constancy of the Riesz transform on μ:* the direct proof of the hostile auditor of Part I (Section 4 of his report), because it is shorter.
- *Bounds of the kernel, exact square, identity:* in the form of the blind reconstruction of Part I (one vector field, one step), because it is shorter and needs no separate treatment of the terms.
- *Changed by the integrator, and read by nobody else so far:* the conditions (4.5) for the kernel and the flux conditions (5.5). *(Both paper auditors have checked them since then.)* They are weaker and shorter than (H2) and (4.1) of `constructor_R_NR1.md`, which imply them. The identity was tested numerically for the functions of the certificate (`check_identity.py`, relative error 10⁻⁴⁰).

## Files of Part II

| File | md5 | Content |
|---|---|---|
| `constructor_R_NR2.md` | 475e1e41d96b94d1915e69f069546a30 | main text of R11 (audited version, unchanged) |
| `MAIN_READY_R11.txt` | ad3c3308d0231161414d85210d5dcc99 | delivery note of the constructor |
| `ERRATA_R11.md` | c6900b965c23a63d83e5d0a33dfe7477 | two remarks of the constructor after the checks, 13:46 PT; see below |
| `blind_statements_R11.md` | 2df0bbf458267a287083c3a88cd6e266 | statements (C1), (C2) as given to the blind reader |
| `audit_hostile_R11.md` | beb8789344aa3ad28448b620b19e38e6 | hostile audit; programs `code_audit_R11/` |
| `blind_reconstruction_R11.md` | b15097bb63324c7caa7f21a379e74924 | blind reconstruction; programs `code_blind_R11/` |
| `code_R_certificate/cert_S_1333_1400.txt` | ed21dca5ab694abe6e090a1bb18dadc4 | **the data for all s in [1.333, 1.4]**: 309 terms, affine in s |
| `code_R_certificate/verify_S.cpp` | d959c0cbc6ea4d46d84a07c46da202ef | program of the constructor (audited version); logs `log_S_1333_1400_0.txt` to `log_S_1333_1400_3.txt` |
| `code_audit_R11/indep_verify_S.cpp` | d3839628af55bddcc551e6c85d8fa183 | program of the auditor (final version) |
| `code_blind_R11/cert11.cpp` | 3ffbdbb3d045727f9d183bb748737822 | program of the blind reader (with `ival.h`, `gen11.py`, `growth11.py`) |

The complete list of the boxes of the blind reader (313 KB) is not copied; `code_blind_R11/run_deg7_summary.log` has the totals. The texts of Part I (kernel, Theorem R, Theorem 2) are used without change.

`ERRATA_R11.md` changes nothing in the proof. (1) The working file `reduction_R9_S3.md` was extended after the text R11 (new Sections 8.3 and 8.4). R11 uses its Sections 1 to 5 only, and Sections 1 to 7 are identical with the version in this folder (compared by the integrator). (2) It mentions another proof for 1.333 ≤ s ≤ 1.4, with an integrated criterion in place of the matrix inequality. That proof rests on the text R13, which is not audited; it is not copied and not used here.

## Times (PT, 30 December 2026)

Text R11 ready: 11:53. Hostile audit: 11:59 to 13:23. Blind reconstruction: 12:00 to 12:23. Integration: from 12:15.

**Independence.** The hostile auditor and the blind reader of (B1) to (B4) of Part I checked Part II as well; both extended their own programs of Part I. The integrator is a third reader. All checks were made by automated readers.

## Status

N052 and N047: `partial`, unchanged. For d = 3 the open range is now 7/5 + ε₀ ≤ s ≤ 2 − η(3). Two further texts of the constructor have no hostile audit and no blind reconstruction yet, and they are not a part of this record: R12 (up to s = 1.45, with another kind of certificate; delivered at 13:11 PT) and R13 (up to s = 1.471; delivered at 13:35 PT).

## Recorded (Part II)

14:34 PT, 30 December 2026. Part II was published in commit 9d5132c28 (14:32 PT), with the draft paper `reflectionless-middle-range`. Entered: `problems.yaml` (N052, N047), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `STATUS.md` of `reflectionless-below-codimension-one`, `reflectionless-near-integers`, `riesz-max-principle` and `riesz-max-principle-integers`. N052 and N047 stay **partial**; no count changed.

Added at 15:55 PT: the paper `reflectionless-middle-range` is final, published at 15:50 PT in commit 11726b6c9 (version 1.1, 14 pages; two independent paper audits, ACCEPT WITH FIXES, all fixes applied; no theorem, lemma or constant changed). Four notes in brackets are added above. Entered: `problems.yaml` (N052, one clause on what the computer checks), `catalog/openness/B_riesz.md` (P092-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and one word in `STATUS.md` of five papers. N052 and N047 stay **partial**; no count changed.

---

# Part III: texts R12 and R13, 7/5 < s ≤ 1.471 in ℝ³ (30 December 2026, PT)

## Verdict (30 December 2026): VERIFIED (hostile audit and blind reconstruction passed); computer-assisted. N047 and N052 stay PARTIAL.

> **Theorem 6 (R12, R13).** There is ε₀ > 0 such that for every s with 1 < s < 1.471 + ε₀ the only reflectionless measure μ ≥ 0 on ℝ³ with μ(B(x,r)) ≤ r^s for all x and r is μ = 0. One can take ε₀ = 0.0005.
> **Corollary.** For these s the maximum principle of Eiderman and Nazarov holds in ℝ³.

**Which part comes from where.** 1 < s ≤ 4/3: Theorem 1 of `paper/reflectionless-cubic-identity`. 1.333 ≤ s ≤ 7/5: Part II. 1.40 ≤ s ≤ 1.4505: text R12, two certificates. 1.45 ≤ s ≤ 1.471: text R13, one certificate. Neighbouring intervals overlap. The blind reader verified the last certificate for s ≤ 1.471525; this gives ε₀ = 0.0005 without a compactness argument. *By-product of the hostile audit (his analysis, two programs; not used in the statement):* the same functions work for all s < 1.477.

**What is settled for d = 3 now:** 1 < s < 1.471 + ε₀ and 2 − η(3) < s < 2. **What is open for d = 3:** 1.471 + ε₀ ≤ s ≤ 2 − η(3). Nothing new for d ≥ 4; for these d see `targets/riesz-reflectionless-all-dimensions`.

**What is new against Part II.** The kernel, Theorem R and the extension to a half-space of ℝ⁴ are the same. In Part II the quadratic form is positive at every point. Here it may be negative at some points. The number c = U(x) is the same at all points; so it is enough that the form is at least λ(p)c², and that the integral of λ with the weight t^{s′−3} is positive. In R13 one uses in addition the first even mode on the half-spheres around the axis, and a multiplier that vanishes for t = 0.

**The computer-assisted part.** For explicit functions of two real variables and s (254 terms in R12, 404 terms in R13; exponents and coefficients affine in s) it is verified for *all* s of the intervals that H > 0 and G > 0 at every point, and that one integral E(s) over a half-plane is positive. Everything else is proved by hand.

## Claims and verdicts

| Part | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 5 (`constructor_R_NR3.md`, Section 2) | H > 0, G > 0, E > 0 imply the positivity that Theorem R needs | VALID | PROVED (D1) |
| Theorem 7 (`constructor_R_NR4.md`, Section 2) | the same with one mode and a multiplier | VALID (Fixes 1, 2 cosmetic) | PROVED (F1) |
| exponents | all conditions of Theorem R and all growth conditions on the closed intervals | VALID, exact fractions | PROVED, exact fractions |
| computation, s in [1.40, 1.4505] | H > 0, G > 0, E(s) > 0, limits at x, 0, ∞ included | VALID: programs read line by line, runs repeated, own rigorous program | PROVED (D2), own rigorous program |
| computation, s in [1.45, 1.471] | the same | VALID (Fix 3: three printed numbers) | PROVED (F2), own rigorous program, up to s = 1.471525 |
| Theorem 6 | the intervals fit together | VALID | PROVED (D3), (F3), with ε₀ = 0.0005 |
| Corollary | maximum principle | VALID, as in Part I | not given to the reader |

## Three verifications of the integrals, for all s of the intervals

| Program | s in [1.40, 1.43] | s in [1.4295, 1.4505] | s in [1.45, 1.471] |
|---|---|---|---|
| `code_R_certificate/verify_E.cpp`, `verify_E2.cpp` (constructor; Taylor models with interval coefficients, exact partition of the half-plane) | E ≥ 0.006997; 29,899 cells | E ≥ 0.001927; 16,215 cells | E ≥ 0.001225; 31,180 cells |
| `code_audit_R1213/indep_E.cpp` (auditor; bipolar coordinates, rounding to nearest with an error account) | E ≥ 0.007116; 11,509 cells | E ≥ 0.002154; 11,147 cells | E ≥ 0.002128; 30,406 cells |
| `code_blind_R1213/cert12.cpp` with `gen12.py` (blind reader; exact expansion into monomials, nine cells, degree 7) | E ≥ 0.0069; 52,053 models | E ≥ 0.0019; 51,875 models | E ≥ 0.0020 (up to 1.471525); 66,441 models |

No failure in any run. **Runs of the integrator:** all three programs were run completely for all three certificates, with 0 failures. The constructor's and the auditor's programs gave the same numbers of cells and the same lower bounds as in the table, the blind reader's program the same numbers of models (52,053, 51,875 and 66,441) and the lower bounds 0.0069, 0.0019 and 0.0020. The values of E are small (0.0087 to 0.0022), but all three programs bound the error rigorously, and an evaluation with 90 to 160 digits by the auditor agrees.

## Fixes (texts of the hostile audit), and where they were carried out

| Fix | Content | Where |
|---|---|---|
| 1 | half-sphere in place of quarter-sphere (wording) | `constructor_R_NR4_v2.md`, Section 2 |
| 2 | reason why no boundary term appears in the inequality for the tangential derivative | `constructor_R_NR4_v2.md`, after (2.1) |
| 3 | numerical values of E in R13: 0.0039, 0.0031, 0.0023 | `constructor_R_NR4_v2.md`, Section 3; the same remark was made by the blind reader |
| 4 | reason why the polynomials may be integrated term by term | `constructor_R_NR3_v2.md` and `constructor_R_NR4_v2.md`, Section 4 |
| 5 | by-product: all s < 1.477 | `constructor_R_NR4_v2.md`, Section 4 |
| 6 | an md5 value in a delivery note | noted in `constructor_R_NR3_v2.md` |

## Files of Part III

| File | md5 | Content |
|---|---|---|
| `constructor_R_NR3_v2.md` | 8e42c1107ccae01daae15144ae091d74 | text R12 with the fixes |
| `constructor_R_NR3.md` | a5186590682af75760848758852e958d | text R12, audited version, unchanged |
| `constructor_R_NR4_v2.md` | fd87c735e4a39a6d096b00d29e6a3f88 | text R13 with the fixes |
| `constructor_R_NR4.md` | f7ca763dc054324124ef9b7be68fc8b2 | text R13, audited version, unchanged |
| `ERRATA_R12.md` | 6b4554bd631368d4eea129d3960f7405 | remark of the constructor |
| `MAIN_READY_R12.txt` | 229930811ef1da2b53aba6466923d64c | delivery note |
| `MAIN_READY_R13.txt` | a722b075295f0342f81976e1ab3832d0 | delivery note |
| `blind_statements_R12.md` | 42fd636b64b05f032db391a07463f343 | statements (D1) to (D3) as given to the blind reader |
| `blind_statements_R13.md` | 41ef5886ec07e5a184097d238977cd8f | statements (F1) to (F3) as given to the blind reader |
| `audit_hostile_R1213.md` | db434159595d7263016ab9715b2aeefd | hostile audit; programs `code_audit_R1213/` |
| `blind_reconstruction_R1213.md` | be3c8e043fd0576f9702b8e76ee6c764 | blind reconstruction; programs `code_blind_R1213/` |
| `code_R_certificate/certE_1400_1430.txt` | 469b984735bae8f92e7efd799912b7c2 | **certificate** for s in [1.40, 1.43] |
| `code_R_certificate/certE_1430_1450.txt` | 7981d8a79c502d6a9dcfe75d6aafa892 | **certificate** for s in [1.4295, 1.4505] |
| `code_R_certificate/certK_1450_1471.txt` | d0aac04c4eb96bb4e096b5dcb58d30ef | **certificate** for s in [1.45, 1.471] |
| `code_R_certificate/verify_E.cpp` | 5617f2a731372678cbcbd69c30381869 | program of the constructor for R12; logs `logE_*.txt` |
| `code_R_certificate/verify_E2.cpp` | d7555dc227940a4225f03ab3b9523c2a | program of the constructor for R13; logs `logK_0.txt`, `logK_1.txt` |
| `code_audit_R1213/indep_E.cpp` | b488344941fea394c4dd38ab5fbf7de8 | program of the auditor |
| `code_blind_R1213/cert12.cpp` | 8280f9802bea9dab2e6eed189a99412a | program of the blind reader (with `ival.h`, `gen12.py`, `growth12.py`) |

The complete lists of the boxes of the blind reader (0.7 MB) and the programs that found the certificates are not copied.

## Times (PT, 30 December 2026)

Text R12 ready: 13:11, text R13: 13:35. Hostile audit: 14:42 to 15:33. Blind reconstruction: 14:43 to 16:11. Integration: from 16:15.

**Independence.** The hostile auditor and the blind reader are those of Parts I and II; both wrote new programs for this part. The idea of the integrated criterion and of the mode is due to constructor S3, the texts and certificates to constructor R. The integrator is a third reader. All checks were made by automated readers.

## Known and new

The tools are standard: completing squares, Bessel's inequality for the eigenfunctions of the extension operator on a half-sphere, null Lagrangians. New, as far as we can tell, is their combination: an integrated instead of a pointwise certificate for the kernel of Part I, with one mode and a multiplier that vanishes on the boundary.

## Status

N052 and N047: `partial`, unchanged. The paper `reflectionless-middle-range` (final) contains the range s ≤ 7/5 and slightly beyond; Part III is not in a paper yet.

## Recorded (Part III)

30 December 2026, 18:23 PT. Published at 16:29 PT in commit e88dbf5b8; the runs of the integrator were added in commit 3280fa74d (18:12 PT). Entered at 16:33 PT: `problems.yaml` (N052, N047), `catalog/openness/B_riesz.md` (P092-Q2, P118-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N052 and N047 stay **partial**; no count changed.

## Note on a numerical table in `constructor_H_check_R10.md` (31 December 2026, 16:12 PT)

Section 4(b) of this file (30 December, 09:47 PT) has a table for kernels with one weight and one function H and charges on ℝ³. Its margins are +0.12 to +0.19 at s = 1.5 and +0.008 at s = 1.55, and it concludes that one potential reaches about s = 1.55 at most. **These values are too large near s = 1.5; the positivity ends near s = 1.5.** The functions in that computation come only up to the distance e^(−4.5) to the point x, and the error decreases only like the inverse of the logarithmic range near x. Another constructor found this at 11:42 PT on the same day. When the behaviour at x was treated exactly, the margins for one weight were:

- about 0 at s = 1.5: −0.0008, where s = 7/5 has +0.0060, for one choice of the exponents, and a tenth of the margin at s = 7/5 for another choice (charges on ℝ³, 12:29 and 12:57 PT);
- +0.0024 at s = 1.49 and about −0.001 at s = 1.5 with another program, for the class of certificates of R13 (one mode, 13:07 PT).

All these numbers are from computations in floating point, and the later ones are only in the working log of the constructors, which is not in this repository. No theorem and no proof uses them; what is proved ends slightly above s = 1.471 (Part III). The paper `reflectionless-middle-range` had "about 1.55" in a remark in Section 1.6, because the second paper audit relied on this table; now it has "about 1.5" again, as in its first draft.
