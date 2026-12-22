Curated by Paata Ivanisvili

# STATUS: paper/dilation-transport

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 3, 22 December 2026, 03:40 PT. Title (unchanged): "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 32 pp. Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56).

| File | md5 |
|---|---|
| `main.tex` | 2cc9a5ce357e019d58ff7f80274c8571 |
| `main.pdf` | 23ce48d6d3b1546885dc685695856a2d |
| `AUDIT_paper_3.md` (first auditor of version 3: ACCEPT WITH FIXES, 6 minor) | 901fdf1a90ffe3992943b6d4ac021442 |
| `AUDIT_paper_2_v3.md` (second auditor of version 3: ACCEPT WITH FIXES, 6 minor) | dc60cc68f61815a546e9eacd399ece61 |
| `SECOND_CHECK_problem_11_3.md` (Proposition 7.3: VALID) | 83868116ddbb7d2b513cc1d02c3855e2 |

Three pdflatex runs (TeX Live 2023): no warnings, no undefined references, no overfull or underfull boxes. The answers to all findings are in `REVISIONS.md`, last section. The audited draft of version 3 had `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41 (31 pp.).

## New statements of version 3 and their checks

| Paper | Checks |
|---|---|
| Theorem 1.5 (i), (ii), Corollary 1.6 (n ≥ 2: Knothe map, Brenier map) | hostile audit and blind reconstruction of the target (`targets/dilation-transport-2/AUDIT.md`; Brenier map on the cube: blind reconstruction and one line-by-line check); the printed proof (Section 9): both paper audits, line by line |
| Proposition 9.6 (hypothesis (b) of Proposition 8.10 cannot be dropped) | hostile audit of the target; both paper audits |
| Proposition 7.3 (on the line the density on whole segments never suffices) | proof by the first paper auditor; line-by-line checks by the second one and by the writer of this version; the second auditor also has a different proof of a weaker statement |
| Theorem 1.2 for all Borel sets C (one paragraph at the end of Section 8.2) | proof by the second paper auditor; line-by-line check by the writer of this version |

The results of versions 1 and 2 are kept with unchanged proofs; their checks are listed in `STATUS_v2.md`.

## Deviations from the audits
One in the mandatory fixes: F1 of the second auditor restricts the sentence in Section 1.3 to relatively closed sets C; the paper says "for all Borel sets C" instead, because his optional proof of this extension (his Section 5.2) is included. That proof has one check besides its author's. To return to the literal fix: delete the paragraph "Source sets that are not closed" in Section 8.2 and the sentence after Theorem 1.2 that refers to it, and use the wording of `code_audit2_v3/fixes.diff` in Section 1.3.

Not applied: `code_audit3/optional_2.diff` (weaker hypothesis (a) in Proposition 8.10; low priority, only one check) and two remarks that only one reader has checked (one gap suffices for every κ < 1; Proposition 7.3 for products).
Kept, although the first auditor suggests that it could be dropped: Theorem 1.4 (one gap, κ = 0).

## Notes
- What is open for n ≥ 2 is said in Section 1.5 and in Problems 11.1 and 11.2, in agreement with sheet N105 (partial).
- Not in the paper: explicit constants beyond c = 1/6912 in Section 9; other convex bodies.
- Only Proposition 8.9 depends on a computation (`code/h2_vt_recheck.py`). `code/h7_plane_check.py` illustrates Section 9; the paper does not refer to it.
- `AUDIT_paper_1*.md`, `AUDIT_paper_2.md`, `AUDIT_paper_2_v2.md`, `code_audit1*/`, `code_audit2_v2/` belong to versions 1 and 2.
