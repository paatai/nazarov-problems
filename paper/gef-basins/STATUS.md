# Status — paper/gef-basins

- Result: Theorem A (a.s. no saddle connections; E S(a_0) = 8/3; Palm E deg = 8) and Theorem B (E N_z < 8/3 and Palm E M < 8,
  computer-assisted robust configurations certified uniformly over an ε-ball), answering NSV Question 12.3 negatively as stated
  (targets/gef-basins, verified: hostile audits VALID WITH FIXES + blind reconstructions VALID; AUDIT.md).
- Paper: main.tex / main.pdf (23 pp.), "Neighbouring basins of the gradient flow of the Gaussian entire function potential", author line
  "Curated by Paata Ivanisvili"; certification and Monte Carlo code in code/ (re-runs in code/revision_runs.txt).
- Paper audit 1: PASS WITH MINOR REVISIONS → re-review PASS WITH MINOR REVISIONS (one wording fix) → round 2 **PASS** (2026-12-06 05:35 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → re-review **PASS** (2026-12-06 05:35 PT).
- Status: **FINAL** (passed two independent paper audits).

## Version 1.2 (19:35 PT, 22 December 2026): sharper tail bounds; the paper stays FINAL

Two notes in Section 12.3 are revised: e^(−Cn^(7/5)) ≤ P(N_0 ≥ n) ≤ Ce^(−cn) and e^(−Cm) ≤ P(M ≥ m) ≤ Ce^(−cm) for the Palm probability (`paper/allocation-tails`, Theorems 2 and 1). New reference [Iva3].
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `93dc7ec9f0318aa5f22d61be7c6e0f90`, `main.pdf` md5 `85aa04fcbd2c70879f19fe913d6a4c90`, 23 pages.
The text before (commit 807d3bcb): `main.tex` md5 `7690eac9d0654f6b1f5bc9f6790182ca`, `main.pdf` md5 `8afa5cfddd284916940b37579f52f8e8`.

## Version 1.1 (2026-12-22 00:20 PT; three questions of the last section have been answered)

**Version 1.1 (five notes, five references).** The questions on loop saddles and on deg(m) − M(m) have been answered (sheet N068; `paper/skeleton-topology`, Corollary 1.12), and bounds for the tails of N_z and M are proved in `paper/basin-tails` and on the sheets N066 and N067. The introduction and the section on open problems now say so. No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 1.1".
`main.tex` md5 `7690eac9d0654f6b1f5bc9f6790182ca`, `main.pdf` md5 `8afa5cfddd284916940b37579f52f8e8`, 23 pages; clean log. The paper stays FINAL.
