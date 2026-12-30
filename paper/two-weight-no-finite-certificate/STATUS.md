Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

# STATUS of the paper "The condition of Cotlar and Sadosky in higher dimensions: finitely many auxiliary operators do not help"

**Version 1.0**, 30 December 2026, 12:44 PT. Problem N017. Target: `two-weight-all-exponents`.

| | |
|---|---|
| Pages | 8, 12 references |
| `main.tex` | md5 `fc8e34507ef8e5730d7e8e9fd3c620e1` |
| `main.tex` of version 0.9, the object of both audits | md5 `f6f29bbbcc492bd1411623af73547705` |
| `AUDIT_paper_1.md` (A1), program in `code_audit1/` | md5 `732031c065e733eda33c0ab218067cf8`; no fatal or major issue, 3 minor and 5 cosmetic issues, 2 optional items |
| `AUDIT_paper_2.md` (A2), programs in `code_audit2/` | md5 `2331c9d360bcbde4d19a5247b56074d5`; no fatal or major issue, 1 minor and 1 cosmetic issue, 2 optional items |
| Build | four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes, Type 1 fonts only |

Both auditors derived every step of every proof again and found no error. No theorem, no proof and no number of a statement or formula has changed. The merger is the author of audit 1. All readers are automated readers, not human referees.

## How often the statements were checked
| Statement | Source | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1.2, Corollary 1.3 (any finite number of auxiliary operators) | CS2, Theorem C6 | VALID | PROVED, level 1 (T = R_1, u = v = \|x\|^(-a)) | VALID, VALID |
| Section 2.5, bound for the degree of P; no certificate for u = \|x\|^(-a) and any v that is not 0 | both paper audits, independently | - | - | new in 1.0 |
| Theorem 1.5 (one operator, every p, every local expression) | CS2, Theorem C7 | VALID | PROVED, level 1 (T = R_1, 1 < p < infinity) | VALID, VALID |
| Theorem 1.6 (the version for p > 2) | hostile audit, R1 | found there | - | VALID, VALID |
| Remark 1.4(a), (b), Remark 2.1 | hostile audit, 3.4, R3, R2 | found there | - | VALID, VALID |

## Changes against version 0.9 (No. 11 is a remark in Section 2.3 and No. 12 a new paragraph after the proof of Theorem 1.2; everything else is outside of the proofs)
| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A1-6 | cosmetic | Abstract | double negation |
| 2 | A1-1a | minor | Abstract | hypothesis on the symbols of the auxiliary operators |
| 3 | A1-2 | minor | Abstract | growth condition (1.5) |
| 4 | A1-3, A2-1 | minor | Section 1.1 | what the companion paper [DC] proves |
| 5 | A1-8 | cosmetic | Section 1.1 | language |
| 6 | A1-1b | minor | Section 1.2, after Corollary 1.3 | the same hypothesis on the auxiliary operators |
| 7 | A1-O2, A2-O1 | optional, both reports | Section 1.2, after Corollary 1.3 | stronger conclusion for u = \|x\|^(-a) |
| 8 | A1-4 | cosmetic | Section 1.2, after Corollary 1.3 | the cones have to be symmetric |
| 9 | A1-7 | cosmetic | Section 1.3, last sentence | language |
| 10 | A2-2 | cosmetic | Section 1.4 | what [DC] proves on annihilators |
| 11 | A1-5 | cosmetic | Section 2.3 | where the restricted symbols are needed |
| 12 | A1-O2, A2-O1 | optional, both reports | Section 2.5, after the proof of Theorem 1.2 (new paragraph) | bound for the degree of P, and the proof of No. 7 |

No. 4: both reports have a text for this place; the text of A2 is taken. No. 7 and 12: both auditors found this strengthening independently (A1-O2, A2-O1). Exact texts: `REVISIONS.md`.

**Not applied:** A1-O1 (Theorem 1.6 needs only a finite integral of h^q u): optional, in one report only. A2-O2 needs no change.

## Where the paper differs from the sources
1. Theorem 1.2 is stated for general weights. 2. Theorem 1.5 is stated for u|s|^p and v|t|^p; the general form is in the remark at the end of Section 3. 3. Lemma 3.1: the error term is estimated only in absolute value with weights. 4. Theorem 1.6 is from the hostile audit.

## Quoted, not proved
T is bounded on L^2 and on L^p with an A_2 weight if its symbol is smooth (Corollary 1.3 and the comment after Theorem 1.6). The theorem of Cotlar and Sadosky (motivation, Remark 1.4(a)). [DC, Theorem 1.5, Proposition 6.1, Remark 6.2]: comments. Maurey and Rubio de Francia: only a comment on the line. Theorems 1.2, 1.5 and 1.6 are proved completely. Not opened by the auditors: Cotlar and Sadosky 1979, 1983, 1990; Garcia-Cuerva and Rubio de Francia; Coifman and Fefferman (audit 1).

## Version 0.9 (30 December 2026, 12:08 PT)
Draft of the integrator, md5 `f6f29bbbcc492bd1411623af73547705`, commit e2b602d21.
