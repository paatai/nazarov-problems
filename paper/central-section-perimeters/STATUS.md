Curated by Paata Ivanisvili

# STATUS — paper/central-section-perimeters, version 2.4

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## Version 2.4 (15:19 PT, 29 December 2026): a later preprint on bodies of revolution, a dead link; the paper stays FINAL

The remark after Theorem B′ names a later preprint of Zh. Wang (28 December 2026, DOI 10.5281/zenodo.25743614, not refereed; statement read, not checked by us) on two convex bodies of revolution. The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `4d7becc92f269c796af475fde103a008`, `main.pdf` md5 `b20dc73fa198f767394f6075e0ea563b`, 25 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `4258e8d87e1b86674a9692bd98c5ec87`, `main.pdf` md5 `ece76d438f18a9dc7f6392e360b0a18f`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- **Note of 28 December 2026, 13:43 PT (version 2.3):** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT; unrefereed; proof read by two automated readers of this project, no gap found), prove without a computer, in all dimensions, that an origin-symmetric convex body is a ball if all its central sections of one dimension k ≥ 2 have the same surface area. This contains the statements of Theorems 1 and 3 and of the first sentence of Corollary B.1(a), which were found independently, with other proofs (Corollary B.1 on 9 December, Theorems 1 and 3 on 22 December, 08:22 PT). It does not contain Theorems 2, A, B, B′. The abstract, Sections 1.1, 1.2 and 1.6 (new dated note) and Section 10 say so. Sections 1.2 and 1.6 also cite the second preprint of these authors on central sections, *Counterexamples to uniqueness from the surface areas of central sections*, Hexagon 2612.06353v1 (23 December 2026; unrefereed): Theorem 1 there shows that the symmetry cannot be dropped, and Theorem 2 contains nonconvex star bodies like those of Theorem C for all n and k (Theorem C is of 9 December). Two new entries, [RTYZ] and [RTYZb]. Old and new text: `REVISIONS.md`, section "Version 2.3". No theorem, number or proof changed.
- **Note of 28 December 2026, 12:15 PT (version 2.2):** the theorem of Howard, Nazarov, Ryabogin and Zvavitch, as it is reported in the literature for two star bodies of revolution, needs a further assumption: a draft of A. Vázquez Velasco (13 December 2026, not refereed; proof read by one automated reader, no gap found) gives two different such bodies with C^∞ radial functions and equal section perimeters. Sections 1.2, 1.4 (new paragraph after Theorem B′) and 1.6 say so; one new entry [Vaz26] in the bibliography. Old and new text: `REVISIONS.md`, section "Version 2.2". No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Still 24 pages. Version 2.1 had `main.tex` md5 `6b01c185bbd71f54414900400a31b563`, `main.pdf` md5 `459b2dc80e61a7651faa41061a90c4af`.
- **Note of 22 December 2026, 15:09 PT (version 2.1):** the existence question (E) is answered for all origin-symmetric convex bodies in `paper/constant-section-perimeters-r3` (Theorem 1; computer-assisted). The sentences of this paper that called it open are replaced: abstract, Sections 1.1, 1.3 and 10 (question 1); one new entry [CP] in the bibliography. Old and new text: `REVISIONS.md`, section "Version 2.1". No theorem, proof or number changed, still 24 pages. Version 2 had `main.tex` md5 `f8b471729738f9af24b3485da1401ea4`, `main.pdf` md5 `e3c387512af880bb3478dd7252ac97b8`.
- **Title** (unchanged, because other texts cite the paper by its title): *Perimeters of central sections near the ball: local uniqueness, bodies of revolution, and non-convex examples*. 25 pages, 27 references, `amsart`. Merged 22 December 2026, 10:03 PT.
- **Problems:** N114 (existence form of Gardner's Problem 7.6; solved by arXiv:2612.37613 and by `paper/constant-section-perimeters-r3`) and N115 (uniqueness form; answered negatively in `paper/section-perimeters-nonuniqueness`).
- **Targets:** `targets/central-section-perimeters-3` (Theorems 1–3, Proposition 8.13), `targets/central-section-perimeters` (Theorems A, B, B′, C).
- **Version 2 replaces version 1.1** (18 pages; version 1 was final since 9 December 2026, version 1.1 added a dated note on 22 December). Version 1.1 calls questions open that are answered here. It is kept in `version_1_1/` (`main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, `code/`). `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code/`, `code_audit1/` and `code_audit2/` in this folder belong to version 1.
- The draft that both auditors read is `main_v2.tex`, `main_v2.pdf`, with `STATUS_v2.md` (sources with md5, numbering, what is new in the text). All changes since then, with the exact old and new text, are in `REVISIONS.md`, section "Version 2".

| File | md5 |
|---|---|
| `main.tex` | `4258e8d87e1b86674a9692bd98c5ec87` |
| `main.pdf` (25 pages) | `ece76d438f18a9dc7f6392e360b0a18f` |
| `AUDIT_paper_3_1.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 5 MINOR) | `57ce4b4e1e9c4afe79ce716ee94c46fd` |
| `AUDIT_paper_3_2.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 6 MINOR) | `eb0400afa4b61a40a3a4926f7213bea0` |
| `code_audit3_1/fixes.diff`, `code_audit3_1/optional.diff` | `45299db95b4460a8256406dad3e6344d`, `eddbb44c3fe0f3cfc7cd102ba484b8b4` |
| `code_audit3_2/fixes.diff` | `d8efbeefc04518bb7076ea02c3a76bea` |
| audited draft `main_v2.tex`, `main_v2.pdf` | `7ba1fb86f93c93a7946286742697f746`, `e5d64bfedebc0bc171fbc8b9644bc472` |
| `version_1_1/main.tex`, `version_1_1/main.pdf` | `af30f4f61698a2f28c41a72aaec96215`, `f5e7a275495d7a14b09271736b9439d6` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build.

## Results, and who has checked what before the paper audits

| Statement in the paper | Source | Checks |
|---|---|---|
| **Theorem 1** (near a ball, all n ≥ 3; sections of dimension i) | part 3: Theorem 7, Corollary 8 | hostile audit A3 (constructor's proof) and blind reconstruction A3 (own proof), both VALID. The paper has the proof of the blind reader; it was also read line by line by the author of the hostile audit |
| **Theorem 2** (two bodies, two-sided stability) | part 1: Theorem 2 in the stronger form of the blind reader | author: blind reader; second reader: author of the hostile audit; VALID |
| **Theorem 3** (polars of zonoids; neighbourhood), **(1.1)** = Proposition 9.6 | part 2: Theorems 4, 5, Proposition 6 | hostile audit A2 and blind reconstruction A2, both VALID. The paper has the proof of the blind reader |
| **Proposition 8.13** (the hypothesis on K₁ is needed) | part 1, remark | author: blind reader; second reader: author of the hostile audit |
| **Theorems A, B, B′, C, Corollaries A.1, A.2, B.1** | version 1.1 | both checks of the first target (Theorem B′, case (ii) of Theorem B and the zone-local forms: hostile audit only) and both paper audits of version 1 |
| **Remark 9.7** (room in inequality (1.1)) | new in this paper | before the paper audits the writer only; complete proof in the remark. The target has a computer-assisted variant with the constant 1/200 (one reader) |

Both paper auditors read every proof of the paper line by line and found all of them complete and correct, also those that only the writer had seen (Section 7 with (7.4) and Lemma 7.9, Lemmas 3.5, 3.7, 4.1, 8.5, 9.3, Remark 9.7). The theorem numbers 1, 2, 3 are those of the sheet N114.

## The merge
Fixes: Theorem 3, second statement, made unambiguous (M1 = F1); hypotheses added or made precise after (1.1), in Corollary B.1(a), Section 1.2, Section 7.1 and Remark 9.9 (F2–F6); two sentences on open questions that said too much (M2, M3); references for the theorem of Jörgens (M4; at the merge the theorem of [JX14] was read in the arXiv version, and the data of [JX14] and [Jör54] were compared with Crossref; [Jör54] itself was not opened); one symbol in Remark 4.2 (M5). No other change of a theorem, and no change in a proof. The merged paper was read once from the first to the last page.

**Deviations from the audits**
1. M1 and F1 are the same correction in different words; the text of F1 is used.
2. M2 is applied in other words ("there are star bodies … that are not balls" instead of "the answer is negative"), because Section 1.4 says that the existence question has the answer "yes" for these bodies.

**Not applied** (optional, needs a decision)
1. `code_audit3_1/optional.diff`: if K ⊂ ℝⁿ, n ≥ 3, is origin-symmetric and convex, K° is a zonoid, and all sections by two-dimensional subspaces have the same perimeter, then K is a ball. One author; the merger has read the proof and found it correct.
2. Audit 3_2, Section 4 (O1–O3), and the suggestion of audit 3_1 to name Lemma 4.3 of [Str81].

## For other texts
- The sheets N114 and N115 name this version.
- `paper/section-perimeters-nonuniqueness/main.tex` cites Theorems A and C and Corollaries A.1 and B.1 of this paper (numbers unchanged). Its entry [P2] is the sheet N114; it could cite Theorems 1 and 2 of this paper instead (same numbers).

No git command that writes was run.
