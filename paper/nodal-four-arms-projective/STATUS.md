Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms-projective

Status: DRAFT, paper audit pending

- **Title:** Four arms on the projective plane and large nodal components of random spherical harmonics. Version 2.0, 30 December 2026, 01:14 PT, 20 pages, 19 references. main.tex md5 ff48eb6845d20b4af2fb1a712634a01a. (Version 1.0, 15 pages, md5 c6439dc44750b40ff77040bb3ec8cd15, was never audited.)
- **Problem:** N091 (Nazarov-Sodin 2010, Question 6.2), partial.
- **Main result:** Theorem 1.1: c n^2 R^(-C) <= E N_R(f_n) <= C n^2 R^(-1-c) for all n >= 1, 1 <= R <= cn, and the same for the random plane wave.
- **Checks of the source texts:** `targets/nodal-large-components-uncond` (Theorems 1.3, 1.4): hostile audit and blind reconstruction passed. `targets/large-components-flips` (Theorems B, C, Corollaries A, B'): hostile audit VALID with two short fixes, blind reconstruction all PROVED (level 1). The paper itself has not been audited.
- **Independent of** `paper/nodal-four-arms`: no upper bound for four arms is used any more (version 1.0 needed it).
- **Quoted from companion papers:** Theorem 8 of `paper/nodal-domains-bounded` (final), only for the upper bound; Theorem 4(a) of `paper/large-nodal-components-lower` (final), only for the lower bound 1/2 at scales R >= n^(beta_0).

## What is new
1. Theorem 1.1, lower bound: a power bound at all scales without a hypothesis. Upper bound: known in this collection (sheet N091, item (1)); here with a short proof from the theorem on arcs.
2. Corollary 1.2: components with diameters in [R/n, R^(C_*)/n]; statement for n^(-alpha).
3. Theorem 1.3: for even n >= 4 a zero saddle has four arms to every distance with probability at least 2/((n-1)(n+2)). Theorem 1.4: lower bound c r^(-C) for the plane wave and for all n.
4. Theorem 1.5: from four arms to many large components. (a) E N_R >= c n^2 R^(-5/2) pi_4(4R)^11 - C, (b) E N_R >= c n^(1/6) pi_4(4R) - C for R <= n^(2/3).

## Which proof is used, and deviations from the audited texts
- Sections 2 to 6: as in version 1.0 (constructor of `nodal-large-components-uncond`; exact count, path from f to -f and (3.2) from the blind reconstruction).
- **Section 7 is a new version of the proof of Theorem C (simplification by the integrator, not in the audited text).** From the blind reconstruction: near-critical normal points, joining radius, pinning, comparison of the integrals over the critical values. New: critical points with |f| <= s^1.12 belong to the bad set. Then no critical value changes its sign near a good face except at its own corners. So the "long and short events" and Lemma 10 of the constructor and the "harmless flips" of the blind reconstruction are not needed; the fixes F1 and F2 of the hostile audit concern steps that do not occur any more. Theorem B and Theorem C follow from one proposition with a parameter s, with better exponents (constructor: n^0.01 for R <= n^0.4; theta^C, theta = pi_4(4R)/R).
- The stability of the joining radius (Lemma 7.6) is proved with a gradient flow of one function (blind reconstruction: flow along a path of functions).
- Section 8.2: upper bound on the sphere from the plane by the coupling of Section 4 (new wording; the target `nodal-large-components` has two other proofs). Section 8.3: the plane as a limit of the sphere (new wording).

## Points that a paper auditor should attack
1. Section 7, above all Lemma 7.8, Steps 2, 3 and 6: is it true that near a good face no critical value changes its sign except at the points of Y? Is Y(f',w') = Y?
2. Lemma 7.5: the exponents of t, in particular (n3), and the mean number of critical points that are not normal.
3. Lemma 7.6: the flow, the end points in the two different sectors; the case of a joining radius larger than r_*.
4. Lemma 7.7: the faces that are lost because of a bad disc; (7.9), Jensen's formula.
5. Lemma 7.9: the comparison of the two integrals for fixed f^0 and Y; the factor 8*8^j.
6. Lemma 7.3: Euler's formula, faces incident to two antipodal points, n even and odd.
7. Proof of Theorem 1.5 from Proposition 7.1: choice of s, the case n < 100 s^(-2/5).
8. Section 8.1: three ranges of R. Section 8.2, Step 3: the isotopy between f and F and the event Omega. Section 8.3: uniform integrability.
9. Section 3 (projective plane), Lemma 3.2; Section 5 (repair of one small critical value), the counts (i) to (iv), the order of the constants in 5.4.
10. Credit to Nazarov and Sodin 2020 (Section 1.3, Remark 7.10).

## Build
Three runs of `pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes. The proofs use no computation. (Formula in the proof of (7.9) and the difference of order 1/n^2 in Lemma 4.1 were checked numerically.) References checked with Crossref, DLMF and the sheets.
