Curated by Paata Ivanisvili

# STATUS — paper/barker-larman-counterexample

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## Version 2.2 (15:26 PT, 29 December 2026): dead links marked; the paper stays FINAL

The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The references to it now say so; commit and date are kept. Nothing else changed. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `63c90adc9136e9a62e74e82883ce31a3`, `main.pdf` md5 `2cd664993a536bfbb69c945843648040`, 28 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `2a3d90e48b47b0ecd69bfb213c89f9ef`, `main.pdf` md5 `5866104ac8073cb8d397cfc56db29bb4`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

**Version 2.1, Tuesday 22 December 2026, 17:15 PT: credits added.** The abstract and Section 1.1 say "also if the inner body is a disc", and Section 1.3 reports that Conjecture 2 of Barker and Larman was shown to be false for other inner bodies on 17 December 2026 (A. Vázquez Velasco, not refereed; we have checked only the planar example). Two references added. No theorem, proof or number changed; the new sentences were not read by the paper auditors. The file table below is that of version 2.1.

**Credit line, Tuesday 22 December 2026, 17:34 PT (version number unchanged).** Section 1.3: the manuscript of 12 October 2026 on all dimensions n ≥ 4, until now mentioned only through [Che26], is cited directly as [EC26]; it is public since 14 October 2026 (not refereed, not checked by us). One reference added. No theorem, proof or number changed. See `REVISIONS.md`.

**One more reference, Tuesday 22 December 2026, 21:22 PT (version number unchanged).** Section 1.3: uniqueness for convex polygons in the hyperbolic plane (Gorkavyy and Kalinin, Results Math. 68 (2015), 519–525), which audit 2 proposed as optional; the statement was compared with the review in zbMATH. No theorem, proof or number changed. See the end of `REVISIONS.md`.

Version 2 (05:24 PT): bodies with **real-analytic** boundaries (Theorem 3, Section 11) in addition to the C^∞ bodies of version 1.

- Title: "Planar convex bodies are not determined by the lengths of their chords tangent to a disc". 28 pages, `amsart`, 27 references.
- Targets: `targets/barker-larman-analytic` (Theorem 3) and `targets/barker-larman-planar-2` (Theorem 1); problem N116.

| File | md5 |
|---|---|
| `main.tex` (1303 lines) | 2a3d90e48b47b0ecd69bfb213c89f9ef |
| `main.pdf` (28 pages) | 5866104ac8073cb8d397cfc56db29bb4 |
| `AUDIT_paper_1_v2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 2) | 5d47c956fb05d2c574acf7b06091ce6b |
| `AUDIT_paper_2_v2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 8) | 1bc5e863c15d1171aef65ba0f43e1bc3 |

Both audits read the draft of version 2 (`main.tex` f2a4716ca0840132d61f1596fdb6ad52, 1289 lines). Both read Section 11 and Remark 12.4 line by line. Neither reports a gap in the proof of a theorem; audit 1 asked for two more clauses in Remark 12.4. The final version of version 1 (`main.tex` c9571e2afa4d85a2b49484b9a7139d30, 20 pages, commit 33850f4c) is contained in it: Sections 2–10 are byte for byte the same.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No proof uses a computation.

## Applied fixes

- **Audit 1:** two clauses in Remark 12.4 (why the multiplier is the same at both fixed points; why the birational map acts on the surface).
- **Audit 2:** M1–M8, wording, notation and one credit (integrable maps of Suris).
- Exact places: `REVISIONS.md`. No theorem and no step of a proof changed.

## Deviations from the audits

One, in wording only (audit 2, M5): "…are unbroken: the integrable maps of Suris" → "…are unbroken; they give the integrable maps of Suris". Not applied, because optional and not in the diff: a reference to Gorkavyy and Kalinin (polygons in the hyperbolic plane). *(Added on 22 December 2026, 21:22 PT.)*

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1, Corollary 1, Theorem 2, Sections 2–10, Remarks 12.1–12.3 | as for version 1, see below |
| Theorem 3 (statement) | target `barker-larman-analytic`: hostile audit VALID, blind reconstruction of level 1 VALID with own complete proof; both paper audits. Formula (1.4): blind reconstruction and both paper audits |
| Section 11 (the proof as printed; it combines steps of the two verified proofs) | both paper audits, line by line, all estimates derived again |
| Remark 12.4 (f is never a trigonometric polynomial) | both paper audits; it is not part of the target |

Numerical evidence, not used in proofs: `code_audit1_v2/` (two pairs of convex bodies, N = 4 and N = 8, whose chords agree up to 5·10⁻⁴⁰), `code_audit2_v2/`, and `code_recorder/`, `code_audit_A/`, `code_blind_A/` in `targets/barker-larman-analytic`.

## Notes

- Outdated sentences in another paper, not changed here: `paper/barker-larman-planar/main.tex` (version 1.2). Line 535, "Are there two different bodies with real-analytic boundaries and equal tangent chords?": yes, by Theorem 3. Line 540, a stability estimate in some class of analytic bodies near √2B: impossible in every class that contains the bodies K_ε and their quarter turns, for instance in the class of line 161. *(Done on 22 December 2026, 19:35 PT: version 1.4 of that paper.)*

---

# Record of version 1

Status of version 1: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Tuesday 22 December 2026, 01:39 PT.

- Title: "Planar convex bodies are not determined by the lengths of their chords tangent to a disc". 20 pages, `amsart`, 19 references.
- Target: `targets/barker-larman-planar-2` (problem N116; Problem 5 in Section 7 of Alfonseca–Nazarov–Ryabogin–Yaskin, *Analysis and geometry near the unit ball*, 2023; Conjecture 2 of Barker and Larman, 2001).

| File | md5 |
|---|---|
| `main.tex` (912 lines) | c9571e2afa4d85a2b49484b9a7139d30 |
| `main.pdf` (20 pages) | 0c39572c4ef41225209043b8bc735abe |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 5; its Section 6: ACCEPT for the merged version 1, md5 c9571e2afa4d85a2b49484b9a7139d30) | 501d4e889afabdc6988753a34aae6c96 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 4) | 1bc6b4f73b6825c2848260385199e007 |

Both audits read draft 2 (`main.tex` cb33d1031f1ee5b1569c01d0ace60dc4). Neither reports a gap. Both confirm the proofs for all N and p and recommend the promotion of the former Remark 11.1 to the main theorem.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No computation is used in the proofs, so there is no folder `code/`.

## Applied fixes

- **Promotion.** Theorem 1 is now stated for all even N ≥ 4 and all p < N/2 coprime to N; new Corollary 1 for every radius r ≥ 1, including the unit disc (the local form of Problem 5); Theorem 2 for all N and p. No proof step changed.
- **Audit 1:** M1–M5. **Audit 2:** M1–M4. Every change, with the exact texts or the place where they are: `REVISIONS.md`.

## Deviations from the audits (wording only; `REVISIONS.md`, Section 4)

1. The unrefereed manuscript of October 2026 on dimensions n ≥ 4 "claims" exact counterexamples (audit 1: "contains").
2. One sentence on the constants merges the two different proposals.
3. The abstract says that the unit disc lies in the interior of the bodies.
4. Section 1.5: "This paper does not decide whether …" instead of "We do not know whether …" (real-analytic boundaries), because an unchecked proof has been proposed; see below.
5. One clause in Remark 11.3, and one line of layout on page 1.

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1 for N = 4, p = 1 | hostile audits A and B (VALID); blind reconstruction of level 1 (VALID, own proof by a different method); both paper audits |
| Theorem 1 for all N and p; Corollary 1 | both paper audits, complete readings with general N and p; independent derivation in `audit_hostile_A.md`, Section 8. No blind reconstruction of the general case |
| Theorem 2 | hostile audits A and B for N = 4; both paper audits for all N and p |
| Proposition 3.1 and Sections 4–10 | hostile audits A and B for N = 4; both paper audits for all N and p |

The wording of the promoted statements is that of paper auditor 1; paper auditor 2 confirmed an equivalent statement (its Section 6) but did not read this wording. The merger read the whole printed text once, and derived Corollary 1, the proof of Theorem 1 and the three remarks in Section 11 again for general N and p.

## Not in version 1

- **A proposed theorem on real-analytic bodies** (`code_audit2/optional_analytic.diff`, about 230 new lines; numerical evidence in `code_audit2/output_bodies_newton.txt`). It would settle the first open question of Section 1.5. It is not described in the audit report, and nobody has checked it. It needs its own audit.
- From the blind reconstruction: for N = 4 the boundary can be chosen to coincide with the circle of radius √2 outside four short arcs.
- The other optional suggestions of the audits (`REVISIONS.md`, Section 5).

## Notes

- `AUDIT_paper_1.md` was finished after this record (02:33 PT): the end time and the summary of its numerical tests (Section 4) are filled in, and a new Section 6 accepts the merged version 1. Its md5 above is that of the finished report (entry corrected on 22 December 2026, 22:35 PT). `AUDIT_paper_2.md` refers to a Section 7 that it does not contain; its verdict, issues and fixes are complete.
- The full text of [BL01] was read by paper auditor 1 and by the author of `audit_hostile_A.md`, not by the merger. The numbers of its theorems and its remark on several invariant curves are quoted from these two readings.
- The bibliographic data were checked by both paper auditors. [Had26b] and [Che26] are unrefereed; [Iv1] is `paper/barker-larman-planar`.
