Curated by Paata Ivanisvili

# Sweep 4, letter A: partial problems, newest postings (22 December 2026)

**FINAL VERSION, 11:50 PT** (first version 11:34 PT, start 10:56 PT). All times are Pacific times.

Problems: N108, N110, N112, N113, N114, N121, N230, N104, N105, N207, N069, N066, N138, N203, N189, N190, N191. Priority search for results of today: N113 (dimension 3), N118, N109, N115; more briefly N114, N110, N230, N108, N207.

## 0. Result

- **No serious hit.** No complete proof of an open part of the 17 problems was found. No earlier or simultaneous proof of N113 in ℝ³, N118, N109 or N115 was found.
- No status changes, and no sentence "new as far as we can tell" has to be changed.
- One line proposed in sweep 3 (letter E) for N114 and N115 is still missing on the sheets (1.1). One further line is optional (1.2).

"Not found" is a statement about the searches of Section 5 and their limits (Section 6).

Marks: [F] = the statement was read in the full text; [A] = abstract only; [T] = title only. Proofs of other authors were not checked, except where this is said.

## 1. Lines that could be added

### 1.1. N114 and N115: the comparison problem for perimeters of central sections

The update of Gardner's book (version 3.0, 14 September 2026), which both sheets cite, lists under Problem 7.6 a question of König and Koldobsky: if all central sections of K have at most the perimeter of the sections of L, is the surface area of K at most that of L? It is answered in the negative.

- L. Eriksson, *Complete negative resolution of the Busemann–Petty problem for surface area in all dimensions n ≥ 3*, repository `lluiseriksson/busemann-petty-surface-area`, first public version 15 December 2026, 04:10 PT [F, statements]. Complete text. For n = 3, Theorem 1.4 gives an explicit pair of real-analytic bodies of revolution; the proof uses interval arithmetic. Not refereed. *Check:* I recomputed the pair with extended precision: the surface area of K₁ exceeds that of K₂ by 9.024·10⁻⁶, all central sections of K₁ have the smaller perimeter (the least difference is 3.10·10⁻⁶), and both bodies are strictly convex. This is a numerical confirmation, not a proof.
- J. Tao, *On the Busemann–Petty problem for quermassintegrals*, arXiv:2612.32832v1, 20 December 2026, Theorem 1.1 and Corollary 1.2 [F, statements]. Complete proof by a first variation with oscillating perturbations, without a computer. Not refereed.

*Relation.* Comparison, not uniqueness; neither result says anything on N114 or N115. *Action:* one background line on each sheet, with both references.

### 1.2. N113, optional: another equation for the surface area measure

X. Zhang, D. Qiu, *Stationarity equations for fractional affine area measures: ellipsoid rigidity and polytopal solutions*, arXiv:2610.21024v1, 14 October 2026, Theorem 1.1 [F, introduction]: for n ≥ 2, q > −1, q ≠ 0, n, a strictly convex body whose surface area measure is proportional to its fractional affine area measure of order q is an ellipsoid; without strict convexity there are polytopes that satisfy the equation. The measure is built from chords through all points of K, not from central sections, so Problem 8 is not contained in it. The method is continuous Steiner symmetrization, after Milman, Shabelman and Yehudayoff. Not refereed. *Action:* optional line of related work.

## 2. Priority search for the results of today

| Problem | Statement searched for | Outcome | Nearest earlier results |
|---|---|---|---|
| N113 | n = 3: S_K = C·\|K∩u^⊥\|⁴du implies that K is an ellipsoid; the inequality S(K)³(∫A_K³)⁴ ≥ 144π²\|K\|²(∫A_K⁴)³ in isotropic position | none found | near the ball, all n ≥ 3: Alfonseca, Nazarov, Ryabogin, Yaskin (Adv. Math. 390, 2021); n = 2: Petty 1955 |
| N118 | \|I_kK\| ≤ \|I_kB_K\| for all 1 ≤ k < n/2; sharp L^{n/(n−k)} → L^{n/k} inequality for homogeneous functions | none found; agrees with `priority_check_1222.md` | near the ball: Yaskin 2024; 0 < k ≤ 1 with n/k an integer: Adamczak, Paouris, Pivovarov, Simanjuntak |
| N109 | odd d ≥ 3: two non-congruent bodies with equal maximal sections and equal projections | none found | even d ≥ 4: Nazarov, Ryabogin, Zvavitch 2013 |
| N115 | two different origin-symmetric bodies in ℝ³ with equal perimeters of central sections | none found | without symmetry: Ryabogin, Yaskin 2013; uniqueness for polytopes: Yaskin 2010 |

**Independent statements that the four questions were open**

- *N109, N115.* Gardner's update of 14 September 2026 [F]: Problem 7.6 "as stated, in all its versions, is still open"; on Problem 8.9 it reports the negative answer to part (i) for even n ≥ 4 only, and "Parts (ii) and (iii) appear to be open" (part (ii) is N110). The author's page of tentative solutions (read today) has entries for Problems 2.12, 3.7, 7.4, 8.5 and C.1, not for 7.6 or 8.9.
- *N118.* Langharst, Manui, Zvavitch, arXiv:2601.20117v3 (17 November 2026), Section 1.4 (quoted in `priority_check_1222.md`).
- *N113.* Reuter (Trans. Amer. Math. Soc. 379, 2026), quoted on the sheet. The report of the workshop of April and May 2026 at Banff (26w5574) mentions Problem 8 only in the plane, where it is equivalent to a question on half-area centroids; nothing on n = 3.

**Texts of the last weeks that look close and are different**

- *N113.* F. D. Fei, Zenodo 25217521 (15 December): |K|²|(IK)°| ≤ 64/27 in ℝ³, the sixth problem (on sheet N112). I checked whether Problem 8 follows from it: for a solution, Minkowski's inequality with the body (IK)° gives C³|IK|³ ≥ |K|²|(IK)°|, so a *lower* bound for |(IK)°| would be needed, and the theorem gives an upper bound. S. Chen, Zenodo 23903157 and 23913896 (3 November): bodies homothetic to their centroid body are ellipsoids, all n [A]; for n ≥ 3 this is not Problem 8, because the curvature of the centroid body depends on the second moments of the sections, not only on their areas.
- *N118.* S. Lv, *Sharp Shannon endpoint inequalities on Grassmannians*, Canad. J. Math., 4 December 2026, DOI 10.4153/s0008414x26102764 [A]: positive averaging operators only. S. Chen, Hexagon 2612.05004 (20 December) and 2612.05871 (22 December), and Z. Wang, Zenodo 25474073 (21 December): stability and sharp constants for the Young and Hausdorff–Young inequalities on groups [A]; no homogeneous functions. D. Langharst, arXiv:2612.30263 (18 December): affine Lieb–Thirring inequalities [A].
- *N109, N115.* Z. He, Zenodo 24913750 (7 December; perimeters of *maximal* sections; on the sheets N110 and N114). M. Diaz, Zenodo 25369771 (18 December): the star body whose radial function is the perimeter of the central sections need not be convex [A]. J. Haddad, arXiv:2612.32525 (19 December) and S. Chen, Hexagon 2611.00442 (15 November): sections tangent to a ball, on sheet N116. Y. Fang, Hexagon 2612.00158 (2 December): bodies with directly congruent planar projections [A]. E. Bunel Horriere, Zenodo 25215074 (14 December): covariogram [T].

**The other results of today.** N114 (local theorem): as in `priority_check_1222.md`, nothing new since. N110 (sections and chords through one point together with projections; the example in ℝ⁴), N230 (no dissection into p congruent convex pieces for primes p ≥ 5; square classes), N108 (solutions in ℝ³ that are not strictly convex are prisms), N207 (constants equal to 1 for 4/3 ≤ p ≤ 2): no earlier statement found in a shorter search (patterns in the joint collection, arXiv and DataCite; no citing works).

## 3. Near misses for the open parts

Only items that the reports of sweeps 2 and 3 do not have, or whose relation to an open part was not stated there.

| Problem | Item | Why it is not a hit |
|---|---|---|
| N108 | O. Abas, *Mean shadows of Borel sets: sharp stability and Petty's projection inequality*, Zenodo 25528912, 22 December [A] | Petty's inequality for polar projection bodies of Borel sets; nothing on Π²K = cK |
| N108 | Y. Lonke, arXiv:2612.28554, 17 December [A] | second differences of support functions of zonoids |
| N110, N114 | O. Abas, *Ball rigidity and global stability from boundary chord means*, arXiv:2612.29216, 17 December [A] | the mean chord length from a boundary point characterizes balls; no sections, no projections |
| N110 | Y. Onoda, Hexagon 2612.03308 and 2612.02754, 16 and 17 December [A] (in `sweep3_D.md`) | finitely many projection areas of bodies of constant width; bodies with four circular projections. No sections |
| N114 | D. Ryabogin, A. Zvavitch, *Zonoids whose polars are zonoids*, arXiv:2609.10852, 9 September [A] | bodies that are zonoids together with their polars, at Banach–Mazur distance about 1.10 from the ball; background for the class of bodies in our theorem in ℝ³, nothing on perimeters |
| N121 | Myroshnychenko, Ryabogin, Tatarko, Yaskin, arXiv:2611.11635 (on the sheet); also a lecture at the winter meeting in Montreal, 11–14 December | diameter and directional width only; no other pair of centres, no circumradius |
| N230 | Kiss, Lángi, Pejó, arXiv:2612.28841, 17 December; Pejó, Hexagon 2612.03825 [A] | a regular n-gon, n ≥ 5, cannot be cut into two pieces that form a rectangle; lower bounds for the number of pieces. Pieces need not be congruent, target is a rectangle |
| N104, N105 | E. Milman, arXiv:2612.30976, 18 December [A]; Kipp, Milman, arXiv:2611.41211, 30 November [A] | the theorem on the Poincaré constant by a moment map, and slicing by transport; no dilation inequality |
| N203 | Xu, Regan, arXiv:2612.21244, 13 December [A]; Angal, Ascoli and others, arXiv:2610.41110, 30 October [A] | separating words by automata; decks of restricted classes of words |
| N189, N190 | Y. Yu, Zenodo 24699195, 30 November [A] | weaker first form of the two notes that the sheets cite. The public pages for Erdős problem 125 still list as open whether the sums of distinct powers of 3 and of 4 have positive upper density; this agrees with sheet N190 |
| N190 | T. Iuzhakov, Zenodo 25409978, 19 December [A] | the analogous question for closed sets in the pq-adic integers, dimensions only |
| N190 | Y. W. Lee, arXiv:2612.35048, 21 December [A] | sumsets of Lüroth sets |
| N189 | K. Jiang, L. Xi, arXiv:2612.30267, 18 December (on sheet N189) | equal contraction ratios; nothing for irrational log b/log a |

## 4. One line per problem

| Problem | Open part | Result |
|---|---|---|
| N108 | strictly convex solutions of Π²K = cK in ℝ³; d ≥ 4 | no hit |
| N110 | constant maximal sections and constant projections | no hit |
| N112 | the fifth problem without symmetry; d ≥ 4 for Mustafaev's question | no hit |
| N113 | n ≥ 4 | no hit; nothing earlier for n = 3 |
| N114 | constant perimeters of central sections, global statement | no hit; line 1.1 |
| N121 | \|g − o\| ≤ c_dR for d ≥ 3; other pairs of centres | no hit |
| N230 | the set of admissible n; n = 7 with general pieces | no hit |
| N104, N105 | n ≥ 2 without localization, without needles | no hit |
| N207 | 1 < p < 4/3 | no hit |
| N069 | list of all skeletons for N ≥ 4 | no hit |
| N066 | order of decay of P{N_z ≥ N} | no hit; on 9 December Z. He (Zenodo 25026503, on record) states expressly that nothing is claimed on the tail |
| N138 | all 1-separated sequences and complex coefficients at length 1 | no hit; the surveys still call it open. The deposit HAL hal-05911900 of 16 December is a conference note of 2023, not a new result |
| N203 | order of log T(n) | no hit |
| N189 | pairs in E, for example (1/4, 1/3) | no hit |
| N190 | (a) the same pairs; (b) the remaining Pisot pairs | no hit |
| N191 | an explicit pair | no hit |

## 5. Searches

| Source | What | Period |
|---|---|---|
| arXiv, complete harvest | about 23,600 postings (30 subject classes since 15 December, 16 classes before); all titles in metric geometry since 15 December read (348 with those of Hexagon), the others by patterns on title and abstract | 1 October to 21 December, 10:59 PT (everything that is public) |
| Joint local collection | 150,675 records (Zenodo 60,159, arXiv 39,333, aixiv 17,767, HAL 12,440, WRS 12,195, Hexagon 8,047, DOI prefix 10.83295 734); about 110 patterns, with new key words for the open parts | January to 22 December |
| Hexagon | 1,029 works that are not in the older copy | to 22 December, 11:43 PT |
| Zenodo, all new deposits of today | about 2,200 titles, by patterns | 22 December, 09:00–11:44 PT |
| WRS | the newest number is still P012195 | 11:24 PT |
| DataCite | more than 70 queries | since 1 August or 1 October |
| arXiv, phrase queries | 101 queries, all years | |
| Crossref | 17 formulations for the four priority results, each for all years and for records created since June; two preprint servers not covered before (DOI prefixes 10.66977 and 10.67347, 591 records, titles) | |
| HAL, OSF, figshare, GitHub, preprints in Crossref | 107 queries | since 1 June or 1 October |
| aixiv, question service | 24 questions: the statements of today and the open parts | 11:25 PT |
| Open citation index | works citing the sources of N113, N109, N115, N118 and N110 (11 papers), all titles read | |
| OpenAlex, full text | 5 of 19 queries answered | since June |
| Web search | 19 queries by content, one in Chinese, one in Russian | |
| Lectures | abstracts of the session on convex and discrete geometry, winter meeting, Montreal | 11–14 December |

## 6. Limits

- Postings to arXiv after 21 December, 10:59 PT, are not public yet; the next announcement is today at 17:00 PT.
- Semantic Scholar refused all requests, OpenAlex most of them (limit of the shared network). The open citation index knows few papers of 2026.
- Not accessible: C. Zhong, Y. Mao, DOI 10.13140/RG.2.2.27801.25443 (13 December; title on the iteration of the intersection body operator, N107).
- No text of the older public copy of this repository appeared in any search.
