Curated by Paata Ivanisvili

# Sweep 5, letter C: priority of today's results and new postings (22 December 2026)

**Final version (18:05 PT).** Start 16:09 PT; stage 1 complete at 16:50 PT. Only Pacific time in this file, except where UTC is written.
Problems: N108–N124, N125–N163, N223, N233, N234; priority search for N112, N113, N148; status of the preprints used for N157, N158, N159, N160, N219.

## 0. Result

- **Two serious hits.** A public collection of proofs that no earlier sweep had seen contains, dated 14 December 2026, complete written proofs of (1) the main theorem of N123 (planar symmetric homothity conjecture for one density) and its O(p)×O(q) version, and (2) the results of N112 and N113 for all large n and for O(p)×O(q). They are older than ours. They are unrefereed.
- **Smaller hits:** a part of our theorem in ℝ³ on N108 (18 December), a special case of our N109 (19 December), Conjecture 2 of Barker and Larman for inner bodies other than a disc (N116, 17 December), and item (1) of our sheet N116 (7 December).
- **Not touched:** N112 in dimensions 5 to 12, N113 in dimensions 3 to 6, the explicit neighbourhoods, bodies of buoyancy in N123, the non-uniqueness in N109, the global theorem of N114, N115, the disc case of N116, N124, and everything in N118, N120, N125–N163, N223, N233, N234. For these the search by content found nothing earlier (Section 4).
- **Later proofs** of our results on N115 and on N166/N228; later related work on N107.
- The preprints used for N157–N160 and N219 are unchanged. Nothing was withdrawn.
- **Stage 2: no hit.** The arXiv listing of 23 December was not yet out at 18:01 PT; the first 399 papers of the announcement were read directly (Section 7).

## 1. The new sources

**[V]** A. Vázquez Velasco, public repository https://github.com/aadrianvv/kiwi-math-slopdrop, created 10 December 2026. Automated assistance disclosed by the author; nothing is refereed. The catalogue on the main branch has 2,235 entries. The branch `dot-research` and a further branch contain about 6,000 texts, among them important ones that are not on the main branch. (My first message said "more than 600 results"; that number was wrong.)

**[M]** A. Kravatskiy, public repository https://github.com/alexlegeartis/MathNotSlop, created 4 December 2026, 682 entries, each with a date of posting; automated assistance disclosed, unrefereed.

**The dates are confirmed.** All times below are times of the push log of the code host. They are set by the server, not by the author, and agree with the commit times to within some seconds. The repository [V] was public before 14 December: the public event archive (GH Archive) has a public push event of it on 11 December, 07:33 UTC, and a snapshot of it was registered with a DOI on 12 December (10.5281/zenodo.25137867; it does not yet contain the texts below).

## 2. Hits that are older than our results

| Problem | Hit (complete written proof, unrefereed) | Ours | Consequence |
|---|---|---|---|
| **N123**, planar | [V], `research/floating-homothety-higher/PLANAR-ALL.md` (164 lines), commit af7a17066, 14 December, **04:03 PT**. *K* convex and centrally symmetric in the plane, *K*_δ homothetic to *K* for one δ < \|K\|/2 ⇒ *K* is an ellipse. No smoothness, no closeness. Not on the main branch. | 21 December, 17:05 PT | The same theorem, seven days earlier. Credit it; take back "new" for the planar theorem on the sheet, in the README and in `paper/flotation-homothety-symmetric`. |
| **N123**, *O(p)×O(q)*, n ≥ 3 | Same folder, `BLOCKS.md`, commit 179835ddf, 14 December, 04:30 PT; also on the main branch. One density, invariance under a product of groups O(d_i) with at most two d_i < 3. | 21 December | More general than ours. Credit it. |
| **N112**, all large n | [V], `research/busemann-petty-fifth/HIGH.md` (on the main branch: `projects/busemann-petty-section-rigidity/FIFTH.md`), commit b856d444f, 14 December, 06:48 PT. Problem 5 for all n ≥ n₀; no smoothness, no closeness. | 22 December, 12:00 PT | Credit it; "new" cannot be said of the statement. |
| **N113**, all large n | [V], `research/busemann-petty-eighth/HIGH.md` (main: `EIGHTH.md`), commit 1c738215a, 14 December, 07:02 PT. Uses the preceding text. | 22 December, 12:32 PT | As above. |
| **N112**, *O(p)×O(q)*, n ≥ 3 | [V], `research/busemann-petty-fifth-two-blocks/PROOF.md` and `MANY-BLOCKS.md`, commits d39f729cd and d24e99054, 14 December, 04:15 and 04:22 PT. The second allows products of groups O(d_i) with at most two d_i < 3. | bodies of revolution in ℝ⁴ and in even dimensions: 10 December; all n ≥ 3 and O(p)×O(q): 21 December | Our result of 10 December is older; the general one is not. Credit it. |
| **N113**, *O(p)×O(q)*, n ≥ 3 | Same folder, `EIGHTH.md`, commit 41c167b86, 14 December, 04:25 PT. | 21 December, 16:13 PT | Credit it. |
| **N109**, special case | [V], `bonnesen-analytic-bodies-of-revolution-joint-rigidity.md`, commit a234d6d45, 19 December, 07:55 PT: two bodies of revolution with parallel axes and real-analytic supports of positive curvature are determined by the two functions, d ≥ 3. | 22 December, 03:36 PT, for one body of revolution against all real-analytic bodies | Ours is more general and contains it. One line of credit. The main result of N109 is not touched. |
| **N108**, part of the theorem in ℝ³ | [V], `weil-second-projection-body-smooth-factor-reduction.md`, commit 116bc1458, 18 December, 09:37 PT: for every d, each solution of Π²K = cK is a linear image of a product of intervals, planar symmetric bodies and C¹ solutions of dimension ≥ 3 whose generating measure has full support. So in ℝ³ every solution that is not C¹ is a prism. | with finitely many atoms: 9–10 December; without a condition on the atoms: 22 December, 02:51 PT | The part "not C¹ ⇒ prism, otherwise full support" is older in [V] (exact comparison: `sweep5_A.md`, Section 5). Only in ours: C¹ solutions that are not strictly convex are excluded, too. Credit it, and add the reduction for d ≥ 4, which our sheet does not have. |
| **N116**, Conjecture 2 for general inner bodies | [V], `barker-larman-ellipsoid-general-inner.md`, commit fa1c02611, 17 December, 12:11 PT: in every dimension n ≥ 2 there are a ball and an ellipsoid of the same volume and centre with equal sections by all supporting hyperplanes of one real-analytic inner body, which is not a ball; all such pairs of ellipsoids are described. (Checked by hand in the plane: for two concentric ellipses of equal area with squared support functions a(u), b(u), the lines at the distance t(u) with t² = ab/(a+b) cut chords of equal length; for ellipses close to each other t is the support function of a convex body.) `yaskin-zhang-many-nested-tangent-section-counterexamples.md`, commit 0bd248d11, 18 December, 15:56 PT: the same with finitely many nested inner bodies. Both say that the disc is not treated. | 22 December, 01:32 PT, for the disc | The question of the source (inner body a disc) stays ours. But the sentence "Conjecture 2 of Barker and Larman is false in the plane" was proved there first, for other inner bodies. Add a line, and say "also when the inner body is a disc". |
| **N116**, item (1) of the sheet | [M], `results/geometry/barker-larman-even-period/solution.md`, commit b85eef11a2, 7 December, 21:03 PT: if two different bodies have equal tangent chords, their tangent maps have the same rotation number, with an even denominator ≥ 4. The same in [V], `barker-larman-poncelet-parity.md`, commit 16ceb71f9, 17 December, 12:05 PT. | 8 December, 12:55 PT | Item (1) already says that it "reproves and slightly extends" Lemma 2 of Barker and Larman. Add [M]. |

I read the statements and the structure of all of these texts. **The planar proof of N123 I also went through step by step (until 17:28 PT) and found no gap.** The steps that I verified: (a) for a symmetric body with K_δ = cK every cut is active, K is strictly convex and C¹, and the cut parallel to a support line at z has the midpoint cz; (b) the shear is chosen so that countably many maxima are differentiable at once, so −FF′/x has the same value at all contact points, and an interior contact point always exists; (c) the comparison of K with its mirror image at a contact point: the difference of the two cap areas is the integral of a non-negative function, so every contact point produces a whole interval of contact points; (d) a longest interval of contact angles is shorter than the union of the intervals that it produces, unless it is the full quadrant. This reading does not replace the two independent checks that are under way.

**What stays ours in N112/N113/N123, as far as we can tell:** N112 for n = 5 to 12 and N113 for n = 3 to 6 (no symmetry assumed); the neighbourhoods with explicit constants; the inequality for the volume product of the intersection body with the factor (log n)^5/n; everything on bodies of buoyancy (planar, every centre, affine images; unconditional bodies in ℝⁿ).

**Also in the folder on floating bodies, of interest for N123 and N124:** `UNIFORM.md` (4fb16175f, 14 December, 03:45 PT): for every n ≥ 2 there is a_n > 0 such that homothety with δ ≤ a_n·\|K\| forces an ellipsoid, for all convex bodies. `SYMMETRIC.md` (256700cf4, 03:39 PT): local rigidity for symmetric bodies, n ≥ 3. `PROOF.md` (9fb352de9, 03:33 PT): for every n ≥ 3 infinitely many smooth non-symmetric bodies, not affinely equivalent, that are homothetic to one of their bodies of flotation. The sheet N123 calls the non-symmetric and higher-dimensional versions open; these texts belong there. K. Roy announced similar higher-dimensional results in two seminar talks (8 October and 19 November 2026; no text found).

## 3. Later or parallel work on results that are ours

| Problem | Text | Ours | Consequence |
|---|---|---|---|
| **N115** | [V], a further branch, `gardnerperim/PROOF.md`, commit 73d887295, 22 December, 09:19 PT: two different, also non-congruent, smooth origin-symmetric convex bodies in ℝ³ with equal perimeters of all central sections (bifurcation from a long body of revolution). | 22 December, 06:42 PT | Later proof (2.5 hours) by the same general method; the text does not mention ours. One line on the sheet and in the paper. |
| **N115**, n ≥ 4 | Same branch, `gardnersections/PROOF.md`, commit b438ad650, 22 December, 12:30 PT: for every n ≥ 4 two different origin-symmetric bodies whose central hyperplane sections have equal mean widths. | listed as open | New partial answer to a question that our sheet leaves open; surface area of the sections for n ≥ 4 stays open. |
| **N114/N115**, near the ball | [V], `gardner-sectional-intrinsic-local-generic.md` (1048912de, 17 December, 10:53 PT) and `gardner-central-section-perimeter-local.md` (a68f11c8c, 17 December, 16:52 PT): in every ℝ^d and for sections of every dimension k, two bodies close to the ball (C² or W^{2,∞}) are determined by the boundary areas, and by any one intrinsic volume, of their central k-sections. | in ℝ³, C² near the ball: 9 December; in ℝⁿ, against a ball, close in the Hausdorff metric only: 22 December | Extends our local result of 9 December to n ≥ 4 and is there older than ours, under a stronger closeness assumption. (A credit line is already on the sheet N114.) |
| **N114**, bodies of revolution, star bodies | [V], `gardner-central-section-perimeters-rough-revolution-global.md` (b0d88d238, 19 December, 09:42 PT): two convex bodies of revolution, no regularity, all dimensions. `gardner-star-section-perimeters/PROOF.md` (4d7bad868, 13 December, 14:05 PT): Lipschitz star bodies, as close to the ball as one likes, with the perimeters of the ball. | bodies of revolution against the ball and non-convex examples: 9 December | Optional line. |
| **N166, N228** | [M], `results/analysis-and-dynamical-systems/nazarov-shapiro-wat-conjecture/`, commit 1917e2d21, 22 December, 04:18 PT: full proof of the conjecture in one variable. | 7–8 December | Later proof by another method. One line. |
| **N107** | [V], `fish-nazarov-ryabogin-zvavitch-intersection-body-global-convex-attractor.md`, commit 8151fc83f, 18 December, 15:06 PT: for convex bodies the normalized iterates converge in fixed coordinates to an ellipsoid and its polar, with the exact rate. | convergence modulo GL(d): 7 December | Sharper than ours; one line. |
| **N109, N110**, near the ball | [V], `bonnesen-local-finite-odd-bandwidth.md`, commit e23c9156d, 18 December, 02:12 PT: near the ball, bodies whose odd support parts have bounded degree are determined by the two functions; so constant data force a ball in this class. All d ≥ 3. | 9 December (classes of bounded degree) | Same kind of result, later; optional line. |

## 4. Search by content (request of 16:09 PT)

All texts of both collections were searched by content, not only by title: 12,369 different files (the two research branches of [V] 6,071, its main branch 3,575 more, an older branch 451 more, [M] 2,272), three passes with different words for every problem, including the names of the sources and of the classical theorems involved. A third public collection (1337isnot1337/solved-conjectures, combinatorics and number theory) was searched by its catalogue: nothing for our list.

| Problem | Result |
|---|---|
| N108 | the reduction in Section 2 (18 December), older than a part of our theorem in ℝ³; also a text on equality in Saroglou's inclusion. |
| **N109** | only the two rigidity texts of Sections 2 and 3. **No text on non-uniqueness in odd dimensions**; [V] lists the three-dimensional question with "local results only". |
| N110 | only the local text of Section 3. |
| N112, N113 | only the texts of Section 2; nothing on small dimensions without symmetry. |
| **N114** | **no text on a general convex body against the ball**; on 22 December, 12:30 PT, [V] still lists this case as open. |
| **N115** | the texts of Section 3; nothing older than ours. |
| **N116** | Section 2. **Nothing for the disc apart from the restriction on rotation numbers**; [M] and [V] both call the even case open. |
| **N118** | nothing on k-intersection bodies. (One text on another strengthening of Busemann's inequality, for the ordinary intersection body and large n.) |
| N120 | nothing. |
| N121 | one text on incentre and circumcentre (c958f0d59, 18 December, 16:09 PT). The sharp constant relative to the diameter is on our sheet; new there is the dependence on the inradius. Optional line. |
| N122 | nothing on volumes of bodies of constant width in dimension ≥ 3. |
| **N123** | Section 2; nothing on bodies of buoyancy. |
| **N124** | **nothing older, and nothing in the plane.** For n ≥ 3 a sequence of examples (Section 2), not a continuum; ours is of 6 December. |
| **N125** | nothing (no bound for zeros of exponential sums in discs). |
| **N127**, N128 | nothing on Λ(p)-sets and log-integrability. |
| N129, N234 | nothing on the sharp constant or on small sets; one one-sided inequality on curves with an unspecified constant (14 December). |
| N130, N131, N134 | nothing. |
| N132, N133, N233 | nothing. |
| N135–N137, N223 | nothing on Lebesgue constants of polygons, convex sets or dilates. |
| N138 | nothing. |
| **N139**, N140–N142 | nothing. |
| **N143–N145** | nothing on the Bang degree or on zeros in quasianalytic classes. |
| **N146, N147** | nothing. |
| **N148** | nothing; no text treats quasianalyticity through best approximation. |
| N149 | nothing. |
| **N150, N151** | nothing on the theorems of Beurling and Malliavin. |
| N152, N153, N155, N156 | nothing. |
| **N157**, N158, **N159, N160** | nothing on radial multipliers, cone multipliers or local smoothing. |
| **N161** | nothing. |
| N162, N163 | nothing on Leja points or interpolation formulas; one text on Fekete points of regular polygons. |

**Answer to the second question** (anything older than ours for N124, N116, N109 non-uniqueness, N114 global theorem): **N124: no. N109, non-uniqueness: no. N114, global theorem in ℝ³: no. N116: not for the disc;** for other inner bodies Conjecture 2 was refuted in [V] on 17 December, five days before ours, and the restriction on rotation numbers is in [M] 16 hours before ours.

## 5. Other negative results, one line per source

- **N112, N113:** arXiv since July 2026 (nine queries); citing works of Alfonseca, Nazarov, Ryabogin and Yaskin (2021): nothing new after arXiv:2605.25666; DataCite (Zenodo and others) since 1 October; Hexagon, 128 new texts since noon; full-text index of a public preprint server; web search; a public notes repository with an earlier text on N112: no change since 18 December.
- **N148:** same sources; nearest texts A. Rainer, arXiv:2606.08183, and A. Kiro, arXiv:2601.06812 (other theorems).
- **N108, N134:** arXiv and DataCite: nothing. (N108 in [V]: Section 2.)
- **Other lists:** for the problems outside my list I compared only the titles of [V] and [M] with key words. That was not enough: letter B found by content an older proof of the main results on N062, and letter A an older answer to a side question of N054 (see `sweep5_B.md` and `sweep5_A.md`). For my own list the search by content of Section 4 counts.
- **Further public collections** (29 of them, file names only; also three public indexes of results with together about 2,500 entries, and a content search over all public code repositories with 26 queries): nothing for my list.

## 6. Status of the preprints used (about 16:14 PT)

| Text | Used for | Status |
|---|---|---|
| arXiv:2611.07085v1 | N157, N158 | unchanged, not withdrawn, unrefereed |
| Hexagon 2612.04146v2 | N157, N159 | unchanged |
| arXiv:2611.30274v2 | N159, N160 | unchanged |
| arXiv:2611.05154v1 | (survey by L. Roncal; named in the rules, not cited on these sheets) | unchanged |
| arXiv:2610.12681v1; Hexagon 2612.04130v2, 2612.02023v1; DOI 10.83295/ty8r-9mmj | N157–N160, N219 | unchanged |
| manuscript of 25 October 2026 behind N158 | N158 and what follows from it | still unrefereed; no criticism, error or withdrawal found. Its Theorem A.1 was proved independently by Ma and Zhu (arXiv:2611.03214). |

**A second source for one input of N157, N159 and N160 (new, optional).** D. Goel, *Critical reverse square functions and Knapp-boundary Fourier restriction proven for positively curved hypersurfaces and cones*, version 3 of 22 December 2026 (first version 20 December), DOI 10.5281/zenodo.25523307, 18 pages, not refereed, automated assistance disclosed by the author. Theorem 1.1 (read in the source file, not checked): the reverse square function estimate with an arbitrarily small power loss, for all exponents up to 2n/(n−1), for every smooth cone over ℝⁿ with positive transverse curvature, n ≥ 2. For the round cone this is the estimate that our sheets take from F. Temur, arXiv:2611.07085, Theorem 1. The new text also uses Theorem A.1 of the manuscript behind N158, so it removes the dependence on Temur's text only, not the dependence on that manuscript. No bound at the critical index for the cone multiplier, so N159(b) and N219 are not touched.

## 7. Stage 2: new postings (17:00 to 18:05 PT)

**The arXiv listing of 23 December is late.** It was due at 17:00 PT. At 18:01 PT all listing pages (math.CA, math.MG and the others) still showed 22 December; replacements could therefore not be checked. The new papers appear one after another under their numbers, so I read them directly: 399 abstracts, arXiv:2612.35736 to 2612.36162, of which 132 are in mathematics, information theory or theoretical computer science. The remaining part of the announcement (probably more than half) was not yet public.

| Source | Result for N108–N163, N223, N233, N234 |
|---|---|
| arXiv, new papers 2612.35736–2612.36162 (titles and abstracts) | nothing. Nearest: arXiv:2612.35941 (J. Iosevich, effective rank of Hankel matrices), arXiv:2612.35959 (radial projections in higher dimensions). |
| arXiv, listing of 22 December (1,175 entries in the eleven categories, with 388 replacements) | nothing new. The papers on these problems are on file (arXiv:2612.31613, 2612.32525, 2612.32832). |
| Zenodo and other repositories through DataCite, records from 21 December, 00:00 UTC, to 22 December, 17:55 PT (about 1,150 records) | nothing. Looked at more closely: D. Goel, DOI 10.5281/zenodo.25535996 (tilings at level zero and uniform density; not the question of N161), and DOI 10.5281/zenodo.25523307 (Section 6). |
| Hexagon, 170 texts since noon, last look 16:56 PT | nothing. |

**Addition by the coordinator:**
- 22 December 2026, evening (after the listing did not appear at its usual time): the new papers arXiv:2612.36163 to 2612.36497 were opened one by one; all titles in mathematics were read, and all abstracts were searched for the key words of all problems. One hit: arXiv:2612.36345 (S. Heilman, P. Ivanisvili, the counterexamples for 1 < p < 2 in N213); it is recorded there, and the status does not change. The later papers of the listing of 23 December were not read.

- 28 December 2026, 13:07 PT: **both remaining parts are done.** (a) New papers: the listings of 23, 24 and 25 December are complete, up to arXiv:2612.41451 (1,918 papers in the categories that we follow; titles and abstracts). The papers that touch a problem of the collection are on the sheets; list in `LOG.md`, entries of 28 December. (b) New versions: all 1,195 arXiv numbers cited in the sheets, the papers and `problems.yaml` were looked up. Four cited texts have a version after 22 December, and none of them changes a statement that we use: arXiv:2611.25345v2 (typographical), arXiv:2612.32143v2 (same main results, N028), arXiv:2612.30263v2 (cited without a numbered statement), arXiv:2612.03970v2 (N138, N223; Theorem 3.15 unchanged). No cited text was newly withdrawn.

## 8. Bibliography entries, ready for use

All texts are research drafts, not refereed; automated assistance is disclosed by the authors. Dates and times are Pacific time (server time of the push). The addresses contain the commit and were tested.

```latex
% N107
\bibitem[Vaz26a]{Vaz26a} A.~V\'azquez Velasco, \emph{Global convergence of the normalized intersection-body iteration on symmetric convex bodies}, research draft (not refereed), 18~December 2026, 15:06~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/8151fc83fc/research/major-open-problems-2026-12-16/geometry/fish-nazarov-ryabogin-zvavitch-intersection-body-global-convex-attractor.md}.
% N108
\bibitem[Vaz26b]{Vaz26b} A.~V\'azquez Velasco, \emph{Second projection bodies: reduction to full-support smooth factors}, research draft (not refereed), 18~December 2026, 09:37~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/116bc1458d/research/major-open-problems-2026-12-16/geometry/weil-second-projection-body-smooth-factor-reduction.md}.
% N109
\bibitem[Vaz26c]{Vaz26c} A.~V\'azquez Velasco, \emph{Bonnesen joint rigidity for analytic bodies of revolution}, research draft (not refereed), 19~December 2026, 07:55~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/a234d6d45e/research/major-open-problems-2026-12-16/geometry/bonnesen-analytic-bodies-of-revolution-joint-rigidity.md}.
% N109, N110 (optional)
\bibitem[Vaz26d]{Vaz26d} A.~V\'azquez Velasco, \emph{Bonnesen's section--projection questions: local joint rigidity at finite odd bandwidth}, research draft (not refereed), 18~December 2026, 02:12~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/e23c9156df/research/major-open-problems-2026-12-16/geometry/bonnesen-local-finite-odd-bandwidth.md}.
% N112
\bibitem[Vaz26e]{Vaz26e} A.~V\'azquez Velasco, \emph{The fifth Busemann--Petty problem in sufficiently large dimension}, research draft (not refereed), 14~December 2026, 06:48~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/b856d444f6/research/busemann-petty-fifth/HIGH.md}.
\bibitem[Vaz26f]{Vaz26f} A.~V\'azquez Velasco, \emph{The fifth Busemann--Petty problem for two orthogonal blocks}, research draft (not refereed), 14~December 2026, 04:15~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/d39f729cd7/research/busemann-petty-fifth-two-blocks/PROOF.md}.
\bibitem[Vaz26g]{Vaz26g} A.~V\'azquez Velasco, \emph{The fifth Busemann--Petty problem with many orthogonal blocks}, research draft (not refereed), 14~December 2026, 04:22~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/d24e990543/research/busemann-petty-fifth-two-blocks/MANY-BLOCKS.md}.
% N113
\bibitem[Vaz26h]{Vaz26h} A.~V\'azquez Velasco, \emph{The eighth Busemann--Petty problem in sufficiently large dimension}, research draft (not refereed), 14~December 2026, 07:02~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/1c738215a3/research/busemann-petty-eighth/HIGH.md}.
\bibitem[Vaz26i]{Vaz26i} A.~V\'azquez Velasco, \emph{The eighth Busemann--Petty problem with orthogonal block symmetry}, research draft (not refereed), 14~December 2026, 04:25~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/41c167b863/research/busemann-petty-fifth-two-blocks/EIGHTH.md}.
% N114
\bibitem[Vaz26j]{Vaz26j} A.~V\'azquez Velasco, \emph{Global recovery of rough convex bodies of revolution from central-section surface areas}, research draft (not refereed), 19~December 2026, 09:42~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/b0d88d238d/research/major-open-problems-2026-12-16/geometry/gardner-central-section-perimeters-rough-revolution-global.md}.
\bibitem[Vaz26k]{Vaz26k} A.~V\'azquez Velasco, \emph{Symmetric smooth star bodies with identical central-section perimeters}, research draft (not refereed), 13~December 2026, 14:05~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4d7bad8686/research/gardner-star-section-perimeters/PROOF.md}.
% N114, N115
\bibitem[Vaz26l]{Vaz26l} A.~V\'azquez Velasco, \emph{Local and generic determination by intrinsic volumes of central sections}, research draft (not refereed), 17~December 2026, 10:53~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/1048912de4/research/major-open-problems-2026-12-16/geometry/gardner-sectional-intrinsic-local-generic.md}.
% N115
\bibitem[Vaz26m]{Vaz26m} A.~V\'azquez Velasco, \emph{Two different origin-symmetric convex bodies in $\mathbb R^3$ with equal perimeters of all central sections}, research draft (not refereed), 22~December 2026, 09:19~PT, file \texttt{gardnerperim/PROOF.md} of the commit \url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/73d8872955}.
\bibitem[Vaz26n]{Vaz26n} A.~V\'azquez Velasco, \emph{Different origin-symmetric convex bodies in $\mathbb R^n$ $(n\ge4)$ whose central hyperplane sections all have equal mean width}, research draft (not refereed), 22~December 2026, 12:30~PT, file \texttt{gardnersections/PROOF.md} of the commit \url{https://github.com/aadrianvv/kiwi-math-slopdrop/commit/b438ad6507}.
% N116
\bibitem[Vaz26o]{Vaz26o} A.~V\'azquez Velasco, \emph{Equal-volume ellipsoid counterexamples to Barker--Larman with a general inner body}, research draft (not refereed), 17~December 2026, 12:11~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/fa1c026113/research/major-open-problems-2026-12-16/geometry/barker-larman-ellipsoid-general-inner.md}.
\bibitem[Vaz26p]{Vaz26p} A.~V\'azquez Velasco, \emph{Arbitrarily many nested inner bodies do not determine an outer body}, research draft (not refereed), 18~December 2026, 15:56~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/0bd248d11e/research/major-open-problems-2026-12-16/geometry/yaskin-zhang-many-nested-tangent-section-counterexamples.md}.
\bibitem[Kra26a]{Kra26a} A.~Kravatskiy, \emph{Even-period reduction for the planar Barker--Larman problem}, note (not refereed), dated 8~December 2026, posted 7~December 2026, 21:03~PT, \url{https://github.com/alexlegeartis/MathNotSlop/blob/b85eef11a2/results/geometry/barker-larman-even-period/solution.md}.
% N123
\bibitem[Vaz26q]{Vaz26q} A.~V\'azquez Velasco, \emph{Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse}, research draft (not refereed), 14~December 2026, 04:03~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e/research/floating-homothety-higher/PLANAR-ALL.md}.
\bibitem[Vaz26r]{Vaz26r} A.~V\'azquez Velasco, \emph{All-scale rigidity for homothetic floating bodies with orthogonal block symmetry}, research draft (not refereed), 14~December 2026, 04:30~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/179835ddf7/research/floating-homothety-higher/BLOCKS.md}.
\bibitem[Vaz26s]{Vaz26s} A.~V\'azquez Velasco, \emph{A dimension-only small-density threshold for homothetic floating bodies}, research draft (not refereed), 14~December 2026, 03:45~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4fb16175f9/research/floating-homothety-higher/UNIFORM.md}.
% N123, N124
\bibitem[Vaz26t]{Vaz26t} A.~V\'azquez Velasco, \emph{Homothetic convex floating bodies in every dimension $n\ge3$: smooth nonsymmetric counterexamples}, research draft (not refereed), 14~December 2026, 03:33~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/9fb352de9b/research/floating-homothety-higher/PROOF.md}.
% N166, N228
\bibitem[Kra26b]{Kra26b} A.~Kravatskiy, \emph{The Nazarov--Shapiro conjecture on weak asymptotic Toeplitzness (2005)}, note (not refereed), 22~December 2026, 04:18~PT, \url{https://github.com/alexlegeartis/MathNotSlop/blob/1917e2d21d/results/analysis-and-dynamical-systems/nazarov-shapiro-wat-conjecture/proof.md}.
```

Files of this sweep: `/tmp/s5c/` (nothing stored in the repository).
