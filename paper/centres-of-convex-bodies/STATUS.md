Curated by Paata Ivanisvili

# STATUS: Sharp bounds for the distances between five centres of a convex body (problem N121)

Status: draft 1, before the paper audits. 22 December 2026, 13:15 PT. 25 pages.
`main.tex` md5 cbcfca89246f3fc5b3ab905144a42d47; `main.pdf` md5 ac5cbd091a637f39677e72f6d38fdeea.
Compiled three times without errors, warnings, undefined references or overfull boxes.
Older paper on this problem: `paper/centers-mean-width` (cited, not repeated).

## Contents
* Theorem 1: table of the ten pairs of the five centres (width, diameter, mean width, circumradius).
* Theorem 2: |g-o| < c_d R for every convex body, d >= 3; sharp also for diam K = 2R. Computer-assisted (Section 6.5).
* Theorem 3: |g-o| < (d-1)/(2(d+1)gamma_d) * (mean width), d >= 4; sharp; false for d = 2. Computer-assisted for 4 <= d <= 9 (Section 7.4), and there it uses Theorem 2.
* Theorem 4: the constant relative to the diameter: bounds for every d, (1/sqrt 2)(1-4/d)+O(d^{-3/2}), structure of nearly extremal bodies. (The bound Delta_d <= (d/(2d+2))^{1/2} c_d uses Theorem 2; (b) and (c) do not.)
* Theorem 5: two more precise inequalities (boundary centroid; Steiner point against every point of K).
* The case d = 3 relative to the diameter (`targets/centroid-circumcentre-diameter`) is NOT included and not mentioned as a result. The place for it is marked by a LaTeX comment before Section 9.

## Sources (md5 of the versions used)
| section | source |
|---|---|
| 2, 3, 6.1 | `centroid-circumcentre/constructor_A.md` 27b105aa4fd118b4196dfbde07c0c4bc; `centroid-circumcentre-2/constructor_A_part3.md` f34de7b3aece9e2c0e19366f30df4d2f; sheet N121 b0de8d01c3d944eff0f4f4fb8fa9a844 |
| 4, 5.5 | `centroid-circumcentre-2/constructor_A_part4.md` 2c9224100d200d8cd002af8d7c563810; `blind_reconstruction_A_part4.md` 345be612216106104fd0e1762cc39f96 |
| 5 | `centroid-circumcentre-3/constructor_A.md` ce254b296b0a04e425d33c7863548684; `blind_reconstruction_A.md` 302cfd98371bd49273e87d40208fd9c9; `centroid-circumcentre-2/constructor_A.md` 341de552698e2dd8c55b9bb2149466e8 and `blind_reconstruction_A.md` 82bf184f23b80eb7a2995e7f1e3cd863 |
| 6 | `centroid-circumcentre/blind_reconstruction_C3.md` 5816544fe364fc854e1d32f4a0d3ae80 (same route as `constructor_A3.md` c42300558a0ab14e71dd9c77a91c90b3) |
| 7 | `centroid-circumcentre-2/IDEA_mean_width.md` 208023ea37f404ba165e143e63eb4ef7; `centroid-circumcentre-3/blind_reconstruction_A2.md` 3334b871830cb59d6b2289f762c14049 |
| 8 | `centroid-circumcentre-diameter-large-d/blind_reconstruction_A.md` 1542e319899489985a6054e36ce3add1; `constructor_A.md` 59a160c3a7c3ccd8f685eb73a110808e |

## Differences from the reports
1. **Correction.** `blind_reconstruction_C3.md`, Lemma 1, claims (d+1)<g,v> < d max x_v + y_v for every y in K. This is false for cones with apex y (equality). The place where it is used is right. The paper has the correct statement (Lemma 2.1(b)) and the argument for the strict inequality (Section 6.1, "Low points").
2. **New here, please check: Theorem 3 for d >= 10 (Section 7.2).** The reports prove d >= 7 with a stability form of Linhart's inequality. The paper uses instead the function phi_1, which is needed for small d anyway, and an estimate of two integrals. This saves about 1.5 pages. In exchange the program covers 4 <= d <= 9 instead of d = 4, 5, 6 (same formulas and code, new values of d).
3. **New here, please check: the short proof of Linhart's inequality** (Lemma 2.2, (2.3)) and of its strict form (beginning of Section 7).
4. Lemma 8.2 is proved by the divergence theorem (one line) instead of a scaling argument.
5. In Case 2 of Section 7.4 the upper end of the range of rho comes from Theorem 2, not from the polynomial inequality of `IDEA_mean_width.md`, Theorem 2(b). This was allowed by the audit; that inequality and its program are not used.
6. Section 9, second item: the bounds 1-1/(2d) and c_{d-1} for the pair b, o and R are remarks of `constructor_A_part4.md`, Section 9, and of the sheet; the derivation is in the text.

## What is quoted and not proved
* First row of the table: Nazarov-Ryabogin-Yaskin (d = 2) and, for d >= 3, the unrefereed preprint arXiv:2611.11635. The paper says so. (The project has its own checked proof: `centroid-circumcentre-2/constructor_A.md`, Theorem 2; it could be added, about two pages.)
* Row s, g: the older paper. Plane: Eggleston, Dutkevich, Scott for g, o.
* Standard facts: Jung's theorem, Brunn-Minkowski, area and coarea formula.

## Programs (folder `code`, Python 3 with python-flint)
| command | output | time |
|---|---|---|
| `python3 circumradius_verify.py fixed 3 1000` | `circumradius_3_1000.txt` | 4 min |
| `python3 circumradius_verify.py boxes 125` | `circumradius_125.txt` | 2-3 min |
| `python3 mean_width_verify.py` | `mean_width.txt` | 10 s |

All three ended with OK / ALL PROVED on 22 December 2026. Afterwards only comment lines of `circumradius_functions.py` were changed; short runs (d = 3, ..., 12; d >= 3000) were repeated.
Numerical tests made for this draft (evidence only, not in the folder): (2.3), Propositions 4.1 and 4.2, Theorem 5(a), Theorem 2 for d = 2, 3 (random polytopes), the pointwise inequality in Lemma 7.1 for phi_1 and phi_2, Lemma 7.2, and the closed form of J_{phi_2} against quadrature for d = 4, 7, 8, 9. No violation.

## What a referee should check first
1. Lemma 6.1, Case B (null vector w), and Proposition 6.2, Steps 2-4.
2. The formulas of the uniform form in Section 6.4 against `circumradius_functions.py`.
3. Section 7: the criterion (7.3), Section 7.2, Lemma 7.3, and the two Lipschitz bounds in Section 7.4.
4. Proposition 8.5, Steps 3-6.
5. Proposition 4.2 for h_- = 0 and the passage from polytopes to general bodies.
