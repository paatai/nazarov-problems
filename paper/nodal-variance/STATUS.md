## Version 1.1 (02:58 PT, 22 December 2026): better bounds for the variance are known; the paper stays FINAL

The bound C n^{7/2} of Theorem 1.1 is no longer the best one: c n ≤ Var N(f_n) ≤ C n³ (sheet N096). A sentence in the abstract and a dated note at the end of the introduction say so; the note also has the variance of the number of components of bounded size (sheet N088) and the variance for the random plane wave at levels different from zero (sheet N225). References [N088], [N096], [N225] added. The theorem is true and unchanged; the order of growth is still open. The paper has 13 pages now (12 before).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
13 pages. `main.tex` md5 `bebd962b747e781df1e52e75c535dc34`, `main.pdf` md5 `0b348b955ac5de83936ed05eb2bc451a`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `f8fc56725a7a92604b949bddb7418495`, `main.pdf` md5 `4bdc8cc85c106099efeeba28e072db8b`; its record follows.

# Status — paper/nodal-variance

- Result: Var N(f_n) ≤ C n^{7/2} for random spherical harmonics (targets/nodal-variance, verified: hostile audit VALID WITH FIXES + blind
  reconstruction VALID; AUDIT.md).
- Paper: main.tex / main.pdf (12 pp.), "An n^{7/2} bound for the variance of the number of nodal domains of random spherical harmonics",
  author line "Curated by Paata Ivanisvili"; numerical scripts and outputs in code/ (the Monte Carlo log is code/mc_run_output.txt; renamed from a
  git-ignored .log by the coordinator, content unchanged).
- Paper audit 1: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 04:36 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 04:28 PT).
- Status: **FINAL** (passed two independent paper audits).
