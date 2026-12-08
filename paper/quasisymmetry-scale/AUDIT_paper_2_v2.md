# Paper audit 2 of version 2 — `paper/quasisymmetry-scale/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v2.md` not read).
Version audited: main.tex md5 8980155f1b81fc4c17b6fa508e216ef5 (1190 lines), main.pdf md5 62a9038816bc6bf38d777a3aa66d0d2a (28 pp.).
Version 1 for comparison: main.tex at commit 44ccab1 (identical to the FINAL commit f51d002; md5 027c8ed2…, 642 lines).
Scratch: `paper/quasisymmetry-scale/code_audit2_v2/`.

Status: IN PROGRESS (saved incrementally).

## 0. Reading log
- Read `targets/ROLES.md` (writing rule) first.
- Read main.tex in full (lines 1–1190); STATUS.md (version-2 section, items 1–10, fixes F1–F8); `AUDIT.md`;
  `constructor_B.md`; `audit_hostile_B.md` (§§1–5); `blind_reconstruction_B.md` (W1–W5); `blind_statements_B.md`.

## 1. Build, metadata, writing rule (checked)
- Fresh copy of main.tex in /tmp, four pdflatex passes: exit 0, no warnings, no undefined references, no over- or
  underfull boxes; 28 pages; 590405 bytes (same size as the committed PDF). `pdftotext -layout` of my build and of the
  committed main.pdf are byte-identical (only the creation date differs), so the PDF matches main.tex and STATUS.md.
- PDF metadata: Title as in the tex, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 50); `pdfauthor={Curated by Paata Ivanisvili}` (line 5);
  the PDF title page and running heads show "Curated by Paata Ivanisvili" in mixed case.
- The acknowledgment line (unnumbered subsection "Acknowledgments", tex line 1136) has exactly the required wording,
  is byte-identical to the version-1 line, and is the only mention of a company or software agent in main.tex and in the
  PDF text (scan for company/product names: none other; "Mathematica" hits are "Mathematical" in bibliography entries).

## 2. Version-1 material unchanged in substance (checked)
Script `code_audit2_v2/compare_v1_v2.py` compares each labelled environment of version 1 with version 2:
- identical: Theorems A, A′, Definition 3.1, Lemmas 3.3, 3.5, 3.8, Remarks 3.9, 3.10, Lemmas 4.1–4.3, Corollary 4.11,
  Remarks 4.13, 5.1, 5.2, Lemma 5.3, Remark 9.4 (v1 6.1), Proposition 10.8 (v1 7.2), Problems 1, 2 (v1 2, 3);
- identical after renaming I₀(2c) from A to I: Proposition 4.8, Proposition 10.1 (v1 7.1);
- Proposition 9.1, Lemma 9.3, Corollary 9.2 (v1 B, C, B′): statements identical, proofs identical (now placed directly
  after the statements; the letters were dropped);
- Remark 4.12: one sentence added at the end (the kinked constructions avoid the zonal term) — correct.
- v1 Problem 1 (radii K/n, K ≥ j_{0,1}) removed; it is answered by Corollary C. Correct.
- A sentence-level diff shows that every other version-1 sentence absent from version 2 lies in the abstract, §1, section
  headings, the v1 heuristics subsection, or the open-problem commentary, which version 2 rewrites.
