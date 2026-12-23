Curated by Paata Ivanisvili

# Paper audit 2: `paper/nodal-count-variance-lower`

"Lower bounds for the variance of the number of nodal components of Gaussian fields", draft 1, 20 pages, `main.tex` md5 d226b42da80ddc5e5eb450777a8ee399.
22 December 2026, 03:38–04:10 PT (first version 04:00 PT). `AUDIT_paper_1.md` was not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 8

All proofs are complete and correct. The fixes concern one incomplete reason in an example, five citations or credits, and two one-sentence additions in proofs. They are in `code_audit2/fixes.diff` (md5 06880c30f2c34faf531cb92647d0163f; `patch -p1` inside the paper folder). With them the paper compiles in three runs without warnings, undefined references or overfull lines, 20 pages.

## 1. Statements

| Statement | Proof read line by line | Result |
|---|---|---|
| Theorem 1, Var N(f_n) ≥ cn, also for nodal domains | Section 6, case (B) | complete and correct |
| Theorem 2, random plane wave, ≥ cR | Section 6, case (P) | complete and correct |
| Theorem 3, regular and symmetric regular ensembles, ≥ cL²/(1+Q_L), and the consequences for γ <, =, > 1 | Section 6, cases (A), (B) | complete and correct |
| Theorem 4, spectral measure not singular, C² paths, all levels, both counts, balls and cubes, ≥ cR^d | Section 4 | complete and correct |
| Corollary 5, σ² > 0 in Theorem 3 of Beliaev–McAuley–Muirhead 2025 | after the statement | correct; the hypotheses were compared with the source (Section 3 below) |
| Theorem 6 (a), (b), (c), plane waves that are not isotropic | Section 7 | complete and correct |
| Theorem 7, isotropic wave, conditional | Section 7 | complete and correct; the hypothesis is marked as open everywhere |
| Theorem 8, common form of Theorems 1–3 | Section 6 | complete and correct |
| Remark 6.1 (not in the reports of the target) | Section 6 | correct: case (P) uses only (6.1), E F² = 1 and isotropy |

The abstract and the introduction claim nothing beyond these statements.

## 2. What I checked in the proofs

- **Lemma 2.2 (count along a path).** Step 1: the flow exists because ∂_s w has a continuous gradient; a component can enter or leave the domain only at a point of a facet with w = ℓ and ∇_S w = 0; for the cube this uses the dimension of the largest subspace in the tangent cone. Step 2: events at the same time (they occur in pairs in the antipodal case) are separated by the κ_i, and the sum does not depend on that. Step 3: the constant 5 in |Hx| ≤ 5ω|x|+5C|t| comes out of |∇χ| ≤ 2/ϱ and |x| ≤ 2ϱ; only u₀ ∈ C² is used. Step 4: all four cases, in particular d ≥ 3 with one of the two spheres connected, and the plane case with four end points. (ii), (iii): the two ends of a loop bound a sector of {u < ℓ}; so the new component appears when the critical value increases, also when the loop surrounds the other three sectors.
- **Lemma 2.3.** Sard's theorem is needed only for C¹ maps between spaces of dimensions k+q−m ≤ q. Correct.
- **Lemma 2.4, (2.4), (2.5).** Hypotheses of the Kac–Rice formulas with marks: only C¹ paths of (U_t, ∇U_t), non-degeneracy, no degenerate zeros. All are available.
- **Lemma 2.5.** |σ| ≤ 17/64 < 3/10, (1−σ²)^(−1/2) ≤ e^(σ²), (17/8)² < 5.
- **Proposition 3.2.** (3.3): recomputed, including tr(B²A) ≤ tr(BA) and Jensen's inequality with the mean of ω_p at most 1. Step 4: powers of α (α^(−d−1) for interior, α^(−d) for boundary events) and the curvature term on the sphere. Step 5: every error has the factor ε; the terms of order α without ε, which would spoil Theorem 4, do not occur. The image of D(p,r₁) under b contains the ball of radius r₁/(C₁α). Main term: E[η(p) | g_t(p) = θ] p(θ) = θφ(θ)⟨Bv_p,v_p⟩+O(ε), and θφ(θ) is increasing on [1/2,1]. So c₂ = φ(1/2)/144 is absolute.
- **Proposition 3.3.** 5c₅−4c₅ = c₅; Σω_p ≤ (1+λ)C₄βM ≤ 4λC₃C₄β|J|. Order of the choices: λ, then β₀, then M₀. In Theorem 4 β = α, in Theorem 8 β = ε₀; in both cases C₃ does not depend on the parameter.
- **Section 4.** The decomposition needs only a bounded set E of positive measure. Lemma 4.1: ∫|ξ|⁴dμ < ∞ follows from C² paths. Lemma 4.2: the shift functions have bounded third derivatives because of the same moment, and the bound is uniform in α. Lemma 4.4: all five moments; the facets need R ≥ 1/α, which is allowed because α is fixed at the end.
- **Section 5.** Lemma 5.1 (growth for complex θ), Lemma 5.2 (the deviations are at most 0.084 and 0.136, the paper allows 0.2), Lemma 5.3: order of the choices r_*, η, c_*, δ_*; the values at q₁, q₂, q₃ are positive, so the square is closed off at these corners and open only at 0.
- **Section 6.** Lemma 6.2: the lower bound s₀ depends only on C₀ and γ. Lemma 6.3(b): two cases, bounded and unbounded distance. Lemma 6.4: the constants are uniform over all limit fields, because α₁ is chosen before the compactness argument, and the support of the limit law contains every multiple of w(s·). Lemma 6.5: at the antipodal point the factor σ and the sign of u̇ cancel. Lemma 6.6: αQ_L ≤ ε₀.
- **Section 7.** (7.1) with the constant 2; Lemma 7.4 gives the Lipschitz property that (b) needs; Lemma 7.5: rank 2q+1 on the real space, 2q+1 ≤ 9R, the convolution of the coefficients for |j| > 3R; κR² → 0. In (c) J₀(3) = −0.26 < 0. In Theorem 7 the choice A = (C+1)/c_* gives (Var)^(1/2) ≥ R e^(−CA)/C.
- **Section 1.2.** Q_L = 4πL²/(2n+1), Q_L = 4πL²/D_L, the kernel of the sums of harmonics of the degrees between a₀L and L (see fix 1), Kostlan's ensemble, the example with four atoms. Section 1.5 (1): the quotient of traces is at most the dimension.
- **C² paths in Theorem 4.** The report of the target proves C³ first; STATUS.md gives the reason for the stronger form. In the paper it rests on Lemma 2.2 (Step 3), Lemma 2.3 and Lemma 4.1, and these need no third derivative. Correct.
- **Numerical control** (`code_audit2/`; no proof depends on it). `check_inequalities.py`: (3.3) on 400 random configurations, Lemma 2.5 on 2000, Lemma 5.2 on 3000, the kernels of Section 1.2 for L = 50, 200, 800; no violation. `check_loop.py`: a function w as in Lemma 5.3 with 20 random perturbations. When the critical value at the central saddle passes 0 upwards, the domain in the square is closed off by one curve in {|y| < 8}, in all 20 cases. (The change of the value must stay below η; for larger changes the other corners open as well, as the choice c_* = η/4 in the paper says.)
- **Section 1.5 (2), evidence only.** The numbers agree with `code/density.txt`. A new run of the program with 40 samples and another seed gives −0.0073 ± 0.0006 for ε = 0.5 and −0.0228 ± 0.0005 for ε = 0.9; the paper has −0.0071 and −0.0237 ± 0.0003.

## 3. Citations, compared with the originals

| Reference | Result |
|---|---|
| Nazarov–Sodin 2020 (arXiv:2006.07730) | quotation exact; definition of a regular ensemble, theorem and treatment of spherical harmonics as described; method: fix 4 |
| Sodin 2016 (lecture notes) | Theorem 1, Question 2 and the remark on C² paths exact |
| Beliaev–McAuley–Muirhead 2025 (arXiv:2303.07823) | Theorem 3 (Assumption 1: C³ paths; integrable covariance; components in the cube that do not meet its boundary), Theorem 4, Corollary 2 (exponent 7/2 for d = 2), Question 1 and the remark after it exact |
| the same, 2022 (arXiv:1908.10708) | Theorems 2.7 and 2.15, Sections 2.3 and 4: correct; Dini derivatives and rectangles: fix 2 |
| the same, 2024 (arXiv:2205.09085) | Theorem 1.3: correct up to the smoothness of the kernel: fix 3 |
| Hirsch–Lachièze-Rey 2026 (arXiv:2411.11429) | Theorem 5 with Assumptions 1 and 2: correct |
| McAuley 2026 (arXiv:2601.04002v2) | Theorem 2.3 (the numbering of version 2): correct; the covariance is integrable there, so Theorem 4 applies |
| Kurlberg–Wigman 2018 (arXiv:1707.00766) | Proposition 1.1, Theorem 1.3, Lemma 3.5: correct |
| Nazarov–Sodin 2009 | exponent 4−2/15 from Remark 1.2 there, as stated in the 2020 paper |
| companion paper | title and "Theorem 1.1" agree with its present draft |
| bibliographic data | the 12 journal articles agree with Crossref; the two books on random fields, the book of Szegő and the volume and pages of the lecture notes agree with zbMATH |

**Not checked at the source:** the theorem numbers in the books of Adler–Taylor (1.3.3, 2.1.1), Azaïs–Wschebor (6.2–6.4) and Szegő (7.3.3); I had no copy. The statements themselves are standard, and the paper uses them with the right hypotheses.

## 4. Novelty (22 December 2026, 03:49–04:00 PT)

arXiv (nine searches by abstract), Crossref (five), zbMATH (seven), HAL (four), DataCite with Zenodo (nine), Hexagon (nine), the title and reference index of World Research State (12,195 papers), three web searches, and the works that cite the four papers above in OpenAlex and Semantic Scholar (two of the Semantic Scholar lists did not load). No earlier lower bound of order n, and no earlier proof that σ² > 0 in general. Nearest recent papers: arXiv:2606.07842 and arXiv:2606.15630 (June 2026) on the plane wave treat volumes and critical points, not components. "New here, as far as we know" is justified.

## 5. Issues (all MINOR), with replacements in `fixes.diff`

1. Section 1.2, sums of harmonics: the reason given for (ii) with γ = 1 does not work near the antipodal point. There P′_n and P′_(n+1) are of the order n² and cancel. The claim is true: the sum equals (n+1)(P_n−P_(n+1))/(1−x), which is at most 2(n+1) for x ≤ 0.
2. Section 1.3: the condition in Beliaev–McAuley–Muirhead 2022 is a positive lower or a negative upper Dini derivative, and the domains are rectangles.
3. Section 1.3: Theorem 1.3 of the 2024 paper also assumes a smooth kernel; the decay is O(|x|^(−β)), β > 9d.
4. Section 1.3, method of Nazarov and Sodin: their signs are taken at all critical points with a small value, not only at saddles.
5. Section 1.3: say what was known for the random plane wave at the level 0 (nothing in print; a small power is expected, Section 1.2.1 of the 2025 paper). Otherwise Theorem 2 has no comparison.
6. Section 7, proof of (7.1): the first step is the integral-geometric sandwich of Nazarov and Sodin (Lemma 1 in Sodin's notes); add the credit.
7. Lemma 7.5: Lemma 7.1 needs that 0 is a regular value of F′ and F_(a′); one sentence.
8. Proof of Proposition 3.2, (3.5): the numbers Δ_e are chosen, not measurable a priori; one sentence says that only measurable lower bounds are used.

## 6. House style

Author line, `pdfauthor` and the reference to the companion paper: "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No other tool, company or assistant names, no e-mail addresses. No internal jargon. My compilation gives the same text as the PDF in the folder.
