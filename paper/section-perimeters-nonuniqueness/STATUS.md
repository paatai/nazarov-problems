Curated by Paata Ivanisvili

# STATUS — `paper/section-perimeters-nonuniqueness/` (N115; relation to N114)

**Status: DRAFT 1, waits for the checks and for two paper audits.** (The checks of the target are recorded as VERIFIED in its `AUDIT.md` since 06:34 PT; hostile audit B was still open at that time.) Written on 22 December 2026, 05:20 PT to 06:53 PT.

Title: *Origin-symmetric convex bodies are not determined by the perimeters of their central sections* (amsart, 21 pages).
Target: `targets/central-section-perimeters-2`.

| File | md5 |
|---|---|
| `main.tex` | `d90d9ed5dfb36b0ecc43a28c4a4d3c7a` |
| `main.pdf` | `61ec19553bf0c3ca4de90f35f2d8c5c5` |
| `code/check_formulas.out` | `29ea395be98ba18a45d912bdbf81b690` |
| `code/check_formulas.py` | `dc96037744fb864b77db74a6fee994b7` |
| `code/constant_perimeters_search.out` | `c5f330eda6ae8798842bd9849d9db385` |
| `code/constant_perimeters_search.py` | `5cafc75fb2889126c08948100062baf8` |
| `code/figure_data.out` | `c180c464218a6fbaa5a9d6717bd87749` |
| `code/figure_data.py` | `0594d246511531e34908809ef72ddc61` |
| `code/long_body_check.out` | `906705151fb2c144eb09db594315fa81` |
| `code/long_body_check.py` | `f79332b38c00ebb2520aa968df69e91e` |
| `code/pair_aspect3.out` | `8892dd4284c9779948448a104ac736af` |
| `code/pair_aspect3.py` | `b1ab600a4558021f9512442c172edd85` |

Sources used: `constructor_A.md` md5 `fc09eb04138bbc0236feb6e4db0fd3e3` (the frozen text with md5 5dd7358867eaae64d3d3e33e6ea75544, with the appended errata), `NOTE_N114.md` md5 `2b276b1303d2c14ab1ad0358aa05e693`, `audit_hostile_A.md` md5 `26f6b5d942326773ae03f4ec4231aca9`, `audit_hostile_B.md` md5 `b980334dbf8631df3e3e7671de23df1a` (state of 06:47 PT), `blind_reconstruction_A.md` md5 `c3412beb69cfc2ac76fd6a97b6faa53a` (state of 06:40 PT), `AUDIT.md`. All three checks: every claim VALID, no required fix; their additions and corrections of wording that concern the paper are included.

## Results
- **Theorem 1.** (a) There are origin-symmetric convex bodies K_1, K_2 in R^3 with C^infinity boundaries of positive curvature and with equal perimeters of all central sections such that K_1 is a body of revolution and K_2 is not; uncountably many pairs, arbitrarily close in C^m. (b) All images of K_2 under rotations about the axis of K_1 have the same perimeters, and uncountably many of them are different.
- **Theorem 2.** Uniqueness fails at first order: at some body of revolution the linearized operator has a nontrivial even smooth kernel element.
- **Proposition 3.1.** A zero of odd order of a finite determinant along a path of bodies of revolution gives pairs of bodies.
- **Proposition 3.2 (not in the report, see below).** For an open dense set of bodies the linearized operator is injective, and near such a body uniqueness holds.

## Differences from the report
1. The parts of Theorem 1 have changed places: part (a) here is part (b) of the report. The other part now follows from it in a few lines (this shorter way is in both hostile audit A and the blind reconstruction). So the spaces X_n^- of the report are not needed.
2. The last sentence of Theorem 1(a) is sharper than in the report: the pairs converge to one body K_0. ("Arbitrarily close to each other" alone would be trivial, because one can dilate a pair.)
3. **The Nash-Moser theorem is not used any more.** Following Section 1 of the blind reconstruction, Lemma 2.4 shows that the perimeter map is analytic from H^k to H^{k+1/2} (integration by parts along the circles), so the implicit function theorem in Banach spaces is sufficient in Proposition 3.1; the smoothness of the solutions is Step 3 of its proof. The text is written for gauge functions, and the smoothness is proved with a bordered operator instead of a calculus for weights of finite smoothness.
4. Lemma 2.3 (ellipticity) is proved with the explicit kernel of the operator R T_omega on the projective plane, not with Egorov's theorem.
5. Smoothing (Section 8.3): the second derivative is changed only inside (0, v_c), so the body coincides with the exact spherical ends for z/rho >= v_c. This simplifies Lemma 9.1.
6. **New, not covered by the checks of the target; to be checked by the paper auditors:** Proposition 3.2 (for an open dense set of bodies the perimeter map is a local diffeomorphism; short complete proof; not used elsewhere); Remark 7.2 (why the mode 2 does not work; not used); in Section 1.3 the remark that the central section of a symmetric body has the largest perimeter among the parallel ones; in Section 1.5 the remark that a negative answer in dimension n implies one in dimension n-1 for the same k and i.
7. No theorem for dimensions n >= 4 or for other intrinsic volumes: the proof does not give one. Section 1.5 says what is missing.
8. The change of sign (Sections 5 to 9) follows the report. The blind reconstruction has another proof of it (long ellipsoids of revolution); it is not in the paper.
9. Two readers who saw only the draft found no error in the proofs; their minor points are included.

## The paper audits and the present text
Paper audit 2 (`AUDIT_paper_2.md`, 06:23 PT: ACCEPT WITH FIXES, 6 MINOR) and the start of paper audit 1 refer to an earlier state of the draft (`main.tex` md5 4ee8babfc10c378d333d80a5b9ac9eb8, 05:53 PT). All six points of audit 2 are included in the present text, so its `fixes.diff` must not be applied. **Changed since that state, to be read again by both auditors:** Section 2.1 (spaces W^m), Section 2.2 (Lemmas 2.2 to 2.4), Section 3.2 with the proof of Proposition 3.1 (no Nash-Moser theorem), Proposition 3.2(ii), Theorem 1(a) (last sentence) with Step 5 in Section 10, and the sentences in Sections 1.3 and 1.6 that belong to these changes. The other changes are corrections of single words and estimates (Lemma 5.1, Section 6.1, Lemma 6.3, Remark 7.2, Lemma 8.2).

## What a referee should check first
1. Lemma 6.3 (decay along the side, uniform in the length) and Lemma 9.2 (limit of the determinant).
2. Section 8.4 (the two orthogonality relations at the spherical ends).
3. Proposition 9.3: only necessary conditions at the poles are used, together with the index 0.
4. Section 10, Steps 2 to 5 (parity argument for the higher modes).
5. Lemma 2.4 (no loss of derivatives) and Step 3 of the proof of Proposition 3.1 (smoothness).

## Literature
Checked on 22 December 2026: Crossref data of the cited articles and books; the text of [ANRY23], [RYZ13], [RY13], [Yas10], [Rus08], [Gar26] for the quotations and numbers; [SSV12] for Theorems 6.2 and 7.3; [Qui80] for Theorem 2.1. [Gar06] is cited after [Rus08], [Yas10] and [RYZ13] (Problem 7.6, Theorem 7.2.3, Corollary 7.2.7). [HNRZ] is unpublished and was not seen. Searches (web, arXiv) found no earlier answer to the question.

## Numerics (Section 11; evidence only, not used in the proofs)
`long_body_check.py` was written for the paper and does not use the code of the target folder; the other scripts are cleaned copies. The data of Figure 1 come from `figure_data.py`. All outputs are stored as `*.out`; each script runs in at most two minutes on one core.

## Earlier paper
`paper/central-section-perimeters` has a dated note (version 1.1; exact changes in its `REVISIONS.md`). It cites Theorem 1, Theorem 2 and Lemma 2.3 of this paper. If a check fails, restore its version 1, revision 1.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. Acknowledgments: the prescribed sentence, once. No git command that writes was run.
