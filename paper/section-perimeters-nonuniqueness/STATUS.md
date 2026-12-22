Curated by Paata Ivanisvili

# STATUS — `paper/section-perimeters-nonuniqueness/` (N115; relation to N114)

**Status: DRAFT 1, waits for the checks and for two paper audits.** Written on 22 December 2026, 05:20 PT to 05:53 PT.

Title: *Origin-symmetric convex bodies are not determined by the perimeters of their central sections* (amsart, 21 pages).
Target: `targets/central-section-perimeters-2`.

| File | md5 |
|---|---|
| `main.tex` | `4ee8babfc10c378d333d80a5b9ac9eb8` |
| `main.pdf` | `00f81feb2c6f8331f046044a818aef6b` |
| `code/check_formulas.out` | `29ea395be98ba18a45d912bdbf81b690` |
| `code/check_formulas.py` | `dc96037744fb864b77db74a6fee994b7` |
| `code/constant_perimeters_search.out` | `c5f330eda6ae8798842bd9849d9db385` |
| `code/constant_perimeters_search.py` | `903e12bac29d318df17c80deeaa76a8c` |
| `code/figure_data.out` | `cf8eb033f7103856e0be4c552c45849f` |
| `code/figure_data.py` | `5db885a142ac8850ddd28c37373d2e96` |
| `code/long_body_check.out` | `906705151fb2c144eb09db594315fa81` |
| `code/long_body_check.py` | `f79332b38c00ebb2520aa968df69e91e` |
| `code/pair_aspect3.out` | `cab7ede0180a791df95578857c3bc41e` |
| `code/pair_aspect3.py` | `2e31ff96186c269209f70acd96af51ad` |

Sources used: `constructor_A.md` md5 `5dd7358867eaae64d3d3e33e6ea75544` (frozen), `NOTE_N114.md` md5 `2b276b1303d2c14ab1ad0358aa05e693`, `audit_hostile_A.md` in the state of 05:32 PT, md5 `26f6b5d942326773ae03f4ec4231aca9` (verdict: all claims VALID, no required fix; its additions are included).
The blind reconstruction was not finished when this draft was written.

## Results
- **Theorem 1.** (a) There are origin-symmetric convex bodies K_1, K_2 in R^3 with C^infinity boundaries of positive curvature and with equal perimeters of all central sections such that K_1 is a body of revolution and K_2 is not; uncountably many pairs, arbitrarily close in C^m. (b) All images of K_2 under rotations about the axis of K_1 have the same perimeters, and uncountably many of them are different.
- **Theorem 2.** Uniqueness fails at first order: at some body of revolution the linearized operator has a nontrivial even smooth kernel element.
- **Proposition 3.1.** A zero of odd order of a finite determinant along a path of bodies of revolution gives pairs of bodies.
- **Proposition 3.2 (not in the report, see below).** For an open dense set of bodies the linearized operator is injective, and near such a body uniqueness holds.

## Differences from the report
1. The parts of Theorem 1 have changed places: part (a) here is part (b) of the report. The other part now follows from it in a few lines (this shorter way is due to the hostile audit). So the spaces X_n^- of the report are not needed.
2. Lemma 2.3 (ellipticity) is proved with the explicit kernel of the operator R T_omega on the projective plane, not with Egorov's theorem.
3. Smoothing (Section 8.3): the second derivative is changed only inside (0, v_c), so the body coincides with the exact spherical ends for z/rho >= v_c. This simplifies Lemma 9.1.
4. **New, not covered by the checks of the target; to be checked by the paper auditors:** Proposition 3.2 (open dense set; half a page, complete proof); Remark 7.2 (why the mode 2 does not work; not used); in Section 1.3 the remark that the central section of a symmetric body has the largest perimeter among the parallel ones; in Section 1.5 the remark that a negative answer in dimension n implies one in dimension n-1 for the same k and i.
5. No theorem for dimensions n >= 4 or for other intrinsic volumes: the proof does not give one. Section 1.5 says what is missing.

## What a referee should check first
1. Lemma 6.3 (decay along the side, uniform in the length) and Lemma 9.2 (limit of the determinant).
2. Section 8.4 (the two orthogonality relations at the spherical ends).
3. Proposition 9.3: only necessary conditions at the poles are used, together with the index 0.
4. Section 10, Steps 2 to 5 (parity argument for the higher modes).
5. Proposition 3.1, Step 2 (tame estimates) and the use of [Ham82, II.3.1.1 and III.1.1.1].

## Literature
Checked on 22 December 2026: Crossref data of the cited articles and books; the text of [ANRY23], [RYZ13], [RY13], [Yas10], [Rus08], [Gar26] for the quotations and numbers; [Ham82] for the theorem numbers (II.1.3.6, II.2.2.7, II.3.1.1, III.1.1.1); [SSV12] for Theorems 6.2 and 7.3; [Qui80] for Theorem 2.1. [Gar06] is cited after [Rus08], [Yas10] and [RYZ13] (Problem 7.6, Theorem 7.2.3, Corollary 7.2.7). [HNRZ] is unpublished and was not seen. Searches (web, arXiv) found no earlier answer to the question.

## Numerics (Section 11; evidence only, not used in the proofs)
`long_body_check.py` was written for the paper and does not use the code of the target folder; the other scripts are cleaned copies. The data of Figure 1 come from `figure_data.py`. All outputs are stored as `*.out`; each script runs in at most two minutes on one core.

## Earlier paper
`paper/central-section-perimeters` has a dated note (version 1.1; exact changes in its `REVISIONS.md`). It cites Theorem 1, Theorem 2 and Lemma 2.3 of this paper. If a check fails, restore its version 1, revision 1.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. Acknowledgments: the prescribed sentence, once. No git command that writes was run.
