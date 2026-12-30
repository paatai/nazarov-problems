Curated by Paata Ivanisvili

# Status of the paper "Reflectionless measures with and without symmetry" (problem N060)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).** Version 1.1, Wednesday 30 December 2026, 03:38 PT. 25 pages, 21 references. md5 of main.tex: f1ab0dcbd25d5dba015811e58c5b3fcd. Base: version 1 (commit 896aada30), md5 4b4a66f6d194510c1899e9e903b394da. No theorem and no number of a statement or formula changed.

| Report | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` (A1), programs in `code_audit1/` | fd8df53394df73257c2167b68c5be18e | ACCEPT WITH FIXES: no fatal, no major, 3 minor |
| `AUDIT_paper_2.md` (A2), program in `code_audit2/` | 55bc0b3cf1a1f6eac3578be17a49d9ca | ACCEPT WITH FIXES: no fatal, no major, 5 minor |

Both auditors derived every proof again and found no error in a proof.

**Content.** Theorem 1.1, Corollary 1.2, Proposition 1.3: the rotation-invariant reflectionless measures for the s-Riesz transform, d-1 < s < d, are described by their ordered masses (existence and uniqueness for every mass structure), concentric spheres, structure. Theorem 1.4: all reflectionless measures that are invariant under a connected Lie group of isometries with an orbit of dimension d-1. Proposition 1.5, Theorem 1.7: reflectionless measures are the critical points of a renormalized energy; its local minimizers. Theorem 1.8, Corollary 1.9: an infinite-dimensional family without a one-parameter symmetry group, for every d >= 2 and s. Theorem 1.10: equal layers in every dimension.

## Necessary fixes (all applied; all minor)

| No. | Source | Place | What |
|---|---|---|---|
| 1 | A1-F1, A2-1 | Section 1.5 | [RP, Theorem N] was quoted in the wrong direction (known: one ratio of the masses for each ratio of the radii). The converse is now stated as a consequence of Theorem 1.1, with the one-line proof of A1 |
| 2 | A2-2 | Section 9.1, definition of a layered measure | missing hypothesis: k times the A^1-norm of h_j is below 1/4 (needed for Lemma 9.2; it holds in all applications) |
| 3 | A1-F2, A2-3 | Section 1.5, references | the paper of Balague, Carrillo, Laurent and Raoul treats one shell; finitely many shells: new reference [2] |
| 4 | A2-4 | Remark 11.2 | the growth condition concerns the field minus its value on the support |
| 5 | A2-5 | after Theorem 1.8 | the ordered masses determine the measure within each class of Theorem 1.4 (the masses 1, 1, 1, ... occur in every class) |
| 6 | A1-F3 | Remark 11.1 | the plane layers with periodic masses were missing in the list |

## Optional items (applied)

| No. | Source | Place | What |
|---|---|---|---|
| 7 | A1-O1, A2-O2 | proof of Theorem 1.10 | direct proof (Poisson summation) of E' > 0, E(0+) < 0, E -> infinity; so Theorem 1.10 no longer depends on the companion paper [UL]. Complete proof in A1, checked in A2 (Section 3.6, item 4) |
| 8 | A1-O2, A2-O4 | Theorem 1.8(a) | "depend smoothly", as the proof gives |
| 9 | A1-O3 | Section 1.5 | the growth hypothesis in the theorem of Caffarelli, Ros-Oton and Serra; the version in [RP, Section 25] needs only that the gradient is o(\|x\|). Other wording than in A1, see below |
| 10 | A1-O4 | proof of Theorem 1.7 | Lemma 8.2 is cited where it is used |
| 11 | A1-O5, A2-O7 | proof of Lemma 7.2 | Somigliana named for d = 3 |
| 12 | A1-O6 | after Theorem 1.1 | remark: a density of the non-atomic part is known on the line and not proved for spheres |
| 13, 14 | A1-O7, A1-O8 | Section 8.3, Corollary 1.9(b) | exact places in Landkof (Theorem 1.7) and Hurewicz-Wallman (Chapter IV, Section 6) |
| 15 | A2-O1 | heading of Section 6.1 | three hyperref warnings removed |
| 16 | A2-O3 | after Corollary 1.9 | "By the next theorem" |
| 17 | A2-O6 | Section 1.5 | the class of functions (even in each variable, invariant under permutations) is also used by Minlend, Niang and Thiam |
| 18 | A2-O9 | Section 1.1 | meaning of "without symmetry" (no one-parameter group; periods remain) |

**Not applied.** A2-O5 (new letters for the matrix operator and the function G(r) in Section 10.3): many formulas would change, and there is no real ambiguity.

**Correction of report A1.** Items O3 and S5 of A1 say that only the bound o(\|x\|) for the gradient is known, so that the theorem of Caffarelli, Ros-Oton and Serra cannot be applied directly. This is true for the proof in the paper. But `constructor_R5.md`, Lemma 2 (audited, VALID; read again by the merger), proves a gain of a power, and then the theorem applies. Paper and sheet have a wording that agrees with this.

## Theorem 1.10

It came from the blind report of R6 and had no audit before. Both paper auditors derived it line by line: VALID. A2 also tested it numerically for d = 3 (`code_audit2/`; run again by the merger with the same result): for s = 2.5, alpha = 0.05 the field of the solution with modes up to degree 5 is below 3.1e-5 on the test points, against 0.13 for the first approximation.

## Older records

**Sources.** `targets/reflectionless-full-description/`: constructor_R4.md (a2c97d027b4c5a5d956940824666e199), constructor_R5.md (ea428db85449c7676fc1723ee3f844bb), constructor_R6.md (ceb2faf494c19aaf58192eca61a0ed0b), their hostile audits, and the blind reports blind_reconstruction_R4.md, _R5.md, _R6.md. Which proof comes from which source is listed in AUDIT.md there, part 2.

**Quoted from other papers of this project:** `reflectionless-mass-structures`, Theorem 1.3 and Corollary 1.4 (only for the class (P) in Theorem 1.4); `reflectionless-products`, Theorem I and Lemmas 25.2, 25.4-25.6 (only in Section 8), Theorem CF (only in Remark 11.2), Theorem N (only in Section 1.5); `reflectionless-undulated-layers`: one argument of its Section 6 (Corollary 1.9(a)); Proposition 4.2(ii) is quoted for Theorem 1.10, but proved again here.

**Version 1** (30 December 2026, 02:44 PT, 24 pages, draft). Every step was derived again while writing, and the whole text was read critically once more after that; four small clarifications were made. The author of the draft wrote the hostile audits of R2 and R6; for R4 and R5 he is an independent reader. The list of eleven places that an auditor should attack first is in the history of this file (commit 896aada30); both auditors went through all of them.
