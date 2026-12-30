Curated by Paata Ivanisvili

# STATUS: "On two distances between centres of a convex body in every dimension", version 1.0

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 12:02 PT: dated note.** Section 7.2, first question: the second term in the expansion of β_d is known (`paper/centres-circumcentre-high-dimensions`, Theorem 2). No theorem and no proof was changed; version number and status stay. `main.tex` md5 21326f0e4a87c9f60d9b915177cae96c (before: 7c8953d66d9b182a96c5341d95fd9b10), `main.pdf` 16 pages.

Version 1.0, 30 December 2026, 05:22 PT. Problem N121 (stays PARTIAL), dimensions d ≥ 3: the pairs Steiner point, incentre and boundary centroid, circumcentre; sizes: circumradius and diameter.

| | |
|---|---|
| Pages | 16, 15 references |
| `main.tex` | md5 `7c8953d66d9b182a96c5341d95fd9b10` |
| `main.pdf` | md5 `1395a79ec36b47840bb1aa64bd7d1278` (contains a time stamp) |
| `main.tex` of version 0.1, the object of both audits | md5 `ff4240fe5f7b2bd0ad9c0fcb5cd930c2` |
| `AUDIT_paper_1.md` | md5 `1faaccb64fb10df57b9986c3ce4a5047`; 3 minor and 4 cosmetic corrections; programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `09ff79022a31e9832421495f9a687c90`; 5 minor and 3 cosmetic corrections; programs in `code_audit2/` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again and found all statements, proofs and constants correct as printed.

## Fixes of the paper audits (version 0.1 to version 1.0)
A1 = audit 1, A2 = audit 2. Exact old and new texts: `REVISIONS.md`.

| no. | source | class | place (page of version 1.0) | change |
|---|---|---|---|---|
| 1 | A1.7, A2 optional 8 | cosmetic | title page (p. 1) | fixed date and version |
| 2 | A2 optional 5 | optional | abstract (p. 1) | for d <= 7 the constants for s and i are in a companion paper |
| 3 | A1.1a, A2.5a | minor | abstract (p. 1) | Theorem 4 gives properties, not a description, of the extremal bodies |
| 4 | A2 optional 4 | optional (credit) | Section 1.2, after (1.2) (p. 1) | conjecture of Durocher for m = 3 |
| 5 | A1 optional 1 | optional | Section 1.2, after Theorem 1 (p. 2) | the dimensions are named |
| 6 | A2.3a | minor (credit) | Section 1.2, last paragraph (p. 2) | McMullen's theorem for the mean width |
| 7 | A2.7a | cosmetic | Section 1.3, before (1.3) (p. 2) | reference for the uniqueness of c_n |
| 8 | A2.7b | cosmetic | Section 1.3, after (1.4) (p. 2) | reference for the asymptotics of c_n |
| 9 | A1.2a, A2.2a | minor | Section 1.3, after (1.4) (p. 2) | the value of Delta_3 needs a rigorous computation; where it is used |
| 10 | A2.4, A2 optional 2 | minor (credit) | Section 1.3, after Theorem 2 (p. 2) | the limits were known from [High]; the mean width (sheet, Table 2) |
| 11 | A1 optional 2, A2 optional 6 | optional | Section 1.3, after Theorem 3 (p. 3) | Jung's theorem: reference and the bound that follows with Theorem 2 |
| 12 | A1.1b, A2.5b | minor | Section 1.3, before Theorem 4 (p. 3) | the same as in the abstract |
| 13 | A1.4, A2.6 | cosmetic | remark at the end of Section 2 (p. 9) | the sentence is about d >= 8; Lemma 2.7; new name of the program |
| 14 | A2.1b | minor (credit) | after Lemma 3.1 (p. 9) | a forerunner in [Five] |
| 15 | A2 optional 7 | optional (credit) | proof of Lemma 3.2 (p. 9) | the integrated formula is in [Five] |
| 16 | A2 optional 1 | optional | end of Section 4.1 (p. 10) | what the proof uses; balls with their centre in K |
| 17 | A2.1a | minor (credit) | Section 5, first lines (p. 11) | the plan of the proof is that of [Five, Section 8] |
| 18 | A1.2b, A2.2b | minor | Section 5.3 (p. 14) | references for Delta_{d-1} = c_{d-1}/2 |
| 19 | A1.5 | cosmetic | remark at the end of Section 6 (p. 15) | points of U in P_0: by continuity |
| 20 | A1.3 | minor | Section 7.1 (p. 15) | the program for the row "best value found" |
| 21 | A1.6, A2.8 | cosmetic | table in Section 7.1 (p. 16) | 5/6 and 6/7 were rounded up |
| 22 | A2 optional 6 | optional | references (p. 16) | new entry for Jung's theorem |
| 23 | A1.2c, A2.2c | minor | references, [N121] (p. 16) | folder with the proof of Delta_3 = c_3/2 |
| 24 | A2.3b | minor (credit) | references (p. 16) | new entry for McMullen's theorem |

**Not applied:** A2, optional 3 (the second term β_d = 1−1/d−((9/8)^(1/3)+o(1))d^(−4/3)). It is a new theorem with its own proof; it has passed a hostile audit and a blind reconstruction, but the paper with it would need a new paper audit.

**Read again in the PDF after the changes:** pages 1 to 4 and 8 to 16. The text of pages 5 to 7 has not changed.

## Results, sources and checks

| Result | Source of the proof in the paper | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1 (s, i; R and diameter; new: d ≥ 8) | blind reader's proof, by hand (`targets/centres-steiner-incentre-all-dimensions/blind_reconstruction.md`, c926fc11d8ed141abf26203eb0c4cc66); the first proof is in `constructor_A.md` there | first proof VALID | PROVED, level 1 | VALID, VALID |
| Theorem 2, lower bound and existence | both sources; "attained" by Lemma 3.2 (new short proof) | VALID | PROVED, level 1 | VALID, VALID |
| Theorem 2, upper bound d/(d+1) | constructor's second text, Theorem 5 (`EX/n121_BO2_audit_version.md`, 9a4303f6282060001a975897736a12bc) | VALID (`EX/n121_T67_BO2_audit_hostile.md`, 05:19 PT) | PROVED, level 1 (`EX/n121_T67_BO2_blind_reconstruction.md`, Claim 5) | VALID, VALID |
| Theorem 3 (b, o; diameter) | blind reader's vector field, simplified (Proposition 5.1); (c) both sources | VALID | PROVED, level 1 | VALID, VALID |
| Theorem 4 (extremal bodies) | (a), (b): constructor's identity (6.2) and estimates; (c): blind reader | VALID | PROVED, level 1 | VALID, VALID |

Theorems 2 to 4: `targets/centres-boundary-circumcentre/` (`constructor_A.md`, b837fbd374aa1eab6beca6daab2be2e1; `audit_hostile.md`, 82cd8898491835493e5c67d3ca0bbb5d; `blind_reconstruction.md`, 55385d002e00db2e26bec0f8b7401b79). The texts that only the integrator had read in version 0.1 (Lemma 3.2, Proposition 5.1, Remark 4.1, the remark in Section 6) were derived again by both paper auditors.

**Quoted from other papers.** `paper/centres-higher-dimensions` (version 1.0, final; both paper audits changed no theorem and no number of a theorem): Theorems 4, 5(a), 5(b), 6, 6(c), proof of Lemma 8.1, Table 2, Section 1.4. `paper/centres-of-convex-bodies` (final): Theorems 2, 4, Lemmas 2.3, 8.2, 8.4(b), (2.6), Sections 6.1, 8, 10. `paper/centres-planar-table` (final): Theorem 1. Sheet N121: Δ_3 = ½c_3 (`targets/centroid-circumcentre-diameter/`, with a rigorous computation); used only for Theorem 3(c), d = 4.

Not opened by either auditor: [CFG], [Sch], [Ste], [Sco], [DK]; of [Dut] only the abstract. The merger added [Jung] and [McM]; their data were compared with the DOI records.
