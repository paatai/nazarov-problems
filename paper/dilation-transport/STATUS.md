Curated by Paata Ivanisvili

# STATUS: paper/dilation-transport

**Status: version 3, draft, waiting for two paper audits.** 22 December 2026, 02:06 PT.

- Title (unchanged): "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 31 pp. Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56).
- `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41, `main.pdf` md5 dc6b203202b8147611c52cd13ed24d66. Three pdflatex runs (TeX Live 2023): no errors, no warnings, no undefined references, no overfull or underfull boxes; no auxiliary files here.
- Version 2 (24 pp., `main.tex` md5 001e140df6081f847c3ef6f132bc2916) passed two paper audits; its status file is `STATUS_v2.md`. The files `AUDIT_paper_*`, `code_audit1/`, `code_audit*_v2/` belong to versions 1 and 2.
  What changed, with a table of old and new numbers: `REVISIONS.md`, last section.
- Sources of the new part: `targets/dilation-transport-2/` (`constructor_A.md` md5 6a568b03a75d77cf75af53d074edf62b, `audit_hostile_A.md` md5 b2d8c1e2048555634700a06021ca7b78,
  `blind_reconstruction_A.md` md5 b0e211712d7c40b381990285b2c80b68, `AUDIT.md`).

## 1. The new statements and their checks
"Audit" = hostile audit, "blind" = blind reconstruction, both of 22 December 2026.

| Paper | Checks of the statement | Proof that is printed |
|---|---|---|
| Theorem 1.5 (i): Knothe map, cube, n ≥ 2 | audit VALID, blind VALID (two different proofs) | Section 9.3, 9.5; see part 2 |
| Theorem 1.5 (ii): Brenier map, disc, disc times cube | audit VALID, blind VALID (two different proofs) | Section 9.4, 9.5; see part 2 |
| Theorem 1.5 (ii): Brenier map, cube | **two checks:** proof by the blind reader (Section 7 of his report); on 22 December the writer of this version read that proof line by line, with the Lemmas 1–5 that it uses, recomputed all constants and tested them numerically: no gap | Section 9.4, 9.5; see part 2 |
| Corollary 1.6 | audit VALID, blind VALID | Section 9.5 |
| Proposition 9.6 (hypothesis (b) of Proposition 8.10 cannot be dropped) | **audit only** (the audit compared the constructor's example with every hypothesis); the blind reader had no statement of this kind | Section 9.6, complete proof for the set of Section 9.3 |
| "(I_T) implies (H_T), so whole segments do not suffice for these measures" (Sections 1.5, 7.4, Problem 11.3) | noted in the audit; one line | Section 1.3 |
| Lemmas 9.1–9.5 | tools; part 2 | Section 9 |

All results of version 2 are kept with their proofs, which are unchanged; for their checks see `STATUS_v2.md`. What stays open for n ≥ 2 is said in Section 1.5 and in Problem 11.1, in agreement with sheet N105 (partial).

## 2. The proof in Section 9 is new text: please check it line by line
The task was to use the shorter of the two verified constructions. Neither covers everything: the constructor's ripples give no Brenier map on the cube, and the holes of the blind reader lie on the line x₂ = ½, so that C is not
of the form {x₂ ≥ h(x₁)} and Proposition 9.6 does not follow. Section 9 therefore combines the two, which is also shorter than either (6½ pages for all cases):
- from the constructor: ripples of the boundary, the density δ + ε a(θ)(2λ−1), and the slack from the time that a segment spends in C (Lemma 9.1);
- from the blind reader: a fixed model with sideways displacement by one unit, stability by compactness (Lemma 9.2), thin end layers that produce the displacement (Section 9.3), and the strip potential with small jumps of the gradient (Section 9.4);
- new: the potential is written in one formula and treats the disc and the square at the same time (contraction towards the line y₁ = 0); compactness of C by the factor 1−ς.

The writer checked every step by hand and tested the construction numerically (`code/h7_plane_check.py`, evidence only). No second person has read this text. The writer also wrote the hostile audit of the target, so the two paper audits should be done by other readers.

**Where a referee should look first**
1. Lemma 9.1(a): the bound 9τ(t), and that it holds for every t.
2. Lemma 9.2: Step 2 for small t; Step 3 (t > 0, Fatou).
3. Lemma 9.3: the segment stays where h has the periodic form; the perturbed map T′ and the compact sets C^σ.
4. Lemma 9.4: convexity across the dividing lines; the push-forward.
5. Section 9.4: the jumps of the gradient, the image S_i(Ū_i) ⊂ K̄ for the disc near its highest point, the order of the choices N, P, ς; Lemma 9.5: that [x,y] meets only the part of B near one line.
6. Proposition 9.6(1): hypothesis (a) of Proposition 8.10.
7. Section 1.5: that nothing is claimed about proofs with more information or with other maps.

## 3. Other points
- Not in the paper: explicit constants beyond c = 1/6912 in Section 9; other bodies K. (The argument of Section 9.4 seems to work for every planar convex body if the strips are perpendicular to a longest chord. This has not been checked by anybody and is not claimed.)
- Remark 8.12 (needles) still does not write out the approximation steps; the inequality it leads to is Theorem 1.1, and the remark is not used.
- Novelty: "as far as we know" once, in Section 1.8, based on the searches of the targets (22 December 2026: works citing Bobkov–Nazarov, Bobkov 2007, Tsuji; arXiv; web). MathSciNet and zbMATH were not available.
- References: compared with Crossref on 22 December 2026 except [Bob03] and [NSV] (book chapter and Russian journal; data as in version 2). [CGS] is new; its abstract was read.
- `code/`: `p7_check.py`, `h1`, `h2`, `h3`, `h6` belong to version 2 (one theorem number changed in `p7_check.py`, rerun, output otherwise identical); only Proposition 8.9 depends on a computation (`h2_vt_recheck.py`).
- When this version is accepted, the last paragraph of sheet N105 ("Paper: … version 2 … but not Theorem 1") has to be adapted.
