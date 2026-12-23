Curated by Paata Ivanisvili

# Sweep 3, letter E: repositories that the earlier searches did not cover (22 December 2026)

Problems (all partial): N060 N066 N067 N069 N076 N078 N082 N084 N087 N089 N092 N094 N095 N096 N099 N100 N104 N105 N108 N109 N110 N112 N113 N114 N115 N116 N118 N121 N125 N127 N129 N130 N131. Question for each: does somebody have a complete solution, or a stronger partial result? Times without "UTC" are Pacific Time.

FINAL VERSION, 22 December 2026, 02:38.

**Result.**
- No complete solution was found for any of the 33 problems, and no text that settles a printed question on one of our sheets.
- **N112**: four partial results by another author (16–18 December 2026) are not contained in ours and are not on the sheet. I read the proofs and found no gap (Section 1.1). They need one paragraph on the sheet.
- The other 32 problems: no hit. The near misses are in Section 2; three of them could give a background line (N104/N105, N108, N114/N115).

## 1. Hits that change something

### 1.1 N112: the fifth Busemann–Petty problem

**Reference.** Public repository `Destopirow/open-math-notes`, folders `busemann-petty-fifth-…` and `bp5-complex-polarity-rigidity`, first files of 16–18 December 2026. Found by letter B (`sweep3_B.md`, Section 4). Not refereed; automated assistance disclosed; complete human-readable proofs of one to three pages each.

**What is proved.** Let n ≥ 3 and let K be an origin-symmetric convex body in ℝⁿ for which h_K(u)·vol(K ∩ u^⊥) is constant ("solution").

- (a) *Regularity* (16 December, 20:01 UTC for n ≥ 4, 21:27 UTC for n = 3). If the boundary of a solution is C^{1,1}, it is C^∞ and all principal curvatures are positive.
- (b) *A local condition is enough* (16 December, 21:20 UTC). Call a boundary point good if the boundary is C² near it with positive curvatures. If every hyperplane through 0 contains a good point, then (a) applies. So for a solution that is not smooth there is a hyperplane through 0 without good points. A further note (21:28 UTC): if all boundary points outside one hyperplane through 0 are good, the solution is smooth.
- (c) *Sums of two bodies* (17 December, 12:41 UTC; without smoothness 13:04 UTC). Let A, B be arbitrary origin-symmetric convex bodies in two orthogonal subspaces that span ℝⁿ, and let K be their ℓ_p-sum, {g_A(x)^p + g_B(y)^p ≤ 1}, 1 ≤ p ≤ ∞ (g = gauge). If K is a solution, then p = 2 and A, B are ellipsoids.
- (d) *Finite expansions* (18 December, 18:37 UTC). If the section function u ↦ vol(K ∩ u^⊥) of a solution is a finite sum of spherical harmonics, then K is a ball.

**Relation to our result.** Ours (every solution that is invariant under O(p)×O(q) is an ellipsoid; no smoothness) contains none of (a)–(d), and is not contained in them. The first note of the series (strictly convex C² bodies of revolution in ℝ⁴; 16 December, 14:52 UTC) is a special case of ours, which is six days older. A companion of (d) on bodies of revolution in ℝ³ with a rational squared radial function is also a special case of ours.

**Check.** I read the proofs of (a)–(d) and of the additions completely, and found no gap.
- (a): with ρ also h = c/R(ρ^{n−1}) is C^{1,1} (R = spherical Radon transform). So the Gauss map and its inverse are Lipschitz. R gains (n−2)/2 derivatives in L², and the passage from h back to ρ through the inverse Gauss map loses none; for n = 3 the first two steps use the Legendre transform of the squared gauge. The quoted theorems on Sobolev spaces (composition, inverse of a diffeomorphism) were not checked.
- (b): a quantitative form of the proof of Busemann's theorem. One good point on each central section gives a loss of order t² in the Brunn–Minkowski inequality for the lifted sections, so h_K − ε|·| is convex. Then a ball of fixed radius rolls inside K, and the boundary is C^{1,1}.
- (c): the condition says that the density at 0 of ⟨X,u⟩ + t⟨Y,v⟩, X and Y independent with densities proportional to exp(−g_A^p), exp(−g_B^p), is a constant divided by (h_A(u)^q + |t|^q h_B(v)^q)^{1/q}, where 1/p + 1/q = 1. Averaging over u and comparing the first terms at t = 0 gives q = 2 and h_B(v)² = const·E⟨Y,v⟩². The cases p = 1 and p = ∞ are excluded separately.
- (d): 1/h_K and ρ_K^{n−1} are then restrictions of polynomials to the sphere. On the complexification of a suitable great circle, the identity |X(u)| = ρ_K(X(u)/|X(u)|) for the support point X(u) gives logarithmic derivatives of opposite sign at infinity, unless both functions are constant.

**Recommended action.** One paragraph under "Previous results" on sheet N112. No change of the status: the problem itself is open. Nothing similar was found for the eighth problem (N113).

*Proposed text:* "Public notes of 16–18 December 2026 (repository `Destopirow/open-math-notes`; unrefereed; automated assistance disclosed; proofs read by us) contain for n ≥ 3: a solution of (1) with C^{1,1} boundary is smooth with positive curvatures; the same holds if every hyperplane through the origin contains a boundary point near which the boundary is C² with positive curvatures; if K is an ℓ_p-sum, 1 ≤ p ≤ ∞, of origin-symmetric convex bodies in two complementary orthogonal subspaces, then p = 2 and both are ellipsoids; if the section function is a finite sum of spherical harmonics, then K is a ball. Their case of strictly convex C² bodies of revolution in ℝ⁴ is contained in (viii) below."

## 2. Near misses

"Known" = already cited in our files. "New" = not cited. No action unless stated. Zenodo numbers stand for 10.5281/zenodo.<number>. "Removed" = the repository has removed the record. Unless stated otherwise, only the abstract was read.

- **N060.** Koide, *Reflectionless measures and criticality with compact polar sets*, 10.6084/m9.figshare.35233315 (5 December 2026; known from N054): logarithmic energy on the line, not the kernels with s in (d−1, d). arXiv:2609.32179 (known): integer dimension.
- **N066, N067.** Z. He, 25026503 (10 December 2026, removed; known from N065): the mean number of different neighbours is below 8/3; the abstract says that no tail and no maximum-degree law is asserted.
- **N069.** New: equilibria of point charges in ℝ³ (hexagonmath.org 2611.01370, 2612.01132, 2612.02158, 2612.05834; Moran–Cordella, arXiv:2612.22234); Ovtsynov–Prishlyak, arXiv:2601.06926 (abstract classification of gradient flows with few singular points). Not the potential of the problem.
- **N076, N078.** New: airr.science ARR-2026-7W371WNB7X9S1RD4 (19 December 2026): overcrowding for hyperbolic Gaussian analytic functions; Z. He, 25035326 (10 December 2026, removed): variance of the signed charge of zeros; Z. He, 25058787 (same date, removed): holes and overcrowding for hyperbolic determinantal processes. Known: Buckley–Marceca–Singer (sampling), now 10.1016/j.jfa.2026.111804; arXiv:2608.17509, 2610.23697, 2610.34229, 2609.06583, 2602.24193. None treats deviations of order r of the number of zeros, or the rate function for t ≍ r.
- **N082.** Nothing on the factorization. Known: arXiv:2604.22567, 2611.33801, 2610.01615.
- **N084.** Z. Wang, arXiv:2609.11444 (on the sheet). Nothing on eigenfunctions for smooth metrics that are not real-analytic.
- **N087, N094, N095, N096.** New: airr.science ARR-2026-5EYKERMBNP98WVZJ (15 December 2026): the mean nodal count of the plane wave, times 4π, lies between 0.02628 and 0.18856; an entry of a public registry of open physics problems (`OpenRSI-Foundation/physics-commons`, no. 4450, 21 December 2026) has the weaker bound 0.011. Known: arXiv:2607.09946, 2606.15630, 2610.37240, 2601.04002, 2612.12353, 2612.11442; Priya, 10.1214/25-aihp1574. Nothing on the variance or on the rate of concentration.
- **N089.** Nothing. The known upper bound for the number of nodal domains is not improved.
- **N092.** New: the same registry, no. 947 (14 December 2026): if the Dirichlet eigenfunctions of a domain in ℝ^d, d ≥ 3, converge locally to the random wave, then the rescaled nodal count converges to the Nazarov–Sodin constant; a conditional statement in another setting. New: Agrachev–Da Ponte–Lerario–Testa, arXiv:2611.03568 (2 November 2026): every small deformation of one nonconstant eigenfunction is realized by a small change of the metric; nothing uniform for high energy. New: Z. He, 24701873 (1 December 2026, removed): nodal counts on ellipsoids near the sphere at a fixed degree. Known: arXiv:2507.04928.
- **N099, N100.** Known: Qin–Zhan, arXiv:2608.01683; arXiv:2612.29179 (Neumann condition); arXiv:2609.17224; Kenig–Zhao, 10.1007/s44007-026-00218-9 (survey: the general Lipschitz case is open). New: Lemma–Geleta, 10.2139/ssrn.6281318 (2026): real-analytic boundary only.
- **N104, N105.** 10.83295/hj7b-hthg (registered 31 October 2026): the logarithmic Brunn–Minkowski inequality for all origin-symmetric convex bodies and, as a consequence, the (B)-property of all even log-concave measures: t ↦ μ(e^t K) is log-concave. This is a statement on dilations of symmetric convex sets; it does not give the inequality of the problem for Borel sets, and no derivation of it. *Possible background line.* New: Giannopoulos–Pafis, arXiv:2611.29020 (21 November 2026): measure of the points of small half-space depth.
- **N108.** 10.83295/4kne-g5h3 (registered 31 October 2026): Petty's projection inequality for n ≥ 4; on the sheet by its title only. *Possible: add the DOI.* 10.83295/gjst-u3bk (same date): the product of two 10-dimensional simplices has a larger normalized volume of ΠK than the 20-dimensional simplex, against a conjecture of Brannen on the maximum. S. Chen, hexagonmath.org 2611.00401 (12 November 2026; known): (ΠK)° = cK, and the same for the square of this operator, only for ellipsoids. None classifies the fixed points of Π or Π².
- **N109, N110.** Z. He, 24913750 (7 December 2026, removed; known): perimeters of maximal sections, not areas. New: A. Ferudun, 23383408 (15 October 2026): parallel sections of maximal perimeter in ℝ³, near the ball, odd part of bounded degree; the author says that the general conjecture is not settled.
- **N112, N113.** Known: de Melo, 24842079 (stability near the ball); Fei, 25217521 (sixth problem in ℝ³); Badalov, 10.6084/m9.figshare.35184340; Lin–Xing, arXiv:2605.25666.
- **N114, N115.** New: J. Tao, *On the Busemann–Petty problem for quermassintegrals*, arXiv:2612.32832 (20 December 2026): smaller perimeters of all central sections do not imply smaller surface area, for every n ≥ 3. It is a comparison problem; nothing on uniqueness. *Possible background line.* The same for surface area, with computer assistance: L. Eriksson, repository `lluiseriksson/busemann-petty-surface-area` (15 December 2026; its text says that König and Koldobsky had n ≥ 14). New: M. Diaz, 25369771 (18 December 2026): the body whose radial function is the perimeter of the central section need not be convex; A. Ferudun, 23154580 (5 October 2026): least perimeter of central sections of the cube.
- **N116.** Known: hexagonmath.org 2611.00442 (d = 3), arXiv:2612.32525 and 2609.10257 (d = 4), 2605.00299, 2610.10229; Matthews on polygons (arXiv:2603.00002). Nothing new in the plane.
- **N118.** New: L. Eriksson, 25249203 (15 December 2026): inclusions between classes of k-intersection bodies; no volume inequality. Known: J. Tao, arXiv:2611.31815.
- **N121.** Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635 (on the sheet). Nothing on other pairs of centres.
- **N125.** New: J. Chen, 25421225 and 25421386 (19 December 2026), Q.-Y. Yao, arXiv:2612.14963 (9 December 2026): real zeros, closed forms and common zeros of exponential polynomials; no count in discs of radius δl.
- **N127.** New: M. Lewko, arXiv:2612.14190, and C. Demeter, arXiv:2612.12411 (December 2026): the Λ(4) constant of the first N squares; B. S. Ho, arXiv:2604.18535 (April 2026): averages along lacunary dilates. Nothing on uniform integrability of the logarithm.
- **N129.** Known: arXiv:2606.24823, 2607.17505, 2607.10501. New: bounds in Turán's pure power sum problem (hexagonmath.org 2611.00069; Zenodo 24502737; airr.science ARR-2026-44BA0G4B9D8EYRH4), another problem; Z. He, 25030305 (removed): sums with the coefficients 1/λ_j.
- **N130.** Known: arXiv:2611.26041, 2310.20188, 2605.03679. Nothing on one-sided decay in distribution.
- **N131.** Abreu–Speckbacher, arXiv:2607.19192 (one set an interval; on the sheet). New: Azimifard, arXiv:2609.14946; Azimifard–Hughes–Israel–Mayeli, arXiv:2612.33822 (21 December 2026): number of eigenvalues in the transition region; Camper–Guan, arXiv:2612.09514 (Gaussian windows); M. Wang–Y. Wang, arXiv:2609.13958 (thin sets). None bounds 1 − ‖P_ΣP_E‖ for two general sets. Known: arXiv:2610.01299, 2611.11361, 2603.07407.

## 3. Table

Columns: Z = queries on Zenodo for the problem (through the DOI registry); C = Crossref posted content (preprint servers, SSRN); W = web searches; Cit = papers that cite the source, and those of them from 2026 (all their titles were read). Problems in one row share the queries. For every problem also: two to six patterns on titles and abstracts of the complete lists in Section 4.

| Problem | Z / C / W | Cit | Result |
|---|---|---|---|
| N060 | 3 / 2 / 1 | 11 / 1 | no hit |
| N066, N067 | 4 / 3 / 1 | 62 / 5 | no hit |
| N069 | 4 / 1 / 1 | 62 / 5 | no hit |
| N076, N078 | 5 / 3 / 1 | 42 / 3; 70 / 6 | no hit |
| N082 | 4 / 1 / 1 | 48 / 16 | no hit |
| N084 | 4 / 2 / 1 | 63 / 6 | no hit |
| N087, N094, N095, N096 | 6 / 2 / 2 | 234 / 12; 178 / 9; 14 / 1 | no hit |
| N089 | 4 / 1 / 1 | 234 / 12 | no hit |
| N092 | 2 / 1 / 1 | 234 / 12 | no hit |
| N099, N100 | 4 / 2 / 2 | 38 / 12 | no hit |
| N104, N105 | 4 / 2 / 1 | 20 / 0; 17 / 0 | no hit (possible background line) |
| N108 | 3 / 1 / 1 | 18 / 2 | no hit (possible DOI) |
| N109, N110 | 5 / 2 / 1 | 10 / 1; 15 / 3 | no hit |
| N112 | 5 / 2 / 2 | 8 / 2 | **Section 1.1** |
| N113 | 5 / 2 / 1 | 8 / 2 | no hit |
| N114, N115 | 3 / 2 / 1 | – | no hit (possible background line) |
| N116 | 4 / 2 / 1 | 15 / 3 | no hit |
| N118 | 3 / 1 / 1 | 15 / 0; 3 / 1 | no hit |
| N121 | 5 / 2 / 1 | 6 / 4 | no hit |
| N125, N129 | 5 / 3 / 1 | – | no hit |
| N127 | 5 / 2 / 1 | 27 / 1 | no hit |
| N130 | 4 / 1 / 1 | – | no hit |
| N131 | 5 / 2 / 2 | – | no hit |

## 4. How the search was made, and its limits

Lists searched with patterns for every problem:
- the DOI registry for Zenodo and other repositories: all records since 1 March 2026 that match 27 queries on our subjects, about 18,300 records with repetitions, also removed ones;
- HAL: all 12,417 mathematical records since 1 March 2026;
- arXiv: all 12,966 postings of 1 November – 22 December 2026 in twelve categories. The list of letter B (2,662 postings) is contained in it; that list and the 6,064 hexagonmath.org works of letter B were searched once more with wider patterns;
- hexagonmath.org: all 7,805 works up to 22 December 2026; the aggregator aixiv.online (17,819 entries); airr.science (2,592 entries);
- DOI prefix 10.83295: 734 records, titles and abstracts;
- the 10,302 Zenodo titles of one author (Z. He), most of them removed on 18 December 2026; the separate list of 10,342 records contains no further mathematical title; the 379 figshare titles of E. Badalov;
- names of about 100 authors who work on these questions, in the arXiv and HAL lists.

Single queries, shared by all problems: 17 on OSF, 13 on figshare, 12 on public code repositories, 20 in the public registry of open physics problems.

Limits:
- Zenodo has refused this network since about 01:11. All its queries were made through the DOI registry, so no "no hit" depends on the site itself.
- OpenAlex was not available (daily limit of the shared network). The citing works come from Semantic Scholar; it was not asked, or did not answer, for the sources of N114/N115, N125, N129 and N130, and has only one citing paper for the source of N131.
- Titles and abstracts were read; a text was opened only where this report says so. A result under other words could be missed.

## 5. Seen on the way, for other problems

- **N123, N124.** L. Price, T. de Groot, *Analytic symmetric floating bodies*, hexagonmath.org 2610.00629 (29 October 2026): in every dimension d ≥ 3 there are origin-symmetric strictly convex bodies of revolution with real-analytic boundary, not balls, that float in equilibrium in every orientation. This is Ulam's floating body problem. Abstract only; not in our files. *Possible credit line.*
- **Determination by projections** (no sheet). Y. Fang, *Determining convex bodies from directly congruent planar shadows*, hexagonmath.org 2612.00158 = Zenodo 24591325 (27 November – 2 December 2026): in dimension d ≥ 3, congruence of all planar projections by orientation-preserving motions determines a convex body up to translation and reflection in a point. Abstract only.
