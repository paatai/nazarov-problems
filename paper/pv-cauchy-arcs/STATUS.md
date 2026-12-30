Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-arcs, version 2.1 (problem N054)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied). This holds for both parts: the text of version 1.1 had two paper audits, and the new Sections 1.7, 8 and 9 had two more.

**Version 2.1, dated note (13:13 PT, 30 December 2026): a credit is added; the paper stays FINAL.** In the passage on the credit for the continua of minimal capacity there is a dated note and four references (Grötzsch 1930; Lavrentiev 1930, 1934; Stahl 2012). No theorem, proof or number of a statement changed. The new sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `578cf2d2885440c424ec7019db822a76` (before: `894fbdec9652892838055e111d17f845`), `main.pdf` md5 `4917c77d7346c963ada683541fe0a0b5` (changes with every build), 28 pages.

"Positive measures on finite unions of arcs with vanishing Cauchy transform". **Version 2.1**, 30 December 2026, 05:12 PT, 28 pages, amsart, 29 references, one figure. Target: `targets/cauchy-transform-zero-4`, with the supplement.

| file | md5 |
|---|---|
| main.tex | 894fbdec9652892838055e111d17f845 |
| main.pdf | 38b6b62c5f7b776738efb174cdfb46a3 (contains a time stamp) |
| AUDIT_paper_v2_1.md (A1) | ffb64e4c456ddfdfabfe3ce2e81de9ee |
| AUDIT_paper_v2_2.md (A2) | 85368a942a6973195f701740ed8dd6e5 |
| AUDIT_paper_1.md, AUDIT_paper_2.md (version 1) | 53537282a46e187ec49792a855c20181, 70ecb230589b8088d2852b54c6b2e0f6 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes. No number of a section, statement or equation changed from version 2 to version 2.1.

## Why an addition and not a new paper

The supplement uses all of Section 7 (symmetry, lines, comb, Lemma 7.4) and completes the subject of the paper: Theorem 1.5 describes the solutions that fill finite unions of arcs, Theorem 1.12 those that are only carried by them. A separate paper would repeat about six pages.

## What is new since version 1.1, and who has read it

| paper | target | printed proof | read by |
|---|---|---|---|
| Section 1.7: Definition 1.11, Theorem 1.12 | Theorem 10 of `constructor_supplement.md` | constructor; statement and uniqueness in (a) corrected after `blind_reconstruction_3.md`, Remark U and Section 4, Step A | hostile audit 2 (VALID WITH FIXES G1 to G3), blind reader 3 (own proof, level 1), integrator, A1, A2 |
| Lemma 8.1 (one-sided condition and density) | Lemma S1 | constructor; first lines of the proof by A1 | hostile audit 2, blind reader 3 (own proof), integrator, A1, A2 (A2 before change 7) |
| Section 8.2, "Uniqueness" | Theorem 10(a) | integrator, with the idea of blind reader 3 | integrator, A1, A2: both auditors checked every sentence and call it correct |
| Section 8.3 | Theorem 10(b) | constructor, with G2, G3 | as Theorem 1.12 |
| Corollary 1.13, Section 9 | Corollary 11 | constructor | hostile audit 2 (VALID), blind reader 3 (own proof), integrator, A1, A2 |

The author of A1 is also the author of hostile audit 2.

## Result of the two audits of version 2

No fatal and no major issue in either report. Fixes, with the numbers of `REVISIONS.md`:

| no. | content | A1 | A2 |
|---|---|---|---|
| 1 | Theorem 1.12(b): ν is the image of ν_T under z ↦ az+b | V1 | 1 |
| 2 | last sentence of Section 1.1 was too general | V3 | 2 |
| 6 | Section 1.9: two special cases of Theorem 1.12 are not new | V5 | – |
| 7 | Lemma 8.1 needs h > −∞ on a dense set; proof of the continuity of v | V2 | – |
| 11 | Section 8.2, existence: the lines end in the support or at critical points | V4 | – |
| 13 | Section 8.2, uniqueness, tip: no critical point between x and p | checked, no change asked | 3 |
| 3, 10, 12, 14 | cosmetic | V6, V7, V8 | 5, 4 |
| 4, 9 | small improvements that both reports propose | O4, Section 3.1 | O2, O3 |
| 8 | exact place [LV, Theorem 2]; read by the merger, too | – | O1 |
| 5, 15 | one sentence and one reference on the general text | task of the merger | |

**Where the reports differ.** A2 calls Lemma 8.1 valid as printed; A1 is right that its first statement is false if h = −∞ on an interval (then v jumps at one point), so the hypothesis was added. A1 found the case of a tip complete; A2 is right that one reason was not printed, so it was added. For the last sentence of Section 1.1 and for change 10 the texts of A2 were taken, because they are clearer; the reasons are in `REVISIONS.md`.

**Not applied** (optional, each in one report only): A1-O1, a simpler form of Theorem 1.12(a) in which the lines are followed only until they reach E (the sheet has this form, and it is correct, too). It would change the statement that both auditors have read, and with changes 11 and 13 the printed proofs are complete. A1-O2, O3, O5 (a letter, a further example, a second figure).

## The correction in Theorem 1.12(a) (record of version 2)

In the first text, and still after fix G1 of the hostile audit, the property "a line that ends on e at the distance t ends at the level H_e(t) + u_0" was asked for 0 < t < l_e only. Then the uniqueness is false: blind reader 3 has a decorated tree T and another one T*, in which a folded edge is longer by a gap at its end, such that ν_T has all these properties for T*, too, although ν_T and ν_{T*} are different. The property is now asked for t in [0, l_e], with the levels of the ends for t = 0 and t = l_e. The proof has a new step (no folded edge has a piece without charge at one of its ends). Existence, part (b) and the corollary are not affected.

## Known limits

Solutions with infinitely many gaps on analytic arcs that meet are not described; for given arcs with dim N(E) ≥ 2 there is no test (Section 1.8). For all positive solutions with compact support see Theorem 1 of the sheet N054 (`targets/cauchy-transform-zero-5`) and `paper/pv-cauchy-gluing`. Neither auditor opened the book [Ran]; Theorem 3.8.3 is quoted in other articles in the form that is used here.

The records of version 1.1 (who read what, sources, literature) are in `STATUS_v1.1.md`; all changes are in `REVISIONS.md`.
