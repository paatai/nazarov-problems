Curated by Paata Ivanisvili

# STATUS: paper/homogeneous-kernels-wolff-energy

Status: draft 1, before the paper audits

- **Title:** Homogeneous Calderón–Zygmund operators of non-integer dimension and the Wolff energy. **Pages:** 16, 15 references, `amsart`. **Date:** 22 December 2026, 08:52 PT.
- **Problem:** N056, solved for all d and all non-integer s with 1 < s < d. **Target:** `targets/homogeneous-kernels-all-pairs/`.
- **Checks of the target (both finished):** hostile audit A: all claims VALID, no fix in the proofs; blind reconstruction A (level 1, hints not opened): Theorems 1, 2 and Proposition 4 VALID. The wording fixes F1–F5 of the audit concern the sheet; F3 and F4 are also respected in the paper (Section 1.2, equivalence (ii); Section 4 has no condition on (s,d)).
- No proof uses a computation. The scripts in `code/` are numerical evidence only and are not mentioned in the text.

| file | md5 |
|---|---|
| `main.tex` (797 lines) | 63da7878e1b57bd3c8294f5d276ff497 |
| `main.pdf` (16 pages) | 0394c0ad2eda3dace253761e749f77d5 |
| `code/check_kernel.py`, `.txt` (closed formulas (1.4), (1.9), Proposition 1.4(a), Lemma 2.2) | f371d4d2748a72284df3bfa7ffcb6ee7, ae46b76ebecb61a8eb24cfccefdeb3b8 |
| `code/check_comparison.py`, `.txt` (Lemma 5.2) | d01df3c8a9a820c45157ab3d10e75ffb, 5fb593e1a515e5264412f8d7e82ad8ce |
| `code/check_pairing.py`, `.txt` (first equality in (8.5)) | a59c1148a934fbff79bebc4f293586a5, 4b643d2d78d28c7e52ecc8110098424b |
| source: `targets/homogeneous-kernels-all-pairs/constructor_A.md` (frozen) | c558f84e46bb3db41dce3f78f6366614 |
| source: `targets/homogeneous-kernels-all-pairs/audit_hostile_A.md` | 88cac0c8d3c3161c974d5a34736d9159 |
| source: `targets/homogeneous-kernels-all-pairs/blind_reconstruction_A.md` | 77a9a5f0cbdfcbbc920cff5fe26f56b5 |
| cited: `paper/riesz-square-function/main.tex` (final) | b8ca2dae8913cc8caa06d9163398a2be |
| cited: `paper/square-function-riesz-all-odd-kernels/main.tex` (draft 1) | 2d6f9cfb08d85f4dda80af25f18b6549 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## Map, and who checked what

H = hostile audit, B = blind reconstruction, P = to be checked by the two paper audits only.

| paper | report | checked before the paper audits |
|---|---|---|
| Theorem 1.1 | Theorem 1 | H, B (statement; here a corollary of Theorem 1.2) |
| Theorem 1.2 | Theorem 2 | H, B (statement; the route below) |
| Corollary 1.3 | — | statement: H (Section 6, "accepted"); the short proof: P |
| Proposition 1.4 | Proposition 3, for s > 3 | H; the closed form (1.4) follows from H, 3.8; its proof (Section 3): P |
| Proposition 1.5 | Proposition 4 | H, B |
| Lemma 2.1 | textbook; B, 7.2(ii) | B |
| **Lemma 2.2** | — | **new proof: P.** The formula agrees with [RSF, (1.3)] for the order 3, with H, 3.8, and with quadrature (`check_kernel`) |
| Lemma 2.3 | (I3) for order 3 | formula (1.9): H, 3.8 |
| Lemmas 3.1–3.3, proof of Proposition 1.4(b) | 4.1–4.3, 5.1 | H, B (written for the explicit kernel: P) |
| Section 4 up to Lemma 4.3 | (I5) | H read it again for this use; two paper audits of `riesz-square-function`, Section 6 |
| Corollary 4.4 | Proposition 4.4 | H, B |
| **Lemma 5.1** | — | **new, elementary: P** (B, Lemma 4 reaches the same goal with a smoothing and the theorem of Weierstrass) |
| Lemma 5.2, Proposition 6.3 | Section 6, Proposition 7.3 | B (Lemma 3 and Lemma 1(ii), the same two-sided estimate, with b = s−2); H checked the one-sided version of the report |
| Lemmas 6.1, 6.2 | 7.1, 7.2 | H; B has a second proof with dyadic cubes |
| Section 7 | Sections 8–10, (I4) | H, B |
| Section 8 | Section 11 | H, B; Section 8.5 (s ≤ 3): B, Remark in Section 5 |

## Differences from the report

1. **Only s > 3 is proved, with the explicit kernel B_x = 4 Delta^{3−s} cos(alpha) cos(beta−gamma)/(pqr)^2.** For 1 < s < 3 Theorem 1.2 is `riesz-square-function`, Theorem 1.4(b), with D = 1. The report works with the kernel of order min(s,3) and imports its positivity. The hostile audit (3.8 and Remark 7.1) proposed to use order 3 only and gave the multipliers in closed form. So for s > 3 the paper does not depend on any companion paper; the proof in Section 4 is taken from `riesz-square-function` but is complete.
2. **Positivity (Lemma 2.2) has a new short proof:** the kernel is, up to cos(alpha) and a power of |y||z|, the function −(y·grad_y)(z·grad_z) log|y−z|^2, whose form is a square by a Gaussian integral; the multipliers follow from Hecke's identity.
3. **The comparison of the vertex sums is two-sided** and uses the partial sums of the power series of G. The cut-off function, the parameters kappa and M, the sign of the vertex sum on nearly collinear triangles and the approximation by the theorem of Weierstrass are not needed. The blind reconstruction found the two-sided estimate independently.
4. Proposition 7.2 states the main inequality for every measure with bounded support and growth, before the boundedness of operators is used.
5. Not in the paper: remarks on integer s beyond one paragraph, the comparison with forms of higher degree, the quantitative form of Proposition 1.5 (B, Section 5, Remark).

## What a referee should check first

1. Lemma 2.2: Fubini in Step 1, the decay of j_l and the strip −(d−3)/2 < Re zeta < 1 in Step 2 (this needs d ≥ 4), the continuation from Re zeta < 0 in Step 3.
2. Proposition 1.4(a): the identity from Heron's formula. Proposition 1.4(b): Steps 1–3, the sum over odd powers.
3. Lemma 5.2: the cancellation between the two vertices of the shortest side; the exponents s−2 and s−1; the third vertex. Lemma 5.1.
4. Lemma 6.1, and the sum over k in Proposition 6.3 (exponent s−2 against s−1).
5. Proposition 7.2: the order of the constants (C_0 and C_1 depend only on d and s, then n is chosen).
6. Section 8: the integral (8.3); Section 8.5.
7. Section 1.5: the ranges quoted from the two companion papers. `square-function-riesz-all-odd-kernels` is still a draft: compare the numbers of its Theorem 1.4 and Section 5, and its ranges, when it is final.

## References

[CP16], [CMPT12]: Crossref and arXiv; [CP16, Theorem 1.1] read at the source. The quotation and Theorem 1.1 of [JN16]: read at the source (arXiv:1604.02014, pp. 2–3). The other entries are taken from `riesz-square-function`, where they were checked. No earlier work on the class of homogeneous kernels for 1 < s < d−1 was found (searches of 22 December 2026: report, Section 15; hostile audit, Section 5, including the works that cite [JN16]; blind reconstruction, Section 9).
