Curated by Paata Ivanisvili

# Sweep 3, letter G: the manuscripts of Z. He (September to December 2026) against the 237 problems

Final version, 22 December 2026, 02:42 PT. It replaces the first list of 02:27 PT.

**Result.**
- One text is earlier than a result of this project: **N218** (about one day). Our novelty claims for N218 must change (1.1).
- Three texts give the same answer as ours, later: N217, N185, N065. The sheets N217 and N185 have no credit line yet (1.2, 1.3).
- One text solves N063 and is cited there and on N073.
- A credit line or a corrected sentence is recommended for N230, N214, N216, N110 and N065 (1.4–1.8). Remarks are possible, not necessary, on N018, N020, N092, N093, N123, N196, N210 and N211 (Sections 2 and 3).
- No other open or partial question is answered by a text of this author (Section 4). Cross-check: his texts name 6,088 arXiv papers as sources of their questions. Three of these papers have Nazarov as an author; they belong to N185, N217/N218 and N065.
- Nearly all these texts can still be read: the author has open PDF files on his own site. Zenodo removed its records on 18 December 2026.

No text here is refereed. Where I say nothing else, I give the statement of the author and no verdict.

**How to open a text.** `https://worldresearchstate.com/research/papers/WRS-P<number>/v/1/`, with the six-digit numbers below. "Z" and eight digits means DOI 10.5281/zenodo.(digits). Times of registration are UTC; Pacific time is 8 hours earlier.

## 1. Records that change something

### 1.1. N218: earlier than our proof

- *Record.* *Pinned p-mean relaxation on finite graphs*, version 1.0, 9 pages, 011775, no DOI. Dated 21 December 2026. The PDF file was made on 21 December, 02:23 UTC (20 December, 18:23 PT). `sweep3_F.md` found it in the author's public code repository since 04:15 UTC (20 December, 20:15 PT).
- *Our dates.* Statements for the blind reconstruction 21 December, 21:15 PT; first commit 21:48 PT; recorded on the sheet 22 December, 00:08 PT.
- *Statement*. n is the number of inner vertices, the boundary is arbitrary, β = max(2p/(p−1), 3), and T_p(n,ε) is the supremum of the mean first time with error at most ε, over all graphs and all initial values in [0,1]. For n large and uniformly in 0 < ε ≤ 1/2, T_p(n,ε) is of order n^β ε^{−(2−p)/(p−1)} for 1 < p < 2 and n^β log(1/ε) for 2 ≤ p < ∞. The upper bounds hold for all n ≥ 1. These are parts (1)–(3) of our theorem without the average degree D.
- *Also there, and not on our sheet.*
  - Question 6.1 of Gan, Peres and Zuo (arXiv:2512.05424v2): the answer is no. For p₁ = 2 and every fixed p₂ > 2 the worst times are not comparable, on trees of maximal degree 3, with ε a negative power of the size.
  - Their Question 6.2: a bound of the form C|I||E| Diam(G) log(N/ε) fails for every p > 2.
  - For a given graph: two-sided bounds of any prescribed relative precision by finite variational problems.
- *Checks.* I checked Section 5 (the answer to Question 6.1) and Section 4.3 (the diameter) line by line and found no error. `sweep3_F.md` reports the same for Sections 2, 3, 4.3 and 5.
- *Only ours.* The dependence on D; p = 2 in terms of the hitting time; every order of the updates; no boundary.
- *Change.*
  - Sheet N218: a credit, "obtained independently, about one day before our record"; the sentence "New, as far as we can tell: (1) for p > 2 …"; "What remains open: Bounds in terms of the given graph for p ≠ 2".
  - `paper/p-harmonic-relaxation-times/main.tex` (in audit): the abstract ("We prove this"), the list "So the following is new", and open question (1), which asks for the diameter bound. `AUDIT_paper_1.md` says that no other work was found.
  - `paper/lp-boundary/main.tex` and `paper/lp-consensus/main.tex`: the sentences that call Questions 6.1 and 6.2 of Gan, Peres and Zuo open.

### 1.2. N217: later than our proof, weaker

- *Record.* *A star obstruction to comparing consensus times from the same initial profile*, 2 pages, 011937, 21 December 2026, no DOI.
- *Statement*. On the star with d leaves and n = d+1 vertices, one leaf at 1 and all other values 0: for every fixed p > 2 there is ε = ε(d) with E τ_p(ε) ≥ c n log d and E τ₂(ε) = O(n), with constants that depend on p; or ε = 1/6 and p = 1 + log(d−1)/log 2. So the answer to Question 6.1 of Amir, Nazarov and Peres is no.
- *Relation.* The same example as our Theorem A (recorded 6 December). Our Theorem B, with a fixed triple (p₁, p₂, ε), is stronger.
- *Change.* Credit line. In addition: the sheet calls the version with boundary values (Question 6.1 of Gan, Peres and Zuo) a conjecture; it has a claimed negative answer, see 1.1.
- *Related, no change.* 011935 (21 December): Gan's proposed lower bound without the maximal degree (arXiv:2609.03856, (105)) fails for p = ∞.

### 1.3. N185: later than our proof, the same theorem

- *Record.* *Integer-Zygmund Bernoulli factories with the full endpoint rate*, 005917, Z25034628, registered 10 December 2026, 05:47.
- *Statement* (Theorem 1). For every integer a ≥ 1 and every f ∈ C^{a∗}[0,1] with 0 < f < 1 there is an adaptive factory from pairs (p-coin, fair coin) with P_x(N > n) ≤ C_f max{√(x(1−x)/n), 1/n}^a for all x ∈ [0,1] and n ≥ 1. This is Conjecture 34 of Holtz, Nazarov and Peres.
- *Relation.* Our theorem. Ours was recorded on 6 December, 16:18 PT, three days earlier.
- *Change.* The sheet has no credit line. Proposal: "The same theorem was obtained independently and later by Z. He (unrefereed manuscript, 10 December 2026)." The remark in `sweep3_C.md` that only the abstract is available is out of date.

### 1.4. N230: five congruent convex pieces are impossible

- *Record.* *No equilateral triangle splits into five congruent convex pieces*, 006018, Z25035492, registered 10 December 2026, 06:25.
- *Statement* (Theorem 1). No five pairwise congruent convex sets with disjoint interiors have an equilateral triangle as their union. Reflections and pieces that do not meet edge to edge are allowed. Triangular pieces are excluded by a preprint of Beeson and Roşu, quadrilaterals by an exact computation (1,872 cases).
- *Relation.* The sheet has five congruent pieces that are not connected (Patrakeev), so 5 stays in S.
- *Change.* The sheet says twice that no impossibility result is known for general pieces; this is no longer true for convex pieces and n = 5. `sweep3_F.md` repeated the computation independently and has a proposal for the text.

### 1.5. N214: two lines

- *Record 1.* *A common-noise Martin representation for stationary solutions of the linear multiplicative stochastic heat equation*, 011387, 20 December 2026, no DOI. *Statement* (Theorem 1). A conditional positive answer to Conjecture 1.16 of Chen (arXiv:2602.16126v5): if the stationary solutions with the means K_ξ exist for almost every boundary point ξ, then the stationary solution with the bounded positive harmonic mean h = ∫K_ξ ν(dξ) equals ∫Z^ξ ν(dξ), for the same noise.
  *Change.* The sheet says "Chen conjectures such a representation for the invariant measures of the linear equation in weak disorder"; add this reference there. It says nothing on uniqueness for the Hamilton–Jacobi equation.
- *Record 2.* *Critical power tails of the continuum directed polymer in weak disorder*, 005435, Z25031968, registered 10 December 2026, 04:15. *Statement* (Theorem 1). Let d ≥ 3, let the noise be white in time and mollified in space by a fixed smooth radial density with compact support, 0 < β < β_c, and p∗ = sup{p > 1 : sup_t E Z_t^p < ∞}. Then 1 < p∗ < ∞ and c u^{−p∗} ≤ P(Z_∞ > u) ≤ P(sup_t Z_t > u) ≤ C u^{−p∗} for u ≥ 2. (Conjecture 3.1.7 in the dissertation of Te-Chun Wang, 2025.)
  *Change.* This is the setting of our step on the moments of order p > 1 + 2/d for β < β_c. One line there: the exact order of the upper tail is claimed for this model. The text does not contain the bound p∗ ≥ 1 + 2/d.

### 1.6. N216: the left tail in the continuum

Record 2 of 1.5. For Φ = −ln Z it gives P(Φ < −u) of order e^{−p∗u}. The sheet has this for the lattice (Junk and Lacoin 2025). *Change.* One line: the continuum case. It says nothing on the right tail P(Φ > u), which is our result.

### 1.7. N110 (and N114): perimeters of maximal sections

- *Record.* *What maximal section perimeters fail to determine*, 004127, Z24913750, registered 7 December 2026, 03:30.
- *Statement* (Theorems 1 and 2). In ℝ³, arbitrarily near the unit ball, there are smooth strictly convex bodies that are not balls and for which the largest perimeter among parallel plane sections is 2π in every direction. They can have smaller volume and smaller surface area than the ball. This answers MathOverflow 450310 and the perimeter version of Question 2 of 472470.
- *Relation.* Perimeters instead of areas (N110), and maximal instead of central sections (N114). It answers neither.
- *Change.* `catalog/openness/D_convex.md` and `OPEN_STATUS.md` say "MathOverflow 450310 (2023, about the perimeter analogue, unanswered)"; add the claimed answer. A line on the sheets is optional.

### 1.8. Cited already: N065, N063, N073

- **N065.** *Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds*, 004710, Z25026503, registered 10 December 2026, 00:56. Theorem 1: the mean number of descending saddle branches at the zero of the basin of a fixed point is 8/3, and E N_z = 8/3 − 2πλ < 8/3, where λ is the intensity of the saddles that are discarded when one saddle is kept for each pair of neighbours. No numerical value. *Change.* The sheet says "We have seen only the abstract of this manuscript"; the full text is readable.
- **N063, N073.** *Signed flux and invariant matchings at the scale of holes*, 009940, Z25225186, registered 15 December 2026, 06:16. On both sheets, proof checked (`sweep3_A.md`). *Change.* None; an address of the text can be added.

## 2. The fourteen records named in the task

| Record | Number, DOI, registered | Statement in short | Effect |
|---|---|---|---|
| Both separated-bump implications for the fractional commutator fail | 003021, Z24804336, 4 Dec | Cruz-Uribe's two conjectures for [b, I_α] fail for n = 1, α = 1/2, p = q = 2 and 0 < δ < 1, one fixed pair of weights and one fixed b ∈ BMO | N020: none; the theorem is about Calderón–Zygmund operators. Optional remark |
| Failure of separated critical log–loglog bumps for fractional potentials | 003052, Z24804996, 4 Dec | For all n, 0 < α < n, 1 < p < ∞ one weight w satisfies both separated bump conditions with t^r log^r(loglog)^r, and I_α(·w) is not bounded from L^p(w) to L^{p,∞}(w) | N018, N020: as above |
| Sparse information, coding volume and finite approximations of the invariant tree matching | 002042, Z24794570, 3 Dec | Invariant perfect matching of the 3-regular tree: trivial sparse tail. On the d-regular tree, d ≥ 3, every equivariant finitary coding of a perfect matching has P(R ≥ r) ≥ c(d−1)^{−r}, hence infinite mean volume | N196: none. It starts from the theorem of Lyons and Nazarov. Optional remark |
| A positive perimeter coefficient for nonradial signed zero charge | 005979, Z25035326, 10 Dec | Variance of the signed zero charge in a disc of radius R is cR + o(R), c > 0, also for nonradial kernels | N074–N078: none |
| Sharp hole, overcrowding and anchored-power laws for Berezin processes | 006866, Z25058787, 10 Dec | Hyperbolic determinantal processes: hole probability exp(−LV(1+o(1))) with L larger than the intensity, V the volume; overcrowding exponent t^{1+1/d} | N074–N078: none; another process |
| A sharp continuous counterexample to the multidimensional spectral-gap exponent | 006238, Z25036978, 10 Dec | A spectral gap at 0 does not force −log P(f ≥ 0 on B(T)) ≍ T^{2d}, d ≥ 2: examples with T^{d+1} | N095: none. It is a question of arXiv:2605.20587, which the sheet cites. Also 006098, 005821, 004519 |
| Exponential cancellation with reciprocal coefficients in Turán-type sums | 005231, Z25030305, 10 Dec | λ₁ = 1, 0 < Re λ_j ≤ 1: the infimum of max over [θu, u] of \|Σ e^{(λ_j−1)t}/λ_j\| is at most C_θ exp(−θ min(n,u)/32) | N125, N129, N234: none; other sums (MathOverflow 516735) |
| An integrable weak gradient for the uncentered cube maximal function | 004412, Z24958990, 8 Dec | Mf ∈ W^{1,1}_loc and ‖∇Mf‖₁ ≤ C_d‖∇f‖₁ for f ∈ W^{1,1}(ℝ^d), d ≥ 2 | N024, N029: none |
| Critical power tails of the continuum directed polymer in weak disorder | 005435, Z25031968, 10 Dec | See 1.5 | **N214, N216: credit line** |
| Generic recurrent dispersion for limit-periodic Jacobi operators | 005351, Z25031623, 10 Dec | Generic limit-periodic Jacobi operators: singular continuous spectrum, dispersion at some times, return at others | N149: none |
| Exact weak endpoints for moderated planar rectangular maximal operators | 005498, Z25032244, 10 Dec | Rectangles with weight 1/φ(eccentricity): weak type (1,1) if and only if ∫₁^∞ dt/(tφ(t)) < ∞ | N024: none; no lower bounds |
| What maximal section perimeters fail to determine | 004127, Z24913750, 7 Dec | See 1.7 | **N110, N114: outdated sentence, optional line** |
| The global Muckenhoupt–Wheeden point-source test fails to characterize either weak endpoint | 003467, Z24809282, 4 Dec | One weight W satisfies their global condition (5.1), but f ↦ W·Mf and f ↦ W·H∗f do not map L¹(W dx) to weak L¹(dx) | N025, N044: none; not the A₁ question |
| A capped Cantor distance weight separates the historical Hilbert criterion from A_p | 003015, Z24804316, 4 Dec | Their condition (5.3) is strictly weaker than A_p for every 1 < p < ∞ | N004, N006, N044: none; one weight, a question of 1977 |

For these fourteen I read the abstract and the introduction of the full text.

## 3. Near misses

"Optional" means that a remark on the sheet is possible. In all other rows nothing should change.

| Problems | Record | Statement and difference |
|---|---|---|
| N006–N010 | 002644, Z24801815 | Green-potential embedding on the disc: the best constants are e (holomorphic) and 4 (harmonic). Scalar, without weights |
| N015, N016 | 003709, Z24871037; 003550, Z24859091 | Best weak-type constants for one-dimensional Hardy-type operators connected with the Beurling–Ahlfors transform on radial functions. Not the norm of the transform |
| N018, N020 (optional) | 003019, Z24804329; 003017, Z24804323 | Weak (1,1) bound for I_α with the bump s log^γ exactly for γ > 1; weights for commutators do not restrict b. Fractional operators only |
| N023, N029 | 001665, Z24766717 | Radial inputs, d → ∞: four maximal operator norms do not tend to 1. Upper norms, not ‖Mf‖ ≥ (1+c)‖f‖ |
| N025 | 003016, Z24804319 | Best characteristic powers for the fractional maximal operator |
| N063, N073 | 005438, Z25031982; 002873, Z24803384; 005410, Z25031863 | Quadratic transport cost of the Ginibre spectrum; structure factor of a lattice–Poisson matching; waiting laws of perturbed lattices |
| N066–N069 | 006663, Z25040753; 006113, Z25035864 | Peaks of spectrograms for higher Hermite windows and with a decaying signal. No basins |
| N074–N078 | 011535, no DOI | Correlations of simultaneous Gaussian zeros in dimensions 2 and 3 |
| N088, N093 | 006771, Z25042776 | Mean Hessian determinants for sums of plane waves in high dimension |
| N092 (optional) | 001418, Z24701873; 001423, Z24701891; 004878, Z25027385 | Nodal counts on ellipsoids near the sphere, for a fixed degree and a deformation that is small depending on the degree; long spheroids. Not a fixed metric at high energy |
| N093 (optional) | 004696, Z25026462 | f = g₁(x₁)+…+g_d(x_d), d ≥ 3: almost surely {f ≤ ℓ} has exactly one unbounded component for every ℓ. It completes Muirhead's Theorem 1.5, which the sheet cites; nothing for d = 2 |
| N104, N105 | 010884, no DOI | The deviation inequality of Paouris for convex bodies implies the one for log-concave measures. No dilation inequality |
| N107–N115 | 011165, no DOI; 002552, Z24801228; 003544, Z24858801; 004630, Z25026142 | Three prescribed projections and a volume; large projections in isotropic position; sections of spherical bodies through the centroid; osculating ellipsoids |
| N116, N123, N124 | 010931, no DOI; 010698, no DOI; 010705, no DOI | Ellipses and compositions of chord involutions; Ulam floating bodies of Minkowski sums; constants for floating and illumination bodies |
| N123 (optional) | 010912, no DOI, 20 Dec | One buoyancy curve at a density ≠ 1/2 determines a convex polygon up to translation (Dann, Herscovici and Myroshnychenko asked this). Close to our theorem on the body of buoyancy in the plane; another question |
| N119–N121 | 005874, Z25034490; 003498, Z24858623; 003500, Z24858630; 005084, Z25029550 | A tensor field on near-balls with equal centroids of body and boundary; overlaps after alignment of centroids |
| N122 | 000554, Z24669895; 009203, Z25148155; 004547, Z25025380 | Finite approximation of bodies of constant width; covering radii; numerical ranges. No volume bound |
| N138, N187, N234 | 011765, no DOI, 21 Dec | Best order in n of ‖f‖_p/‖f‖_q for sums of n exponentials on an interval, q > 2: n^{2/q} for 2 < q < 4, √n for q > 4 (p = ∞). Upper norms |
| N149 | 006812, Z25058438; 008122, Z25128871; 008229, Z25130112 | A resolvent constant; operator-valued Jacobi matrices with a periodic background |
| N156 | 003574, Z24859213; 003617, Z24859355 | Point evaluation in Paley–Wiener spaces: another extremal problem for entire functions |
| N162 | 003650, Z24859702 | Greedy energy points on the circle: bounded potentials for some convex kernels. No Lebesgue constants |
| N164, N165 | 005473, Z25032142; 005479, Z25032167 | Smooth solutions of critical electroconvection for large data; continuity for bounded drifts. Not SQG |
| N174 | 002913, Z24803510; 002242, Z24797586 | Heat kernels under a compact perturbation; lifetimes of conditioned Brownian motion |
| N186 | 007041, Z25066607; 005201, Z25030189; 006599, Z25040413; 004836, Z25027233 | Number of tosses fixed in advance, f ∈ C^ρ: moments of order < ρ/2, and an exponential tail exactly for analytic f; the entropy rate is not attained; one explicit factory; functions simulated by pushdown automata. No criterion for finite moments |
| N187 | 010667, no DOI | Orthonormal bases with entries of equal modulus for subspaces of tensor products. Only the word "flat" agrees |
| N189–N191 | 004535, Z25025288; 001493, Z24702146; 001492, Z24702144; 008612, Z25144472 | Fourier decay for nonlinear Cantor measures; a Cantor set C where C−C has interior points but 0 is not one; sums of achievement sets; Bernoulli convolutions |
| N193, N194 | 001589, Z24766262; 010085, Z25257343 | A graphing without measurable 3-colouring; percolation clusters (Question 4.3 of Lyons and Schramm) |
| N203 | 009270, Z25180794 | Embedding counts in the deletion channel. No reconstruction |
| N205–N207 | 006742, Z25042631 | Poincaré inequality on star graphs |
| N210, N211 (optional) | 005599, Z25033069 | Seppäläinen–Johansson model (horizontal costs 0 or 1 with probability 1/2, vertical steps free): the number of minimal directed paths is exp(χ(t−s)n + o(n)), (log 2)/16 ≤ χ ≤ (log 2)/2. One directed model |
| N214, N216 | 002916, Z24803522 | The critical noise strength for the moment of order N is strictly decreasing in N |
| N217, N218 | 006424, Z25038539; 011782, no DOI; 011776, no DOI; 003040, Z24804960; 011795, no DOI | Averaging (p = 2) with random initial values, both kinds of updates, infinite graphs; decay of the squared mass (Elboim, Peres and Peretz). No p ≠ 2 |
| N230 | 007621, Z25121319 | Counts of tilings by straight m-iamonds. Cited |

## 4. The open and partial problems

"Open or partial" follows `problems.yaml` at 02:28 PT; some of these problems have been settled since then.

| Problems | Result |
|---|---|
| N218 (full) and its remaining part, bounds for a given graph | 1.1 |
| N110, N114, N214, N216, N230 | Section 1 |
| N010, N029, N066, N067, N069, N076, N078, N088, N092, N093, N095, N104, N105, N108, N109, N112, N113, N115, N121, N122, N125, N129, N138, N149, N156, N162, N164, N165, N186, N189, N190, N191, N193, N203, N207, N210, N234 | Only near misses (Sections 2 and 3) |
| N013, N017, N027, N028, N033, N034 (weights, Bellman functions) | Nothing |
| N037, N038, N041, N045, N047, N049–N056, N058, N060 (Riesz transforms, rectifiability, reflectionless measures, Favard length) | Nothing |
| N082, N084, N087, N089, N091, N094, N096, N100, N225 (eigenfunctions, nodal sets, harmonic functions) | Nothing |
| N101, N118 (convex bodies) | Nothing |
| N127, N130–N134, N161, N233 (uncertainty principles, thin spectra) | Nothing |
| N141, N142, N223 (large spaces, Lebesgue constants) | Nothing |
| N159, N160, N219 (Fourier multipliers, wave equation) | Nothing |
| N183, N235 (equations) | Nothing |
| N213, N215 (cube, polymers) | Nothing on the questions themselves |
| Problems with a full solution on the sheet | Hits only for N063, N065, N073, N185, N217 and N218 |

## 5. Material, method, limits

- **DataCite list** (`/tmp/hez/all.jsonl`): 10,342 records, 10,306 on Zenodo, 10,303 different texts, registered 22 September to 18 December 2026.
- **The author's site**: public index of 12,195 texts and 17,678 questions with their source papers. 1,946 titles are not in the DataCite list; 1,901 of them are dated 19–22 December. The hits 1.1, 1.2 and the first one in 1.5 are among them.
- **Search**, both lists, all 237 problems:
  1. four ranked searches: short queries in plain English, statements of the sheets, texts of our results, abstracts of our papers;
  2. 66 groups of words;
  3. the 2,756 arXiv and MathOverflow numbers in this repository, and the DOIs on the sheets, against the source papers;
  4. names of authors of our sources and their fields: about 90 against the question texts, 172 against the author lists of the papers that he uses as sources (6,087 of 6,088 arXiv papers and 453 of 466 papers with another DOI were retrieved);
  5. reading: all 1,946 new titles and the questions of 638 of these texts; 4,191 titles of the DataCite list in the relevant areas and the questions of 432 of these texts.
- **What I read.** In full: 011775 and 011937. Introduction and main theorem, in the full text: the other texts of Section 1, the fourteen of Section 2, and 17 of Section 3. For the rest: abstract, or question and short answer in the public index.
- **Zenodo** answered 403 to this machine and was not used.
- **Limits.** A result that is only a remark inside a text about another subject can be missed. The index changes daily; I used the state of 22 December, 02:15 PT. About 50 Zenodo records are not on the author's site.
- Nobody was contacted and nothing was posted. Working files: `/tmp/hezG/`.
