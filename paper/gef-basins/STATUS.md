# Status — paper/gef-basins

- Result: Theorem A (a.s. no saddle connections; E S(a_0) = 8/3; Palm E deg = 8) and Theorem B (E N_z < 8/3 and Palm E M < 8,
  computer-assisted robust configurations), answering NSV Question 12.3 negatively as stated (targets/gef-basins, verified: hostile
  audits VALID WITH FIXES + blind reconstructions VALID; AUDIT.md).
- Paper: main.tex / main.pdf (22 pp.), author Paata Ivanisvili; certification code in code/.
- Paper audit 1: PASS WITH MINOR REVISIONS (7 items; item 1: check (d) of `cert_N.py` does not certify ∇U ≠ 0 inside the tube, so
  either add that cover or qualify "for all f"; sup-norm disks misstated). Paper audit 2: running. Revisions after audit 2.
