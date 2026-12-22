Curated by Paata Ivanisvili

# STATUS — paper/mps-inequality

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Version 4**, 22 December 2026, 06:12 PT. 25 pages. Problem N138, which stays partial.
- **Title:** "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical length".
- **Paper audits of version 4:** they are part of the two audits of the second paper: `paper/mps-critical-length/AUDIT_paper_1.md` 69c41ade8110ce5230048da8600fff59 and `paper/mps-critical-length/AUDIT_paper_2.md` 5566bce3be4edf60b566bd80acedbe83. Both compared the changed passages of draft 1 of version 4 (`main.tex` 35b80a6d127817e308b3d769ad4b47c8) with the statements of the second paper. The fixes are listed in `REVISIONS.md`, "Version 4".
- Version 3 (`main.tex` md5 2295cd4fda7e8f4e21ef5a9d6232027d) had passed both paper audits (`AUDIT_paper_1_v3.md`, `AUDIT_paper_2_v3.md`). Its record and the records of versions 1 and 2 are in `STATUS_v1_to_v3.md` (the old `STATUS.md`).
- Version 4 corrects the passages that became outdated by the new results on N138. These results are in the second paper, `paper/mps-critical-length` (quoted as [Iv2]); the reasons for a second paper are given in its `STATUS.md`.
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
