Curated by Paata Ivanisvili

# Paper audit 2 of `paper/constant-projections-maximal-sections`

Audited: `main.tex` md5 9831fecc2c22613aff2730b6287d9a1e (25 pages, 13:17 PT). Audit 22 December 2026, 13:37 - 13:52 PT. The report of the other auditor was not opened before this report was finished.

## 1. Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6

Every numbered statement is correct as printed, and every proof is complete. The six fixes concern one inaccurate half-sentence in a proof (it changes nothing in the argument), four places of wording or citation, and working comments in the source. They are in `code_audit2/fixes.diff`, tested on a copy: 25 pages, no warnings, no overfull lines.

## 2. Statements that were not checked twice before

**Theorem 1 for d >= 7 and Theorem 2 for k >= 6, with the explicit set a_0 <= |<u,e>| <= a_1.** I checked the whole chain line by line (Sections 2 - 6 and the appendix). The proof is complete and correct for all d >= 3. The points that carry it:
- *Lemma 4.2.* Reduction to the moments (4.3): the symmetrization 1/a + 1/b = (a+b)/(ab) gives (4.2) for polynomials, and both sides are continuous for the approximation used. d = 3: (4.4) by one integration by parts, the moments of the image measure, positivity because a pair tau < tau' exists for all alpha, beta < 1. d >= 4: F and U as density and distribution function; the differential identity behind (4.6) (the three terms cancel exactly); the sign in (4.6) uses only that rho is even and nonincreasing on [0,1], which is the reason for d >= 4; the product formula (4.8) with Gaussian vectors in R^{d-1} and R^3; the two integrations by parts. Everything recomputed by hand and tested numerically (`own_checks.txt`, item 1).
- *Lemma 4.3.* The bound by the maximum principle needs G(S) = max over (0,S], G >= 0 and K > 0, which are available; c_1 > 0 because G_0(b_0) > 0. Continuation by contraction: the part of the kernel that sees the new interval has small mass. Smoothness: the dilation G(lambda S) solves the same type of equation; the linearized equation is a Volterra equation of the second kind, so the implicit function theorem applies in C[b_0',b_2].
- *Section 4.3.* f >= 0 on all of (0,b_1], also on the transition zones of the cut-offs; f = f_sigma on (0,delta], so the start is a solution; (4.11).
- *Lemma 5.3.* The weight e^{-Lz} gives the factor 1 - 4 Lambda^2 eps, the two integral terms cost at most 2 Lambda^2 eps, so the inverse is bounded uniformly in eps; eps_2 depends on Lambda only. In the estimates every term without E^{(k)} has a factor eps.
- *Lemma 5.4.* The direction of the step is fixed because g(S) - E g(St) > 0; the choice of the intervals [S_*,S_0-delta_0], z_0, z_1 is consistent.
- *Theorem 6.1.* The appendix proves it with all constants explicit in their dependence; exponents recomputed (N/4 = 2l+1, lambda_0(N+4) <= 1, T >= N+5l+6).

So the remark in STATUS.md that the cross-check of this form is pending is settled from the side of this audit.

**The form "P_K - M_K constant near one orbit" in Theorem 4** is proved in Section 8; complete and correct.

## 3. The other statements

| Statement | Check | Result |
|---|---|---|
| Lemmas 2.1, 2.2, 3.1, 5.1, 5.2 | all formulas recomputed; signs of (2.5), (2.8), (3.3), (5.4) | correct |
| Theorem 2 | reduction to d = k+1; K\|V = K cap V because e in V | correct |
| Lemma 7.1, Proposition 7.2 | gamma integral of the cone, det(eps I + iv), the limit of the two half-space integrals, homogeneity n - 3q = -2; numerically: the quotient of both sides is the same for the harmonics j = 0, 2, 4, 6 to 8 digits for all four m (`own_checks.txt`, item 2) | correct |
| Propositions 7.3, 7.4 | Sobolev orders 1 + 3m/2 > m + 1/2, for m = 1: 5/2 > 2; chamber argument; own test of l_1(P_K - A_K) = 0 for four invariant bodies in R^5, about 1e-7 of the size of P_K - A_K or better (1e-5 for the least regular body) (`relation_check.txt`) | correct |
| Proposition 7.5 | (7.10) - (7.13), the ratios of t_j, the numerical constants; largest eigenvalue of the form for j <= 61: 0.537, 0.450, 0.394, 0.363 against 0.78, 0.47, 0.41, 0.38 (`own_checks.txt`, item 3) | correct |
| Proposition 7.6 | | correct |
| Lemmas 7.7, 7.8, Proposition 7.9 | (7.16), position and normal, integration by parts with a field that does not depend on K, uniformity in u; Radon transform estimate for integer orders k = 3m/2, k - 1 > m for m = 4, 8 | correct |
| Theorem 3 | the four cases of g; see fix m1 | correct |
| Proposition 8.2, Theorem 4 | all brackets, divergences and the two trigonometric sums recomputed by hand; 9 against 4 | correct |

The scripts in `code/` were run again: `check_kernel`, `check_spectral`, `check_width`, `check_r8` reproduce the stored output exactly.

## 4. Issues (all MINOR; exact replacements in `fixes.diff`)

- **m1 (Section 7.6).** "the radial function of K is a function of F_Gamma": for g = 1 the origin need not be an interior point of K, so K has no radial function. What is used is that K is a union of Gamma_0-orbits. New: "with a point rv, r >= 0, v in S^{d-1}, the body K contains all points rv' with v' in S^{d-1} and F_Gamma(v') = F_Gamma(v)." The cases g = 1 and g even follow from this directly.
- **m2 (Section 1.4).** "Section problems for bodies of revolution in R^4 are treated as dynamical systems in [HR26]" is not accurate. The preprint treats one problem, sections by hyperplanes tangent to a ball, and reduces it to rotations of the circle. Neutral wording.
- **m3 (Section 1.4).** The statement that a body of revolution is a ball if both functions are constant needs its reference, [CS, Theorem A].
- **m4 (before Lemma 7.8).** "if the boundary contains a part of a cylinder" is too weak for the counterexample: a small part of a cylinder does no harm. The example is a body whose boundary in a thin slab |<x,u>| <= t_1 is a cylinder with the axis R u; then a_u is constant there.
- **m5 (proof of Lemma 4.2, Step 4).** For b = 0 the reader has to see why M(a,0) = 1/(1+a) and that the formula is then used with a + b in place of a. One sentence.
- **m6 (source).** 13 working comments `%R8 ...` in `main.tex`; to be removed when Section 8 stays.

## 5. Citations and literature

- Compared with the texts: Nazarov-Ryabogin-Zvavitch 2013 (quotation on p. 2, Theorem 1 for d = 4, Theorem 2 for even d) and 2014 (Theorem 1); Alfonseca-Nazarov-Ryabogin-Yaskin (Problem 1, "even in a small neighborhood of the unit ball"); Ryabogin-Yaskin-Zvavitch (Question 10 and the remark after it); Gardner-Ryabogin-Yaskin-Zvavitch (Bonnesen's question is Problem 8.9(ii) of Gardner's book); Gardner's update, p. 37 ("Parts (ii) and (iii) appear to be open"); Haddad-Ryabogin; the companion papers [BQ] (Lemmas 4.1, 7.4), [CS] (Theorems A, B, C), [BC] (Theorem 1.2: 3 <= d <= 20).
- Bibliographic data compared with Crossref: ANRY23, GRYZ12, NRZ13, NRZ14, RYZ12, MM96, Mun80, Mun81, IZ80, See64, Kle69. Correct.
- The theorem numbers of Hamilton 1982 agree with those of [BQ], which its second auditor compared with the text. Not seen by me: Cartan 1939, Münzner, Faraut-Korányi, Groemer, Saint Raymond (proved in the appendix), the workshop report (its server refused the download; the quotation is the one recorded in the target folder).
- Abstract and introduction claim nothing beyond the theorems. That the question stays open is said in the abstract, in Section 1.1 and in Section 9. "As far as we know" is attached to the claim of novelty. No earlier work on the two subjects was found that the paper misses.

## 6. House style

Author line, `pdfauthor`, Acknowledgments: as required. No internal jargon in the printed text. Layout checked on all pages.

## 7. For the merge

1. Section 8 can stay: its results have passed a hostile audit and a blind reconstruction and are on the sheet.
2. The sheet has Theorem 1 for d >= 7 only with finitely many intervals of directions. With both paper audits the explicit set for every d >= 3 can be mentioned there.
3. If the reports on dimensions 14 and 26 without closeness are recorded, the last sentence of Section 1.3 and item (3) of Section 9 have to be adapted.
