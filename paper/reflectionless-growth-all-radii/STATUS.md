Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-growth-all-radii

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 07:57 PT: note on the second part.** Dated note in Section 1 (after Theorem 1.1, and "What stays open"): Question 10.4 of Jaye and Nazarov is answered with yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not (`paper/reflectionless-growth-remaining-orders`, version 1.1, final); the strong form ε = s/2 is open. One reference added; no theorem and no proof changed. `main.tex` md5 012da5159eb311f141bc25264b8a9cc3 (before: 74e3eeea12806fe4ce572afa1c6fcc71), `main.pdf` 38 pages. Version and content stay as they are.

**31 December 2026, 14:12 PT: two numbers in Section 1.3 corrected; the paper stays FINAL.** The non-existence theorems of [BC] (`paper/reflectionless-below-codimension-one`) and [NI] (`paper/reflectionless-near-integers`) are Theorem 1 in both papers; the text said Theorem 1.1. Nothing else changed. `main.tex` md5 e12147be11927f75a9a6eef8045b86d0 (before: 012da5159eb311f141bc25264b8a9cc3), `main.pdf` 38 pages; three runs, no errors, no undefined references, no overfull boxes; old and new PDF compared word by word.

"Growth of reflectionless measures for Riesz transforms at all large radii". **Version 2.0**, built 30 December 2026, 04:33 PT (audited draft: 30 December 2026, 03:30 PT). It replaces version 1 (18 pages, non-integer s < 3), whose results are contained in it with the same exponents. Problem N055 (Question 10.4 of Jaye and Nazarov); it was partial when this was written, and it is solved since 30 December 2026 together with the second part.

| | |
|---|---|
| Pages | 38, 12 references (audited draft: 47), `amsart` |
| `main.tex` | md5 `74e3eeea12806fe4ce572afa1c6fcc71` (audited draft: `53bb060f0770029f07cab1d441039993`) |
| `main.pdf` | md5 `4793c75e1480b4484d18276ec16bf771` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `fe8d196630d1fce6a99096c446aa08a2`; ACCEPT WITH FIXES (6 minor, others cosmetic or formal); programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `ddc79fdc691935421a0bd9cffa38e25e`; ACCEPT WITH FIXES (7 minor, 2 cosmetic); programs in `code_audit2/` |
| Sources | `targets/riesz-growth-all-radii/`: constructor texts G, G2, R, R2, H2, R3 (md5 in `AUDIT.md` there) |
| Checks of the sources | `targets/riesz-growth-all-radii/AUDIT.md`: hostile audit VALID and blind reconstruction PROVED for every case |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

Fixes and changes after the audits: `REVISIONS.md`. After the fixes every changed line was read again. One part of the audited draft ("no planes", non-integer s in (4,d-3) for d >= 12) was taken out, because its blind reconstruction is not finished; it is kept for a second paper.

## What is proved

The answer to Question 10.4 is yes, except for its last sentence, for all s in (1,d-1) with s ≠ 3 and [s <= 4, or s >= d-3, or d <= 11, or s an integer and (s = 5 or d <= 19)]. Exponents: Table 1 of the paper. For s = 3 the growth exponent is 4/3 and a little more; this is less than 3/2.

## What is new (as far as we can tell)

1. Theorem 1.1 with the exponents in Table 1.
2. Theorem 1.2: a Liouville theorem on R^k for measures with a weak bound at small scales, k-1 < s <= k. For nice measures and non-integer s it is Proposition 3.3 of Jaye and Nazarov.
3. The method: the cluster is thin, and the density at small scales is compared by a blow-up.

## Not checked

The proofs of the facts that are quoted from Jaye and Nazarov, and of the results quoted from companion papers, except where the audits say so.
