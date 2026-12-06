# Status — paper/gef-basins

- Result: Theorem A (a.s. no saddle connections; E S(a_0) = 8/3; Palm E deg = 8) and Theorem B (E N_z < 8/3 and Palm E M < 8,
  computer-assisted robust configurations), answering NSV Question 12.3 negatively as stated (targets/gef-basins, verified: hostile
  audits VALID WITH FIXES + blind reconstructions VALID; AUDIT.md).
- Paper: main.tex / main.pdf (22 pp.), author Paata Ivanisvili; certification code in code/.
- Paper audit 1: PASS WITH MINOR REVISIONS (7 items; item 1: check (d) of `cert_N.py` does not certify ∇U ≠ 0 inside the tube, so
  either add that cover or qualify "for all f"; sup-norm disks misstated). Paper audit 2: PASS WITH MINOR REVISIONS (6 items: check (d) radii 7/2 and 4; 'fourth' sentence; inward normal in Prop. B; two
  overstated code claims; the saddle window behind 2,506,802). Reviser applying both lists (preferred fix for audit 1 item 1: add the ∇U ≠ 0 cover).
