Curated by Paata Ivanisvili

# STATUS: `paper/one-sided-uncertainty-square-root/` (problem N130, fourth paper)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.0, 30 December 2026, 01:49 PT. "A one-sided uncertainty principle for decay in distribution, II: induction over corners". 13 pages, 15 references (14 before the dated note), one figure. Target: `targets/one-sided-distribution-4B/`.

| File | md5 |
|---|---|
| `main.tex` | 1e71b6350d068f6280fa36903635babe (with the dated note of 30 December 2026, 12:45 PT; before it: d319a3133c2f68697aa36fc901f67b9d) |
| `main.pdf` (contains a time stamp) | 9c47bdb1b7697c8d022755a17891d39d (before: fd95ffbdf3a232d681e4a1aa7886230b) |
| `AUDIT_paper_1.md` | dbeabfc0c66c7fb2654698a933b06abf: 0 fatal, 0 major, 2 minor, 5 cosmetic |
| `AUDIT_paper_2.md` | ac287ec989bfe23b1bbf8c1eb5cf76a6: 0 fatal, 0 major, 1 minor, 3 cosmetic |
| audited version 0.9 | e551d4ba2022dc0fb9f46b33a9dea891 |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes.

**30 December 2026, 12:45 PT: dated note.** After "Open questions" at the end of Section 6 two sentences say that the three questions are still open and what is known now: if f ≠ 0 and (1+|E|)(1+|Σ|) ≤ M^(1−θ), then E or Σ has pairs of points at critical distances at no less than M^(θ/4)/log²M dyadic scales, for all large M (Corollary 1.3 of the third part, `paper/one-sided-uncertainty-critical-distances`, final). One reference was added at the end of the list. No theorem, no proof and no number was changed; version number and status stay. The new sentences were not read by the auditors of this paper. Exact text: `REVISIONS.md`.

*Later results (30 December 2026; in the paper only the dated note; from 10:06 PT):* for exceptional sets whose far parts have no clusters and little mass in long intervals the product (1+A)(1+B) is at least M/log⁵M in place of c·log²M (sheet N130, Theorem I; `targets/one-sided-distribution-5/AUDIT.md`). For general sets log²M is still the best bound. *(Addition, 11:20 PT: clusters are allowed, except at critical distances, δM < |x||x−y| < M³; sheet N130, Theorem K and Corollary M.)* *(Addition, 11:37 PT: critical distances are allowed at a number of scales that is a small power of M; sheet N130, Theorem Q and Corollary R.)* *(Addition, 12:33 PT: complete proofs, in a stronger form, are in the third part, `paper/one-sided-uncertainty-critical-distances`, final.)* *(Addition, 15:50 PT: critical distances at all scales are harmless in two regular cases; sheet N130, Theorem T, Corollary U and Theorem W; not in a paper.)* *(Addition, 16:24 PT: near a lattice (1+A)(1+B) ≥ M/log⁶M, for clusters of any structure; sheet N130, Corollary Z1; not in a paper.)*

## Fixes (exact texts in `REVISIONS.md`)

| No. | Audit | Class | Place |
|---|---|---|---|
| 1 | 1-1 | minor | Remark 6.1: counts only two of the losses of a step |
| 2 | 2-1 (and 1-4) | minor | sentence after Proposition 3.1: E has to be sparse at 0; the text of audit 2 is used |
| 3 | 1-2 | minor | Section 1.4, "One corner": credit for the combinations of translates |
| 4 | 1-3 | cosmetic | Corollary 1.3: hypothesis f in L^2 added |
| 5 | 1-5 | cosmetic | Lemma 3.3: hypothesis "sparse at 0" named in the lemma |
| 6 | 1-6 | cosmetic | Section 4.3: what is exchanged by (S2) |
| 7 | 1-7 | cosmetic | keywords: a theorem that the text does not mention |
| 8 | 2-2 | cosmetic | Section 1.3: "admissible" was not defined; exact place in [SOU] |
| 9 | 2-3 | cosmetic | proof of Lemma 4.3, dense step: two reasons added |
| 10 | 2-4 | cosmetic | proof of Theorem 1.4: Proposition 4.2 needs delta <= 1 |
| 11 | 2, optional 2 | optional | Section 1.2, after Theorem 1.2: relation to the first paper |
| 12 | 2, optional 1 | optional | Section 1.2, after Corollary 1.3: relation to the first paper |

Audit 1, item 4, and audit 2, item 1, are the same point; the text of audit 2 was taken. Numbers 11 and 12 are optional points of audit 2 with a proof of one line, which both readings support.

**Not applied, all optional.** Remark 6.2 without the number η (audit 1, only one reading supports it). The macro `\cH`, which is not used (audit 2).

## Checks

| Statement | Hostile audit | Blind reconstruction | Both paper audits |
|---|---|---|---|
| Theorems 1.1, 1.2, Corollary 1.3 (a) | VALID | PROVED | VALID |
| Theorem 1.4 | VALID for A₀ ≥ 2000a, B₀ ≥ 2000b, intervals of length 200a, 200b | PROVED for all A₀, B₀ ≥ 0, length 17a, 17b | VALID as printed |
| Theorem 1.5, Lemma 3.3 | no | no | VALID (before only the integrator) |
| Corollary 1.3 (b), Remark 6.3 | no | no | VALID (before only the auditor of the target, who is also the integrator) |

The hostile auditor and the integrator are the same reader. The two paper auditors are new readers; the merger is auditor 1. Neither of them could open Nazarov's file of 1993; the quotation and Corollary 2.3 were confirmed from it by auditor 2 of the first paper on 29 December 2026.

`code_audit1/` contains the two programs of audit 1. They were added at the merge; the report still says that they are not kept.

## Older record (version 0.9, 30 December 2026, 01:11 PT)

- **Relation to `paper/one-sided-uncertainty-distribution`** (final): that paper has log M and exp(exp(Cab)); here it is log²M and exp(exp(C√(ab))). The new paper does not use the results of the first one and can be read alone. The first paper stays correct.
- **Sources of the proofs.** Theorem 1.4, Section 4, and Theorem 1.2, Section 5: `blind_reconstruction_B.md`, with one simplification of the constructor (only two earlier corners are needed). Corollary 1.3 (a): `constructor_B.md`. Proposition 3.1: Steps 1 to 4 as in the first paper, Steps 5 and 6 after Proposition 5 of the constructor. Proposition 3.2: first paper. Theorem 1.5 and Lemma 3.3: new in the integration.
- The eight points for the paper auditors are answered in Section 3 of audit 1 and Section 2 of audit 2. No objection remains.
