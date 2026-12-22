Curated by Paata Ivanisvili

# Third literature sweep, batch F (N132 N133 N134 N138 N139 N141 N142 N149 N156 N159 N160 N161 N162 N165 N186 N189 N190 N191 N193 N207 N210 N213 N214 N215 N219 N223 N225 N230 N233 N234 N235)

Final version, 22 December 2026, 02:35 PT.

**Result for the 31 problems.** Nobody has a complete solution of any of these questions, and no status changes. Four credit lines and two corrected sentences are recommended (Section 2).

**Result outside this list.** Two texts that became public on 21 December 2026, 04:15 UTC (20 December, 20:15 PT) contain complete proofs for N218 and N217. The one on N218 is 25 hours older than our proof, so the novelty claims on that sheet and in the paper must be corrected (Section 1).

**Identifiers.** "Hexagon 2612.0xxxx" belongs to the server hexagonmath.org and "aiXiv 2612.0xxxx" to the server aixiv.online; the arXiv papers with the same numbers are unrelated.

## 1. Hits outside this list

They were found in the public code repository of the author Z. He, `eli3360593302-hue/published-preprints` (file `catalogue/index.csv`, 12,384 entries with links to the texts). Zenodo removed the records of this author on 18 December 2026. Since 19 December he publishes only on his own site and in that repository, so the DOI registry does not list the new texts: 1,901 texts are dated 19–22 December.

**1.1. N218: an earlier complete proof.**
- *Reference.* Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, 9 pp., dated 21 December 2026; public since 21 December 2026, 04:15:51 UTC (commit 8aed73e9 of the repository above; number WRS-P011775 on the author's site; no DOI).
- *What is proved.* Let n be the number of inner vertices, with an arbitrary boundary, β = max(2p/(p−1), 3), and let T_p(n,ε) be the supremum of the expected approximation time over all graphs and all initial values in [0,1]. Then for large n, uniformly in 0 < ε ≤ 1/2, T_p(n,ε) is of order n^β ε^{−(2−p)/(p−1)} for 1 < p < 2 and of order n^β log(1/ε) for 2 ≤ p < ∞; the upper bounds hold for all n. This is the conjecture in Question 6.2 of Amir, Nazarov and Peres, and it is our result (1)–(3) without the average degree D.
- *Also in the text.* (a) A negative answer to Question 6.1 of Gan, Peres and Zuo (arXiv:2512.05424v2): for p₁ = 2 and every fixed p₂ > 2 the worst times are not comparable, already on trees of maximal degree 3, with ε a negative power of the size. (b) The diameter bound asked for in their Question 6.2 fails for every p > 2 (the example uses edges between boundary vertices). (c) Two-sided bounds for a given graph by finite variational problems.
- *Completeness.* Complete human-readable proof. I read Sections 2, 3, 4.3 and 5 line by line; every estimate is correct. The lower bound for 1 < p < 2 is quoted from Theorem 4.8 of Gan, Peres and Zuo (unrefereed). Section 4.1–4.2, that is (c), I only skimmed. Not refereed; the text says nothing about automated assistance.
- *Relation to our proof.* Ours is dated 21 December, 21:16–21:26 PT (`targets/p-harmonic-relaxation-2/constructor_A.md`), 25 hours later, and uses a different method (stability estimate and barrier instead of the energy). Only in ours: the dependence on D, the result for p = 2 in terms of the hitting time t_B, every order of the updates, and the case without boundary.
- *Action.* Sheet N218: literature status "solved (preprint)", a credit, and a correction of the sentence "New, as far as we can tell: (1) for p > 2, and that n counts only the inner vertices in (2); the lower bound in (3) jointly in n and ε for p ≥ 2"; all three points are in the text of He. "What remains open": the diameter bound is now excluded. The same corrections in `paper/p-harmonic-relaxation-times/main.tex` (the paragraph "So the following is new" and open question (1)). In `paper/lp-consensus/main.tex` the question on worst profiles calls its boundary analogue open; that analogue now has a negative answer.

**1.2. N217: a later proof of the same answer.**
- *Reference.* Z. He, *A star obstruction to comparing consensus times from the same initial profile*, version 1.0, 2 pp., same date and commit (WRS-P011937).
- *What is proved.* On the star with d leaves, one exceptional leaf at 1 and all other values 0: for every fixed p > 2 there is ε = ε(d) with E τ_p(ε) ≥ c n log d and E τ₂(ε) = O_p(n); or ε = 1/6 and p = 1 + log(d−1)/log 2. So the answer to Question 6.1 of Amir, Nazarov and Peres is no. This is the example of our Theorem A.
- *Completeness.* Complete; I checked every step and found no error. Not refereed.
- *Relation to our proof.* Ours (6 December 2026) is 15 days earlier and stronger: our Theorem B has a fixed triple (p₁, p₂, ε).
- *Action.* Credit line on sheet N217 and in the paper. A third text of the same day, *Adaptive clocks defeat a proposed lower bound for infinity-mean consensus* (WRS-P011935, 6 pp.), answers a question of Gan (arXiv:2609.03856, (105), p = ∞); it is not one of our questions and I did not check it.

**1.3. N185: the removed text is public.** `sweep3_C.md` proposes the sentence "only its abstract is available" for the manuscript of 10 December 2026 (DOI 10.5281/zenodo.25034628). The full text (8 pp.; Theorem 1 is Conjecture 34 of Holtz, Nazarov and Peres for every integer order) is in the repository named above. The same holds for all 14 older records of this author that I looked up, among them those cited for N063, N065, N110, N194, N196, N211 and N216.

**Cross-check for all 237 sheets.** The author's index names a source paper on arXiv for 8,399 of 12,195 texts. I compared these with the 834 arXiv numbers on our sheets: 27 matches. Only 1.1 and 1.2 are new and relevant; the others are known to the project or treat other questions of the same papers (N010, N092, N093, N095, N149, N181, N187, N214). A word-similarity search of all 237 problem statements against the 3,170 short summaries of his texts since 18 December gave no further hit; this search is crude.

## 2. Hits that change something in this list

**2.1. N230: no dissection into five congruent convex pieces.**
- *Reference.* Z. He, *No equilateral triangle splits into five congruent convex pieces*, 7 pp., DOI 10.5281/zenodo.25035492 (version 25035493), registered 10 December 2026, 06:25 UTC. The record was removed on 18 December; the text is public in the repository named in Section 1.
- *What is proved.* An equilateral triangle is not the union of five congruent convex sets with disjoint interiors. Reflections and pieces that do not meet edge to edge are allowed.
- *Proof.* At least five sides: a count of the edges (known from the Math StackExchange question 3922559). Triangles: Beeson and Roşu, arXiv:2607.23453v4, Theorem 3. Quadrilaterals: an exact enumeration of 1,872 cases.
- *Completeness.* Complete apart from the computation. I repeated the computation with an independent program in exact arithmetic (`code_N230_five/`): the counts agree and no case is possible. The program also covers pieces with three and with five sides. Six or more sides are impossible for every number of pieces: if s, i, t are the numbers of vertices on the sides of the triangle, of full inner vertices and of inner vertices in the middle of a side of a piece, then n(k−2) = 1+s+2i+t and nk ≥ 3+2s+3i+2t, hence k ≤ 5. So the theorem is confirmed without the paper of Beeson and Roşu. Not refereed.
- *Action.* Correct two sentences on sheet N230: "No impossibility result is known for polygonal or disconnected pieces" and, in "What remains open", "No impossibility result is known for general pieces". Proposal: "An equilateral triangle cannot be cut into 5 congruent convex pieces (He, unrefereed, 10 December 2026; the computation was repeated independently). For triangular pieces, primes N > 3 are impossible [Bee2]. For n ≥ 7 no other impossibility result is known, and none is known for pieces that are not convex." The number 5 stays in S (Patrakeev), and 7 is not touched.
- *Credit.* V. Bonfioli's record (version Zenodo 24991071, 9 December 2026) says that the statement on prime counts for triangular pieces was first made public by D. Paliy on 29 September 2026. The sheet does not mention Paliy.

**2.2. N189 (and N190): an effective rate for the Fourier decay at algebraic λ.**
- *Reference.* T. A. Salem, *An effective rate in Salem's third problem*, DOI 10.5281/zenodo.24685731, public since 30 November 2026, 5 pp.
- *What is proved.* Let θ₁, θ₂ > 1 be multiplicatively independent Pisot numbers and a, b > 0 real algebraic numbers. With G_θ(v) = ∏_{n≥0} cos(πvθ^{−n}) one has |G_{θ₁}(au)·G_{θ₂}(bu)| ≤ exp(−c·log log u / log log log u) for u ≥ u₀, with computable c > 0 and u₀ (Theorem 1).
- *Translation.* The absolute value of the Fourier transform of μ_a at ξ is |G_{1/a}((1−a)ξ)|. So if 1/a and 1/b are Pisot numbers, log b/log a ∉ ℚ and λ ≠ 0 is algebraic, then the Fourier transform of the convolution of μ_a with the copy of μ_b scaled by λ is O(exp(−c log log|ξ| / log log log|ξ|)).
- *Relation to the sheet.* The sheet has the qualitative statements of Senge and Straus (λ = 1) and of Nguyen, arXiv:2604.18875 (algebraic λ). The rate is new. It is far too weak for absolute continuity.
- *Completeness.* Complete proof (good windows of the two digit expansions, a height bound, Matveev's theorem). I read it once in full and found no error. Not refereed; automated assistance disclosed.
- *Action.* Credit line on N189, next to the item on algebraic λ; optional on N190.

**2.3. N189, N190: a quantitative dimension theorem for integer bases; near-linear counting for the discrete version.**
- *References.* Y. Yu, DOI 10.5281/zenodo.24699196 (30 November 2026, first note, weaker rate), 10.5281/zenodo.24701353 and 10.5281/zenodo.24704535 (both 1 December 2026), about 5 pp. each, on Erdős Problem 125.
- *What is proved.* (i) (24704535, Theorem 1) Let b, c ≥ 2 be multiplicatively independent integers and D, F digit sets containing 0 with log_b|D| + log_c|F| > 1. If a, a′ are uniform on the integers with m digits from D in base b, and v, v′ uniform on the integers with ⌊m log_c b⌋ digits from F in base c, all independent, then P(a+v = a′+v′) ≤ b^{−m} exp(Cm/log m) for large m. (ii) For the sets A, B of sums of distinct powers of 3 and of 4: #((A+B)∩[0,N)) ≥ N·exp(−C log N/log log N). (iii) (24701353) For the bases 3 and 4 the same loss for the moments of order 2 ≤ p < 2.30 of the representation counts.
- *Relation to the sheets.* (i) is a quantitative form, for a = 1/b and a′ = 1/c, of the theorem of Nazarov, Peres and Shmerkin that the convolution has correlation dimension 1. (ii) is the discrete form of N190 for (1/3, 1/4). Positive density, and hence Leb(C_{1/3}+C_{1/4}) > 0, stays open; the notes say so.
- *Completeness.* Complete proofs. I read (i) and (ii) in full and found no error; (iii) I only skimmed. Not refereed; the notes state that an automated pipeline produced them without human review.
- *Action.* Credit line on N190 (where the numbers #(A_k+B_m) are used) and on N189.

**2.4. N158: an earlier proof for d = 3.** (The question came with this sweep; N158 is counted as solved.)
- *Reference.* *Critical local smoothing for the three-dimensional wave equation*, manuscript without named human authors, 165 pp., dated 24 September 2026, public since 6 October 2026, DOI 10.83295/ty8r-9mmj.
- *What is stated.* Theorem 1.1: local smoothing on L³(ℝ³) with every loss ε > 0. Corollary 10.6: 2 < p < ∞, α > max{0, 1−3/p}. Corollary 10.7: maximal half-wave operator, 3 ≤ p < ∞, s > 1−2/p. Theorem 11.1 and Corollary 11.2: maximal and ordinary Bochner–Riesz means in the strict range.
- *Answer.* Yes, for d = 3 this is an earlier proof than the manuscript of 25 October 2026 on the sheet, by a different method (entropy of wave packets, with the planar Furstenberg theorem of Ren and Wang and the wave-envelope estimate of Guth, Wang and Zhang). It gives no more: "the lossless estimate ε = 0 is not addressed", while the later manuscript has only a power of log N at the critical exponent. So there is nothing new for N219, N159(b) and N160 at d = 3. I did not check the proof.
- *Action.* Credit line on N158. For N159(a), d = 3, it is a possible second source.

## 3. The named manuscripts of the release collection

This is the collection of manuscripts without named human authors with the DOI prefix 10.83295; first public on 6 October 2026, 21:58 UTC. None of them settles a printed question of this list. I read the statements and introductions, not the proofs.

| DOI 10.83295/… | Exact statement | Consequence |
|---|---|---|
| svyc-4bc5 (22 pp., 24 September) | dim μ = min{1, h_RW/χ} for every self-similar measure on ℝ (different and negative ratios, exact overlaps). "It asserts dimension, without an assertion of absolute continuity." Same theorem: Kittle and Kogler, arXiv:2610.10511. | None for N188–N190: nothing on convolutions of two systems with different ratios, on correlation dimension or on Leb(C_a+C_b). |
| raq8-webh (36 pp., 3 October) | Theorem 2.1: ν_λ is singular if and only if λ lies in a set defined by approximation by algebraic units. Theorem 5.1: singular at the reciprocals of quartic Salem numbers in (1,2). Theorem 6.1: a root of a polynomial of degree 31. | None: one ratio only. Remark for N189: at Salem numbers the Fourier transform tends to 0 although the measure is singular; so the decay found by Senge and Straus is no evidence for absolute continuity by itself. |
| ty8r-9mmj | see 2.4 | credit on N158 |
| gxu2-2ny8 (114 pp., 24 September) | Bochner–Riesz means on L³(ℝ³) for every positive order; strict range only, no endpoint. | None for N159, N160, N219. |
| 2rwg-ney4 (103 pp., 24 September) | The extension operator maps L^∞(S²) to L^p(ℝ³) for every p > 3; "it makes no endpoint assertion". | None. |
| dcnx-4q2f (25 pp., 24 September) | L^p(Σ) → L^p(ℝ³), 3 < p < ∞, for compact positively curved surfaces, with boundary allowed; hence local smoothing for the free Schrödinger equation in the plane for 3 < p < ∞, s > 2−6/p. | None. |
| zq3p-fmpe (19 pp., 25 September) | The free uniform spanning forest of every infinite locally finite graph is a factor of i.i.d.; so are all invariant strongly Rayleigh processes on countable groups. | None for N193: no colourings in the text. |
| uj5s-f2rq (50 pp., 26 September) | The free Ising model on the d-regular tree is a factor of i.i.d. if and only if tanh β ≤ (d−1)^{−1/2}. | None for N193: no colourings in the text. |
| wutv-gb4e (29 pp., 5 October) | Trace reconstruction by one algorithm for all rational retention probabilities p. For fixed p both the number of traces and the running time are exp(O((log n)³(1+log log n)⁶)); both are polynomial if the deletion probability is at most n^{−κ}. | N203: the same order for the number of traces as argy-99np; new are the algorithm and the explicit dependence on p. The sheet cites it already. |

## 4. Near misses (no action needed)

- **N193.** The new values on the sheet (three colours for T_4, four for T_6) were searched separately; nobody else has them. M. Bowen, A. Máthé, O. Pikhurko, Hexagon 2610.00677: (1+ε)D/ln D measurable colours for triangle-free graphs of large degree D. Hexagon 2612.04811: chromatic number of random d-regular graphs for large d. Hsu, Sium, Thornton, arXiv:2609.33890, and Noel, Hexagon 2612.02533, 2612.02531: planar maps. Z. He, DOI 10.5281/zenodo.24766262: a graphing of degree at most 7 without measurable 3-colouring. Y. Shmalo, DOI 10.5281/zenodo.25515057 (22 December 2026): extension of partial labelings on the free group. All concern other graphs or other questions.
- **N139.** The new theorem on the sheet was searched separately: no text on large spaces of uniformly convergent Fourier series for Bessel systems.
- **N141, N142.** D. Krachun, A. Balitskiy, *Bang's conjecture is true*, Hexagon 2612.01526v2: the affine plank conjecture. Our core question has ℓ²-type conditions on symmetric bodies; no consequence found. Bakaev and Polyanskii, arXiv:2607.27483, 2611.00379; Ambrus et al., arXiv:2610.18770.
- **N189–N191.** Kittle and Kogler, arXiv:2610.10511, 2611.17277; A. Hu, Hexagon 2612.02957; arXiv:2612.33422 (rational Bernoulli convolutions). Jin and Sahlsten, arXiv:2611.12607, is on the sheet. Z. He, DOI 10.5281/zenodo.24702146 (1 December 2026): a central Cantor set C such that C−C has interior points but 0 is not one of them; two weeks before Marchwicki, arXiv:2612.25562; one set only. A public collection of results announces a singular self-similar measure on ℝ with four maps of ratio 1/3 and entropy log 4 (against a conjecture of Kittle and Kogler); one ratio only.
- **N219, N159, N160.** Open is only d = 3 without loss. An, Li, Wang, arXiv:2610.27004 (maximal function); Temur, arXiv:2610.12681 (square function for the cone in ℝ⁴); Zhang, arXiv:2612.26928 (Bochner–Riesz means on closed manifolds); J. Chen, DOI 10.5281/zenodo.25443653; D. Goel, DOI 10.5281/zenodo.25444071 (reverse square functions with a power loss); Lai and Liu, Hexagon 2612.04362. None treats this case.
- **N132, N133, N233.** Lewko, Hexagon 2612.04943 (restricted isometry for O(s log N) random rows of the Fourier matrix); arXiv:2609.22568; B. Pouly, Hexagon 2612.02730 (random Fourier sums at two dilates). They do not give a lower bound on arbitrary sets of positive measure.
- **N234.** McBee, Hexagon 2612.01750 (leverage of sums of s exponentials) and Z. He, *Sharp Nikolskii orders for exponential sums with unrestricted real frequencies* (21 December 2026, 7 pp., WRS-P011765): for 2 < q < p the best constant between the norms in L^q and L^p on an interval. Both have polynomial factors in n; they say something only for sets E of measure at most about 1/n.
- **N138.** Alsalem, arXiv:2612.03970, is on the sheet. arXiv:2611.11144 and Hexagon 2612.00177 (cosine and sine sums), Hexagon 2612.01847 (Littlewood's problem modulo a prime): integer frequencies.
- **N214, N215.** Z. He, DOI 10.5281/zenodo.25031968 (upper tail of the continuum polymer in weak disorder; optional citation) and 10.5281/zenodo.24803522; the same author, 20 December 2026, WRS-P011387: stationary solutions of the linear stochastic heat equation as an integral over boundary points, if the boundary solutions exist; no uniqueness statement. Li, arXiv:2611.08355, and Junk and Lacoin, arXiv:2611.02998, are on the sheets.
- **N186.** Long, Hexagon 2612.01357, is on the sheet; his other notes of 12 December (2612.01349, 2612.01352, 2612.01353, 2612.01364, 2612.01365) and several notes of Z. He have no moment criterion.
- **N213, N207.** Cortooms, Hexagon 2612.03357, is on the sheet. Li, Hexagon 2612.04590, and arXiv:2611.24382, 2612.05384 (Enflo type); Fu and Gao, arXiv:2612.30314 (vector-valued L¹ inequality); van Neerven, arXiv:2611.12645, 2612.18724: no statement on tails or on the constants for 1 < p < 4/3.
- **N149.** arXiv:2612.15714 is known. Two notes of Z. He of 20 December 2026 treat independent random Verblunsky coefficients. arXiv:2601.12332 is withdrawn (on the sheet).
- **N156.** Wu, DOI 10.5281/zenodo.24280405, and Yang's digits are on the sheet; a data repository of December 2026 with certified brackets has no formula.
- **N161.** Liang, DOI 10.5281/zenodo.22988607; Goel, Hexagon 2612.00652; Huang, arXiv:2612.22017 (frames of exponentials): other questions.
- **N162.** arXiv:2610.40177 and 2612.12279 are known.
- **N165.** Silvestre, Hexagon 2612.02082 (inviscid equation), is on the sheet; Penman, DOI 10.5281/zenodo.18405432: no bound for the gradient.
- **N210.** Hexagon 2612.01623, 2611.00979, 2611.00474 and arXiv:2612.12470 (number of self-avoiding walks without weights); Z. He, DOI 10.5281/zenodo.25033069 (one model with costs 0 and 1).
- **N225.** The theorem recorded today (exact variance and central limit theorem for the number of level-set components of the random plane wave at levels other than 0) was searched separately: no hit. Nearest: Beliaev and Hegde, arXiv:2606.15630 (the same model, but the volume of the excursion sets; known to the project, optional citation), Cheng et al., arXiv:2610.37240 (the unbounded component). arXiv:2612.20299 is known; arXiv:2612.12353 and 2612.00704: critical points, clusters at high levels.
- **N223.** arXiv:2612.11148 (minimal L¹ norm of polynomials) and 2612.24838 (Fourier series on lattices of type A_d): no lower bound for dilates of arbitrary sets.
- **N235.** arXiv:2612.22930 and 2611.32870 are known; J. Chen, DOI 10.5281/zenodo.25439379 (energy loss for a dyadic model on a tree): other coefficients.
- **N230.** Colthurst, arXiv:2612.29651 (reptiles); Barria, Hexagon 2610.00015 (five lattice trapezoids, not congruent); Bircan, DOI 10.5281/zenodo.25494557 (88 congruent triangles).

## 5. Table

Number of different queries: Z = Zenodo's own search (until 01:45 PT); DC = the registry DataCite (first number: repetition of the Zenodo queries of the problem in one combined query; second number: queries over all repositories); aX = arXiv; H = HAL; CR = Crossref posted content; o = OSF, figshare and public code repositories. In addition the patterns of every problem were run over all complete lists of Section 6.

| Problem | Z | DC | aX | H | CR | o | Result |
|---|---|---|---|---|---|---|---|
| N132 | 3 | 1+7 | 3 | 2 | 1 | 1 | no hit |
| N133 | 2 | 1+2 | 2 | 0 | 1 | 0 | no hit |
| N134 | 2 | 1+5 | 2 | 2 | 1 | 0 | no hit |
| N138 | 3 | 1+6 | 3 | 2 | 1 | 2 | no hit beyond the sheet |
| N139 | 3 | 2+6 | 6 | 2 | 1 | 0 | no hit, also for the new theorem |
| N141 | 2 | 1+4 | 2 | 0 | 1 | 1 | no hit; affine plank conjecture proved elsewhere |
| N142 | with N141 | | | | | | no hit |
| N149 | 3 | 1+4 | 3 | 2 | 1 | 0 | no hit |
| N156 | 2 | 1+4 | 2 | 1 | 1 | 2 | no hit beyond the sheet |
| N159 | 4 | 1+3 | 3 | 3 | 1 | 0 | no hit; second source for (a), d = 3: 2.4 |
| N160 | with N159 | 0+2 | 2 | 0 | 1 | 0 | no hit |
| N161 | 3 | 1+4 | 3 | 1 | 1 | 0 | no hit |
| N162 | 2 | 1+4 | 2 | 1 | 1 | 3 | no hit |
| N165 | 2 | 1+4 | 3 | 1 | 1 | 1 | no hit |
| N186 | 2 | 1+4 | 2 | 1 | 1 | 2 | no hit beyond the sheet |
| N189 | 3 | 1+4 | 3 | 2 | 1 | 0 | **credit lines: 2.2, 2.3** |
| N190 | 3 | 1+4 | 3 | 0 | 1 | 2 | **credit line: 2.3** |
| N191 | 2 | 1+1 | 1 | 1 | 1 | 0 | no hit |
| N193 | 4 | 2+2 | 8 | 2 | 2 | 3 | no hit, also for the new values |
| N207 | 3 | 1+1 | 4 | 2 | 1 | 2 | no hit |
| N210 | 3 | 1+1 | 3 | 1 | 1 | 0 | no hit |
| N213 | 3 | 1+1 | 2 | 0 | 1 | 0 | no hit beyond the sheet |
| N214 | 3 | 1+1 | 4 | 2 | 1 | 2 | no hit; optional citation |
| N215 | 2 | 1+1 | 2 | 0 | 1 | 0 | no hit; optional citation |
| N219 | 1 | 1+1 | 2 | 0 | 1 | 2 | no hit |
| N223 | 3 | 1+1 | 4 | 1 | 1 | 1 | no hit |
| N225 | 3 | 2+3 | 4 | 2 | 1 | 3 | no hit, also for the new theorem |
| N230 | 3 | 1+1 | 3 | 1 | 1 | 3 | **two sentences to correct: 2.1** |
| N233 | 3 | 1+1 | 3 | 1 | 1 | 0 | no hit |
| N234 | 3 | 1+1 | 3 | 1 | 1 | 2 | no hit |
| N235 | 3 | 1+1 | 3 | 1 | 1 | 0 | no hit |

From N193 on, the DataCite queries are combined ones: each joins all alternatives of the problem.

## 6. Sources

- **Zenodo.** My queries to its own search ran from 01:14 to 01:45 PT and had real answers. Because the site refused other requests from this network, all 79 query strings were repeated through DataCite, which also lists removed records. Every "no hit" was confirmed; the only additional records are those of Z. He. After 01:45 PT I made no request to Zenodo.
- **DataCite** also covers figshare, OSF, university repositories and arXiv. Control: the record 25449018 was found.
- **Complete lists, searched locally by patterns for every problem:** all 12,966 arXiv postings of 1 November to 21 December 2026 in twelve categories (the shared file of 2,662 postings contains nothing more; for it I also read all 1,137 titles in classical analysis, complex variables, spectral theory and metric geometry); all 12,417 mathematical deposits on HAL from March to December 2026; the whole Hexagon catalogue (7,799 works; I read the 1,196 titles in analysis, probability, dynamics and differential equations); the aiXiv corpus (17,819 entries); the 734 records with the DOI prefix 10.83295; the 10,342 records of Z. He in DataCite and the 1,985 titles of the same author that are not there (all read), with the short summaries of his texts since 18 December; ten public collections of results in code repositories.
- **Further queries:** Crossref posted content (SSRN, Preprints.org, Research Square, Authorea and others), OSF, figshare, public code repositories, the Stack Exchange sites, and web search for N132, N134, N138, N149, N161, N189–N191, N193, N207, N213, N219, N223, N225, N230 and N233–N235.
- **Not available:** OpenAlex and Semantic Scholar (daily limit), viXra (refuses scripts).
- **Limits.** The texts of 19–22 December by Z. He were searched by title, summary and source paper, not in full. Texts by other authors that appear only on personal pages can be missed.
