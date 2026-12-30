Curated by Paata Ivanisvili

# INTEGRATION: target `riesz-reflectionless-additions` (problems N047, N055, N060, N054; 29 December 2026, 16:38 PT)

The verdicts are in `AUDIT.md`. Four existing papers got a new version, and four sheets got a new item. No git command that writes was run. `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` and `catalog/openness/*` were not touched; the texts for them are below.

## 0. Summary

| Part | Problem | Paper (new version) | New statements | Pages | `main.tex` md5 | `main.pdf` md5 |
|---|---|---|---|---|---|---|
| A | N047 | `paper/riesz-max-principle`, version 2, 22 pp. (before 17) | Theorem F (p. 3); Section 9: Theorem 9.1, Corollary 9.22 | 16 to 21 | cec4b378bf8aadfec83c9de70b6df3ba | 24f5d4f4c26351f6b95c15d2a344e3b4 |
| B | N055 | `paper/reflectionless-growth`, version 3, 31 pp. (before 25) | Theorem 3 (p. 4); Section 14: Proposition 14.3, Lemma 14.4, Proposition 14.9 | 26 to 31 | 8cbb27892ded559bc9a118406006597e | c705b3afef36bae12e035fbb161a1d93 |
| C | N060 | `paper/reflectionless-products`, version 18, 160 pp. (before 154) | Theorem CF (pp. 18 to 19); Section 25: Proposition 25.3, Lemmas 25.4 to 25.11 | 154 to 159 | 72c813efac3df81a655f9b9836b45ca6 | 42d952ec3f15b37bad73937cc2fd2765 |
| D | N054 | `paper/pv-cauchy-structure`, version 2, 19 pp. (before 17) | Section 11: Proposition 11.1, Remarks 11.2, 11.3 | 16 to 18 | 54b051e2e02a2a1e91cace6691cfb0c3 | a7be78efc6f5eb43e2d62817631f830c |

In all four papers the numbers of the older sections, theorems, formulas and problems are unchanged (compared with the label files of the old versions). All builds are without warnings, undefined references and overfull boxes. The status of the four papers is now "DRAFT, paper audit pending"; the older parts had passed two paper audits. The points that a paper auditor should attack are listed in the four files `STATUS.md`.

**Choice of the papers.** Part C went to `reflectionless-products`, because this is the paper that treats N060; `reflectionless-higher-codimension` treats N051 and N052. Part D went to `pv-cauchy-structure`, because Theorem 1 and Remark 10.2 there already treat solutions with atoms; `cauchy-pv-zero-density` treats measures without atoms.

**The missing lemma (ML₁) in the paper on the maximum principle.** Its Problem 3 asked for (ML₁), the density bound θ_μ ≤ C sup_{supp μ}|R¹μ|, for d ≥ 3. Theorem 9.1 proves it for every d ≥ 2 (Corollary 9.22). So the problem is answered; it stays in the text with a note.

**Deviations from the audited text.** See `AUDIT.md`, "Which proof is printed" and "Statements in the papers that go beyond the two checks".

## 1. Fields for `problems.yaml`

The texts are complete and replace the present ones. Fields that are not named stay as they are; in particular `literature_status: STILL OPEN`, `progress: partial` and `result: partial` do not change. The lists `papers` and `target` can stay; if one wants, `riesz-reflectionless-additions` can be named in the block of the problem.

### N047

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the maximum principle sup_{ℝᵈ}|Rˢμ| ≤ C(d, s) sup_{supp μ}|Rˢμ|, for all μ ≥ 0 with continuous compactly supported density, holds for 1 ≤ s < 4/3 in every dimension d ≥ 3, and for 4/3 ≤ s < 4/3 + η_d with some η_d > 0 that is not explicit. This is Conjecture 1.1 of Eiderman and Nazarov (2018) for these s; it was known for 0 < s < 1 and d − 1 ≤ s < d. For 1 < s < 4/3 + η_d the proof is their compactness argument together with the theorem that for these s the only reflectionless measure with μ(B(x, r)) ≤ Crˢ is zero (N052). For s = 1 lines carry such measures, and another argument is used: by the positivity of the symmetrized scalar kernels (Mateu, Prat and Verdera 2011) the limit measure of a failing sequence and its blow-downs are not carried by a line, whereas a bound for the Menger curvature shows that one of them is. New as far as we can tell. Results on the best constant C*(d, s): for measures with continuous density on an m-plane, m − 1 ≤ s < m, the sharp constant is ρ_m(s) = Γ((m − s)/2)Γ((m + 1)/2)/(Γ(m/2)Γ((m + 1 − s)/2)) (approached, never attained; π/2 in ℝ³ at s = 1). For every integer m ≤ d − 1 and 0 < s < m, C*(d, s) ≥ (1 + ρ_m(s)²)^{1/2}; so C*(d, s) → ∞ as s ↑ m, the constant of Eiderman and Nazarov for 0 < s < 1 blows up as s ↑ 1, and C*(3, 1) ≥ 1.8620. The principle also holds for measures f dσ on round spheres in ℝ³ for every 0 < s < 2, and on round m-spheres in ℝᵈ for s = 1, m ≥ 2, and for m − 1 ≤ s < m, s > 1, in the last case with best constant of exact order (m − s)⁻¹ as s ↑ m. New as far as we can tell, except the Menger curvature identity at s = 1 (Melnikov–Verdera). Open: the principle for 4/3 + η_d ≤ s < d − 1

`short_title`:

> Maximum principle for the s-Riesz transform for 1 ≤ s < 4/3 in every dimension d ≥ 3; sharp constants on planes, lower bounds for all s

`status_refs` (the present entry stays, one is added):

```yaml
  - label: V. Eiderman, F. Nazarov, Oper. Theory Adv. Appl. 261 (2018); 0 < s < 1, radial densities, counterexamples to stronger versions
    url: https://doi.org/10.1007/978-3-319-59078-3_12
    locator: Thm 2.3, Prop. 3.1
  - label: J. Mateu, L. Prat, J. Verdera, Indiana Univ. Math. J. 60 (2011); positivity of the symmetrized scalar Riesz kernels, used here for s = 1
    url: https://doi.org/10.1512/iumj.2011.60.4355
    locator: Lemma 1
```

### N055

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the answer to Question 10.4 of Jaye and Nazarov is yes for 1 < s < (1 + √97)/6 ≈ 1.808, for 2 < s < (1 + √17)/2 ≈ 2.561, and, if d ≤ 11, for 3 < s < (5 + √217)/6 ≈ 3.288: every nonzero measure μ on ℝᵈ with μ(B(x, r)) ≤ Λrˢ that is reflectionless for the s-Riesz transform satisfies μ(B(0, R)) ≥ R^{s/2+ε} for all large R, with some ε = ε(s) > 0. (For 1 < s < 4/3 + η_d there is no such measure, see N052.) More precisely, let s ∈ (1, d − 1) be not an integer, k = ⌈s⌉, and s ≤ 3, or s ≥ d − 3, or d ≤ 11. Then R^{−g}μ(B(0, R)) → ∞ for every g < 2k/(3s + 3 − 2k), and limsup R^{−g}μ(B(0, R)) = ∞ for every g ≤ 2k/3. Moreover, for every s ∈ (1, d − 1), integer or not, limsup R^{−g}μ(B(0, R)) = ∞ for every g < s − 1 if s ≤ 5, or s ≥ d − 3, or d ≤ 19; for every g < 4 if s ≥ 5; and for every g < (s + 1)/2 if s ≥ 3 and s ≥ d − 7. So along a sequence of radii the exponent s/2 + ε is reached for every s ∈ (1, d − 1), integer or not, except possibly for s = 2 (d ≥ 4) and for 8 ≤ s < d − 7 (d ≥ 20). The proof of the last theorem tests the equation with the fields |x − p|^{−κ}(x − p); in the limiting case κ = s − 1 the positivity of the quadratic form that results is a theorem of Eilertsen (2001) for s ≤ 5 and for s ≥ d − 3. New as far as we can tell: the results on reflectionless measures, and the ranges beyond Eilertsen’s. Earlier result for every s ∈ (1, d − 1), integer or not: μ(B(0, R)) ≥ cR^b for all large R, for every b < (s − 1)/(s + 3) if s ≤ 2 and for an explicit b(s) > 0 if s > 2, with a uniform constant if μ(B(0, 1)) ≥ 1; and a part of μ that is isolated by an empty annulus is light and nearly flat. Open: the exponent s/2 + ε for all large R for the other s, in particular for all integers s; the same along a sequence of radii for s = 2 and for 8 ≤ s < d − 7; the strong form μ(B(0, R)) ≥ cRˢ

`short_title`:

> Nonzero reflectionless measures for the s-Riesz transform: mass at least R^(s/2+ε) in B(0,R) for 1 < s < 1.808 and 2 < s < 2.561, for a sequence of radii also for 2 < s < 8, and a power lower bound for every s > 1

`status_refs` (there is no such field now):

```yaml
  status_refs:
  - label: S. Eilertsen, J. Funct. Anal. 185 (2001); positivity of the quadratic form behind the theorem on sequences of radii, in the limiting case (used and generalized here)
    url: https://doi.org/10.1006/jfan.2001.3777
    locator: Introduction, after (6); Section 5, (41)
```

### N060

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: the reflectionless measures for R^s, s ∈ (d−1, d), are much richer than the three examples of the source (Lebesgue measure, one hyperplane, equally spaced hyperplanes), which the source lists without conjecturing that the list is complete; the full description remains open. The measures invariant under all translations parallel to a hyperplane are the products m_{d−1} ⊗ ν, and for them the question is equivalent to a one-dimensional one for ν with the kernel sign(t)|t|^(−β), β = s − d + 1, in which an atom does not act on itself. (1) Locally finite families of parallel hyperplanes with a constant weight on each: for every sequence of positive weights w_0, w_1, … with infinite sum there are positions p_0 < p_1 < … → ∞ such that ν = Σ w_j δ_{p_j} is reflectionless; they are unique up to a translation and a dilation and depend continuously on the weights; if the sum is finite, there are none. For sequences infinite on both sides, with infinite sum on each side, such positions exist, and they are unique in the same sense if w_n/(w_0 + … + w_n) → 0 on both sides, for instance if the weights are bounded above and below; periodic weights force periodic positions. With equal weights there are, up to similarity, exactly three reflectionless locally finite families: one hyperplane, the equally spaced family, and one family that is infinite on one side only. (2) Arbitrary masses on a half-line: the ordered masses of ν (any family of atoms, which may accumulate, and a non-atomic part), with infinite total mass, can be prescribed arbitrarily, and behind two isolated atoms they determine ν up to a translation and a dilation. (3) Structure of every reflectionless ν: each atom is an isolated point of the support, the non-atomic part has a density, the interaction energy is locally finite, and every bounded gap of the support has an atom at an endpoint; full support forces ν = c dt, support [0, ∞) forces ν = c t^(β/2) dt; ν is characterized by a minimum property of the energy in windows and, unless it is a single atom, determined by its restriction to the complement of any compact set. The periodic ones are the minimizers of an interaction energy among monotone rearrangements, and their supports can be nowhere dense. (4) Growth on a half-line: mass o(R^(1+β/2)) in [0, R] forces a single atom; half-line sequences as in (1) with w_n/(w_0 + … + w_n) → 0 have mass that is regularly varying with index 1 + β/2. (5) Not product measures: for every λ > 1 there is exactly one exponent κ (in an explicit interval) for which Σ_j λ^(jκ) σ_{λ^j}, a sum of surface measures of concentric spheres, is reflectionless; the growth exponents of these measures fill (d, d + β). (6) Continuous fields, for all measures and not only products: if the field of a reflectionless μ ≠ 0 is continuous and bounded, then μ = c m_d; if it is continuous and satisfies a growth condition for the stable process of index d + 1 − s, or if it is continuous and μ is homogeneous, then μ is c m_d or the image of c (x_d)_+^(β/2) dm_d under a rigid motion. New as far as we can tell. Classical ingredients: t^σ is σ-harmonic on the half-line; the uniform boundary Harnack principle for α-harmonic functions (Bogdan, Kulczycki, Kwaśnicki 2008); one-dimensional energies are convex along monotone maps (McCann); comparison of forces at an extremal gap (Georgakopoulos–Kolountzakis 2017, for equal particles). Open: an explicit full description, also for product measures; uniqueness for two-sided sequences with dominating weights and for general masses on a half-line; whether full support forces Lebesgue measure for measures that are not product measures and have a discontinuous field; the structure of the measures that are not product measures: by (6) their field is discontinuous or violates the growth condition. Items (1) and (2) are not in the paper.

`short_title` (unchanged):

> Reflectionless measures, Riesz transform of codimension below one: weights of parallel hyperplanes in a half-space are arbitrary and fix their positions; equal weights give exactly three families

`status_refs` (the two present entries stay, two are added):

```yaml
  - label: K. Bogdan, T. Kulczycki, M. Kwaśnicki, Probab. Theory Related Fields 140 (2008); uniform boundary Harnack principle for α-harmonic functions (used for measures with a continuous field)
    url: https://arxiv.org/abs/math/0607561
    locator: Lemma 3, Theorem 1
  - label: L. Caffarelli, X. Ros-Oton, J. Serra, Invent. Math. 208 (2017); the same mechanism for convex solutions of obstacle problems (related, does not treat the question)
    url: https://doi.org/10.1007/s00222-016-0703-3
    locator: Theorem 4.1
```

### N054

`our_status`:

> verified (passed hostile audit and blind reconstruction) — partial: all solutions without atoms are known as limits of explicit algebraic ones (complex solutions in total variation, positive ones after small motions of the plane); every solution is a sum of point masses and of a density on a rectifiable set, and a set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. On a line the positive solutions without atoms are described completely, which answers the question of Melnikov, Poltoratski and Volberg (2008, p. 306). For the sets in the plane that carry non-zero positive solutions without atoms there is no Borel criterion: the compact sets with this property form a complete analytic family in the space of compact sets, even among the sets of finite length on countably many concentric circles. A question of Martínez-Finkelshtein and Rakhmanov has a negative answer: there are positive solutions of finite energy that are not critical with respect to any compact polar set (announced first, with other measures, in an unrefereed preprint of Koide). For solutions with atoms whose maximal Cauchy transform is integrable there is a criterion in terms of the atoms, and the positive ones are the point masses. Open: a characterization of the other solutions with atoms (for real measures these are the point vortices and vortex sheets at rest; for finitely many atoms the literature has the number of solutions for generic masses, O’Neil 1987, and complete lists for the mass ratios −1 and −2, the Adler–Moser and Loutsenko polynomials); a description of the positive solutions off a line that goes beyond approximation; explicit answers for special classes of sets, for example smooth arcs, finite unions of arcs, or subsets of real-algebraic curves. In detail: a solution is a finite complex measure ν whose principal-value Cauchy transform vanishes |ν|-almost everywhere; let Cν(z) = ∫dν(w)/(z−w). The explicit solutions live on finitely many disjoint C¹ arcs with end points a_i, b_i and have Cν = P(z)∏((z−a_i)(z−b_i))^(−1/2), where the degree of the polynomial P is less than the number of arcs. A complex measure without atoms is a solution if and only if it is a limit in total variation of such measures; if also the arcs converge in length to a given rectifiable set, this describes all densities on that set. A positive measure without atoms is a solution if and only if it is a limit of positive explicit solutions, in total variation after homeomorphisms of the plane that tend to the identity in the Lipschitz sense. These are approximation theorems, not parametrizations. On a line there are a formula (the exponential representation) and a geometric criterion: let {u+iv : 0 < v < πν(ℝ), u > H(v)} be the image of the upper half-plane under a primitive of Cν; then ν is a solution without atoms if and only if for almost every v H(v) > −∞ and limsup_(v′→v) (H(v′)−H(v))/|v′−v| ≤ 0. On a Lipschitz graph the solutions correspond to functions of the Smirnov class on both sides with equal boundary values. If ν has the masses m_j at the points z_j and its maximal Cauchy transform is |ν|-integrable, then ν is a solution if and only if (Cν)² = Σ m_j²(z−z_j)^(−2) almost everywhere; then ν(ℂ)² = Σ m_j² (this is the proof of Melnikov, Poltoratski and Volberg, who treat measures without atoms). The result that there is no Borel criterion is a statement on the sets that carry positive solutions, not on the measures, which form a Borel set; it does not concern finite unions of arcs. No finite union of arcs of concentric circles carries a non-zero positive solution without atoms, but every short arc does after adding countably many such arcs of arbitrarily small total length. The pull-back of a positive solution without atoms and with compact support on a line under a non-constant polynomial is a positive solution. Earlier results: a structure theorem for all complex measures at the points where the maximal Cauchy transform is finite (for positive measures Tolsa 2007, for complex measures on a line Jones and Poltoratski 2004); the square of the Cauchy transform of a solution without atoms does not jump across the carrier; all complex solutions with a finite exceptional set. Known before: complex solutions on every bounded set of positive length on a line (Widom 1960, Clancey 1975) and the correspondence between measures and domains on a line (Eremenko and Yuditskii 2012). New as far as we can tell: the approximation theorems, the criterion on a line, the structure theorem for complex measures with infinite density, and the result on the sets that carry positive solutions.

`short_title` (unchanged):

> Measures whose principal-value Cauchy transform vanishes on them: limits of explicit ones; on a line described completely; no Borel criterion for the sets that carry positive ones

`status_refs`: only the first entry changes, all others stay:

```yaml
  - label: M. Melnikov, A. Poltoratski, A. Volberg, Publ. Mat. 52 (2008); non-trivial examples, a uniqueness theorem (its proof gives the criterion for solutions with atoms), and the question on comb-like domains that is answered here
    url: https://doi.org/10.5565/PUBLMAT_52208_03
    locator: p. 290; Theorems 2.1, 2.2, 2.6 (numbers of arXiv:0704.0621); Section 5, p. 306
```

## 2. Lines for `catalog/openness/B_riesz.md`

One line at the end of each block.

Block "P082-Q2 / P083-Q3 / P118-Q1" (N047):

```
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **P118-Q1 proved for \(s=1\) in every dimension \(d\ge2\), by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part A; sheet N047; for \(d=2\) known): \(\sup_{x,r}\mu(B(x,r))/r\le C(d)\sup_{\operatorname{supp}\mu}|R^1\mu|\), hence \(\sup_{\mathbb R^d}|R^1\mu|\le C'(d)\sup_{\operatorname{supp}\mu}|R^1\mu|\) for \(\mu\ge0\) with continuous density of compact support. Credit: Eiderman–Nazarov (compactness), Mateu–Prat–Verdera (positivity of the symmetrized scalar kernels). With the earlier result the principle holds for \(1\le s<4/3+\eta_d\). Open: \(4/3+\eta_d\le s<d-1\).
```

Block "P104-Q3" (N055):

```
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **Larger exponents along a sequence of radii, integers included, by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part B; sheet N055): for \(1<s<d-1\) and nonzero nice reflectionless \(\mu\), \(\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty\) for every \(g<s-1\) if \(s\le5\) or \(s\ge d-3\) or \(d\le19\), every \(g<4\) if \(s\ge5\), every \(g<(s+1)/2\) if \(s\ge\max(3,d-7)\). The positivity behind it is due to S. Eilertsen, J. Funct. Anal. 185 (2001), in the limiting case. The bound \(R^{s/2+\varepsilon}\) along a sequence of radii is now open only for \(s=2\) (\(d\ge4\)) and for \(8\le s<d-7\) (\(d\ge20\)). Question 10.4 asks for all large \(R\) and is not affected.
```

Block "P111-Q2" (N060):

```
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **Measures with a continuous field, by this project** (hostile audit and blind reconstruction VALID, with "locally finite" in place of "nice"; `targets/riesz-reflectionless-additions/AUDIT.md`, Part C; sheet N060, item (33)): let \(\mu\ne0\) be reflectionless with a continuous field \(F\). If \(F\) is bounded, then \(\mu=c\,m_d\). If \(F\) satisfies a growth condition for the \((d+1-s)\)-stable process, or if \(\mu\) is homogeneous, then \(\mu\) is \(c\,m_d\) or the image of \(c\,(x_d)_+^{(s-d+1)/2}dm_d\) under a rigid motion. Credit for the mechanism: Bogdan–Kulczycki–Kwaśnicki (boundary Harnack principle), Caffarelli–Ros-Oton–Serra and Caffarelli–Salsa–Silvestre (obstacle problems). Open: everything with a discontinuous field that is not a product, and an explicit full description.
```

Block "P097-Q2" (N054):

```
- 2026-12-29, 16:38 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part D; sheet N054, part (F); partial): if \(\nu\) has the masses \(m_j\) at the points \(z_j\), \(C(\nu)\) exists \(|\nu|\)-a.e. and \(C_*\nu\in L^1(|\nu|)\), then \(C(\nu)=0\) \(|\nu|\)-a.e. if and only if \((\mathcal C\nu)^2=\sum_jm_j^2(z-z_j)^{-2}\) a.e.; then \(\nu(\mathbb C)^2=\sum_jm_j^2\), and a positive solution of this kind is \(0\) or a point mass. The proof is that of Melnikov–Poltoratski–Volberg, arXiv:0704.0621, Theorem 2.2, with one more term. Open: solutions with atoms for which \(C_*\nu\) is not integrable.
```

## 3. Files changed or created

- `targets/riesz-reflectionless-additions/`: `AUDIT.md`, `INTEGRATION.md` (new).
- `paper/riesz-max-principle/`: `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`.
- `paper/reflectionless-growth/`: `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`; new: `code/gamma_phase_exact.py`, `code/gamma_phase_exact_output.txt`.
- `paper/reflectionless-products/`: `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`.
- `paper/pv-cauchy-structure/`: `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`.
- Sheets, `problem.tex` and `problem.pdf`:

| Sheet | New text | Pages | md5 of `problem.tex` | md5 of `problem.pdf` |
|---|---|---|---|---|
| `problems/N047-maximum-principle-for-riesz-transforms-below-cod/` | "The case s = 1"; open items | 8 (before 7) | 6a91004ba7144c857ab1587647155ff9 | 75c74b20425240b1ba058b7c2c07bd2f |
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/` | "Larger exponents along a sequence of radii, integers included"; open items | 9 (before 8) | 20891929ab10d13f76e3968904a05a07 | e3109d8546f328be2a513edc7433f0a1 |
| `problems/N060-full-description-of-reflectionless-measures-for/` | item (33), (e) in the header; "Still open" | 12 (before 11) | 148fbd6dbe4182bcd0aa5f8dcbd3e75a | 8f394f06cd1df6c1acaa326495c30b73 |
| `problems/N054-measures-in-c-whose-principal-value-cauchy-trans/` | part (F); first open item | 19 (before 18) | 38fd00677c0ef8f997d7a98c9e988e75 | 1f5dcdeac5d229294a55a125184c635a |

The uncommitted text of the literature helper on the sheet N054 (point vortices, 29 December) is kept word for word; so the commit of this sheet will contain both changes.

## 4. What is not done, and what the coordinator should know

1. **Paper audits.** The new parts of the four papers need two paper audits each. The first points to read are in `AUDIT.md`, "Statements in the papers that go beyond the two checks".
2. **An outdated sentence in a paper that was not in the task.** `paper/reflectionless-cubic-identity/main.tex`, line 201, says: "The maximum principle (…) is open for s = 1 and for all s ∈ [4/3+η_d, d−1)". It should now say that it is open for s ∈ [4/3+η_d, d−1), and that the case s = 1 is Theorem F of `paper/riesz-max-principle`. The sentence on Question 10.4 there is still correct.
3. **Title of the paper on the maximum principle.** "The maximum principle for Riesz transforms below codimension one: sharp planar constants and lower bounds" does not mention s = 1. It was kept, because other files cite it. If a new title is wanted: "The maximum principle for Riesz transforms below codimension one: the case s = 1, sharp planar constants and lower bounds".
4. **Not claimed.** The second proof of (C1) for bounded fields without continuity (fix C-4) was checked by one reader only. The remarks (a) to (c) and the by-product in Part A of the constructor's text are sketches. None of this is in the papers or on the sheets.
5. **Literature not opened.** The publisher's page of Eilertsen's paper was blocked; its full text was read in a machine-read copy, and formula numbers are cited instead of theorem numbers. Bañuelos and Bogdan (2004), Chang, Wang and Yang (1999) and Angelsberg (2006) are cited with the data of Crossref only. O'Neil (1987) was read by the literature helper.
6. **Items (30) to (32) of the sheet N060** are still not in a paper.
