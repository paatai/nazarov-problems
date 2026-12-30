Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending
Version 1, 30 December 2026, 05:33 PT, 40 pages. main.tex md5 65763f46494e2c04dd938d8aff08fa38, main.pdf md5 696d9acfd2e02d07a773665b003aab6b.

*Positive measures with vanishing Cauchy transform and folded combs.* Complete proofs of Theorem 1 of sheet N054 (version 3, stage 3) for all finite positive measures: atoms allowed, supports not compact. The case without atoms and with compact support (target -5) is Corollary 1.9.

## Sources

| text | md5 |
|---|---|
| targets/cauchy-transform-zero-7: constructor_A2.md, constructor_B2.md, constructor_D.md | ff61f9b9b6411789c191d271bcf1a484, f9da7d660322b42edbf0425f57e7d20a, 11e95874bd33d9cf2157cc1e9907804d |
| targets/cauchy-transform-zero-5: constructor_A.md, constructor_B_existence.md, constructor_C.md | see AUDIT.md there |
| the hostile audits and the blind reconstructions of both targets | see the two AUDIT.md |

## Which proof is printed, and who has read it

The mathematics of every theorem has one hostile audit and one blind reconstruction (AUDIT.md of -5 and -7). *The text of this paper has been read by nobody but its writer.* All corrections marked "paper" in the two AUDIT.md are carried out.

| section | from | new in this text, not read by anybody |
|---|---|---|
| 1.8, Lemma 1.12 | constructor A of -5, (Q4), with fix A-G1 | wording |
| 2 | A2, Lemma 0 | form of (a): the bound depends on the charge in a disc |
| 3.1 to 3.5 | A2, Sections 2 and 3; Proposition 3.6: blind reader of B | Lemma 3.1; Lemma 3.9 as a separate lemma for every system of lines |
| 3.6 | D, Section 6, in the form of the hostile audit of D (one crossing lemma) | wording |
| 4 | A2, Section 3, with fixes A-1, A-2 | steps (iv), (v) of Proposition 4.4: Lemma 3.9 is applied to both systems of lines |
| 5 | blind reader of B, 4.2, 4.3; B2, Section 2; constructor A, 4.4, 4.5 | *Lemma 5.1 as one lemma with bounds on classes only; it is used in Sections 6 and 8* |
| 6, 7 | constructor A, Sections 3 to 5; A2, Section 4, with A-3 to A-5 | (C3) to (C5) come from Section 3.6 and not from the lines of the approximating measures |
| 8 | B2, Section 1; blind reader of B, 3.1 to 3.4, 4.1; B2, Section 2 | random points with folded atoms; Lemma 8.4 (normalization) uses Lemma 2.1 in place of Green functions |
| 9 | constructor B, Sections 5 and 6; B2, 3.3; last step: hostile audit of B, 7.4 | wording |
| 10 | D, Section 1; blind reader of D, Sections 4, 6, 8 | proof of Corollary 1.9 |
| 11 | blind reader of D, Section 10 | (E4) at atoms by Lemma 2.1(b) |
| 12.1, 12.2 | B2, Sections 4, 5; blind reader of B2, 3.1 to 3.3, 6 | the formula for c_j by a power series |
| 12.3 | D, Section 5, with fix D-4 | wording |

Not in the paper: Theorem E(c), (d) (energy) and Theorem F(c) to (e) of B2.

## Points to attack

1. Lemma 5.1: means over parts of classes; the passage to the limit in (E2) with changing classes.
2. Lemma 3.9 and its use for a second system of lines in Proposition 4.4 (v).
3. Proposition 3.10: the statement on crossing, and the limit t to s.
4. Section 6: Lemma 6.2 (no alternation) with atoms; Lemma 6.3, (T0); Lemma 6.4, one subsequence for all levels.
5. Lemma 7.1(b) and Lemma 7.3(c).
6. Lemma 8.1 with remark (R); Lemma 8.3; the end condition for points outside of the atoms in Section 8.4.
7. Proposition 9.4, Step 3 (no finite pole).
8. Section 10.3, Step 2; Section 11, (E2) and (E4).

## What it quotes from this project

Structure of the solutions (pv-cauchy-structure, Theorem 2; for positive measures Tolsa), points of zero density (cauchy-pv-zero-density, Theorem 1), one example without atoms (pv-cauchy-gluing, Theorem 1.3, draft), and for measures on a line part (C)(b) of the sheet.
