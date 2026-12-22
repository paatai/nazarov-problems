Curated by Paata Ivanisvili

# STATUS: paper/homogeneous-kernels-wolff-energy

Status: draft 1, before the paper audits; the results are under check (hostile audit and blind reconstruction of the target have not been reported yet)

- **Title:** Homogeneous Calderón–Zygmund operators of non-integer dimension and the Wolff energy. **Pages:** 15, 13 references, `amsart`. **Date:** 22 December 2026, 08:36 PT.
- **Problem:** N056, answered for all pairs (s,d) with 1 < s < d, s not an integer. **Target:** `targets/homogeneous-kernels-all-pairs/`.
- No proof uses a computation. The scripts in `code/` are numerical evidence only and are not mentioned in the text.

| file | md5 |
|---|---|
| `main.tex` (743 lines) | 2de961bc8def8cd3dd38c307f508d9f7 |
| `main.pdf` (15 pages) | c8e1a9b2fb942dc8bd1765ef9f8efeaa |
| `code/check_comparison.py`, `.txt` (Proposition 1.3(a), Lemma 5.2) | a3df9db4edcc2414d6b871719f63c31f, 0a682716936b278f0e630d133162b2b0 |
| `code/check_pairing.py`, `.txt` (first equality in (8.5)) | 5ee23bf765608e34ef2d2ec482f4106b, 9e324b5d16f6aa8970a3ed6ba0be11eb |
| source: `targets/homogeneous-kernels-all-pairs/constructor_A.md` (frozen) | c558f84e46bb3db41dce3f78f6366614 |
| cited: `paper/riesz-square-function/main.tex` (final) | b8ca2dae8913cc8caa06d9163398a2be |
| cited: `paper/square-function-riesz-all-odd-kernels/main.tex` (draft 1) | 2d6f9cfb08d85f4dda80af25f18b6549 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## Map

| paper | report | remark |
|---|---|---|
| Theorem 1.1 | Theorem 1 | follows from Theorem 1.2 |
| Theorem 1.2 | Theorem 2 | with the constant C(d,s)A^2 |
| Proposition 1.3 | Proposition 3 | proof in Section 3 |
| Proposition 1.4 | Proposition 4 | proof in Section 8, self-contained |
| Theorem A | (I1), (I2), (I3) | imported: `riesz-square-function`, Theorem 1.1 and Lemma 2.1 |
| Lemma 2.1 | (I3), positivity | short complete proof for orders at most 3 |
| Lemmas 3.1–3.3 | 4.1, 4.2, 5.1 | |
| Section 4 up to Lemma 4.3 | (I5) | complete proof, taken from `riesz-square-function`, Section 6, with one moment condition instead of two for l = 0 |
| Corollary 4.4 | Proposition 4.4 | |
| Lemmas 5.1, 5.2 | Section 6 | **new proof, see below** |
| Lemmas 6.1, 6.2 | 7.1, 7.2 | the same proofs |
| Proposition 6.3 | Proposition 7.3 | **new proof, see below** |
| Lemma 7.1 | Lemma 8.1 | only for polynomials |
| Proposition 7.2 | Sections 9, 10 | the absorption, stated for every measure with bounded support and growth |
| Lemma 7.3 | (I4) | short proof |

## Differences from the report

1. **The comparison of the vertex sums (Section 5, Proposition 6.3) has a new, shorter proof. The checks of the target do not cover it; both paper auditors should derive it line by line.** The report replaces G by a smooth cut-off H, uses two parameters (kappa and M), the sign of the vertex sum on nearly collinear triangles and the positivity of the measure in the inequality Sigma_G <= Sigma_H + N, and at the end approximates H by a polynomial. The paper takes the partial sum G_n of the power series of G and estimates |Sigma_G - Sigma_{G_n}| from both sides on all triangles by n^{-1/2}(pq)^{-s}(p/q)(sin alpha)^{-(s-2)}. The sign of the vertex sum is not used, and there is only one parameter n. The statement of Theorems 1.1 and 1.2 is the same. If an auditor finds an error here, the argument of the report (Sections 6–10) can be put back without any change of the statements.
2. Theorem 1.1 is a corollary of Theorem 1.2. So no infinite expansion in spherical harmonics is needed.
3. Proposition 1.3(b) uses Fatou's lemma instead of the identity for signed measures (4.3(a) of the report); only the inequality is claimed.
4. Proposition 1.4: the invariance under permutations is shown on R^d by a reflection and an inversion, not on the sphere of R^{2d}; the regularization uses kernels with compact support, not the heat kernel.
5. Not in the paper: remarks on integer s beyond one sentence, the comparison with the forms of higher degree, the numerical checks of the report.

## What a referee should check first

1. Lemma 5.2: the cancellation between the two vertices of the short side; the exponents s-2 and s-1; the third vertex. Lemma 5.1: the comparison of the coefficients.
2. Lemma 6.1 (Cauchy–Schwarz over directions, C/theta balls, bounded overlap) and the sum over k in Proposition 6.3 (exponent s-2 against s-1).
3. Proposition 7.2: the order of the constants (C_0, C_1 depend only on d and s, then n).
4. Proposition 1.3(b): Steps 1–3, and Theorem A as an import for the order s_0, not s.
5. Corollary 4.4: the moment condition is of the order s, the multipliers belong to the order s_0.
6. Section 8: integrability (8.3), and that the coefficients in c^{2k}P_l are non-negative.
7. Section 1.5: the ranges quoted from the two companion papers; `square-function-riesz-all-odd-kernels` is still a draft, so the number of its Theorem 1.4 and Section 5 and its ranges must be compared again when it is final.

## References

Bibliographic data: [CP16], [CMPT12] checked on Crossref and arXiv, and [CP16, Theorem 1.1] read at the source (arXiv:1401.6863); the quotation and Theorem 1.1 of [JN16] read at the source (arXiv:1604.02014, pp. 2–3); the other entries are taken from the bibliography of `riesz-square-function`, where they were checked. Search of 22 December 2026 (DataCite, Crossref, zbMATH, arXiv): no other work on the class of homogeneous kernels for 1 < s < d-1 was found. The lists of papers citing [JN16] could not be read on that day; the openness check of 6 December 2026 on the sheet N056 found one, which does not treat the question.
