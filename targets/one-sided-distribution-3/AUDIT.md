Curated by Paata Ivanisvili

# AUDIT: target `one-sided-distribution-3` (problem N130; exceptional sets that meet few dyadic intervals, or have few pieces)

Written on 30 December 2026 by the integrator of `one-sided-distribution-5`, because Theorem I there uses Theorem 1 of this target. The two reports of 29 December 2026 were not in the repository before. All checks were made by automated readers (Grok Bot using Grok Build), not by human referees.

## State
| Statement of `constructor_A.md` (md5 71fa77f3ce79f9cbbd6a5868704b7949) | Hostile audit | Blind reconstruction, level 1 |
|---|---|---|
| Theorem 1: under J log(2+M) <= c_0 M and J ab log^2(2+M) <= c_0 M the function f has practically no mass in the box abs(x) <= c_1M/b, abs(xi) <= b. J counts the dyadic intervals that one exceptional set meets (T1), or it comes from the number of its pieces (T2) | **VALID** | **PROVED if J(1+log J)^3 <= log^2(2+M)**; for all J with J^2(1+log J)^3 ab <= c_0 M in place of the second condition. For larger J as stated: not proved, no objection |
| Theorem 2: question (c), if one exceptional set meets at most M^kappa dyadic intervals or has at most exp(M^kappa) pieces, kappa < delta := 1-1/p-1/q | **VALID** | PROVED for kappa < delta/2 |
| Corollary 3: question (a) up to log^3(ab), if one left tail is O(exp(-R^kappa)) | **VALID** | PROVED completely |

A second blind reader started and stopped without a result (nothing to report). Everything rests on Corollary B of N134 (`../semi-one-sided-7`, both checks passed).

**Where it is used.** Theorem B (first text) and Theorem I (second text) of `../one-sided-distribution-5`: there J <= 4 + 2 kappa log M. So the first line of the table applies, in the range in which both checks are complete. *(Later note, 30 December 2026, 15:50 PT: Theorem 1 is used for Theorems K, N, Q, T and Corollary M, too, always in a range in which its blind proof is complete. Theorem W of the seventh text there uses it for about M^{1/2} dyadic intervals. This is outside of the range of the blind proof. The exact statement is in Section 10.3 of `../one-sided-distribution-5/AUDIT.md`. 16:24 PT: it is used for Corollaries Z1, Z2, Y2, too, inside of the range of the blind proof, and for Theorem Y of the eighth text, with about M^{1/2} dyadic intervals; Section 11.6 there.)*

**Not on the sheet.** Theorem 2 and Corollary 3 are not items of the sheet N130; this decision of 29 December is not changed. What is missing is a blind proof of Theorem 1 for J(1+log J)^3 > log^2(2+M).

## Points of the hostile audit (none concerns a proof; NOT carried out in `constructor_A.md`)
1. To be fixed before the results are put on a sheet: in the header and in the proposed sheet text "exceptional set at the level e^{-M}" needs the bound on its measure, abs(E) <= K M^{1/p} or abs(Sigma) <= K M^{1/q}; without it the sentence is false. Theorem 2 itself is stated correctly.
2. Cosmetic (issues 2 to 7 of the report): "at most 2^J intervals" only for J >= loglog(3+M); two additions in Section 9; N134 is verified now; a sentence in "Proof in brief"; no programs in the folder.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 71fa77f3ce79f9cbbd6a5868704b7949 | the text (unchanged) |
| `blind_statements_A.md` | 88b35ace181c4e79800ab0a9dc8f76f6 | statements for the blind reader (unchanged) |
| `audit_hostile_A.md` | 706dfef4caf0f2019f170e1f57d949d1 | hostile audit, 29 December, from 7:21 PM PT (new here) |
| `blind_reconstruction_A.md` | 84591a168353df62ec1c65bca0297a36 | blind reconstruction, 29 December, 7:13-10:54 PM PT (new here) |
| `code_audit_A/` | - | seven programs of the auditor (evidence only) |
