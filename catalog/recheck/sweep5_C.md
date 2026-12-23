Curated by Paata Ivanisvili

# Sweep 5, letter C: priority of today's results and new postings (22 December 2026)

**First version (stage 1).** Start 16:09 PT. Only Pacific time in this file, except where UTC is written.
Problems: N108–N124, N125–N163, N223, N233, N234; priority search for N112, N113, N148; status of the preprints used for N157, N158, N159, N160, N219.

## 0. Result

- **Two serious hits.** In a public collection of proofs that no earlier sweep had seen, dated 14 December 2026, are complete written proofs of (1) the main theorem of N123 (planar symmetric homothety conjecture for one density) and its O(p)×O(q) version, and (2) the results of N112 and N113 for all large n and for O(p)×O(q). They are older than ours. They are unrefereed, and we have not checked them.
- **Not touched:** N112 in dimensions 5 to 12, N113 in dimensions 3 to 6, the explicit neighbourhoods, the results on bodies of buoyancy in N123. For these no earlier or simultaneous proof was found, and none for N148.
- **Later independent proofs** of our results on N115 and on N166/N228; later related work on N107, N108.
- The preprints used for N157–N160 and N219 are unchanged. Nothing was withdrawn.

## 1. The new source

**[V]** A. Vázquez, public repository https://github.com/aadrianvv/kiwi-math-slopdrop, created 10 December 2026. Automated assistance disclosed by the author; nothing is refereed. The catalogue on the main branch has 2,235 entries. The branches `dot-research` and `opus-research` contain about 6,000 texts, among them important ones that are not on the main branch. (My first message said "more than 600 results"; that number was wrong.)

**Dates.** The times below are those of the push log of the code host (they are set by the server, not by the author) and agree with the commit times to within some seconds. What I cannot prove is that the repository was already visible to the public on 14 December: it is public now, the public event list of the host begins on 18 December, and the public archive of such events (GH Archive) contains at present only a small sample, without this repository in the hours that I looked at.

**[M]** Public repository https://github.com/alexlegeartis/MathNotSlop, created 4 December 2026, 682 entries, each with a date of posting; automated assistance disclosed, unrefereed.

## 2. Serious hits

| Problem | Hit (complete written proof, unrefereed) | Ours | Consequence |
|---|---|---|---|
| **N123**, planar | [V], branch `dot-research`, `research/floating-homothety-higher/PLANAR-ALL.md` (164 lines), commit af7a17066, pushed 14 December, 12:03:18 UTC = **04:03 PT**. *K* convex and centrally symmetric in the plane, *K*_δ homothetic to *K* for one δ < \|K\|/2 ⇒ *K* is an ellipse. No smoothness, no closeness. Not on the main branch. | 21 December, 17:05 PT | The same theorem, seven days earlier. Credit it; take back "new" for the planar theorem on the sheet, in the README and in `paper/flotation-homothety-symmetric`. |
| **N123**, *O(p)×O(q)*, n ≥ 3 | Same folder, `BLOCKS.md`, commit 179835ddf, pushed 14 December, 12:30:27 UTC = 04:30 PT; also on the main branch. One density, invariance under a product of groups O(d_i) with at most two d_i < 3. | 21 December | More general than ours. Credit it. |
| **N112**, all large n | [V], `research/busemann-petty-fifth/HIGH.md` (on the main branch: `projects/busemann-petty-section-rigidity/FIFTH.md`), commit b856d444f, pushed 14 December, 14:48 UTC = 06:48 PT. Problem 5 for all n ≥ n₀; no smoothness, no closeness. | 22 December, 12:00 PT | Credit it; "new" cannot be said of the statement. |
| **N113**, all large n | [V], `research/busemann-petty-eighth/HIGH.md` (main: `EIGHTH.md`), commit 1c738215a, pushed 14 December, 15:02 UTC = 07:02 PT. Uses the preceding text. | 22 December, 12:32 PT | As above. |
| **N112**, *O(p)×O(q)*, n ≥ 3 | [V], `research/busemann-petty-fifth-two-blocks/PROOF.md` and `MANY-BLOCKS.md`, commits d39f729cd and d24e99054, pushed 14 December, 04:15 and 04:22 PT. The second allows products of groups O(d_i) with at most two d_i < 3. | bodies of revolution in ℝ⁴ and in even dimensions: 10 December; all n ≥ 3 and O(p)×O(q): 21 December | Our result of 10 December is older; the general one is not. Credit it. |
| **N113**, *O(p)×O(q)*, n ≥ 3 | Same folder, `EIGHTH.md`, commit 41c167b86, pushed 14 December, 04:25 PT. | 21 December, 16:13 PT | Credit it. |
| **N109**, special case | [V], `research/major-open-problems-2026-12-16/geometry/bonnesen-analytic-bodies-of-revolution-joint-rigidity.md`, commit a234d6d45, 19 December, 07:55 PT: two bodies of revolution with parallel axes and real-analytic supports of positive curvature are determined by the two functions, d ≥ 3. | 22 December, 03:36 PT, for one body of revolution against all real-analytic bodies | Ours is more general and contains it. One line of credit. The main result of N109 (non-uniqueness in odd dimensions) is not touched. |

I read the statements and the structure of all of these texts, and the planar proof of N123 once from beginning to end; I saw no gap, but that is not a check. Two independent readers should check the texts behind N123, N112 and N113 before the final wording is fixed.

**What stays ours in N112/N113/N123, as far as we can tell:** N112 for n = 5 to 12 and N113 for n = 3 to 6 (no symmetry assumed); the neighbourhoods with explicit constants; the inequality for the volume product of the intersection body with the factor (log n)^5/n; everything on bodies of buoyancy (planar, every centre, affine images; unconditional bodies in ℝⁿ).

**Also in that folder, of interest for N123 and N124:** `UNIFORM.md` (4fb16175f, 14 December, 03:45 PT): for every n ≥ 2 there is a_n > 0 such that homothety with δ ≤ a_n·\|K\| forces an ellipsoid, for all convex bodies. `SYMMETRIC.md`: local rigidity for symmetric bodies, n ≥ 3. `PROOF.md` (9fb352de9): for every n ≥ 3 infinitely many smooth non-symmetric bodies, not affinely equivalent, that are homothetic to one of their bodies of flotation. The sheet N123 calls the non-symmetric and higher-dimensional versions open; these texts belong there. K. Roy announced similar higher-dimensional results in two seminar talks (8 October and 19 November 2026; no text found).

## 3. Later or parallel work on results that are ours

| Problem | Text | Ours | Consequence |
|---|---|---|---|
| **N115** | [V], branch `opus-research`, `research/opus-research/gardnerperim/PROOF.md`, commit 73d887295, 22 December, 09:19 PT: two different, also non-congruent, smooth origin-symmetric convex bodies in ℝ³ with equal perimeters of all central sections (bifurcation from a long body of revolution). | 22 December, 06:42 PT | Independent proof, 2.5 hours later. One line on the sheet and in the paper. |
| **N115**, n ≥ 4 | Same branch, `gardnersections/PROOF.md`, commit b438ad650, 22 December, 12:30 PT: for every n ≥ 4 two different origin-symmetric bodies whose central hyperplane sections have equal mean widths. | listed as open | New partial answer to a question that our sheet leaves open; surface area of the sections for n ≥ 4 stays open. |
| **N114/N115**, near the ball | [V], `gardner-central-section-perimeter-local.md` and two companions, 17–18 December: in every ℝ^d and for sections of every dimension k, two bodies that are W^{2,∞}-close to the ball are determined by the boundary areas of their central k-sections. `gardner-star-section-perimeters/PROOF.md`: star bodies (Lipschitz, as close to the ball as one likes) with the perimeters of the ball. | rigidity in C² near the ball: 9 December | Extends our local result; optional line. |
| **N166, N228** | [M], `results/analysis-and-dynamical-systems/nazarov-shapiro-wat-conjecture/`, 22 December, 04:18 PT: full proof of the conjecture in one variable. | 7–8 December | Later independent proof. One line. |
| **N108** | [V], `weil-second-projection-body-smooth-factor-reduction.md`, commit 116bc1458, 18 December, 09:37 PT: for every d, each solution of Π²K = cK is a linear image of a product of intervals, planar symmetric bodies and C¹ solutions of dimension ≥ 3 whose generating measure has full support. | ℝ³: 9 December and later | In ℝ³ this is our alternative (ours adds strict convexity and more). For d ≥ 4 it is a reduction that our sheet does not have; add it. |
| **N107** | [V], `fish-nazarov-ryabogin-zvavitch-intersection-body-global-convex-attractor.md`, commit 8151fc83f, 18 December, 15:06 PT: for convex bodies the normalized iterates converge in fixed coordinates to an ellipsoid and its polar, with the exact rate. | convergence modulo GL(d): 7 December | Sharper than ours; one line. |

**Compared and not relevant for our results:** [V] and [M] on the planar Barker–Larman problem (N116; 17 and 8 December: restrictions on counterexamples, contained in item (1) of our sheet; no counterexample); Questions 4, 5, 6, 15, 16 and 17 of Ryabogin, Yaskin and Zvavitch (N109, N110); incentre and circumcentre (N121; the constant is on our sheet); norms of uncentred maximal functions in high dimension (N024, N029; upper bounds, another question); a one-sided Turán inequality on curves (N129, N234); a bounded orthonormal system of Olevskii type (N187); Problems 2, 3, 4, 6, 7 and 10 of Busemann and Petty. I compared all titles of both collections with key words for all problems of the catalogue, not only for my list.

## 4. Negative results, one line per source

- **N112, N113:** arXiv since July 2026 (nine queries); citing works of Alfonseca, Nazarov, Ryabogin and Yaskin (2021): nothing new after arXiv:2605.25666; DataCite (Zenodo and others) since 1 October; Hexagon, 128 new texts since noon; full-text index of a public preprint server; web search; a public notes repository with an earlier text on N112: no change since 18 December.
- **N148:** same sources; nearest texts A. Rainer, arXiv:2606.08183, and A. Kiro, arXiv:2601.06812 (other theorems).
- **N108, N134:** arXiv and DataCite: nothing apart from Section 3.

## 5. Status of the preprints used (about 16:14 PT)

| Text | Used for | Status |
|---|---|---|
| arXiv:2611.07085v1 | N157, N158 | unchanged, not withdrawn, unrefereed |
| Hexagon 2612.04146v2 | N157, N159 | unchanged |
| arXiv:2611.30274v2 | N159, N160 | unchanged |
| arXiv:2611.05154v1 | (survey by L. Roncal; named in the rules, not cited on these sheets) | unchanged |
| arXiv:2610.12681v1; Hexagon 2612.04130v2, 2612.02023v1; DOI 10.83295/ty8r-9mmj | N157–N160, N219 | unchanged |
| manuscript of 25 October 2026 behind N158 | N158 and what follows from it | still unrefereed; no criticism, error or withdrawal found. Its Theorem A.1 was proved independently by Ma and Zhu (arXiv:2611.03214). |

## 6. Stage 2

New arXiv listing of 23 December: from 17:05 PT.

Files of this sweep: `/tmp/s5c/` (nothing stored in the repository).
