## Version 1.3 (03:05 PT, 22 December 2026): two more facts recorded today; the paper stays FINAL

Two sentences of the introduction were overtaken by records made after version 1.2: (a) the constant in the asymptotics n² log n for the components of bounded size is positive for ρ slightly larger than 2j (sheet N088); (b) the limiting variance in Theorem 3 of Beliaev, McAuley and Muirhead (2025) is positive for every field in that theorem (sheet N225, Theorem B). The theorem of the paper is unchanged.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
Acknowledgments: standard acknowledgment sentence.
13 pages. `main.tex` md5 `4b78bd4559cfcafc077dfe28e0d2cab9`, `main.pdf` md5 `18c99ad46f09b9fbfda985a3cdfc29ee`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `3bb24b490b36561b43647940294417b3`, `main.pdf` md5 `27b683b71d45cf709f4c99bcfcda3ed3`; its record follows.

## Version 1.2 (03:01 PT, 22 December 2026): the bound for the variance is now C n^{5/2}; the paper stays FINAL

The notes of version 1.1 (02:58 PT) had the bound C n³. One minute later the better bound c n ≤ Var N(f_n) ≤ C n^{5/2} was recorded (sheet N096, Theorem 3). Changed: the abstract, one sentence in Section 1.4 (what is needed to go below the exponent 7/2 with the method of this paper), the dated note at the end of the introduction, with c R and C R^{5/2} for the random plane wave at the nodal level (sheet N225, items (11) and (16)). The theorem is unchanged.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
13 pages. `main.tex` md5 `3bb24b490b36561b43647940294417b3`, `main.pdf` md5 `27b683b71d45cf709f4c99bcfcda3ed3`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `bebd962b747e781df1e52e75c535dc34`, `main.pdf` md5 `0b348b955ac5de83936ed05eb2bc451a`; its record follows.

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
