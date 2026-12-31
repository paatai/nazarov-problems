Curated by Paata Ivanisvili

# STATUS: "One Riesz transform, two arbitrary measures: tests on two functions", version 1.01

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 20:03 PT: dated note (version 1.01).** Section 1.5: for one Riesz transform and p = 2 local tests are enough. Source: `targets/two-weight-all-exponents/constructor_B9_v3.md`, Theorem B20 (two hostile audits and a blind reconstruction). No statement and no proof of this paper was changed; the md5 of `main.tex` of version 1.0 is `474f945e429a56e2534250ccaf8f9e50`.

Version 1.01, 30 December 2026, 20:03 PT; version 1.0: 11:44 PT. Problem N017. Target: `two-weight-all-exponents` (text B3).

| | |
|---|---|
| Pages | 23, references included |
| `main.tex` | md5 `500baf7b347367aefa0897d1ae9f5c9a` |
| `main.pdf` | md5 `f27e2f70027224d23cba808d2c6450ab` (contains a time stamp) |
| `main.tex` of version 0.9, the object of both audits | md5 `fa7fb6c6922bafc44da4eaa51e29af1d` |
| `AUDIT_paper_1.md` | md5 `5df146a1937c26403b1a8fff7ca6f2c6`; no fatal or major issue, 4 minor and 2 cosmetic issues, 3 optional items |
| `AUDIT_paper_2.md` | md5 `25a8af3cd5c6ddee7260aac71dbedd69`; no fatal or major issue, 2 minor and 1 cosmetic issue, 4 optional items |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again. No theorem and no number has changed. All changes with old and new text are in `REVISIONS.md`.

## How often the statements were checked
| Statement | Source | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| Theorem 1.1 (one Riesz transform, p = 2, all measures, tests on (c_1+c_2 x_1)1_Q) | constructor_B3, Theorem B8 | VALID | PROVED, level 2b (19:10 PT) | VALID, VALID |
| Theorem 1.2 (kernels (x_1-y_1)K, K > 0) | constructor_B3, Theorem B9 | VALID WITH FIXES (one summation repaired) | PROVED, level 2b (19:10 PT) | VALID, VALID |
| Theorem 4.2, Propositions 6.2, 7.1, Lemma 8.1 | constructor_B3, Theorem 3.1, Proposition 5.2, (6.8), Lemma 7.1 | VALID, one summation repaired | PROVED, level 2b (19:10 PT) | VALID, VALID |
| Lemmas 5.1 to 5.3 (proved in Section 9) | `paper/two-weight-general-kernels`, Lemmas 5.1 to 5.4 | VALID there | PROVED there | VALID, VALID |
| Section 2.6 (the tests imply A < infinity) | `paper/two-weight-indicator-tests`, Section 12.4; paper audit 1 | VALID there | PROVED there | the earlier proof was read by both auditors; the text in 1.0 was derived again by the merger |

The integrator derived all proofs again before writing the paper and found the point that was repaired independently. All checks were made by automated readers.

## Where the paper differs from the source
1. *Pairs (x,J).* The good cubes J of different generations are nested. In Sections 7.3 to 8.4 the functions depend on pairs (x,J). In class (U) of Section 8.4 the sum over J is taken first. In the source this sum was estimated by an argument that is wrong for nested cubes; the hostile audit gave the repair.
2. *Embedding lemmas.* Section 9 contains complete proofs for the weights 4^{-N}, N = n+1, and the matrix measure b b^T d sigma.
3. *Averaging over the grids* is written out in Section 3.2. Only derivatives of K of order at most n+5 are used.

## Quoted, not proved
Carleson's embedding theorem (2.4). Only in comments: [IT, Theorem 1.1, Proposition 12.4, Corollary 1.5, Theorem 1.4], [GK, Theorems 1.2(c), 1.3(ii)], [DC, Theorem 1.1, Proposition 1.3, Section 3] and the results of other authors in Section 1.2.

## What the paper does not claim
p different from 2; local tests; other polynomial factors; kernels K that change their sign.
