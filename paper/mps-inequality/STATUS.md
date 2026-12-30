Curated by Paata Ivanisvili

# STATUS — paper/mps-inequality

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 5.1 (29 December 2026, 18:21 PT): notes on the later paper only. The notes were corrected at 19:49 PT, see the last section of `REVISIONS.md`.** Nazarov's question has a negative answer (`paper/mps-critical-length-counterexample`, sheet N138, disproved). Changed: one sentence of the abstract, one new paragraph in the introduction and one in Section 9, one new reference; old and new text in `REVISIONS.md`. No theorem, proof, table, constant or number of a statement changed. 26 pages. `main.tex` md5 `363b00181d7625fabc54b77f09aad57a`, `main.pdf` md5 `21feb303079ac5410aa0f51d1050f181` (changes with every build). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes. The record below belongs to version 5; its remark that N138 stays partial is outdated.

- **Version 5**, 22 December 2026, 14:03 PT. 25 pages. Problem N138, which stays partial.
- **Title:** "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical length".
- **Version 5 changes only the passages on the open cases and the bibliography entry [Iv2]** (eight places; old and new texts in `REVISIONS.md`, "Version 5"). They had become outdated by Theorems E and F of the sheet, which are Theorems 1.9 and 1.11 of version 2 of `paper/mps-critical-length`. Question 9.2 is answered; Question 9.4(a) is answered for every θ ≠ ½ for sets with λ_j − λ_1 ≤ Qj. No theorem, proof, table, constant or number is changed. The abstract is not changed.
- **Paper audits of version 5:** the two readings of version 2 of the other paper contain it: `paper/mps-critical-length/AUDIT_paper_v2_1.md` 2cdfea0e412024a4256d04c4449f0126 and `paper/mps-critical-length/AUDIT_paper_v2_2.md` a519f73d768aec1a6b4e018d4761638c (ACCEPT WITH FIXES, 0 fatal, 0 major, one minor issue each for this paper; both fixes are applied). Both compared the changed passages of the draft (`main.tex` 83ac6764f12f88e8e2d1ee71665c07bd) with the statements of version 2 of the other paper.
- Version 5 quotes **version 2** of `paper/mps-critical-length` ([Iv2]: Theorems 1.5, 1.7, 1.9, 1.11, Corollaries 1.2, 1.6, 1.10, 1.12, Question 10.2, Sections 6 and 10). All these numbers were compared with the final file.

| File | md5 |
|---|---|
| `main.tex` (995 lines) | b7797638290c2877de835fbae8b2bc02 |
| `main.pdf` (25 pages) | d9f34b2e302b869c6f83fbfbe73ef65f |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build.

Deviations from the audits: none.

---

## Record of version 4

- **Version 4**, 22 December 2026, 06:12 PT. 25 pages. Problem N138, which stays partial.
- **Title:** "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical length".
- **Paper audits of version 4:** they are part of the two audits of the second paper: `paper/mps-critical-length/AUDIT_paper_1.md` 69c41ade8110ce5230048da8600fff59 and `paper/mps-critical-length/AUDIT_paper_2.md` 5566bce3be4edf60b566bd80acedbe83. Both compared the changed passages of draft 1 of version 4 (`main.tex` 35b80a6d127817e308b3d769ad4b47c8) with the statements of the second paper. The fixes are listed in `REVISIONS.md`, "Version 4".
- Version 3 (`main.tex` md5 2295cd4fda7e8f4e21ef5a9d6232027d) had passed both paper audits (`AUDIT_paper_1_v3.md`, `AUDIT_paper_2_v3.md`). Its record and the records of versions 1 and 2 are in `STATUS_v1_to_v3.md` (the old `STATUS.md`).
- Version 4 corrects the passages that became outdated by the new results on N138. These results are in the second paper, `paper/mps-critical-length` (quoted as [Iv2]); the reasons for a second paper are given in its record of version 1 (now `STATUS_v1.md` there).
- **No theorem, proof, table or constant is changed**, and the numbering is the same (compared label by label), except that Section 1.7 and Question 9.6 are gone.

| File | md5 |
|---|---|
| `main.tex` (995 lines) | 619ac8a62f85a515aa32962bdaf48f16 |
| `main.pdf` (25 pages) | c85ea05e4b516204b75c2fae85ab85d4 |

Compilation as for version 3: no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build.

## Changes from version 3 to version 4

| Version 3, line | Change | Basis |
|---|---|---|
| 45 (abstract) | "remains open" only for general frequencies and coefficients; a sentence on the second paper; the abstract is shorter (same claims, fewer remarks on method and numerics) | [Iv2], Theorems 1.5, 1.7 |
| 68 (introduction) | "In general the question … is open"; two sentences on the second paper | the same |
| 92 (known results) | the exponent 15/2 can be replaced by 3 | [Iv2], Corollary 1.2 |
| 177 (after Proposition 1.1) | the example of a bound for C(1+δ) is now cδ³; before: cδ^{15/2} | [Iv2], Corollary 1.2 |
| 192 (after Theorem 1.2) | the order of L_N(1) is log N | [Iv2], Theorem 1.7 |
| 209–214 (Section 1.7, "Verification") | deleted; the current rules for papers do not allow it | — |
| 616, 787 (Remarks 6.10, 7.7) | reworded without reference to Section 1.7; mathematical content unchanged; reference to the shorter proof of Theorem D | [Iv2], Section 6 |
| 851, 919 (numerics) | "compatible both with C(1) > 0 and with C(1) = 0" replaced: configurations with almost constant argument cannot give C(1) = 0 | [Iv2], Theorem 1.7 |
| 933 (after Question 9.1) | a case in which the constant does not depend on the number of runs | [Iv2], Corollary 1.6 (a) |
| 939 (after Question 9.2) | positive if the arguments of the nonzero coefficients lie in a fixed arc of length less than π; open for general coefficients, also for shifts alternating between 0 and ½ | [Iv2], Theorem 1.7, Section 9 |
| 959 (after Question 9.4) | what is now covered in (a) and (b), and what remains | [Iv2], Theorem 1.5 |
| 967–971 (Question 9.6) | question removed; both parts are answered | [Iv2], Theorem 1.7 |
| 974 | acknowledgment in the form now required | — |
| bibliography | [Iv2] added | — |

**Present files (checked on 30 December 2026, 08:48 PT):** after the correction of the notes on 29 December 2026, 19:49 PT `main.tex` has the md5 5483bbb35e4d4a58fc19cf735a36f8e6, and `main.pdf` has 26 pages; a new build of this text gives the same PDF text. The md5 values above are those of the text before that change.
