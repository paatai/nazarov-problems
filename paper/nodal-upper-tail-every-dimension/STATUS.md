Curated by Paata Ivanisvili

# STATUS — paper/nodal-upper-tail-every-dimension

Status: draft 1, before the paper audits. It waits for the target checks (hostile audit A has verdicts, blind reconstruction A is running). Tuesday 22 December 2026, 05:14 PT.

- **Title:** "The upper tail of the number of nodal components of analytic Gaussian fields in every dimension". 24 pages, `amsart`.
- **Target:** `targets/nodal-upper-tail-high-dimension` (problem N095, catalogue P100-Q3, parts (a) and (b)).

| File | md5 |
|---|---|
| `main.tex` | c1d4c96543de82004cba2944bcaf7918 |
| `main.pdf` | a07ee9004eb45052669bfe174b476497 |

Sources: `constructor_A.md` 787f0bdc6da11fdc647491c8c8d28988; `audit_hostile_A.md` 5b8de4bd41a7f9f65f42ebca86887bc6 (version of 05:07 PT).

## Paper statement → source → checked?

| Paper | Source (target) | State |
|---|---|---|
| Theorem 1.1, (A) and (B) | Theorems 1, 7, Corollary 4(a) | hostile audit VALID; blind check running |
| Theorem 1.1, (C) | Theorem 3, Corollary 4(c): level 0, cubes | **more general in the paper (N4)** |
| Theorem 1.2, Corollary 1.3 | Theorem 2, Corollary 4(b) | hostile audit VALID; blind check running |
| Theorem 1.4 | Theorem 5; upper bound for (C): remark in Section 9 | hostile audit VALID; blind check running |
| Theorem 1.5 | Theorem 6 | hostile audit VALID; blind check running |
| Lemmas 2.1, 2.3, 2.5–2.7, Corollary 2.4 | Lemmas 2.1, 2.2, 2.4–2.6, Corollary 2.3 | same proofs |
| Lemmas 3.1, 3.2, Proposition 3.3 | Lemmas 3.2, 3.3, Proposition 3.4 | proof changed in one step (N2) |
| Lemma 4.1, Proposition 4.2, Lemma 4.3 | Sections 4.1, 8.1, 8.2, 10 (C1), (C4) | **new form (N1)** |
| Lemmas 5.1, 5.2, Proposition 5.3 | Proposition 4.2 | same proof, split into three statements |
| Propositions 6.1, 6.2 | Propositions 5.1, 5.2 | same proofs |
| Proposition 7.1 | Proposition 6.1 | **new proof (N3)** |
| Section 8.1 | [BF] 11.5, [BL] 8.7, [TU] 9 (targets), `paper/nodal-upper-tail-plane` Section 8 | one proof for (A), (B), (C) (N4) |
| Section 8.2 | `paper/nodal-upper-tail-ensembles` Section 7.4 | cited |

## Deviations from the report (the paper auditors should read these first)

- **N1 (one framework).** All six classes are treated by one notion, "windows at the height h" (Section 4.3), with algebraic polynomials. For class (B) the radius is ρ_h = h and the window is a product of differences of error functions; the report used trigonometric polynomials, periodization and ρ_h ≍ √h. The windows for (A), (B), (C) are verified in full; those for (K), (T), (S) come from property (P3) of the ensembles paper.
- **N2 (approximation).** In Proposition 3.3 the Lagrange functions are approximated by partial sums of Chebyshev series in a domain of width b, not by Taylor polynomials. This covers the strip fields.
- **N3 (very low peaks).** Section 7 works in one rational chart in R^m, where F is a polynomial after multiplication by a power of an explicit factor. For Kostlan's ensemble at a level ℓ ≠ 0 it uses F² − ℓ². The report embedded the manifold in R^{m+1} or R^{2m} and used a determinant formula and a parity argument; none of them is needed now.
- **N4 (class (C)).** Theorem 1.1 holds for (C) at every level and for every bounded open convex S. The report claims level 0 and cubes. The proof is complete in Section 8.1. The hostile audit proves the same independently (its supplement S3).
- **N5 (Theorem 1.4).** The function g in the lower bound and the small ball estimate (Section 9.4, Šidák's inequality) have one form for (A) and (B). The upper bound is stated for (C) at every level.
- **N6.** Lemma 4.3 has an additional factor ρ^m compared with Lemma 4.1(ii) of the report. This is enough for all uses here.
- **N7.** Remark 2.2 (the simple bound without the square) is new.

## Fixes of the hostile audit

F1 (credit of McA26, with the hypothesis that excludes the level 0 of the Bargmann–Fock field), F2 (rarefaction results; Lakshmi Priya's overcrowding theorem for m = 1), F3 (which peaks are counted for (C)): included. F4 and E1, E2 concern the sheet and the report; the corresponding places of the paper are correct. The supplements S1, S2, S4 of the audit are not in the paper. I checked all four and found them correct (`targets/nodal-upper-tail-high-dimension/constructor_A2.md`, md5 5bbc08042e1840b7170e61bd6ee8da2a, part 2); part 3 there has LaTeX text for S4 (joint tails) and the statement of S1 with the changes it needs, in case they are to be added before the paper audits.

## Points that a referee should check first

1. Lemma 2.1 and the weight w. 2. Proposition 4.2, case (B): estimate (4.5) and the order of the choices η_1, δ_1, L_1, h_1. 3. Section 7: the function u for (K) with ℓ ≠ 0, the constant Γ, and the density of (F, ∇F) in the Kac–Rice step. 4. Proposition 5.3, Step 1: C_g does not depend on η_1, C_* does not depend on r. 5. Section 8.2: that Section 7.4 of the ensembles paper uses its core estimate once. 6. Section 9.3, property (b).

## Build and hygiene

Three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, warnings, undefined references, overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. Author line and `pdfauthor` as in the rules; the acknowledgment sentence occurs once; no other mention of tools, models, companies or e-mail addresses. No code and no numerics in the paper. No git command that writes was run.

Bibliography: AL25, Anc24, ANW25, BDFZ20, BMR20, Bor75, DL22, GS24, GW11, LP23, LP26, McA26, NS09, NS16, NZ24, Roz17, RV19, SC78, Sod16 as in the two companion papers (checked there); BCRS96, DRRV23 (with erratum), KN20, Pit82, Sid67 checked against Crossref, DB26 and FY26 against arXiv, on 22 December 2026. Opened for this paper: McA26 (Assumption ArmDecay-NonCrit, Theorem 2.4, Corollary 2.5), LP23 (Theorem 1.1 and its consequences).
