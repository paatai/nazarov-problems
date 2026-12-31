Curated by Paata Ivanisvili

**31 December 2026, 14:35 PT: a dated note on integer orders; the paper stays FINAL.** Dated note in the paragraph "The following is open" of the introduction, at the end of what item (2) says about integers: the Riesz transform alone is now known to suffice for all integers 1 < s < d with d ≤ 64 or min{s, d − s} ≤ 15 (computer-assisted); the sheet N050 has the present list of pairs. The note of 30 December brought only item (1), on non-integer s, up to date. No theorem, proof or number of a statement changed. The new sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `dfa0d036f8f1f97f929d31f276912067` (before: `f5bfb7e410c50cee935c4d075b7f3d0f`), `main.pdf` md5 `3c47c88ace3f322c57a9aad122585e1f` (changes with every build), 17 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4, and Theorem 1.8(d) of `paper/square-function-riesz-all-odd-kernels`, which holds for every positive pair.

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note in the paragraph "The following is open" of the introduction: the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `f5bfb7e410c50cee935c4d075b7f3d0f` (before: `e367f35e7f4acf96effc3a43e8803701`), `main.pdf` md5 `98f8ec6da6bf1b5e85e3f46504c1bc6d` (changes with every build), 17 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

# STATUS: paper/homogeneous-kernels-wolff-energy

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** Homogeneous Calderón–Zygmund operators of non-integer dimension and the Wolff energy. **Pages:** 17, 17 references, `amsart`. **Date:** 22 December 2026, 09:31 PT.
- **Problem:** N056 (question of Jaye and Nazarov, 2016, arXiv:1604.02014, p. 3), solved for all d and all non-integer s with 1 < s < d. **Target:** `targets/homogeneous-kernels-all-pairs/` (hostile audit VALID, blind reconstruction VALID; see `AUDIT.md` there).
- **Paper audits:** `AUDIT_paper_1.md` 497a898e2eba66573f0518e197c10013 (0 fatal, 0 major, 9 minor); `AUDIT_paper_2.md` 42b9318b7f0f8102262a505a5ca83cf4 (0 fatal, 1 major, 5 minor). Both read draft 1 (16 pages, `main.tex` md5 63da7878e1b57bd3c8294f5d276ff497) line by line, independently. Both found no error and no gap; the major point is the dependence of the case 1 < s < 3 on an unpublished companion paper, which is removed.
- **Second look at the new page** ("Proof for 1 < s < 3" of Proposition 7.2, page 14): requested at 09:31 PT from the first paper auditor and not received; done by the coordinator on 22 December 2026, 20:23 PT. Every step was derived again: the slices (Step 1, with the odd degrees at most l), the growth and the lower bound for the product measure (Step 2), the error near the boundary of the square (Step 3, where 2s > 1 is used) and the limit L → ∞. **Correct and complete, no change.** So the page has been read by its author and by one further reader. The statement that it proves was not in doubt before: Theorem 1.2 for 1 < s < 3 is also Theorem 1.4(b) of `paper/riesz-square-function` (two paper audits), and the blind reconstruction and `code_audit1/optional_s_le_3.diff` prove it in another way.
- **Changes against draft 1:** `REVISIONS.md`.
- No proof uses a computation. The scripts in `code/` and in the audit folders are numerical evidence only and are not mentioned in the text.

## Files

| file | md5 |
|---|---|
| `main.tex` (834 lines) | e367f35e7f4acf96effc3a43e8803701 |
| `main.pdf` (17 pages) | 7b86ed52a51d297f9512ff96172693ba |
| `code_audit1/fixes.diff` | f263c549951b891dda65d89ff2ab8d92 |
| `code_audit1/optional_s_le_3.diff` (not used) | 1cfaed6315712d8096ebf3dc90b485dd |
| `code_audit2/fixes.diff` | 7b7caa4065f44f0cb0f9e50f9ad7930b |
| `code_audit2/selfcontained.diff` | 470ae5c86cf966ab9156c35355327e32 |
| `code/check_kernel.py`, `.txt` (closed formulas (1.4), (1.9), Proposition 1.4(a), Lemma 2.2) | f371d4d2748a72284df3bfa7ffcb6ee7, ae46b76ebecb61a8eb24cfccefdeb3b8 |
| `code/check_comparison.py`, `.txt` (Lemma 5.2) | d01df3c8a9a820c45157ab3d10e75ffb, 5fb593e1a515e5264412f8d7e82ad8ce |
| `code/check_pairing.py`, `.txt` (first equality in (8.5)) | a59c1148a934fbff79bebc4f293586a5, 4b643d2d78d28c7e52ecc8110098424b |
| source: `targets/homogeneous-kernels-all-pairs/constructor_A.md` (frozen) | c558f84e46bb3db41dce3f78f6366614 |
| source: `targets/homogeneous-kernels-all-pairs/audit_hostile_A.md` | 88cac0c8d3c3161c974d5a34736d9159 |
| source: `targets/homogeneous-kernels-all-pairs/blind_reconstruction_A.md` | 77a9a5f0cbdfcbbc920cff5fe26f56b5 |
| cited: `paper/riesz-square-function/main.tex` (final) | b8ca2dae8913cc8caa06d9163398a2be |
| cited: `paper/square-function-riesz-all-odd-kernels/main.tex` | 2d6f9cfb08d85f4dda80af25f18b6549 (draft 1; its merge is in progress) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## Deviations from the audits

1. **1-m1 is adapted.** The audit proposes to say in the abstract that the case s < 3 is quoted. It is now proved in the paper, so the abstract says how it is reduced to s > 3.
2. **1-m3 has larger ranges** (d ≤ 59 and min{s,d−s} ≤ 14 in place of 53 and 13), because the supplements A5 and A6 of `targets/riesz-null-forms-integer` are verified. The words "for 1 < s < d" were added, as in the quoted theorems.
3. **1-m5 and 2-m1** repair the same place; the two texts are joined.
4. **The repair of the dependence on [RSF]** follows audit 2 (reduction to s+2 in ℝ^(d+2), one page). The longer repair of audit 1 (`optional_s_le_3.diff`, two pages, with D = 1 for 1 < s < 3) is not used; see `REVISIONS.md`.

## Statements and checks

H = hostile audit of the target, B = blind reconstruction of the target (level 1), P = both paper audits. "P2" = audit 2 only.

| Paper | Checks |
|---|---|
| Theorem 1.1 | H, B, P |
| Theorem 1.2 | H, B, P. The statement for 1 < s < 3 is also Theorem 1.4(b) of `riesz-square-function` (two paper audits there), with D = 1 |
| Corollary 1.3 | P (statement also H) |
| Proposition 1.4: closed form (1.4), (1.9), positivity | P; formula also H; numerically |
| Proposition 1.5 (3 < s < d) | H, B, P |
| Lemma 2.2 (new proof by Gaussian functions) | P; audit 2 has a second derivation; numerically |
| Lemmas 2.1, 2.3, 3.1–3.3 | P; in part H, B |
| Section 4 | P; also the two paper audits of `riesz-square-function`, Section 6 |
| Lemma 5.1 (new) | P |
| Lemma 5.2, Proposition 6.3 | P; B has the same two-sided estimate; numerically |
| Lemmas 6.1, 6.2, 7.1, 7.3 | P; H or B |
| Proposition 7.2, proof for s > 3 | H, B, P |
| **Proposition 7.2, proof for 1 < s < 3 (new in version 1)** | P2, and the second look named above (positive). B and audit 1 have a different proof of the same inequality |
| Section 8.5 (remark, 1 < s ≤ 3; not used) | B, P |

## Quotations from the companion paper `square-function-riesz-all-odd-kernels`

That paper is final since 22 December 2026, 09:53 PT. The following places were compared with it (`catalog/recheck/LOG.md`, entry N058 of 09:53 PT; again at 20:23 PT): the numbers and the title are right. Its Theorem 1.2 now has all real s for d ≤ 58, one dimension more than Section 1.5 here says; so the text here is correct ("except for some of these pairs") and was not changed. The ranges below are verified in `targets/riesz-null-forms-integer` (supplements A5 and A6).

| Place here | Quoted |
|---|---|
| Section 1.4 | Theorem 1.4: s ≥ 62 and d−s ≥ 36, or s ≥ 32 and d−s ≥ 60; Section 5: dual certificates for (61,97) and (31,91) |
| Section 1.5 | the conjecture for d ≤ 57 or min{s,d−s} ≤ 14 (real s); open: d ≥ 58 and 14 < s < d−14, except for some pairs |
| Section 1.5, (2) | Theorem 1.8(d), integers: d ≤ 59 or min{s,d−s} ≤ 14 |
| References | the title |

No proof of this paper depends on these quotations.

## Differences from the report in the target

1. For s > 3 the paper uses the explicit kernel B_x = 4 Δ^(3−s) cos α cos(β−γ)/(pqr)², not the kernel of order min(s,3); for 1 < s < 3 it passes to s+2 and ℝ^(d+2). So no companion paper is needed in a proof. (Section 4 is taken from `riesz-square-function` with small changes and is complete.)
2. Positivity (Lemma 2.2) has a short proof: up to cos α and a power of |y||z| the kernel is −(y·∇_y)(z·∇_z) log|y−z|², whose form is a square by a Gaussian integral; the multipliers follow from Hecke's identity.
3. The comparison of the vertex sums is two-sided and uses the partial sums of the power series of G, with the rate n^(−1/2).
4. Proposition 7.2 states the main inequality for every measure with bounded support and growth, before the boundedness of operators is used.
5. Not in the paper: remarks on integer s beyond one paragraph, the comparison with forms of higher degree, the quantitative form of Proposition 1.5 (blind reconstruction, Section 5).

## Notes

- The merge was done by the second paper auditor, who is also the author of the blind reconstruction of the target.
- Outdated sentence in another final paper: `paper/riesz-square-function/main.tex`, Section 1.8, calls "the intermediate problem of [JN16, p. 3]" open for the pairs that are left. It is solved here for all non-integer s. *(Done on 22 December 2026, 19:35 PT: dated note in the paper.)*
- Sources: Theorem 1.1 and the quotation of [JN16], [JNT18, Theorems 1.3, 3.1], [JNRT20, Theorem 1.1], [JN19, Theorem A.1], [CP16, Theorem 1.1], [CMPT12], [CPT16, Theorem 1.1], [DT26, Theorem 1.2], [ENV14, Section 22] were read at the source by at least one auditor or at the merge. Not accessible: [MPV05], [Mat95], [Ste70], [Dav91] (standard statements). Bibliographic data: compared with Crossref by both auditors.
- Searches of 22 December 2026 (target report, hostile audit, blind reconstruction, both paper audits): no earlier work on the class of all homogeneous kernels for 1 < s < d−1.
