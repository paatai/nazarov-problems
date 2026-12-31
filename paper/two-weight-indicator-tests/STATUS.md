Curated by Paata Ivanisvili

# STATUS: "Two-weight inequalities for Calderón–Zygmund operators: quadratic tests on indicators in all dimensions", version 1.02

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 20:09 PT: dated note (version 1.02).** Section 1.7(1) and Remark 12.5(c): for one Riesz transform and p = 2 tests on indicators times affine functions of one variable are sufficient. Source: `paper/one-riesz-transform-two-functions`, Theorem 1.1 (final after two paper audits). No statement and no proof of this paper was changed; the md5 of `main.tex` of version 1.01 is `8cb07cd93d8a9f7d5bb94f07c7de4cac`.

**30 December 2026, 19:47 PT: dated notes (version 1.01).** Section 1.7(1) and (2): (1) for symbols Ω ≥ 0 whose zeros are of finite order and comparable with finite sums of powers of linear functions there is a characterization for all 1 < p < ∞ now; for p ≠ 2 and symbols that change their sign it is not known. (2) Local tests are enough for every non-degenerate kernel with bounds for all derivatives. Source: `targets/two-weight-all-exponents/constructor_B13_v2.md` and `constructor_B14_v2.md`, sheet N017, Theorem 11, for (1); `constructor_B7_v2.md`, `constructor_B8_v2.md`, `constructor_B11_v3.md`, sheet N017, Theorem 10, for (2) (hostile audit and blind reconstruction). No theorem, no proof and no number of a statement or formula of this paper was changed. The notes were not read by the auditors of this paper. The md5 of `main.tex` of version 1.0 is `4f66cb81fddea3d53ff98f2f08ef0edd`.

Version 1.02, 30 December 2026, 20:09 PT; version 1.01: 19:47 PT; version 1.0, the merge of both audits: 09:35 PT. Problem N017. Target: `two-weight-all-exponents` (texts A and B). All parts of the paper have a hostile audit and a blind reconstruction, except Proposition 12.4 (see the table).

| | |
|---|---|
| Pages | 40, 34 references |
| `main.tex` | md5 `070b85c1d00126e9b42f2903204fffc2` |
| `main.tex` of version 1.0 | md5 `4f66cb81fddea3d53ff98f2f08ef0edd` |
| `main.pdf` | md5 `3008f8b1848092ace984235abfccf993` (contains a time stamp) |
| `main.tex` of version 0.9, the object of both audits | md5 `1d5dcdbe2b0dca99206302be683cdf96` |
| `AUDIT_paper_1.md` | md5 `05dafcc39a3cc581f7b2f9bf37c44fc7`; no fatal or major issue, 4 minor and 5 cosmetic issues, 5 optional items; its programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `9667c0041a814e098e83a81825693370`; no fatal or major issue, 9 minor and 2 cosmetic issues, 6 optional items |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again. No theorem and no number has changed. All 24 changes with old and new text, and the two places where a report is not followed, are in `REVISIONS.md`.

## How often the statements were checked
| Statement | Source (md5) | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1.1 (non-degenerate kernels, all n and p) | constructor_A, Theorem 2 (b27c3016fc2c19a5d4e824c12681b69d) | VALID | PROVED, level 1 (reader 1; entered on 31 December 2026) and level 2 (reader 2) | VALID, VALID |
| Theorem 1.2 (all smooth kernels) | constructor_A, Theorem 1 | VALID | PROVED, level 1 (reader 1; entered on 31 December 2026) and level 2 (reader 2), for smooth kernels, without the count of the derivatives | VALID, VALID |
| Corollary 1.3 (p = 2) | constructor_A, Section 10 | VALID | PROVED, level 1 (reader 1) and level 2 (reader 2) | VALID, VALID |
| Theorem 6.4 (core) | constructor_A, Theorem 3 | VALID | not among the statements | VALID, VALID |
| Proposition 6.1 (dyadic model) | constructor_A, Section 5.0 | VALID | PROVED, level 1 (reader 1) | VALID, VALID |
| Theorem 1.4, Corollaries 1.5, 1.6 | constructor_B (668714fa8d1afb66b802aff6c2a573bc) | VALID | PROVED, level 1 (08:18 PT) | VALID, VALID |
| Proposition 12.4, Remark 12.5(b) (indicators are not enough for one Riesz transform) | blind reconstruction of B, Section 5.2 | – | its own proof | VALID, VALID; the complete text of (b) is from audit 2 |
| Theorem A.1 (matrix measures) | `paper/two-weight-general-kernels`, Theorem 1.5 | VALID there | PROVED there | VALID, VALID |

The integrator derived all proofs again while writing the paper. All checks were made by automated readers.
