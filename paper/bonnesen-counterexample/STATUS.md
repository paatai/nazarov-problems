Curated by Paata Ivanisvili

# STATUS: `paper/bonnesen-counterexample`

**Title:** A negative answer to Bonnesen's question on maximal sections and projections
**Pages:** 19 (`amsart`, 23 references, one figure)
**Target:** `targets/constant-sections-projections/` (problem N109, recorded as disproved on 22 December 2026, commit 42fdc4de)
**Status: draft 1, before the paper audits** (22 December 2026, 03:31 PT). The results are verified (two hostile audits and a blind reconstruction, all VALID); the text of the paper has not been audited.

**md5**
- `main.tex`: 0b28e9a02698fd707e4c5ccc960ee24e
- `main.pdf`: fd37d463eb58157e3e47d80578d1393c

Compilation: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.pdf` was copied here. No computation is used in the proofs, so there is no folder `code/`. No git command that writes was run.

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1 (d ≥ 3, d ≠ 4: non-congruent bodies of revolution near the ball with equal M and P; polynomial K₁ of degree 9; family K₂(c), pairwise non-congruent) | hostile audits A and B, blind reconstruction (level 1): VALID |
| Corollary 1 (every d ≥ 2) | Theorem 1; d = 4 is Theorem 2 of Nazarov, Ryabogin and Zvavitch (2013); d = 2 is classical |
| Theorem 2 (d = 3: zero divisors of the bilinear form B) | the same three checks: VALID |
| Remark 6.4 (d = 4: ν(y₀) = 1 at every double zero, exactly) | audit B, derived again when N109 was recorded; complete proof in the remark |
| Remark 8.1 (Theorem 2 for all d ≠ 4; for d = 4 no such pair with a polynomial) | first part: blind reconstruction, and the printed proof is for general d; second part: blind reconstruction only; complete proof in the remark |
| Section 1.4 (a), c_L → 0 | **new in this text**; it follows from Theorem 2 by approximation; not checked by anybody else |
| Remark 8.2 (Theorem 2 as the limit ε → 0) | new wording; explanation only, not used |

## Which proof is printed

The proof of the constructor (`constructor_A.md`, Sections 1 to 7 and errata), because both hostile audits read it line by line and it is shorter: one weighted contraction instead of the compactness and index argument of the blind reconstruction. Its use of the Nash–Moser theorem is by citation (Hamilton 1982; the numbers and hypotheses were compared with the text of that paper).

**Changes against `constructor_A.md`** (no step of it is wrong)
1. Lemma 3.2, directions with x < 1/8: the slab argument of the blind reconstruction replaces the local argument on boundaries; the statement on the normals is now Proposition 2.4 (vi).
2. Lemma 4.3 (the relations at z = 1) is stated and proved for every body near the ball, since Section 6 needs it in this form (in the report this is a remark).
3. The conventions (T1) to (T3) on tame maps are now Lemma 7.4 with a proof, and Lemma 7.5 lists the maps one by one. The extension of y₋ beyond x = 1 (needed for the inverse function at z = 1) is explicit.
4. Section 8 is written for general d, with m in place of 1/2.
5. New notation: Δ, β for δ_*, β_*; α for A = a′; Ξ for Q in (A4); S_H for the section volume A_H.
6. Fixes of the audits: A-R1 (evidence for the sentence of the workshop report, Section 1.3), A-R2 (even d), B-F1 (credit to Ryabogin and Yaskin, with Gardner–Volčič and Goodey–Schneider–Weil), B-R1 (pairwise non-congruent), B-R2 (d = 4). B-R3 (numerical size of the parameters) is not in the paper.

The printed formulas (2.5), Lemma 2.5, (4.1), (4.4), (4.5), the formula in the proof of Lemma 4.2, (6.3), (6.4) and Lemma 6.2 were tested once more, coded from the printed text (d = 3, 5, 6; exact arithmetic for Lemma 6.2): no discrepancy.

## Sources (md5)
- `targets/constant-sections-projections/constructor_A.md`: 95c1cc6bc182dd4219088fb97a425c9a
- `targets/constant-sections-projections/audit_hostile_A.md`: 95c9b85fe3f6ae2bcb34df597e4f5b0d
- `targets/constant-sections-projections/audit_hostile_B.md`: 5f02a29159d7fdf1817d300356654303 (final version, 03:10 PT)
- `targets/constant-sections-projections/blind_reconstruction_A.md`: d2d3abdd383437e4a3f4312c2ba80155
- `paper/bonnesen-klee-uniqueness/main.tex` ([Iv]; version 1.1): 32bca46edada5e2fe81374f9f0c687d7
- `paper/bonnesen-sections/main.tex` ([CS]): bbd9a1f00c70bd89150ef835094033e5

## Marked place for the complements
In `main.tex`, after Section 1.4, a comment ("PLACE RESERVED FOR THE COMPLEMENTS") says what belongs there and which open questions of Section 1.6 have to be changed. Nothing from `targets/bonnesen-complements` is used or announced. At 03:31 PT its hostile audit had a first complete version (all claims VALID, with fixes of wording; a second reading was announced for 05:45 PT) and its blind reconstruction had positive verdicts, but neither was final.

## History and literature
- The quoted passages were read in the sources: Bonnesen, Math. Ann. 95 (1926); Gardner–Ryabogin–Yaskin–Zvavitch (2012: introduction, Theorem 3.1, Section 4); Nazarov–Ryabogin–Zvavitch (2013; 2014: introduction); Ryabogin–Yaskin (2013: Section 2); Ryabogin–Yaskin–Zvavitch (survey: Question 10); Sections 6 and 7 of the survey of 2023; Gardner's update of 14 September 2026 (pages 5, 36, 37); Hamilton (1982; the parts that are used). Bibliographic data: Crossref, except the Danish paper of 1926, the book of 1934 and the paper of Klee of 1971 (as in Gardner–Ryabogin–Yaskin–Zvavitch).
- **Not seen:** the text of 1929, page 51 of the book of Bonnesen and Fenchel, Bonnesen's Danish paper of 1926, the two papers of Klee, Gardner's book (theorem numbers as in the companion papers), Makai–Martini and Makai–Martini–Ódor (statements as on the sheet N110). For the date 1929 the paper quotes Nazarov, Ryabogin and Zvavitch and says so.
- Found on the way: Bonnesen's paper of 1926 (p. 271) already contains the case of equal constants (all maximal sections and all projections have the same area: the body is a ball, by a theorem of Blaschke). This credit is in the new paper; it is missing on the sheet N110 and in `paper/bonnesen-sections`, where a remark of the survey of 2013 is quoted.
- Reservation of audit B: the report of the workshop 26w5574 says that harmonic analysis "has led to the resolution of" problems including "the Klee and Bonnesen problems". We read this as the even dimensions, and the paper says so (Section 1.3). Audit B recommends to ask one of the authors of that report before the result is announced as new.

## Points that a referee should check first
1. Proposition 6.3: condition (A4), the order of the choices (C₁, C₂, c_*, σ_d; then y₀; then ε), and the exact double zero.
2. Proposition 5.1: Step 0 (uniformity), Step 3 (smoothness, the case k = 0) and Step 4 (tame estimate).
3. Lemmas 4.2 to 4.4: signs, the relations at z = 1, and what does not depend on ζ at y₀.
4. Lemmas 7.3 to 7.5: tame spaces and tame maps on boxes; this part is written in more detail than in the audited report.
5. Lemma 3.2 for directions close to the axis.
6. Section 1.4 (a), last sentences (c_L → 0), and the description of the even-dimensional construction in Section 1.3.

## Follow-up outside this folder (not done)
- Sheet N109, last paragraph of "Our progress": the sentence on the earlier paper ("... calls the question, and (i) for smooth functions, open") is outdated since version 1.1 of that paper. Proposed text: `(\texttt{paper/bonnesen-klee-uniqueness/main.pdf}, version~1.1, 16~pp.; version~1 passed two independent paper audits).` The new paper should be added there after its audits.
- `problems.yaml`, N109: in `our_status` the words "(the paper on these results still calls the question open)" are outdated; `papers` should become `[bonnesen-counterexample, bonnesen-klee-uniqueness]` when this paper is final.
