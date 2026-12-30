Curated by Paata Ivanisvili

# STATUS: `paper/ball-chords-brightness`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Note of 29 December 2026, 21:09 PT: real-analytic functions; the paper stays FINAL.** Last section, "Bonnesen's question": a smooth odd function φ with constant V_φ is linear if it extends holomorphically to a certain fixed, large complex neighbourhood of the sphere: `paper/constant-maximal-sections-analytic`, Theorem 1.3 (final, passed two independent paper audits; problem N110, `targets/constant-maximal-sections-2/AUDIT.md`: hostile audit and blind reconstruction passed). In general this is open. New reference [RAP]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `7b576409c2ee90a56079aec5ad61f699`, `main.pdf` md5 `8017c9a57a9dfe5f74c809cedab6c478`, 17 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `8713198fc675164aabd48353936f5d17`, `main.pdf` md5 `41cd20c16dd145472a96c85f701d6c0d`.

**Title:** Convex bodies with constant projections and constant sections or chords through a point
**Pages:** 17
**Target:** `targets/ball-chords-brightness/` (problem N110, side results; Question 13 of the survey of Ryabogin, Yaskin and Zvavitch)
**Merged:** 22 December 2026, 10:21 PT. History: draft 1 at 08:27 PT (15 pages, `main.tex` md5 c1174dfedaac8f312f9aaa8522ca4f62). See `REVISIONS.md`.

**md5**
- `main.tex`: 7b576409c2ee90a56079aec5ad61f699 (before the notes of 29 December 2026: 8713198fc675164aabd48353936f5d17)
- `main.pdf`: 8017c9a57a9dfe5f74c809cedab6c478 (before the notes of 29 December 2026: 41cd20c16dd145472a96c85f701d6c0d)
- `AUDIT_paper_1.md`: 775910f14d38b834622f53220357f288 (ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 7)
- `AUDIT_paper_2.md`: 6b2432c03582e3323327915a544b3d3a (ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 9)

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## State of the results

| Paper | Source | Checks |
|---|---|---|
| Theorem 1.1 (chords, R^3) | `constructor_A.md`, Theorem 1; proof of `constructor_A2.md`, Section 6 | hostile audits A, A2; blind reconstruction (Claim 1); both paper audits |
| Theorem 1.2 for 3 <= d <= 6, and for d >= 21 with the inner ball | A, Theorem 2; A2, Theorem 2' (stated there for all d >= 7 with the inner ball) | hostile audits A, A2; blind reconstructions (Claims 2, 5, 6); both paper audits |
| **Theorem 1.2 for 7 <= d <= 20 without the inner ball** (Section 5.5, Lemma 5.4) | `code_audit1/extension_d20.md`, addition of audit 1 | **one author (audit 1) and one second reader (the merger, who wrote audit 2)**; no hostile audit, no blind reconstruction; computer-assisted (interval arithmetic) |
| Theorem 1.4 for (d-1)/2 < k <= d-1 | A, Theorem 4, local part | hostile audit; blind reconstruction (Claim 4); both paper audits |
| **Theorem 1.4 for k = (d-1)/2, and Remark 7.1** | Remark 7.1 of draft 1; `code_audit1/optional.diff` | the case k = (d-1)/2: author of draft 1 and both paper audits; the condition in Remark 7.1: audit 1 and the merger |
| Theorem 1.5 | A, Proposition 3 | hostile audit; blind reconstruction (Claim 3); both paper audits |
| Remark 8.1 (even functions) | draft 1; also noted in the blind reconstruction | both paper audits |

**The two additions named in audit 1 are used. The merger checked both completely as second reader:**
1. *7 <= d <= 20.* Every step of the note was derived again (gradient term, supersolution on the half-sphere, comparison of the rearrangements, the integral, the two cases, the logic of the program). `code_audit2/check_O2.py` confirms the final inequalities with a different library (ball arithmetic) and without the monotonicity statements, compares the supersolution with the exact radial solution, and minimises the right side of (4.1) directly for n = 6,...,19. No error was found.
2. *k = (d-1)/2.* Checked line by line, see `AUDIT_paper_2.md`, Section 2 (Remark 7.1).
For d = 7 there are two further proofs without a computer, one in each audit (`code_audit1/optional.diff`, `code_audit2/optional_d7.diff`). They are not in the paper, because Section 5.5 contains this case.

The record (`targets/ball-chords-brightness/AUDIT.md`) and the theorems on the sheet N110 do not contain these additions. The sheet mentions them only in the line on this paper and in the paragraph on open questions, with the number of checks.

## Deviations from the audits

None in substance. Where both audits treat the same point: J(Q,a_Q) > 0 in Section 6.3 (i) is worded as in audit 1; the table in Section 5.3 has all three corrected entries of audit 1. The change of notation for the constant in (2.2) (now a capital Gamma) is from audit 2, the notation for the unit ball from audit 1. In Lemma 3.1(b) "Lipschitz" became "locally Lipschitz", because part (c) is applied to the square function in Section 7.

## Scripts

`code/table_chords.py` (table in Section 6.3), `code/constants.py` (other constants), `code/dimensions_7_20.py` (Section 5.5; the program of audit 1 with a new description). All were run after the merge: no failure.

## Not checked

The texts of Bonnesen-Fenchel, p. 51, and of Gardner's book; Gardner-Volcic 1994 (the number 5.9 is quoted from Gardner, Soranzo, Volcic, Discrete Comput. Geom. 21 (1999), p. 70); pages of Nakajima 1926 and Talenti 1976 are from secondary sources.
