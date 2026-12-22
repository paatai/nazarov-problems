Curated by Paata Ivanisvili

# Paper audit 1 (hostile): `paper/busemann-petty-8`

Tuesday 22 December 2026, times in Pacific time. Audited file: `main.tex`, md5 a96e3dd03765a8202146db65e6e583cf (16 pages, 793 lines), "The eighth Busemann–Petty problem in dimension three". Start 11:45, final version 12:02. I did not open the files of auditor 2.

## Verdict: ACCEPT WITH FIXES

**0 FATAL, 1 MAJOR, 3 MINOR.** Every proof was derived again line by line; all are complete and correct. The MAJOR point is one sentence of the abstract that is false if it is read literally. `code_audit1/fixes.diff` contains all fixes; it was applied to a copy and compiled (16 pages, no warnings).

## A. Issues

Old and new texts are exactly those in `code_audit1/fixes.diff`; every old text occurs once.

**F1. MAJOR (abstract).** "The proof compares the affine isoperimetric inequality for K with the opposite inequality, which we prove for all origin-symmetric convex bodies in isotropic position in ℝ³, with equality only for balls." The opposite of the affine isoperimetric inequality is false for general isotropic bodies: polytopes have affine surface area 0. What Theorem 2 proves is the opposite of the inequality Φ(K) ≤ 1, which the affine isoperimetric inequality becomes only after (P8) has been inserted (Proposition 2.1, Remark 2.2). Section 1.2 says it correctly.
New: "For a body with this property the affine isoperimetric inequality becomes an inequality between the volume, the surface area and two moments of the function u ↦ |K∩u^⊥|. We prove the opposite inequality for all origin-symmetric convex bodies in isotropic position in ℝ³, with equality only for balls."

**F2. MINOR (credit, Lutwak).** The intersection body is due to Lutwak, Adv. Math. 71 (1988), and Problem 5 in the form IK = cK° is his Open Problem 12.6 in the Handbook of Convex Geometry (1993); [MSY25, Section 9.2] quotes it so. Both were missing. Two references and two half-sentences added in Section 1.3.

**F3. MINOR (credit).** Section 1.4: the curvature image operator was introduced by Petty [Pet85] (so also [Iva20, Section 1]). A uniform factor c_n < 1 as in Corollary 5(b) was suggested, in a similar form and on numerical evidence, in [Iv1, Section 4]. One half-sentence and one sentence added.

**F4. MINOR (measurability).** Lemma 4.2(c) and the proof of Lemma 4.3: the set S′ has to be a Borel set, as is said later for the other set S′. Two words added at each place.

## B. Proofs, statement by statement

| Statement | What was derived again | Result |
|---|---|---|
| (2.1)–(2.5), Proposition 2.1, Remark 2.2 | normalization of Φ and its degree; Hölder with exponents (n+1)/n, n+1; both constants C₁, C₂ | complete and correct |
| Lemma 2.3, Proposition 2.4 | homogeneous extensions, V₁(TK,L), the substitution for functions of degree −n, the factor \|det T\|^{1−n}; the isotropic image | complete and correct |
| Remark 2.5 | second-order expansion for all n by hand; coefficient 0 for k = 2 and ≥ 3n+9−9/(n+1) for k ≥ 4 | correct |
| Lemma 2.6 | for all n: the four comparison functions, their second moments, the sign changes, the case h < l; (c) for every traceless M | complete and correct |
| Lemma 3.1 | constants 2 and 27/10; √2−1; the projections of ρ⁵ | complete and correct |
| Lemma 3.2 | Jacobian, formula for ∇ρ, chord of √(1+y) with 1/(1+Q) ≥ 7/20, weights 6 and 20 | complete and correct |
| Lemmas 3.3, 3.4 | the claim (z+e)³ ≤ (z+3e₊)(1+p)⁴ in both cases; 9/64, 7/64, 45/32, 35/32 | complete and correct |
| Lemma 3.5, (3.2)–(3.4), Theorem 2 | the bounds T₁–T₄, the identity 3X−2Y−Z = E[x²ψ(ρ)], the chain and its equality case | complete and correct |
| Theorem 1 | from Theorem 2 and Proposition 2.4; no smoothness is used | complete and correct |
| Remark 3.6 | every step: ψ > 2, w < 21, V < 0.1, W ≤ 0.7, the version with the factor 6 | complete and correct |
| Remark 3.7 | asymptotics of the sections of long cylinders; constant (4/9)J₃⁴/J₄³ = 0.77173… | correct |
| Lemma 4.1 | expansion of both logarithms, error C√ε | complete and correct |
| Lemma 4.2 | the numbers 5ε, 1/2, 3; the change of variables for expanding maps | complete and correct (F4) |
| Lemma 4.3 | the value 1+p·tan²α/(4\|Y\|²), monotonicity of the normal map, 1/12 | complete and correct |
| Lemma 4.4 | (4.2); the semiconcavity constant 3; (4.3)–(4.5); t(s), t′(s), T−t(s); the restriction s ≤ 1−η/2 | complete and correct |
| Lemma 4.5 | (a) by smooth test maps and duality; (b) by continuous approximation of ∇f and (4.2) for s ≤ 1−η/2 | complete and correct |
| Lemmas 4.6, 4.7 | the position after a dilation; compactness of ℳ on even functions for n ≥ 3; the errors F_j | complete and correct |
| Theorem 3 | d₀ ≥ Λ(f) and d₀ > 0 also for f = 0; sharpness with degree 4 | complete and correct |
| Remark 4.8 | the number 2/5: E G = R²/6 and E\|∇φ\|² = 5R²/12 for hexagons with circumradius R | correct |
| Proposition 4.9 | formula (4.10), the moments, the coefficient of t² by hand; γ_n see Section C | complete and correct |
| Corollaries 4, 5 | both cases of (5.1); compactness, continuity and induction | complete and correct |

These include all items that `STATUS.md` lists with fewer than two checks: Proposition 4.9 for n > 40, Remarks 2.5, 3.6, 4.8, Lemma 2.6 for general n, Lemma 4.6.

## C. Computations

1. `code/check_table.py` and `code/borderline.py` run again: the same output as in the `.txt` files. The programs were read; they compute what the paper says.
2. *Independent exact check of Lemma 3.5 and Remark 3.6:* `code_audit1/psi_bernstein.py` proves ψ > 1/3 and w < 21 on [1/2, 37/20] and ψ > 2 on [0.5477, 1.8258] ⊃ [1/Q, Q] with Bernstein coefficients, without the table and without Sturm's theorem, and checks the identity (3.3).
3. *Independent test of γ_n:* `code_audit1/gamma_quadrature.py` uses neither formula (4.10) nor a series. It computes h_K by maximization and the Radon transform by quadrature with 70 digits. For n = 3, 4, 5, 7, 12, 45, 100 the result agrees with the printed formula to a relative difference below 10⁻¹⁴; the same holds for the coefficient of t² (`gamma_quadrature.txt`).
4. *Tests of Section 3:* `code_audit1/bodies.py`: cube, octahedron, icosahedron, cylinder, double cone and 150 random polytopes in isotropic position. All inequalities of the chain (3.4), the bounds of Lemma 2.6 and Φ ≥ 1+V hold; smallest Φ for the random polytopes 1.24, Φ = 1.82 for the cube (`bodies.txt`; evidence only).
5. *Lemma 4.4(b)* was also tested in the plane on 60 random polygons near the circle, with η = 1/20: the left side is at most 0.44 times the right side (evidence only).
6. *The sentence on n = 4, 5, 6 in Section 1.6:* an own rough Monte Carlo test gives Φ > 1.5 for cubes, cross-polytopes and random polytopes (evidence only).

## D. Title, abstract, credit, quotations

- *Title and abstract against the theorems:* after F1 the abstract claims exactly Theorems 1–3, Corollaries 4, 5 and Proposition 4.9 ("for no other c" needs the proposition). "No smoothness" is right for both parts.
- *Source* [BP56], pp. 91, 92, read in the scan: both quotations and the sentence on the interpretation are verbatim; the planar case is only stated there.
- [ANRY21] read: Theorem in Section 1 (both problems, Banach–Mazur distance, n ≥ 3), Sections 4 and 8 (isotropic position, no harmonics of degree 2 up to a small error), Lemma 3 and Section 9 (implicit L² estimate). Credited correctly. [ANRY23] is cited as a survey.
- [FNRZ11] read: convergence for star bodies near the ball; Section 2 contains the linearization, the bound 3/(n+1) and the linear map that removes degree 2. Credited correctly.
- [MSY25, Section 9.2] (quotation verbatim), [Iva20, Section 1], [Spe26, Corollary 1.5], [Mel26], [OMN26] (two of the notes), [BMS19, Theorem 6.2] (it says that Petty mentioned the planar case without proof), [FMZ23, Theorem 1], [Iv1] (Theorems A, H, Proposition D, Conjecture S, Remark 4.1), [Iv2] (Theorems 1, 2, Proposition 4, Lemma 2.1, Section 6): the paper quotes all of them correctly.
- *Blaschke–Santaló inequality with its equality case:* [Sch14, Section 10.7] and [FMZ23] are enough; the history (Santaló, Petty, Saint-Raymond, Meyer–Pajor, Meyer–Reisner) is in [FMZ23]. No idea of the work of Meyer and Reisner or of Ryabogin and Zvavitch is used beyond [FNRZ11].
- *Not opened by me:* [ARSY25] (full text not accessible to me; abstract and key words agree with the sentence in Section 1.4), [Fei26], [Hen80], [Fra99], [Bor10], [Day47].
- Bibliographic data compared by DOI with Crossref and DataCite: no error.
- *Priority:* nine arXiv queries at 11:54 (newest entry on Busemann–Petty problems: 20 December 2026): no result on Problem 8. DataCite (43 records with Busemann and Petty in the title, 3 with the eighth problem in the description): nothing new either.
- Author line, `pdfauthor`, disclosure sentence (once): right. No internal jargon, no undefined or double labels, no unused references or macros.

## E. Notes for the merger

- If sections on n = 4 or on large n are added, these places change: title, abstract, Theorem 1, the first sentences of Sections 1.2 and 1.6 ("open for n ≥ 4", "We did not succeed in proving it for n ≥ 4"), Section 1.5, the list of new results in Section 1.4.
- `paper/busemann-petty-revolution` (Section 1.5) and `paper/busemann-petty-5` still call Problem 8 open in ℝ³ and Conjecture S open near the ellipsoids; this is listed in the `AUDIT.md` of the target, Section 7.

## F. Files (md5)

| File | md5 |
|---|---|
| `main.tex` (at the end of the audit, unchanged) | a96e3dd03765a8202146db65e6e583cf |
| `code_audit1/fixes.diff` | 49a7f195e3e96f91f385254dc00144b2 |
| `code_audit1/psi_bernstein.py` | 3e676d7d30ea1021cef29419c3e92f1a |
| `code_audit1/psi_bernstein.txt` | 7ac92fbd761be1eb970999c86904637e |
| `code_audit1/gamma_quadrature.py` | 846d24fad28082d1c673096c2ef32610 |
| `code_audit1/gamma_quadrature.txt` | 7bd1ca8541da09fc078d33ae4c4bddd1 |
| `code_audit1/bodies.py` | 16f56b38b109c0722638095afecaea2c |
| `code_audit1/bodies.txt` | fbd3bd50d40e72dc71888b65bd922ad8 |
