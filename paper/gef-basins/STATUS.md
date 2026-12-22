# Status — paper/gef-basins

- Result: Theorem A (a.s. no saddle connections; E S(a_0) = 8/3; Palm E deg = 8) and Theorem B (E N_z < 8/3 and Palm E M < 8,
  computer-assisted robust configurations certified uniformly over an ε-ball), answering NSV Question 12.3 negatively as stated
  (targets/gef-basins, verified: hostile audits VALID WITH FIXES + blind reconstructions VALID; AUDIT.md).
- Paper: main.tex / main.pdf (23 pp.), "Neighbouring basins of the gradient flow of the Gaussian entire function potential", author line
  "Curated by Paata Ivanisvili"; certification and Monte Carlo code in code/ (re-runs in code/revision_runs.txt).
- Paper audit 1: PASS WITH MINOR REVISIONS → re-review PASS WITH MINOR REVISIONS (one wording fix) → round 2 **PASS** (2026-12-06 05:35 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → re-review **PASS** (2026-12-06 05:35 PT).
- Status: **FINAL** (passed two independent paper audits).

## Version 1.1 (2026-12-22 00:20 PT; three questions of the last section have been answered)

**Version 1.1 (four notes, three references).** The questions on loop saddles and on deg(m) − M(m) have been answered (sheet N068; `paper/skeleton-topology`, Corollary 1.12), and bounds for the tail of N_z are proved in `paper/basin-tails`. The introduction and the section on open problems now say so. No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 1.1".
`main.tex` md5 `58c30b3a173c6dbf20f0e4b3c3475d4a`, `main.pdf` md5 `b988c505a8b82fd61ce6d032764ca9e9`, 23 pages; clean log. The paper stays FINAL.
