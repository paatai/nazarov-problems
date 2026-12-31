Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-below-codimension-one

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 11 pages. `main.tex` md5 `95b142fcdb84b15acca7fd8ed81296b3` (before: `8afdd3d8dd97cb975d194266fb279572`), `main.pdf` md5 `bb7f1a8d71121ec40089eefdba61b8d8` (before: `7cb1d5b80dcb10fcb9c99bd30168a466`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). The open part of the range is now 1.471 + ε₀ ≤ s ≤ 2 − η(3) for d = 3, and for d ≥ 4 it begins at 1.4012 + η′_d, with some η′_d > 0 that is not computed; η(d) is the number in Theorem 1 of this paper.

**30 December 2026, 14:32 PT: note on a later paper; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** For d = 3 Question 1.2(a) of Jaye and Nazarov is now answered with yes for all 1 < s < 7/5 + ε₀, with some ε₀ > 0 that is not explicit (computer-assisted; `paper/reflectionless-middle-range`, draft at that time, final since 15:50 PT; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II; sheet N052, Theorem VI). So for d = 3 the open part of the range is now 7/5 + ε₀ ≤ s ≤ 2 − η(3), where η(3) is the number in Theorem 1 of this paper.

**30 December 2026, 07:07 PT: note on a later paper.** Dated note in Section 1.1: for n = d − 1 the question of Tolsa has a positive answer without a lower mass bound; Theorem 3 is a step of the proof there (`paper/reflectionless-codimension-one-growth`, version 1.0, draft of 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 8afdd3d8dd97cb975d194266fb279572 (before: 5c0006421223ce76757730aef855971f), `main.pdf` 11 pages.

"Reflectionless measures for Riesz transforms of codimension slightly larger than one". **Version 1.1**, built 30 December 2026, 02:43 PT (audited draft: version 1, 30 December 2026, 02:12 PT). This file: 30 December 2026, 02:43 PT. Problems N052, part (a), and N047; both stay partial.

| | |
|---|---|
| Pages | 11, 15 references (draft: 14), `amsart` |
| `main.tex` | md5 `5c0006421223ce76757730aef855971f` (draft: `7be9fc73a92255816a0c5f6ca268e3ec`) |
| `main.pdf` | md5 `9b5facc172e28c4f22988d7167efdfa1` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `2106c8f8b4b93898d9b4ea2c5c9be815`; ACCEPT WITH FIXES (1 minor, 1 cosmetic, 1 formal); program in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `e7e7def577ff0dde6cde180e41f86994`; ACCEPT WITH FIXES (2 minor, 2 cosmetic, 1 formal); program in `code_audit2/` |
| Source | `targets/riesz-random-zoom/constructor_Z2.md`, md5 0e62e68ddcc9c24a559855532ca2d608 |
| Checks of the source | `targets/riesz-random-zoom/AUDIT.md`: hostile audit VALID, blind reconstruction PROVED (level 1) |
| Build | runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## Fixes (exact texts in `REVISIONS.md`)

| Fix | Where | Report |
|---|---|---|
| F1: partial answer of Chen, Liu and Liu, new reference [5] | Section 1.1 | 1, items 2a, 2b; 2, issue 1 |
| F2: known case with a lower bound for the density | Section 1.2 | 2, issue 2 |
| F3: essential supremum | Theorem 3 | 1, item 3; 2, issue 3 |
| F4: reason for the failure of the strong maximum principle; "we have no analogue" | Remark 10.2 | 2, issue 4 |
| F5: ten old draft files p1.tex to p10.tex | folder of the paper; the integrator deletes them | 1, item 1; 2, issue 5 |
| O1 to O6: six optional items | Sections 1.2, 7, 8, Remark 10.3, references, preamble | see `REVISIONS.md` |

**Not applied:** two optional remarks of report 1 without a text. O5 there (fields X without compact support in Lemma 5.1) is not needed: a cut-off of X changes the weighted norm only by a constant factor. O6 there (weak continuity in r) is elementary.

Both auditors derived all proofs again and found no error in them. The only change in a statement is the word "essential" in Theorem 3; so the quotation of Theorem 1 in `paper/reflectionless-near-integers` stays correct.

After the fixes all changed places were read again in the PDF, with the text before and after them.

## What is new (as far as we can tell)

1. Theorem 1: for every d >= 3 there is eta(d) > 0 such that there is no nonzero nice reflectionless measure for the s-Riesz transform if d-1-eta(d) < s < d-1.
2. Theorem 2: the maximum principle of Eiderman and Nazarov for these s (by their argument). The constant is not bounded as s tends to d-1.
3. Theorem 3: for s = d-1 a nice reflectionless measure is flat if the length of its field attains its essential supremum off the support; no lower bound for the density.
4. Lemma 5.1: the stress-energy tensor of the field of a reflectionless measure is divergence free up to an explicit error O(d-1-s).

## Older records

- *Numbers in the paper and in the source.* Lemmas 2.1, 2.2 = Lemmas 1, 2; Lemma 3.1, Corollaries 3.2, 3.3 = Lemma 3, (2.2), (2.3); Lemma 4.1 = Lemma 4; Lemma 5.1 = Lemma 5; Lemma 6.1 = Proposition 6; Lemma 7.1 = Lemma 7; Lemmas 8.1, 8.2 = Lemmas 8, 9; Section 9 = Section 8.
- *Differences of version 1 from the source.* The cosmetic remarks 2 to 5 of the hostile audit are carried out (remark 1 concerns the sheet). Credits added: boundedness of the field is Corollary 7.2 of Jaye and Nazarov I, and Section 3 is a form of their Collapse Lemma (Proposition 6.1 there). The stress-energy tensor: Serfaty's lectures, Section 6.1. One sentence in Step 2 of Lemma 6.1 is written out. The proof of Theorem 2 is given in full. No other mathematical change.
- *Points that were named for the auditors* (Lemmas 5.1, 6.1, 7.1, 8.2, Section 9, the literature): both auditors attacked all of them.
