# AUDIT_paper_2 — paper/sphere-skeletons (independent paper audit 2 of 2)

Status line: IN PROGRESS (interim save 2026-12-07 20:37 UTC; started 20:13 UTC). Audited version: `main.tex` md5 `5f52cbdcbf8932a19133e6c3e270a29b`, `main.pdf` 21 pages. The other paper audit was not read.

Sources used: `targets/ROLES.md`; `targets/sphere-skeletons/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, `code_A/out/*.json`); `paper/sphere-skeletons/STATUS.md`, `main.tex`, `main.pdf`, `code/`. Third-party sources were downloaded to `/tmp` only.

## Duty 6 — build and hygiene: PASS

- Three `pdflatex` passes in a scratch copy: exit code 0, no LaTeX, package or pdfTeX warnings, no overfull or underfull boxes, no undefined references or citations. 21 pages.
- The rebuilt PDF has the same extracted text as the committed `main.pdf` (the binary files differ only in dates and the document ID). `main.tex` md5 matches the one given in the task.
- PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders without capitalisation.
- "This work was done with Grok Bot and Cursor agents." is the only text of the Acknowledgments, directly before `\begin{thebibliography}`. No other company, lab, product or agent name occurs in `main.tex` or in the PDF text.
- Project papers are cited with the author "Curated by Paata Ivanisvili" and with the titles of `paper/gef-basins/main.tex` and `paper/skeleton-topology/main.tex`.

## Duty 5 — code and numerics (interim)

- `code/six_maps.py` rerun: output identical to `code/six_maps.txt` (two maps with M = 1, four with M = 2, six in total).
- `code/check_exact.py` rerun: in progress.
- Table 1 agrees with the constructor's run summaries in `targets/sphere-skeletons/code_A/out/u*.json` (histograms, numbers of samples, rejected counts 0, 0, 1, 1, 40, 63, no loop saddles). The second-program counts (80 theta graphs; 92 + 29 + 2 = 123 for N = 4; 25 of 203 flagged) and the best-M row agree with `audit_hostile.md` §3.
- Error found: §8 says "clustering produces more maxima". The constructor's clustered runs (`code_A/out/c3.json`, `c4.json`, `c5.json`) give M ≥ 2 in 1 of 10000, 113 of 10000 and 280 of 9999 accepted samples for N = 3, 4, 5, against 833 of 20000, 1786 of 20000 and 2104 of 15000 uniform samples. Clustering produces fewer maxima. See R4.

## Duty 1 — statements and proofs (interim summary; details to be added)

All theorems, propositions, lemmas and corollaries are within the verified list, Conjecture 3.1 (Lemma P) is stated as a conjecture, and Corollary 3.2 is stated as conditional on it. I checked every proof line by line. Fixes F1–F6 of `audit_hostile.md` and the nondegeneracy correction of `blind_reconstruction.md` are applied. No mathematical error found.

## Duty 2 — the 13 statements beyond the verified list (interim)

All 13 VALID on my independent check (details to be added), with optional wording changes O3–O8.

## Duty 3 — citations (interim)

Verified: NSV07 Question 12.6; HPZ21 §1.1 quotation (verbatim), Proposition 1, Theorem 4, Liouville-based proof; Sun15 Theorem 1.4; LSL15 Theorem 1.1; CGS18 Theorem 2 (equivalent to the stated criterion); Milnor Theorem 8.6 (Fatou); Diestel Lemma 4.2.2; bibliographic data of all journal articles against Crossref. Problems: LSL credit (R1), Hatcher Proposition 2B.1 does not contain the boundary clause of (P1) (R5), Diestel Theorem 4.2.9 is the connected case only (R6). Pending: CFL03 Remark 1, Mohar–Thomassen §3.2.

## Draft required changes (exact text to be finalised)

R1 (LSL credit), R2 (cross-reference), R3 (Platonic critical points are stagnation points, not equilibria), R4 (clustering), R5 (Hatcher), R6 (Diestel).
