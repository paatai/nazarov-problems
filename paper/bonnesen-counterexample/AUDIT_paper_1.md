Curated by Paata Ivanisvili

# Paper audit 1: `paper/bonnesen-counterexample/main.tex`

Audited file: `main.tex` (draft 1, 19 pages), md5 0b28e9a02698fd707e4c5ccc960ee24e. Started 22 December 2026, 03:38 PT. First full version 04:40 PT.
Written without looking at the report of the second auditor. The proofs were read as new; the target's `AUDIT.md` was opened only after the first complete reading.

## Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11 (9 in `code_audit1/fixes.diff`, 1 in `code_audit1/optional_title.diff`, 1 without a diff). Theorem 1, Corollary 1, Theorem 2 and all lemmas are correct as printed, up to the small points below, and the proofs are complete.

| Statement | Proof complete and correct? |
|---|---|
| Lemmas 2.1, 2.2, 2.3, 2.5, Proposition 2.4, Remark 2.6 | yes (m2) |
| Lemmas 3.1, 3.2, 3.3 | yes (m4) |
| Lemmas 4.1, 4.2, 4.3, 4.4 | yes (m5) |
| Proposition 5.1 | yes |
| Lemmas 6.1, 6.2, Proposition 6.3, Remark 6.4 | yes |
| Lemmas 7.3, 7.4, 7.5; use of Hamilton's theorems; end of the proof of Theorem 1 | yes (m6, m7, m8) |
| Theorem 2, Remarks 8.1, 8.2 | yes |
| Section 1.4 (a), c_L -> 0 (new in this text) | yes |

## Issues (all MINOR)

- **m1 (abstract).** "zero divisors ... although it has none among polynomials": linear functions are zero divisors of B with every function. Say "nontrivial zero divisors". [fixes.diff]
- **m2 (proof of Lemma 2.1).** At v = +-e positive definiteness does not follow "by continuity" from positive definiteness nearby; one needs that the eigenvalues p_H, q_H are bounded below. [fixes.diff]
- **m3 (Figure 1).** The maximal section depends on d, but the caption does not say which d. The numbers are right for d = 3 (I get y_- = 0.8451, y_+ = 0.7365, tau = 0.0531). [fixes.diff]
- **m4 (Lemma 3.1 and Section 7.3).** U_0 and U must be *open*: tame maps are defined on open sets. [fixes.diff, two places]
- **m5 (Section 4.2).** kappa_+-(x,t) = kappa[k_+-](x,y_+-(x),t) is not defined for x near 1/8, because y_+-(1/8) is about 0.354 < 3/8, so y_+- is not in J. It is used only where y_+- is in J; restrict x. The claim T(z) in J needs the one-line reason |y_+ - y_-| < 1/40. [fixes.diff, two places]
- **m6 (proof of Lemma 7.5).** "if N is small": N was fixed in Proposition 2.4. Say that N was chosen so small there. [fixes.diff]
- **m7 (proof that the bodies are not congruent).** The orbits are open for a reason that the text does not give: in the plane of the two axes the two parallels do not span the tangent space. One more clause is enough. [fixes.diff]
- **m8 (title, Corollary 1).** In the literature "Bonnesen's question" also means the question on *constant* M_K and P_K (Gardner–Ryabogin–Yaskin–Zvavitch, Section 4; Problem 1 of the survey of 2023, with the same reference to page 51 of Bonnesen and Fenchel), and this one is open. So "A negative answer to Bonnesen's question on maximal sections and projections" can be misread. Proposal: "Bonnesen's uniqueness question for maximal sections and projections", as in the title of the companion paper. The entry [BQ] of the companion paper cites the title and has to follow. [optional_title.diff]
- **m9 (source file).** The comment block after Section 1.4 names internal folders and checks. It has to go before the source is given to anybody.

## 1. What was checked in the proofs

See Section 4 below for the list by section. The points named in the task:

1. *Functional equations for bodies of revolution.* Lemma 2.5, (4.4) to (4.9) derived again; signs, powers of x and constants agree. Tested numerically from the printed formulas (`check_kernels.py`): (4.6) holds to 9–11 digits for d = 3, 5, 6, 7 at a body without symmetry; (4.5) and kappa(Y,Y) = -rho k'(Y) hold; at x = 1 the differences k_- - k_+ and kappa_- - kappa_+ vanish (1e-16 and 1e-13, against kappa_+ of size 2 to 13 for d = 3), which is Lemma 4.3.
2. *Maximal sections without symmetry.* M_K(u) = S_H(x,tau_H(x)), where tau_H is the zero of D_H. D_H = 0 is the condition of Lemma 1 of Nazarov, Ryabogin and Zvavitch (2013), written with the latitude of the normal. The use of Brunn's theorem is correct, also for u orthogonal to e (V even) and for directions near the axis (Proposition 2.4 (vi), Lemma 3.2).
3. *Nash–Moser.* Theorem III.1.1.1 of Hamilton (1982): tame spaces, open set, smooth tame map, unique solution of the linearized equation for *all* zeta in the open set, smooth tame family of inverses. All hypotheses are verified. The inverse loses a fixed number of derivatives (n = ceil(m+1) from D^{m+1}, one from Proposition 5.1 (c), and those of the coefficients). The estimate (c) is tame: it is linear in the high norms of f and of the coefficients. The step from a continuous tame inverse to a smooth tame one is Theorem II.3.1.1, with the right hypotheses.
4. *Poles.* H is smooth up to y = +-1, so h is smooth on the sphere there, and p = q = H -+ H' at the poles. The perturbation needs no condition at y = 1.
5. *d = 4.* m = 1, tau is a midpoint, the radii at the two ends agree, and T(y0) = y0 implies T'(y0) = nu(y0) exactly (Remark 6.4). So a double zero gives nu(y0) = 1, and (A2) fails. This agrees with sigma_4 = 0.
6. *Not congruent, positive curvature.* Correct (m7 is presentation).

## 2. A pair in R^3, computed independently

(`code_audit1/`: `pair_r3.py`, `solve_pair.py`, `verify_pair.py`, `pair_data.npz`, outputs. No code of the target folder was used.)

K_1: H_1 = 1 + 0.34134791574679285 y^3 - 0.8860326856957818 y^5 + 1.0368972232224907 y^7 - 0.45834983987120226 y^9, from the family (6.6) with y0 = 0.75, eps = 0.3 and Delta = w(w-1)^2(w-0.96). Radii of curvature in [0.693, 1.307]. The first-order formulas (6.3), (6.4) predict nu(y0) - 1 = 0.004554; computed: 0.004568.
K_2: zeta of size 2e-6, found by Newton's method (31-digit residuals; the first steps reduce the residual quadratically).

| Quantity | Value |
|---|---|
| max of abs(M_{K_2} - M_{K_1}) at 72 directions that were not used in the computation | 7e-19 |
| the same if K_1 is changed near one pole only | 4.9e-8 |
| abs(P_{K_2} - P_{K_1}), from (1/2) int (g^2 - g'^2) of the support function on the plane, 4 directions | below 1e-20 |
| M again from the raw geometry (polar area of the plane cut, no formula of the paper), 5 directions | M_1 agrees with Lemma 2.3 to 16 digits; abs(M_2 - M_1) below 7e-19 |
| max abs(H_2 - H_1); distance from by; distance of H_2(y) - H_1(-y) from by | 4.0e-8; 1.9e-8; 2.2e-2 |

So M and P agree to 10 to 11 digits of the size of the change, and the bodies are not congruent. The small size of zeta has a reason: zeta must be small against T(z) - z near y0, which is about 2e-5 where zeta lives. This is the condition that p_zeta stays in the set of Proposition 5.1.

## 3. Sources, credit, style

- *Problem 2* of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (Section 7), the sentence on odd dimensions (Section 6) and "even in a small neighborhood of the unit ball" are quoted exactly. The theorem answers this question, also in the local form; "not congruent" (isometries) is stronger than "not by a rigid motion".
- *Bonnesen 1929:* not seen by me either (only the first ten pages of the monograph of 1929, without the question; the scans of the book of Bonnesen and Fenchel are not open). The paper says that it relies on the quotation in Nazarov–Ryabogin–Zvavitch. This is right and should stay.
- Compared with the texts: Nazarov–Ryabogin–Zvavitch 2013 (quotation, Theorems 1 and 2, the construction, Borsuk–Ulam, equimeasurable functions for d = 4) and 2014 (Theorem 1); Gardner–Ryabogin–Yaskin–Zvavitch (Theorem 3.1; "arbitrarily close to the unit ball" is in the abstract; Section 4); Ryabogin–Yaskin (Proposition 2.2, Corollary 2.3, positive curvature); Gardner's update (pages 5 and 37); Hamilton (II.1.3.2–II.1.3.8, II.2.1.1, II.2.1.5, II.2.1.6, II.2.2.1, II.2.2.2, II.2.2.6, II.2.3.3, II.3.1.1, III.1.1.1: numbers and hypotheses agree); [Iv] (Theorems A, B, D, Lemma U, Proposition 6.1 (b), Remark 6.3 (b), Section 6.3, c_L) and [CS] (Theorems A, B).
- *Not checked in the source:* the workshop report 26w5574 (the server returned only a protection page), Bonnesen 1926, Klee 1971, Gardner's book, Makai–Martini, Makai–Martini–Odor. Bibliographic data of all journal articles agree with Crossref; Klee 1971 agrees with the list in Gardner–Ryabogin–Yaskin–Zvavitch.
- *Novelty.* Queries on a preprint server (maximal sections, inner section function, brightness function, bodies of revolution with sections and projections, cross-section body, Bonnesen) gave no earlier solution in odd dimensions. "As far as we know" is right. I support the recommendation to ask an author of the workshop report before the announcement.
- *Claims against the sheet N109.* The paper claims nothing beyond the sheet, except c_L -> 0 (proof checked) and Remark 8.1 (proof checked).
- *Open questions (1), (2) of Section 1.6.* The sheet now has verified partial answers (target `bonnesen-complements`, recorded 03:33 PT). (2) must be restricted to pairs of which neither body is a body of revolution when the complements are added, as the comment in the source says.
- *Style.* Author line, pdfauthor and first line are right; the disclosure sentence occurs exactly once; no other product, company, model, assistant or person of the project is named; no e-mail address. Three runs of pdflatex: no warning, no overfull or underfull box.

## 4. Line-by-line notes

(to be completed in the final version)

## 5. Files

`code_audit1/fixes.diff` (against the audited file, `patch -p1` in the paper folder; tested: compiles without warnings, 19 pages), `code_audit1/optional_title.diff` (can be applied after it; tested), the programs and outputs named above.
