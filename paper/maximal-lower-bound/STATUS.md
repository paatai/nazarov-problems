# Status — paper/maximal-lower-bound

- Result: c_n(p) = p/(p−1) for every n ≥ 1 and 1 < p < ∞, i.e. Lerner's lower bound ‖Mf‖_p ≥ (p/(p−1))^{1/p}‖f‖_p for the uncentered
  maximal operator over parallelepipeds (as extended by Ivanisvili–Jaye–Nazarov) is sharp in every dimension
  (targets/maximal-lower-bound, verified: hostile audit VALID + blind reconstruction VALID for M1, M2 and claim C; AUDIT.md).
  Non-attainment is not verified and appears only as an open problem.
- Paper: main.tex / main.pdf (12 pp.), "Sharpness of Lerner's lower bound for uncentered maximal functions in all dimensions",
  author line "Curated by Paata Ivanisvili".
- Paper audit 1 (AUDIT_paper_1.md): PASS WITH MINOR REVISIONS (6 required items, 6 optional suggestions).
- Paper audit 2 (AUDIT_paper_2.md): PASS WITH MINOR REVISIONS (5 required items, 7 optional suggestions).
- **Revisions applied, awaiting confirmation by both auditors** (2026-12-06; details and line numbers in REVISIONS.md).
  - All required items of both audits are applied, overlapping items once. They are: 'Our near-extremizers'; the attribution order
    (l. 61); the poster cited as the archived copy of 2015-08-11, undated (PDF dated April 2015), label [IJNP]; 'almost every'
    coordinate line, in an averaged sense (l. 106); an integer K ≥ 2 (l. 314); the explicit p-dependent rate (l. 318) and 'for each
    fixed p' (l. 572); and in Problem 6.1 the reduction is stated for non-attainment only, with Mf = M_R f = M_L f almost everywhere.
  - The optional suggestions are applied (sketch label, h_i, the justification of Mg ≤ T_n g, E^{(j)}, the body 𝒦, DOIs, the
    arXiv-numbering note, and later work [PD], [Le2]), except the title change, which is left to the author.
  - Revised main.tex md5 ee169f38b284288149d48d83800caa73 (606 lines); main.pdf md5 bb61321bf93a58477c934b37f03bbed5, 12 pages.
    The build is clean.
- Paper audit 1 re-review: **PASS** (2026-12-06 06:01 PT; optional: 'over cubes contained in a fixed cube' to match [Le2]). Paper audit 2 re-review: **PASS** (2026-12-06 06:04 PT).
- Status: **FINAL** (passed two independent paper audits).
