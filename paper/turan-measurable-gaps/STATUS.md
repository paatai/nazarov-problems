Curated by Paata Ivanisvili

# STATUS: paper/turan-measurable-gaps (problem N129)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Section 6 called the case of two groups of about n/2 frequencies at a distance comparable with n/|I| open. It is settled for short groups (`paper/turan-constant-four-lists`, Theorem 1.2, with δ₀ = 1/r); more later results are on the sheet N129. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, first entry. 10 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

"Turán's lemma for measurable sets: frequencies without large gaps". **Version 1.1**, 30 December 2026, 1:00 AM PT, 10 pages, amsart, 14 references. Target: `targets/turan-measurable-all-ratios`.

| file | md5 |
|---|---|
| main.tex | f664f4ff7dcfc5335c607d658235e30b (before the note of 31 December 2026: f40a88bf20885836dae214f1cf9573ab; audited version 1: f8c1298b853955379442a32d41575718) |
| main.pdf | 638890ab9938a7c263e87781c357b626 (before the note of 31 December 2026: 4487a4aa0abd013ea68d71bc02c42c1a; contains a time stamp, changes with every build) |
| AUDIT_paper_1.md | 4c430a25d45cb8d229827545eab077b4: ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 1 minor, 1 cosmetic; sheet: 1 minor, 1 cosmetic); programs with outputs in `code_audit1/` |
| AUDIT_paper_2.md | 40f22d2e3ce60187a6763a2960560af9: ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 1 minor, 3 cosmetic; sheet: 1 minor); programs in `code_audit2/`, outputs from runs of the merger |

Both auditors read all proofs line by line and derived the main steps again, without knowledge of the other report. No statement and no constant was wrong. The fixes concern one credit, one false sentence in Section 1.3 that no proof uses, and wording. All 49 numbers of sections, statements and equations are unchanged. Merged by paper auditor 1, who has written no part of the paper.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## What is proved, and who has checked the printed proof

C = `constructor_C.md`, H = hostile audit, B = blind reconstruction, I = integrator (author of the text), P1, P2 = the two paper audits.

| statement | printed proof | checked by |
|---|---|---|
| Lemma 2.1, Corollary 2.2 | B; known, due to Voorhoeve (1979) except for part (a) of the corollary (Langer) | I, P1, P2 |
| Lemma 2.3 (case of equality) | B | I, P1, P2 |
| Lemma 3.1 | C, B | H, I, P1, P2 |
| Lemma 3.2 (Goluzin) | I (area method) | P1, P2: derived again, VALID |
| Lemma 3.3, Remark 3.4 | B | I, P1, P2 (H: proof of C) |
| Lemma 4.1, choice of the nodes | B | I, P1, P2 |
| Theorems 1.1, 1.2 | B | I, P1, P2 (H: proof of C) |
| Corollary 1.3 | C, B | H, I, P1, P2 |
| Theorem 1.4 (constant 21) | C | H, I, P1, P2. B has another proof with 200 in place of 21 |
| Remark 4.2 | H, shortened | I, P1, P2 |

## Points of the two paper audits

| item | place | what was done |
|---|---|---|
| audit 1, issue 1 (minor) | Section 1.3 "Zeros"; before Lemma 2.1; references | Lemma 2.1 and Corollary 2.2(b) are credited to Voorhoeve; the sentence that the known lower bounds do not depend on the gaps is deleted |
| audit 2, issue 1 (minor) | Section 1.3 "Univalent functions" | "besides the common zeros of u and v" |
| audit 1, issue 2 (cosmetic) | Lemma 3.2, proof | orientation of Γ; symmetry of F |
| audit 2, issue 2 (cosmetic) | Section 1.4 | "up to a real factor of known sign … in absolute value" |
| audit 2, issue 3 (cosmetic) | Section 5.4 | "increasing affine changes" |
| audit 2, issue 4 (cosmetic) | Section 1.2, before (1.2) | "Theorem 1.3 and its proof" |
| audit 1, option 1 = audit 2, O3 | Section 5.5 | Turán's lemma for intervals also follows from (1.2) |
| audit 1, option 2 | after Lemma 3.2 | the case of equality, with its reason |
| audit 1, option 3 | Remark 3.4 | what was tested: at most 7 frequencies, h(b−a) up to 3.14 (`code_audit1/signrule_large.py`, 10675 configurations) |
| audit 2, O1, O2 | Section 1.1 | symmetric lists need no factor; for products n need not be the number of terms |

Every point of both reports on the paper was taken over. Three points on which the reports differ were decided with a proof or at the source: see CHANGES.md of the merge, part 3. Points on the sheet N129: SHEET_N129.md of the merge.

**Not opened by the auditors:** Goluzin, Boole, Turán, Remez, Nazarov 1993, and the journal version of Voorhoeve (the preprint ZW 115/78 was read). No proof depends on them, except through the classical theorems of Descartes, Banach and Boole.

## Older records

Version 1 (30 December 2026, 00:17 PT, 10 pages, 13 references): the audited draft, commit 9e475d35b. Sources: `constructor_C.md` md5 cde07cbbd718a64d9069a11e55d4a11f; hostile audit 215f40f4c29378d16cdd5c0a6a8b9520; blind reconstruction e6e801dd27035ba2f774e5deb6889712. The integrator took part in none of these checks. Crossref data were compared for Carnicer–Mainar–Peña, Langer, Nehari, Troch and (audit 1) Voorhoeve. Interval check of the constant 21: `targets/turan-measurable-all-ratios/code_integration/const21.py`.
