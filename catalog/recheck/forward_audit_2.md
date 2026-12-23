Curated by Paata Ivanisvili

# Forward audit 2: N049, N056, N157, N159

22 December 2026, 15:26 PT to 15:38 PT (final). The doubt on N159 was reported at 15:35 PT. Rules: forward audit of the problems counted as "solved here". Nothing was changed. Exact old and new texts: `/tmp/coord/forward/2.md` (15 replacements, tested on copies: each old text occurs once, the sheets and scripts build).

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction | Own attack | Text changes |
|---|---|---|---|---|---|
| N049 (own work, see below) | **KEEP, TEXT** | Yes in the setting of the source (test functions on dyadic cubes): every pair (p,q), every d | `local-tb-unbuffered`: audits A, B VALID; blind A (level 1, positive half), B and C (level 2, counterexample) VALID | Positive half derived again completely, endpoint included; for the counterexample the exponent balance, the order of the constants and the moment step. No contradiction | Title: "on dyadic cubes" (T-N049); optional E1-E3 |
| N056 | **KEEP, TEXT** | Yes: every d, every non-integer s in (1,d) | `homogeneous-kernels-all-pairs`: audit A VALID; blind A VALID (level 1, own complete proof) | All five steps of the proof derived again; the vertex identity (1) and inequality (4) tested on random triangles. No gap | Two outdated ranges in `our_status` (C1, C2) |
| N157 | **KEEP, TEXT** | Yes, but only together with unrefereed preprints of others | `radial-multipliers-decoupling`: audits A1, A, B VALID; blind A (level 2) VALID for the parts that are new here (Theorems U, G) | Reduction from one annulus to all radial symbols derived again; Sections 7 and 8 of the source read: its restriction on p enters only through Proposition 6.1. No gap | Dependence and credit at the front (B1, B2, title) |
| N159 | **DOUBT (the label, not the theorem)** | Yes, but only together with unrefereed preprints of others | Audits A1, A, B, d3_A, d3_B, d3_C VALID. Blind reconstruction only for part (b), and there only for d = 3 and for d >= 4, p < 2(d+1)/(d+3). **None for part (a), d >= 3, and none for part (b), d >= 4, p >= 2(d+1)/(d+3)** | Part (a) derived again line by line from the local smoothing estimate: correct, given that estimate. Exponents checked for d = 2,...,7 | Sheet, `our_status`, title (A1-A3, T-N159); definition of "solved" (D1, D2) |

## N159
1. **Reason for the doubt.** `REPORT.md` and `README.md` say that a result counts only if the hostile audit *and* a blind reconstruction passed. For the two parts named in the table there was none (`AUDIT.md` of the target, Verdict I), and I found no later one. These parts have a hostile audit, a third reading, and two paper auditors for the proofs in the paper.
2. The end of `our_status` says this. The sheet does not: it says twice "passed hostile audit and blind reconstruction", and later "checked by two readers".
3. **Ways out:** (i) keep "solved" and state the exception (A1-A3, D1, D2); (ii) a blind reconstruction of the missing range, whose main missing link is Proposition 4.2 of `constructor_B.md` (the reconstructions for d = 3 and p >= 4/3 take it over, too); (iii) "partial" until then. I recommend (i) now and (ii) later. By the same record this concerns N160 and N219 too.
4. **What rests on unrefereed preprints of others:** for d >= 3 and p >= 2(d+1)/(d+3) both parts (the 2026 manuscript on local smoothing; for (b) also arXiv:2611.07085); for d = 2 part (b), for all p (X. Lai). Sheet and `our_status` say it clearly; the title only says "in part".
5. Quotation compared with arXiv:1001.2789, p. 3: exact. Part (a) for all d was claimed on 14 December 2026 by D. Goel on the same basis; the sheet says so.

## N157
1. Quotations compared with arXiv:0902.0943, pp. 2-3: exact. Both questions are covered for all d >= 2 and 1 < p < 2d/(d+1).
2. **What is due to others:** both questions for d = 2, and the question on annuli for d >= 3 (X. Lai, two unrefereed preprints). New here: general radial symbols for d >= 3, and a proof from refereed theorems for d >= 3, p < 2(d+1)/(d+3). `our_status` says this; the title does not (T-N157).
3. **What rests on unrefereed preprints:** d = 2, all p; d >= 3, p >= 2(d+1)/(d+3). Said on the sheet and in `our_status`. But `REPORT.md` prints only the first 260 characters of `our_status`, and they do not contain it (B1). The head of the sheet does not name the preprint on annuli among the texts used (B2).
4. "Passed hostile audit and blind reconstruction" is right for what is new here. The proofs of the preprints were read completely by at least two readers each, as the project policy of 21 December requires.

## N056
1. Quotation compared with arXiv:1604.02014, p. 3: exact. The question is the intermediate problem on all homogeneous operators, not the conjecture on the Riesz transform alone (N041, partial). The sheet keeps them apart.
2. The theorem is stronger than the question: finitely many kernels, no uniformity. For integers s the statement is false, and the sheet says so.
3. Outdated in `our_status`: "d <= 51", "min(s, d-s) <= 13" and "d >= 52, s > 13, d-s > 13". N041 and the sheet have 57, 14 and 58, 14, 14.
4. The proof in the paper for s < 3 has one check; the sheet says so. The recorded proof does not use it.

## N049
1. **Own work:** this morning I corrected citation labels on the sheet and was second reader of the proof for all cubes with max(p,q) >= 2. Somebody else should look at this entry too.
2. Quotation compared with arXiv:1206.0907v2, p. 2: exact. The newest version of arXiv:2610.40135 still calls the full unbuffered range open.
3. The title says "exactly if ..., with counterexamples beyond" without "dyadic". For test functions on all cubes the negative half is recorded only for p, q < 2. So the title claims more than is counted (T-N049).
4. Not covered, and said clearly: the same test functions for all truncations, and antisymmetric kernels.
5. "Checked only once" (all cubes, max(p,q) >= 2) is outdated since 07:52 PT: two readers, no independent reconstruction (E1-E3, optional, because the second reader is me).

## For the final report
- N157, N159, N160 and N219 should be named as solved with a part of the range resting on unrefereed preprints of others. D2 contains such a sentence.
- State of these preprints today: arXiv:2611.07085 (v1) and the exposition arXiv:2611.30274 (v2) are not withdrawn. According to `deep_check_N158_B.md`, a survey of 4 November 2026 (arXiv:2611.05154) still treats the local smoothing conjecture as open, because the proof is not yet refereed. If an error is found there, N157 and N159 fall back to partial.
- Tests: the numerical tests of this audit are evidence only. No new priority search was made, because all four sheets have entries from December 2026.
