Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-rotations`

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Constant maximal sections and constant projections: rotations of high order and almost counterexamples". **Version 1.0**, 30 December 2026, 02:19 PT (audited: draft 1, 30 December 2026, 01:26 PT). Problem N110 (Bonnesen's question). **The question stays open**, also near the ball; the abstract, Sections 1.1 and 6 say so. Target `targets/constant-maximal-sections-2/` (texts A3, A4, A6).

| | |
|---|---|
| Pages | 11 (draft 1: 10), 14 references, `amsart` |
| `main.tex` | md5 `c56e2c9b4085e1a39feda4adef6277b4` (draft 1: `6f03127b0ea6cb97023c8c329fa44a47`) |
| `main.pdf` | md5 `6a2fe622b0805cb28e2fc7da6b0bee52` (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `86c9da304e9df661d3db5e4f5a19da0e`: 0 fatal, 0 major, 4 minor (one on the sheet), 4 cosmetic; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `086887218cf082ce58f4b28c5f702807`: 0 fatal, 0 major, 5 minor, 3 cosmetic, 2 on the sheet; programs in `code_audit2/` |
| Changes | `REVISIONS.md` (old and new text of all 17 changes), `code_audit1/merged_fixes.diff` |

No theorem, hypothesis or number of a statement or formula has changed. The merger is the first auditor; he read every changed place again in the compiled PDF.
**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes.
**Depends on** the companion paper `paper/constant-maximal-sections-analytic` (final): Lemmas 2.3, 2.5, 2.7, 2.12, 3.5, 5.1, 5.3, 6.7, Theorem 1.3, Propositions 4.1, 6.15, 8.1, Section 6.2 with (6.5) and Sections 7.1 to 7.3. It cites `paper/constant-maximal-sections-symmetry` once (Section 1.5, other groups of symmetries); that paper does not cite this one.

## Fixes of the two paper audits
A1 = audit 1, A2 = audit 2, with the number of the issue.

| Fix | Place (page of version 1.0) | What was done |
|---|---|---|
| A1-1, A2-3 (minor) | proof of Theorem 1.10, (iii) (p. 10) | the C^1 norm is at most 2Aδ, not Aδ; only the constant C_1 changes |
| A1-2 (minor) | Abstract, (4) (p. 1) | "odd" solutions that are not linear; constants are solutions, too |
| A1-3, A2-8 (minor) | Section 1.7, (F4) (p. 4) | the source is printed for holomorphic f; its derivation needs two derivatives only |
| A2-1 (minor) | proof of Proposition 3.2 (p. 6) | the two normalizations have the same limit |
| A1-5, A2-2 (minor) | Theorem 1.10 (p. 3) | C_d is introduced |
| A2-4 (minor), A2-opt 6 | Section 6, (2) (p. 10) | only linear inequalities are excluded; if there is no counterexample, the ball is stable without a rate (short proof added) |
| A2-5 (minor) | after Theorem 1.7 (p. 3) | the excluded inequality is written out |
| A2-6 (cosmetic) | proof of Theorem 1.10, (iii) (p. 10) | reduction to real p |
| A2-7 (cosmetic) | Section 6, (3) (p. 10) | the linear part is subtracted first |
| A1-6, A1-7, A1-8 (cosmetic) | Section 1.5 (p. 3), proof of Corollary 1.5 (p. 6), Section 1.6 (p. 4) | wording; N_0' ≥ 2; "after passing to a subsequence" |
| A2-opt 1, 2, 3 | Abstract (2), (3) (p. 1), after Theorem 1.8 (p. 3) | clearer sentences, [RAP, Theorem 1.3] named |
| A1-opt 1, A2-opt 4 | after Theorem 1.1 (p. 2) | translated rotations; the better bound c_2 − c_1 ≤ tan²(π/(2N)) c_2 from Remark 2.2 |
| A1-opt 3 | proof of Theorem 1.6 (p. 6) | reason for the continuity of M_K |
| Sheet: A1-4, A2-sheet 1, 2 | sheet N110 | exact texts in `CHANGES.md` of the merge folder |

**Not applied:** A1-opt 2 (a hypothesis of Theorem 1.8(b) that the proof does not use) and A2-opt 5 (Remark 2.2 for N = 2, where both sides are 0); reasons in `REVISIONS.md`.

## Checks of the statements

| Statement | Before the paper audits | Paper audits |
|---|---|---|
| Theorem 1.1 | hostile audit (integrated form), blind reconstruction (pointwise form) | both VALID |
| Remark 2.2 | one author, numerical test `code/check_axis.py` | both VALID |
| Theorems 1.3, 1.4, 1.6, Corollary 1.5 | hostile audit, blind reconstruction | both VALID |
| Theorem 1.7 | hostile audit, blind reconstruction | both VALID |
| Theorem 1.8, Corollary 1.9 | hostile audit, blind reconstruction (Corollary 1.9: hostile audit) | both VALID |
| Theorem 1.10 with the norm of C^2 | with C^12: both checks; the step to C^2 by the integrator | both VALID with the factor 2 (A1-1, A2-3) |
| Section 6 (2), stability without a rate | not there | proposed with proof in audit 2, checked by the merger (audit 1) |

**Sources (md5):** `constructor_A3.md` a09c1a7cd0bf846654cacefb6615484b, `constructor_A4.md` 83907b55e319df23c18fc583b6ba56be, `constructor_A6.md` 38f46b38718af48e11700efa056fdfc8; `audit_hostile_A346.md`, `blind_reconstruction_A346.md`.
**Programs** (evidence only): `code/check_axis.py` (Theorem 1.1, Remark 2.2), run again by both auditors with the same output.
**Not opened by either auditor:** [Gar06], [Gro96], [Sze75], [Bon26, p. 271] (read in the scan by an earlier checker, `catalog/recheck/LOG.md`). The bound (4.2) from [Sze75] was tested numerically by both.
