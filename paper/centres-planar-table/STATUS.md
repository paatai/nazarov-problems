Curated by Paata Ivanisvili

# STATUS: paper/centres-planar-table

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Seven sharp inequalities for the centres of a planar convex body". Version 1.0, final text of 30 December 2026, 01:34 PT. Problem N121 (F. Nazarov, D. Ryabogin, V. Yaskin, arXiv:2305.15646, concluding remarks). The paper proves the seven constants that were missing in the plane for five centres and four sizes; dimensions d >= 3 are not treated. Targets: `targets/centres-planar-table`, `targets/centres-table-complete`, `targets/centres-planar-mean-width`.

| | |
|---|---|
| Pages | 29 (audited draft: 28), 14 references, `amsart` |
| `main.tex` | md5 `35afe17528c76cbd3c3b7fd851ef607b` (audited draft 0.1: `7abeeb824f7698493f627af46b1044e7`) |
| `main.pdf` | md5 `253ea0c6bb86efd7d2a3cd74b89b2e39` |
| Audit 1 | `AUDIT_paper_1.md`, md5 `34cbda0531331372cddef3e65a65a2bd`: ACCEPT WITH FIXES (0 fatal, 0 major; paper: 3 minor, 2 cosmetic; sheet: 1 minor, 1 cosmetic); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `f4628e2d3b471c85af297610977774c2`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 3 cosmetic); programs in `code_audit2/` |
| Changes | `code_audit1/merge_fixes.py` (all replacements), `code_audit1/merged_fixes.diff`, `REVISIONS.md` |

Both auditors derived every proof again and read and ran every program; neither of them opened the report of the other one (on the common scratch directory see "Programs of the audits"). No theorem, lemma or proof was wrong. Merged by paper auditor 1.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no undefined references, no overfull or underfull boxes. All 108 labels have the same numbers as in the draft.

## Fixes (numbers of the issues in the two reports)

| Place | Audit 1 | Audit 2 | What was done |
|---|---|---|---|
| Date | 5 | 5 | "Version 1.0, 30 December 2026"; the overfull box on page 1 is gone |
| Abstract | 2 | – | the pieces of the boundary for each of the three pairs; for s, b there is no arc of the circumscribed circle |
| 1.1 | 1 | 2 | Nazarov, Ryabogin and Yaskin also treat the perimeter (text of audit 2) |
| 1.4 | 1 | 2 | first row of Table 1: the entry for the mean width is their bound by L/12 (text of audit 2; the reason for R from audit 1) |
| 1.4 | – | 4 | Eggleston prints 0.2140..., his equation gives 0.21393... |
| 6.3, (R0) | – | 1 | half-widths 10^-15 and \|pi m - 0.26349020013107\| <= 9*10^-15; so all digits of C_* in Theorem 3 are proved |
| 7.2, 7.3, 7.4 | 3 | – | the numbers 983, 29, 2097, 19386 count also what was divided further; the final cover for (R6) has 10388 boxes |
| 7.4 | – | 3 | a box that is left out may reach over S = 0.05 or 0.3 by less than 10^-14 |
| 7.5 | 4 | – | the number of the stored test (polygon with 8000 vertices) |
| `code/` | optional 5 | 1, optional | `cert_N121_centroid.py`: `rad` = 1e-15, new output; README: this change, and the numbers of the comments against those of the paper |
| Sheet N121 | 6, 7 | Section 3 | not in this folder; exact texts in `CHANGES.md` of the merge |

## Checked at the merge

- The changed program proves all parts again: C_* = 0.26349020013107 +/- 8.87e-15. By quadrature with 34 digits (floating point): C_* = 0.263490200131073378, G_* = 0.426656871440339122, tau_* = 0.123859202697953259, gamma_* = -0.049996191101952345.
- `code_audit1/boxes_count.cpp` (copy of the certificate for (R6) with counters): 10388 boxes accepted, 8998 divided, 0 failures; smallest half-width in S 3.1e-4. A box that is left out reaches over S = 0.3 by at most 5.1e-15 and never over S = 0.05; no box that begins at such an end was left out because of the set that ends there.
- Every changed place was read again in the PDF, together with pages 2 and 22. The other neighbouring pages (4, 24, 26, 29) were looked at for the layout only; their text did not change. The texts of the old and of the new PDF were compared by a program: only the listed places differ.

## Programs of the audits (tests in floating point; no proof depends on them)

- `code_audit1/`: programs of audit 1 and of the merge. All were run again at the merge (`outputs.txt`, `boxes_count_output.txt`).
- `code_audit2/`: the five test programs that Section 5 of the report of audit 2 describes. The report names no folder; they were taken at the merge from the scratch directory of that audit, two comment lines were added at the top, and they were run again (`outputs.txt`).
- Both paper audits were made on the same machine, and both auditors kept their copies and test programs in the same scratch directory. Auditor 1 noticed this only at the merge, and opened none of the files of auditor 2 during the audit. The paper and its programs in that directory were identical with the audited files.

## Not applied (optional suggestions, each in one report only)

- Audit 1: explanatory lines on (4.15) and on the elimination of k' in Lemma 5.1; a link for [Egg]; nine numbered equations are never cited (the numbers were to stay). A program for the searches mentioned in Section 7.5 is `code_audit1/search_hulls.cpp`.
- Audit 2: a remark on the two values of k at t = 0.372, q = q_2 in Section 5.7(b); the text already allows either.

## Sources that no paper auditor opened

[CFG], [Sco], [Lin], [Kra], [Moo], [Sch], [Joh]; of [Dut] only the abstract, of [Egg] the first page. Data of all references with a DOI agree with the registry. The paper proves what it needs of [Lin]; of the others it uses the classical facts (Q1)-(Q4) and Krawczyk's test. Both auditors opened [NRY], [MRTY] (at least the abstract), and of [Five] and [Iva] the statements that are quoted.

## Older record

- Version 0.1 (draft), 29 December 2026, 23:47 PT, 28 pages, `main.tex` md5 `7abeeb824f7698493f627af46b1044e7`: the object of both audits.
- Sources: Sections 3 and 4 from `targets/centres-planar-table/constructor_A.md` (md5 b8d7128b98626fb8b7d65180260ec578; audit 1 VALID WITH FIXES, blind reconstruction); Sections 5 and 6 from `targets/centres-table-complete/PLANE_1.md`, Parts B and A (md5 d6e70995600d6f2d70e639b883dd6bd7; audit 2 VALID). The corrections I1 to I3 of audit 1 of the target were already in the draft.
- New in the draft, and therefore audited here for the first time: the proof of Lemma 4.3 (from `constructor_A_part3.md`, Lemma III.6, md5 0c9a12d6804c5a9901a43ffc6a1856a6, and `errata.md`, item 3) and parts of Lemma 5.1 (monotonicity of t, V' = m t', the interval [1.2, pi/2)). Both paper auditors: VALID.
- Second proofs of Theorems 2(b) and 3 by other methods: `constructor_A_part3.md` and `targets/centres-planar-mean-width/constructor_1.md`; they are only mentioned in the paper.
- Notation: k_R, k_w, C_w, phi_w, C_w' are k4, k3, C3, phi6, C6 of `constructor_A.md`; gamma is the function g of `PLANE_1.md`, script R its rho(s), rho its number q in Lemma A4; the arc and the rest are D and D^c (there D and U).
