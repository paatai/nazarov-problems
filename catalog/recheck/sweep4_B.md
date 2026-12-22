Curated by Paata Ivanisvili

# Sweep 4, letter B: partial problems, newest postings (22 December 2026)

Final version. Work from 10:56 PT to 11:50 PT, 22 December 2026 (all times Pacific).

Problems: N010, N013, N017, N027, N028, N033, N034, N041, N045, N047, N050, N051, N052, N053, N054, N055, N058, N060, N141, N142, N149. Priority search for results of today: N056, N054, N149.

## 0. Result

- **No serious hit.** No complete proof of an open part was found, and no earlier or simultaneous proof of the results of today on N056, N054 and N149.
- Two credit lines are recommended (N013, N017), two are optional (N028; N033 or N034, see Section 3). No status changes.
- All other relevant new texts were already on the sheets or in our notes.

## 1. Hits that change something (credit lines only)

### 1.1 N013, recommended

C. Liaw, E. Saksman, S. Treil, *Analysis of the singular spectrum for general perturbations*, arXiv:2608.22563v1 [math.SP], 23 August 2026, 57 pages. Complete proofs, not refereed; no dispute found.

What is proved (statements read in the full text; proofs not checked):

- **Theorem 8.2.** Let A be self-adjoint and A_Γ = A + BΓB\*, and let M = B\*EB, M_Γ = B\*E_ΓB be the compressed spectral measures. If M and M_Γ are weak indefinite integrals (true if B is Hilbert–Schmidt, that is, for trace class perturbations, Remark 8.3), then their singular parts satisfy M_s ⊥ ΓM_{Γ,s}Γ (vector mutual singularity). The main step is Lemma 8.4: two operator measures with the operator A₂ condition and a common singular control measure σ have orthogonal ranges σ-almost everywhere.
- **Theorem 1.2.** If K ≥ 0 is of trace class and Ran K is cyclic for A, then for every singular measure σ the spectral measure of A + tK is singular with respect to σ for all real t outside a countable set.
- **Theorem 1.7.** The disintegration theorem of Aleksandrov, ∫ B\*E_tB dt = Γ⁻¹ ⊗ (Lebesgue measure), for bounded Γ ≥ 0 with bounded inverse and Ker B = 0, without a condition on the rank.

Why it matters: the item "Perturbations of finite rank" in the section on previous results of the sheet stops at finite rank (Liaw and Treil 2020; Liaw, Martin and Treil 2021). The new paper extends the statement to trace class. For commutators of trace class on one space L²(μ) with singular μ the sheet already has the theorem of Kapustin (2010, Theorem 6.1), so nothing in our results changes. Our own notes cite Theorem 8.2 and Lemma 8.4 (`targets/singular-almost-intertwiners/blind_reconstruction_A.md`), but the sheet does not.

Proposed sentence for the sheet: "For trace class perturbations of self-adjoint operators the vector mutual singularity was proved by Liaw, Saksman and Treil (arXiv:2608.22563, Theorem 8.2)."

It does not touch the open part (testing conditions for commutators of rank at least 2).

### 1.2 N017, recommended

W. Cao, S. Li, M. Zhou, *The two-weight inequality for the Bergman projection*, arXiv:2612.29007v1 [math.CA], 17 December 2026, 60 pages. The text contains proofs of all statements; not refereed; no dispute found. The proofs were not checked here; a small numerical search (up to 14 + 14 point masses) gave no contradiction to Theorem 1.1. Not in our repository before.

What is stated, for P_σf(z) = ∫ f(w)(1 − z w̄)⁻² dσ(w) and all finite positive Borel measures σ, ω on the unit disc (common atoms allowed, no doubling, no side condition):

- **Theorem 1.1.** P_σ : L²(σ) → L²(ω) is bounded if and only if ‖P_σ1_S‖²_{L²(ω)} ≤ C²σ(S) and ‖P_ω1_S‖²_{L²(σ)} ≤ C²ω(S) for all narrow Carleson boxes S (global tests). The norm is comparable with the best C.
- **Theorem 1.3.** The same with local tests on ordinary Carleson boxes together with the condition that the product of the two Berezin transforms is bounded. **Theorem 1.4:** the same with two one-tailed conditions in place of the product.

Why it matters: |1 − z w̄|² = |z − w|² + (1 − |z|²)(1 − |w|²) ≥ |z − w|², so on the disc the kernel satisfies the Calderón–Zygmund estimates of dimension 2, and it has no lower bound c|z − w|⁻². So this is one operator in the plane with a *degenerate* kernel for which the L² problem is solved for all finite measures on the disc. The sheet says that for general measures the literature has no characterization for operators on ℝⁿ, n ≥ 2, other than the vector of the Riesz transforms; it needs one more exception. The open points of the sheet stay (p ≠ 2; tests on indicators for non-degenerate kernels in dimension n ≥ 2; degenerate kernels in general).

Proposed sentence for the sheet: "For the Bergman projection of the disc, whose kernel is degenerate, Cao, Li and Zhou (arXiv:2612.29007, Theorems 1.1 and 1.3, preprint of December 2026) characterize the L² inequality for all pairs of finite measures by tests on indicators of Carleson boxes."

### 1.3 N028, optional

D. Chung, *Scale profile, nesting, and the A₂ growth of dyadic paraproducts*, arXiv:2611.20497v1 [math.CA], 16 November 2026, 27 pages. Complete proofs, not refereed; no dispute found.

For one dyadic paraproduct π_b let Φ_b(Q) be the supremum of its norm on L²(w) over all w with dyadic A₂ constant at most Q. For the worst b it is of order Q. **Theorem 1.1:** if the part of b outside the scales |k| ≤ K has BMO norm at most C(1+K)^(−κ), then Φ_b(Q) is at most of order Q^(1−κ) for κ < 1/2, Q^(1/2) log Q for κ = 1/2, Q^(1/2) for κ > 1/2; the first exponent is sharp. **Theorem 1.2:** for a nested chain of intervals the growth is of the smallest possible order Q^(1/2) if and only if the dyadic square function of b is bounded; in general this is necessary.

Why it matters: a further example of information that is lost when one operator is replaced by sparse operators, but in another sense than on the sheet (supremum over all weights with a given constant, not one weight). The paper does not compare with sparse operators. It is cited in our target notes, not on the sheet. Action: optional line in the section on previous results; no effect on the open points.

## 2. Priority search: N056, N054, N149

| Problem | Result of today | Outcome |
|---|---|---|
| N056 | finitely many odd homogeneous kernels suffice for every non-integer s ∈ (1,d) | No earlier or simultaneous proof. |
| N054 | solutions without atoms are limits of algebraic ones; positive ones after small motions; complete description on a line; Lipschitz graphs | No earlier or simultaneous statement. |
| N149 | exact conditions for multiplicities at most 2, and at most 4 inside the interval | No earlier or simultaneous proof. |

**N056.** The source (arXiv:1604.02014) and three related papers (arXiv:1602.02821, 1612.04754 and the paper of Mateu, Prat and Verdera of 2005) were followed through their citing works since March 2026. Nearest texts, all with integer dimension or for other questions: M. Cao, *The David–Semmes problem in the Heisenberg group*, arXiv:2612.21895 (14 December); J. Li, C.-Y. Shen, A. Volberg, B. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079 (19 December; on the sheet N017); D. Dąbrowski, X. Tolsa, *The measures with L²-bounded Riesz transform and the Painlevé problem*, now published: Mem. Amer. Math. Soc. 321 (2026), no. 1634 (integer dimension n = d − 1).

**N054.** A. Koide, *Reflectionless measures and criticality with compact polar sets*, 5 December 2026, DOI 10.6084/m9.figshare.35233315, is on the sheet. The later records of this author until 22 December (figshare and Zenodo) were searched with words of the subject; none is on it. The five works since March 2026 that cite the paper of Martínez-Finkelshtein and Rakhmanov on critical measures are on other questions, by their titles. L. Li, arXiv:2609.27133, is cited in its current version 3. No text on the approximation of solutions by algebraic ones, or on Lipschitz graphs. J. Carrillo-Alanís, G. Curbera, O. Delgado, arXiv:2612.27490 (16 December) invert the finite Hilbert transform on L²(−1,1), where it has no kernel; not related.

**N149.** B. Missaoui, arXiv:2612.15714 (9 December), J. Yan, arXiv:2607.26419, and D. Piao, arXiv:2604.23032 and 2605.06722, are on the sheet. D. Piao, arXiv:2601.12332, which claimed the modified conjecture of Lukic for all multiplicities: version 2 (25 January 2026) carries the author's comment that the proofs of Theorem 3.9 and Lemma 4.1 are incorrect; no later version. The only works since March 2026 that cite Lukic's paper of 2013 are the paper of J. Yan and the first two papers of D. Piao. No newer text on sum rules for Jacobi matrices with zeros of higher order.

## 3. Near misses (no action)

- **N010, N028.** A. Limani, S. Pott, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981v2 (15 December, version 2 of 21 December): weighted bounds with operator-valued weights and constants that do not depend on the dimension, for the Bergman projection only (on the sheet N031). A. Limani, K.-M. Perfekt, E. Rydhe, arXiv:2612.24626 (known).
- **N017.** J. Li, C.-Y. Shen and coauthors, arXiv:2610.16123 (on the sheet) and arXiv:2610.15002v2 (compactness; one measure on a curve). E. Sawyer, arXiv:2302.13920v14 (6 December) is the newest version and is cited. Y. Wu, arXiv:2612.24322 (on the sheet N020). J. Rättyä, S. Wang, arXiv:2612.32653 (19 December; Bergman projections with radial weights, moment conditions). F. Jafari, arXiv:2612.25849 (16 December; a Carleson estimate on the bidisc; not related).
- **N027.** A. Osękowski, *On the weighted weak-type constant for the dyadic square function*, arXiv:2609.14430 (13 September; cites the source): examples which show that the bound ([w] log(1+[w]))^(1/2) from L²(w) to weak L²(w) has the right order. Another operator, and no exact function. In our notes. F. Bu, D. Yang, W. Yuan, arXiv:2611.22671 (known).
- **N028.** P. Honzík, A. Lerner, arXiv:2612.32143 (19 December; on the sheet). Wu, arXiv:2612.26274; arXiv:2609.20531; arXiv:2610.08211; arXiv:2609.33560v2 (cited in the paper on matrix weights). No new loss for one operator on one weight.
- **N033, N034.** New: C. Nichols, *Sharp strict tails of Rademacher sums by simultaneous induction*, hexagonmath.org 2612.05340v1 (21 December 2026, 12 pages). For constant weights a_i with Σa_i² = 1 it gives the exact supremum of P(Σa_iε_i > t): 1/8 for √2 ≤ t < √3, 1/16 for √3 ≤ t < 2, 9/256 for 2 ≤ t < 3/√2. The proof is computer-assisted; the text itself says that no human has checked it. On our sheets the weights may depend on the past signs, and then the supremum is larger; so the paper gives neither c nor 𝔹 on (1,√3). Optional: one clause in the item on constant weights (next to Bentkus and Dzindzalieta), with the remark on the state of the proof. Known before: arXiv:2611.39248, 2611.39778, 2611.39239 (square functions, no sharp constant). J. Li, L. Wu, arXiv:2612.05950v3 (Poisson g-function): not related. The source has no citing work in the citation index.
- **N041, N045, N050, N058.** arXiv:2610.42142, 2610.40135, 2611.22866 (known). À. Martín-Agüera, L. Prat, arXiv:2612.16295 (10 December; capacities of the fractional heat operator, other kernels). V. Eiderman, arXiv:2612.00562 (30 November; Hausdorff measures of Cantor sets). X. Tolsa's survey arXiv:2607.16457v2 (cited).
- **N051, N052.** arXiv:2609.32179 (known). Two Zenodo preprints on stationary varifolds, 10.5281/zenodo.24271932 and 24464924, do not contain Riesz transforms of measures. arXiv:2612.24157 (15 December; uniform rectifiability in metric spaces; known).
- **N053.** Wang, 10.5281/zenodo.25473752 (known). **N047, N055:** nothing.
- **N060.** S.-S. Byun, Y.-W. Lee, E. Yoo, *Confinement transitions in half-space constrained Riesz gases*, arXiv:2608.11813 (12 August): finite equilibrium measures with an external field, not reflectionless measures.
- **N141, N142.** D. Galicer, O. Ortega-Moreno, D. Pinasco, arXiv:2606.02567 (1 June; in our notes): weighted polarization inequality in Hilbert spaces. E. Bakaev, A. Yehudayoff, arXiv:2609.30409v3, and arXiv:2607.27483, 2611.00379, 2610.18770 (known). D. Krachun, A. Balitskiy, *Bang's conjecture is true*, hexagonmath.org 2612.01526v2, and Y. Wang, *Relative inradii of convex covers*, hexagonmath.org 2612.01977 (14 December): sums of widths (ℓ¹), while our core question is of ℓ² type; no consequence. A. Akopyan, A. Polyanskii, arXiv:2609.36163 (short proof of Ball's theorem; known). M. Werman, arXiv:2612.32629 (planks through given points). Possible tool, not an answer: E. Ercan, *Vector balancing in arbitrary norms*, hexagonmath.org 2612.03702v1 (18 December 2026, 84 pages, not refereed), Theorem A: for every norm the least discrepancy of partial colourings is, up to constants, the lower bound given by volumes of sections. It is a statement on small signed sums; FD-Q3 asks for large coordinates.

## 4. Table

Every problem was also searched with patterns in the complete lists of Section 5. The column "Queries" counts the special queries: arXiv + other indexes. "Cit." says whether the works citing the source (and, where useful, related papers) were read in a citation index, since May 2026 or earlier.

| Problem | Open part | Queries | Cit. | Result |
|---|---|---|---|---|
| N010 | a testable condition on μ, constants independent of the dimension | 6 + 11 | yes | no hit |
| N013 | testing conditions for commutators of rank ≥ 2 | 9 + 6 | yes | no hit; credit line 1.1 |
| N017 | p ≠ 2; tests on indicators for n ≥ 2; degenerate kernels | 12 + 4 | yes | one special operator solved: credit line 1.2 |
| N027 | the exact function B_Q and the exact constant C(Q) | 9 + 8 | yes | no hit |
| N028 | list at the end of Section 3 of the sheet | 10 + 7 | yes | no hit; optional line 1.3 |
| N033 | the exact constant c | 26 + 12 | yes | no hit; optional line, Section 3 |
| N034 | 𝔹 on (1,√3) | with N033 | yes | no hit |
| N041 | d ≥ 58, s > 14, d − s > 14 | 7 + 18 | yes | no hit |
| N045 | the same range | with N041 | yes | no hit |
| N047 | s = 1 and 4/3 + η_d ≤ s < d − 1 | 9 + 1 | yes | no hit |
| N050 | d ≥ 60, n ≥ 15, d − n ≥ 15 | with N041 | yes | no hit |
| N051 | 2 ≤ n ≤ d − 2 in general | 10 + 3 | yes | no hit |
| N052 | the same; non-integer s without lower bound | with N051 | yes | no hit |
| N053 | existence of a limit as in (A) | 5 + 1 | yes | no hit |
| N054 | which sets carry positive solutions; atoms | 21 + 29 | yes | no hit; priority: nothing earlier |
| N055 | exponent s/2 + ε for all radii for the other s | 10 + 5 | yes | no hit |
| N056 | solved today | 15 + 30 | yes | priority: nothing earlier |
| N058 | as N041 | with N041 | yes | no hit |
| N060 | full description; measures that are not products | 10 + 5 | yes | no hit |
| N141 | all square-summable sequences in general spaces | 10 + 13 | yes | no hit |
| N142 | general spaces, finite subsystems | with N141 | yes | no hit |
| N149 | zeros of multiplicity ≥ 6 inside, or ≥ 4 together with zeros at ±2 | 19 + 18 | yes | no hit; priority: nothing earlier |

## 5. Sources and limits

**Complete lists, searched with about 60 patterns for the open parts; the titles of the analysis categories were also read.**

- arXiv, submissions of 15 to 21 December 2026 (all that is public now; 21 December until 11:00 PT): 2,140 texts in 13 mathematical categories. All 257 titles in math.CA, CV, FA and SP were read.
- arXiv, 1 October to 14 December 2026: 3,761 texts in math.CA, CV, FA, SP, MG and OA. In a wide selection by words (552 titles) all titles were read.
- arXiv, new versions since 14 December of 496 older texts (math.CA, CV, FA, SP, MG, OA, math-ph). All titles in the analysis categories were read. No hit.
- Zenodo, through the DOI registry DataCite (the site itself refuses our network): all records since 1 October 2026 in six groups of key words. 4,866 records (every version has its own record): singular integrals and measures 624; weights 1,031; operators 529; Jacobi matrices and orthogonal polynomials 1,312; planks and coefficients 1,287; square functions 83. The lists are complete until 22 December, 11:41 PT.
- hexagonmath.org: 6,707 works, among them 643 new ones between 22 December, 01:12 PT and 11:42 PT.
- The local collections of the coordinator (19,802 records) and 12,195 titles of a series of one author.
- DOI prefix 10.83295: 735 records, one new since 21 December (astronomy).

**Special queries.** arXiv (about 150), DataCite for all repositories (about 55), HAL (38), Crossref preprints (15), figshare (15), OSF (12), GitHub (10), OpenAlex (texts and citing works of 25 papers), Semantic Scholar (4 papers), web search (4).

**Limits.**

- HAL gave no new text on these subjects since 1 October (one query was tested with older texts).
- OpenAlex and Semantic Scholar answered some requests with "too many requests". After a second round OpenAlex had answered for every source; this index is not complete.
- OSF and GitHub have only a search by titles.
- No text behind a paywall was read. For near misses only abstracts were read, unless the entry says more.
- The proofs of the papers in Section 1 were not checked.

## 6. Seen on the way, for other problems

Not on our sheets as far as we can see; abstracts only, nothing checked.

- **Harmonic measure.** M. Badger, R. Jain, *Universal dimension drop for harmonic measure*, arXiv:2612.15393 (9 December), and M. Colbrook, S. Sadeghi, *A dimension-independent gap for harmonic measure*, arXiv:2612.11001 (7 December): the dimension drop does not tend to zero with the dimension; the conjecture of Bishop and Jones that the sharp drop is 1/(n − 1) is false.
- **Sums of simple fractions with positive coefficients.** V. Shemyakov, arXiv:2611.10492 (7 November), and A. Eremenko, T. Zhang, arXiv:2611.17218 (12 November): counterexamples to the conjecture of Clunie, Eremenko and Rossi on zeros (equilibrium points of logarithmic potentials).
- **Truncated Toeplitz operators.** C. Bellavita, J. Virtanen, arXiv:2610.26232 (19 October), and two more texts, arXiv:2610.28417 and 2610.31382: bounded symbols exist for all bounded operators if and only if the inner function is one-component (conjecture of Baranov, Bessonov and Kapustin; the paper of 2011 is cited on the sheet N013 for another statement).
- **Absolutely continuous spectrum.** M. Colbrook, 10.5281/zenodo.24412739 (21 November): counterexample to the conjecture of Kiselev, Last and Simon for general backgrounds.
- **Weak type (1,1).** arXiv:2612.25115 (Hilbert transform along the parabola), 2612.26358 and 2612.27935 (singular integrals with kernels from the Hardy space of the sphere): negative answers.
- **Differentiation of integrals.** H. Martikainen, arXiv:2609.23895v3 (Zygmund's conjecture); arXiv:2612.32364 (Soria's conjecture).
- **John–Nirenberg inequality.** Y. Peng, H. Tang, Z. Zheng, hexagonmath.org 2612.05986 and 2612.06035 (22 December): a version for cubes with constants independent of the dimension; exact order for balls.
- **Commutators.** D. Takesako, arXiv:2612.21691 (14 December): counterexample to a conjecture of Hytönen, Li and Oikari on iterated commutators.
- **Claims to be read with care.** 10.5281/zenodo.25532738 (Matsaev's conjecture is false for all p ≠ 2); 10.5281/zenodo.24573900 (counterexample to the weighted Littlewood–Paley conjecture of Rubio de Francia); hexagonmath.org 2612.05977 (corona problem on the infinite polydisc).
