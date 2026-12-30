Curated by Paata Ivanisvili

# STATUS — paper/constant-section-perimeters-r3

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:19 PT: a later preprint on bodies of revolution, a dead link

The subsection on what remains open names a later preprint of Zh. Wang (28 December 2026, DOI 10.5281/zenodo.25743614, not refereed; statement read, not checked by us) on two convex bodies of revolution with different axes. The reference to the companion paper now names version 2.4. The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `c0940d0145579c36db847e5ed6617306`, `main.pdf` md5 `c1033adf01b0026c89443dfadc22f59d`, 15 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `25541414b869de1a2749025308539a79`, `main.pdf` md5 `5d17f9963f7391f8aedc78e7ee3219af`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Title:** *Origin-symmetric convex bodies with constant perimeters of central sections are balls*. 15 pages, 15 references, `amsart`. Merged 22 December 2026, 15:12 PT.
- **Problem:** N114 (Gardner's Problem 7.6 in the case in which one of the two bodies is a ball), solved; since 28 December 2026 recorded as solved in the literature. **Target:** `targets/central-section-perimeters-3`, part 4 (`AUDIT.md`: Theorem 10 and Corollary 11 are verified).
- **Results:** Theorem 1 = Theorem 10 of the target = Main Theorem of the sheet. Corollary 2 = Corollary 11 (sections by two-dimensional subspaces of ℝⁿ). Nothing else is claimed.
- **Credit added, 22 December 2026, 16:48 PT:** the subsection "What remains open" names convex bodies of revolution as a second known case (A. Vázquez Velasco, 19 December 2026, not refereed, not checked by us). No theorem, number or proof changed.
- **Note added, 28 December 2026, 12:15 PT:** the theorem of Howard, Nazarov, Ryabogin and Zvavitch on bodies of revolution, as it is reported in the literature for two bodies, needs a further assumption (see `paper/central-section-perimeters`, version 2.2, remark after Theorem B′). The subsection "What was known" says so. This theorem is not used here. No theorem, number or proof changed. The new sentence was not read by the paper auditors.
- **Note added, 28 December 2026, 13:43 PT: there is a second proof, by others.** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT; unrefereed; proof read by two automated readers of this project, no gap found), prove without a computer that an origin-symmetric convex body in ℝⁿ, n ≥ 3, is a ball if, for one k with 2 ≤ k ≤ n−1, all its sections by k-dimensional subspaces have the same surface area. This contains Theorem 1 and Corollary 2. The proof of this paper was recorded on the same day at 13:57 PT, before that preprint was public; it is different. The abstract and Sections 1.2 and 1.4 say so. Section 1.1 now also says that the symmetry cannot be omitted: the second preprint of these authors on central sections, *Counterexamples to uniqueness from the surface areas of central sections*, Hexagon 2612.06353v1 (23 December 2026; unrefereed), Theorem 1 (proof checked by one automated reader of this project, no gap found). Two new references. No theorem, number or proof changed.
- The text that both auditors read is draft 1, `main.tex` md5 `1be22960086bfe55fde1dfd396fed972`. Every change since then is in `REVISIONS.md` with the old and the new text; applied to draft 1 this list gives the final `main.tex` exactly.

| File | md5 | |
|---|---|---|
| `main.tex` | `25541414b869de1a2749025308539a79` |  |
| `main.pdf` | `5d17f9963f7391f8aedc78e7ee3219af` | 15 pages |
| `REVISIONS.md` | `29fe0cf88609fa394343cfb613ad714c` |  |
| `audit1.md` | `b7dd95d87e1b3bfd1d44d3876021b4cc` | ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 4 MINOR (state of 15:12 PT; one extra run of the auditor was still going on). *Update (22 December 2026, 23:37 PT):* final version of 15:23 PT, md5 `b63c441cbbcab434aa3d9d8e85928011`; this run is finished, see Proposition 5.3 below |
| `code_audit1/fixes.diff` | `3b8dc9aa587882aece190458b8fcfe63` |  |
| `audit2.md` | `8d7b02cdf6fa4b36e2e9b67c4f6e0dba` | ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 11 MINOR |
| `code_audit2/fixes.diff` | `cab51a3b712decbc348ad4bdfe2daf2f` |  |
| `anc/run_all.sh` | `a5bdbd7d2f55ec9f910f6445b916caf3` |  |
| `anc/gen_tables.py` | `496bca9d8ea4a9897da64b8e0980fb38` |  |
| `anc/iv.h` | `9a2f4317aa8d450f581fd60fa4c5c37b` |  |
| `anc/verify_lower.cpp` | `a9e6498d946f0b6488f803e67a9c6102` |  |
| `anc/verify_point.cpp` | `88177c7b8a252b317304e575fc4a6587` |  |
| `anc/certificate.txt` | `cb831e0789ef12df5b11adf1e14a6c8e` |  |
| `anc/lower_table.txt` | `2366fb249fd15b5c218753d976824384` |  |
| `anc/mu_table.txt` | `0c7d0d5587556b83b2d4e97da57d08de` |  |
| `anc/gen_tables.out` | `ed34b0aff6525c3783ab6e9a93cc6dc7` |  |
| `anc/verify_lower_1.out` | `540406bd41581d21e6007e9932de29a5` |  |
| `anc/verify_lower_2.out` | `183b4ea7902025862a94e485cb1235ec` |  |
| `anc/verify_point.out` | `f3a457e54a673279b1b1b8eb69fd85cf` |  |
| `anc/README.md` | `7f6b058f8adf41620d8f0cd7c48b8fb9` |  |
| `anc/tests/check_formulas.py` | `a3dbd80f8b8652c429bc5db443f905c1` |  |
| `anc/tests/check_formulas.out` | `2bba5a6dfd40b5a61cce9b9bdc7b96bc` |  |
| `anc/tests/verify_point_2.py` | `0629919757a243a15315595789f83af5` |  |
| `anc/tests/verify_point_2_a.out` | `ddf76b0c8c22309023c862aee50c14cc` |  |
| `anc/tests/verify_point_2_b.out` | `907e0f5f3a192e7d0d2aef5bb5243bc0` |  |
| `checks/planar_cells.out` | `e6e50417054bae84953c7dc1699ddd84` |  |
| `checks/planar_cells.txt` | `a8c5b590dc75a0483ea44ef28e52b5a6` |  |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build.

## The merge

All fixes of both audits are applied. No theorem number, no equation number, no program and no table changed (only one comment in `anc/run_all.sh`). The most visible changes: the theorem on bodies of revolution is quoted with its hypotheses (audit 1, MINOR 1); the hypothesis that K is not the unit ball is gone, so the proof is direct (audit 2, m6); Section 8 says where the rounding mode is changed and that a build without optimization gives the same numbers (audit 1, MINOR 3). The merged paper was read once from the first to the last page.

**Points where the two audits differ, or where other words are used**
1. Sample values after Proposition 5.3: audit 1 rounds every value to the nearest number, audit 2 rounds the lower bounds down and the upper bounds up. The version of audit 1 is used; the text calls them "some values", and the shorter version is correct.
2. The last lines of the output files (audit 1, MINOR 4 = audit 2, m11): text of audit 2.
3. Audit 2, m5 (star bodies with C¹ radial functions): the sentence now says "non-convex", because Theorem 1 covers the convex ones, and it cites [CSP, Corollary B.1] for bodies of revolution. Audit 2, m8: other words, same content.
4. Follows from m7 (A is only measurable): "supremum norm" instead of "maximum norm" at the end of Section 4.2.
5. [CSP] is cited in version 2.3 (since 28 December 2026; before that in versions 2.1 and 2.2). Its theorem numbers are those of version 2.

## Who has checked what

| Statement | Author | Checked by |
|---|---|---|
| Lemma 2.1, Section 3, (4.4)–(4.7), Proposition 4.1, Lemmas 5.1 and 5.2, Section 7 | second blind reader of the target (`blind_reconstruction_B4.md`, md5 `a26bee870d7a559f6c84655d0f895ada`) | the recorder of the target; the writer of the paper; both paper auditors, every step derived again. Audit 2 is by the author of the other blind proof (`blind_reconstruction_A4.md`), which has another reduction |
| Proposition 5.3 (computation) | second blind reader | program read line by line by the writer and both auditors and run again, also without optimization (audit 1: all intervals). *Second proof of the same table:* `checks/planar_cells.out`; *third proof, by the two auditors together, with two other reductions and programs:* ρ₀ ≥ 1.1 in audit 1 (`code_audit1/own_lower.cpp`), ρ₀ ≤ 1.112 in audit 2 (`code_audit2/own_table.cpp`, `own_table_compare.py`). *Update (22 December 2026, 23:37 PT):* the program of audit 1 has also finished ρ₀ ≤ 1.1 (138539 and 59713 cells, all accepted; `own_lower_3.txt`, `own_lower_5.txt`), so it proves the whole table by itself |
| Proposition 6.1 (computation) | second blind reader | the same; second rigorous verification by the writer (`anc/tests/verify_point_2.py`) and a third one by audit 1 (`code_audit1/own_point.cpp`), which starts from (4.2), (4.3) and not from (4.5)–(4.7) |
| the theorem itself | | two further complete proofs with other multipliers, other planar bounds and other programs: `constructor_A4.md` (hostile audit VALID) and `blind_reconstruction_A4.md` |

## Which proof is in the paper

The proof of `blind_reconstruction_B4.md`, not the one of `constructor_A4.md`. Reasons: a shorter reduction for the planar bounds (Lemmas 5.1 and 5.2, one page each); both finite verifications are interval arithmetic with directed rounding, about 2 minutes of processor time in total; the bound ρ ≥ 0.577 is proved by hand; 42 nonzero multipliers (Table 1) instead of 66. The two sentences H1 and H2 that the hostile audit of the target requires belong to the constructor's lower planar bound and do not apply here.

Changes with respect to `blind_reconstruction_B4.md`: the facts quoted there from earlier parts of the target are proved in the paper (Lemmas 3.1–3.3, mollification in Section 7); the notation; the programs have a new layout, with the same algorithms and the same numbers of rectangles and boxes.

`checks/` is not part of the paper: it is the second proof of the table of Proposition 5.3 by the program `targets/central-section-perimeters-3/code_PL/lower.cpp` (compiled with `-DMUSTAR=0.577`), whose reduction is not explained in the paper.

## Not in the paper, on purpose

- Stability and the remarks on hyperplane sections in ℝ⁴ (`NOTE_A5.md`): one author, not checked.
- The comparison problem for two bodies and the results on largest sections (sheet N114, "Previous results"): other questions.
- The other two proofs. They are mentioned here only.

## For other texts

- `paper/central-section-perimeters` (version 2.3) and `paper/section-perimeters-nonuniqueness` have dated notes that the question is answered; both cite Theorem 1 of this paper.
- The sheet N114 names this paper.

No git command that writes was run.
