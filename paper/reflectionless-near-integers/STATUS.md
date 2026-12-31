Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-near-integers

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 9 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). The list of the open non-integer s in this paper is shorter by these ranges; Theorems 1 and 2 are not changed.

**30 December 2026, 14:32 PT: note on a later paper; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** For d = 3 Question 1.2(a) of Jaye and Nazarov is now answered with yes for all 1 < s < 7/5 + ε₀, with some ε₀ > 0 that is not explicit (computer-assisted; `paper/reflectionless-middle-range`, draft at that time, final since 15:50 PT; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II; sheet N052, Theorem VI). The list of the open non-integer s in this paper is shorter for d = 3 by this interval; for d ≥ 4 nothing changes.

"Reflectionless measures for Riesz transforms of dimension slightly larger than an integer". **Version 1.1**, built 30 December 2026, 02:18 PT (audited draft: version 1, 30 December 2026, 01:30 PT). This file: 30 December 2026, 02:19 PT. Problems N052, part (a), and N047; both stay partial.

| | |
|---|---|
| Pages | 9, 10 references (draft: 8), `amsart` |
| `main.tex` | md5 `81fbbe3609b998e7ce8f5676572d43b6` (before the note of 31 December 2026: `8661d1da0a9efa13d38a8af491eec90d`; draft: `05dc71a7cd158b2548123c4ee0499682`) |
| `main.pdf` | md5 `c6b68ece04dc8c443820de881b682693` (before the note of 31 December 2026: `272594a7aa9e0244c476a1605e04f8a1`; changes with every build) |
| `AUDIT_paper_1.md` | md5 `24fc51e0e5154544d7d0470bc5dbc52e`; ACCEPT WITH FIXES (1 minor, 3 cosmetic); programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `2a72dbd2959895c49c42782fa6d45465`; ACCEPT WITH FIXES (3 minor, 2 cosmetic, one of the minor ones for the sheet N052); it left no program |
| Source | `targets/riesz-random-zoom/constructor_Z.md`, md5 eafe6004d736f798e43418f630e24bd4 |
| Checks of the source | `targets/riesz-random-zoom/AUDIT.md`: hostile audit VALID, blind reconstruction PROVED (level 1) |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## Fixes (all details in `REVISIONS.md`)

| Fix | Where | Report |
|---|---|---|
| reason why [1, Proposition 7.2] holds for the pairs outside its hypothesis | proof of Lemma 2.1 | 1, issue 1; 2, item 1 |
| credit for 0 < s < 1, new reference [6] | Section 1.3 | 2, items 2a, 2b |
| version of the quotation | reference [4] | 2, item 3 |
| choice of the common end point | proof of Lemma 3.1 | 1, issue 2 |
| wording on homogeneous measures | Section 1.4 | 1, issue 3 |
| working comments in the source | Sections 1.3, 1.5 (carried out), Section 8 (deleted) | 1, issue 4; 2, items 4a to 4c |
| item 5 of report 2 (sheet N052) | done by the integrator of `n052Z`, version 2 of the sheet | 2, items 5a, 5b |
| four optional remarks | Sections 1.2, 1.3, 6, 7 | see `REVISIONS.md` |

**Different from report 2:** the comments in Sections 1.3 and 1.5 are carried out, not deleted, because their condition holds now: the result for s slightly smaller than d-1 (Theorem Y) has passed its hostile audit and its blind reconstruction. It is quoted from `paper/reflectionless-below-codimension-one`, Theorem 1. That paper is final now (version 1.1); its Theorem 1 did not change. No proof here uses it.

*Correction to report 1:* in its table the equation numbers (3.2) to (3.4) in the row of Lemma 3.1 should read (3.1) to (3.3).

After the fixes all changed places were read again in the PDF, with the pages before and after them.

## What is new (as far as we can tell)

1. Theorem 1: for integers 2 <= n <= d-2 with the inequality (1.3) (all of them if d <= 11) there is no nonzero reflectionless measure with growth s for n < s < n+eta. Before: 0 < s < 1, 1 < s < 4/3+eta_d, d-1 < s < d.
2. Theorem 2: the maximum principle of Eiderman and Nazarov for these s (by their argument).
3. Proposition 8.1: for the integer exponent n itself, a reflectionless measure that is regular at small scales in the sense of (8.1) is zero.

## Older records

- *Differences of the paper from the audited source.* The lower bound of the quadratic form is the pointwise bound of the hostile audit, Section 3(e) (Lemma 6.2 here); it replaces Lemmas 6 and 7 of the source. Lemma 5.1 has a short proof (blind reconstruction, Section 7). Lemma 5.4 is stated for the radial term only. Remark R3 of the source is left out. Proposition 8.1 is the cross-check of the hostile audit, Section 3(f).
- *Points that were named for the auditors* (Lemmas 2.1, 3.1, 4.1, 5.3, order of the choices in Section 7, literature): both auditors attacked all of them.
- *Not checked by the auditors:* the complete proof behind the sketch in Remark 8.2 (it is the blind reconstruction of the target).
