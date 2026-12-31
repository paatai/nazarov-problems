Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 19:47 PT: dated note (version 1.02).** Section 1.5, “Zeros that are not covered”: for functions Ω ≥ 0 whose zeros are of finite order and comparable with finite sums of powers of linear functions there is a characterization for all 1 < p < ∞ and all pairs of measures; so for p = 2 tests on polynomials are sufficient for the example Ω(θ) = 1 − θ₁. For functions that change their sign the questions of this place stay open. Source: `targets/two-weight-all-exponents/constructor_B13_v2.md` and `constructor_B14_v2.md`, sheet N017, Theorem 11 (hostile audit and blind reconstruction). No theorem, no proof and no number of a statement or formula of this paper was changed. The note was not read by the auditors of this paper. The md5 of `main.tex` of version 1.01 is `8ac5d24333b2eb8c6b5f669e1eea1100`.

**30 December 2026, 16:53 PT: dated note (version 1.01).** Section 1.5: for one Riesz transform and p ≠ 2 tests on indicators and on the functions |y₁−c|^(p′−2)(y₁−c)𝟏_Q are not sufficient. Source: `targets/two-weight-all-exponents/constructor_B10_v3.md`, Theorem B21 (hostile audit and blind reconstruction). No statement and no proof of this paper was changed; the md5 of `main.tex` of version 1.0 is `d1f7b68d2afc7915a9102c33b2cfc127`.

# STATUS of the paper "Two-weight inequalities for homogeneous kernels: when tests on polynomials are not enough"

**Version 1.02**, 30 December 2026, 19:47 PT; version 1.01: 16:53 PT; version 1.0: 12:44 PT. Problem N017. Target: `two-weight-all-exponents`.

| | |
|---|---|
| Pages | 8, 13 references |
| `main.tex` | md5 `55e469c6a9efdcf67048fa11c25ad86b` |
| `main.tex` of version 0.9, the object of both audits | md5 `9f81508944641ad7a35aa5f49ea7a895` |
| `AUDIT_paper_1.md` (A1), program in `code_audit1/` | md5 `69c1c5fcf17f6ee07cf816213c424863`; no fatal or major issue, 1 minor and 2 cosmetic issues, 2 optional items |
| `AUDIT_paper_2.md` (A2), programs in `code_audit2/` | md5 `57ea44009cf7b499b999b0b15d9179f9`; no fatal or major issue, 2 minor and 3 cosmetic issues, 2 optional items |
| Build | four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes, Type 1 fonts only |

Both auditors derived every step of every proof again and found no error. No theorem, no proof and no number of a statement or formula has changed. The merger is the author of audit 1. All readers are automated readers, not human referees.

## How often the statements were checked
| Statement | Source | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1.3 (flat zeros) | B5, Theorem B12 | VALID | PROVED, level 1 (n = 2, p = 2) | VALID, VALID |
| Theorem 1.4 (zeros of finite order) | B5, Theorem B13 | VALID | PROVED, level 1, in the case of Corollary 1.7(b) | VALID, VALID |
| Corollary 1.5 (Riesz transforms of every order) | order one: B4, Theorem B10; higher orders: integrator (Hopf's lemma) | order one: VALID | order one: PROVED, level 1 | VALID, VALID (all orders) |
| Proposition 1.6 (p = 2: linear functions cannot be omitted) | B4, Proposition B11 | VALID | PROVED, level 1 (tests on indicators) | VALID, VALID |
| Corollary 1.7 (two dichotomies) | B5, Corollary B14 | VALID | PROVED, level 1 | VALID, VALID |
| Lemma 5.1 (definable functions) | B5, remark after B14 | VALID with fixes | not among the statements | VALID, VALID |

## Changes against version 0.9 (outside of the proofs, except No. 8, which names the arc in the proof of Lemma 5.1 more exactly)
| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A1-1a | minor, credit | Section 1.1 | the positive results are theorems of the companion paper |
| 2 | A1-1b, A2-1 | minor, credit | Section 1.1, (P1) | for the vector of the Riesz transforms the theorem is due to others |
| 3 | A1-1c, A2-1 | minor, credit | References | new entries [LSSW], [LSVW] |
| 4 | A2-2 | minor | Section 1.5, "Other test functions" | in each example the norm is seen by these functions for one of the two operators, not always for both |
| 5 | A2-4 | cosmetic | Section 1.1, definition of the truncated kernels | value of the kernel for x = y; common point masses are allowed |
| 6 | A1-3, A2-5 | cosmetic | Section 1.2, after Corollary 1.7 | the condition that p is not 2 is contained in the other one |
| 7 | A1-2 | cosmetic | Section 1.4 | [GK, Theorem 1.4] is for p = 2 |
| 8 | A2-3 | cosmetic | Proof of Lemma 5.1 | which arc is meant |

No. 2, 3 and 6: both reports have a text for the same place; No. 2 is the text of A2, No. 3 has the data of the companion paper [IT], No. 6 is the text of A1. Exact texts: `REVISIONS.md`.

**Not applied:** A1-O2 (wording of the abstract) and A2-O1 (the conclusion of Corollary 1.5 for every Omega of class C^1 with a zero with a nonzero gradient): optional, in one report only. A1-O1 and A2-O2 concern the sheet (S3 in the merge record).

## Where the paper differs from the sources
1. One block (Lemma 2.2) and one superposition (Lemma 2.3) for all theorems. 2. Corollary 1.5 for Riesz transforms of every order. 3. Lemma 5.1 for the structure R_an,exp. 4. Remark 2.4: the tests hold also for q 1_E with E convex. 5. Section 1.4: the quadratic A_p condition is not necessary if Omega has a zero.

## Quoted, not proved
[IT, Theorem 1.1, Corollary 1.6] (the positive halves of Corollaries 1.5 and 1.7), Hopf's lemma; for Lemma 5.1 and the remark after it the o-minimality of R_an,exp (van den Dries and Miller) and the theorem of Speissegger (both not opened by the auditors). Theorems 1.3, 1.4 and Proposition 1.6 are proved completely.

## Version 0.9 (30 December 2026, 12:08 PT)
Draft of the integrator, md5 `9f81508944641ad7a35aa5f49ea7a895`, commit e2b602d21.
