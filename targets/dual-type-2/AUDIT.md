Curated by Paata Ivanisvili

# AUDIT — target `dual-type-2` (problems N141, N142; finite-dimensional question FD-Q3), 30 December 2026, PT

**Verdict: VERIFIED. All statements passed the hostile audit and the blind reconstruction (level 1). FD-Q3 for all bodies, N141 and N142 stay OPEN; both labels stay `partial`.** (This version replaces the one of 11:33 PT, in which the second half of the blind check was pending.)

## Statements

X is a Banach space, x_j in X* satisfy Bessel's inequality (B) and the dual condition (D) with constant c. h_K is the dual norm of a body K in the Euclidean unit ball of R^m; tau is a type 2 constant.

| Text (`constructor_A.md`) | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| Theorem 1 (a) | finite systems, shifts z_j: bound 6724 tau c^-4 if span{x_j} has type 2; L(K) <= 6724 tau(h_K) d(K)^-4 | VALID | PROVED, constant 145 (144 for L(K)) |
| Theorem 1 (b) | countable systems, solution in X: bound 9000 tau c^-4 if X* has type 2 | VALID | PROVED, constant 145 |
| Theorem 2 | matrices with diagonal >= 1, l^2 bound, weights and shifts | VALID, NOT NEW: K. Ball 1991, Theorem 8 | PROVED; the reader names Ball's paper as the source of the idea |
| Theorem 3 | operator l_2^n -> X_0 with diagonal >= 1 and norm <= 4 tau/c_1^2 | VALID | PROVED, by the quadratic form of Theorem 1 |
| Corollary 4 | h_K an L^p norm, p >= 2: factor p^(1/2); 2N points: factor (2 ln 2N)^(1/2) | VALID | PROVED |
| Theorem 5 (a), (b) | maps with bounded influences | VALID | PROVED; in (b) even 2/Gamma in place of 1/(6 Gamma) |
| Theorem 6 | one coordinate at a time | VALID | PROVED, **in a stronger form**, see below |
| Lemma 7 | ordering lemma | VALID | PROVED |
| Section 3.5, Remark 4 | the hypothesis of Theorem 3 is needed | VALID; stronger form in the report | PROVED with other functions (Walsh), L(K) <= 18 and norm >= (m/2)^(1/2) |
| Lemma 1 | Gaussian lower bound from (B), (D) | VALID | proved again, constant c^2/6 |
| Section 5 | conditional statements, numerical claims | conditional statements VALID; numerical claims not checked | not given to the reader |

**Not proved, and not claimed:** FD-Q3 for all K, also for d(K) close to 1; N141; N142; the statements (T), (S_n), (E_n) of Section 5.

## The stronger form of Theorem 6 (credit: blind reconstruction)

*Let lambda_j(sigma) > 0 for all vectors sigma of n signs and 1 <= j <= n. There are t(sigma) in [0,1], with maximum 1, such that for every j the maximum of t(sigma) lambda_j(sigma) over the sigma with sigma_j = 1 is equal to the maximum over the sigma with sigma_j = -1.* Call it g_j. For given s and j choose sigma with sigma_j = s_j at which this maximum is attained; the point mass t(sigma) at sigma has all properties in Theorem 6, with g_j independent of s and with the constant 1 in place of 3.

The statement and its proof (ten lines: 0 is in the convex hull of the vectors (sigma_j lambda_j(sigma)^p)_j; then p tends to infinity) are due to the blind reader, `blind_reconstruction_2.md`, Section 8. The constructor's proof with Farkas' lemma and the lemma of Knaster, Kuratowski and Mazurkiewicz is correct, but it is not needed any more. The integrator has read the new proof line by line and tested the statement (`code/check_balance.py`, 960 random systems). The hostile auditor has not seen it. It is elementary, and novelty is not claimed. The reader also points out what it does **not** give: one measure for all j at the same time.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | deddb21b62b8fc313f2fab22ea63ea19 | text with dated notes |
| `blind_statements_1.md` | a2a189ca6ab3c7b7c98cdce2311116a4 | statements for the blind reader, first file |
| `blind_statements_2.md` | 736cf5b5fa113bf96fe4c3ce95c825e6 | the same, second file |
| `blind_statements_all.md` | 236c9f4ada4cb030ea3f299810efb21b | all statements, written by the constructor |
| `audit_hostile.md` | c7dd6bb88218c1e854705ef4f1e923ca | hostile audit |
| `blind_reconstruction_1.md` | 400dcd11f57e0e3d7736529358acf2b2 | blind reconstruction, Statements 1, 4, 5 |
| `blind_reconstruction_2.md` | 4cc12faec583146a4cbbfd7f9b131992 | blind reconstruction, Statements 2, 3, 6, 7, 8 |
| `remarks_other_line.md` | df1952342b04a805df2dfbe46872749f | two statements of another constructor, not audited |
| `log.md` | 0a8ba9a70b2a2db29b70a9ba6797290f | log of the constructor, state of 10:56 PT |
| `MAIN_READY.txt` | 367dac8c757b8a256194a4adea1e3f9e | note of the constructor |
| `code/check_balance.py` | 5f7f3be3edc104f78424e16e7fdde095 | test of the stronger form of Theorem 6, by the integrator, with output |
| `code/check_single.py` | 882ec65b9fd59bd72a5e61f869264f03 | linear programs for Theorem 6, by the integrator, with output |
| `code/check_E4.py` | 9b383b47f8106749807966ce6682a661 | exact check for `remarks_other_line.md`, with output |

Without the thirteen notes in brackets `constructor_A.md` has exactly the audited md5 e2b7a8e85b697c944818a349c427f1d8.

## Times (PT)

Text frozen 10:19. Hostile audit 10:37 to 10:54. Blind reconstruction: first file (Statements 1, 4, 5) 10:44 to 11:00; second file (Statements 2, 3, 6, 7, 8) finished 11:42. Integration, first part, from 11:00; second part from 12:00.

## Fixes of the hostile audit, and where they were carried out

| Issue | Content | Where |
|---|---|---|
| 1 (credit) | Theorem 2 is Theorem 8 of K. Ball (Invent. Math. 104, 1991) in another normalisation. The idea to pass to infinite systems with uniformly small tails is in his Section 3 | notes in `constructor_A.md`; paper, Remark 6.1 and end of Section 4; sheet N141, credits. The integrator has read the theorem in the source |
| 2 (comparison) | W. B. Johnson's remark has the hypothesis type 2 of X, not of X* | note; paper, Section 1.3; sheet N141, credits. The sentence on this remark that was already on the sheet is correct |
| 3 (open remark closed) | nonreflexive spaces of type 2 do not embed into L^1(nu;E), E a UMD space | note; paper, Remark 1.1 (with a shorter proof by Rosenthal's lemma) |
| 4 (addition) | complex scalars | note; paper, Section 5.2; sheets |
| 5 (wording, stronger example) | no ellipsoid in CK, C < m^(1/2)/4, contains solutions for all a | note; paper, Proposition 5; sheet N141, (xxv) |
| 6 (cosmetic) | which norm is an L^p norm; reference for p <= 2; KKM lemma; criterion (xiv); numerical statements | notes; sheet N141, credits. The numerical statements are not in the paper |

**Two more corrections.** (1) Section 5 of the text says that numerical experiments support the statement (E_n) with the ratio 1/2. Another constructor found an exact certificate that (E_4) is false. See `remarks_other_line.md`; the integrator ran the program. (E_n) was only used in a conditional statement, and nothing on the sheets or in the paper depends on it. (2) The integrator wrote on sheet N141, in the draft paper and in the record texts that "not all bodies" with the dual condition contain ellipsoids as in the theorem. This is false as it stands: Theorem 3(a) of the paper holds for every K, because tau(h_K) is finite. True is that the constant cannot be independent of the dimension. Found by the first paper auditor. Corrected on the sheet and in the yaml entry with this version; the paper is corrected in version 1.1, `INTEGRATION.md` by two notes.

## Sheets

N141: items (xxv) (type 2), (xxvi) (bounded influences) and (xxvii) (the stronger form of Theorem 6, with its proof), header, open part, credits. N142: type 2 in item (xii), the remark on operators into a Hilbert space in item (vii), header, profile of a counterexample.

## Paper

`paper/coefficient-problem-type-2` (version 1.1, 11 pages, final: two independent paper audits, merged on 30 December 2026). It is a new paper, because all other papers on N141 and N142 are final. For Theorem 1 it takes the proof of the blind reader, which is much shorter: one positive quadratic form in place of a linear operator, so that Bang's lemma for symmetric matrices is enough. Theorem 3 follows from the same form (Remark 6.1). The stronger form of Theorem 6 is Proposition 7.1; it was added at the merge of the paper audits and was checked by the merger, one of the two paper auditors.

**Differences from the audited text.** (1) *Infinite systems:* Theorem 1 of the paper assumes only that the closed span Z of the x_j has type 2, not all of X*. The proof (Proposition 4.1) is by the integrator, from ideas of both reports. Both paper auditors have derived it again and found no gap. For z_j = 0 the statement also follows from the form on Z and from the criterion in the final paper `coefficient-problem-u` (Proposition 5.2). (2) The constant is 72 in place of 144, by the Cauchy-Schwarz inequality in the last step. (3) Corollary 2 (equivalence with the existence of an operator into a Hilbert space) and Theorem 3(a) (ellipsoids) are the form of the result that the hostile auditor recommended; the wording is by the integrator. (4) Theorem 6 of the paper is Theorem 5 of the text, with the constant 2/Gamma of the blind reader in (b) and the constant 1/(1+r) of the second paper auditor in (a), in place of e^(-r); the merger has checked this proof.

**Independence.** The hostile report states that no other report on this target was read; the blind report states that only the files with the statements were read. The integrator wrote none of the three texts. All checks were made by automated readers, not by human referees.

## Known and new

Known: Theorem 2 (Ball); Lemma 1 (sheet N141, (xiii)); the bound of order p^2 in Corollary 4(a); the quadratic form without its last property (Tomczak-Jaegermann, Banach-Mazur distances and finite-dimensional operator ideals, Theorem 12.2, and the minimax theorem); under the same hypothesis a solution on a set of indices of proportional size (Schechtman, Tomczak-Jaegermann, Vershynin 2003, remark after Theorem 7; Rudelson, Vershynin, Ann. of Math. 164 (2006), Theorem 1.5). Tools: Gaussian averages, duality, minimax, Bang's choice of signs. New as far as we can tell: Theorems 1, 3 and 5, Corollary 4. For Theorem 6 novelty is not claimed. The only literature search before the paper audits is a short one by the hostile auditor; he recommends to ask a specialist for operator ideals before novelty is claimed.

## Status

N141 `partial`, N142 `partial`, both unchanged. Next step for FD-Q3: bodies that contain no good ellipsoids and are not covered by the martingale criterion.

## Recorded

30 December 2026, 11:33 PT. First part (package `integration/n142T2`) published in commit bbf0e40f6, with the draft paper `coefficient-problem-type-2`. Entered (11:41 PT): `problems.yaml` (N141, N142), `catalog/openness/E1_uncertainty.md` (P014-Q3, P014-Q4), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N141 and N142 stay **partial**, literature status STILL OPEN; no count changed.

30 December 2026. Second part (package `integration/n142T2b`): verdicts of the second blind file, item (xxvii) of sheet N141, one corrected sentence in item (xxv), one reference on sheet N142, and the files that were held back during the blind check. Published in commit 2d8209651 (12:12 PT). Entered (12:20 PT): `problems.yaml` (N141, one sentence), `catalog/openness/E1_uncertainty.md` (P014-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in the final papers `coefficient-problem-martingales` and `coefficient-problem-finite-subsystems`. No label and no count changed.

30 December 2026, 13:19 PT, commit eeb3652b5: the paper is final (version 1.1, two independent paper audits). Entered (14:07 PT): this file (six places), `catalog/openness/E1_uncertainty.md` (P014-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. No label and no count changed.
