Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms-projective

Status: DRAFT, paper audit pending

- **Title:** Four arms on the projective plane and large nodal components of random spherical harmonics. Version 1.0, 30 December 2026, 00:32 PT, 15 pages, 18 references. main.tex md5 c6439dc44750b40ff77040bb3ec8cd15.
- **Problem:** N091 (Nazarov-Sodin 2010, Question 6.2), partial: items (7) and (8) of the sheet.
- **Checks of the source text:** hostile audit VALID WITH FIXES (all fixes built in), blind reconstruction: everything PROVED at level 1.
- **Dependence:** Theorem 1.3 and Corollary 1.4 use Theorem 1.1 of `paper/nodal-four-arms` (its source text has passed both checks; that paper is a draft, too). Theorems 1.1 and 1.2 do not depend on it.
- **Why a separate paper:** `paper/nodal-four-arms` has 25 pages already, and Theorems 1.1 and 1.2 here do not depend on it.
- **Sources:** `targets/nodal-large-components-uncond/constructor.md` d4f8253ce15fed7531123b4e337a0d5f, `audit_hostile.md` 293d0bfdfd34e6833cf7c7e62dfab323, `blind_reconstruction.md` 0a8976a6885b42f682c7d26e02912b13.

## What is new
1. Theorem 1.1: for even n >= 4 a zero saddle of f_n has four arms to every distance with probability at least 2/((n-1)(n+2)).
2. Theorem 1.2: a lower bound c r^(-C) for the random plane wave and all r >= 1, and for f_n, all n, r <= n^c. No crossing estimate.
3. Theorem 1.3, Corollary 1.4: the first lower bound without a hypothesis for the number of large nodal components that tends to infinity, for alpha close to 1.

## Which proof is used, and deviations from the audited text
- Section 3: topological part of the constructor (loops on the projective plane); path from f to -f, exact count (n-1)(n+2) and non-degeneracy (3.2) from the blind reconstruction. So the bound is exact and holds for all distances (constructor: (2-o(1))/N^2, distances < pi N/2). New wording: the detour is homotopic because its lift to the sphere has the same end points.
- Sections 4, 5, 6: constructor's proof (coupling, repair of one small critical value by a shift). The blind reconstruction has a different proof (rotation in Gauss space).
- Section 7: constructor's proof with cruder and shorter estimates, as in the blind reconstruction: h = R_2^(-11) in place of R_2^(-2), no critical point next to o because the Hessian at o is not too small, discs of radius 1/2, second moment of the number of all critical points (Lemma 2.5, short proof). Therefore C_* = 24C'+2C_2+1 in place of 2C'+2C_2+2; C_* is not explicit in any case.

## Points that a paper auditor should attack
1. Section 3.1: nested or disjoint discs, exactly one colour with a non-contractible loop. Lemma 3.2: the detour along the joining curve, also when it passes near -x.
2. Lemma 3.1, (3.2): non-degeneracy for all n >= 3. Section 3.4: the constant (n-1)(n+2).
3. Lemma 4.1: the cancellation of the terms of order 1/N, large k, statement (iii) on psi_2 psi_3' - psi_3 psi_2'.
4. (K), (D) and the counts (i) to (iv): every power of r near o; what is hidden in the sign for "up to n^(C c_1)".
5. Section 5.4: order of e_1, ..., e_4, C_4, c_1; no circle.
6. Lemma 5.2, Case 2: the sign sigma is that of f (not of F) at its critical point near q_1; the path avoids the side u = 0.
7. Section 5.6: the shift uses only k >= 3, so the weight of the Palm law is not touched.
8. (7.1): where (1.2) enters. Lemma 7.1: the curve leaves the disc of radius R_1.
9. Lemma 7.2, exceptions: the new crude estimates near o (they are not in the audited constructor's text; a similar argument is in Section 8.1 of the blind reconstruction).
10. Lemma 2.5: the short proof for pairs of critical points (new wording).
11. Section 7.5: components for different discs are different; diameters.

## Build
Three runs of `pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes. The proofs use no computation. References checked with Crossref, DLMF and the sheets.
