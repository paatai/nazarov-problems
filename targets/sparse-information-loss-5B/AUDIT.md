Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-5B` (N028, part 5B: different weights for the m functions; 29 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: "How much information will be lost on this way?", in the setting of Theorem 17.1 there: weights w_1, …, w_m, v = Πw_i^{p/p_i}, the joint characteristic [w⃗], norms L^{p_1}(w_1)×…×L^{p_m}(w_m) → L^p(v), p > 1. The readers of the status panels (`catalog/recheck/panel_10.md`, `panel_12.md`) had named this case as missing (M3).

## Verdict (29 December 2026, 23:23 PT): all claims have passed the hostile audit and the blind reconstruction. Status of N028: solved, by the vote of a panel (3:0), see the last section

p_min, p_max = the smallest and the largest of p′, p_1, …, p_m; N_1 = largest norm of R_1^{(1)}, …, R_1^{(m)}, N_2 = largest norm of all components R_j^{(i)} of the m-linear Riesz transforms.

1. **One direction (N_1), n ≥ 2, all p > 1.** The best exponent of [w⃗] is 1/(mp+min(p−1, p/max p_i)), attained. The best power of N_1 is 1+1/m, up to a logarithm in the upper bound. For m = 2, p = 2, p_1 = p_2 = 4: 2/9 (one weight: 1/5).
2. **All components (N_2), m ≥ 3, p_min ≤ 2** (so for all p ≥ 2). The best exponent is 1/(p(m+2−2/p_min)), that is 1/(mp+2) for p ≥ 2.
3. **All components, m = 2, n = 1.** The best exponent is 1/(pψ_2), ψ_2 = 4−2/p_min or min(1+p_min, 3+2/p_max). *The upper bound (Claim 7) has two different proofs; the blind reconstruction uses another auxiliary function and its own programs.*
4. **Without exact exponent:** all components for m = 2, n ≥ 2 (for p ≥ 2 between 1/(2p+2) and 1/(2p+2p/max p_i)), and for m ≥ 3, p_min > 2.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_B.md` | d783d3b0ce14e9d7b3d3c949bb4fdaab | audited text |
| `audit_hostile_B.md` (= `EX/n028_B_audit_hostile.md`) | 6f1f4076236b09a3fbf8d61d6d6a7ee0 | hostile audit, final 20:25 PT; programs in `EX/n028_B_audit_code/` |
| `blind_statements_B.md` | d97889322b0c2437ebedf3d614ee7989 | statements given to the blind reader |
| `blind_reconstruction_B.md` (= `EX/n028_B_blind_reconstruction.md`) | e23309664b7edd93103208079a0a87dd | level 1, finished 23:06 PT; all claims proved; programs in `n028_B_blind_code/` |

## Verdicts, claim by claim

| Claim | paper | hostile audit | blind reconstruction | integrator |
|---|---|---|---|---|
| 1: ‖A‖ ≤ C[w⃗]^{γ_1}N_1 | Theorem 1(a) | VALID | PROVED | correct |
| 2: sharpness, n ≥ 2 | Theorem 1(c) | VALID | PROVED | correct |
| 3: power 1+1/m; [w⃗] ≤ CN_1^{p(m+1)/m} | Theorem 1(b), (d) | VALID, with (log)² | PROVED, with one logarithm | correct, one logarithm |
| 4: upper bound against N_2 | Theorem 2(a) | VALID WITH FIXES (issue 3), with (log)^m | PROVED, with one logarithm | correct, one logarithm |
| 5: sharpness, p_min ≤ 2 | Theorem 2(b) | VALID | PROVED | correct |
| 6: examples, p_min > 2 | Theorem 2(c) | VALID | PROVED | correct |
| 7: m = 2, n = 1 | Theorem 3 | VALID, with (log)², (log)³ | PROVED, with one logarithm in both inequalities; computer-assisted for one auxiliary function | correct, one logarithm |
| 8: maximal function | not in the paper | VALID WITH FIXES (issue 1) | PROVED, even with ∫_Q on the right side | replaced, see below |
| Consequences (a), (b) | Corollary 4 | VALID | confirmed for Λ > 1 | correct |
| Consequence (c) | Corollary 4 | VALID | confirmed for Λ > 1 | correct |

**The integrator made the hostile audit himself.** So the last column is not an independent third reading. The paper auditors should be readers who have not worked on part B.

## Issues of the hostile audit and where they are carried out

Paper: `paper/sparse-information-loss-different-weights/main.tex`.

| Issue | Where |
|---|---|
| 1. Remark 6.2 (Claim 8): circular choice of the constants | The remark is not in the paper. The companion paper `paper/multilinear-llogl` proves more (Corollary 2 there) by the method of the blind reader of part A2; see Remark 6.6 of the paper |
| 2. One false sentence in 5.4 of the constructor ("the factor t^{−1/4} is enough") | omitted; it was not used |
| 3. γ ≤ min(ς/100, 1/(16M)) in the case (β) | (5.1) |
| 4. Credits: Cao; Kakaroumpas–Nieraeth; Meskhi | Section 1.4; sheet, Section 2 |
| 5. "for n ≥ 2" after Theorem 1 | the sentence after Theorem 1; Section 6 begins with the case n = 1 |
| 6. End of 6.4: superfluous case distinction | end of Section 6.4 |
| 7. (C1)–(C3) are proved with interval arithmetic | Appendix A; programs in `paper/…/code/`, run again on 29 December, 21:02 PT |
| Blind reader: the exponents need Λ > 1 | Corollary 4; sheet, Theorems 11 and 13 (corrected 21:09 PT) |

## Which proof was taken for each step

| Step (section of the paper) | Taken from | Remark |
|---|---|---|
| Sections 2 to 4, 5.1, 5.4, 6.1 to 6.3, 7.1, 7.2 | constructor | The blind reader's proofs of Claims 1 to 4 are longer (levels, bad cubes, tight cubes) |
| **One logarithm** in Theorems 1(b), 2(a), 3 (Sections 3.1, 3.3, 3.7, 5.2, 5.3, 6.4) | idea of the blind reader (his Lemma 13), text by the integrator | Families that differ only in the generation are not estimated one by one. Their union is one family with the Carleson constant C log(e+K), and this constant enters only once. In Theorem 1(b) all levels are treated together; this gives the power 1/2+1/m ≤ 1 of the logarithm |
| Corollary 4, Section 7.3 | integrator | splitting for 1 < Λ < 2 |
| Appendix A | hostile audit | interval arithmetic |

**The change to one logarithm**, in the form printed in the paper, was not part of the hostile audit. Both paper auditors read it and found it correct. The *statement* with one logarithm is confirmed by the blind reconstruction for Theorems 1(b), 2(a) and 3. The exponents do not depend on this.

**Material that was not used.** The blind reader has one family of examples for Claims 5 and 6 together (his Proposition 14, for every division of the m+1 functions into "core" and "peaks"). It would replace Propositions 5.4 and 7.1. The audited examples were kept, because their text is checked line by line.

## Known and new; citations

Known before: that all components bounded implies the sparse operators bounded, without exponents (Cao, arXiv:2610.35364, Theorem 1.4); lower bounds of the norm by averages of the weights (Lerner–Ombrosi–Pérez–Torres–Trujillo-González, Meskhi, Kakaroumpas–Nieraeth); the case of one weight (`paper/sparse-information-loss-multilinear`); the constructions of the examples (Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry, for m = 1). New as far as we can tell: all exponents for different weights, the notion of spread functions with the induction, the logarithmic inequality for the adjoint fields. The search was short (29 December); a paper auditor should repeat it.

**Not claimed anywhere:** an exact exponent in the cases of item 4; that the logarithms are necessary; anything for p ≤ 1 or for matrix weights.

## Sheet

`problems/N028-*/problem.tex`: first page, Theorem 13 with an outline, credits, open list. The marks for the state of the checks are explained in `SHEET_READY.txt`.

Recorded 29 December 2026, 21:30 PT, by the integrator. Changed after the end of the blind reconstruction (29 December 2026, 23:06 PT): the verdict, item 3, row 7, the row "Consequence (c)", the md5 and the paragraph on one logarithm.

## Status panel, 29 December 2026: "solved", 3:0

| Reader | Vote | If Claim 7 failed | Report | md5 |
|---|---|---|---|---|
| A | solved, about 65:35 | still solved, about 55:45 | `catalog/recheck/panel_N028_A.md` | 1e01a0443e9a97135f7003761995b511 |
| B | solved, about 70:30 | no change named | `catalog/recheck/panel_N028_B.md` | 58e53703dd78326fa109e83590a7391a |
| C | solved, about 65:35 | still solved, about 60:40 | `catalog/recheck/panel_N028_C.md` | 6effb9f6cb89ee09dda6fa63f190c61e |

No reader opened the reports of the other two. All three say that they were not fully independent: they knew from earlier work, or from `SHEET_READY.txt`, what older panels had named as missing.

**Reasons.** The source has one open-ended question about an amount; it names no operator, no family and no measure. For all operators together nothing is lost. In the setting of the source (different weights, p > 1) the amount is exact for one natural family in all cases, and for the other one with exceptions.

**The strongest objection, named by all three.** m = 2, n ≥ 2, different weights, all components is the most usual bilinear case, and the exponent is not known (between 1/6 and 1/5 for p = 2, p_1 = p_2 = 4). Theorem 17.1 of the source also allows p ≤ 1.

**The six earlier votes were "partial".**

| Earlier votes | What was missing | Now |
|---|---|---|
| panels 1 to 3, 22 December | results for m ≥ 2: by which power of the characteristic can sparse operators be worse than given operators | removed for p > 1, with the exceptions on the sheet |
| panel 10, 29 December | different weights, for one natural family | removed (Theorem 13(a) of the sheet) |
| panel 11 | the exponent for one family and one weight, all m | removed, for both families |
| panel 12 | the same, and different weights for all components | the first part is removed; the second for m ≥ 3, p ≥ 2, **not** for m = 2, n ≥ 2 |

**What would change the votes:** an error in Theorem 13(a) or in Theorem 11 of the sheet; a text of the authors that asks for the comparison with all Riesz components.

**Conditions of the readers and where they are met on the sheet:** list in `SHEET_READY.txt`.

## Continuation (30 December 2026)

The second and third part of constructor B (all components, p_min > 2: the exponent for all m ≥ 5 and in part for m = 3, 4; the best power of the norm) are in `targets/sparse-information-loss-6`; paper: `paper/sparse-information-loss-different-weights-2`. Constructor B found no error in `constructor_B.md`; the computer part of Lemma 14 was verified by him once more with interval arithmetic (`constructor_B_errata.md` there).

31 December 2026, 05:27 PT: N028 is **partial** again (it was "solved" from 29 to 31 December). No theorem of this folder changes. Two new readers applied the strict rule of 30 December, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`): the question on the sheet names classes that are not covered, above all the most usual bilinear case (all components together, different weights, m = 2, n ≥ 2), and also target exponents p ≤ 1, weak-type and endpoint bounds, and matrix weights.
