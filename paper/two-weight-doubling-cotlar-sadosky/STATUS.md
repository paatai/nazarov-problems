Curated by Paata Ivanisvili

# STATUS: "Two weights for Calderón–Zygmund operators: one doubling measure, and the condition of Cotlar and Sadosky", version 1.03

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 20:09 PT: dated note (version 1.03).** Sections 1.2, 1.4 and 3: for one Riesz transform and p = 2 tests on two functions for each cube are sufficient for all pairs of measures. Source: `paper/one-riesz-transform-two-functions`, Theorem 1.1 (final after two paper audits). No statement and no proof of this paper was changed; the md5 of `main.tex` of version 1.02 is `daf4aefa4129b7bcec022984ec56a3f9`.

**30 December 2026, 19:47 PT: dated note (version 1.02).** Section 1.4, “One doubling measure”: for symbols Ω ≥ 0 whose zeros are of finite order and comparable with finite sums of powers of linear functions, also for one-sided zeros, there is a characterization for all 1 < p < ∞ and two arbitrary measures. Source: `targets/two-weight-all-exponents/constructor_B13_v2.md` and `constructor_B14_v2.md`, sheet N017, Theorem 11 (hostile audit and blind reconstruction). No theorem, no proof and no number of a statement or formula of this paper was changed. The note was not read by the auditors of this paper. The md5 of `main.tex` of version 1.01 is `c62c71cb22de10cacdd928a3a7443620`.

**30 December 2026, 12:48 PT: dated note (version 1.01).** Section 1.3 had said that certificates for one operator with further auxiliary operators are not excluded for n >= 3. A note after this sentence says now that they are not a criterion either, for any finite number of auxiliary operators whose symbols are smooth on an open dense set. Source: `paper/two-weight-no-finite-certificate`, Corollary 1.3 (final, version 1.0, two paper audits). One reference is new. The note was not read by the auditors of this paper as a part of it. No theorem, no proof and no number of a statement or equation has changed.

Version 1.03, 30 December 2026, 20:09 PT; version 1.02: 19:47 PT; version 1.01: 12:48 PT; version 1.0, the merge of both audits: 11:32 PT. Problem N017. Target: `two-weight-all-exponents` (texts B2 and CS).

| | |
|---|---|
| Pages | 15, 32 references |
| `main.tex` | md5 `ec927198888181c44a5293817e9cf0bf` |
| `main.tex` of version 1.01 | md5 `c62c71cb22de10cacdd928a3a7443620` |
| `main.tex` of version 1.0 | md5 `bf06eeb067d30c8f4dc5b5c2cb46be95` |
| `main.pdf` | md5 `39179173bf6f3d3e6ff9c0b496d87354` (contains a time stamp) |
| `main.tex` of version 0.96, the object of both audits | md5 `5b9741ac7294dff3ba3d0ab716eff352` |
| `AUDIT_paper_1.md` | md5 `1e1735ca00389004b92de157e1c0fd9b`; no fatal or major issue, 4 minor and 8 cosmetic issues, 4 optional items; its programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `4d6a1dad7518879406abcddf22e9b203` (final version, 11:36 PT; version 1.0 was made from its state of 11:10 PT, md5 `34afcf53bf61c1d65d0348807a5038f4`, which was here until 31 December 2026: same issues and optional items; the final version prints every old and new text and has a numerical test for p ≠ 2); no fatal or major issue, 5 minor and 2 cosmetic issues, 6 optional items |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again. No number of a statement or equation has changed. All changes with old and new text, and the places where the two reports differ, are in `REVISIONS.md`.

## How often the statements were checked
| Statement | Source | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1.1, Corollary 1.2 (one doubling measure, all p) | constructor_B2, B4, B5 | VALID | PROVED, level 1 (homogeneous kernels) | VALID, VALID |
| Proposition 1.3 (one Riesz transform, p = 2, moment condition) | constructor_B2, B6, stronger form | VALID (B6) | PROVED, level 1 (B6) | VALID, VALID |
| Proposition 3.1 (dyadic model) | constructor_B2, B7 | VALID | PROVED, level 1, every beta > 0 | VALID, VALID |
| Theorem 1.5 (one multiplier operator) | constructor_CS, C1 | VALID | PROVED, level 1 | VALID, VALID |
| Theorem 1.5(iii), the converse | paper audit 2 | – | – | new in 1.0; derived again by the merger |
| Theorem 1.6 (vector of the Riesz transforms) | constructor_CS, C2 | VALID | PROVED, level 1, with the complete list | VALID, VALID |
| Theorem 1.7 (systems in the plane) | constructor_CS, C3 | VALID | not among the statements | VALID, VALID |
| Theorem 1.8 (Haar multipliers), Corollary 1.9 | constructor_CS, C4, C5 | VALID | PROVED, level 1 | VALID, VALID |
| Proposition 6.1, Remark 5.1 | hostile audit of CS | found there | – | VALID, VALID |
| Remark 6.2 (all n >= 3) | paper audit 1 | – | – | new in 1.0; derived again by the merger |

The integrator derived all proofs again while writing the paper. All checks were made by automated readers.

## Quoted, not proved
[IT, Theorem 1.2] (all of Section 2); [IT, Theorem 1.4(ii) with Section 12.4, Corollary 1.3] (Proposition 1.3 only); the inequality of Fefferman and Stein for doubling measures; the lemma of Saint-Venant and Korn's inequality (Proposition 6.1, second part); boundedness of the operators T_j on L^2 with an A_2 weight and of martingale transforms with a dyadic A_2 weight (Corollary 1.9 only). Only in comments: [IT, Proposition 12.4, Remark 12.5(b)], [GK, Theorem 1.2(c), Theorem 1.4], the theorem of Cotlar and Sadosky.

## What the paper does not claim
It does not say that a question is answered completely. Two arbitrary measures and one Riesz transform are not treated, except under the moment condition of Proposition 1.3. Proposition 3.1 is about the dyadic model only. Conditions of a different form than (1.7) are not excluded; discontinuous symbols are not covered, and larger systems for n >= 3 only in one example (Proposition 6.1, Remark 6.2).

