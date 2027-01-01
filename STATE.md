# STATE (resume point for a follow-up run)

## FOURTH RUN (48 hours, Tue 2026-12-29 07:20 PT to Thu 2026-12-31 07:20 PT) - final state, read this first
Written on 31 December 2026, 06:35 PT. The details are in the paragraph “FOURTH RUN” of the next section, in PROGRESS.md (section "Fourth run") and in `catalog/recheck/LOG.md`.

- **Counts** (237 problems; solved here / partial / solved in the literature / open). Start of the run (858442b31): 96 / 62 / 79 / 0. After pull request #9 (8abd88bf7, merged by the owner on 30 December, 15:32 PT): 114 / 41 / 82 / 0. Now, on branch `cursor/nazarov-48h-hunt-3ca5`, pull request #10 (https://github.com/paatai/nazarov-problems/pull/10): 108 (91 solved, 17 disproved) / 47 / 82 / 0.
- **Disks changed since the start (15).** Solved here: N019, N034, N053, N055, N082, N104, N133, N134, N162 (answer no), N233, N234. Disproved here: N138. Solved in the literature: N033, N112, N113. N013, N028, N058, N084, N105 and N149 are solved in #9 and partial again in #10. N054 is partial: for some hours it was solved on the branch; the owner's side set it back twice (30 December, 10:21 PT, and 31 December, 06:28 PT).
- **Rule for a green disk** (reviews of 30 and 31 December): everything that the sheet and the catalogue name must be covered; an earlier objection must be removed by a theorem, not outvoted; a label that itself lists an open case is partial; the theorems should be in an audited paper; in doubt partial. New votes of readers do not replace a theorem.
- **Added to solved problems on the last morning, no label changed:** N179, part (b): the log γ in the delay can be removed. N211: for every non-degenerate law of the weights the theorems hold if and only if the law has an atom and an exponential upper moment; without the exponential rate an atom and ∫P(ω₀ > s)^{1/d}ds < ∞ are enough (for example a moment of order larger than d). N095: for tame ensembles in general exponential concentration is false; the two ensembles of the source are settled as before. The proofs are on the sheets and in `targets/`, not in a paper.
- **Papers that are missing:** Theorem 3 of the sheet N054 (`targets/cauchy-transform-zero-10`, `-11`) and a part of Theorem 4 (g) (`-12`, `constructor_B_components.md`); the additions to N179, N095 and N211.
- **Decisions that wait for the owner:** N104 (Brunn–Minkowski could replace the hypothesis in one step of the proof); the older green disks N029, N031, N127 and N214, for which two readers lean to partial (list of all 96: `catalog/recheck/strict_1231_older_disks.md`).
- **Nearest to a full solution.** N054: one case with atoms (at least two ends, some, but only finitely many, not isolated). N131: all measurable sets are reduced to finite unions of intervals; for two unions with at least three components each one inequality for the largest eigenvalue is missing (sheet N131, `targets/abn-exponent-7` and `-8`). N213: the cube for fixed p > 2, which is the same question as for all product spaces. N041, N045, N050: dimensions from 63 on (integer orders: from 65 on). N047, N052: s > 1.4012.
- **After the run** (31 December, until 22:15 PT; no label and no count changed): the paper `abn-exponent-near-interval` (N131); final versions of 20 reports of checkers, the complete proof of the first blind reader for N051 and N052, part L of `targets/abn-exponent-8`, missing test programs, several notes in records, one corrected reference on the sheet N054, an earlier checked text on N129 (`targets/turan-sharp-constant`), programs and outputs that the texts name, later readers named in nine records and, after a second search, later paper audits in 19 records, eight corrected theorem numbers in references of the papers `dilation-lifting` and `reflectionless-growth-all-radii`, dated notes on questions that are answered by now in the papers `homogeneous-kernels-wolff-energy`, `centers-mean-width`, `lpp-weights` (N211), `sqg-gradient-growth` (N165) and, in part, `matrix-two-weight-cauchy` (N013), five corrections of authors and readers in records of N131, N129 and N028, one of them a missing condition in an auxiliary theorem of `targets/abn-exponent-7`, notes on the form of condition (P) in old statement files on N054 (`targets/cauchy-transform-zero-8`, `-9` and `-10`), one more exception in the checks of Theorem 2 on the sheet N054: that almost no orbit is closed has no blind reconstruction, one number in a numerical remark in the paper `reflectionless-middle-range`, two additions to the record `targets/abn-exponent-4` and the sheet N131 on what blind readers used, a list of the same kind in the record `targets/two-weight-all-exponents`, with three corrected sentences on the sheet N017, one corrected sentence on the sheet N131 on the second proof for two intervals, a note in the record `targets/abn-exponent-4` on a program for numerical tests that made too few iterations, a correction of one formula in a blind report on N162 in the record `targets/leja-general-3`, a note on an article that an audit report names for N130 (`catalog/openness/E1_uncertainty.md`), a note in the record `targets/abn-exponent-6` on the numerical margins of an open inequality, a correction on the sheet N131 and in the record `targets/abn-exponent-8` on the numerical evidence for the symmetry of optimal pairs, corrected numbers in a remark of the record `targets/heat-smoothing-11` on N213, a second correction on the sheet N131 and in the record `targets/abn-exponent-8`: that each set is optimal for the other one does not give symmetry (numerical examples), and a condition on level sets that part L proposes is false for some pairs, a note in the same record that a slope bound in part L is false for general pairs, by a pair that the sheet already had, a correction on N053: a positive lower density almost everywhere, which the sheet, the label and the paper called an open case, seems to be enough, by a known lemma (remark, not audited), and three cosmetic corrections on the sheet N211 (`catalog/recheck/LOG.md`, last twenty-six entries).
- **Nothing is running.** Do not start new work on N132, N189, N190, N191 and N203 without a decision of the owner (reason: final report of 31 December).
- **Papers:** 314, all final; `paper.pdf` was built at 05:31 PT on 31 December and contains 313 of them, not `abn-exponent-near-interval` (N131), which was added at 11:12 PT. Small later changes in 26 other papers (dated notes on later results, corrected references) are only in the PDF files of these papers.

## THIRD RUN (24 hours from Mon 2026-12-21 19:00 PT)
Owner directive (2026-12-21 19:00 PT): keep working on the hunt for the next 24 hours, until about 19:00 PT on Tuesday, December 22, 2026; same rules as before; continue from pull request #3 on branch
`cursor/nazarov-hunt-final-6ceb`; do not merge; intermediate progress stays private, one final report at the end with the updated counts and what changed since the report of 2026-12-21 19:00 PT
(baseline: 57 solved here (45 solved, 12 disproved), 85 partial, 46 solved in the literature, 49 open; commit 9538e028).
Where things are: log in PROGRESS.md, section "Third run"; second literature sweep `catalog/recheck/sweep2_*.md` (rules `catalog/recheck/INSTRUCTIONS_2.md`), second checks `catalog/recheck/second_check_*.md`
(rules `catalog/recheck/INSTRUCTIONS_second_check.md`); constructors work by `targets/EIGHTEENTH_PASS_BRIEF.md`. Each target folder has `constructor_A.md`, `MAIN_READY.txt`, `blind_statements_A.md`, `blind_reconstruction_A.md`, `audit_hostile_A.md`,
and `AUDIT.md` once both checks have passed.

After the final report (sent at 18:59 PT on 2026-12-22) only a clean-up was done: missing credits, corrected records and dated notes in our own papers, sheets and target folders, no change of a status, count, theorem or proof; list in `catalog/recheck/LOG.md`, all entries from 19:41 PT on. `paper.pdf` was built at 13:48 PT on 2026-12-28 (203 papers, 4301 pages) and again at 05:31 PT on 2026-12-31 (313 papers, 6646 pages; commit 8c8dbc2e9); it has the current versions of all papers, with the same acknowledgment sentence in each. README, REPORT, CATALOG, OPEN_STATUS and the preface of `paper.pdf` now say that all checks of this project were made by automated readers, and so do all sheets. `main` shows the 78 yellow disks since 22:27 PT (pull request #4, https://github.com/paatai/nazarov-problems/pull/4, commit 40519bae8); after that `main` was merged into this branch, without a change of any file here. On 23 December at 05:23 PT the owner merged pull request #5 (https://github.com/paatai/nazarov-problems/pull/5, commit 06cf55b94), which brought the statement about automated readers to `main`; on 28 December `main` was merged into this branch again, also without a change of any file. On 28 December at 13:11 PT the owner merged pull request #3 (commit 7e2e1666b), so `main` contains the whole third run. Later work (preprints of 22 to 24 December 2026, credits and corrections) is on the branch `cursor/new-preprints-december-6ceb`, in a new pull request into `main`. The run is over; no mathematical work is pending.

FOURTH RUN (48 hours, Tue 2026-12-29 07:20 PT to Thu 2026-12-31 07:20 PT), branch `cursor/nazarov-48h-hunt-3ca5`, constructors work by `targets/NINETEENTH_PASS_BRIEF.md`; log in PROGRESS.md, section "Fourth run". State on 31 December 2026, 06:30 PT: 237 problems: 108 solved here (91 solved, 17 disproved), 47 partial, 82 solved in the literature, 0 open. Changes since 28 December: N019 (status panel `panel_10.md` to `panel_12.md`), N134, N234, N233, N034, N082, N133 and N053 from partial to solved here, N055 and N162 (answer no) from partial to solved here by new theorems and a judgement of three readers each on the label (`panel_N055_G.md` to `panel_N055_I.md`, `panel_N162_A.md` to `panel_N162_C.md`), N138 from partial to disproved here (see the sixteen paragraphs after the paragraph “In progress”); N013, N028, N058, N084, N105 and N149 were labelled solved here from 29 to 31 December and are partial again (05:27 PT for N028, N084, N105 and N149, 05:33 PT for N058, 05:50 PT for N013), after a second reading with the stricter rule of 30 December (see the paragraph “Strict re-reading” and the paragraphs on these problems; no theorem became weaker); N104 and N054 were labelled solved for some hours on 30 December and were set back to partial at 10:26 PT, by the review of pull request #9 (see the paragraph “Fixed decisions” and the two paragraphs after it); N104 is solved here since 12:21 PT by a new theorem that removes the reason of the review (three votes, `panel_N104_v4_A.md` to `panel_N104_v4_C.md`); N054 was solved here, as an open-ended question, from 22:17 PT on 30 December to 06:30 PT on 31 December, and is partial again by a decision on pull request #10 (one case with atoms is open; Theorem 3 and a part of Theorem 4 (g) have no audited paper). Proved for all finite measures, positive or complex, are: an exact parametrization without atoms (Theorem 2), with atoms the same up to one equation at every atom, a criterion for these equations if all ends are isolated (Theorem 4), and in general no Borel condition (Theorem 3); the limits belong to the label (sixth round: six of six votes for solved, `catalog/recheck/panel_N054_v6_A.md` to `_C.md`, `_G.md` to `_I.md`); N033 (L. Eriksson, working paper of 26 December 2026), N113 (S. Shao, arXiv:2612.41857, 24 December 2026) and N112 (S. Shao, arXiv:2612.41854, 25 December 2026; one constant repaired, computer-assisted part done again by this project) from partial to solved in the literature. New partial results of 29 December, without a change of a label or count; each passed a hostile audit and a blind reconstruction (statements with fewer checks are marked on the sheets), and all are entered in `problems.yaml`, `catalog/openness/` and `catalog/recheck/LOG.md`: `targets/centres-revolution-positivity` (N121, N100, N084): sharp constants for the Steiner point against the centroid and the circumcentre, Lin's boundary conjecture for Lipschitz domains of revolution, and a better lower bound for the positivity set of eigenfunctions for smooth metrics. `targets/riesz-reflectionless-additions` (N047, N055, N060, N054): the maximum principle for s = 1 in every dimension, growth of reflectionless measures along a sequence of radii (for 2 < s ≤ 8, and for all s > 2 if d ≤ 22), measures with a continuous field, solutions with atoms. `targets/centres-planar-table`, `targets/centres-table-complete` and `targets/centres-all-dimensions` (N121; 30 December): sharp constants for the distances between the centroid, the boundary centroid, the Steiner point, the incentre and the circumcentre of a convex body; the table is complete in the plane (ten pairs, four sizes), and for d ≥ 3 it is complete for the directional width and, except for two pairs, for the mean width; the largest distance of the Steiner point from a point of the body in every dimension, which confirms a conjecture of S. Durocher (2006) for d = 3; with `targets/centres-steiner-incentre-all-dimensions` the pair of the Steiner point and the incentre is complete for all four sizes in every dimension, and with `targets/centres-boundary-circumcentre` the constants of the boundary centroid and the circumcentre for the circumradius and the diameter are known up to lower order terms; relative to the mean width this pair is settled for all d ≥ 7 (d ≥ 8: 08:43 PT; d = 7: 12:05 PT, computer-assisted). For the Steiner point and the circumcentre the best constant relative to the circumradius increases strictly with the dimension and is attained. With `targets/centres-diameter-circumcentre` the sharp constant relative to the diameter is known, in every dimension, for the component of the distance between the centroid and the circumcentre that is orthogonal to the contact points; the best constant for the whole distance is at most 1.05 times this value for every d ≥ 4 (12:05 PT; with certificates in exact arithmetic for d ≤ 48), and its exact value is open. For d = 4 the bound (c_4/2)·diam K is proved if o is in the convex hull of at most three contact points (Part 4, computer-assisted; both checks are finished, on the sheet since 17:57 PT); for bodies that need four or five contact points it is open whether c_4/2 is the constant. For the Steiner point against the two centroids, relative to the diameter and the circumradius, thin cones are not extremal in high dimensions. Open are entries for d ≥ 3 only: 10 of 40 for d = 3 and d ≥ 7, 11 for 4 ≤ d ≤ 6, all with bounds. Paper on high dimensions: `centres-circumcentre-high-dimensions` (16 pages, final since 10:07 PT). `targets/sidon-spectra-uniform` (N132, N127, N131, N142, and a special case of N233; one sentence each at N130 and N134): a uniform Zygmund theorem for spectra with bounded Sidon constant, random spectra and polynomials with at most B log n terms (now contained in the answer to N233), the exponent 8 log 2 in the Amrein–Berthier–Nazarov inequality, two functions in the coefficient problem. `targets/turan-exact-l2` (N129): the sharp constant in Turán's lemma is 4 for two intervals, for every n and for complex frequencies; it is open for measurable sets and n ≥ 3. `targets/projection-fixed-points-3` (N108): solutions of Π²K = cK with a continuous positive density are not close to a cube (d ≥ 3) or to a prism (d = 3), and they are ellipsoids if their sections parallel to one hyperplane are homothetic (d ≥ 3); the question on real-analytic solutions with positive curvature is open. `targets/leja-general-2` (N162): polynomial Lebesgue constants for Leja points on piecewise smooth outer boundaries with convex corners and without cusps (squares, convex polygons, bent segments), and exp(C log⁴n) on every uniformly perfect set (now exp(C log² n · (1 + log log n)⁷), paragraph N162 below); cusps are open; for general uniformly perfect sets polynomial growth is false (paragraph N162 below). `targets/leja-general-3` (N162): polynomial growth of the Lebesgue constants of Leja points for all finite unions of segments, C^(1,α) curves and all uniformly perfect, uniformly disconnected sets; paper `leja-graphs-cantor`, final (version 1.1, two independent paper audits). Open: quasicircles, Lipschitz graphs, cusps. Second part of the target (10:38 PT), no new set K: for K in a finite union of segments the points may lie on all segments, and the constants do not depend on gaps in K; for points of the plane with mutual distances ≥ Δ in a disc of radius D the quotient in the Key Lemma is at most exp(C(D/Δ)·log(eD/Δ)), and exp(c·D/Δ) occurs, so methods that use the earlier points only through the inequality |w_j| ≤ ‖w_j‖_K on K cannot give polynomial growth in general; a chain inequality for all τ-Leja sequences in the plane; for doubling equilibrium measures, for instance on quasicircles, the growth is polynomial if there are no crowds among the last T points, for all T (true for the circle with τ = 1, false for some τ-Leja sequences of the circle with τ < 1). Missing for quasicircles: control of crowds. No contradiction to the counterexample of the same day (N162, below): its set has no doubling equilibrium measure, and its Leja sequences have crowds (`note_main_theorem_set.md`, one reader). Not in a paper. `targets/sparse-information-loss-5` (N028): the exact powers of the characteristic that m-linear sparse operators lose against the m-linear Riesz transforms if all functions carry the same weight; different weights are treated in `targets/sparse-information-loss-5B`, and N028 was labelled solved from then until 31 December (see below). `targets/trace-reconstruction-window-2` (N203): log T(n) ≤ C(log n)^2.55 for the number of traces in worst-case trace reconstruction with a fixed deletion probability (before, the power was 3); the order of growth is open. `targets/constant-maximal-sections-2` (N110): in every dimension d ≥ 3 the ball is locally unique among the bodies with constant maximal sections and constant projections whose support functions extend holomorphically to a fixed, large complex neighbourhood of the sphere, or to an arbitrarily small one if the body has a rotational symmetry of high order; a body with both constants is a ball if it is invariant under a group that acts on a subspace of dimension at least 3 and has an orbit of codimension at most 1 in the unit sphere of this subspace; there are smooth non-balls near the ball with constant projections and almost constant maximal sections in all directions; for smooth bodies the question is open, also near the ball, where it would follow from one inequality for odd spherical polynomials; the equation of second order has nonlinear Lipschitz solutions, so regularity is needed. With Part IV of its `AUDIT.md` (10:29 PT): a convex body with both constants is a ball if it is invariant under SU(4), which acts by conjugation on the Hermitian 4×4 matrices with trace 0 (dimension 15), also if this space is only a subspace. So a counterexample with a connected polar symmetry group must belong to an explicit list; its first case is SO(3)×SO(3) on the real 3×3 matrices, dimension 9. Paper `constant-maximal-sections-su4` (10 pages, final). Also: the equation of second order on one circle of directions, with the sharp constant (e/2)j_(0,1). Not audited and not on the sheet: Lemma 54 and Theorem 52 (a) of the text A14 and Lemma 56 of the text A15. Next step, if wanted: the method of the paper for Sp(4), SU(5) and SO(4). `targets/cantor-sums-algebraic` (N189, N190): for all algebraic a, b to which the questions apply μ_a ∗ μ_b has a density in L^t, t > 2, and C_a + C_b has positive measure, also with every algebraic λ ≠ 0 in place of 1; open for pairs in Shmerkin's exceptional set with a transcendental member. `targets/cantor-sums-liouville` (N189, N190): the condition that log b/log a is irrational cannot be omitted (known, Solomyak 1997; four further examples with rational log b/log a); this decides no case of the two questions. `targets/union-two-spectra-3` (N132): for a union of two Zygmund spectra a bound that depends only on R, D and μ(E) for all sets of positive measure, if the negative differences of large multiplicity lie in at most D dyadic intervals, in particular if one spectrum lies to the left of the other; general pairs are open for μ(E) ≤ 1/2. `targets/turan-measurable-sharp` (N129): for measurable sets the best constant in Turán's lemma is 4·2^(−1/(n−1)) for n ≥ 2 frequencies in an arithmetic progression with n terms, 4 for products of N factors with two terms (arbitrary real frequencies, exponent N), and 4 in the limit of small relative measure. `targets/turan-measurable-all-ratios` (N129): for all real frequencies the constant is at most 21 (before 316; since 30 December, 08:42 PT, 9, see below), and it is 4, up to a factor n, if neighbouring frequencies differ by at most 2.19/|I|; whether it is 4 for all real frequencies is open. `targets/turan-constant-four-M`, `-P` and `-C2` (N129; 30 December, 05:54 PT): the inequality with the constant 4, up to e^(o(n)), for lists with few different frequencies or finitely many small groups, for few blocks of one progression, for some symmetric lists, and for all lists if the set is dense on many scales or a union of two intervals of at least three quarters of the length. `targets/turan-constant-four-Z` and the second text in `targets/turan-constant-four-C2` (N129; 30 December, 06:34 PT): for all lists of real frequencies the constant is 4 + O((log(|I|/|E|))^(−1/2)), uniformly in n; for |E| ≥ δ₀|I| the constant 4, up to e^(o(n)), also for mixtures of the lists above, in particular for all lists with o(n) different frequencies; no factor if all gaps are at most 0.65/|I|. `targets/turan-constant-four-T`, `-C3`, `-M6` (N129; 30 December, 08:42 PT): constant 4 without a factor for all lists if |E| ≤ δ₀|I|, and for all sets if the spread is at most κ(n−1)/|I| or if the frequencies are different elements of a progression with step ≥ 2.8/|I|; constant 9 for all real frequencies and all sets. `targets/turan-constant-four-C4` (N129; 30 December, 10:39 PT): constant 4 without a factor for all sets if the list consists of the consecutive translates of a symmetric cluster with a period D ≤ 2π/|I| that is longer than the cluster, for example of the pairs Dk, Dk + ε; sums with pairs have at most n − 1 complex zeros in strips of width 2π/D. Theorem Q of `turan-constant-four-T` (Theorem 4.1 of `paper/turan-canonical-mean`) also proves the stronger hypothesis (H) that the sheet N125 called open: at most n − 1 zeros in discs of radius κ(n − 1). `targets/turan-constant-four-C5` (N129; 30 December, 12:03 PT): for small spread and for gaps at most 0.65/|I| the measure of E can be replaced by 4 times its logarithmic capacity; gaps of E can be closed also for lists that are not symmetric, under a condition on a phase. `targets/turan-constant-four-M3` (N129; 30 December, 12:14 PT): two conditional results for medium spread, no new case. *Next steps for N129:* (1) the inequality log|q(0)| − ∫log|q|dw_E ≤ m(log(4/|E|) + o(1)) for spreads between κm and Km, see Theorem 1.4 of `paper/turan-canonical-mean`; for spreads up to sm, s < 1, a zero count is enough (`turan-constant-four-M3`, Theorem 2): prove or refute that for every s < 1 sums with m + 1 complex frequencies near [0, sm] have at most m zeros in a thin neighbourhood of [0,1] (known for small s, false for s ≥ 1); for spreads up to about 1.6m see also the criterion with phases there (Theorem 1); first examples: the union of the progressions 2k and 2n+3k, 3k + random ε_k, and the pairs 7k, 7k + 1, |I| = 1, |E| = ½; (2) complex frequencies for measurable sets (only 316 is known); (3) zeros in strips: has every sum with λ_(j+2) − λ_j ≤ D for all j at most n − 1 zeros in vertical strips of width 2π/D? For pairs this is proved; in general it would give the constant 4, with the factor n, for all lists with λ_(j+2) − λ_j ≤ 4.38/|I|; for larger spread the addendum in `turan-constant-four-C5` has a sufficient condition on the L² kernel, true in the tests for spread up to 2.5(n − 1)/|I|, not proved; (4) papers: `paper/turan-canonical-mean` (Theorems T, S, Z, the constant 9, the mixtures; version 1.0) and version 2.1 of `paper/turan-measurable-progressions` (Section 11: M6, M7; Section 12: the clusters and pairs of C4, since 12:40 PT) are final. Not yet in a final paper: the theorem on the capacity and the closing of gaps for lists that are not symmetric (C5), and the conditional results (C5, M3). `targets/lebesgue-constants-nonconvex-3` (N223): the order (ln N)^n for all bounded sets with interior points that are definable in an o-minimal structure, and in the plane c·ln² N for the equivalent lattice statement if few points lie on short lines in one lattice direction e with |e| ≤ N^(1−c₀); the conjecture for general bounded sets is open. `targets/cauchy-transform-zero-2`, `-3` and `-4` (N054): a necessary and sufficient condition for every finite measure, positive or complex, atoms included, to have a vanishing principal-value Cauchy transform; it tests a given measure and does not tell which measures there are, and so the label stayed partial (panel 2 to 1, `panel_N054_A2.md` to `panel_N054_C2.md`); since then the positive solutions without atoms that fill finitely many arcs are described by finite plane trees with arbitrary lengths, and those with compact support on real-algebraic curves as preimages of solutions on a line; a second panel voted 3 to 0 for partial (`panel_N054_v2_A.md` to `_C.md`), because the solutions that need infinitely many arcs are known only as limits; since then, without a new vote, the positive solutions without atoms on finitely many disjoint analytic arcs are described by plane trees with functions, and with `targets/cauchy-transform-zero-6` it is known what a list of all positive solutions can do: a dense set is listed by the end points and masses of countably many arcs, but a folded comb with its gluing rule does not determine the solution in general, so that a list by combs needs an embedding, too; with `targets/cauchy-transform-zero-5` all positive solutions without atoms and with compact support are described: each has exactly one folded comb, exactly the combs with a condition at almost every line occur, and the measures correspond one-to-one to the pairs of a comb and an embedding; on a compact connected set of finite length the comb alone is enough; with `targets/cauchy-transform-zero-7` (06:16 PT) the same holds for all finite positive solutions, with atoms and with unbounded supports, where at every atom one equation for the embedding remains (the embedding is balanced there). Open: a description of all embeddings of a given comb. Which combs with atoms have a balanced embedding is decided by a criterion if all atoms are isolated (Theorem 4 of the sheet, 22:17 PT); in general no Borel condition decides it (Theorem 3), and open is the case that finitely many atoms, but at least one, are limits of other charges, if there are several embeddings. For compact support two linear minimum problems on the comb decide whether the comb alone determines the solution. The complex measures are described, too, since 15:27 PT, and N054 is solved since 22:17 PT, as an open-ended question (see below). `targets/riesz-all-dimensions-5` (N041, N045, N050, and part (a) of N052): for measures whose balls of the same radius have comparable masses the conjecture of N041, the statement of N045 and part (a) of N052 hold for all non-integer s ∈ (1, d) in every dimension; for integers n a set as in N050 is n-rectifiable if its small balls have comparable measures, without a condition on the density. So for this class the question is answered for all s ∈ (0, d). Measures without comparable balls stay open for d ≥ 63, s > 15, d − s > 15 (N050: d ≥ 65, n ≥ 16, d − n ≥ 16), up to some pairs that are settled (orders between 14 and 15 since 21:10 PT, d ≤ 62 and, for integers, d ≤ 64 since 22:38 PT, see the paragraphs on N041, N045, N050 below). Part 4 of the target (06:34 PT) is a tool for them: for non-integer s the energy of a reflectionless measure does not concentrate at small distances, without any bound for the masses of small balls; no new pair (s, d). Parts 5 and 6 (06:58 PT), also without a new pair: for non-integer s the Wolff energy is controlled by the Riesz transform and by the local density peaks near which light and heavy balls of the same radius lie together; comparable balls are needed only for one limit of the rescaled measures at almost every point (N045, N050); a reflectionless measure in a closed half-space that touches the boundary lies in the boundary (N052). With `targets/riesz-near-planes` (10:39 PT), also without a new pair (s, d): for non-integer s > 1 a reflectionless measure with growth s is nowhere close to a plane of dimension ⌊s⌋; near a plane of dimension ⌈s⌉, and near places where the field of the outer masses is much stronger than the local density, its density decays like a power on a set of positive measure; if the squared density is not integrable over small radii at almost every point, the measure is doubling, with a constant that depends only on s and d (this can happen only for d ≥ 63 and 15 < s < d − 15; for d ≥ 59 and 14 in place of 15 by an earlier paper of this project, found by both paper auditors), and the same holds for recurrent random reflectionless measures. Left for N041 and N045 in the open range: doubling reflectionless measures nowhere close to planes, and random measures that are not recurrent. Paper `reflectionless-near-planes` (24 pages, version 1.1, final). Part 2 of the target (10:46 PT): an exact formula for the symmetrization of the Riesz kernel, for every s > 0 (note `riesz-symmetrization-formula`, version 1.1, 3 pages, final). It must not be called new: in another notation it is known for two-loop vacuum Feynman integrals (Davydychev and Tausk 1996, (42); Tarasov 1996, (32)); ours is only the connection with Riesz kernels. A matrix condition at a maximum of the density, which would give N045 and N050, is false for all integers s ≥ 30, d − s ≥ 30 and for more pairs (floating point computation, two readers; proved since then for s ≥ 28, d − s ≥ 28, see Part 6 below); so it must not be quoted as a reduction of these problems. Part 3 (11:09 PT): a reflectionless measure that is close to a plane of dimension ⌈s⌉ at one place and scale stays close to such planes at every point of its support nearby and at all smaller scales (hostile audit valid, blind reconstruction at level 1 by another proof); second paper `reflectionless-near-planes-2` (version 1.0, 16 pages, final since 12:14 PT; its proof is that of the blind reader, and both paper auditors derived it again; the proof of the constructor is in the target). A random reflectionless measure as in N041, recurrent or not, almost surely does not look like a plane of dimension ⌊s⌋ or ⌈s⌉ from far away (Corollary 1.5 of the second paper). What is left are points near which the measure is not close to any plane, and random measures that are not recurrent. Part 4 (13:28 PT; N045, N050, N052; `constructor_Z_v2.md`): (Z*)_{k,d}, "every reflectionless measure with growth k and a density maximum is flat", for an integer k implies N050 for (k,d) and N045 for all s near k; it is open for 2 ≤ k ≤ d−2. At a density maximum near a k-plane it is proved, uniformly for s near k. Part 5: fixed radial weights cannot prove (Z*) for all pairs. Both parts have both checks; no paper yet. Since 14:38 PT (N045, N050, N051, N052): Part 7 (text X, `constructor_X_v2.md`): Conjecture M (tr 𝕀 ≥ 0 at a density maximum) is FALSE for all s near every integer 2 ≤ p ≤ d−1. Part 6 (text S1, `constructor_S1_v2.md`): (M*) (𝕀 ≠ 0 at a density maximum for measures that are not flat) is FALSE for s ≥ 28, d−s ≥ 28 and further ranges (Theorem A of the hostile audit, one reader). Do not use either of them. (Z*) (reflectionless measures only) stays open and is the right target; it needs the equation at more points than the maximum. Reflectionless measures with a full n-plane are flat at infinity; open: are they flat? A second reader is missing for Theorem A, Lemma F and the two consequences on full planes. `targets/riesz-all-dimensions-3` and `targets/riesz-all-dimensions` (N041, N045, N050, N055, N060): facts for all pairs, no new pair; for N055 the exponent s/2 + ε along a sequence of radii in every dimension, with `targets/riesz-s2-sequence` for every s > 1, integer or not; for all large radii and 1 < s ≤ 3 every exponent below 2s/(s + 3) (below 4/5 for s = 2), and the same for more pairs, for example s = 4 and 6 ≤ d ≤ 15 (below 8/7); with `targets/riesz-growth-all-radii` and `targets/riesz-growth-remaining-orders` Question 10.4 of Jaye and Nazarov (the exponent s/2 + ε for all large radii) is answered yes for every s ∈ (1, d − 1), integer or not, and N055 is labelled solved since 07:49 PT (see below); the strong form ε = s/2 is open. `targets/abn-exponent-4` (N131; 30 December, 14:39 PT; with `targets/abn-exponent-2` and `targets/abn-exponent-3`): the exponent is π against every set of finite measure if one set consists of at most two intervals (any lengths, any distance), or of intervals of at least a quarter of its length, or of equal intervals with equal gaps, or of N intervals with gaps that are not too short, or nearly fills an interval; for two intervals of equal length the worst case is even exactly one interval on each side; for all pairs the exponent lies between π and 8 log 2. *Next steps for N131:* (A) pairs of finite unions with at least three components each; by `O_one_set/one_set.md`, Theorem 21, this is a question on one set, and the parts `D_bound`, `N_noise`, `L_local_noise`, `S_supremum`, `P_point_reflection`, `Q_blocks` and `F_far_contents` are made for it (Theorem R1 in `S_supremum`: a set may be tested as if the answer were known for all its clusters; that every set passes such a test is not proved); (B) constants that do not depend on the number of distant places: `U_uniformity` (entered at 17:57 PT on 30 December) has the results without a hypothesis, those that assume the answer yes to (A), and the exact list of what is missing, namely pairs in which both sets are spread out at many scales. Fourth package (entered at 20:10 PT on 30 December, `targets/abn-exponent-5`): the exponent π if both hulls are at most 1.08 times as long as the measures (now 1.2, see the fifth package), for any numbers of components; unions of sets that are far from each other; removal lemmas for all measurable sets; an implication that reduces (B), for a moderate range of scales, to (A) and to one removal lemma (MS) that is not proved. Fifth package (entered at 23:00 PT on 30 December 2026, `targets/abn-exponent-6`): the exponent π if both hulls are at most 1.2 times as long as the measures, and for pairs that are nearly intervals; class (h) without conditions on gaps; what a counterexample with the smallest number of components would have to look like. Sixth package (entered at 01:40 PT on 31 December 2026, `targets/abn-exponent-7`): question (B) is answered, the best exponent for all measurable sets is the one of finite unions; so only (A) is left. Version 7b (entered at 02:51 PT on 31 December 2026): (A) is true if one of the two sets is close to an interval, by an absolute amount. *Next for (A):* pairs with a defect that is not small and with a hull longer than 1.2 times the measure; three sufficient statements are in `X_extremal_pairs/EXTREMAL_PAIR_v2.md` and `M_minimal_pairs/MINIMAL_PAIR_REDUCTION_v2.md` (not proved). A paper on the new results after that. `targets/one-sided-distribution-4` and `targets/one-sided-distribution-4B` (N130): a uniqueness theorem with both conditions in distribution and only on a half-line, for doubly exponential decay; the measures of the two exceptional sets for the level e^(−M) satisfy (1+A)(1+B) ≥ c·log² M; the rates of Morgan's theorem are open. With `targets/one-sided-distribution-5` (10:06 PT): if beyond a power of M the two exceptional sets are covered by intervals with gaps ≥ λ, and if in every dyadic interval the long ones have total length ≤ cλM^(−ε), then (1+A)(1+B) ≥ M/log⁵M; so for such sets question (c) is true, and (a) up to log⁵ in the exponent. With the third, fourth and fifth text of this target (11:20 and 11:37 PT) only critical distances matter, that is, pairs of points x, y of an exceptional set with δM < |x||x−y| < M³. If there are none beyond a power of M, the same conclusion holds; clusters with other gaps are allowed. Critical pairs at few scales are harmless, too: if f ≠ 0 and (1+|E|)(1+|Σ|) ≤ M^(1−θ), then there are pairs with c₀M^(1−θ/2) ≤ |x||x−y| ≤ C₀M at no less than M^(θ/4)/log²M dyadic scales |x|, for all large M. With the sixth to the eleventh text (15:50 and 16:24 PT) critical pairs at all scales are harmless near a lattice: if all points x of the two sets with |x| ≥ M³ lie within σM/|x| of the integers, then (1+|E|)(1+|Σ|) ≥ M/log⁶M for f ≠ 0 and large M, for clusters of any structure. So near a lattice (c) is true for all p, q, and (a) up to log⁶ in the exponent. The same holds near pairs of model sets with fixed windows (with log⁷, if a Diophantine condition holds). A weaker result holds for separated clusters with few pieces at arbitrary places (Theorem Y). Missing for (c): exceptional sets that are not near a lattice or a model set and have critical pairs at a power of M scales (for general sets the bound is still c·log²M); for (a) and (b) a power of log M is missing in all cases. One step (Step T, the removal of one group of critical scales) has two independent proofs with the power 2/3 of the number of scales in the loss, and this is enough for the statement on the M^(θ/4)/log²M scales. The power 1/3 has one proof with hostile audits, and both paper auditors derived it again (`targets/one-sided-distribution-5/AUDIT.md`, Section 9.3). Paper `one-sided-uncertainty-critical-distances` (version 1.0, 23 pages, final since 12:33 PT): the first five texts except Corollary G, with the smaller window C₀M and without a condition on the tails; the texts 6 to 11 are not in a paper (dated note there); they were found after its audits. `targets/poincare-cube-lp-3` (N207; 30 December, 14:37 PT): for 1 < p < 4/3 an upper bound from Gauss space, c_p ≤ T_p ≤ min(1, Λ(p)), where Λ(p) is the first eigenvalue of a nonlinear problem in one variable; so T_p < 1 for p < p*, 1.115575 < p* ≤ 1.11558, and near p = 1 the bound is √(2/π)·(1 + (p−1)log(1/(p−1)) + O(p−1)). Missing: the values of c_p and T_p for every p in (1, 4/3), a lower bound better than (2/π)^((4−3p)/2), and the constant 1 for p* ≤ p < 4/3; numerically c_p = T_p = min(1, Λ(p)). Not in a paper. `targets/packing-cantor-sums-5` (N191): for a, b < 1/3 the dilations λ for which C_a + λC_b has zero packing measure, and for λ = 1 the exceptional b, form sets of Hausdorff dimension 0; no explicit pair is decided; with `targets/packing-cantor-sums-6` (30 December, 08:10 PT): for a = 1/4, b = 1/5 and for a = 1/8, b = 8^(−(1+√5)/2) there are no exact coincidences between the scales of the two sets, and in general levels with exact coincidences can be left out of the criterion if there are finitely many of them; what is left for these pairs is to bound, on average, near-coincidences that are not exact. `targets/reflectionless-scheme-all-dimensions` (N051): the proof scheme of Jaye and Nazarov works for all 1 ≤ n < d with two weaker properties in place of the classification of the reflectionless measures, a new proof of a known theorem (N046); the classification is open for 2 ≤ n ≤ d − 2. `targets/nodal-domain-volume-literal` (N093): for the general class of the source the nodal domain of the origin can have infinite volume with probability close to 1, and no tail bound holds for the whole class; the random plane wave is open. `targets/dilation-self-improvement` (N104): for a class of operations that contains A ↦ A_δ the dimension-free inequality implies the sharp one in every dimension; for A ↦ A_δ and n = 1 a change of scale works; with `targets/dilation-self-improvement-2`: for n ≥ 2 the sharp inequality does not follow from any finite list of applications of the dimension-free one, chosen independently of the set, to other bodies, log-concave measures, affine preimages and other values of δ; derivations outside of this class are not excluded: with a map that is not affine, the insertion of a ball, the sharp inequality can be derived for the pair of the theorems (one proof, one further reader); `targets/dilation-averages` has a derivation for all convex bodies, but it does not need the dimension-free inequality, and N104 is partial (see below). The labels of these three were put to panels and stayed partial (N051 3 to 0, N093 2 to 1, N104 3 to 0; `panel_N051_D.md` to `_F.md`, `panel_N093_A.md` to `_C.md`, `panel_N104_A.md` to `_C.md`); after the new theorems a second panel on N104 voted 2 for solved and 1 for partial (`panel_N104_G.md` to `_I.md`), and the label stayed partial, because a change needs 3 to 0; a third panel on N104, after the derivation, voted 3 to 0 for solved, and the review of pull request #9 set the label back to partial on the same day. `targets/duality-coefficient-problem-8` and `targets/duality-coefficient-problem-7` (N141, N142; 30 December, 00:35 PT): the duality conjecture for large spaces is equivalent to the finite-dimensional question FD-Q3, which would also settle N142; no loss for UMD spaces, C(T;Y), real duals of C*-algebras, 2-convex lattices (N141) and for reflexive spans, countably many signs, systems of eigenfunctions (N142); one logarithm for all Banach spaces, a power Cε of it for dual constants 1 − ε. Paper `coefficient-problem-reduction`: final (version 1.1, two independent paper audits). Paper `coefficient-problem-martingales`: final (version 1.1, two independent paper audits). *Next steps:* (1) FD-Q3 for one fixed dual constant c₁ < 1 (successive corrections alone do not give it, see the next target); (2) spaces for which Z has cotype 2; (3) C_Λ ⊂ C(𝕋) with systems that mix infinitely many frequencies; (4) done: the paper audits of `coefficient-problem-corrections`. Its Theorem 3 (γ = 66ε for all Banach spaces), which improves Theorem 8 of `paper/coefficient-problem-banach`, was derived again by both auditors; it has no blind reconstruction. `targets/duality-coefficient-problem-9` (N141, N142; 30 December, 03:34 PT): two-sided bound for the method of successive corrections, exponent of the order ε for d(K) ≥ 1−ε; log*(m)+1 vectors without a loss; random signs; tensor power principle. Paper `coefficient-problem-corrections`: final (version 1.1, two independent paper audits). *Next steps for FD-Q3:* (1) an argument that treats several corrections by one vector, or uses that a body does not see the current vector (information game, `targets/duality-coefficient-problem-8/second_reading_E_2.md`, Part II); (2) condition (S) in `targets/duality-coefficient-problem-9/note_auditor_theorem_C.md`: a loss of level per stage that is summable; (3) a composition under which L is multiplicative. `targets/finite-subsystems-3` (N142, N141; 30 December, 05:50 PT): in every Banach space a finitely large system is the union of two large systems, with index sets that do not depend on the target; a positive answer to N142 would follow from each of two finite-dimensional statements, (FD-U) and (FD-S), which are formally weaker than FD-Q3; N142 is true if the finite subsystems are solvable with every constant C > 1; one right side alone does not decide. For N141 bodies from twisted sums of two Hilbert spaces with one scale of nonlinearity are no counterexamples. *Next steps:* (FD-U) or (FD-S), or twisted sums with many scales. `targets/dual-type-2` (N141, N142; 30 December, 11:33 PT): the conjecture is true without a loss for all Banach spaces whose dual has type 2, real or complex, for finite and infinite systems, with a bound that is linear in the type 2 constant. The reason: a body whose dual norm has type 2 contains an ellipsoid for which the dual condition holds with a constant that does not depend on the dimension; the bodies that belong to bounded functions contain no ellipsoid with this property. All statements of the target have a hostile audit (valid with fixes, credits) and a blind reconstruction at level 1 (complete since 12:12 PT). Paper `coefficient-problem-type-2` (version 1.1, 11 pages, final since 13:19 PT; its Section 7.2, on separating functionals that touch all facets of one box, had one paper auditor). `targets/union-two-spectra-popular` (N132): for all sets of positive measure there is a bound if the popular differences a − b form no large grids, or if the spectra consist of clusters of consecutive blocks with popular differences only between neighbouring blocks; each result has a hypothesis on the pair, and general pairs with μ(E) ≤ 1/2 are open, already for two B₂-sets. `targets/union-two-spectra-5` (N132): for unions of any bounded number of spectra and all sets of positive measure there is a bound if the differences with many representations lie, after the removal of a sparse set of pairs, in a set for which such a bound is known, for example in one with bounded R; this contains the results on translates and anchored unions; general pairs stay open for μ(E) ≤ 1/2. `targets/union-two-spectra-6` (N132): for all sets of positive measure there is a bound if one of the two spectra is a union of a bounded number of B₃-sets (sums of three elements are unique up to the order), for example a lacunary sequence, and the other one is an arbitrary set with bounded R; nothing is assumed about the pair. Open for μ(E) ≤ 1/2 are the pairs in which neither spectrum is of this kind, already two B₂-sets. `targets/union-two-spectra-7` (N132; 30 December, 06:34 PT): the same if one spectrum is a Λ(q)-set for some q > 6, for example a random set of n^β elements in {1,…,n}, β < 1/3; popular differences matter only inside the connected components of the graph that they define. Every set with bounded R is a Λ(4)-set, so the range 4 ≤ q ≤ 6 is missing; for q = 6 the main step of the proof is false. With the second part of `targets/union-two-spectra-6` (09:37 PT): a bounded number of such thin sets (Λ(q)-sets, q > 6, or B₂-sets with few proper relations) can be added to every uniform family of unions of boundedly many sets with bounded R, for all E of positive measure. For given R a bound for some measures below 1/2 exists for all pairs if and only if κ(R) = inf‖α² − β²‖ > 0. Missing: μ(E) ≤ 1/2 for pairs, already of two B₂-sets, whose unions do not come into a known uniform family when a bounded number of thin sets is removed. *Next step:* κ(1) > 0, a question on the common sums of pairs of two weighted B₂-sets; an attack cannot aim at a common share of at most 1/2 + o(1), because 31/54 occurs in ℤ, and it has to use the integers, because two disjoint B₂-sets with arbitrarily many elements in an 𝔽₃-space can have all sums of two different elements in common (`targets/union-two-spectra-8`, 30 December, 14:37 PT). In ℤ a common share that tends to 1 needs differences a − b with an unbounded number of representations (proof of the hostile auditor, one further reader), and the differences with at least two representations are then small on average. Not in a paper yet; possible as an addition to `zygmund-union-lambda-q` or as a short paper. `targets/nodal-variance-power` (N096, N225): the variance of the number of nodal domains of random spherical harmonics is at least c·n^(1+κ) with some κ > 0 that is not explicit (before: c·n), and for the random plane wave in discs at least c·R^(1+κ), by a bound for the probability that a saddle with the value 0 has four arms; the lower half of the conjecture would follow from the exponent 1 there. `targets/nodal-large-components-uncond` and `targets/large-components-flips` (N091): the mean number of nodal components of diameter at least R/n lies between c·n²·R^(−C) and C·n²·R^(−1−c) for 1 ≤ R ≤ cn, without a hypothesis; so it tends to infinity for diameters n^(−α) with α < 1 close to 1; the exponent of R and growth for the other α are open. `targets/nodal-large-components-2` (N091, with consequences for N096, N088 and N225; 11:31 PT on 30 December): an explicit exponent, this mean number is at least c_δ·n²·R^(−7−δ) for every δ > 0, so it tends to infinity for every α > 5/7; the probability that a saddle with the value 0 has four arms to the distance r/n is at least c_δ·r^(−5−δ) for r ≤ n^(2/5−δ), and at least a power of r up to r = cn also for odd degree (Borsuk–Ulam); the lower half of the conjecture on the variance would follow from the exponent 1/2 for four arms (before: 1), and this exponent and the upper half of the prediction for the large components from one estimate for the second moment of crossings, which is not known; if the nodal domains of the random plane wave are bounded, the predicted exponent −2 is correct as a lower bound along a sequence of fixed scales. All four labels stay partial; open are the exponent, growth for α ≤ 5/7 and single dyadic windows. Papers: `nodal-lines-topology-transport` (version 1.1, 18 pages, final since 12:13 PT) and `nodal-four-arms-projective-2` (version 1.1, 24 pages, final since 13:19 PT). `targets/reflectionless-full-description` (N060): the reflectionless measures for R^s, d − 1 < s < d, with a (d − 1)-dimensional symmetry group (hyperplanes, concentric spheres, coaxial cylinders) are described completely by their ordered masses, and the local minimizers of the energy are two; for every d ≥ 2 there are measures without any continuous symmetry, they form an infinite-dimensional set, and the ordered masses do not determine them; a description of the measures without such a symmetry group is open. `targets/a1-weak-type-exact` (N027): the exact Bellman function and constant of the weighted weak-type (1,1) problem for all dimensions together; for dyadic intervals B_Q is the least solution of an ordered system of obstacle problems, and C(Q) has two-sided bounds that converge with an explicit error; in every dimension C(Q) is characterized by a concave function that fits over B_Q (version 3 of the sheet, 05:55 PT). For dyadic intervals Q ↦ C(Q) has no formula of the usual kind either, on no interval (1, 1+ε) (version 4 of the sheet, Theorem 12, 20:48 PT; `targets/a1-weak-type-definability`). An equation for C(Q) without B_Q, and the pieces of B_Q, are open. After a third panel (3 to 0 for partial, `panel_N027_A.md` to `_C.md`) a fourth one voted again 3 to 0 for partial, closely; see the paragraph on N027 below. `targets/heat-smoothing-7` (N213): for 2 < p ≤ 4 heat smoothing on the cube with the rate c·d/log(ed) and an absolute constant c (before: c_p·d/(log d)², Cortooms), also for values in a Hilbert space and in Gauss space; with `targets/heat-smoothing-7Q` (05:51 PT) the rate c_p·d/log(ed) holds in Gauss space for every p > 2, in all dimensions (before, for p > 4: d/(log d)²). With `targets/heat-smoothing-7W` (30 December) the exact rate 2d/p holds in Gauss space for every p ≥ 2, in all dimensions, also for values in a Hilbert space, and the constant 2/p is best possible for all d together; on the torus and on ℝⁿ the rate is d/(p−1), also with the best constant (paper `heat-smoothing-gauss-space`, 14 pages, final). So the analogue of the conjecture in Gauss space is a theorem; for p < 2 it is false (Heilman and Ivanisvili). Open: on the cube the rate c_p·d for every p > 2, and for p > 4 also the rate d/log(ed). `targets/heat-smoothing-7P` (N213, 12:04 PT on 30 December): a functional on the cube whose convexity would imply the conjecture for all p > 2 with the best constant is not convex for x₁x₂⋯x_m, for every p > 2 and large m (for p ≥ 6 all m ≥ 5); convex for f ≥ 0; an entropy inequality for the free Schrödinger evolution as a by-product; paper `heat-smoothing-duality-functional` (version 1.0, 11 pages, final since 13:19 PT); open and not refuted: the inequality (SC) of item (xiii). `targets/heat-smoothing-9` and `targets/heat-smoothing-7V` (N213, 14:38 PT on 30 December): the only open case of the conjecture is the discrete cube with p > 2; for functions with mean zero there is an inequality with the exact constant for every p ≥ 2 and every finite reversible Markov chain with a spectral gap, on the cube Σ_j‖E_jf‖_p^p ≤ (n − 1)‖f‖_p^p, so (SC) is true for d = 1; with n − cd in place of n − 1 for tail functions of level d this is an equivalent form of the conjecture for p > 2, open for d ≥ 2; for q > 2 the norms of e^{−tΔ} from L^q to L² with a weight are log-convex in t (unconditional, no consequence for the conjecture without a positivity condition); a second text on the theorem in Gauss space, no paper of its own needed; no paper yet on the inequality for mean zero. `targets/heat-smoothing-9`, texts SC and STAR, and `targets/heat-smoothing-7P`, text P2 (N213, 15:50 PT on 30 December): for tail functions f of level d on the cube and k_p(f) = E RΔR/E R², R = |f|^{p/2}sgn f, one has d ≤ C·k_p(f)·log(2‖f‖_∞/‖f‖_p) and k_p(f) ≥ c·min(p, d) for all p ≥ 2 with absolute constants; for p > 2 it is enough to treat functions with small influences; Σ_j‖E_jf‖_p^p ≤ (n − cd)‖f‖_p^p is an equivalent form with both checks and is true with c = 1 for homogeneous functions; not checked and not used: later additions in the authors' working files (tail form, L² form, version on trees). `targets/heat-smoothing-7`, part LARGEP, and `targets/heat-smoothing-8`, texts P4 and P4b (N213, 17:57 PT on 30 December): for all p ≥ 2 and tail functions f of level d on the cube E|f|^{p−2}fΔf ≥ (2/(17p))·d^{1−1/p}·E|f|^p, so for p ≥ log d the full linear rate d/(24p), of the best possible order; for a fixed p > 2 only small times and levels d > e^p are open (for t ≥ t₀ > 0 a linear rate is due to Meyer); the method of item (ix), iterated, gives for all p > 2 a second proof of a bound with powers of log(1/t), without a new rate; no paper yet on the texts D1, SC, STAR and LARGEP, one joint paper is possible. `targets/heat-smoothing-11` (N213, 01:00 PT on 31 December): for general reversible Markov chains the linear rate is false for every p > 2, also for spectra in a narrow band, and for diffusions with curvature at least 1 (no counterexample for the cube); with L levels the best constant is between c_pL^{−ω}, ω = (2/π)·arcsin(1−2/p) < 1−2/p, and C_p(log eL)^{−2}, and at least c_p/L for 1 < p < ∞; the conjecture on the cube is equivalent to ‖e^{−Δ}f‖_p ≥ exp(−C·I_p(f))‖f‖_p for all real f; it would follow from the analogous statement for Σ|∂_j|^α on tori with one α < 1; the cube for fixed p > 2 stays open. Paper `heat-smoothing-reversible-chains` (version 1.0, 15 pages, final since 02:59 PT on 31 December, 2d69dc26a, two independent paper audits): these theorems, except for the bound c_p/L for the energy, the statement on tori and some side statements that the sheet names. `targets/heat-smoothing-12` (N213, 04:08 PT on 31 December): the full linear rate on the cube is equivalent to the full linear rate on all products of probability spaces, with the same constant; it implies the full rate on Poisson space and on compact abelian groups, so the statement on tori is equivalent to the conjecture for every α < 1; rates with one logarithm (2 < p ≤ 4) and two logarithms (p > 4) on every product space and on Poisson space; a short proof of the known rate d/(log d)² on the cube. No paper yet. `targets/riesz-random-zoom` (N052, N047): for integers 2 ≤ n ≤ d − 2 (all of them if d ≤ 11, for larger d under a condition on the pair) and n < s < n + η, with some η(n, d) > 0 that is not computed, the only reflectionless measure with μ(B(x, r)) ≤ r^s is zero, and the maximum principle of Eiderman and Nazarov holds; the same holds for d − 1 − η(d) < s < d − 1 in every dimension d ≥ 3; open for both questions are the other non-integer s between 4/3 + η_d and d − 1 (for d = 3 the interval 4/3 + η₃ ≤ s ≤ 2 − η(3)). With `targets/riesz-reflectionless-middle-range` (N052 (a), N047; 30 December, 11:47 PT and 14:32 PT) both statements hold for d = 3 and all 1 < s < 7/5 + ε₀, with some ε₀ > 0 that is not computed; computer-assisted: the positivity of a 4×4 matrix that depends on two real variables and on s, verified for all s in [1.333, 1.4] with interval arithmetic by three independent programs, and some conditions on exponents in exact arithmetic. Paper `reflectionless-middle-range`, final since 15:50 PT (version 1.1, 14 pages, two independent paper audits). Since 16:29 PT both statements hold for d = 3 and all 1 < s < 1.471 + ε₀ (texts R12 and R13, Part III of the `AUDIT.md`; ε₀ = 0.0005 is possible; hostile audit VALID, blind reconstruction PROVED; computer-assisted: two functions and one integral over a half-plane are positive for all s in [1.40, 1.471], three independent programs). Open for d = 3 now: 1.471 + ε₀ ≤ s ≤ 2 − η(3). The part s > 1.4012 is not in a paper yet. With `targets/riesz-reflectionless-all-dimensions` (N052 (a), N047; 30 December, 16:29 PT and 19:40 PT) both statements hold in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 (text H up to 1.3712, text H2 up to 1.4012), and for s < 1.4012 + η′_d with some η′_d > 0 that is not computed; computer-assisted: inequalities for explicit functions of two real variables and of s, in which d does not occur, verified with interval arithmetic by two independent programs. For d = 3 the range in the passage before is larger. Open for d ≥ 4 now: the non-integer s with 1.4012 + η′_d ≤ s ≤ d − 1 − η(d) that are not slightly larger than an integer n of the list. Paper for these texts: Curated by Paata Ivanisvili, *Non-existence of reflectionless measures for the s-Riesz transform in every dimension when 1 < s ≤ 7/5*, `paper/reflectionless-every-dimension/main.pdf`, version 1.0, 19 pp.; paper final, passed two independent paper audits. `targets/riesz-max-principle-integers` (N047, N052): the maximum principle also for the integers s = n of these pairs, so for all integers 1 ≤ s ≤ d − 1 if d ≤ 11, and for s = 2 and s = 3 in every dimension; open are the integers s = 6 for d = 12, 5 ≤ s ≤ d − 5 for 13 ≤ d ≤ 15 and 4 ≤ s ≤ d − 4 for d ≥ 16. New tool, for every real 1 < s ≤ d − 2: a reflectionless measure with growth s is zero if the integral of (μ(B(x, r))/r^s)² r^(−κ) dr/r dμ(x) over r < 1 and bounded sets of x is finite for every κ < 2. `targets/reflectionless-codimension-one-growth` (N052 (b), N051; 30 December, 06:15 PT): for s = d − 1 every nonzero reflectionless measure with μ(B(x, r)) ≤ Cr^(d−1) is a multiple of the area on a hyperplane; no lower mass bound is needed. This answers Question 4.10 of Tolsa (ICM 2026) for n = d − 1; it is open for 2 ≤ n ≤ d − 2. Paper `reflectionless-codimension-one-growth` (version 1.1, 18 pages), final. `targets/two-weight-general-kernels` and `targets/two-weight-general-kernels-lp` (N017): for p = 2 the characterizations for general kernels no longer depend on a preprint (tests on polynomials in ℝⁿ, tests on intervals on the line, tests on cubes for doubling measures); on the line, for all 1 < p < ∞ and every non-degenerate smooth kernel, the two local quadratic tests on intervals characterize boundedness. With `targets/two-weight-all-exponents` (10:42 PT): for all n, all 1 < p < ∞ and all pairs of measures every smooth kernel without zeros is characterized by the quadratic tests on indicators of cubes, and one Riesz transform for p = 2 by tests on polynomials times indicators; if one of the two measures is doubling, the tests on indicators characterize every homogeneous kernel that is not identically zero. Conditions of Cotlar–Sadosky type for one operator with a smooth symbol that is not constant or for the vector of the Riesz transforms, n ≥ 2, hold only for trivial weights. Limits of these methods (texts B4, B5, CS2 of the same target, 12:12 PT): for p ≠ 2 no tests on polynomials of a fixed degree characterize one Riesz transform; for homogeneous kernels the zeros decide whether such tests suffice; and for n ≥ 2 no condition of Cotlar–Sadosky type with finitely many multiplier operators (bounded homogeneous symbols, smooth on an open dense set) is a criterion, because it fails for the A₂ weights |x|^(−a), n − 2 < a < n, a > 0. Local tests (texts B7, B8 and B11 of the same target, 15:50 PT; sheet, Theorem 10): for every smooth kernel without zeros, all n, all 1 < p < ∞ and all pairs of locally finite measures, common point masses included, the local quadratic tests on indicators of cubes characterize boundedness; for p = 2 these are the two usual local tests. Kernels of constant sign (texts B12 to B14 of the same target, 17:57 PT; sheet, Theorems 11 and 12): for Ω ≥ 0 with zeros of finite order, for example the kernel |x_i−y_i||x−y|^(−n−1), all 1 < p < ∞ and all pairs of measures, boundedness is characterized by tests of single cubes on 𝟏_Q and on powers of linear functions times 𝟏_Q; so one Riesz transform is characterized for every p, if the sign of its kernel changes only finitely often on the two measures. For one Riesz transform, p = 2 and all pairs of measures the local tests on 𝟏_Q and (x_i−c)𝟏_Q for all cubes Q characterize boundedness (texts B3 and B9, 20:10 PT; sheet, Theorem 6(iv)). For one Riesz transform and p ≠ 2 tests on indicators and on the functions |x_i−c|^(p′−2)(x_i−c)𝟏_Q do not suffice (text B10, 18:12 PT; sheet, Theorem 9(v)). Open, for homogeneous kernels with zeros and two measures that are both not doubling: (1) p ≠ 2 and Ω changes its sign: already one Riesz transform and arbitrary pairs of measures; (2) p = 2, Ω changes its sign, and its zeros do not come from a polynomial factor, for example a zero of finite order at θ and none at −θ (n = 2, Ω(cos t, sin t) = 1+2 cos t); (3) zeros of infinite order, for every p, also if Ω ≥ 0 (if such a zero is regular, tests on polynomials do not suffice); (4) Ω ≥ 0 with a zero of finite order that is not comparable with a finite sum of powers of linear functions. Also open: local tests for kernels with zeros that change their sign, except one Riesz transform for p = 2; kernels with few derivatives; a criterion that is not formulated with tests. Papers: `two-weight-indicator-tests`, `two-weight-doubling-cotlar-sadosky`, `two-weight-polynomial-tests`, `two-weight-no-finite-certificate` and `one-riesz-transform-two-functions`, all final. `targets/sqg-gradient-growth-7` (N165): in the critical SQG equation, for data with |θ₀| ≤ M, the gradient can grow by a factor c_α·M^α for every α < 1 (before: α < 2/3), on the torus and on the plane; the upper bound is C·e^(CM), and it is open whether the growth is bounded by a power of M. With `targets/sqg-gradient-growth-8` (09:37 PT), no new bound: an exponent above 1 follows from a strong saddle that lasts and has fluid with values of θ that are not too small in front of it; the flow can produce the strong saddle (rate M^β·|∇θ₀|, since 11:37 PT for every β < 1, before for β < 2/3; `AUDIT_Hplus.md`), but as far as we know only where θ = 0; a single front gives at most M·log M. `targets/neighbour-tail-order-3` (N066): N neighbours of a basin force, outside a much smaller event, 3N/4 exponentially thin saddles, and thin saddles with near-connections of bounded length cost a factor C·exp(−cT) each, jointly, in regular cells; the bounds for the tail do not change, and one estimate for long near-connections is missing. With `targets/neighbour-tail-order-2` (08:53 PT) there are results for the model case with one saddle: exp(−CR^(8/5)) ≤ P(ϱ_z ≥ R) ≤ C exp(−R^(1+c)) for the distance ϱ_z to the farthest zero with a neighbouring basin; the bounds C exp(−T^c) and, above the level −T^c, C exp(−T/3) for long separatrices. Hostile audits and blind reconstructions of all statements (Proposition 25 of `constructor_A2_v2.md`, on which the upper bound for ϱ_z rests: since 09:26 PT, level 2). Missing for N_z: the joint estimate for N saddles; for one saddle: deep separatrices, and separatrices that are slow close to their end. No paper yet. Papers: `simon-one-critical-point`, `lin-conjecture-revolution`, `centres-of-convex-bodies` (version 2), `dilation-transport` (version 5), `riesz-max-principle` (version 2), `reflectionless-growth` (version 3), `reflectionless-products` (version 18), `pv-cauchy-structure` (version 2), `sidon-spectra-uniform`, `abn-constant` (version 2.0), `coefficient-problem-banach` (version 2.1), `turan-exact-l2`, `semi-one-sided-sharp`, `mps-critical-length-counterexample`, `projection-body-entropy`, `random-spectra-zygmund` (version 2.1), `sparse-information-loss-multilinear`, `leja-planar-sets`, `positivity-volume-smooth` (version 3), `trace-reconstruction-upper-bound`, `constant-maximal-sections-analytic`, `cantor-sums-algebraic`, `zygmund-union-few-scales` (version 1.1), `reflectionless-all-dimensions` (version 1.1), `reflectionless-scheme`, `nodal-domains-infinite-volume`, `nodal-domains-bounded` (version 1.1), `bilipschitz-factorization-perturbative`, `multilinear-llogl`, `zygmund-exponent-one`, `ad-regular-zbar-rigidity` (N053), `cww-structure`, `szego-all-weights`, `matrix-two-weight-cauchy`, `sparse-information-loss-different-weights`, `turan-measurable-progressions` (version 2.1 since 30 December; its Section 10 was added after the first audits and is verified by a blind reconstruction), `dilation-from-dimension-free` (version 1.1), `reflectionless-growth-small-order` (N055), `one-sided-uncertainty-distribution` (N130), `packing-cantor-sums-exceptional` (N191), `square-function-sio-averages` (N058, version 2.2), `abn-two-intervals` (N131, version 1.2), `lebesgue-definable-sparse-lines` (N223), `pv-cauchy-complex-atoms` and `pv-cauchy-level-domains` (N054, version 2 of both), `pv-cauchy-arcs` (N054, version 2.1), `turan-measurable-gaps` (N129, version 1.1), `coefficient-problem-reduction` and `coefficient-problem-martingales` (N141, N142, version 1.1 each), `zygmund-union-popular-differences` and `zygmund-union-transfer` (N132, version 1.1 each), `two-weight-quadratic-tests-line` and `two-weight-general-kernels` (N017), `nodal-four-arms` (N096, N091, N225, version 1.1), `one-sided-uncertainty-square-root` (N130), `heat-smoothing-one-logarithm` (N213, version 1.1), `reflectionless-mass-structures` (N060, version 2), `reflectionless-undulated-layers` (N060, version 1.1), `constant-maximal-sections-rotations` and `constant-maximal-sections-symmetry` (N110), `nodal-four-arms-projective` (N091, version 2.1), `reflectionless-near-integers` (N052, N047, version 1.1), `abn-short-intervals` (N131, version 1.1), `reflectionless-below-codimension-one` (N052, N047, version 1.1), `near-saddle-connections` (N066, version 1.1), `reflectionless-symmetry` (N060, version 1.1), `sqg-gradient-growth-2` (N165, version 1.1), `centres-planar-table` (N121), `dilation-only-segments` (N104, version 1.1), `sparse-maximal-function` (N028, version 1.1), `coefficient-problem-corrections` (N141, N142, version 1.1), `reflectionless-growth-all-radii` (N055, version 2.0), `centres-higher-dimensions` and `centres-two-distances` (N121, version 1.0 each), `zygmund-union-three-sums` (N132, version 1.1), `leja-graphs-cantor` (N162, version 1.1), `pv-cauchy-gluing` (N054, version 1.1), `coefficient-problem-finite-subsystems` (N142, N141, version 1.1), `heat-smoothing-iterated-averages` (N213, version 1.1), `heat-smoothing-gauss-space` (N213, version 1.0), `turan-constant-four-lists` (N129, version 1.1), `cauchy-combs` (N054, version 1.2), `zygmund-union-lambda-q` (N132, version 1.1), `a1-weak-type-exact` (N027, version 1.01), `riesz-max-principle-integers` (N047, N052, version 1.1), `reflectionless-codimension-one-growth` (N052, N051, version 1.1), `dilation-averages` (N104, version 1.0), `turan-constant-four-sets` (N129, version 1.1), `turan-canonical-mean` (N129, N125, version 1.0), `reflectionless-growth-remaining-orders` (N055, version 1.1), `riesz-comparable-balls` (N041, N045, N050, N052, version 1.1), `centres-circumcentre-high-dimensions` (N121, version 1.0), `constant-maximal-sections-su4` (N110, version 1.0), `two-weight-indicator-tests` (N017, version 1.02), `leja-superpolynomial-uniformly-perfect` (N162, version 1.0), `two-weight-doubling-cotlar-sadosky` (N017, version 1.03), `reflectionless-near-planes` (N045, N041, N050, version 1.1), `riesz-symmetrization-formula` (N041, N045, N050, version 1.1), `sparse-information-loss-different-weights-2` (N028, version 1.0), `reflectionless-near-planes-2` (N045, N041, version 1.0), `nodal-lines-topology-transport` (N091, version 1.1), `small-exceptional-sets` (N234, version 2.1), `one-sided-uncertainty-critical-distances` (N130, version 1.0), `two-weight-polynomial-tests` (N017, version 1.02), `two-weight-no-finite-certificate` (N017, version 1.0), `one-riesz-transform-two-functions` (N017, version 1.01), `dilation-homogeneous` (N104, version 1.0), `nodal-four-arms-projective-2` (N091, N096, N225, version 1.1), `leja-all-compact-sets` (N162, version 1.0), `coefficient-problem-type-2` (N141, N142, version 1.1), `heat-smoothing-duality-functional` (N213, version 1.0), `reflectionless-middle-range` (N052, N047, version 1.1), `cauchy-planar-flat-surfaces` (N054, version 1.0), `planar-flat-surface-embeddings` (N054, version 1.0), `a1-weak-type-definability` (N027, version 1.0), `reflectionless-every-dimension` (N052, N047, version 1.0), `cauchy-isolated-atoms` (N054, version 1.0) and `heat-smoothing-reversible-chains` (N213, version 1.0) are final (two independent paper audits each). Drafts, with two paper audits each running or pending on 31 December: none. Counted by a command at 05:50 PT on 31 December: 313 papers in the repository, 313 final and 0 drafts. N069 and N089 have two explicit examples (papers `sphere-skeletons` 3.1 and `spherical-harmonic-components` 1.3, each checked by a second reader). Literature: N189 and N190 (a) were answered for the pairs of integers by a preprint of S. Hokanson (22 December 2026; two readings, no gap), whose method gives all pairs of algebraic numbers (see above); both stay partial; the literature sweep of 29 December changed 22 sheets and 20 papers and no status besides N033, N034 and N113, and later N112 (record: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`; what its Sections 22 and 25 had left for later was done in the evening, with the exceptions named in LOG, entry of 18:47 PT). Older literature (64229bbff, 14:00 PT on 30 December): dated notes on 12 sheets and 4 papers, among them Tsirelson 1974 (N129) and Stepanov 1988 (N093); no status changed. Literature check up to the arXiv mailing of 31 December (fd705bf38, 20:32 PT on 30 December; `catalog/recheck/literature_2026_12_31.md`): nothing solves one of the 41 partial problems; new notes on the sheets N110, N155, N156, N164 and N230 and in the paper `bernstein-extremal-structure`; no status changed. Own derivations of that search that were never audited are candidates for an audit (table in the exchange folder, `integration/sweep_rest/TABLE.md`): first N138, the positive side; then N149 (Theorems D to G), N060, N132 and N233 (Theorem V), by-products for N141, N223 (Lemma W; a question of Bochkarev), N051 and N052 (s = 1).

In progress at 03:14 PT on 31 December 2026: N131, question (A) on pairs of finite unions, and papers on the partial results. The blind reconstruction of the theorem that finite unions are enough is complete since 03:40 PT: for the step on scales up to a power of T (Theorem A) two readers have, at level 2, each an own proof of the accounting step (reports in `targets/abn-exponent-8`, part A). What this paragraph named before is published: N131, versions 7 and 7b to 7d of the sheet (531985507, 01:40 PT; 0289da8c7, 02:51 PT; bced0092e, 03:48 PT; a3f505ef2, 05:01 PT), the paper on N213 (2d69dc26a, 02:59 PT), and three papers on N131 (`abn-exponent-near-interval`; 231f1b205, 11:12 PT; `abn-exponent-two-intervals`; 62eeed4ce, 05:06 PT; `sampling-continuous-part`; 4b6642c2f, 05:05 PT).

N134, solved on 29 December 2026 (`targets/semi-one-sided-7/AUDIT.md`): the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem (1993, Theorem 2.4) is superfluous; the theorem holds with e^(Cab), C an absolute constant. The tool is the inequality |f̂(−k)| ≤ exp(C_A(n + ∫log⁺|f|)), k ≥ 0, for functions in L² of the circle with at most n negative frequencies. Hostile audit VALID, blind reconstruction VALID with another proof. Still open beyond the question: the best constant, and the case with both conditions on half-lines (N130). The sheets N130 and N133 and four older papers have dated notes on it (`INTEGRATION.md`, sections (f) and (g)).

N234, solved on 29 December 2026 (`targets/small-exceptional-sets/AUDIT.md`): problem 6 of Nazarov's page has the answer yes. There is an absolute function B with B(0+) = 0 and sup_I|P| ≤ e^(B(|E|)n)·sup_(I∖E)|P| for all n, all real frequencies and all measurable E, for example B(x) = C(log log(1/x))²/log(1/x); the same in L^q. Hostile audit VALID, blind reconstruction VALID (level 2). As a bound for all n the rate is optimal up to (log log(1/x))² (B(x) ≥ c/log(1/x) is necessary). Open then, beyond the question: the best order for n → ∞, between 2√x and this function. Paper `small-exceptional-sets`: version 1, final, 18 pages. Two older papers have a dated note on it (`INTEGRATION.md`, Section 4). **30 December 2026, 12:14 PT: better rate** (`targets/small-exceptional-sets-2/AUDIT.md`): for n → ∞ B(x) = C·x^(1/21)·(log(e/x))^(2/3), and for all n at once B(x) = C/log(1/x), which is the right order. Hostile audit VALID, blind reconstruction PROVED (level 2). Paper: version 2 (27 pages) with a new Section 9, final since 12:35 PT (two independent paper audits for each of the two versions); `turan-small-sets`, `turan-small-sets-2` and `zygmund-exponent-one` have a dated note on it. Open: the right power of x, between 1/21 and 1/2; a linear rate at the centre; complex exponents. **14:37 PT: version 2.1 of the paper** (commit aec80ad7a, stays final): for fixed q < ∞ a power of x is possible in the L^q norms for all n, without an error term (Remark 9.12(d); second reading VALID). So for all n at once the order 1/log(1/x) is necessary only for the sup norm, or if the constant shall not depend on q.

N138, disproved on 29 December 2026 (`targets/mps-critical-length-2/AUDIT.md`): the inequality of McGehee, Pigno and Smith for 1-separated real frequencies, which Nazarov proved in 1995 on intervals of length Δ > 1, fails for Δ = 1, already for real coefficients and rational frequencies, and for every δ > 0 all gaps can be required to lie in [1, 1 + δ]. Hostile audit VALID, blind reconstruction VALID with another example. Still open beyond the question: the order of the loss, and which sets of frequencies have the inequality at Δ = 1. Paper `mps-critical-length-counterexample` (version 1.0, 10 pages): final, two independent paper audits.

N233, solved on 29 December 2026 (`targets/random-spectra-compactness/AUDIT.md`): problem 5 of Nazarov's page has the answer yes, for every p < 1. There is a function F > 0, which depends only on p, such that with probability tending to 1 the inequality ∫_E|P|² ≥ F(μ(E))·∫|P|² holds for all polynomials P with spectrum in the random set A_n of n^p frequencies up to n and for all measurable sets E of positive measure, which may depend on A_n and on P. Two independent proofs of the decisive dimension bound, both hostile audits VALID; blind reconstructions of all claims at level 2 and at level 1: proved. Still open beyond the question: the true order of F. Paper `random-spectra-zygmund` (version 2.1, 34 pages): final, passed two independent paper audits. The sheets N127 and N132 and two older papers point to this answer (`INTEGRATION.md`, parts (c) and (d)).

N034, solved on 29 December 2026 (`targets/cww-structure`; status panel 3 of 3, `catalog/recheck/panel_N034_A.md` to `panel_N034_C.md`): complete description of the Chang–Wilson–Wolff Bellman function 𝔹 on (1,√3) by its extremal splittings, computer-assisted, no closed formula. One interval I_s for every dyadic rational s > 0, disjoint, with dense union; a point of I_s has exactly one extremal splitting, with its ends in the intervals of the two dyadic neighbours of s (for an integer s: in I_(s−1) and beyond √3), the other points have none; this gives a recursion with an error O(16^(−n)). Hostile audit valid with fixes, blind reconstruction of level 1 complete. The constant c (N033) and the values at infinitely many points were found first by L. Eriksson. Not known: a closed formula for the ends of the intervals, a proof without computer, explicit constants. Paper `cww-structure` (27 pages): final, passed two independent paper audits (record of the checks: `targets/cww-structure/AUDIT.md`).

N105, partial again since 31 December 2026, 05:27 PT; settled for n = 1, open for n ≥ 2 without localization. The label “solved as printed” (from 29 December, 19:09 PT) was a decision on the reading of the source by three readers (3 of 3; `catalog/recheck/panel_N105_A.md` to `panel_N105_C.md`), not a new theorem. Two new readers who applied the stricter rule of 30 December voted for “partial” (`catalog/recheck/strict_1231_3.md`, `strict_1231_8.md`; 65:35 and 70:30): for n ≥ 2 the proof is a localization argument, the method that the source uses “instead” of transference plans, and no theorem has removed this objection. Sharp dilation-type inequalities can be reached by transference plans: for n = 1 with the increasing map and without localization, for n ≥ 2 with Monge's map, where the proof is also a localization argument. Open, and the reason for the label: a proof for n ≥ 2 that does not split μ into measures on segments. The duality of 29 December (`targets/dilation-needles-forced`, hostile audit and blind reconstruction passed) describes which segments suffice for the sharp inequality, and in some strictly convex extremal cases the parts of the needles of localization outside C are forced; it does not decide this open point.

N082, solved on 29 December 2026 (`targets/bilipschitz-factorization-literal/AUDIT.md`): the question of Nazarov, Polterovich and Sodin (2005, Section 7.1) whether the map h in the factorization F = φ·(U∘h) can be chosen C¹ or Lipschitz with controlled differential has the answer yes. For ‖q‖ ≤ ε₀ every solution F ≢ 0 of ΔF + qF = 0 in the unit disc has such a factorization with a C¹ diffeomorphism h, ‖dh − I‖ ≤ C‖q‖, and a positive function φ, |φ − 1| ≤ C‖q‖, that depends on F. Two written proofs, both hostile audits VALID; blind reconstruction of level 1 complete, with a third proof. Not answered: the version in which φ is a positive solution of the same equation, chosen after F; for φ given before F the answer is no (`targets/bilipschitz-factorization-2`, `-3`). Paper `bilipschitz-factorization-perturbative` (23 pages): final, passed two independent paper audits. The sheet N081 and the papers `local-asymmetry-sharp` (1.4) and `bilipschitz-factorization` (2.3) have dated notes on it.

N084, partial again since 31 December 2026, 05:27 PT: part (b) asks for the optimal lower bound for eigenfunctions on smooth manifolds of dimension n ≥ 3, and for smooth metrics only the range of its exponent is known. Two new readers with the stricter rule of 30 December voted for "partial" (65:35 and 70:30; `catalog/recheck/strict_1231_4.md`, `strict_1231_6.md`). From 29 to 31 December it counted as solved, by a decision on the printed text (3 of 3; `catalog/recheck/panel_N084_A.md` to `panel_N084_C.md`) after the theorem of 29 December for smooth metrics (`targets/positivity-volume-smooth`, hostile audit and blind reconstruction passed). Harmonic functions: the optimal bound (log β)^(1−n) is due to Z. Wang (preprint, September 2026). Eigenfunctions, n ≥ 3: the logarithmic bound of the source on surfaces extends to real-analytic metrics, with the optimal order, and does not extend to smooth metrics, where the positivity set can fill as little as the fraction λ^(−c) of a ball at the wavelength scale. Open, and the reason for the label: the best exponent for smooth metrics, between c(n) and (n − 2)/4.

N133, solved on 29 December 2026 (`targets/zygmund-exponent-7/AUDIT.md`): the optimal exponent in Nazarov's quantitative Zygmund theorem is β* = 1. For all measurable sets E and all spectra Λ with R(Λ) ≤ R: log C(E,Λ) ≤ C·(R/μ(E))·log^17(2eR/μ(E)), C absolute (log^20 in the first proof). So log^s(1 + 1/|f|) is uniformly integrable for all f with spectrum in Λ exactly for s < 1. The main tool, a local estimate for sums of n exponentials with real frequencies, has three written proofs, each with a valid hostile audit, and a blind reconstruction of level 2; the reduction has a hostile audit and a blind reconstruction of level 1. Open beyond the question: whether the logarithms are needed. The sheets N128, N127, N132, N233 and N080 have dated notes on it; the powers in Havin's question (N128) are settled by it. Paper: `zygmund-exponent-one` (24 pages), final.

N013, partial again since 31 December 2026, 05:50 PT, with a new partial theorem (`targets/almost-intertwiners-testing/AUDIT.md`, `targets/almost-intertwiners-compact/AUDIT.md`); the label was "solved in the sense of the source" from 29 to 31 December (panel of three readers, 3 of 3, `catalog/recheck/panel_N013_A.md` to `panel_N013_C.md`). The source asks an open-ended question ("what can be said about Z if it almost intertwines two singular unitary operators?") and defines "almost" by a compact operator; the criterion covers finite rank only. For this reason two readers with the stricter rule voted for partial, 60:40 and 70:30 (`catalog/recheck/strict_1231_1.md`, `strict_1231_5.md`). With the new Part E two of three voted for solved (70:30, 65:35), one for partial (60:40; `catalog/recheck/panel_N013_E_1.md`, `_4.md`, `_5.md`); three of three were asked for. Part E: Z has a compact commutator if and only if its blocks between disjoint arcs are compact (Kasparov's lemma, known); exactly when this means "exact intertwiner plus compact operator" (then finitely many explicit conditions decide which commutators occur); otherwise, already for trace class, the question which commutators occur contains the question which sequences of arbitrary matrices are bounded. Open: a criterion in terms of the spectral measures for infinite rank; Part E does not exclude one. Theorem of 29 December: for every finite rank r an operator with a given commutator of rank r exists if and only if the regularized Cauchy transforms between the two r×r matrix spectral measures are uniformly bounded on indicators of arcs times constant vectors; a joint Poisson-A₂ condition follows. The best factors grow at least like log r; for trace class commutators of infinite rank these tests are not sufficient. With tests on polynomials of degree at most one: two hostile audits VALID, blind reconstruction with a second proof; constant vectors, log r and infinite rank: two independent paper audits. Paper: `matrix-two-weight-cauchy` (23 pages), final. Rank one is settled in the literature.

N149, partial again since 31 December 2026, 05:27 PT (`targets/szego-all-weights/AUDIT.md`). Open: for many weights, for example (x − √2)⁶ and (2 − x)⁴(2 + x)², a condition as explicit as Simon's. The label was "solved" from 29 to 31 December (panel of three readers, 3 of 3, `catalog/recheck/panel_N149_A.md` to `panel_N149_C.md`); two new readers, who applied the stricter rule that an earlier objection must be removed by a theorem, voted for "partial", 65:35 each (`catalog/recheck/strict_1231_3.md`, `strict_1231_7.md`). It is a judgement call, because the source states a belief and no precise conjecture. For every polynomial weight A ≥ 0 there is an exact condition on the coefficients for the sum rule functional of a Jacobi matrix to be finite, with the quadratic condition of the source as its linear part, and the complete list of the weights for which the quadratic condition and one ℓ^r condition suffice. For many weights the condition is not as explicit as Simon's; the readers of the first panel made it a condition that this is said next to the label. Hostile audit VALID, two blind reconstructions of level 1. Earlier the same day: Simon's conjecture on the circle for one critical point of any order (`targets/simon-one-critical-point`).

N028, partial again since 31 December 2026, 05:27 PT (`targets/sparse-information-loss-5B/AUDIT.md`, `targets/sparse-information-loss-5/AUDIT.md`): an open-ended question and a judgement call. The question on the sheet names classes that are not covered: above all the most usual bilinear case (all components of the bilinear Riesz transforms together, different weights, n ≥ 2), and also target exponents p ≤ 1, weak-type and endpoint bounds, and matrix weights. Two readers with the strict rule of 30 December voted for partial, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`). From 29 to 31 December the label was solved, by a panel of three readers, 3 of 3 (`catalog/recheck/panel_N028_A.md` to `panel_N028_C.md`), after six earlier votes for partial. Lerner and Nazarov ask how much information is lost when Calderón–Zygmund operators are replaced by sparse operators. For all operators together nothing is lost (known in substance). Against the natural families of m-linear Riesz transforms a power of the characteristic of the weights is lost, and for target exponents p > 1 the exact exponent is found except in some cases, which must be named next to the label: all components together with different weights if m = 2 and n ≥ 2 (for p = 2, p₁ = p₂ = 4 the exponent lies between 1/6 and 1/5), and for some exponents with min(p′, p₁, …, p_m) > 2 if m = 3 or m = 4; all components, one weight, n ≥ 2, p < 2, mp < 2 + p′, except n = 3, m = 2; p ≤ 1; matrix weights. For m = 2, n = 1, all components and different weights the exponent is exact, too. Added on 30 December (`targets/sparse-maximal-function/AUDIT.md`; hostile audit VALID, blind reconstruction PROVED at level 2): for bilinear operators on the line and one bounded function without weight nothing is lost, for any two weights and 1 < p < ∞; for n ≥ 2 and all components together this is open. Added at 10:49 PT (`targets/sparse-information-loss-6/AUDIT.md`; hostile audit VALID, blind reconstruction PROVED at level 1): for different weights and all components together the exact exponent for all m ≥ 5, and for m = 3 and m = 4 under a condition on the exponents; the best power of the norm, 1 + 1/(m+1) for all p ≥ 2; for one weight and p < 2 the bounds known on the line hold in every dimension if the weight is flat. Paper `sparse-information-loss-different-weights-2` (15 pages, version 1.0, final). Added at 12:16 PT (text A6; hostile audit VALID, blind reconstruction PROVED at level 2; computer-assisted): one weight, p < 2, m = 2, n = 3, all sparse families, the same exponents as on the line. Claimed only, and marked so on the sheet: the same for n = m = 2 (text A4: hostile audit VALID, no blind reconstruction). A half-page argument that derives it from n = 3 (`targets/sparse-information-loss-6/note_descent.md`) needs one more reader.

N053, solved on 29 December 2026 (`targets/ad-regular-zbar-4/AUDIT.md`): the answer is no. Jaye and Nazarov asked for an AD-regular measure in the plane with purely unrectifiable support for which the singular integral with the kernel z̄/z² is bounded on L². There is none: if this operator is bounded for an AD-regular measure μ, then μ is uniformly rectifiable; the converse is a known theorem of David. The same if only T_μ(1) is bounded off the support, the condition printed in the source. Two hostile audits VALID; two blind readers proved the new step (Theorem Y) from the list of its key statements (level 2), but not from the theorem alone (level 1). Open beyond the question: the real part of the kernel, higher dimensions. If the lower density is only positive almost everywhere, the same seems to hold, by a known lemma (remark of 31 December, not audited; Section 9 of the audit file). Paper: `ad-regular-zbar-rigidity` (version 1.0, 32 pages), final after two independent paper audits.

N058, partial again since 31 December 2026, 05:33 PT (`targets/riesz-implications-2/AUDIT.md`); settled for all integers s, and for non-integer s if d ≤ 62, s ≤ 15 or s ≥ d − 15; open for the other non-integer s, where our proof goes through a quantity that is comparable to the Wolff energy, that is, to (iv). The label “solved in the sense of the source” (from 29 December, 23:31 PT) was a judgement call of a panel (3 of 3, each about 70:30; `catalog/recheck/panel_N058_A.md` to `panel_N058_C.md`), after three earlier votes for partial. Of three new readers who applied the stricter rule of 30 December two voted for partial (`catalog/recheck/strict_1231_7.md`, `strict_1231_9.md`; 60:40 and 65:35) and one for solved (`catalog/recheck/strict_1231_2.md`; 65:35): the main objection of the panel was outvoted, not removed by a theorem. Jaye, Nazarov and Tolsa ask for a proof of (iii) ⇒ (ii) or of (ii) ⇒ (i), square function and singular integrals, "without going through (iv)", the Wolff and Jones energies. For all 0 < s < d the square function of a measure bounds all singular integrals with smooth odd kernels, and the energies are not used; the proof uses compactness. Main objection of all three readers of the first panel, and the reason for the label now: for non-integer s the quantity in the middle, a square function of averages with radial cancellation, is comparable to the Wolff energy. Without compactness the proofs cover d ≤ 62 (integers s: d ≤ 64), s ≤ 15 and s ≥ d − 15 (before 21:10 PT on 30 December: d ≤ 58 and 14; the new steps are computer-assisted). Two hostile audits VALID WITH FIXES (carried out), two blind reconstructions PROVED at level 1. Paper: `square-function-sio-averages` (version 2.2, 23 pages), final after two independent paper audits.

N055, solved since 30 December 2026 (`targets/riesz-growth-remaining-orders/AUDIT.md`, `targets/riesz-growth-all-radii/AUDIT.md`); panel of three readers, 3 of 3, about 85:15, 75:25 and 70:30 (`catalog/recheck/panel_N055_G.md` to `panel_N055_I.md`). Label: yes, for all s ∈ (1, d − 1), integer or not, with an ε > 0 that depends only on d and s; the strong form ε = s/2 (growth like R^s), in which the authors are especially interested, is open. This is Question 10.4 of Jaye and Nazarov: there is ε = ε(d, s) > 0 with μ(B(0, R)) ≥ R^(s/2 + ε) for all large R, for every nonzero measure μ with μ(B(x, r)) ≤ Λr^s that is reflectionless for the s-Riesz transform. For s = 2 and s = 4 the number ε is not explicit. Papers: `reflectionless-growth-all-radii` (Part I, 38 pages) and `reflectionless-growth-remaining-orders` (Part II, version 1.1, 48 pages), both final. An optional improvement of the exponents for s ≥ 7 (option O1 in `STATUS.md` of Part II) is not taken.

N162, solved on 30 December 2026, answer no (`targets/leja-general-2/AUDIT_U.md`; an open-ended question and a judgement call; panel of three readers, 3 of 3, each 80:20, `catalog/recheck/panel_N162_A.md` to `panel_N162_C.md`): the bounds of Andrievskii and Nazarov for the Lebesgue constants of Leja points on the line do not hold for all uniformly perfect sets in the plane. The source states no conjecture; it says that it is unclear how to generalize the technique. Subexponential growth remains true in the plane (Totik 2023, not a result of this project). Polynomial growth is false in general: there is a uniformly perfect compact K, totally disconnected, such that for every Leja sequence of K and every A > 0 one has Λ_n ≥ n^A for infinitely many n. Checks: two hostile audits, both valid, and two blind reconstructions at level 2 (the statements of the lemmas were given). One of the two readers had tried before from the theorem alone and found neither a proof nor a counterexample; so there is no blind reconstruction at level 1. Connected sets (30 December 2026, 16:25 PT; `targets/leja-general-3/AUDIT.md`, sixth part; hostile audit valid, blind reconstruction at level 1; one inequality certified with ball arithmetic; not in a paper): polynomial growth is false also on a continuum, for the Leja sequences themselves: one continuum K and one first point ξ such that every Leja sequence of K with the first point ξ satisfies Λ_n ≥ n^A/diam K for every A and infinitely many n. There is also such a continuum for all Leja sequences with |x_0| = max_K|z|, and for all first points in a dense G_δ subset of the boundary, with the rate named next (19:40 PT, `targets/leja-general-3/AUDIT.md`, ninth part; hostile audit valid, blind reconstruction at level 1; not in a paper). With a rate (16:25 PT, `targets/leja-general-3/AUDIT.md`, seventh part; hostile audit valid with two fixes, carried out; blind reconstruction at level 1, without the computer-assisted inequality; not in a paper): one continuum and one first point with Λ_n ≥ exp(c (log n)^(5/4) (log log n)^(−1/2))/diam K for infinitely many n. For τ ≤ e^(−6) also, without computation, one continuum with one infinite τ-quasi Leja sequence, and closed Jordan domains with analytic boundary with finite sequences (14:38 PT, fifth part; hostile audit valid, blind reconstruction at level 1). Bounded turning (16:25 PT, `targets/leja-general-3/AUDIT.md`, eighth part; hostile audit valid; blind reconstruction at level 1; not in a paper): for every A a continuum whose complement is a John domain with constant ≤ C·A², and a first point, such that all Leja sequences with this first point satisfy min_(k<n)|w_n'(x_k)| ≤ n^(−A)‖w_n‖_K for infinitely many n; so a polynomial bound for this class cannot have a uniform exponent. Closed quasidiscs (19:40 PT, ninth part; hostile audit valid, blind reconstruction at level 1; not in a paper): the same for closed quasidiscs and quasicircles, with a constant that depends only on A, and for all Leja sequences with |x_0| = max_K|z|. True for all uniformly perfect sets is Λ_n ≤ exp(C log² n · (1 + log log n)⁷) (30 December 2026, 14:38 PT; fourth part; hostile audit valid, blind reconstruction at level 2; not in a paper; for continua C depends only on τ). Before: exp(C log³ n · log log n) (11:32 PT; third part; hostile audit valid, blind reconstruction at level 1) and exp(C log⁴ n). The bound of 11:32 PT follows from a bound for every infinite compact set, in which the exponent n − 1 of the trivial bound (diam K/δ_n)^(n−1) is replaced by C(τ) log² n · log(2 + log n), δ_n = smallest distance of the points; paper `leja-all-compact-sets` (15 pages, final, two independent paper audits), also with weighted Leja sequences and the size of the Key Lemma quotient. The growth is polynomial for finite unions of segments, C^{1,α} curves and quasiconformal images of the Cantor set. Open: a continuum for which every first point is bad; polynomial growth for each single quasicircle (a uniform exponent is impossible), Lipschitz graph and curve with cusps, for every τ; the largest possible growth, between exp(c (log n)^(5/4) (log log n)^(−1/2)) and exp(C log² n · (1 + log log n)⁷) (a question of our own, not of the source); a geometric condition equivalent to polynomial growth. Paper: `leja-superpolynomial-uniformly-perfect` (28 pages, version 1.0, final, two independent paper audits).

Fixed decisions (review of pull request #9, 30 December 2026, entered at 10:27 PT). N055 stays solved. N054 was to stay partial unless the complex case is proved and audited; this is done (Theorem 2 of the sheet), and Theorems 3 and 4 answer the reason of the later votes, the atoms: a criterion if all ends are isolated, and in general no Borel condition; the case between is open and stands in the label; from 22:17 PT on 30 December to 06:30 PT on 31 December N054 was solved, as an open-ended question; then it was set back to partial by a decision on pull request #10: the open case counts, and Theorem 3 and a part of Theorem 4 (g) have no audited paper. New votes alone do not change this. N104 stayed partial, because the derivation known then did not need the dimension-free inequality; since 12:21 PT it is solved by a new theorem in which the dimension-free inequality is the only inequality that is used. The objection of the review is stated and answered on page 1 of the sheet; the new label was not reviewed again, and Paata Ivanisvili can still decide otherwise. The index (README, REPORT, OPEN_STATUS) is up to date for N104 since 12:28 PT (commit 28ae0d3f2), and so was the text of pull request #9, which names N104 first and asks for his decision. Pull request #9 was merged by Paata Ivanisvili at 15:32 PT on 30 December (main is 8abd88bf7), with N104 as solved and without a written comment on it. Results after that go to pull request #10, from the same branch. Partial at 22:17 PT, 40 problems, by a command: N010, N017, N027, N041, N045, N047, N050, N051, N052, N060, N066, N069, N088, N089, N091, N093, N096, N100, N108, N110, N121, N122, N129, N130, N131, N132, N141, N142, N156, N164, N165, N189, N190, N191, N203, N207, N213, N223, N225, N230.

Strict re-reading (31 December 2026; commits 94675a022 and dca50c101 (N028, N084, N105 and N149, 05:27 PT), 9106c66f7 and 2f9e992b3 (N058, 05:33 PT) and 1c5ada82e (N013, and the corrected texts)). The review of pull request #9 measured N054 and N104 by a stricter standard than the panels before it. Since 30 December this standard is written down (rules 8 to 10): every class that the statement on the sheet or in the catalogue names must be covered; an earlier objection must be removed by a theorem, not outvoted; if in doubt, partial. On 31 December the 16 disks of this run that had become green before that, except N055, were measured by it, each by two readers who did not know each other’s vote, N019 and N058 by a third one (reports `catalog/recheck/strict_1231_1.md` to `strict_1231_9.md`; all votes in `catalog/recheck/LOG.md`). N013, N028, N058, N084, N105 and N149 are partial again: both readers voted for partial, for N058 two of three. N019, N034, N053, N082, N133, N134, N138, N162, N233 and N234 stay as they are. On N013: Part E of the sheet (new, 31 December): Z almost intertwines U_1 and U_2 if and only if its blocks between disjoint closed arcs are compact (Kasparov’s lemma, known); this means “exact intertwiner plus compact” only in a trivial case, which is determined, and in this case finitely many explicit conditions decide which commutators occur (part (v)); in all other cases every bounded sequence of matrices occurs in such operators, with commutators of arbitrarily small trace norm, so a criterion for the commutators that occur would have to decide which sequences of matrices are bounded. In these other cases it does not say in terms of the spectral measures which commutators occur. With Part E, (i) to (iv), two of three readers voted for solved (reader 1 green 70:30, reader 4 half 60:40, reader 5 green 65:35; `catalog/recheck/panel_N013_E_1.md`, `panel_N013_E_4.md`, `panel_N013_E_5.md`); three of three were asked for, so the label is partial; part (v) was added after the votes. The objection that remains: the source names criteria of two-weight type as the kind of answer that it expects, for infinite rank none is known, and Part E does not exclude one. N055 was decided by the review itself; N054 and N104 were voted on by the stricter rule. No older theorem, proof or check changed. The 96 disks that were green before 28 December were read by the same rule, one reader each, no label changed: 66 pass, 30 leave a doubt. Eight of them, with at least 60:40 for half, have a second reader and wait for the decision of Paata Ivanisvili: N029, N031, N092, N095, N127, N179, N188, N214 (table: `catalog/recheck/strict_1231_older_disks.md`). As before: new votes alone do not change these labels, a new theorem can; Paata Ivanisvili can decide otherwise on each of them. Partial now, 46 problems, by a command: N010, N013, N017, N027, N028, N041, N045, N047, N050, N051, N052, N058, N060, N066, N069, N084, N088, N089, N091, N093, N096, N100, N105, N108, N110, N121, N122, N129, N130, N131, N132, N141, N142, N149, N156, N164, N165, N189, N190, N191, N203, N207, N213, N223, N225, N230.

N054, partial again since 31 December 2026, 06:30 PT, by a decision on pull request #10: one case with atoms is open (at least two ends, of which finitely many, but at least one, are limits of other charges, with several embeddings), and Theorem 3 and a part of Theorem 4 (g) have no audited paper; from 22:17 PT on 30 December until then it was solved, as an open-ended question (`targets/cauchy-transform-zero-8/AUDIT.md` to `-12/AUDIT.md`; positive measures: `-7/AUDIT.md`): Theorem 2 of the sheet describes all finite complex measures ν with C(ν) = 0 |ν|-almost everywhere, positive or not, with or without atoms, of any total mass. For all θ outside of a countable set e^{iθ}ν is given, uniquely, by a planar flat surface with a half-turn, a sign of finite variation on it, whose jumps are the measure off its atoms, and an embedding of the surface into the sphere. Without atoms this is an exact parametrization with no equation left (surfaces with no end, or one end sent to ∞); with atoms one equation is left at every atom, which in general cannot be read off from the surface and the sign. Every connected surface has an embedding; it is unique up to Möbius maps if and only if every holomorphic function with a finite Dirichlet integral is constant. For typical solutions in the sense of Baire the embedding is unique, and for typical positive ones the comb of Theorem 1 determines the measure (P = Q). What is missing, and must be named: it is a parametrization, not a test; the embedding contains the measure, and all embeddings are not described if there are several; it is not decided which surfaces have a sign of finite variation; for purely atomic measures the theorem adds nothing to the definition. Do not write that all solutions are given by free data. Which sets carry complex solutions, and on which sets the equation forces ν = 0 for all complex measures, is answered by older theorems ((4), (I)(d) of the sheet); for positive measures without atoms no Borel condition on compact sets decides it ((E)(a)). Theorem 3 (`targets/cauchy-transform-zero-10/AUDIT.md`, `-11/AUDIT.md`), in general: no Borel condition on the surface and the sign decides for all connected surfaces, and no Borel condition on the folded comb decides for all combs with (T*), whether there is an embedding that satisfies the equations at all atoms; for point charges alone, complex, real or positive, no Borel condition on an infinite sequence of points decides whether they are the atoms of a solution; no Borel condition decides whether a compact set on the real line is the support of a positive solution. For a given measure the equations are a Borel condition. Theorem 4 (`targets/cauchy-transform-zero-12/AUDIT.md`), if all ends are isolated (the atoms, and ∞ if ν(ℂ) ≠ 0; for combs: all atoms): a criterion. (a) Two ends. The second coefficients of all normalized embeddings at an isolated end fill a closed disc with the centre −(p+p′) and the radius p−p′; the numbers p, p′ come from two linear extremal problems on the double cover of the surface that is branched at the two ends. There is a solution with exactly this one atom and ν(ℂ) ≠ 0 if and only if |p+p′| ≤ p−p′, and then one is explicit. For exactly two atoms and ν(ℂ) = 0 the condition is one equation between three coefficients of one embedding. (b) Any number of isolated ends. The normalized embeddings form a compact set, so it is enough that for every finite set of ends there is an embedding that satisfies the equations there. (c) The criterion. If the surface is open almost everywhere (almost every point has a neighbourhood that is an open piece of a Riemann surface, for example if supp ν has area 0), there is a solution if and only if for every N a finite system of polynomial inequalities of Grunsky's type can be satisfied together with the equations at the atoms; the data of the systems come from linear boundary value problems on the surface. For arbitrary connected surfaces there is a countable list of tests with integrals, which is necessary and sufficient, too; the equations hold in them up to 1/n; it is close to the definition of a balanced embedding and not a test that one would carry out. (d) For connected surfaces with isolated ends it is a Borel condition; for infinitely many ends that are not isolated there is in general none, Theorem 3. (e) The same is true for folded combs whose atoms are all isolated, so for positive measures, also if the support is not compact; but then (c) holds with the tests with integrals only, because the finite systems are not defined. (f) For three atoms the set of the possible vectors of second coefficients is in general not convex, and already for one atom no finite part of the systems in (c) is enough. (g) Several components, all ends isolated. If all components are open almost everywhere and at most one of them has infinitely many ends, they do not hinder one another: there is a balanced embedding if and only if every component has one that leaves a disc free, and every component, with at most one exception, has a bounded one; for one component this is decided by finite systems similar to those in (c). If two components have infinitely many ends, they can hinder one another. In general there is a criterion on all components together: finite polynomial systems if all components are open almost everywhere, tests with integrals for all surfaces, both with a bound for every component that does not depend on N or n. Limits that must be named: open are a criterion, or a proof that there is none, for at least two ends (atoms), of which finitely many, but at least one, are limits of other charges, if there are several embeddings (two cases are settled: if ∞ is the only such end, one atom, and combs); which surfaces have a sign of finite variation; all embeddings of a surface that has several; a list by free data, for the embedding cannot be chosen and contains the measure; the proofs of Theorem 3 use infinitely many atoms, for surfaces and combs some of them limits of others; if the embedding is unique up to Möbius maps, there is a balanced one if and only if one point is the balance point of all ends, except of an end that lies at this point, and the limits in the equations exist after this point has been sent to ∞; criteria that are not Borel and other parametrizations are not excluded; for positive measures the theorem is on the combs, and the surfaces of real measures are not treated. Do not write "no Borel condition" without "in general"; for connected surfaces, and for combs, with isolated ends there is one; for several components this is not proved. Do not write "if all atoms are isolated" where ν(ℂ) ≠ 0 and the support may be unbounded: it must be "all ends", except for combs. Label: solved since 22:17 PT, as an open-ended question, for all finite measures, positive or complex, with the limits named here. Sixth round: The six readers of the fifth round read a copy of the sheet without a label, with Theorem 4 (a) to (g), and the record of its checks, not the proofs (30 December 2026, 21:44 to 21:57 PT; md5 of the tex file 169475bfab0998a1a9f70629bb01cc4b). All six voted for “solved, as an open-ended question”: A about 75 to 25, B 80 to 20, C 75 to 25, G 65 to 35, H 75 to 25, I 67 to 33; their first opinions, before they opened the reports of round five, had been “solved”, too: A, B, C the same, G 58 to 42, H 72 to 28, I 65 to 35 (`catalog/recheck/panel_N054_v6_A.md`, `_B.md`, `_C.md`, `_G.md`, `_H.md`, `_I.md`). G, the only one who had voted for “partial” in the fifth round, had written then that a criterion for surfaces and combs with isolated ends would change his vote. Disclosed by the readers: the folded comb goes back to a sketch in an early report of C, and H had proposed the statement of Theorem 4(a) in the fourth round; neither took part in the proofs. In both rounds the task named the label of that time, “partial”; the catalogue with the result of round five belonged to the material of round six, and B and G say that they knew the result from it; G writes that no reason of his uses this. *The strongest objections, as the readers wrote them down themselves:* with atoms the equation of the problem is still in the list. The solutions form a Borel set, so Theorem 3 excludes no other description; what is given is “a structure theorem, not a characterization” (G). The sheet itself asks for a list by free data, and this is not one, also not without atoms: the embedding cannot be chosen, and nobody can say which surfaces have a sign (B). Between Theorems 3 and 4 a case is open, which a strict reader can call a class that is not covered (A, I); its first example is simple, one atom at which a density accumulates (H). For several atoms the criterion is an infinite sequence, and for general surfaces it is close to the definition. The list of open points is long for a solved problem (H). *Their answers:* every solution is in the list, and every class that the problem names has a theorem; what the fifth round had named as missing for the label, a condition for isolated ends and, in the negative, an answer for the positions of positive point charges (Theorem 3(e)), is proved, though the condition is not explicit if there are several atoms; not proved are a list by free data, one of two alternatives of G, and a criterion for one atom at which a density accumulates; what is open has to stand next to the label. *What would bring votes back to “partial”:* an error in Theorem 2, 3(a), (b) or 4, the decision that the open case counts, or a label without its limits. After the vote the sheet was changed at places that the readers had named: the wording; the explicit embedding in Theorem 4(a) and the definition of “open almost everywhere” on the surface were added (`note_open_almost_everywhere.md`: it agrees with the definition in the texts; checked by one reader). The paragraphs on the votes were completed, too. Checks of Theorem 4: two ends: two hostile audits, which together cover the proof (they found one missing hypothesis, that the sign has no jumps near the atom; it was added), and two independent reconstructions from the statements alone (level 1). Compactness, the criterion for all connected surfaces, the polynomial inequalities, the Borel condition, and the propositions on simpler criteria: one hostile audit and one independent reconstruction (level 1) each; one audit found a gap in the text of the proof of the Borel condition and closed it. The same for combs. Several components: two hostile audits, each of one half of the text, and two independent reconstructions of the same halves from the statements alone (level 1); one hypothesis was added in a statement on one component. Fifth round: Six readers read a copy of the sheet with Theorem 3(a) to (c) and without a label (the statements and the record of the checks, not the proofs; tex md5 85556ddab8c1115e68d29714dd1fdc49); (d) and (e) were in their checks then and were not counted. A, B and C, readers of the first three rounds, voted 3 to 0 for “solved”, each with about 65:35 (`catalog/recheck/panel_N054_v5_A.md`, `_B.md`, `_C.md`). G, H and I, the readers of the fourth round, who had voted for “partial” because of the atoms, voted 2 to 1 for “solved”: H and I for “solved” (about 65:35 and 60:40; for I 62:38 stood here before, from an earlier state of his report), G for “partial” (about 65:35) (`panel_N054_v5_G.md`, `_H.md`, `_I.md`). Together 5 to 1 for “solved”. For a change of the label all six votes are needed, so it stayed partial then. *The strongest objection*, the reason of reader G and named by others, too: Theorem 3 is on surfaces and combs, the data of our own parametrization, and not on the measures, for the solutions themselves form a Borel set (two readers of 22 December had rejected (E)(a) as an answer for this reason); and its proof for them needs atoms that are limits of other atoms, so for a few atoms with a density a criterion is neither given nor excluded. The vote of G would change with a criterion for surfaces and combs with isolated atoms, or with a list of the solutions with atoms by free data. C, H and I add that an error in Theorem 3 would bring their votes back to “partial”. Fourth round (Theorem 2 without Theorem 3): 3 to 0 for partial, only because of the atoms (`panel_N054_v4_A.md` to `panel_N054_v4_C.md`). From 07:09 PT to 10:26 PT on 30 December 2026 the label was solved for finite positive measures (vote 3 to 0, `panel_N054_v3_A.md` to `panel_N054_v3_C.md`, after eleven earlier votes for partial and one for solved); the review of pull request #9 set it back, because the problem includes complex measures (Melnikov, Poltoratski and Volberg, 2008, p. 290). Theorem 1 of the sheet (positive measures): exactly one folded comb and one embedding of it; without atoms exactly the combs with one condition occur; for compact support two linear minimum problems on the comb decide whether the comb alone determines the measure up to z ↦ az+b; not described there: all embeddings of a comb that has several; at every atom the equation itself remains. Checks: every part of Theorem 1 one hostile audit and one blind reconstruction of level 1, paper `cauchy-combs` (version 1.2, 50 pages) final after two independent paper audits of every part; every part of Theorem 2 a hostile audit, an independent reconstruction (level 1; for the free sign and the comparison of two embeddings level 2; for typical positive solutions one point is left open, which follows from (B) of the sheet; for the condition that almost no orbit is closed there is a second proof by an auditor instead of a blind reconstruction) and a second reading of the corrected texts; special cases with the hostile audit only. The proofs of Theorem 2 are also in the papers `cauchy-planar-flat-surfaces` and `planar-flat-surface-embeddings` (two independent paper audits each). Five older final papers have dated notes on the later theorems since 23:31 PT (80ec0e5d4), these two since 00:14 PT on 31 December (c126ccb5c). Theorem 4 is in the paper `cauchy-isolated-atoms` (version 1.0, 35 pages, final since 00:14 PT on 31 December 2026, 6d371c153, two independent paper audits), except for a part of (g): components with infinitely many ends each, the criterion on all components together, and finite systems for components whose open part is not connected (`constructor_B_components.md` in the target -12). Theorem 3 is not yet in a paper; surfaces: two hostile audits and a blind reconstruction of level 1; point charges, and supports: one of each, level 1; combs: two hostile audits of one half each and two readers at level 2.

N027, stays partial (fourth vote, 30 December 2026, 3 of 3, closely: 60:40, 55:45, 55:45; `catalog/recheck/panel_N027_v4_A.md` to `_C.md`). New (ee4f65703, 20:48 PT; sheet version 4, Theorem 12): for d = 1 the function Q ↦ C(Q) is not definable in any o-minimal expansion of the real field, on no interval (1, 1+ε); so neither B_Q nor C(Q) has a formula of the usual kind. Paper: Curated by Paata Ivanisvili, *The best constant in the weighted weak-type inequality has no formula*, `paper/a1-weak-type-definability/main.pdf`, version 1.0, 37 pp.; paper final, passed two independent paper audits; the two numbers are computer-assisted. Checks (`targets/a1-weak-type-definability/AUDIT.md`): two hostile audits of the working texts and two independent audits of the paper (in between the constructors closed some gaps in the proof of the second of the two computer-assisted numbers): no fatal issue, no digit changed; blind reconstruction PROVED, for this second number at level 2: after he had seen the table of the constructors, the blind reader proved it with own programs and with a function of his own (1.269143, double precision). Missing for "solved": for d = 1 and every Q > 1 an equation or a recursion for C(Q), with functions of one variable and without B_Q, or an explicit description of B_Q (its pieces, the optimal jumps); both are known for all filtrations together. Statements in the negative direction that readers named: C is not definable (or not real-analytic) on any interval; the points near which B_Q is definable are not dense.

N041, N045, N050, stay partial (30 December 2026, 21:10 PT, 6cc54e208; larger range in the next paragraph): positive pairs for min(s,d−s) ≤ 15 in every dimension (`targets/riesz-null-forms-integer`, Part 3, `constructor_P1_order15_v2.md`; certificate `code_P15/form15.json`, verifier `verify15.py`, less than a minute; needs python-flint). `targets/riesz-near-planes`, Part 8 (`constructor_P1_manifolds_v2.md`): Wolff energy bound up to the scales that are not close to an m-plane, m ≤ s+15; N050 for sets on C^{1,α} submanifolds of dimension ≤ n+15. Open: order 16 in all dimensions (in this class of kernels the best margin is negative, numerical); C¹ submanifolds for integers.

N041, N045, N050, still partial (30 December 2026, 22:38 PT, ba94a20cd): positive pairs now: all integers for d ≤ 64, all real s for d ≤ 62, min(s, d−s) ≤ 15 in every dimension, and d ≤ d₁(m) for m = min(n, d−n) (non-integers: d ≤ d₁(M) − 2, M = ⌈min(s, d−s)⌉), d₁ = 300, 180, 124, 104, 90, 82, 77, 73, 70, 68, 66, 65, 65 for 16, …, 28. Certificates and verifier: `targets/riesz-null-forms-integer/code_fixed_d` (Part 4). First open pairs: d = 65, n = 29, …, 36; d = 63 for non-integer s. For the pairs with non-integer s and d ≥ 63 there is a second derivation since 23:18 PT (bc113fbc9; `note_strips_second_proof.md` in the same folder), written by the integrator and read by nobody else; one reader for this note of 45 lines would give all these pairs a second reader.

N104, solved, the answer is yes (`targets/dilation-self-improvement-3/AUDIT.md`), since 12:21 PT on 30 December 2026. Bobkov and Nazarov (2007) write about the way from the dimension-free dilation inequality |A| ≥ |A_δ|^δ|K|^(1−δ) (1.1) to the sharp one |A|^(1/n) ≥ δ|A_δ|^(1/n) + (1−δ)|K|^(1/n) (1.3): "it is not clear whether one can go in the opposit direction". One can, for all n, all convex bodies, all sets A and all δ. (1.1) for half-space cuts of convex bodies in all higher dimensions gives the log-concave form of the Brunn–Minkowski inequality for convex bodies; a change of scale gives the exponent 1/n; the known reduction to segments gives (1.3). Limits, to be repeated in every text: (1.1) is not used for A; for the volume alone the Brunn–Minkowski inequality can take the place of (1.1); the second half is the known proof (Bobkov–Nazarov, Fradelizi); "necessary" and "needed in unboundedly many dimensions" only for the class of homogeneous measures on cones, where (1.1) in all dimensions and the sharp inequality are equivalent (infinitely many dimensions are enough). Not known, a wish of ours: a derivation without a reduction to segments, or one that applies (1.1) to sets made from A and gets more from it than the definition of A_δ. Hostile audit VALID, blind reconstruction PROVED at level 1; votes 3 of 3, about 70:30 each, by the three readers who had voted for partial on 29 December (`catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`). History of the label: partial on 29 December; solved from 06:53 PT to 10:26 PT on 30 December for a derivation through discs that did not need (1.1); set back by the review of pull request #9 for exactly this reason. The new label was not reviewed again; Paata Ivanisvili can still decide otherwise. Paper: `dilation-homogeneous` (version 1.0, 15 pages), final since 12:46 PT (two independent paper audits). Older papers: `dilation-averages`, `dilation-only-segments`, `dilation-from-dimension-free`, `dilation-lifting`, all final.

State since 28 December 2026: 237 problems: 96 solved here (80 solved, 16 disproved), 62 partial, 79 solved in the literature, 0 open. The only change since the snapshot below is N114, which moved from solved here to solved in the literature (D. Ryabogin, K. Tatarko, V. Yaskin, A. Zvavitch, arXiv:2612.37613, submitted on 22 December 2026).

Snapshot 2026-12-22 18:42 PT (237 problems: 97 solved here (81 solved, 16 disproved), 62 partial, 78 solved in the literature, 0 open):
- Solved here in this run: N023, N026, N029, N049, N056, N064, N067, N068, N076, N078, N080, N087, N094, N095, N114, N118, N125, N139, N144, N145, N147, N150, N151, N157, N159, N160, N161, N180, N183, N186, N187, N196, N210, N214, N215, N219, N235.
  Disproved here in this run: N092, N099, N109, N115, N116, N127, N181, N188.
  Solved in the literature, new entries: N015, N016, N018, N020, N021, N032, N037, N038, N040, N046, N062, N063, N086, N097, N098, N101, N106, N123, N153, N158, N169, N193, N194, N197, N199, N200, N201, N202, N206, N212, N218, N227.
  No longer counted as solved here, because of earlier manuscripts of others: N018, N063, N123, N194, N227, and since 28 December N114; also N020, N021, N062 and N218, which were counted as solved here for a few hours in this run.
  From open to partial: N010, N017, N019, N027, N028, N050, N058, N088, N091, N093, N122, N164, N189, N203.
  Relabelled by a decision and not by a new theorem: N127, N037, N193 (three readers, `catalog/recheck/panel_1.md` to `panel_3.md`), N019 and the word for N182 (`panel_7.md` to `panel_9.md`), the word for N178 (final check of the sheets). N082 and N054 were put to a panel and stayed partial (`panel_4.md` to `panel_6.md`), and so was N010 on 29 December 2026 (3 of 3; `panel_N010_A.md` to `panel_N010_C.md`). On the same day N082 was solved by a new theorem.
- Partial, still open in part: N010, N013, N017, N019, N027, N028, N033, N034, N041, N045, N047, N050, N051, N052, N053, N054, N055, N058, N060, N066, N069, N082, N084, N088, N089, N091, N093, N096, N100, N104, N105, N108, N110, N112, N113, N121, N122, N129, N130, N131, N132, N133, N134, N138, N141, N142, N149, N156, N162, N164, N165, N189, N190, N191, N203, N207, N213, N223, N225, N230, N233, N234. What exactly is missing: `catalog/recheck/reverse_audit_1.md` to `_3.md` and the sheets.
- "0 open" means that every remaining problem has a verified partial result, not that it is solved.
- Last check of all problems that are counted as solved here: `catalog/recheck/forward_audit_1.md` to `_21.md` (22 December 2026).
- Literature: sweeps `catalog/recheck/sweep3_*.md`, `sweep4_*.md`, `sweep5_*.md` (two large public collections of proofs and other public repositories; new listings of 22 December; the listing of 23 December was late; it and the listings of 24 and 25 December were searched on 28 December, up to arXiv:2612.41451, together with the new versions of all cited arXiv texts), priority check `catalog/recheck/priority_check_1222.md`.
- Papers: the state of each paper is in its `STATUS.md`. A target folder without `AUDIT.md` is not verified. Notes without a second reader are marked in the files and are not on the sheets.
- Status policy: `catalog/INSTRUCTIONS_openness.md`, clarification of 2026-12-21 (unrefereed manuscripts whose complete proof was read twice here without a gap count as solved).

## CONTINUATION RUN (24 hours from Sun 2026-12-20 ~19:05 PT) - finished
Pull request #2 (https://github.com/paatai/nazarov-problems/pull/2) was merged into main by the owner at 2026-12-21 11:20 PT
(merge commit cd409d70). Later work is on the head branch of pull request #3 (https://github.com/paatai/nazarov-problems/pull/3),
created 11:20 PT from that merge commit (follow-up pull request into main; merged by the owner on 28 December 2026, 13:11 PT). Repository root on this machine:
`/agent/repos/nazarov-problems`. Commit with `/home/ubuntu/bin/nzcommit "msg" [nopush]` (author and committer Paata Ivanishvili;
hooks dir `/home/ubuntu/nz-hooks` = secret scanners only, so no trailer; `/home/ubuntu/bin/nzsanitize.py`
refuses staged text with a company e-mail). If the machine is new, recreate both from the description in PROGRESS.md (continuation run).
Owner rules for this run: green disk only after a hostile audit AND a blind reconstruction by this hunt; yellow = solved in the
literature (citation); half = partial; red = open. Author line exactly "Curated by Paata Ivanisvili". Every NEW PDF says that the proof was
generated using Grok Bot using Grok Build. No constant chasing. No company e-mail anywhere. README intro unchanged.
Tasks: (1) literature re-check of the 152 open/partial problems (`catalog/recheck/`); (2) attacks on open/partial problems
(`targets/`); (3) issue #1 (nonadaptive Bernoulli-factory moments manuscript vs N186): verdict in `targets/factory-moments/`.
Log: PROGRESS.md section "Continuation run"; literature log `catalog/recheck/LOG.md`.
Build PDFs with `TZ=America/Los_Angeles` set: the machine clock is UTC, and LaTeX's \today (the "Status as of" line) would
otherwise show the next day in the evening. Write all dates and times in Pacific time.

Final status of the 24-hour run (2026-12-21 18:56 PT):
- Counts of the README index: 57 green (45 solved, 12 disproved), 85 half, 46 yellow, 49 red. At the start of the run: 42, 65, 43, 87. At the merge of pull request #2: 43, 74, 46, 74.
- Recorded after 16:30 PT: N174, N123, N073, N012, N148, N063 (green); stronger results on N190 (b), N054 (all complex measures), N095 (item (29) for all C^2 fields of the class with a power-law spectrum; every level for the band-limited ensembles), N051/N052 (slabs, half-space theorem), N013 (rank three, Rajchman measure),
  N127 (one Lambda(4)-set for all exponents above 4; blind reconstruction of level 2), N123 (body of buoyancy: planar bodies for every centre of homothety, and more generally if the body of buoyancy is an affine image of the body; bodies K = -K whose reflections have normals that span R^n); a remark on N097/N098 (status unchanged). See PROGRESS.md.
- Last additions (18:49 and 18:55 PT; status and counts unchanged; they are on the sheets, not in the papers): N012: if all internal moves are admissible and the bonus is finite, the Bellman equation has a solution whenever the Bellman function is finite, so solvability is necessary also outside Theorem 1; N063: matchings and transportations with tails exp(-cR^4) for every translation-invariant simple process with sub-Gaussian smooth statistics at all scales >= 1; N123, body of buoyancy, K = -K, n >= 4: it is enough that the normals of the reflections span a hyperplane.
- Papers final since the merge (17): `local-asymmetry-sharp`, `invariant-colouring-gap`, `bernstein-extremal-structure`, `busemann-k-intersection`, `cube-poincare-duality`, `cauchy-pv-zero-density`, `nodal-upper-tail-plane`, `nodal-upper-tail-ensembles`, `log-integrability-spectra`, `positivity-volume-analytic`, `busemann-petty-revolution`, `almost-intertwiners-singular`, `flotation-homothety-symmetric`, `gef-zeros-weakly-correlated-lattice`, `reverse-jensen-gauge`, `beurling-constructive-sharp`, `bellman-equation-viscosity`.
  The first twelve were read once more by a third reader (`CONFIRM.md`). The earlier papers `flotation-homothety` and `quasisymmetry-scale` have notes that their open questions were answered.
- Ideas with one check only, not recorded: Proposition M of `targets/natural-upper-tail-bandlimited/blind_reconstruction_L.md` (N095: limit constant of the mean number of components at levels other than 0); the rate in Theorem 4 of N148 is not sharp.
- Before publication somebody should look at Beurling, Collected Works, Vol. 1, Chapter III, Section 7 ("Two remarks on the Bernstein class", pp. 416-420) for N148, and follow the announcement of Pete and Timar (October 2026) for N063 and N073.
- Literature: N044, N079, N177 found solved (preprints, each checked independently in full).
- Verified this run (hostile audit + blind reconstruction; recorded on the sheets, in problems.yaml and in each AUDIT.md):
  - N081, red → green: the double logarithm is removed from the local asymmetry bound (`targets/local-asymmetry-sharp/`, 14:26 PT).
  - N083, half → green: question (a), the wavelength is the slowest scale (same target, 14:26 PT).
  - N002, red → green: the strong (A_{p,0}) condition in infinite dimensions; what it gives, and the sharp power loss in the imbedding theorem (`targets/strong-ap0-infinite/`, 15:39 PT).
  - N194, red → green: negative answer to the question of Lyons and Schramm in a strong form (`targets/invariant-colouring-gap/`, 14:20 PT).
  - N155, red → green: Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii with the right-hand side sgn(x)|x|^p (`targets/bernstein-extremal-structure/`, 14:20 PT).
  - N100, red → half: a localization of Tolsa's theorem (`targets/lin-boundary-uniqueness/`).
  - N186: the tilt inequality. The attack was stopped by the policy on AI-claimed problems.
  - N191, half (stronger): positive packing measure for badly approximable ratios (a.e. bounded-type ratio,
    a dimension-1 set of b, one computable ratio).
  - N095, half (stronger): upper tail at speed R (two-sided concentration at speed R), speed R² for large components,
    second conditional route; (LB2) false.
  - N095, half (stronger), 2026-12-21 15:03 PT (`targets/natural-upper-tail-tube/`, item (25)): the upper tail at the speed of the area for planar white-noise fields with a kernel holomorphic in a tube and
    ∫e^(−b|ξ|)|q̂|^(−2) < ∞, every level; so part (a) holds for them.
  - N095, half (stronger), 2026-12-21 15:35 PT (`targets/natural-upper-tail-{bf,kostlan,bandlimited}/`, items (26)–(28)): the upper tail at speed R², n, T² for Bargmann–Fock and all spectral densities between two Gaussians,
    Kostlan's ensemble, trigonometric and band-limited ensembles, every m ≥ 2; for m = 2 both parts of the question hold for these fields and ensembles. Lemma U is proved. Open: the natural speed of the upper tail for m ≥ 3.
  - N196, red → half: two finite subgroups generating an infinite group; every Cayley graph of p3; two-ended dichotomy;
    then (constructor C) all 17 wallpaper groups, the (Z/2)²-quotient criterion and the nilpotent dichotomy.
  - N162, half (stronger): the separated complex Key Lemma fails on the disc for every τ, A, C (binary Leja stacks).
  - N052, red → half (2026-12-21 00:16 PT; `targets/reflectionless-codim-one/`):
    - a reflectionless h·H^{d−1} (0 < h ≤ C) on the boundary of a UR domain forces a half-space and constant h, which covers
      Lipschitz graphs and two-sided chord-arc and NTA domains;
    - every rotation-invariant reflectionless measure with 0 < s ≤ d−1 is zero.
    Recorded on N051 too (red → half; the case n = d−1 for supports bounding UR domains).
  - N094, red → half (2026-12-21 00:20 PT; `targets/kostlan-variance/`): Var N ≤ C_m n^{m/2} for Kostlan's ensemble on S^m,
    all m ≥ 2 (volume order; the upper half of the natural guess), and the same for nodal domains. Credit: the spherical
    counterpart of BMM25's Euclidean bound; before, only ≈ n^m up to logarithms was derivable (Diatta–Lerario + NS16).
    Item (3), trigonometric ensembles on T^m, recorded 2026-12-21 03:25 PT (recorded_commit 8dc1c316; `targets/trig-variance/`):
    Var N ≤ C_m L^m (1 + L^m‖K_L‖_1), hence C_m L^m (1 + log L)^m for the NS16 cube ensemble and C_m L^{(3m−1)/2} for the
    ball cutoff, every m ≥ 2 (non-effective C_m). Hostile audit A (no gap; sheet fixes F1–F5, including Rozenshein's ARW
    consequence for d ≥ 5 in Previous results) and blind A (T1–T5 VALID) both passed.
    Lower bound, item (1)(b), recorded 2026-12-21 04:20 PT (recorded_commit d6f9c15a; `targets/kostlan-variance-lower/`): Var N ≥
    c_m n^{m/2} for n ≥ n_0(m) (ineffective), so Var N ≍ n^{m/2} for every m ≥ 2, also for nodal domains. Hostile audit A
    (Theorem 1 VALID; fixes F1–F4, credit and notation, sent to the constructor for version 2) and blind A (L1, L2 VALID by an
    independent route: conditioning on the background, index-0 crossings, a two-point bound uniform in n) both passed. Credit:
    the mechanism of BMM24 Theorem 1.3; NS20's blinking circles; for m = 2 a bound n^σ probably adapts from NS20 §13 (blind's
    assessment). The sheet stays half.
  - N145, red → half, and N143, red → green (2026-12-21 00:48 PT; `targets/bang-degree/`).
    - N145: under a real-analytic φ the Bang degree is invariant exactly up to e ↦ κe (κ = max|φ′|); a linear bound holds
      iff sup A(j)/j < ∞ (for A(j)/j bounded or tending to ∞).
    - N143: an exact Chebyshev formula for polynomials in a fixed class, and two-sided Bernstein-degree bounds. This
      answers the question under its two natural normalizations; the result is elementary.
  - N144, red → half (2026-12-21 01:30 PT; `targets/bang-degree/`): a derivative rule, and a product rule for the Bang
    degree computed from ⌈log(1/‖f‖)⌉ in every regular class and for 𝔫_f itself (linear) in the Cauchy classes. Open: the
    floor-degree product rule in general, sums and quotients. NSV's printed proof of Theorem B treats log(1/‖f‖) as an
    integer (both checks); the N143 sheet now says so, and N145 points to it (no N145 result uses Theorems A or B).
  - N225 Q2, red → half (2026-12-21 00:57 PT; `targets/plane-wave-variance/`): for the random plane wave, for every γ > 0,
    P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ} R) and Var N(R) ≤ C_γ R^{10/3+γ}, improving ε^{16} (Priya, AIHP 2026)
    and R^{7/2} (BMM25) at the nodal level. Transplant of the verified N087 proof (recorded_commit e42cac5a).
  - N067(b), half+ (2026-12-21 01:57 PT; `targets/maxima-basin-tails/`, recorded_commit a863d12a): for m ≥ 2,
    exp(−Cm²) ≤ P⁰{M > m} ≤ C exp(−c√m (log m)^{3/2}); the order of decay is open. Upper bound: area-π basins and NSV's
    long-gradient-curve theorem, with the Palm conversion via the Gass–Stecconi second moment. Lower bound: a robust
    perturbed star z^N − R^N with R ≍ √N. Hostile audit A (fixes only) and blind A (G1–G6 VALID) both passed.
  - N180 (vii), half+ (2026-12-21 02:13 PT; `targets/nonsmooth-decay/constructor_B.md`, recorded_commit 085695dd): for
    every bounded self-adjoint A, γ < 1 and 𝒢 ∈ C¹ with 𝒢(0) = 0, sup‖D𝒢‖ ≤ γ, bounded weak solutions have x′ ∈ L^p_loc for
    all p < ∞, and are C¹ if D𝒢 is Hölder on bounded sets (γ = 1 fails). The C¹ example (v) is sharp in the Hölder scale.
    Hostile audit B (no math error; attribution fix H1: NZ Remark 1.2) and blind B (D1–D5 VALID) both passed. The paper
    `paper/nonsmooth-decay/` is unchanged; the sheet notes that its remark after Theorem 7 is superseded.
  - N047 (F), half+ (2026-12-21 02:20 PT; `targets/riesz-sphere/`, first recorded_commit 7bf65e32): the maximum principle holds for
    μ = fσ on round m-spheres in ℝ^d for m−1 ≤ s < m, s > 1, with constant O((m−s)^{−1}); in ℝ³ for every 0 < s < 2 (with
    (D) and EN18); sup_S|R^sμ| ≤ √3Λ; a reduction for 1 < s < m−1. Hostile audit A (all VALID; Remark 12 status fix) and
    blind A (B1–B7 VALID) both passed. Sharpness recorded 2026-12-21 02:29 PT (recorded_commit 3e1d172c) after the auditor
    adjudicated blind B6 (Theorem 7.1) as correct and complete: the best constant in this class is at least
    (1+ρ_m(s)²)^{1/2} for 1 < s < m, so it is of exact order (m−s)^{−1}.
  - N095(b) lower tail, half+ (2026-12-21 02:39 PT; `targets/kostlan-lower-tail/`, recorded_commit 9f14c26c, item (8)): for Kostlan's
    ensemble on S^m, every m ≥ 1, P{N(f_n) < (ν_BF−ε)vol(S^m)n^{m/2}} ≤ Ce^{−cn^{m/2}}, optimal along even n (previous
    speed n^{m/(m+2)}, BMR20). Hostile audit A (no math error; credit fix F1 Muirhead–Wigman Prop. 3.5; F2) and blind A
    (K0–K4 VALID, independent route for K1) both passed. Odd degrees (claim K5) recorded 2026-12-21 03:08 PT (recorded_commit
    f71a23a3): for odd n ≥ n_*, Z(f_n) ≅ S^{m−1} with probability ≥ e^{−C′n^{m/2}}, so the speed is optimal along every sequence of
    degrees. Hostile audit A2 of the blind's Proposition 6.1 (VALID WITH FIXES, cosmetic) and a fresh blind B (VALID, by a sigmoid
    Cameron–Martin shift plus the Gaussian correlation inequality) both passed. Credit: Dembo–Mukherjee 2015 (m = 1, even
    degree, exact exponent); DPSZ02 Theorem 1.2 (Kac analogue); no novelty claimed for m = 1.
  - N095(a) beyond Bargmann–Fock, half (stronger) (2026-12-21 04:41 PT; `targets/analytic-upper-tail/`, recorded_commit 56da91c8, item (9)):
    for q holomorphic in a tube {|Im z| < τ} with |q(x+iy)| ≤ A(1+|x|)^{−β}, β > 2 (e.g. (1+|x|²)^{−γ}, γ > 1, power-law correlations), the
    upper tail at speed R, large components at speed R², two-sided concentration at speed R; for Gevrey kernels of order 𝔰 (some
    finite-range fields included) the speeds R^{1/𝔰}, R^{2/𝔰}. Hostile audit A (VALID WITH FIXES F1–F4: unused-remark typo, finite-range
    wording, literature, credit) and blind A (Y1–Y4 VALID, own Gevrey route) both passed.
  - N095(b) upper tail for Kostlan, half (stronger) (2026-12-21 04:44 PT; `targets/kostlan-upper-tail/`, recorded_commit aacf8582, item (10)):
    for every m ≥ 2, P{N(f_n) > (ν_BF+ε)V_n} ≤ Ce^{−c√n}, so with item (8) two-sided concentration at speed √n; components of diameter
    ≥ δ/√n at speed n (m = 2) and n^{m/(2(m−1))} (m ≥ 3). Hostile audit A (no gap; F1 dependency statement, F2 a constant in m, F3
    citations) and blind A (U1–U4 VALID) both passed. Open: speed n^{m/2} (Kostlan analogue of Lemma U).
  - N196 tricosm and hexacosm, half (stronger) (2026-12-21 05:18 PT; `targets/fiid-matchings/` constructor D, recorded_commit
    90bd2933, item (5)): Borel perfect matchings for every free Borel action, hence FIID perfect matchings, for S = {t^{±1}, e₁^{±1}}
    in both groups, for every S with an odd element and a translation, an element of t-exponent ±1 and an even element outside its
    cyclic group, or t^{±2}, and (by automorphisms) for further S; FIID for S whose odd elements generate a finite-index subgroup
    (known, BKS); open examples with |S| = 4 listed. Hostile audit D (nine minor fixes, version 2 confirmed) and blind D (W1–W7 VALID,
    own gluing lemma and gadgets) both passed.
  - N225 white-noise fields, half (stronger) (2026-12-21 05:28 PT; `targets/whitenoise-variance-lower/`, recorded_commit 215d5cc5,
    items (3)–(4)): for F = q*W on R^d, d ≥ 2, q ∈ C³, q ≢ 0, |∂^α q| ≤ A(1+|x|)^{−β} for |α| ≤ 3 with β > d, and no condition on
    ∫q, Var N_⋆ ≥ cR^d at every level for level-set and excursion-set components in cubes; σ² > 0 in BMM25 Theorem 3 for C⁴
    kernels (BMM25 Question 1 for this class). New for ∫q = 0; known for ∫q ≠ 0 when β > 9d, partly in d = 2. Hostile audit A
    (F1 citation scope; R1–R7 optional) and blind A (P1, P2 VALID by a different mechanism) both passed.
  - N225 long-range white-noise fields, half (stronger) (2026-12-21 09:04 PT; `targets/whitenoise-longrange/`, recorded_commit
    ffab0c7a, item (8)): q ∈ C³, |∂^α q| ≤ A(1+|x|)^{−β}, |α| ≤ 3, β > d/2, and (ω·∇)^{2k}q decaying like |x|^{−β′}, β′ > d, with
    q̂(ω) ≠ 0 ⇒ Var N_⋆ ≥ cR^d at every level, cubes and balls (balls also under item (3)). New for d ≥ 3; planar novelty only for
    non-integrable covariance away from BMM22 + BMM18 at |ℓ| > √2/χ. Hostile audit A (F1–F5 sheet/credit fixes) and blind A
    (W1–W5 VALID by a different bump; W6 restricted) both passed.
  - N094 band-limited ensembles, half (stronger) (2026-12-21 09:45 PT; `targets/bandlimited-variance/`, recorded_commit 11d0b9cf,
    item (7)): for f_T = Σ_{α²T² ≤ μ_j ≤ T²} ξ_jφ_j of −Δ_g + V on every closed (M, g), m ≥ 2, α ∈ [0, 1): Var N(f_T) ≥ cT^m (ineffective),
    also for nodal domains (Ω − 1 ≤ N ≤ Ω − 1 + b_1(M; ℚ)). Theorem C of item (4) on (M, (4T)²g); kernel inputs from the heat kernel
    expansion and finite propagation speed (local Weyl law type, known in substance for V = 0). New for the volume order on a general
    closed manifold and any power of T outside the round S². Hostile audit A (F1–F4 sheet text; Theorem C re-checked for manifolds)
    and blind A (V1–V5 VALID, own verification of the hypotheses) both passed.
  - N092 and N095(b) single clusters of −Δ+V, half (stronger) (2026-12-21 10:01 PT; `targets/potential-clusters/`, recorded_commit
    8133dd70, N095 item (21), N092 items (1)–(4)): round S², every smooth real V, n > ‖V‖_∞: 2n + 1 eigenvalues in the cluster,
    ‖Π_n^V − Π_n‖ ≤ ‖V‖_∞/n, C^r kernel comparison (relative error O(1/n)); E|N/n² − a| → 0 and P{N < (a − ε)n²} ≤ e^{−cn}, also
    for nodal domains. LLN known in substance (NS16 + Weinstein–Guillemin; Zoll: CGK25); lower tail new; no new method. Upper tail
    open (NS09 Claims 2.3–2.4 fail on the clusters). Hostile audit A (F1–F9 textual) and blind A (P1–P7 VALID) both passed.
  - N196 tricosm and hexacosm groups, every generating set, half (stronger) (2026-12-21 10:27 PT; `targets/fiid-o2/`,
    recorded_commit 90897b68, item (8)): FIID perfect matching for every Cayley graph; Borel-matchable whenever ⟨S_odd⟩ has
    infinite index (all of (5)(d), both listed examples); hence every Cayley graph of all 10 closed flat 3-manifold groups (BKS
    Question 1.5 for these groups). One-step phase switches spliced (Lemmas S, Sp, G, Proposition C), helical columns (Theorems
    H, K), odd columns (B‴ with Gallai's lemma; Theorem O). Borel open for e.g. {t^{±1}, (e₁t)^{±1}}. Hostile audit A (F1 scope,
    F2–F4) and blinds A (level 1: (a), first sentence of (b)) and B (level 2: the rest of (b), (c)) all passed.
  - N225 long-range variance order, half (stronger) (2026-12-21 10:43 PT; `targets/longrange-variance-order/`, recorded_commit
    d3960dc8, item (9)): F = q∗W, K regularly varying with index α ∈ (0, 2), every d ≥ 2: Var N_⋆(R) ≥ cR^{2d−α}L(R) at every level
    with a sign-definite one-sided Dini derivative of ν_⋆ (positive-measure sets in every half-line); ≍ with BMM25 Theorem 4 +
    Karamata; example R^{3d−2β}. First moments only (HCR + sensitivity). Expected; new for ℝ^d, d ≥ 3; lattice analogue MM25
    (arXiv:2501.14707 Thms 1.4, 1.10); planar case essentially BMM22. Hostile audit A (F1–F3) and blind A (P1–P6 VALID) passed.
  - N095(b) real algebraic upper tail, half (stronger) (2026-12-21 10:54 PT; `targets/algebraic-upper-tail/`, recorded_commit
    80d5bc74, item (22)): every real projective manifold, every m ≥ 1: P{N_d > (ν_BF + ε)V_d} ≤ Ce^{−c√d}; N^{≥δ}_d at speed d
    (m = 2) and d^{m/(2(m−1))} (m ≥ 3); double cover; two-sided at speed √d with item (15) (optimal for m = 1). Item (10) with MM15
    exponential decay at complex points after second-order normalisation of real frames. New outside Kostlan; ANW25 Thm 2.9 (Kostlan,
    m = 1) up to log, removed here. Hostile audit A (F1–F4 local) and blind A (P1–P6 VALID, isoperimetric bulk) both passed.
  - N094 variance limit on real projective manifolds, half (stronger) (2026-12-21 11:10 PT; `targets/algebraic-variance-limit/`,
    recorded_commit 30493f94, item (8)): lim d^{−m/2} Var N_d = vol_g(ℝX)σ²_BF(m) on every real projective manifold, m ≥ 2, also
    for nodal domains; 4 vol_g(ℝX)σ²_BF on the double cover; Kostlan on ℝP^m along all n (even n for m ≥ 3 new; self-antipodal
    variance o(n^{m/2})). Proof of item (6) run on ℝX with an integral over the base point (one singular point per crossing; DLM06,
    MM15). New for m ≥ 2 (m = 1 known). Hostile audit A (F1–F4) and blind A (P1–P5 VALID, one theorem with weights 1, 2, 0) passed.
  - N180 Dini nonlinearities, item (viii), half (2026-12-21 12:52 PT; `targets/dini-threshold/`, recorded_commit aa578254): D𝒢 Dini
    on bounded sets, sup‖D𝒢‖ < 1 ⇒ C¹ solutions for every bounded self-adjoint A; α-Hölder endpoint. New as far as we can tell only for
    indefinite A (A ≥ 0: Muramatu–Tojima 2001; Hölder: Tanabe, Campanato, Acquistapace–Terreni, Arendt–Batty–Bu). Hostile audit A
    (F1–F5) and blind A (P1–P7 VALID, own key lemma) both passed.
  - N095 high-frequency spectral spikes (nodal holes from spectral mass at high frequency), item (23), half (2026-12-21 11:46 PT;
    `targets/spike-lower-tail/`, recorded_commit 8522c49c).
  - N094 band-limited upper bound, item (9), half (2026-12-21 11:33 PT; `targets/bandlimited-variance-upper/`, recorded_commit
    49c21f51: T^{3m/2}, and T^{(3m−1)/2} on spheres and flat tori); upgraded 2026-12-21 12:36 PT to T^{(3m−1)/2} on every closed
    manifold (`targets/bandlimited-variance-lebesgue/`, recorded_commit 294bb15b): Lebesgue constants of the band projector ≲
    T^{(m−1)/2}, classical (Hörmander 1968–69, Seeger 1991 p. 472), proved by finite propagation speed (Sogge 2002 §3). Hostile audit A
    (F1–F6 sheet text) and blind A (P1–P4 VALID) both passed.
  - N095 long-range fields, half (stronger) (2026-12-21 09:57 PT; `targets/longrange-lower-tail/`, recorded_commit 2bfe4313,
    item (20)): F = q*W, |∂^αq| ≤ A(1+|x|)^{−β} (|α| ≤ 3), m/2 < β ≤ m: lower tail at speed R^{2β−m} (R^m/log²R for β = m) in every
    dimension and at every level, exact when q ≥ a(1+|x|)^{−β}; spectral version for p ≍ |λ|^{2β−2m} near 0; {N = 0} within log R.
    New for a spectral singularity at 0 (only polynomial bounds before: BMM25 Cor. 2 + Chebyshev). No new method (NS09 step on the
    white-noise coordinates; Cameron–Martin shift). Hostile audit A (F1–F5 credit) and blind A (Q1–Q7 VALID, own route) both passed.
  - N095(b) band-limited ensembles, half (stronger), and N092, red → half (2026-12-21 09:50 PT; `targets/bandlimited-lower-tail/`,
    recorded_commit 57695e1f, N095 item (19)): on every closed (M, g), m ≥ 2, every V, bands α ∈ [0, 1) and windows η → ∞, η = o(T),
    P{N(f_T) < (ν_α vol − ε)T^m} ≤ e^{−cD_T} at every level, optimal for α = 0 (ground state + GCI); for V = 0 BMW's nodal lower
    concentration for the ensembles (with (16) for the limit fields: both halves of their belief for α < 1). N092: the window reading
    of question (i) on (S², g), any V, exponential lower tail (LLN for V = 0 known: SW (1.4), BW18 (1.6)). No new method (NS09 step;
    Hörmander's pointwise Weyl law at order zero). Hostile audit A (F1–F4 scope/credit) and blind A (W1–W7 VALID) both passed.
  - N095 credit check, half (stronger) (2026-12-21 09:41 PT; `targets/ns09-lower-tail/`, recorded_commit 57ed9acb, items (16)–(18)):
    (16) under a Cameron–Martin restriction estimate (Σ_cubes sup|h|² ≤ C‖h‖²_H) and 2+2α spectral moments, α > m/(m+1), the lower tail
    at speed vol(RS) at every level (BMW's nodal lower concentration property for the band-limited limit fields, exponentially);
    (17) Kostlan at every level and on every open set; (18) converse: mass at the origin ⇒ e^{−o(R^m)}; m ≥ 2, C² paths and no locally
    bounded density ⇒ no volume speed. Credit: the NS09 lower-deviation step without its exceptional set, no new method; Hegde
    arXiv:2612.12353 (same architecture for critical-point holes; Theorem 1.3 special cases of (18)(b)) and Lakshmi Priya Thm 1.8 /
    Lemma 5.1. Credit sentences after items (1), (8), (11) name this route; (15) unchanged. Hostile audit A (F1–F9; version 2
    CONFIRMED WITH REMARKS, V2-1–V2-4 sheet text) and blind A (Z1–Z6 VALID by its own routes) both passed.
  - N095(a) in every dimension and at every level, half (stronger) (2026-12-21 06:24 PT; `targets/rm-lower-tail/`, recorded_commit
    c58c49a4, item (11)): for q*W on R^m, m ≥ 2, with three L² derivatives and decay β > m, the lower tail at speed R^m at every level ℓ;
    ν(ℓ) exists with 0 < ν(ℓ) < ∞; β > m is sharp; the speed is optimal for Bargmann–Fock. New as far as we can tell when the
    covariance is not compactly supported (folklore for finite range: RV19/BMR20 block argument). Hostile audit A (all VALID; F1
    novelty framing, F2 wording) and blind A (T1–T6 VALID) both passed.
  - N196 two-ended groups, half (stronger) (2026-12-21 06:32 PT; `targets/fiid-matchings/` constructor E, recorded_commit 221b8278,
    item (6)): for Γ/Δ ≅ Z, the slabs have perfect matchings for all large lengths iff |Δ| is even and some π(s) is even (P = all
    lengths if ⟨S∩Δ⟩ is even; P ⊆ 2Z otherwise); range-one formula; hence a Cayley graph of a two-ended group has an FIID perfect
    matching iff the group is not Z ⋉ Δ with |Δ| odd, for every S, and then every free Borel action has a Borel perfect matching.
    New for non-abelian Γ with non-bipartite S (bipartite: BKS; abelian: Weilacher Thm 2). Hostile audit E (F1–F5, version 4
    confirmed) and blind E (level 1, then level 2 from the lemma statements: everything VALID, case B′ included) both passed.
  - N095(b) band-limited ensembles, half (stronger) (2026-12-21 13:34 PT; `targets/bandlimited-upper-tail/`, recorded_commit ade6a4eb, item (24)):
    for V = 0 on the unit spheres 𝕊^m (0 ≤ α < 1) and on ℝ^m/2πℤ^m (0 < α < 1), m ≥ 2, the upper tail at speed T, components of diameter
    ≥ δ/T at speed T² (m = 2) and T^{m/(m−1)} (m ≥ 3); with item (19) two-sided concentration at speed T, also for nodal domains. Hostile
    audit A (no gap; F1–F6 sheet text and credit) and blind A (P1–P4 VALID, one theorem with five hypotheses, isoperimetric bulk) both
    passed. Open: the natural speed T^m (attacked below).
  - N225 long-range white-noise fields at high levels, half (stronger) (2026-12-21 13:34 PT; `targets/highlevel-variance-order/`,
    recorded_commit ade6a4eb, item (10)): Morse inequalities for ν_ES, ν_LS in every dimension; both strictly decreasing above an
    explicit crude level ℓ_*; Var N_⋆ ≥ cR^{2d−α}L(R) there for every 0 < α < d (exact order under the extra hypotheses of (9)), balls
    included. Hostile audit A (no gap; F1–F6: credit to McAuley–Muirhead's lattice result, sheet text, one sentence on balls) and
    blind A (P1–P6 VALID by one inequality) both passed.
- In flight:
  - Sixth pass (`targets/SIXTH_PASS_CANDIDATES.md`, launched 2026-12-21 00:31 PT), four constructors:
    - N094 follow-up, the trigonometric ensemble on T^m (bc-644584fa, `targets/trig-variance/`): VERIFIED 2026-12-21 03:25 PT
      (hostile A bc-102882b0 + blind A bc-88530cfb) → recorded above as item (3).
  - Ranks 4 and 5 (grade B; told to report a precise obstruction if no new idea), launched 2026-12-21 00:55 PT:
    - N196, the tricosm and hexacosm groups (bc-4d58070e, `targets/fiid-matchings/constructor_D.md`): constructor D DONE
      03:27 PT — Theorem A (Borel, hence FIID, perfect matchings for S = {t^{±1}, e₁^{±1}}, both groups), Theorems B, B″, D–D″,
      Corollaries C, C′, D‴ (every S ∋ t^{±2}), F (automorphisms); open: missing lemma O2. Hostile audit D bc-58f728db and blind D
      (level 1, claims W1–W8) bc-10b05b70 launched about 03:37 PT. Hostile audit D FINAL 04:33 PT: no item INVALID; A, B, B″, D, D′, D″,
      6.1, D‴, F VALID; C, C′ VALID WITH FIXES (known); nine minor fixes (wording, sheet text, two more open 4-element sets) sent to the
      constructor for version 2 (04:34 PT). Version 2 DONE 04:37 PT (md5 ce9c4ec8…) and CONFIRMED by audit D (04:40 PT). Blind D
      FINAL 05:16 PT: W1–W7 VALID, W8 as far as checked. VERIFIED 05:18 PT → recorded above (item (5)); closed;
    - N116 constructor G (bc-6be64b4e) done (2026-12-21 02:24 PT): PARTIAL, (H_F) neither proved nor refuted. The obstruction is
      Lemma M (high-frequency Galerkin stabilisation over the iterate set, equivalent to (H_F) given (Fin)). G0 repairs
      the ε₀ of the unaudited F3 (strip norm, via three-lines). No audit, no sheet change; N116 attack paused (Stokes risk).
  - Seventh pass (`targets/SEVENTH_PASS_CANDIDATES.md`, planner bc-fe9b5e00; launched 2026-12-21 02:35 PT):
    - rank 1, N094: Kostlan on S^m, m ≥ 2, Var N(f_n) ≥ c_m n^{m/2} (matching the verified upper bound), by independent
      Gershgorin bumps, a Hoeffding projection and a big-bump lemma (bc-3bdd1a35, `targets/kostlan-variance-lower/`):
      constructor A DONE 03:26 PT, claims PROVED (Theorems 1–3, Proposition 4); hostile audit A bc-bcece81a and blind A
      (level 1) bc-e62fdc82 launched about 03:32 PT. Hostile audit A FINAL 04:15 PT: Theorems 1, 2 VALID; Theorem 3,
      Proposition 4 VALID WITH FIX F2; minor fixes F1–F4 + R1–R3 sent to the constructor for version 2 (04:16 PT). Blind A FINAL
      04:17 PT: L1, L2 VALID by an independent route (L3, the Proposition 4 analogue, split). VERIFIED 04:19 PT → recorded above
      (commit d6f9c15a). Constructor version 2 DONE 04:18 PT (md5 e4199606…, 747 lines; F1–F4, R1–R3 only), CONFIRMED by hostile
      audit A at 04:23 PT. Closed;
    - rank 4, N196: two-ended Γ with |Δ| even and non-bipartite Cay(Γ,S), gcd(P) = 1, range one first (bc-7815b580,
      `targets/fiid-matchings/constructor_E.md`): constructor E DONE 03:49 PT, PROVED — Theorem 9 (P cofinite iff |Δ| even and
      some π(s) even; P ⊆ 2ℤ otherwise), Corollary 10 (range one), Corollary 11 (two-ended groups: FIID perfect matching iff
      not ℤ ⋉ (odd), for every S), Corollary 12 (Borel). Hostile audit E bc-0825d6dc and blind E (level 1, claims X1–X5)
      bc-d4712279 launched about 03:51 PT. Hostile audit E FINAL 04:43 PT: Theorem 9, Corollaries 10–11 VALID, Corollary 12 VALID
      WITH FIXES, novelty NEW (abelian case known: Weilacher Thm 2); fixes F1–F5 (wording, citations) applied in constructor_E.md
      "version 4" (04:49 PT, md5 49220995…, commit d35c4274), CONFIRMED by the auditor 04:51 PT. Blind E level 1 FINAL 06:05 PT
      (md5 dc3885d4…): X1(i), X1(iii), "only if", X2 VALID; X1(ii), X3, X4 NOT RECONSTRUCTED only in case B′ (S ∩ Δ = ∅ and no
      even π-value coprime to an odd one); nothing INVALID. Level 2 (brief `blind_statements_E2.md`: Lemmas 1–8 and Steps 1–4 of
      Theorem 9(ii), statements only) sent to the same blind 06:08 PT. Blind E level 2 FINAL 06:21 PT (md5 63679444…): L1–L8 and
      Steps 1–4 VALID with its own proofs; X1(ii), X3, X4 VALID in full, case B′ included. VERIFIED 06:32 PT → recorded above
      (item (6)); target closed;
    - rank 2, N095(b) upper tail for Kostlan (m = 2 at speed √n; large components at full speed for all m), launched
      2026-12-21 02:40 PT (bc-af724f07, `targets/kostlan-upper-tail/`): constructor A DONE 03:36 PT, PARTIAL — Theorems A₊ (m = 2,
      speed √n), B′_K (m = 2, large components, speed n), C (every m ≥ 2, speed √n), B″ (m ≥ 3, large components, speed
      n^{m/(2(m−1))}); full speed for m ≥ 3 conditional on Lemma U_K^{(k)}. Hostile audit A bc-d9ad4f6d and blind A (level 1,
      claims U1–U5) bc-7c0f4b39 launched about 03:41 PT. Blind A FINAL 04:37 PT: U1–U4 VALID, U5 NEW AS FAR AS WE CAN TELL. Hostile
      audit A FINAL 04:41 PT: no gap, fixes F1–F3. VERIFIED 04:43 PT → recorded above (item (10)). Constructor version 2 DONE
      04:45 PT (md5 677e13fc…, 686 lines), CONFIRMED by the auditor 04:50 PT; target closed;
    - rank 6, N225: the random plane wave at levels ℓ ≠ 0 (concentration ε^{3+γ}R, Var ≤ R^{10/3+γ}); the Faber–Krahn
      count fails on the peak side (tiny loops), so the easy excursion side comes first (bc-38dbfcfa,
      `targets/plane-wave-level/`, launched 2026-12-21 03:13 PT): constructor A DONE 05:44 PT (md5 2900714b…, 1030 lines), PARTIAL —
      Theorem A (pits N^<_ℓ, ℓ ≥ 0: concentration ε^{3+6/m} at speed R, Var ≤ R^{10/3+γ}; = N_ES at ℓ ≤ 0), Corollary A′ (R³ ≲ Var
      N_ES ≲ R^{10/3+γ}, ℓ < 0, rectangles), Theorem C ((b) at every level: Var N_ℓ + Var N^> + Var N^< ≤ R^{10/3+γ}, via
      N^> − N^< = χ(E_R) − P_R, Morse formula, Kac–Rice Var χ_int ≤ R³), Corollary C′ (BMM's N_ES, N_LS on boxes/rectangles),
      Theorem D (lower tail of N_ℓ and N^>_ℓ at speed R, exponent ε⁸), Proposition O (obstruction), Proposition R ((a) ⟺
      concentration of χ_int); (a) for N_ℓ open (Lemmas χ, U, M_ℓ). Hostile audit A bc-9fd207ed and blind A (level 1, claims
      L1–L6, brief `blind_statements_A.md`) bc-4ac6b6fb launched 05:48 PT. Hostile audit A FINAL 06:19 PT (md5 be96bc14…): no item
      INVALID; F1 (attribution: DST24, arXiv:2406.01725, has Lemma K's ingredient for squares) and R1–R5 (minor) sent to the
      constructor before 06:27 PT for version 2; the verdict waits for blind A. Version 2 DONE 06:32 PT (md5 1f55fd59…, 1052
      lines; F1, R1–R5 only, per the constructor); confirmation requested from the auditor 06:39 PT. Blind A level 1 FINAL 06:30 PT
      (md5 6cb40f6d…): L1 (Theorem A), L3 (Theorem D, with a better power ε⁶) and L5 (Proposition O) VALID; L6 NEW; L2 (Theorem C)
      and the C′ part of L4 NOT RECONSTRUCTED (its multiplicity route for islands at ℓ > 0 fails by L5); nothing INVALID. Level 2
      (`blind_statements_A2.md`: Lemmas E, MF, K, ∂, the assembly and the rectangle version, statements only) sent to the same blind
      06:39 PT. Version 2 CONFIRMED by the auditor at 06:42 PT (md5 bb21a95c…, §9). Blind level 2 FINAL 07:12 PT (md5 5fc59769…,
      638 lines): E, MF, K, ∂, assembly, rectangles VALID with its own proofs; L2 and L4 VALID. VERIFIED 07:22 PT → N225 sheet items
      (5) (Theorem A), (6) (Theorem C, Corollaries A′, C′), (7) (Theorem D), Proposition O as a remark; target closed;
    - rank 5, N095(a): upper tail at speed R and large components at speed R² for analytic q*W (q holomorphic in a tube,
      decay β > 2) (bc-0b578ce3, `targets/analytic-upper-tail/`, launched 2026-12-21 03:13 PT): constructor A DONE 03:55 PT, all
      [proved] — Theorems AU (speed R), AL (large components, speed R²), Corollary AC (two-sided, speed R) for the class 𝒜
      (including power-law kernels (1 + |x|²)^{−γ}); Theorems GU, GL for Gevrey kernels (finite-range fields included) at speeds
      R^{1/𝔰}, R^{2/𝔰}. Hostile audit A bc-f5e9a055 and blind A (level 1, claims Y1–Y5) bc-e35ea72a launched about 03:57 PT.
      Blind A FINAL 04:26 PT: Y1–Y4 VALID (Gevrey route at 𝔰 = 1 also re-proves Y1, Y2), Y5 NEW AS FAR AS WE CAN TELL. Hostile audit
      A FINAL 04:38 PT: VALID WITH FIXES (F1–F4). VERIFIED 04:40 PT → recorded above (item (9)). Constructor version 2 DONE 04:42 PT
      (md5 4a92c13e…, 769 lines), CONFIRMED by the auditor 04:45 PT; target closed;
    - rank 3, N225 Q2 / BMM25 Question 1: Var N(R) ≥ cR^d for q*W without ∫q > 0 and with β₀ < 9d, by rank 1's
      big-bump route on white-noise blocks (bc-a860b72b, `targets/whitenoise-variance-lower/`, launched about 03:33 PT): constructor A
      DONE 04:22 PT, PROVED — Theorem A (Var N ≥ cR^d for q*W, q ∈ C³, decay β > d for |α| ≤ 3, no condition on ∫q, every level,
      both counts, cubes; plane-wave bump + tangency count), Corollary B (σ² > 0 in BMM25 Theorem 3, decay for |α| ≤ 4; answers BMM25
      Question 1 for this class); balls conditional. Hostile audit A bc-f66ed789 and blind A (level 1, claims P1–P3) bc-2d359117
      launched about 04:24 PT. Hostile audit A FINAL 05:13 PT: Theorem A, Corollary B VALID WITH FIXES (F1, citation scope);
      novelty: ∫q = 0 NEW; ∫q ≠ 0 known for β > 9d (BMM24), partially known in d = 2 (BMM22), new otherwise. F1 and R1–R7 sent to
      the constructor for version 2 (version 2 DONE 05:19 PT, md5 0f985615…; confirmation by the auditor requested 05:22 PT).
      Blind A FINAL 05:24 PT: P1, P2 VALID (own proof: resampling moves a concave local maximum across ℓ); P3(a) NEW, P3(b) too
      strong in d = 2. VERIFIED 05:28 PT → recorded above (items (3)–(4)). Version 2 CONFIRMED by the auditor 05:32 PT; target
      closed;
  - Eighth pass (launched 2026-12-21 05:04 PT after the seventh-pass list was used up):
    - N095(a) lower tail at speed R^m for q*W on R^m, m ≥ 3 (Theorem A), optimality for Bargmann–Fock (Theorem B), levels ℓ ≠ 0
      (Theorem C, secondary); the seventh-pass note 5 transplant of the all-m Kostlan lower-tail machinery (bc-b8c20a3b,
      `targets/rm-lower-tail/`, due 08:00 PT): constructor A DONE 05:43 PT (md5 50d3a4f9…, 739 lines), PROVED — Theorem A (speed R^m,
      every m ≥ 2, three L² derivatives, β > m used only in the variance row sum), Theorem B (Bargmann–Fock, every level, speed
      R^m optimal), Theorem C (every level: ν(ℓ) by superadditivity, 0 < ν(ℓ) ≤ C(q), lower tail, L¹ law; (d) = McAuley's constant
      under C⁵), Proposition D (β > m sharp: (1+|x|²)^{−β/2}, β ∈ (m/2, m]; so β > 2 in item (1) is sharp). Hostile audit A
      bc-5a94a7f4 and blind A (level 1, claims T1–T7, brief `blind_statements_A.md`) bc-2abe4b95 launched 05:51 PT. Blind A FINAL
      06:16 PT (md5 5087fb98…): T1–T6 VALID (T4 conditional on McAuley Thm 2.2, as in the constructor), T7 NEW AFAWCT (caveat:
      compactly supported q may be folklore); nothing INVALID. Hostile audit A FINAL 06:19 PT
      (md5 2f1017d6…): all VALID; F1 (novelty: finite-range case folklore, BMR20 R^{mα/(m+α)}, FFM26 persistence bounds) and F2
      (R ≥ R_0; "can fail") applied in the sheet wording. VERIFIED 06:24 PT → N095 sheet item (11) (with R1, R5, R7: the planar
      item (1) credit gets the finite-range caveat); paper nodal-concentration-bf novelty sentence flagged for the final rebuild.
      Target closed;
    - N095(a) upper tail in R^m, m ≥ 3: speed R for Bargmann–Fock and the analytic class, large components at speed R^{m/(m−1)}
      expected, via the face recursion of the Kostlan upper tail (bc-5f99e869, `targets/rm-upper-tail/`, due 08:30 PT): constructor A
      DONE 05:57 PT (md5 57cfd6d7…, 490 lines), PROVED — Theorem U (speed R, Bargmann–Fock and every q ∈ 𝒜_m, β > m), Theorem L
      (diameter ≥ δ, speed R^{m/(m−1)}), Proposition 4.3 (joint tails ∏e^{−cκ^{1/k}} on separated k-faces; Taylor–Cauchy in the
      tube), Corollary 2S(a) (two-sided at speed R for Bargmann–Fock and |K| ≤ e^{−b|x|^α}, α ≥ m/(m−1), with BMR20 Cor. 1.6);
      speed R^m conditional on (OBT_k). Hostile audit A bc-4a8a12b2 and blind A (level 1, claims V1–V5, brief
      `blind_statements_A.md`) bc-61f4e6e8 launched 06:00 PT. Sheet-item number clash with `rm-lower-tail` (both propose (11));
      the next free number is (12). Blind A FINAL 06:37 PT (md5 228eb26a…): V1–V4 VALID with its own proofs (measurability of
      N^{≥δ} proved), V5 NEW AFAWCT. Hostile audit A FINAL 06:41 PT (md5 72b3ec33…): no fatal error; F1 (outer probability for
      N^{≥δ}) and F2 (Remark 5.3 cites [AU] Lemma J₀, not Prop. J^τ); R1–R5 optional. BOTH PASS. Before the verdict, both checkers
      were asked (by 06:45 PT) to confirm that every q ∈ 𝒜_m satisfies (W1_m)–(W3) of item (11), which would make Corollary 2S(b)
      unconditional (two-sided at speed R for every q ∈ 𝒜_m). Both answered YES (addenda 06:44–06:45 PT). VERIFIED 06:50 PT →
      N095 sheet item (12) (upper tail at speed R and N^{≥δ} at speed R^{m/(m−1)} for every q ∈ 𝒜_m, m ≥ 2; with (11),
      two-sided at speed R). F1, F2, R1, R5 and the row-15 tag sent to the constructor (bc-5f99e869) for version 2 at 06:50 PT;
      version 2 DONE 06:52 PT (md5 06242ff7…, 508 lines), CONFIRMED by the auditor 06:54 PT. TARGET CLOSED;
    - eighth-pass planner (bc-83e49025, `targets/EIGHTH_PASS_CANDIDATES.md`): DONE 05:21 PT (md5 64c85a57…, 323 lines), five
      candidates; all five launched 05:36 PT (neutral prompts, same-VM workers):
      - rank 1, N094: Var N(f_L) ≥ c L^m for the trigonometric ensembles (cube and ball) on T^m, m ≥ 2, by smooth band-limited
        bumps (Gram matrix Schwartz in L(c − c')) plus the verified Hoeffding/one-bump route (bc-89a2f881,
        `targets/trig-variance-lower/`, due 09:30 PT): constructor A DONE 06:25 PT (md5 5527513a…, 916 lines), PROVED — Theorem A
        (Var N ≥ c_mL^m, every m ≥ 2, cube and ball, non-effective constants), Corollary B (N ≤ V ≤ N + 1 on 𝕋^m), Theorem C (a
        one-bump theorem without decay of correlations). Hostile audit A bc-06e3eeac DONE 07:12 PT (md5 0580da40…, 585 lines):
        VALID WITH FIXES (F1, F2 constructor file only; F3–F5, R10 sheet). Blind A bc-a902751e DONE 07:10 PT (md5 1d63efb6…,
        532 lines): V1, V2 VALID by the large-bump route, V1 NEW. VERIFIED 07:16 PT → N094 sheet item (4) (audit §7 blocks
        (a)–(i); §13 → §14 slip fixed). Constructor version 2 DONE 07:26 PT (md5 d32cf67f…, 1010 lines, F1–F4, R1–R8, R10);
        CONFIRMED by bc-06e3eeac 07:38 PT. TARGET CLOSED;
      - rank 2, N095(b): lower tail at speed L^m for the trigonometric ensembles (m = 2 first), by a smooth spectral split
        f_L = f_χ + r with f_χ a q*W field on the flat torus of side 2πL, plus Plancherel–Pólya for r (bc-b8691219,
        `targets/trig-lower-tail/`, due 09:30 PT): constructor A DONE 06:20 PT (md5 711c5bd4…, 749 lines), PROVED — Theorem A
        (speed L^m, every m ≥ 2, cube and ball), Theorem B (speed L^m optimal). Hostile audit A bc-9817fdc6 and blind A (level 1,
        claims Y1–Y4, brief `blind_statements_A.md`) bc-2a0ca797 launched 06:30 PT. Blind A DONE 06:58 PT (md5 12db2750…, 457
        lines): Y1–Y3 VALID (own proofs; Y3 stronger: P{N = 0} ≥ e^{−C′L^m}), Y4 NEW AS FAR AS WE CAN TELL — by a different route,
        the lower-deviation half of NS09 (Gaussian isoperimetry on the coefficient vector); credit NS09's mechanism. Hostile audit A
        DONE 07:02 PT (md5 538db7ce…, 468 lines): no mathematical error; F1 (narrow the credit, MW26 §3.3), F2 (header and Answer box).
        VERIFIED 07:10 PT → N095 sheet item (13) (lower tail at speed L^m, optimal, m ≥ 2, cube and ball). TARGET CLOSED;
      - CREDIT CHECK (launched 07:06 PT, bc-eef35e70, `targets/ns09-lower-tail/`, due ~09:45 PT). The trig blind's Remark 4
        suggests that the recorded lower tails at the volume speed (N095 items (1), (8), (11), and the paper
        `paper/nodal-concentration-bf`) also follow in about a page from NS09's lower-deviation argument in the Cameron–Martin
        space, once Σ_cubes sup|h|² ≤ C‖h‖²_H (true for q*W with sup-integrable q, β > m). The constructor writes the proof,
        checks which items it reproves, searches the literature (Pri26, RV19, BMR20, NS16, Roz, …), tries the converse
        (spectral density not bounded ⇒ volume speed fails), and proposes credit changes. No recorded text changes until this
        is verified. Constructor A DONE 08:01 PT (md5 98063993…, 782 lines),
        COMPLETE: Theorem 1 (criterion (CM) ⇒ lower tail at the volume speed, every level, every convex S, no decay), Proposition 2
        ((CM) for ∫sup_{|y|≤1}|q(x+y)|dx < ∞ and for amalgam densities; (CM) ⇒ bounded density), Theorem 3 (Kostlan, every m ≥ 1,
        every level, every open U), Remark 7.4 (BMW limit fields, α < 1), Theorem 4 (converse; (b) conditional on Kac–Rice).
        Verdicts: items (1), (8), (11) reproved (lower tails only), none known, none wrong; credit lines to name the NS09 route.
        Hostile audit A (bc-23ee4aad, due 10:20 PT) and blind A (level 1, Z1–Z7; bc-c433fae5, due 10:45 PT) launched 08:15 PT.
        Hostile audit A DONE 08:54 PT (md5 4bac531a…, 753 lines): VALID WITH FIXES (F1 Lemma K volume bound for s ≤ π/2, F2 domains
        vs components for BMW, F3 ν(ℓ) ∈ [0, ∞] under weaker hypotheses, F4 Theorem 4(a) constants, F5 Kac–Rice step of 4(b) (then
        [proved]), F6 drop "no decay of correlations", F7 Lemma K is standard, F8 sheet text, F9 Remark 7.5). Items (1), (8), (11)
        keep "new as far as we can tell". Version 2 requested 08:59 PT. Blind A DONE 09:05 PT (md5 033a82cf…, 657 lines): Z1–Z6
        VALID (own proofs; Z5(b) unconditional by a Gauss-map bound and a co-area first-moment bound). New credit: Hegde
        arXiv:2612.12353 (Dec 2026; Lemma 4.1 restriction estimate ~ (CM); Theorem 1.3 critical-point holes give special cases
        of Theorem 4(b)) and Lakshmi Priya Theorem 1.8 / Lemma 5.1; sent to the constructor for version 2 at 09:07 PT. Version 2
        DONE 09:19 PT (md5 20d99f50…, 1088 lines; F1–F9, R1–R11, C1–C2); confirmation requested 09:21 PT from bc-23ee4aad.
        CONFIRMED WITH REMARKS 09:37 PT (audit md5 436de5b0…; V2-1–V2-4 sheet text, final LaTeX in §9.7; (15) needs no change).
        VERIFIED 09:41 PT → N095 items (16)–(18), credit sentences for (1), (8), (11), bib Heg26 (commit 57ed9acb). TARGET CLOSED
        (optional constructor v2.1: V2-5);
      - rank 3, N095(b): upper tail at speed L and large components at speed L^2 (m = 2) or L^{m/(m−1)} (m ≥ 3) for the
        trigonometric ensembles (bc-d873605b, `targets/trig-upper-tail/`, due 10:00 PT): constructor A DONE 06:20 PT (md5
        9e7f096c…, 409 lines), PROVED — Theorem A (speed L, every m ≥ 2, cube and ball), Theorem B (N^{≥δ}, speed L^{m/(m−1)}); B⁺
        (speed L^m for m ≥ 3) conditional on Lemma U_T^{(k)}. Hostile audit A bc-2aa6367e and blind A (level 1, claims Z1–Z4)
        bc-dbff938c launched 06:30 PT. Both trig targets proposed item (11), which is now taken: renumber when recorded. Hostile
        audit A DONE 07:02 PT (md5 17113b8d…, 325 lines): VALID WITH FIXES (F1 measurability in Theorem B; W1, W2 sheet text;
        C1–C4). F1, C1–C3, W1 sent to the constructor for version 2 at 07:11 PT. Blind A DONE 07:12 PT (md5 6de231a3…, 597 lines):
        Z1–Z3 VALID (own route; Z3 for outer probability), Z4 NEW. VERIFIED 07:14 PT → N095 sheet item (14), merged with (13) in the
        header, Answer box and Still open. Version 2 (md5 c4e5490c…) CONFIRMED by the auditor 07:19 PT; target closed;
      - rank 4, N094: Var N_d ≍ d^{m/2} for every real algebraic (Kodaira) ensemble, transplanting both Kostlan bounds via
        Bergman-kernel asymptotics (bc-a30cd328, `targets/algebraic-variance/`, due 10:30 PT): constructor A DONE 06:36 PT (md5
        f7898082…, 883 lines, no code), PROVED — Theorem A (Var N_d ≤ Cd^{m/2}), Theorem B (≥ cd^{m/2}, d ≥ d_0), Corollaries C
        (≍ E N_d) and D (nodal domains), K1–K3 (Kostlan on ℝP^m; Var N(𝕊²) = 4 Var N(ℝP²)). Also proposes N094 item (4): clash with
        rank 1, renumber when recorded. Hostile audit A bc-991be565 and blind A (level 1, claims G1–G5, brief
        `blind_statements_A.md`) bc-6aa19ef9 launched 06:45 PT. Blind A DONE 07:25 PT (md5 f789e64c…, 627 lines): G1–G4 VALID
        (own proofs; G2 non-effective; G3 via |Ω_d − N_d − b_0(ℝX)| ≤ b_1(ℝX; F_2)), G5 NEW. Hostile audit A DONE 07:29 PT (md5
        c6cf3ba4…, 437 lines): VALID WITH FIXES, no gap (F1–F3 constants only, constructor file; F4 citations, F5 item number).
        VERIFIED 07:33 PT → N094 sheet item (5). Constructor version 2 DONE 07:47 PT (md5 520bddfa…, 958 lines; F1–F5 and
        R1–R8 applied, no statement changed). Version 2 CONFIRMED WITH REMARKS 07:57 PT; version 2.1 (08:04 PT, md5 f971948f…; the §12 label and a K4 note for odd n)
        checked by the coordinator against the diff; target closed;
      - rank 5 (grade B), N094: the limit of n^{−m/2} Var N for Kostlan and a CLT, by the BMM24 martingale method; obstruction
        report if uniform stabilization does not close (bc-2dba8c15, `targets/kostlan-variance-limit/`, due 11:00 PT): constructor
        A DONE 06:47 PT (md5 1d47310c…, 676 lines, no code), PARTIAL — Theorem A (lim n^{−m/2} Var N = 2|𝕊^m|σ²_BF(m), every
        m ≥ 2; Palm uniqueness for Bargmann–Fock from Severo), Corollaries A.1–A.3 (positivity, nodal domains, ℝP^m counts),
        Proposition C (N(𝕊^m) = 2N(ℝP^m) − N_self; for m ≥ 3 and even n ≥ 4, P(N_self ≥ 2) > 0, which agrees with K3 of
        `algebraic-variance`); Theorem B (CLT) NOT proved, the missing lemma is a stratified BV structure for block counts.
        Hostile audit A bc-4e816bf1 and blind A (level 1, claims H1–H5, brief `blind_statements_A.md`) bc-8d69c466 launched
        06:52 PT. Also proposes N094 item (4) (third claimant; it becomes item (6) if verified). Blind A DONE 07:40 PT (md5 86a76716…,
        506 lines): H1–H4 VALID (own proofs; its own Palm transfer lemma carries H1), H5 NEW. Hostile audit A DONE 07:49 PT (md5
        622287a2…, 555 lines): VALID WITH FIXES (F1 a quantifier in Lemma 6.1(iii), F2–F3 measurability, F4 §11 wording, F5 sheet
        text incl. the remark after item (5): the identity holds for odd n in every dimension). VERIFIED 07:50 PT → N094 sheet item
        (6) (commit a41c495f). Constructor version 2 DONE 08:06 PT (md5 c2660cdb…, 809 lines; statements unchanged; F1–F5, R1–R8);
        CONFIRMED WITH REMARKS 08:18 PT (C1, C2 editorial); version 2.1 (08:26 PT, md5 bb7a445a…) checked by the coordinator
        against the diff; target closed;
  - Thirteenth pass (last): planner bc-db42cc84 launched 11:08 PT (`targets/THIRTEENTH_PASS_CANDIDATES.md`, due 11:55 PT; up to
    three short grade-A candidates, constructors to deliver by about 13:30 PT). Twelfth-pass reserve R1 launched at the same
    time as its own target: N180, a Dini modulus of DG forces C¹ solutions for every A, stretch the square-Dini conjecture B6
    (constructor bc-e50a70df, `targets/dini-threshold/`, grade B, due about 13:15 PT).
    Constructor A DONE 12:11 PT (md5 80dc4590…, 773 lines): PROVED Theorem D (Dini modulus of DG ⇒ C¹ solutions, any A; identity
    K′A = −K(I−P_0), interior estimate uniform in A, L² Campanato iteration), Corollary D′ (α-Hölder endpoint of (vii)), Cm (commuting
    ⇒ Lipschitz, no modulus), S (example (v): no Dini modulus along the curve, exact order (log 1/r)^{−1/2}); B6 NOT CLAIMED (Lemma W
    proved false, Proposition WF). Hostile audit A (bc-14742999, 12:47 PT, md5 79dc62f0…): VALID WITH FIXES, sheet text and credits only.
    Blind A (bc-2e832ca7, 12:49 PT, md5 39d37663…): P1–P7 VALID. **VERIFIED 12:52 PT → N180 item (viii)** (commit aa578254; paper revision
    2.2, credits only). Target closed.
    Planner DONE 11:37 PT, `targets/THIRTEENTH_PASS_CANDIDATES.md` (md5 0d563156…, 459 lines; it ran one read-only git status,
    nothing else). Two candidates, both in the nodal block. Constructors launched 11:40 PT (same VM):
      - rank 1, N225: Theorem M — Morse inequalities ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫(p_d − p_{d−1}) (and with −p_0 for ν_LS), the
        conditional Hessian −(u/σ²)Λ + Z at high levels, hence D⁺ν_⋆ < 0 on [ℓ_0, ∞) in every dimension without isotropy and
        Var N_⋆ ≥ cR^{2d−α}L(R) at every |ℓ| ≥ ℓ_0 via item (9) (bc-40c39bef, `targets/highlevel-variance-order/`, grade A,
        due about 13:10 PT);
        Constructor A DONE 12:21 PT (md5 082918c0…, 972 lines; code_A), PROVED: Theorem M(a)–(c), an explicit crude threshold ℓ_*,
        balls, and (c) for every 0 < α < d (finite-R comparison with an error proportional to the level shift replaces the only use
        of α < 2 in item (9)). Proposed as a new item after (9). Fresh hostile audit A bc-4220ce21 and blind A (level 1, claims
        P1–P7) bc-2a0bde17 launched 12:33 PT, due about 13:45 PT. Both DONE (13:11 and 12:59 PT), VERIFIED 13:34 PT →
        recorded above (item (10)); target closed.
      - rank 2, N095(b): the upper tail for band-limited ensembles, Theorem B_T on flat tori with annular cutoffs first (grade A,
        close to item (14)), then B_S on the round S^2 (A−) and S^m, m ≥ 3 (B): speed T for N, T^{m/(m−1)} for N^{≥δ}
        (bc-e10fb570, `targets/bandlimited-upper-tail/`, due about 13:35 PT).
        Constructor A DONE 12:21 PT (md5 d018b14e…, 502 lines, 112 kB: read in parts; code_A), PROVED: B_T (flat tori, every m ≥ 2),
        B_S on 𝕊² (speeds T and T²) and on 𝕊^m, m ≥ 3 (speeds T and T^{m/(m−1)}); two-sided at speed T with (19), also for nodal
        domains. New inputs on the sphere: smooth spectral split with an independent thin shell, and a tube integral on the
        complexified sphere that is diagonal in the coefficients. Proposed as a new item after (23). Fresh hostile audit A
        bc-2d89f62d and blind A (level 1, claims P1–P5) bc-ce7e77bb launched 12:33 PT, due about 13:50 PT. Both DONE (12:57 and
        13:03 PT), VERIFIED 13:34 PT → recorded above (item (24)); target closed.
    Reserves: R1 split rank 2 between sphere and torus constructors; R2 N225 (9) for 2 ≤ α < d at very high levels (grade C).
  - Papers in progress (launched 14:22 PT): `paper/invariant-colouring-gap/` (N194, bc-069d37e7, draft due 15:30 PT) and `paper/bernstein-extremal-structure/`
    (N155, bc-4c5c2bab, draft due 15:35 PT), and `paper/local-asymmetry-sharp/` (N081/N083(a), bc-6d4e00e4, launched 14:28 PT, draft due 15:40 PT); each needs two
    independent paper audits.
  - Natural-speed attack on N095 (upper tail at speed (linear scale)², natural for m = 2): plan `targets/NATURAL_SPEED_BRIEF.md` (peaks,
    deterministic counts, averaging lemma, k chosen points, Kergin–window decoupling, big boxes; unverified). Four constructors launched
    13:32 PT, same VM, report due 14:50 PT, hard 15:00 PT; then fresh hostile audits and level-1 blinds, recording before 17:30 PT:
      - A, Bargmann–Fock on ℝ^m: bc-6fff0d9f, `targets/natural-upper-tail-bf/`. DONE 14:20 PT (md5 6ee07822…, 588 lines): CLAIMED PROVED, speed R² for every
        m ≥ 2 and every level (exact for m = 2), joint tails without separation, one-box tail, components of diameter ≥ δ at speed R³ for m = 3.
        Audit bc-e5f75880 (due 15:50 PT), blind bc-dae673fc (due 15:55 PT), launched 14:25 PT;
      - B, band-limited on 𝕋^m and 𝕊^m: bc-99ca1e52, `targets/natural-upper-tail-bandlimited/`. DONE 14:18 PT (md5 44227920…, 453 lines): CLAIMED PROVED,
        speed T² on tori, spheres and (R²) for stationary band-limited fields on ℝ^m. Audit bc-d88e212e (due 15:50 PT), blind bc-9548e850 (due 15:55 PT),
        launched 14:25 PT;
      - C, Kostlan on 𝕊^m: bc-1741304f, `targets/natural-upper-tail-kostlan/`. DONE 14:05 PT (md5 eaecf64b…, 513 lines): CLAIMED PROVED, speed n for every
        m ≥ 2 and every level (natural for m = 2), joint tails, optimality for m = 2. Audit bc-a427735f, blind bc-3cd01510, launched 14:19 PT, due 15:40–15:45 PT;
      - D, tube class on ℝ^m (simplest case): bc-6b7143ec, `targets/natural-upper-tail-tube/`. DONE 14:15 PT (md5 c71ebba5…, 529 lines): CLAIMED PROVED, speed R²
        for every m ≥ 2 and every level under (H) and (L) (natural for m = 2), components of diameter ≥ δ at speed R³ for m = 3. Audit bc-182dc78b, blind bc-97ee0b1c,
        launched 14:19 PT, due 15:40–15:45 PT.
  - Fourteenth pass (fresh eyes on open sheets, after the change of settings): brief `targets/FOURTEENTH_PASS_BRIEF.md`; eight constructors launched
    12:46–12:48 PT, same VM:
      - fixed target N155 (Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii: extremal function for |x|^p; argument principle for the
        polynomial extremals, boundary injectivity from E sin v sinh u = |sin(πp/2)||x|^p, Hurwitz limit, converse): bc-8ca0d632,
        `targets/bernstein-extremal-structure/`. DONE 13:28 PT (md5 bf0dca89…, 503 lines): CLAIMED PROVED for every p > 0 not an even
        integer, with right-hand side sgn(x)|x|^p (the printed form for p = 1; false as printed for p ≠ 1); classification of all
        symmetric solutions (one for each L ≥ L_0, none below). Hostile audit A bc-4a12bbf5 and blind A (claims B1–B9) bc-5a97e203
        launched 13:38 PT; both DONE (14:07 and 14:08 PT), VERIFIED 14:20 PT → N155 green (commit 3baaf633); target closed;
      - fixed target N194 (chromatic number 3, invariant chromatic number ≥ 2^n on F_N × Z^n; torus-knot example): bc-bb55455f,
        `targets/invariant-colouring-gap/`. DONE 13:36 PT (md5 a144020b…, 671 lines): CLAIMED PROVED, on F_2 every pair 3 ≤ k ≤ K occurs as
        (χ, χ_inv); infinite set with χ = 3 and measurable recurrence; periodic colourings; other groups. Hostile audit A bc-517a3cb9
        and blind A (claims C1–C8) bc-282ee91a launched 13:38 PT; both DONE (14:04 and 14:05 PT), VERIFIED 14:20 PT → N194 green (commit 3baaf633); target closed;
      - own choice within one area, due 14:20 PT, hard 14:45 PT: weighted/Bellman bc-3f80af9b (hint: N002), Riesz transforms bc-5201a2e0
        (hint: N054), convex geometry bc-d67cdc25 (hint: N118), uncertainty/lacunary bc-3a4b76da (hint: N127), probability/cube
        bc-cd121e92, analytic functions/evolution bc-b9112bfb (hint: N227).
        The last one chose N081 and N083(a), `targets/local-asymmetry-sharp/`. DONE 13:26 PT (md5 9eef120d…, 445 lines): CLAIMED PROVED,
        ratio ≥ a(g)/log λ on every smooth closed surface (no loss), and radii of asymmetry ≤ C/log λ are O(λ^{−1/2}); similarity
        principle for g = φu + iv/φ. Hostile audit A bc-8e7c34ae and blind A (claims A1–A5) bc-91f96be2 launched 13:38 PT, due 14:55 PT.
        Audit DONE 14:03 PT (md5 3f85bc50…): VALID WITH FIXES (wording and credit only); its Remark R1 (a better rate in Theorem 4) is unverified.
        Blind DONE 14:18 PT (md5 3dbb643f…): A1–A4 VALID by a different route. VERIFIED 14:26 PT → N081 green, N083 green (commit 89e7b929). Extensions E1 (measurable coefficients)
        and E2 = R1 (log²): audit B bc-019c1e60, blind B bc-6762e399, launched 14:26 PT, due 15:35–15:40 PT.
        The other five DONE 13:35–13:49 PT, all with claims; hostile audits and level-1 blinds launched about 14:10 PT, due 15:25–15:40 PT:
          - N207 and N205, `targets/cube-poincare-duality/` (md5 11c33c87…, 273 lines): CLAIMED PROVED, E|f|^p − |Ef|^p ≤ E|∇f|^p for real f on the
            cube, every n, 4/3 ≤ p ≤ 2; so c_p = T_p = 1 there (exact sum-of-squares certificate at q = 4, interpolation, duality).
            Audit bc-ed7167b0, blind bc-3317b1ec;
          - N118, `targets/busemann-k-intersection/` (md5 59b3d808…, 470 lines): CLAIMED PROVED for all star bodies if k divides n, k < n/2, with
            the equality case; asymptotic answer for all k < n/2. Open: k not dividing n. Audit bc-857720a7, blind bc-563e57ba;
          - N054, `targets/cauchy-pv-zero-density/` (md5 aa9c4303…, 553 lines): CLAIMED PROVED, positive atomless solutions are rectifiable and
            absolutely continuous with respect to arc length; no solutions of zero linear density. Audit bc-b7fd207c, blind bc-3d8e4c73;
          - N127, `targets/lambda-p-log-integrability/` (md5 982c6ab3…, 434 lines): CLAIMED PROVED, finite forms of both directions, (c)_p ⇒
            Λ(2), necessary conditions, a test family; the conjecture stays open. Audit bc-2a20c78f, blind bc-b2c23f29;
          - N002, `targets/strong-ap0-infinite/` (md5 8836070a…, 477 lines): CLAIMED PROVED, strong (A_{p,0}) in infinite dimensions gives no
            imbedding theorem, sharp power growth N^{β+o(1)}; sharp exponent for bases of Hilbert spaces. Audit bc-f544138d, blind bc-c2d94ef2.
    Then a fresh hostile audit and a fresh level-1 blind for each complete result, recording before 17:30 PT.
  - Seventeenth pass (the last one; brief `targets/SEVENTEENTH_PASS_BRIEF.md`), launched 15:44 PT, reports due 16:50 PT, hard 17:00 PT; hostile
    audits and level-1 blinds 17:00–17:55 PT; nothing is recorded after 18:30 PT:
      - fixed targets: S1, N095 for planar fields of finite smoothness (bc-6fff0d9f, `targets/upper-tail-finite-smoothness/`); S2, N174 (bc-94de6c9a,
        `targets/reverse-jensen/`); S3, N073 (bc-5b52c553, `targets/weakly-correlated-lattice/`);
      - own choice in one area: weighted/Bellman bc-3f80af9b, approximation and lemniscates bc-8ca0d632, Riesz transforms bc-5201a2e0, convex geometry
        bc-d67cdc25, probability and fractals bc-bb55455f, analytic functions and evolution bc-b9112bfb.
  - Two papers on N095 at the natural speed, launched 15:46 PT, drafts due 16:55 PT, hard 17:05 PT, then two paper audits each:
    `paper/nodal-upper-tail-plane/` (stationary planar fields, items (25), (26); bc-6b7143ec) and `paper/nodal-upper-tail-ensembles/` (Kostlan,
    trigonometric and band-limited ensembles, items (27), (28); bc-1741304f).
  - Fifteenth pass (last; brief `targets/FIFTEENTH_PASS_BRIEF.md`): three fixed targets, constructors launched 14:15 PT, due 15:35 PT, hard 15:50 PT:
      - N149, a Jacobi counterpart of Simon's higher-order Szegő conjecture: bc-2527ccd4, `targets/jacobi-simon-counterpart/`;
      - N127, does log-integrability imply Λ(q)?: bc-2a4d48be, `targets/lambda-p-direction-two/`;
      - N139, is U(𝕋) large?: bc-bf87b095, `targets/u-large-bang/`.
  - Twelfth pass: planner (bc-d143410a) DONE 10:18 PT, `targets/TWELFTH_PASS_CANDIDATES.md` (md5 29d3d16a…, 414 lines): two
    candidates, both in the nodal block with a grade-A core; outside it nothing reached grade A (reserves: R1 the N180 Dini
    threshold, grade B; R2 Theorem S(e) as its own target; R3 N145 gap case, grade C; R4 the N095 (19) upper tail, only after
    `algebraic-upper-tail` reports). Constructors launched 10:21 PT (same VM), due about 12:15–12:20 PT; checks then due about
    14:30 PT, everything recordable before 17:30 PT:
      - rank 1, N095: P{N_S(R) = 0} ≥ ⅛exp(−C log R/ρ^♯(c/R)), ρ^♯(r) = sup_{|λ|≥1} ρ(B(λ, r)) (a strong high-frequency plane
        wave leaves no compact component); criterion for speed R^m; locally bounded C^∞ example with cost R^ε log R; Lakshmi
        Priya's speed sharp up to log R for atomless measures on S¹; stretch (e) log R → log(2+|λ|) (bc-cf60b105,
        `targets/spike-lower-tail/`, grade A, stretch B);
        Constructor A DONE 10:58 PT (md5 0bf476e3…, 771 lines; code_A checks), PROVED: S(a)–(d), the stretch S(e) (via ns09 Lemmas
        8.1–8.3) and C10.1 (a lower tail at speed R^m forces p ≤ C log(2+|λ|)). Mechanism credited to Feldheim–Feldheim–Lakshmi
        Priya Prop. 1.1 (m = 1) and item (18); new as far as we can tell. Hostile audit A bc-2b012092 and blind A (level 1, claims
        P1–P7) bc-dc5c0378 launched 11:04 PT, due about 12:50 PT.
        Blind A DONE 11:35 PT (md5 c74bc24b…, 462 lines): P1–P6 VALID (own proofs; P1 with ½ for ⅛; inner probabilities for P1–P3,
        Lemma 6.1 measurability for P5–P6), P7 VALID as far as the searches go (Hegde one-line special cases noted). Waiting for
        hostile audit A.
        Hostile audit A DONE 11:43 PT (md5 24367aeb…, 437 lines): VALID WITH FIXES (F1–F4, F9 sheet text; F5–F8 record);
        NEW AS FAR AS WE CAN TELL. VERIFIED 11:46 PT → N095 item (23) (after (22)). TARGET CLOSED.
      - rank 2, N094: Var N(f_T) ≤ CT^m(1 + T^m∫∫|K̃_T|) ≤ CT^{3m/2} for band-limited ensembles (0 ≤ α < 1) on every closed
        manifold; fallbacks the round S^m and annular torus cutoffs (bc-e521c3b0, `targets/bandlimited-variance-upper/`, grade A−).
        Constructor A DONE 10:58 PT (md5 86deabbe…, 801 lines; code_A sphere checks), PROVED: (V1), (V2) Var N, Var Ω ≤ CT^{3m/2} on
        every closed manifold (truncation N_K = min(N, K); local Weyl law only), (V3) T^{(3m−1)/2} on round S^m and flat T^m (constant V;
        Szegő, Yudin). Euclidean (V1) known (BMM25 Thm 4); rest new as far as we can tell. Hostile audit A bc-52b8030f and blind A
        (level 1, claims P1–P6) bc-6f47321a launched 11:01 PT, due about 12:45 PT.
        Hostile audit A DONE 11:24 PT (md5 8b13927c…, 426 lines): VALID WITH FIXES (F1 placement after item (8), F2 header, F3 Lebesgue
        constants classical, F4 neutral What remains); R3: T^{(3m−1)/2} on every closed manifold by the classical Lebesgue-constant
        bound, recommended as a follow-up target. Waiting for blind A. Follow-up target `targets/bandlimited-variance-lebesgue/`
        (Theorem L: sup_x∫|K_T(x,·)| ≲ T^{(m−1)/2} on every closed manifold, hence T^{(3m−1)/2} with (V1)) sent to constructor
        bc-e521c3b0 at 11:31 PT, due about 12:15 PT; then a fresh hostile audit and blind.
        Blind A DONE 11:28 PT (md5 89968f90…, 516 lines): P1–P5 VALID (own Theorem R; pointwise normalised field; Szegő summation
        by orthogonality), P6 consistent. VERIFIED 11:33 PT → N094 item (9) (after (8); F1–F4 applied). TARGET CLOSED.
        Follow-up `targets/bandlimited-variance-lebesgue/`: constructor A (bc-e521c3b0) DONE 11:45 PT (md5 1d2e9fb4…, 428 lines),
        PROVED (L1) sup_x∫|K_T(x,·)| ≲ T^{(m−1)/2} on every closed manifold (Sogge 2002 §3 finite-propagation-speed route, local Weyl
        law cited), (L2) ∬|K̃_T| ≲ T^{−(m+1)/2}, (L3) Var N, Var Ω ≲ T^{(3m−1)/2} with (V1); proposes an upgrade of item (9).
        Fresh hostile audit A bc-12209c6d and blind A (level 1, claims P1–P5; bandlimited-variance-upper forbidden to it) bc-56786bad
        launched 11:49 PT, due about 13:15 PT. Blind A DONE 12:08 PT (md5 cb958aa4…, 326 lines): P1–P4 VALID (own proofs; P1 by
        smoothing + finite propagation speed + Hörmander 1968 Thm 5.1 cluster bound; P4 by Darboux, also Kushpel Thm 1), P5: P3 part
        confirmed, P1 part not certified (Colzani–Travaglini 1991 not obtainable; review only).
        Hostile audit A DONE 12:18 PT (md5 adac7a02…, 387 lines; code_audit_A): VALID WITH FIXES F1–F6, all sheet text (local Weyl
        law = Hörmander 1968 Thm 1.1; L² bound = Hörmander 1969 Thm 6.1; (L1) in print in Seeger 1991 p. 472). VERIFIED 12:35 PT →
        N094 item (9) upgraded to T^{(3m−1)/2} on every closed manifold. TARGET CLOSED.
  - Eleventh pass: planner (bc-b9c7a872) DONE 09:31 PT, `targets/ELEVENTH_PASS_CANDIDATES.md` (md5 961061fe…, 375 lines): three
    candidates, all transplants or short arguments on half sheets; nothing outside the nodal block reached grade A (best reserve:
    the N180 Dini threshold, grade B). Constructors launched 09:36 PT (same VM):
      - rank 1, N095(b): upper tail e^{−c√d} for N_d on every real projective manifold (m = 2 core, then m ≥ 3), two-sided
        concentration with item (15) (bc-c32d90b9, `targets/algebraic-upper-tail/`, due about 12:00 PT);
        Constructor A DONE 10:12 PT (md5 998463fa…, 739 lines; code_A kernel check), PROVED: Theorem U_X (a) P{N_d > (ν+ε)V_d}
        ≤ Ce^{−c√d} for every m ≥ 2, (b) large components at speed d (m = 2) and d^{m/(2(m−1))} (m ≥ 3), (c) double cover,
        (d) two-sided with item (15), (e) m = 1. Route: [KU] plus Lemma K_X (Ma–Marinescu off-diagonal decay at complex points).
        New as far as we can tell. Hostile audit A bc-1124f72b and blind A (level 1, claims P1–P6) launched 10:15 PT, due about
        12:10 PT. Audit DONE 10:48 PT (md5 449a64fe…, 384 lines; code_audit_A non-toric Lemma K check): VALID WITH FIXES (F1 m = 1
        stability step, F2–F3 citations, F4 list of symmetry uses; sheet text = audit §6); new as far as we can tell; ANW25 Thm 2.9
        (Kostlan, m = 1) up to log, removed by (e). Blind A DONE 10:51 PT (md5 7deb7c02…, 584 lines): P1–P5 VALID (own route:
        isoperimetric bulk, quadratic form at complex points), P6 VALID. VERIFIED 10:53 PT → N095 item (22). TARGET CLOSED.
      - rank 2, N094: lim d^{−m/2} Var N_d = vol_g(ℝX)σ²_BF(m) on every real projective manifold; fallback first: Kostlan on ℝP^m,
        all degrees, m ≥ 3 (bc-15d967da, `targets/algebraic-variance-limit/`, due about 12:15 PT);
        Constructor A DONE 10:07 PT (md5 d34579c4…, 566 lines; no code), PROVED: Theorem V_X(a) lim d^{−m/2} Var N_d =
        vol_g(ℝX)σ²_BF(m), (b) nodal domains, (d) double cover; Theorem C Kostlan on ℝP^m along all n (self-antipodal variance
        o(n^{m/2})). New as far as we can tell (m = 1 known). Hostile audit A bc-a58f5bea and blind A (level 1, claims P1–P6)
        bc-a7fa2ee4 launched 10:13 PT (due about 12:00 PT). Audit DONE 10:48 PT (md5 292a4b9a…, 410 lines; code_audit_A torus
        Monte Carlo): VALID WITH FIXES (F1 false summary inequality, F2 reduction to connected X, F3 bibliography, F4 sheet text =
        audit §6); new as far as we can tell (m ≥ 2). Blind A DONE 11:05 PT (md5 e0b2f275…, 608 lines): P1–P5 VALID (one theorem
        for N_d, Ñ_d, N_conn with weights 1, 2, 0; deck-involution equivariance), P6 consistent. VERIFIED 11:10 PT → N094 item (8)
        (placed after (7)). TARGET CLOSED.
      - rank 3, N225: Var N_⋆ ≥ cR^{2d−α_K} for long-range q∗W in d ≥ 3, α_K < 2, at every level with a sign-definite Dini
        derivative of ν_⋆; order R^{2d−α_K} with BMM25 (bc-c6f7df72, `targets/longrange-variance-order/`, due about 11:20 PT;
        novelty caveat: BMM22 end of §2 and McA26 §1.1).
        Constructor A DONE 10:07 PT (md5 9e79732f…, 1051 lines; no code), PROVED: Theorem S(a) Var N_⋆ ≥ cR^{2d−α}L(R) at every
        (DC) level under a corrected (LF) (the planner's literal (LF) is false for the example, Remark 1.3), every d ≥ 2, both
        counts, first moments only (Hammersley–Chapman–Robbins + path sensitivity); (b) (DC) levels of positive measure; (RV) ⟹ (LF);
        (c) matching upper bound via BMM25; example ≍ R^{3d−2β}. d = 2 essentially BMM22; d ≥ 3 new as far as we can tell but
        expected. Hostile audit A bc-a78b3958 and blind A (level 1, claims P1–P7) bc-51036594 launched 10:10 PT (due about 11:55 PT).
        Audit DONE 10:35 PT (md5 9b859739…, 514 lines): VALID WITH FIXES — no gap; (a) for all R ≥ R_0; F1 credit: McAuley–Muirhead
        arXiv:2501.14707 (lattice GFF, every d ≥ 3, exact order R^{d+2}; lattice lower bounds), so "new for fields on ℝ^d, d ≥ 3;
        expected; lattice analogue known"; F2 Prop 7.2(i) "every k ≥ 1" → "2k > d − β"; F3 sheet normalisation (2R)^{−d}, drop
        "generic". Blind A DONE 10:40 PT (md5 22a46af1…, 513 lines): P1–P6 VALID (own routes), P7 VALID for fields on ℝ^d,
        INVALID "for any field" (MM25). VERIFIED 10:43 PT → N225 item (9) (commit d3960dc8). TARGET CLOSED.
  - Tenth pass: planner (bc-f4d8a3a0) DONE 07:52 PT, `targets/TENTH_PASS_CANDIDATES.md` (md5 08189515…, 377 lines; committed): three
    candidates, not five; the long-range lower-tail speed is deferred until `ns09-lower-tail` reports. Constructors launched 07:59 PT,
    due about 11:15 PT:
      - rank 1, N092 (red → half) and N095(b): law of large numbers and lower tail e^{−cn} for the n-th cluster of −Δ+V on S², every
        smooth V; stretch: the upper tail (bc-34c8adcb, `targets/potential-clusters/`). Constructor A DONE 08:55 PT (md5
        17b46b24…, 1067 lines), PROVED for (a) the law of large numbers in mean, (b) the lower tail e^{−cn}, and nodal domains;
        (c) the upper tail failed (conditional on a missing lemma). Hostile audit A bc-8929971a and blind A (level 1, claims P1–P7)
        bc-38f772df launched 08:59 PT. Blind DONE 09:35 PT (md5 7f8d670e…): P1–P6 VALID, P7 VALID with the CGK25 Zoll caveat.
        Audit DONE 09:57 PT (md5 6a33caeb…): VALID WITH FIXES F1–F9 (textual; §6 rebased on items (19), (20)). VERIFIED 10:01 PT →
        N095 item (21), N092 items (1)–(4) + R8 (commit 8133dd70). TARGET CLOSED;
      - rank 2, N094: Var N(f_T) ≥ cT^m for band-limited ensembles (α < 1) of −Δ_g+V on every closed manifold, m ≥ 2, and nodal
        domains, via Theorem C of `trig-variance-lower` (bc-cbfe66ff, `targets/bandlimited-variance/`). Constructor A DONE 08:45 PT
        (md5 54d47c94…, 747 lines), PROVED — Theorem 2(a) Var N ≥ cT^m (every (M, g, V), α ∈ [0, 1), m ≥ 2; spectral input only
        [BGV, Thm 2.30] and finite propagation speed; (H4) at all large distances by the smooth/edge split, Proposition 4.3), Lemma
        6.1 and Theorem 2(b) (nodal domains), Remark 7.2 (antipodal values on S²). Hostile audit A bc-d68cbe29 and blind A (level 1,
        claims V1–V5, brief `blind_statements_A.md`) bc-00302033 launched 08:53 PT. Blind A DONE 09:24 PT (md5 6b0e23c8…, 580
        lines): V1–V4 VALID (own route: smoothed-cutoff field + the order Cov f_T ≥ Cov g_T), V5 VALID with a caveat (NS20 gives
        T^σ on the round S² with constant V); Theorem C used as a black box, so the auditor was asked at 09:26 PT to give it its own
        row and re-check its proof for manifolds. Hostile audit A DONE 09:39 PT (md5 8e32f75a…, 418 lines): VALID WITH FIXES (F1–F4
        sheet text only: band by μ_j, SW (1.4) on (S^n, g) + Remark 1.3, bib, credit of local Weyl law type [SW §2.1]); row TC:
        Theorem C's proof holds on closed manifolds with tailed bumps. VERIFIED 09:45 PT → N094 item (7) (commit 11d0b9cf).
        TARGET CLOSED;
      - rank 3, N095(b): lower tail at speed D_T for band-limited ensembles on every closed manifold (the Beliaev–Muirhead–Wigman
        conjecture in exponential form), windows second (bc-7c70a74e, `targets/bandlimited-lower-tail/`). Constructor A DONE
        08:48 PT (md5 ca16b0ca…, 988 lines), PROVED — Theorem 3(a), (a′) (every (M, g, V), bands α ∈ [0, 1) and windows η → ∞,
        η = o(T); NS09 lower-deviation route; kernel input only Hörmander's zeroth-order pointwise Weyl law), (b) optimal at α = 0
        (Royen), (c) levels, Proposition I (mean; SW (1.4) constant = ν_α Vol), Corollary 12.2 (BMW Definition 1.7 holds, hence
        BMW Theorem 1.8), Corollary 12.3 (N092(i) window reading with exponential lower tail). Not obtained: bounded windows,
        optimality for α > 0. Hostile audit A bc-a90cb948 and blind A (level 1, claims W1–W8, brief `blind_statements_A.md`)
        bc-56dfc015 launched 08:53 PT. Blind A DONE 09:31 PT (md5 7d388e6f…, 637 lines): W1–W7 VALID (own proofs), W8 VALID as far
        as a search can tell; caveat: Hörmander's local Weyl law for V ≠ 0 quoted from memory (passed to the auditor 09:35 PT as a
        citation point; BMW Def. 1.7 misprint N(F;R) → N(Φ_L)). Hostile audit A DONE 09:38 PT (md5 4777d5c9…, 693 lines): VALID
        WITH FIXES (F1 BMW scope: (1.11) not known for the limit field, belief for both; F2 LLN for V = 0 in print [SW (1.4), BW18
        (1.6)], a = 4πν_1 [BW18 (1.2)]; F3 N092 sentence; F4 cite sign-balance MW (Gaussian isoperimetry, volume bias) and EGK26);
        Hörmander Thm 5.1 read on the journal pages. VERIFIED 09:50 PT → N095 item (19) (renumbered; credit: (16) is the limit-field
        half of BMW's belief; (13) credit reworded) and N092 red → half (growing windows) (commit 57695e1f). TARGET CLOSED.
      - rank 4 (deferred, launched 08:15 PT after the credit check reported), N095: lower-tail speed R^{2β−m} for long-range
        q*W, m/2 < β ≤ m, matching Proposition D up to a logarithm (bc-7fb583b9, `targets/longrange-lower-tail/`, due 10:45 PT).
        Constructor A DONE 08:52 PT (md5 2069a995…, 843 lines), PROVED: speed exactly R^{2β−m} (β < m) and R^m/log²R (β = m) at
        every level, upper bound for the whole class, converse with no logarithm when q ≥ a(1 + |x|)^{−β}; spectral densities; the
        event {N = 0} open within one log. Hostile audit A bc-05f985ee and blind A (level 1, claims Q1–Q8) bc-42464854 launched
        08:59 PT. Audit DONE 09:39 PT (md5 bd96b5ee…): VALID WITH FIXES F1–F5 (novelty only for a spectral singularity at 0: Pri26,
        BDFZ20 cover oscillating non-integrable covariances). Blind DONE 09:44 PT (md5 f1390481…): Q1–Q7 VALID (upper bound by the
        rm-lower-tail block scheme), Q8 INVALID as stated (BMM25 Cor. 2(1) + Chebyshev gives polynomial lower tails). VERIFIED 09:57 PT
        → N095 item (20) (credit: no bound faster than polynomial was known) (commit 2bfe4313). TARGET CLOSED.
    N092 literature second check (bc-090bf2ba, writes `catalog/recheck/second_check_N092.md`, due 09:45 PT): the planner's note that
    Sarnak–Wigman (1.4) already gives the in-probability law for long windows on (S², g); the sheet changes only after this check.
    DONE 08:45 PT (md5 5c11a484…, 299 lines): CONFIRMED, keep UNCLEAR (long windows known in probability and in mean; unit windows
    for generic metrics said in words only; clusters, potentials and exponential concentration not found). Applied 08:54 PT (commit
    8c1cbd14): sheet, `C2_nodal.md`, status_refs, recheck LOG.
  - Ninth pass: planner (bc-81fbcffc) DONE 06:24 PT (`targets/NINTH_PASS_CANDIDATES.md`, md5 6c000c31…, 295 lines), five candidates.
    Four constructors launched by 06:30 PT (same VM):
    - rank 1, N225 long-range white-noise positivity (d/2 < β ≤ d; derivative bumps) (bc-2cdbde13, `targets/whitenoise-longrange/`,
      due 10:00 PT); rank 5 (the ball version) is folded into it. Constructor A DONE 07:36 PT (md5 8a5aef2d…, 954 lines, no code),
      PROVED — Theorem LR ((H′) β > d/2 + (D) on q̃ = (ω·∇)^{2k}q ⇒ Var N_⋆ ≥ cR^d, every ℓ, LS and ES), Corollary LR, Examples 1–3
      (Cauchy: cR^d ≤ Var ≤ CR^{2d−a}), Theorem Ball (open ball B(R), both classes), Theorem LR_P and Example 4; Example 5 conditional.
      d ≥ 3 NEW; d = 2 partly covered by BMM22 Thm 2.7 where its level condition is verified (none found for this class). Would be N225
      item (8). Hostile audit A bc-c93f023c and blind A (level 1, claims W1–W6) bc-1f34826a launched 07:40 PT. Hostile audit A
      DONE 08:30 PT (md5 b0126d4a…, 506 lines): VALID WITH FIXES (mathematics valid; F1 the d = 2 novelty is partly known via BMM18
      Cor. 1.19 + BMM22 Thm 2.7(2) at |ℓ| > √2/χ; F2 d ≥ 3 wording and McA26 §1.1; F3–F5 citations and sheet mechanics). Blind A DONE 08:51 PT (md5 43e4e1a9…,
      853 lines): W1–W5 VALID (own proofs, small differentiated bump, (D) weakened to (D₀)); W6 first bullet VALID; second bullet
      INVALID as worded (Bargmann–Fock is in the class), VALID for non-integrable covariance. VERIFIED 09:02 PT → N225 item (8);
    - rank 2, N196 lemma O2: hexacosm (w,2) with w ∉ (I+ρ)Z², then the tricosm set {(e₁t³)^{±1}, (t⁴)^{±1}} (bc-1b38f570,
      `targets/fiid-o2/`, due 10:30 PT): constructor A DONE 08:23 PT (md5 32648750…, 1048 lines, 9 scripts), PROVED — (a) Theorem H,
      Corollaries H1–H3 (hexacosm (w,±2), w ∉ (I+ρ)Z²; with Corollary F every S with t-exponent ±2, both groups); (b) Corollary Z:
      in both groups EVERY generating set is Borel-matchable ((5)(d) empty), via Theorem K (h(c) = ±2m, 3 ∤ m, ac ≠ ca), K4
      (t-exponent ±4), B‴/B5 (tricosm; Gallai's lemma), Lemma O.2 + Theorem O + O1 (hexacosm), and Lemma G of blind D (not
      separately audited before). With (4)(a): every Cayley graph of all ten closed flat 3-manifold groups. Hostile audit A
      bc-7020f510 and blind A (level 1, claims Q0–Q8, brief `blind_statements_A.md`) bc-31736bd0 launched 08:26 PT. Blind A DONE
      09:29 PT (md5 fd4eb612…, 509 lines): Q0–Q4 VALID (part (a), both examples, t-exponent ±4); Q5–Q7 NOT RECONSTRUCTED (no
      counterexample; missing SL, BAL, P; names hexacosm {t^{±5}, (e₁t⁶)^{±1}} as uncovered by its tools; Lemma O obstructs
      two-phase switching for bipartite S). Hostile audit A DONE 09:30 PT (md5 2c0cbffc…, 867 lines): VALID WITH FIXES — every proof
      checks; F1 Corollaries B4, B5, Z overclaim: Borel only when ⟨S_odd⟩ has infinite index (FIID for every S; the whole class of
      (5)(d) is Borel; residue e.g. {t^{±1}, (e₁t)^{±1}}); F2 credit of the O2 sets; F3 Gallai = LP Theorem 3.1.13; F4 sheet text
      §9 as item (8)(a)–(c). Blind B (level 2, brief `blind_statements_B.md`, claims P0–P7: Theorems B‴, O, the case splits)
      bc-51e45295 launched 09:33 PT; constructor version 2 (F1–F4) requested 09:34 PT, DONE 09:38 PT (md5 c43bfcaa…, 1045
      lines; Remark R1 added); CONFIRMED WITH REMARKS by the auditor 09:56 PT (§10; wording only, §9 unchanged). Blind B DONE
      10:23 PT (md5 ad8f35b3…, 624 lines): P0–P6 VALID (own proofs; K, B, B″ as verified inputs); P7 (the coordinator's scope
      wording) INVALID as worded (e.g. {t^{±1}, (e₁t)^{±1}, (e₁t⁶)^{±1}} is Borel by Theorem O / B‴(i)), VALID corrected (no Borel
      route when every element is odd); no sheet change. VERIFIED 10:27 PT → N196 item (8) (commit 90897b68). TARGET CLOSED;
    - rank 3, N095(b) lower tail at speed d^{m/2} for real algebraic (Kodaira) ensembles (bc-fed0662f, `targets/kodaira-lower-tail/`,
      due 10:30 PT): constructor A DONE 07:32 PT (md5 c51623ec…, 1032 lines), PROVED — Theorem A′ (speed d^{m/2}, every (X, L, h),
      m ≥ 1, volumes in 𝐠 = πg_ω), Corollary A″ (E N_d ~ ν_BF vol d^{m/2}; the requested form), Proposition B (optimal along every
      sequence of degrees: Cameron–Martin + Royen), m = 1, Lemma 14.2 (Pitt fails near Fubini–Study). Would be N095 item (15). Credit
      question: NS09 lower deviation (see the ns09-lower-tail check). Hostile audit A bc-520cc4d7 and blind A (level 1, claims L0–L6,
      brief `blind_statements_A.md`) bc-7d4879ad launched 07:37 PT. Blind A DONE 08:26 PT (md5 f06190fb…, 567 lines): L0–L5 VALID
      (own proofs; L1 by the NS09 route directly), L6 VALID as far as a search can tell. Hostile audit A DONE 08:27 PT (md5
      74211962…, 588 lines): VALID WITH FIXES (F1 a false variance constant, F2 a strict inequality in a cited hypothesis, F3 double-cover
      form in the item, F4 the mean is NS16 Thm 3, F5 NS09 credit, F6 numerics record). VERIFIED 08:31 PT → N095 sheet item (15) (commit
      f53436eb). Constructor version 2 DONE 08:53 PT (md5 2b7b111c…, 1218 lines; statements unchanged except Corollaries 7.1′(b), 7.3;
      new §12.5′ with the NS09 proof); CONFIRMED WITH REMARKS 09:05 PT (R1–R3, numerics wording); version 2.1 (09:12 PT,
      md5 0c10262f…) checked against the diff. O1 closed 09:41 PT (the credit of (8) now names the NS09 route; (15) unchanged).
      TARGET CLOSED;
    - rank 4, N196 flat mapping tori Z^n ⋊_ρ Z with ρ of finite order and det(I−ρ) odd (bc-4fcf4f7a, `targets/fiid-mapping-tori/`,
      due 10:30 PT): constructor A DONE 07:25 PT (md5 75265e9d…, 768 lines), COMPLETE — Theorem 1 (a with h(a) = ±1 and an even
      b ∉ ⟨a⟩ ⇒ Borel-matchable, via groups of four columns and Lemma TQ), Theorem 2 (odd element + translation), Corollary 3
      (⟨S_odd⟩ not cyclic ⇒ FIID, BKS), Proposition P (pairs fail for comp(Φ₁₂)), Lemma 4 and examples (uncovered class).
      Hostile audit A bc-7903e2a2 and blind A (level 1, claims M0–M6, brief `blind_statements_A.md`) bc-ab13ee08 launched 07:27 PT.
      Blind A DONE 08:06 PT (md5 5437c4f5…, 729 lines): M0–M5 VALID (own proofs; CJMST asymptotic separation index the only black box),
      M6 VALID as far as a search can tell. Hostile audit A DONE 08:43 PT (md5 c4600e90…, 656 lines): VALID WITH FIXES (mathematics
      holds; F1 the 7.3(c) set is covered by (4)(b) through a subset, replacement uncovered example for Φ₃ ⊕ Φ₆; F2 "Still open" must
      include subsets; F3 Corollary 3 is (4)(b) with T = S_odd; F4 a parity sentence). VERIFIED 08:47 PT → N196 sheet item (7).
  - N095(b), odd-n optimality (claim K5): VERIFIED 2026-12-21 03:08 PT (hostile A2 bc-009f636f + blind B bc-7a5e5959) →
    recorded above.
  - Paper revision 2 of `paper/nonsmooth-decay/` (bc-807e24b9): DONE 2026-12-21 02:57 PT (25 pp.; main.tex md5 2b1badbd…, main.pdf
    md5 69004c04…; commit adc1efd3): Section 12 (N180 (vii)), fix H1, corrected remark after Theorem 7, answered open problem,
    acknowledgments exactly the disclosure sentence (ROLES.md lines 7–9). Paper audits 3 (bc-fa278117) and 4 (bc-35341f02)
    launched 2026-12-21 02:57 PT; the sheet keeps "paper final (revision 1)" until both pass. Both PASS WITH FIXES (03:2x PT; three
    one-line required fixes). Revision 2.1 (bc-807e24b9) DONE 03:29 PT, committed 22ebdbca (main.tex md5 605a47b3…, main.pdf md5
    1164abab…, 25 pp.): all three required fixes and the optional wording/citation items; audit 4's O1, O2 (new claims) not
    adopted. Confirmation of revision 2.1 requested from paper audits 3 and 4 (about 03:36 PT). Paper audit 4 CONFIRMED revision 2.1
    (03:41 PT; ten changed lines, nothing else; fresh build identical text, 25 pp.); paper audit 3 CONFIRMED (03:45 PT). FINAL:
    revision 2.1, 25 pp.; paper STATUS.md updated; N180 sheet updated (25 pp., revision 2.1, four paper audits, covers (i)–(vii); the
    "superseded remark" clause removed, since revision 2 corrected that remark); sheet PDF and README index rebuilt (03:46 PT).
  - Leja paper revision 3.4 DONE 2026-12-21 02:58 PT (bc-4e2592b0; commit cad35b78): acknowledgments only, per ROLES.md lines 7–9; no
    mathematical change; 20 pp.; main.pdf md5 86b530b1…; FINAL.
  - Seventh-pass planning (bc-fe9b5e00, launched 2026-12-21 02:00 PT): writes `targets/SEVENTH_PASS_CANDIDATES.md` (transplants of
    this run's verified proofs, next steps on half sheets, red entries with a new angle; also ranks the N095(b) upper tail).
  - N116 constructor G (bc-6be64b4e, `targets/barker-larman-planar/constructor_G.md`), launched 2026-12-21 00:55 PT, on the hypothesis
    (H_F) of constructor F: a right inverse near the certified body, which would give an exact counterexample.
  - N162 paper FINAL (2026-12-21 01:42 PT): revision 3.3, 20 pp. Both paper audits confirmed it; audit 3's scope fix N2
    limits the K-dependence claim to τ < 1. The N162 sheet now records Remark 8.9(4) (blind T1 VALID, audit 3 re-derived
    it): a Key Lemma restricted to τ-Leja configurations fails with K-independent constants for every τ < 1. N162 stays
    half (recorded_commit 74b249f2).
  - Late confirmations of the constructor v2 files for N162 and N095: both CONFIRMED (N095 credit sentence corrected on the sheet).
  - N196 constructor C VERIFIED (hostile audit C + blind C; fixes F1–F7, F4 = lamplighters need B ≠ 1): all 17 wallpaper
    groups, the (Z/2)²-quotient criterion, the nilpotent dichotomy and odd-coset contraction. Sheet item (4) recorded; stays half.
  - N094 constructor A VERIFIED (hostile audit A: VALID WITH FIXES, credit only; blind A: K1–K4 VALID) → recorded above.
  - N052 constructor A VERIFIED (hostile audit A: no error or gap, fixes F1–F7 editorial; blind A: all VALID) → recorded above.
  - N225 Q2 constructor A VERIFIED (hostile audit A: VALID WITH FIXES, M1 measurability wording; blind A: W1–W6 VALID)
    → recorded above.
  - Bang degree: N145, N143 and N144 VERIFIED → recorded above. For N144 the hostile auditor's adjudication (bc-c4c28f54)
    agreed with the blind: the floor-degree product rule is open, and the ceiling and Cauchy forms are recorded.
  - N116 constructor F (bc-ced3458f) was stopped at 00:46 PT by an automated content filter (a false positive). Its partial
    report is committed (72887334): F1 (Newton's method in analytic scales with multiplicative width loss) and F2 are proved,
    F3 (an exact counterexample) is conditional on (H_F), and F4 (ellipse rigidity) is elementary. There is no sheet change;
    constructor G continues on (H_F).
  - Finished without a sheet change: N138 constructor D (route obstruction recorded in its AUDIT.md).
  - See PROGRESS.md for each worker.

## Previous run (Dec 5-11, 2026; final state below, unchanged)

Last updated: 2026-12-11 09:58 PT (= 17:58 UTC). **FINAL ASSEMBLY DONE (re-assembled at 09:58 PT after paper v17)** (deadline 11:00 PT): REPORT.md (237 problems: 43 solved in the literature; 42 solved in this repository, 32 answered and 10 disproved; 65 partially solved here; 87 open with no verified result); 98 final papers, each passed two independent paper audits; combined paper.pdf (4-page cover + 98 papers, 2155 pp., 36.4 MiB); README index (public intro, compact table) and problem PDFs current; OPEN_STATUS.md (literature verdicts + our-progress column) and CATALOG.md current. Final day, N060 reflectionless measures (paper v17, 154 pp.): (NS) false even under (H1); every periodic reflectionless measure is its own energy minimizer with bounded density; no reflectionless measure has a singular continuous part; every reflectionless measure satisfies (H1); variational characterization of all reflectionless measures on the line and rigidity off compact sets; the half-line growth conjecture (growth o(R^{1+β/2}) forces a single atom; otherwise growth ≍ R^{1+β/2}); open: half-line measures of critical growth beyond the examples, an explicit full description. Also N178 answered for radial data (chemotaxis v8); N029 question (a) for balls and cross-polytopes at every λ (v5). No agent running.
**DEADLINE EXTENDED by the owner (2026-12-08 10:55 PT): new hard deadline Fri 2026-12-11 11:00 PT (PST) = 2026-12-11 19:00 UTC.** The old
deadline (Tue 2026-12-08 20:00 PT) no longer applies; do not finalize on Dec 8. Continue from the current state (no restart).
Pacific time in December is PST = UTC−8 (see the erratum at the top of PROGRESS.md: stamps before 04:00 PT on Dec 6 ran up to ~1 h fast).
(This file was reconstructed at 15:52 PT: an automated edit at 14:55 PT had cut its later sections; content restored from commit b14f10d and updated.)

## Owner directives (2026-12-08 10:55 PT, with the extension)
- Continue from the current state and the pending audits, blind reconstructions and revisions; do not restart.
- Attack only problems verified STILL OPEN (literature_status STILL OPEN after the openness check).
- Green (or half) disks only after a hostile audit AND a blind reconstruction.
- Author line exactly 'Curated by Paata Ivanisvili'. Commits by Paata Ivanishvili, no Co-authored-by. Never
  include any company or work e-mail address in any file, commit message or PR (nzsanitize.py redacts such addresses).
- The repository is being made PUBLIC. Another agent changes the README intro to 'A public collection of open problems found in Fedor
  Nazarov's papers, assembled by Grok Bot' with smaller status disks so rows fit. DONE in commit 2121ef03 (11:11 PT), which changed README.md AND
  scripts/build_index.py, so README rebuilds keep the public intro and the new table format (checked: a rebuild changes only data rows).
  nzsanitize.py allows the line 'assembled by Grok Bot'. Pull/rebase before push.
- Commit and push at least every 2 hours.

## Owner directive (2026-12-10 04:40 PT): no constant chasing
- Do not chase explicit constants and do not spend compute on them: no new runs to improve, re-derive or interval-certify constants unless a constant is essential
  to the truth of a main result. Stop or skip any such pending side work; compute goes to main open problems, required audits/blinds for main results, and the
  scheduled finalization by Fri Dec 11 11:00 AM PT. All other rules unchanged. (Recorded in targets/ROLES.md for all agents.)
- Applied: no follow-ups on improving p₀ (N205), the C³ radius (N123) or the radial constants (N178); N029 constructor C's part (c) (better low-dimensional
  covering bounds) is side work — not followed up unless it settles the qualitative question; paper writers quote verified constants and only rerun existing scripts.

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`).
- Problem collection: `problems.yaml` (237 entries N001–N237), 195 problem PDFs, README index (`scripts/build.sh [ids]` rebuilds PDFs + index).
  Every problem with verified results has a filled header + "Our progress" section (paper final / in preparation). Cleanup pass from
  `problems/REVIEW_NOTES.md` DONE (2026-12-07). Problem sheets synced at 16:00 PT for N005, N061, N087, N096, N129, N171, N230; N141/N142 synced at 16:15 PT
  (N141 restated for Banach spaces). Sheets of N055, N060, N123, N186, N210 synced at 10:22 PT (Dec 8); N060, N186, N210 marked paper final at 10:26 PT.
- Attack: target folders in `targets/` (NOTE.md ledger + AUDIT.md each). Protocol `targets/ROLES.md`; launch template `targets/LAUNCH_TEMPLATE.md`.

## Final papers (passed two independent paper audits; `paper/<slug>/STATUS.md`) — 98
abn-constant (7), ad-regular-zbar-kernel (33, version 2), almost-periodic-centre (16), backward-uniqueness (21, version 2),
barker-larman-planar (14), basin-tails (13), beckner-cube (13), bellman-bump (13), bergman-angular-mass (11), bernoulli-factory (14),
bilipschitz-factorization (14), bm-energy-real-variable (14), bonnesen-klee-uniqueness (15), bonnesen-sections (16), boundary-doubling-cones (36, version 3),
bounded-onb-exponentials (29, version 3), burgers-continuity (14), busemann-petty-5 (33, version 3), centers-mean-width (18), central-section-perimeters (18),
chemotaxis-bound (72, version 8), continuous-factorization (12), convex-body-domination (17), cww-constant (17),
density-zero-spectrum (22, version 2), dilation-lifting (21), dilation-transport (24, version 2), dirichlet-convex (19), disc-capacity (11),
energy-chain (23), exp-sum-zeros (15), factory-moments (18), five-conditions (15), flotation-continuum (12), flotation-homothety (37, version 4),
gef-basins (23), gef-deviations (25, version 2), gef-normality (18), gradient-curve-tail (23, version 2), green-potential (27, version 2),
haar-lp-two-weight (16), heat-smoothing-real (12), hinf-large (22, version 2), intersection-twisted (17), jlm-constants (16), large-spaces (13),
lattice-lebesgue (39, version 3), leja-complex (15), lp-boundary (21), lp-consensus (14), lpp-weights (29, version 2), maximal-lower-bound (12),
mini-observations (9, version 2), mps-inequality (25, version 3), nazarov-q11 (14), nazarov-q9 (19), nodal-concentration (19),
nodal-concentration-bf (15), nodal-variance (12), nonsmooth-decay (19), nry-constant (14), one-sided-morgan-distribution (20),
packing-cantor-sums (15), phi-symmetric-measures (19), poincare-cube-lp (14), polygon-lebesgue (20), polymer-tails (16),
projection-body-fixed-points (41, version 4), quasisymmetry-scale (28, version 2), rademacher-exponent (48, version 4),
random-sparse-zygmund (26, version 2), reflectionless-growth (25, version 2), reflectionless-products (154, version 17), respectable-interior (16),
riesz-max-principle (16), rough-burgers (18), sat-composition (13), saw-maximal-paths (19), schwartz-interpolation (20),
semi-one-sided (21, version 2), skeleton-topology (33, version 2), small-order-argument (13), smooth-backward-uniqueness (26, version 2),
sparse-matrix-weights (23), sphere-skeletons (34, version 2), spherical-harmonic-components (22), sqg-gradient-growth (15),
sublevel-logarithmic-potentials (12), triangle-dissection (10), tsirelson-moderate (15), turan-constant (16), turan-small-sets (30, version 2), two-point-bellman (12),
uncentered-maximal-dimension (42, version 5), wat-conjecture (12), weak-boundedness (21), zygmund-exponent (18), zygmund-union (22, version 2).
(page counts of the final main.pdf; "version k": the final version is a later version)

## Papers in progress
- hinf-large version 2 (N140 second pass): v2 drafted (03:31 PT; 22 pp.; v1 = commit 87ee307); v2 audit 1 (03:52 PT): PASS WITH FIXES (no
  mathematical error; Theorem 1.9 checks out; three presentation fixes: truncated decimals, φ_{α,s}, Remark 10.2 wording); v2 audit 2 (03:54 PT):
  PASS WITH FIXES (presentation only: Ψ_α → Υ_α; plain norming function in §1.5; the numerical bound behind 27.09). v2 revision 1 done (03:59 PT;
  22 pp.); both confirmations PASS → **version 2 FINAL** (04:13 PT; 22 pp.).
- Problem-sheet sync: DONE (01:26 PT) for N047, N077, N083, N133, N134, N140, N161, N166, N167, N228; all 80 verified problems' sheets current.
- small-order-argument (N061): SOLVED; paper FINAL.
- burgers-continuity (N171): SOLVED; paper FINAL.
- triangle-dissection (W001-Q2 / N230): no new admissible n; certified finite impossibility results (side 7, 11; heptiamonds); PAUSED.
- large-spaces (P014-Q3, P014-Q4 / N141, N142): VERIFIED partial (16:04 PT): reduction Q3 ⟺ FD-Q3 + Q4, positive cases, sections principle
  (all interval sections). Paper FINAL (17:18 PT; 13 pp.; both re-reviews PASS).

## Sixth wave (launched 15:47 PT; constructors time-boxed ~3 h, incremental saving)
- exp-sum-zeros (P004-Q1 / N125): VERIFIED partial (18:53 PT; hostile + blind B): every disc of radius 0.26 has ≤ n−1 zeros (Hayman: 0.025);
  an (n−1)-fold zero repels other zeros to distance n/40 (n ≥ 120); cluster repulsion (δ ≈ 0.15); and (19:05 PT, blind A) n = 2 sharp, (1+ε)(n−1) + C(ε)r,
  HCIZ criterion, (n−1)-fold-zero bounds. Problem 1 open. Paper FINAL (21:54 PT; 15 pp.).
- turan-small-sets (W001-Q6 / N234): VERIFIED partial (18:33 PT; hostile + blind A): window bound C1 (Q6 when spread·|E| = o(n)), sharp rate T2,
  sup ⇔ L² (E). Hostile also VALID (with fixes) for Theorem M, P8–P10 and the cluster tools; blind B timed out (no file); relaunched at level 2: B2 VALID ⇒ P9 VERIFIED (21:11 PT); B1 VALID ⇒ Theorem M VERIFIED (21:17 PT). Paper written (22 pp.); paper audits running.
- skeleton-topology (P037-Q6 / N068): VERIFIED partial (20:09 PT; hostile + blind): K connected, locally finite, faces = basins; isthmus = loop saddle;
  degree-1 vertex ⇒ loop saddle with zero-free bulb; bridge vertices of degree ≥ 4 unless an isthmus; soft realisation; any degree, monogons, all finite
  patches of the three regular tilings occur. Question open. Paper (25 pp.): both audits PASS WITH MINOR REVISIONS; revised; re-reviews PASS → FINAL.
- bernoulli-factory (P047-Q1 / N185): SOLVED (16:49 PT): HNP Conjecture 34 VERIFIED (all r ≥ 0; fair-coin reading). Paper FINAL (18:59 PT; 14 pp.).
- zygmund-union (P005-Q3 / N132): VERIFIED partial (17:45 PT; hostile + blind): weak ⇔ strong; shifted case uniform in r and J translates;
  anchored unions incl. two lacunary sequences; k-arc sets uniformly in the spectra; essential spectrum; (S) ⇔ Lemma S ⇔ k-uniformity. Question open.
  Paper FINAL (20:30 PT; 16 pp.).
For each completed constructor: hostile audit (+ literature) and blind reconstruction in parallel; then paper writer; then two paper audits;
any statement a writer adds beyond the verified list gets its own blind check before the paper can be final.

## Seventh wave (launched 18:47 PT; note-writer + constructor A each, time-boxed ~3 h, incremental saving, ≤ 2 cores)
- bellman-bump (P087-Q3 / N022, existence of the Bellman function (27) of Nazarov–Reznikov–Volberg): constructor A claims a FULL answer NO (19:26 PT):
  no B satisfies (27) (weak form) for any δ, P, c > 0 and δ₁ < 2c (the application needs δ₁ < c); also thresholds K·uv with δ₁ < 3Kc/(K+½)².
  Hostile: no fatal error, answers P087-Q3 as posed, new AFAWCT (20:01 PT); blind VALID ⇒ **N022 SOLVED (answer no)** (21:15 PT). Paper FINAL (23:06 PT; 13 pp.; Theorem 1.2, δ₁ < 4c/K, also verified by the paper audits).
- respectable-interior (P045-Q1 / N152, interior of the respectable matrix functions in L^p; is diag(z̄, 0) interior?): constructor A claims a FULL
  answer NO (19:19 PT): weird functions are dense in L^p (Möbius concentration V_r of a weird W decouples from any fixed Φ), so the respectable set has
  empty interior and diag(z̄, 0) is not interior; BNP's relative claim holds with radius 1/2; L^∞-topology version open. Hostile: no fatal error,
  new AFAWCT (20:05 PT); blind VALID ⇒ **N152 SOLVED (answer no)** (21:41 PT). Paper (16 pp.): both audits PASS WITH MINOR REVISIONS; revised → FINAL (respectable-interior).
- green-potential (P011-Q3 / N006, necessity of the Green-potential conditions for the two-weight Hilbert transform): constructor A claims answer NO
  (20:22 PT): only (8.1) is necessary; (8.2), (8.3), M ≤ Cw, N ≤ Cv fail for smeared atoms (also with w, v > 0 a.e.); (8.4) fails for an a.c. version
  of the Lacey–Sawyer–Uriarte-Tuero Cantor pair (arc-supported weights; via the 2014 characterisation); open: (8.4) for a.e.-positive or doubling
  weights. Hostile: no fatal error (21:17 PT); blind VALID ⇒ **N006 SOLVED (answer no)** (22:36 PT); (8.4) alone for a.e.-positive weights open.
  Paper FINAL (19 pp.).
- polygon-lebesgue (P006-Q1 / N135, can L_λ/log²λ converge for a polygon with an irrational slope?): constructor A claims a FULL answer YES (19:59 PT):
  for μ(α) = 2 (golden ratio included) lim I_λ(α)/log²λ = 2/π³ and L_λ(W_α)/log²λ → 8/π³; the limit exists iff μ(α) = 2; hence ω = Ω = 2/π³ (N136);
  polygons with exponent-2 slopes. Hostile: no fatal error (20:44 PT); blind A VALID ⇒ VERIFIED (20:45 PT): triangle asymptotics, limit iff μ(α) = 2,
  **N136 SOLVED** (ω = Ω = 2/π³); blind B VALID ⇒ **N135 SOLVED** (20:53 PT): L_λ(W_α)/log²λ → 8/π³ for μ(α) = 2 (golden ratio). Corollary 5 (general
  polygons) conditional on Theorem 2′ — now blind-checked by paper audit 2 (§7). Paper (20 pp.): both audits PASS WITH MINOR REVISIONS; revised → FINAL (polygon-lebesgue).

## Ninth wave (launched 01:16 PT 2026-12-07; note-writer + constructor A each, ~3 h, incremental saving, ≤ 2 cores)
- sparse-matrix-weights (P114-Q2 / N031, matrix-weighted bounds for positive sparse operators: α < 3/2?): constructor A (02:15 PT;
  unaudited): open; ‖L_S‖² = ρ(G_W G_V); reduction (via Bickel–Culiuc–Treil–Wick) to one testing inequality with a single cross term (X);
  linear bound under a nested-averages condition covering commuting averages and the DPTV families; the positive operator R ≤ 2L_S has
  norm ≳ Q^{3/2} on the DPTV weight (pointwise domination does not transfer); numerics linear. Blind level 1: both claims VALID (linear
  bound ≤ 155√(1+C)Q; Claim 2 with R over the DPTV stopping family). Hostile: (1)–(3) VALID, Theorem C VALID WITH FIXES ⇒ **N031 VERIFIED
  partial** (03:05 PT; novelty: Theorems B, C new as far as we can tell). Literature: Domelevo–Petermichl arXiv:2611.29784 (Q√log Q for 2×2
  multipliers, Q^{3/2} for 3×3) — dimension may matter. Paper written (14 pp.), audits deferred. Constructor B (d = 3; finished
  03:48 PT, unaudited): for d ≥ 3 the exponent 3/2 is sharp in the dyadic formulation (DP26 3×3 weight + its active family; ‖L_𝓘⊗I₃‖ ≥
  N^{3/2}/6, [W]^{dy} ≲ N ⇒ N_d(Q) ≥ 0.0215 Q^{3/2}) — the source's §5 uses dyadic characteristics, so this answers the question negatively
  for d ≥ 3 if verified; d = 2: N₂(Q) ≥ cQ√log Q conditional on DP26 Lemma 10. Blind level 1 for d = 3: VALID; hostile B: VALID WITH
  FIXES (wording; novelty new as far as we can tell) ⇒ **N031 SOLVED: answer NO for d ≥ 3**; d = 2 open. Paper FINAL (23 pp.; constant 0.043).
- schwartz-interpolation (P138-Q1 / N163, Schwartz-convergent interpolation formula for supercritical pairs): constructor A claims YES (01:50 PT; unaudited,
  non-constructive): X = T(𝒮) complemented in E via Vogt–Wagner splitting ((Ω) for X, (DN) for E/X), (DN) from two-level K-closedness
  (Lemma A uniform frame bound over convex weights; Lemma B phase-space cutoff; Lemma 5.1) — would prove the Cassese–Ramos KNS-frame
  conjecture. Hostile 2 (Lemmas A, B, 5.1, Thm 5.2): all VALID; hostile 1 (architecture + literature): main theorem VALID WITH FIXES
  (five minor citation/wording fixes, applied as post-audit fixes), CR counterexample correctly avoided, novelty: new as far as we can tell.
  Blind level 1: INCONCLUSIVE; blind level 2: VALID (all statements reconstructed) ⇒ **N163 SOLVED (answer YES)** (03:10 PT; proves the
  Cassese–Ramos KNS-frame conjecture; non-constructive). Paper FINAL (20 pp.).
- haar-lp-two-weight (P011-Q1 / N004, two-weight L^p (p ≠ 2) bounds for the Haar multiplier family vs the copied list): constructor A (01:53 PT;
  unaudited): not settled; Theorem B (the two copied lists coincide, necessary), Theorem A (uniform norm ≈ square functions + T₀), Theorem C
  (p > 2: characterization with quadratic A_p and the Lai–Treil adjoint testing (LT_p)); reduction to missing lemmas M1 ((b_p) ⇒ quadratic A_p)
  and M2 ((b_p) ⇒ (LT_p)). Hostile: all VALID (C2, C7 with fixes); Theorems B, C, Cor. C.1 new as far as we can tell, Theorem A partly
  known; no counterexample to M1, M2. Blind level 1: Theorems B, C, Cor. C.1 VALID ⇒ **N004 VERIFIED partial** (03:07 PT). Constructor B
  (03:52 PT, unaudited): M1 proved (Theorems 1–3); M2 reduced to a packing condition (P_a), a < 2/(p−2) (holds at a = 2/(p−2)); partial M2
  (entropy-A∞ w; depth-n loss); penalized-corona route refuted. Blind M1 VALID + hostile B VALID ⇒ **M1 VERIFIED**. Constructor C
  (04:30 PT, unaudited): (P_a) on the window (1/(p−1), 2/(p−2)) ⇒ M2 ⇒ POSITIVE answer for all 1 < p < ∞ (contradicts NTV's unproved
  1999 sentence; must be checked against Nazarov's unpublished example (Vuorinen 2016 §4) and AST Remark 2). Hostile C (bc-3b108175…) and
  Hostile C: VALID; blind M2: VALID (independent route) ⇒ **N004 SOLVED: answer YES** (04:58 PT): the copied list characterizes the uniform L^p
  estimate for every 1 < p < ∞ (contradicts NTV's unproved 1999 remark; expert reading recommended). Paper FINAL (16 pp.).
- dilation-transport (P051-Q2 / N105, transport proof of the sharp dilation inequalities): constructor A (01:51 PT; unaudited): n = 1 sharp (1.5)
  by model transport (one monotone map ν_κ → μ per gap; transfer lemma L2; BN's reduction to single gaps); R^n via BN localization (not
  transport); cylindrical sets via Knothe; obstruction P7: the Bourgain–Bobkov information along the plan's own segments cannot give the sharp
  form (κ = 0; Knothe/product); open: a single global plan. Blind level 1: T1 VALID, P7 VALID; hostile: T1, P7, P8 VALID, P6 VALID WITH FIXES ⇒ **N105 VERIFIED partial** (02:33 PT;
  1D model-transport proof + obstruction; novelty: new as far as we can tell). Paper FINAL (15 pp.).

## Tenth wave (launched 05:36 PT 2026-12-07; note-writer + constructor A each, ~3 h, incremental saving, ≤ 2 cores)
- convex-body-domination (P114-Q3 / N032, scalar sparse domination ⇒ convex body domination; n-dependence): **N032 VERIFIED partial**
  (08:01 PT; hostile + blind A + blind B): γ^{1,1}_n ≥ cn and γ^{pw}_n ≥ c√n for the sibling Haar shift and the Hilbert transform (the factor
  n for forms is necessary); Dini CZOs: γ^{pw}_n ≲ n (was n²), γ^{1,1}_n ≲ n log n; R6 only conditional ((H6) false for H at n = 1 — hostile).
  Open: Q-pw for general T. New AFAWCT (R4 possibly folklore). Paper FINAL (09:51 PT; 17 pp.; both round-2 re-reviews PASS).
- dilation-lifting (P051-Q1 / N104, deriving the sharp dimensional dilation inequality from the dimension-free one): **N104 VERIFIED partial,
  modest** (08:16 PT; hostile + blind): lifting exactness (known: Bobkov–Melbourne 2016), reduction to 1/N-concave marginals, Jensen barrier
  for linear derivations (near-definitional; new AFAWCT), gamma mixture lossless at the model, naive mixture lemma false; Lemma M′ FALSE
  (hostile counterexample) ⇒ the κ < 0 derivation withdrawn. Constructor B (10:03 PT; unaudited): Thm 3.3 — for 0 < κ < 1 (incl. (1.3)) no (Mix⁺)
  gap-level certificate from (LC) reaches the target at the model; κ < 0: Lemma T, Combination Lemma, level splitting, two-piece V, half-lines
  suffice (settles both hostile counterexamples); open: Conjecture H. Blind B (10:29 PT): D1–D4 VALID, D5–D6 VALID WITH
  (wording) FIXES. Hostile B (10:52 PT): no fatal error, Thm 3.3 VALID; Remark 3.4(e) INVALID (withdrawn); Prop. 5.5 title fix ⇒ second
  pass VERIFIED; N104 still partial (open: Conjecture H). Paper FINAL (12:35 PT; 21 pp.).
- lattice-lebesgue (ATT / N223, Lebesgue constants ≳ lnⁿN for dilates of any bounded W containing a ball): **N223 VERIFIED partial**
  (06:53 PT; hostile + blind A + blind B; conjecture open): (C) ⟺ lattice statement (Q*_n) (counterexample cube ∪ countable rational set if
  it fails), descent n ⇒ n−1; n = 2 for a fat extreme (star-shaped w.r.t. a disc, Lipschitz domains, polynomial cusps; polygons known);
  n ≥ 2 locally convex extreme; protrusions on ≤ N^{1−ε} hyperplanes removable. Open: (Q*_2) (square + four exponentially thin cusps).
  Constructor B (08:36 PT) VERIFIED (09:18 PT; hostile B + blind C + blind D, with fixes): localization (clean corners, convex caps;
  Example O satisfies the conjecture — in substance Travaglini 1993; piecewise-C² sets — curved case known, LRZ 1996), multiscale perturbation
  theorem (sparse protrusions, lines, wedges), counterexample structure, quasi-periodic dithering (cubic α). N223 sheet/yaml corrected (Example O
  no longer called open). Paper FINAL (10:47 PT; version 2, 29 pp.; both version-2 re-reviews PASS).
- rough-burgers (P046-Q3 / N170, uniqueness of L^p-data solutions of the critical fractal Burgers equation): **N170 SOLVED** (06:49 PT;
  all claims VERIFIED by hostile A, B and blind A, B): answer NO — V(x) = (2/π) log cot(πx/2), ½V² + H̃V = ½, an unbounded stationary
  distributional solution in every L^p, versus S(·)V (bounded for t > 0): non-uniqueness in C([0,T]; L^p) for every p; also L² stationary
  solutions = inner functions through the parabola map (bounded ⇒ constant), uniqueness for small oscillation and in the Oleinik class (every
  L^p datum), reduction of the class bounded for t > 0 to Lemma M (open). Literature: V known formally as the steady inviscid
  Michelson–Sivashinsky flame slope (Thual–Frisch–Hénon 1985; Joulin–Denet 2008); non-uniqueness and the classification new AFAWCT.
  Paper FINAL (18 pp.).

## Eleventh wave (launched 08:16 PT 2026-12-07; note-writer + constructor A each, ~3 h, incremental saving, ≤ 2 cores)
- sphere-skeletons (P037-Q7 / N069, skeletons for N uniform points on the sphere): **N069 PARTIAL** (hostile + blind; 11:08 PT):
  structure theorem (connected, N disc faces of area 4π/N, S = N + M − 2, isthmus ⇔ loop saddle); critical points = fixed points of
  conj∘R, M ≤ 2N − 4, #crit ≤ 5N − 10 (partly known for N = 3, 4: Kidambi–Newton; new AFAWCT for N ≥ 5), sharp for N = 3,4,6,12; 𝒯₁, 𝒯₂
  exact; figure-eight and theta in 𝒯₃ (within six maps). Fixes F1–F6 + blind's nondegeneracy correction. Open: Conjecture C, N ≥ 4, Lemma P.
  Paper FINAL (13:08 PT; 21 pp.).
- gef-deviations (P067-Q8 / N078, large/huge deviations of smooth linear statistics of GEF zeros): **N078 PARTIAL** (hostile + blind;
  09:55 PT): t ≍ r: −log P ≍ r² (bounds on the rate function, sharp as κ → ∞); r ≪ t ≪ r³: −log P ~ 4rt/A_± (Seip–Wallstén: cited theorem,
  hypotheses verified ⇒ unconditional); order r⁴ at t = cr³ (c small); exponential-moment threshold 4/A₊; Tsirelson's asymptotics fail at
  t = Kr. Open: rate function at t ≍ r; t ≫ r³. New AFAWCT. Paper FINAL (11:13 PT; 17 pp.; GN19 §8.5 now cited).
- centers-mean-width (P139-Q3 / N121, sharp center constants): **N121 PARTIAL** (hostile + blind A + blind B; 09:50 PT):
  Steiner point vs centroid S_d = (d−1)/d for all d (new AFAWCT; wedges; not attained); Steiner vs boundary centroid B_2 = 1/2,
  (2d−3)/(2d−2) ≤ B_d ≤ 1 (B_3 ≤ 0.8501701 conditional on MRTY); revolution bodies 1/2; mean width M_d = D_d/γ_d (upper bound conditional on
  the unrefereed MRTY preprint for d ≥ 3), M_d ≍ √d. Fixes F1 (A4(c) only d ≥ 3), F2 (B7 ≤). Paper FINAL (11:14 PT; 18 pp.).
- polymer-tails (P131-Q3 / N216, tails of Φ = −ln Z^∞ in weak disorder): **N216 SOLVED** (tail probabilities on the log scale; 09:37 PT;
  hostile + blind A + blind B): (R) −ln Q(Φ > u) ≍ u^{1+d} for bounded ξ, α_dλ < 1 (lower bound any β); (L), (M) false (known sharper,
  Junk–Lacoin 2025). New AFAWCT: Theorem D (upper bound), infinite-horizon Theorem A. Open: densities, rest of weak disorder. Paper FINAL
  (10:59 PT; 16 pp.; both re-reviews PASS).

## Follow-up constructors B (launched 01:28 PT 2026-12-08)
- semi-one-sided (N134): constructor B done (01:52 PT; unaudited): (L*) for every head when F contains an arc of length ½ or a comb; Q5 log-free
  for interval concentration sets / radially decreasing majorants of |f|; general F open. Blind B (02:25 PT): S1–S5 VALID with much better
  constants (S4 also classical: Paley–Wiener + two-constants). Hostile B (02:27 PT): no fatal error; Thm 1, Cor 4.3, Thm 2 valid; q = 1 and
  Cor 5.2 partly known (Kovrijkine). **VERIFIED (second pass).** Paper version 2 FINAL (03:32 PT; 21 pp.; both v2 paper audits pass).
- quasisymmetry-scale (N083): constructor B done (03:26 PT; unaudited): (b_c) for EVERY c > 0 (c < j_{1,1} with C = 8.1; k(c) diameters with C = 8.1k(c));
  ratio → 0 at radii c_n/n → ∞ (not fixed C); star obstructions sharp. Blind B (04:01 PT): W1–W5 all VALID. Hostile B (04:13 PT): no fatal
  error, VALID WITH FIXES (F1: n > c/√6 in Lemma 5.2 / Prop. 5.3; F2: one step of Cor. D; F3: S odd; F4: Cor. 5.4(ii) gaps > π; F5–F8 wording,
  code comment); main results new AFAWCT, Lemma 5.1 = Barta (known). **VERIFIED (second pass).** Paper version 2 drafted (05:37 PT;
  28 pp.; md5 8980155f… / 62a90388…; v1 = commit 44ccab1); v2 paper audit 2 (05:59 PT): PASS WITH FIXES (appendix A(h) wording about j_{1,1}; Remark 10.10 wording); audit 1 (06:03 PT): PASS
  (two optional notes). Revision 1 done (06:11 PT; md5 ba78288b… / 8592ac02…; audited draft = commit d746bf2); both confirmations PASS →
  **paper version 2 FINAL** (06:16 PT; 28 pp.). Sheet sync for the second passes of N069, N083, N134, N140: DONE (04:33 PT; PDFs rebuilt).
- hinf-large (N140): constructor B done (02:10 PT; unaudited): exponent 2, C_*(β) ≤ 27.1β^{−2}; real-part form exactly of order β^{−2}
  (lower bound 0.675β^{−2} − 0.451). Blind B (02:38 PT): E1–E4 VALID, even K = π√6 ≈ 7.7 (Euler–Lagrange L² identity; constructor's
  27.09 not reproduced). Hostile B (02:45 PT): Thm B.3 VALID (27.0848 recomputed; credits to Nazarov's L^p functional); exponent 2 new
  AFAWCT. **VERIFIED (second pass).** Paper version 2 FINAL (04:13 PT; 22 pp.; both v2 paper audits pass revision 1).

## Sixteenth wave (launched 20:36 PT 2026-12-07; note-writer + constructor A in one agent each, ~3 h, incremental saving, ≤ 2 cores)
- semi-one-sided (P005-Q5 / N134, semi-one-sided uniqueness without the logarithmic factor): constructor A (22:07 PT; unaudited): Q5 open;
  C > π necessary; log-free for actual tails / monotone pointwise majorants; 64 + ε; log log for polynomially close spectra; missing lemma (L*).
  Hostile (22:52 PT): no fatal error; all VALID (9 minor fixes; (L*) for n ≥ 1); Theorem A new as stated but low novelty; Lemma 5.1 onward
  genuinely new. Blind (22:55 PT): P1–P5 all VALID (better constants via an unaudited Lemma M). **VERIFIED → N134 PARTIAL in repo.**
  Paper FINAL (00:28 PT; 16 pp.; both paper audits pass revision 1).
  Constructor B (bc-b8d0c192…): attacking the missing lemma (L*) (lacunary heads first).
- density-zero-spectrum (P113-Q1 / N161, Nazarov–Olevskii: spectrum of uniform density zero for a function supported on a set of finite
  measure): constructor A (21:59 PT; unaudited): open; negative partial results (Theorem B: no indicator on separated skeletons; Theorem L: no
  function on fast lacunary spectra; Theorem H: no zero divisors). Blind (22:41 PT): D1–D4 all VALID, D2–D4 even without the growth /
  independence hypotheses (Benedicks periodization). Hostile (22:57 PT): no fatal error; Theorems B, H new AFAWCT; Theorem L / L_d known
  (Nazarov 1993 §3.5). **VERIFIED → N161 PARTIAL in repo.** Paper FINAL (00:58 PT; 15 pp.; both paper audits pass revision 1).

## Fifteenth wave (launched 18:45 PT 2026-12-07; note-writer + constructor A in one agent each, ~3 h, incremental saving, ≤ 2 cores)
- sat-composition (P044-Q2 / N167, SAT composition operators when φ(0) ≠ 0): constructor A (19:21 PT; unaudited) claims the
  characterization SAT ⟺ β < 1 a.e. on E, with the limit formula lim‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>}|f∘φ|². Blind (19:54 PT): S1–S3 VALID,
  S4 VALID WITH FIXES (exclude rotations). Hostile (19:55 PT): no fatal error, Theorems A, B VALID (4 wording fixes); new AFAWCT.
  **VERIFIED → N167 SOLVED in repo.** Paper FINAL (21:19 PT; 13 pp.; both paper audits pass revision 1).
- zygmund-exponent (P005-Q4 / N133, optimal exponent β* in the quantitative Zygmund theorem, 1 ≤ β* ≤ 2): constructor A (19:26 PT;
  unaudited): no β* < 2 in general; exponent 2 = 1 + 1 explained; the dimension route fails; exponent 1 (up to logs) for unions of K arcs and
  bounded-span spectra, conditional on (N93-P) inside Nazarov's proof. Constructor B (20:53 PT; unaudited): (N93-P) proved ⇒ Theorem A and
  Corollaries A1–A5 unconditional; Theorem B9: exponent 1 on periodic Swiss cheese. Hostile (21:32 PT): no fatal error, all main claims
  VALID (14 wording fixes; "Sidon" = B₂); new AFAWCT: K-arc and span-N bounds, Swiss cheese; arcs known (Mandelbrojt–Belov–Mikheev). Blind
  (21:46 PT): Z1, Z2, Z4–Z6 VALID; Z3 (Swiss cheese) inconclusive → level 2 (bc-379589eb…) running. **VERIFIED (Z1, Z2, Z4–Z6) → N133 PARTIAL
  in repo.** Level 2 (22:04 PT): Z3 VALID (L-B8(a) with ≤ n frequencies) → Swiss cheese verified.
  Paper FINAL (23:38 PT; 18 pp.; both paper audits pass revision 1).

## Fourteenth wave (launched 16:02 PT 2026-12-07; note-writer + constructor A in one agent each, ~3 h, incremental saving, ≤ 2 cores)
- wat-conjecture (P044-Q1 / N166 + W001-Q10 / N228, the WAT conjecture of Nazarov–Shapiro; k = 0 is Shapiro's question): constructor A
  (17:43 PT; unaudited) claims a complete proof (λ_0 = ψ_*(m|_E) ≪ m for every non-rotation: Julia–Carathéodory + Lusin–Privalov on {β < ∞},
  local Löwner lemma on {β > 1}). Blind (18:12 PT): W1–W3 VALID, W4 VALID WITH FIXES (wording). Hostile (18:31 PT): Main Theorem VALID,
  minor wording fixes; new AFAWCT. **VERIFIED → N166 and N228 SOLVED in repo.** Paper FINAL (20:11 PT; 12 pp.; both paper audits pass).
- tsirelson-moderate (P067-Q7 / N077, moderate deviations of smooth linear statistics of GEF zeros under t/r → 0): constructor A (16:40 PT;
  unaudited) claims the full answer YES (Theorem 1: linear response uniform in r, no logs; Theorem 2: MDP under t/r → 0; Corollary 3: t = κr,
  κ → 0). Blind (17:09 PT): T1–T4 all VALID (independent proofs; T1 with error |λ|^{1/16}log^{3/2}). Hostile (17:17 PT): VALID, no fixes;
  new AFAWCT. **VERIFIED → N077 SOLVED in repo.** Paper FINAL (18:41 PT; 15 pp.; both paper audits pass revision 1).
- hinf-large (P014-Q2 / N140, is H^∞ large in H²?): constructor A (16:55 PT; unaudited) claims the full answer YES (‖F‖_∞ < 143β^{−4};
  disc algebra large too; via anti-analytic partial minimization of Nazarov's functional). Hostile (17:24 PT): no fatal error; main
  theorems VALID (fixes expository; the conditional exponent-2 reading of §6.2 is wrong); new AFAWCT (ψ_j = z^j: Kislyakov 1981). Blind
  (17:29 PT): all five VALID (H1 with 121.7β^{−4}). **VERIFIED → N140 SOLVED in repo.** Paper FINAL (18:44 PT; 15 pp.; both paper audits pass).

## Thirteenth wave (launched 14:08 PT 2026-12-07; note-writer + constructor A in one agent each, ~3 h; plus one follow-up constructor B)
- riesz-max-principle (P118-Q1 / N047, maximum principle for s-Riesz transforms, 1 ≤ s < d − 1): constructor A (15:58 PT; unaudited): not refuted;
  sharp planar constant ρ_m(s); C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m (every integer m ≤ d−1; EN18 constant unbounded near s = 1); C*(d,s) ≥ (1+ρ_m²)^{1/2}
  (C*(3,1) ≥ 1.862); s = 1 on spheres; open: MP(3,s), s ∈ [1,2). Hostile (16:29 PT): no fatal error, all [proved] claims hold (minor fixes:
  supremum not attained, decimals rounded down, continuous thickening); Thms 2.6, 4.5, 4.7 new AFAWCT; L15 known. Blind (16:57 PT): all six
  VALID. **VERIFIED → N047 PARTIAL in repo.** Paper FINAL (18:35 PT; 16 pp.; both paper audits pass revision 1).
- rademacher-exponent (P090-Q2 / N080, sharp exponent for Rademacher Fourier series): **N080 PARTIAL** (hostile + blind; 15:10 PT):
  κ* ≤ 4 (from 6; new AFAWCT) via the dimension lemma (bad subspace O(log 1/μ), Hanson–Wright; sharp); 2 ≤ κ* ≤ 4; open: sharp value (DL ⇒ 3).
  Paper drafted (15:53 PT; paper/rademacher-exponent/, 16 pp.; 14 items beyond the verified list, numbered in STATUS.md).
  Paper audits 1 and 2 (16:23 PT): both PASS WITH FIXES (wording only; f_N uses ξ_{2n}). Revision 1 applied by the coordinator
  (REVISIONS.md; 16 pp.); re-review: both PASS → **paper FINAL** (16:30 PT; 16 pp.).
- quasisymmetry-scale (P034-Q3 / N083, local asymmetry of spherical harmonics at the wavelength scale): constructor A (15:07 PT;
  unaudited): question (b) YES for every c < j_{0,1} (ratio ≤ 35/log λ on caps of radius c/n at a zero); obstruction beyond j_{0,1} for sign-definite
  backgrounds; open: (a) beyond j_{0,1}. Blind (15:46 PT): (b) YES confirmed (u depending on r; ratio ≤ 3/log n); Q3 transcription
  error only; Cor. B′ needs r ≤ π/2. Hostile (15:48 PT): no fatal error, Theorem A VALID, new AFAWCT (closest: Muirhead–Wigman 2026).
  **VERIFIED → N083 PARTIAL in repo.** Paper FINAL (17:30 PT; 14 pp.; both paper audits pass revision 1).
- sphere-skeletons constructor B (N069 follow-up; 15:45 PT, unaudited): Conjecture C reduced to Statement B; proved: Lemma P for N = 3, dumbbell
  excluded (𝒯₃ within five maps), M = 1 ⇒ figure-eight, positions of critical points (Theorem A). Blind B level 1 (16:23 PT): K1, K5 valid,
  K2 valid with fix, K3/K4 inconclusive → level 2 (bc-9b4cc496…) running; hostile B (16:55 PT): no fatal error, all valid (fixes:
  degenerate max in M, one sentence in P3, B ⇒ C not ⇔); Thms A, 8.3, P3, Prop 10.1 new AFAWCT; Props 1–2 known in substance. Blind B2
  level 2 (16:59 PT): K3, K4 VALID. **VERIFIED: Lemma P for N = 3 (a.e. three-point configuration Morse–Smale), dumbbell excluded (𝒯₃ within five
  maps), Theorem A.** Conjecture C open (Statement B). Paper version 2 FINAL (18:49 PT; 34 pp.; both v2 paper audits pass revision 1).

## Twelfth wave (launched 10:46 PT 2026-12-07; note-writer + constructor A in one agent each, ~3 h, incremental saving, ≤ 2 cores)
- disc-capacity (P026-Q2 / N147, BNS disc version with capacity): **N147 PARTIAL (modest)** (hostile + blind; 14:15 PT): precise form Q-δ₀
  (faithful; open near 𝕋); Green capacity exact and sharp (known in substance, Kołodziej 2005); log capacity away from 𝕋 (routine); Möbius
  obstruction to uniform and fixed-δ versions and the one-atom bound (new AFAWCT); ledger C3(ii) corrected. Paper FINAL (15:19 PT; 11 pp.).
- sqg-gradient-growth (P039-Q2 / N165, gradient growth in critical SQG): **N165 PARTIAL** (hostile + blind; 14:42 PT): Theorem 3 —
  G(M) > 1 for M > 32/3, exact initial rate M/8 − 4/3 (unconditional; first lower bound AFAWCT); G ≡ 1 for M ≤ 0.060839 (known in substance);
  G_𝕋 → ∞ conditional on Drivas–Elgindi–Jeong arXiv v3 (unrefereed correction; topological step sketched); Type-I ⇒ polynomial. Open: true
  growth. Paper FINAL (17:09 PT; 15 pp.; both paper audits pass revision 1).
  Later: G(M) ≥ c_α·M^α for every α < 1 (`sqg-gradient-growth-7`, paper `sqg-gradient-growth-2`, 30 December 2026). What an exponent above 1 needs,
  and what is missing: `sqg-gradient-growth-8` (30 December 2026, 09:37 PT; no new bound). N165 stays partial.
- intersection-twisted (P068-Q1 / N107, fixed and periodic points of the intersection body operator): **N107 SOLVED** (hostile + blind; 12:30 PT):
  for n ≥ 3 every star body with I^m K = TK (any m, any T ∈ GL(n)) is a centred ellipsoid — via the monotone Busemann ratio (known in substance:
  Wei–Wang–Lu 2015, Lin 2026) and MSY 2025; scalar case = Lin + MSY; full answer not stated anywhere AFAWCT. New AFAWCT: GL twist, global
  attraction for convex bodies (Thm B), dichotomy for star bodies (Thms C, D). §6.5(c)–(d) retagged heuristic. Open: Lemma M (no escape).
  Paper FINAL (14:06 PT; 17 pp.).
- leja-complex (P129-Q1 / N162, polynomial growth of Lebesgue constants of Leja points in ℂ): **N162 PARTIAL** (hostile + blind; 11:54 PT):
  Möbius transfer of the AN Key Lemma; polynomial Λ_n for τ-Leja on every regular compact subset of a circle (τ-Leja on 𝕋, arcs, Cantor
  subsets; O(n^{13/4}) for arcs < π) and for the disc with any interior x_0; AN-form Key Lemma fails in ℂ (Sudler identity; unbounded modulo
  Hauke's computer-assisted bound). New AFAWCT. Open: general uniformly perfect K (CKL_sep). Paper FINAL (13:22 PT; 15 pp.).

## Follow-up attacks (after final papers)
- green-potential, constructor B (bc-d95fa130…; finished 02:13 PT, unaudited): perturbed pair w + u, v + u (explicit graded step function u)
  in (R4) with H bounded, ‖H₀‖ = ∞, and (8.2), (8.3), (8.5), (8.6) failing — would answer the paper's Problems 8.3 ((R2)–(R5)) and 8.4
  negatively; S3 as written is unbounded; no doubling w + u possible; doubling open. Hostile: VALID WITH FIXES; blind level 1: VALID
  (independent perturbation) ⇒ **VERIFIED**. N006 index and sheet updated (open: doubling). Paper version 2 (27 pp.) FINAL after two
  audits of its changes; version 1 archived in paper/green-potential/v1/.

## Eighth wave (launched 21:56 PT; note-writer + constructor A each, ~3 h, incremental saving, ≤ 2 cores)
- weak-boundedness (P030-Q2 / N036, implications between four weak-boundedness conditions for CZOs on non-doubling measures): constructor A claims (23:51 PT) that in ℝ², d = 1,
  all 12 non-trivial implications fail for every a > 1 (five explicit examples with smooth CZ kernels: E1 antisymmetric; S, S′, R, R′ symmetric; R, R′
  rest on a dyadic martingale lemma with growth n^{1/4}); positive: N = 1 all equivalent, d > N−1 (W1)⇔(W2), (W3)⇔(W4); open: cubes vs balls for
  N−1 < d ≤ N, examples for general N ≥ 2, d ≤ N−1. Hostile 1 (§1–§4 + literature): VALID WITH FIXES (F1, F2, P1–P3, E1, S VALID; two wording
  fixes applied; novelty: new as far as we can tell); hostile 2 (§5–§6): S′, R′, Lemma Q VALID, R VALID WITH FIXES (A = a; fixes applied) —
  so all 12 non-implications are hostile-VALID;
  blind 1 (P2, P3, E1, S) timed out, then stopped with a service error (03:14 PT) — replaced by blind 1a (P2, P3): VALID, and blind 1b
  (E1, S): VALID; blind 2: S′ VALID, R and R′ INCONCLUSIVE at level 1; level-2 blind for R, R′: VALID ⇒ **N036 SOLVED** (05:24 PT):
  none of the 12 non-trivial implications holds (ℝ², d = 1, every a > 1); P2, P3 equivalences. Paper FINAL (21 pp.).
- two-point-bellman (P120-Q4 / N209, is the two-point Bellman condition necessary for gradient inequalities on the cube?): constructor A claims answer NO
  (22:41 PT): explicit obstacles with the cube bound valid but no real two-point supersolution (Theorem A), including the source's own L¹-Poincaré obstacle
  |x| − Λy (Theorem D; cube bound by Ben-Efraim–Lust-Piquard), sharp-bound gap 1/16 (Theorem B); the least supersolution is a relaxed cube value function
  (Theorem C). Hostile: no fatal error; blind VALID ⇒ **N209 SOLVED (answer no)** (23:13 PT). Paper FINAL (12 pp.).
- dirichlet-convex (P006-Q3 / N137, discrete vs continuous Dirichlet kernels for convex domains, absolute constants): constructor A claims answer NO (23:26 PT):
  for axis-parallel centred ellipses E_{a,b}, lim L_λ/L̃_λ exists and is ≥ max{1, 0.0864 log(a/2b)} (Corollary C, from exact random-phase limit
  formulas for centred ellipses, Theorem B), so (P+) fails with every absolute constant; lower half with constant 1 − o(1) for C^∞ positively curved
  boundaries (Thm E), segments + curved arcs (Thm G), polygons (Thm A, conditional on polygon-lebesgue lemmas), on average over translates (Rem. F);
  (P−) for general convex W open. Blind (bc-814fb154…): VALID in every part; hostile + literature (bc-c9e4c6c2…): no fatal error, Theorem B and Corollary C
  VALID ⇒ **N137 SOLVED (answer NO)** (00:17 PT). For the disc, Theorem B(ii) gives the existence of lim L_λ/√λ for circular partial sums (case m = 2,
  α = 0 of the Babenko–Shapiro problem, open per Liflyand 2006/2018; new as far as we can tell). Hostile-only: all orientations, Prop. D, Thms E, G.
  (P−) open. Paper FINAL (19 pp.).
- random-sparse-zygmund (W001-Q5 / N233, uniform Zygmund-type inequality for random sparse spectra |A| = n^p): constructor A done (22:36 PT), Q not
  settled; partial claims (Q ⇔ Q for ≤ n−1 arcs; progressions force F(m) ≲ m^{2ℓ−1}; w.h.p. uniform bound for periodized k-arc sets, k ≲ n^{1−p−ε}; sharp
  exponents for arcs and periodized arcs; large sets and fixed sets modulo Bourgain). Hostile: no fatal error; blind VALID ⇒ VERIFIED partial (23:07 PT).
  Paper FINAL (18 pp.).

## Seventeenth wave (launched 2026-12-08 04:10 PT; constructors time-boxed ~3 h, incremental saving)
- saw-maximal-paths (P121-Q1 / N210): constructor A's claims (S1–S15, E1, E2; written 2026-12-06, never audited) now under audit:
  hostile (bc-35020d9b…, `audit_hostile.md`), blind A level 1 (bc-7ecd5acc…: S1–S8, S14), blind B level 1 (bc-82d4d21b…: S10–S13, E1, E2,
  S15); constructor B (bc-c4196916…) on the missing lemma (ML-Sat) (d = 2, open-site density ≥ 0.99).
  Blind A (04:30 PT): A1–A5 (S1–S8, S14) all VALID (state 𝒮 ≠ ∅, ε > 0, K ≥ 1 in S5–S7; S14(a) even with 92^{−m}).
  Blind B (04:40 PT): S10, S11 (cosmetic), S12, S13 VALID; E2 sub-claim FALSE (σ is a switch at y of three ω-maximal walks); S15 valid as an
  implication but (ML-B) FALSE as stated (exhaustive counterexample n = 10, R = 2; two-sided repair fails too). S14 unaffected.
  Hostile (04:59 PT): no fatal error; S1–S14 valid (fixes F1–F6), S15 vacuous ((ML-B) false); S14' (any d, θ_d(q) > 0) proposed with proof.
  **VERIFIED: transfers S1–S8, surgery S9–S11, S12, S13, E1, E2 (reworded), reduction S14; S15 withdrawn.** No case of Q1 ⇒ progress none (red). S14'
  VERIFIED (05:09 PT, blind C): any d, top weight percolates ⇒ Q1 ⟺ (Sat). Decision on a paper after constructor B.
  Constructor B (05:24 PT; unaudited): (ML-Sat) on {0 ↔ ∂B_{n/136}} (B1); P(1 ≤ N_n ≤ 2^{δn}) ≤ e^{−2√n} (B2); **weak Q1 (B10): ≥ 2^{c√n/ln n}
  maximal SAWs except with probability e^{−3c√n/ln n}, every law with ν({max}) ≥ 0.99, d = 2**; gap (ML-NM). Hostile B (05:52 PT): no fatal error
  (cosmetic F1–F3), B1, B2, B10 new AFAWCT (modest). Blind D (07:53 PT): C1–C4 VALID. **VERIFIED → N210 PARTIAL** (weak Q1). Paper drafted (09:31 PT; 19 pp.; md5 5c31c733… / 618825c7…); paper audits 1
  audit 1 (10:05 PT): PASS WITH FIXES (§1.1 wording; Table remark); audit 2 (09:58 PT): PASS WITH FIXES (rounding 0.94536;
  Table remark); revision 1 done (10:15 PT; md5 1dbbd779… / 2098c6ab…; audited draft = commit ce28f89); both confirmations PASS → **paper FINAL** (10:26 PT; 19 pp.). If B10 is verified → N210 PARTIAL + paper.
- phi-symmetric-measures (P110-Q4 / N059): constructor A done (05:04 PT; unaudited): Q YES for d = 1 (complete list, every φ ∈ 𝔉, no growth);
  Q NO for every d ≥ 2 (honeycomb / three-coset lattices are φ-symmetric for every φ, not in 𝒥_2; non-discrete for d ≥ 3); growth s < 2 ⇒ 𝒥_d (sharp);
  Theorem P (planar Gaussian growth ⇒ Mattila-symmetric). Blind A (05:27 PT): Theorem 1, Lemma T/Cor. T.2, Prop. H (+ higher d), Lemma 2.2 all
  VALID (elementary proof of Theorem 1; 𝒥_1 wording fix). Hostile (05:34 PT): no error (X1–X5); refutation genuine; χ-case of Thm 1 = Mattila's
  exercise; odd d ≥ 3 examples in Coulangeon–Schürmann 2021; planar examples, Lemma T, Theorem P new AFAWCT. **VERIFIED → N059 SOLVED (disproved for d ≥ 2;
  yes for d = 1).** Blind B (05:48 PT): Lemma 1.5, Lemmas 2.6–2.7, Prop. D, Theorem P all VALID → VERIFIED. Paper drafted (06:32 PT; 19 pp.; md5 29fba21c… /
  d978f08a…); paper audit 1 (07:03 PT): PASS WITH FIXES (F1–F6: abstract support claim for
  three positive weights, an unsourced credit, Theorem D translation step, scope, §6.3 wording); audit 2 (07:05 PT): PASS WITH FIXES (3, overlapping); revision 1 done (07:12 PT; md5 355c4ff9… / f6c8b613…;
  audited draft = commit d63dcc8); both confirmations PASS → **paper FINAL** (07:20 PT; 19 pp.).
- reflectionless-growth (P104-Q3 / N055): constructor A done (04:57 PT; unaudited): no power bound; isolated clusters light (Thm 4.1) and nearly
  (⌊s⌋+1)-flat (Thm 5.1); lacunary thin shells rigid (Cor 6.2); LAL ⇒ power growth along a sequence [conditional]. Blind (05:16 PT): W1–W8 all
  VALID (better constants in 5.1, 7.1). Hostile (05:19 PT): no fatal error, fixes F1–F5, S1 (LAL with threshold ≍ D/Λ); 3.2, 4.1, 5.1, 6.1–6.2
  new AFAWCT (short). **VERIFIED → N055 PARTIAL (modest).** Paper drafted (06:05 PT; 13 pp.; md5 6e4c3e22… / 864eec0e…); paper audits 1 (06:26 PT) and 2
  (06:30 PT): both PASS WITH FIXES (wording; overlapping); revision 1 done (06:36 PT; md5 00953388… / d2919194…;
  audited draft = commit efbbcda); both confirmations PASS → **paper FINAL** (06:40 PT; 13 pp.); constructor B on LAL (bc-c29513f1…) running.
  Problem sheet N055 to sync (batch with N059/N191 when verified).
  Constructor B (07:59 PT; unaudited): LAL for 1 < s < 2; **first power lower bound: (P_b), (U) for every s > 1** (b < (s−1)/(s+3), s < 2; < 1/5 at s = 2;
  b(s) > 0 for s > 2). Hostile B (08:23 PT): no gap (cosmetic fixes), power bound new AFAWCT. Blind B1 (bc-bc39f16d…), blind B2 (bc-a8a119e7…):
  running. Blind B1 (08:24 PT): J1–J3 VALID ⇒ the 1 < s < 2 power bound VERIFIED. Blind B2 (08:33 PT): K1–K3 VALID
  (exponents as claimed) ⇒ **power lower bound for every s > 1 VERIFIED**. Paper version 2 drafted (09:37 PT; 25 pp.; 'Power growth of reflectionless
  measures for Riesz transforms'; md5 197bbc32… / e8887024…; v1 = commit d63dcc8); v2 paper audits 1 and 2 (09:58 PT): both PASS WITH FIXES (wording: §13.2(d); Prop. 12.1 parenthetical);
  v2 revision 1 done (10:05 PT; md5 def5dd67… / 0fea57a7…; audited v2 draft = commit ce28f89); both confirmations PASS → **paper version 2
  FINAL** (10:10 PT; 25 pp.). If verified → paper version 2.
- homogeneous-czo-wolff (P108-Q2 / N056): first pass done (04:53 PT; unaudited): not solved; structural lemmas + no-go facts; RH_hom ⇒ 𝕎_p
  [conditional]; missing lemma ML and base case BC. No claim worth auditing (nothing answers Q2 or a sub-case); **target paused**.
- packing-cantor-sums (P058-Q4 / N191): constructor A done (05:13 PT; unaudited): Theorem A — P^s(C_a + C_b) > 0 for a.e. pair (d_a + d_b < 1);
  s = 1 ⇒ P^1 = 0 for every pair (Eroğlu); finiteness; fixed pair ⇔ shrinking-target statement ML (very Liouville ⇒ sup = ∞). Hostile (bc-d4c42855…),
  Hostile (05:48 PT): no fatal error; Theorem A, Cor. A valid (new AFAWCT, routine: Peres–Solomyak 1998 + Peres–Simon–Solomyak 2000; cite also
  Orponen 2013); fixes in Props 6.3, 6.4. Blind (05:50 PT): V1–V4 VALID (finiteness ≤ 4^{1+s}; ν ≠ 0 in 4.1; measurability fix in Cor. A),
  V5 (Prop. 6.4) INCONCLUSIVE → level-2 check of §6. **VERIFIED → N191 PARTIAL** (Theorem A; critical line negative). Blind E (06:06 PT, level 2): §6
  (6.1–6.4) VALID → verified. Paper drafted (07:10 PT; 14 pp.; md5 28eb6ace… / 6a02727a…); paper audit 1 (07:39 PT): PASS WITH
  FIXES (2: §1.5 'every pair with s < 1'; Appendix A pair count); audit 2 (07:45 PT): PASS WITH FIXES (3, §1.5: Peres–Solomyak dimension result,
  'with d_a + d_b < 1', PSS packing theorem + Solomyak 2023 survey); revision 1 done (07:55 PT; 15 pp.; md5 798c03a4… /
  8d8248f7…; audited draft = commit 86a49a7); both confirmations PASS → **paper FINAL** (08:00 PT; 15 pp.). Constructor B (06:18 PT; unaudited, not used): fixed pair not solved;
  reduction to a sparse-near-relation lemma (SNR) for badly approximable α; no soft argument (model counterexample).

## Eighteenth wave (launched 2026-12-08 06:45 PT; constructors time-boxed ~3 h)
- reflectionless-products (P111-Q2 / N060): constructor A done (07:29 PT; unaudited): reduction to 1D; two-weight lattices and an explicit non-equally-spaced
  3-periodic family of hyperplanes are reflectionless; (N+1)-dim families of N-periodic configurations (no finite list); finite measures rigid. (JNRT only
  list examples; the completeness 'conjecture' was the catalogue's inference.) Blind (07:55 PT): H1–H7 VALID (rigidity even without the moment
  condition). Hostile (08:09 PT): nothing invalid (wording fixes; attribute Props 4.1, 5.1 to JN II). **VERIFIED → N060 PARTIAL (modest).** Catalogue
  wording corrected. Paper drafted (09:33 PT; 20 pp.; md5 690cad7f… / dfa7fc12…); paper audit 2 (10:00 PT): PASS WITH FIXES (§1.2 wording on
  the niceness bound); audit 1 (10:05 PT): PASS WITH FIXES (F1–F3); revision 1 done (10:14 PT; md5 e3580919… / 3df94d5b…;
  audited draft = commit ce28f89); both confirmations PASS → **paper FINAL** (10:18 PT; 20 pp.).
- flotation-homothety (P144-Q1 / N123): constructor A done (07:18 PT; unaudited): no counterexample; Theorem 9 — C² limits (C²_+) of symmetric solutions
  with D → 1/2 are ellipses, so the continuation route fails (obstruction k(x) = k(x*), k(x)k(x*) = c^{−4}); gap: Lemma L* (local rigidity uniform in D).
  Hostile (07:47 PT): no gap; Theorem 9 valid (Lemma 8 unnecessary); fixes F1–F3; Thm 9 / Cor. 10 new AFAWCT (Prop. 2 = Zawalski 2025; cite Meyer–Reisner,
  Balestro–Martini–Teixeira). Blind (07:48 PT): G1–G6 VALID. **VERIFIED → N123 PARTIAL.** Paper drafted (09:05 PT; 13 pp.; md5 4e5ed65a… / 487fa726…); paper audit 2 (09:33 PT): PASS WITH
  FIXES (3: code file name, §1.2 wording, §6.5 'Problem 6.3 with m = 2'); audit 1 (09:38 PT): PASS WITH FIXES (A–E); revision 1
  done (09:45 PT; md5 fc13e059… / 0e79ef47…; audited draft = commit fd9acd3); both confirmations PASS → **paper FINAL** (09:51 PT; 13 pp.).
- factory-moments (P047-Q2 / N186): constructor A done (07:37 PT; unaudited): (B_α) ⇒ (U_α) (Thm A, modest); separated bumps in (U_α) with E_k ≍ k^{−2α}
  (Thm B: (B_α) not necessary); cusp ∉ (U_α) for 0 < α < 1 (Prop. C) ⇒ no characterisation by (E_k) alone. Hostile (08:18 PT): all valid (8 minor
  fixes); Thm A routine (Taylor), Thm B, Prop. C, Cor. C1 new AFAWCT. Blind (08:24 PT): I1–I4 VALID. **VERIFIED → N186 PARTIAL.** Paper drafted (09:43 PT; 18 pp.; md5 d7664c69… / 486e39e7…); paper audit 1
  (10:06 PT): PASS WITH FIXES (Remark 3.1 labelled a sketch; §6 numerics wording); audit 2 (10:11 PT): PASS WITH FIXES (Taylor
  wording; 2α ∉ 2ℕ for the α ≥ 1 cusp); revision 1 done (10:16 PT; md5 9ea6c89d… / 6412808d…; audited draft = commit
  ed90c9b); both confirmations PASS → **paper FINAL** (10:26 PT; 18 pp.).

## Nineteenth wave (launched 2026-12-08 09:08 PT; constructors time-boxed ~2.5 h because of the deadline)
- nodal-concentration-bf (P100-Q3 / N095): constructor A done (09:34 PT; unaudited): **lower tail at the optimal speed R²** for Bargmann–Fock and white-noise
  fields q∗W (decay β > 2); optimality; upper tail conditional on Lemma U. Blind (09:54 PT): L1–L3 VALID. Hostile (09:56 PT): valid with minor fixes (Morrey repair; credit Basu–Dembo–Feldheim–Zeitouni).
  **VERIFIED → N095 PARTIAL.** Paper drafted (10:20 PT; 15 pp.; md5 2386e815… / 691c5282…; commit 66f34a7); paper audit 2 (10:53 PT): PASS
  WITH FIXES (no mathematical error; 4 wording/credit fixes: Lemma U reduction is Bargmann–Fock only and includes edge zeros (abstract); the
  RV19 remark is about Kostlan polynomials (§1.4); optimality only for Bargmann–Fock (§1.5); §8(2) open only at the natural rate, crediting
  BMR20 Cor. 2.18); paper audit 1 (10:54 PT): PASS WITH FIXES (all results correct, no gap, incl. conditional Theorem 1.5; 4 fixes: the
  RV19 quote (= audit 2's fix), §8(2) BMR20 bound (same sentence as audit 2's fix 4), 'conditional on Lemma U' in §1.6 and the §7.2 heading,
  Kolmogorov–Chentsov in place of NS16 App. A.9 in Lemma 2.1); revision 1 done (11:02 PT; 15 pp.; md5 9ede8b96… / d4c7d2e1…; commit 0a3e59a;
  audited draft = commit 66f34a7; optional O1, O3, O4, O6, O7 (adapted) and audit 2's optional 4 applied); both confirmations PASS → **paper FINAL**
  (11:11 PT; 15 pp.). README rebuilt (11:16 PT; N095 rows now 'final'). Sheets of N095 and N215 synced (11:30 PT): both paper final; N215's
  Previous results now include CNN22 (σ < 3/4; Remark B.2 asserted, not proved, beyond (t−s)^{3/4}); N095's [Pri26] corrected to M. E. Lakshmi Priya
  (title and data as on Crossref).
- continuous-factorization (P131-Q2 / N215): constructor A done (09:38 PT; unaudited): factorization for white-in-time mollified noise, d ≥ 3, open L²
  region, every σ < 1 with polynomial rate; sharp (ballistic rays); time-correlated fields open. Blind (09:59 PT): M1–M3 VALID (M2 even with exponent
  (d−2)/d; M3 needs β > 0). Hostile (10:03 PT): valid (β ≠ 0 fix); scope faithful; INCREMENTAL — σ < 3/4 known (Cosco–
  Nakajima–Nakashima 2022 Thm B.1); new: 3/4 ≤ σ < 1 rates, sub-ballistic statement, sharpness. **VERIFIED → N215 PARTIAL (modest)**; literature status
  corrected to PARTIALLY SOLVED. Paper drafted (10:28 PT; 11 pp.; md5 2c03e970… / 8129ee87…; commit 57eda8f); paper audit 2 (10:49 PT):
  PASS WITH FIXES (no mathematical error; all proofs, constants and BEYOND items re-derived; 5 wording/citation fixes: CNN Rem. B.2 qualified,
  since the bound of CNN Thm B.1 vanishes only for |y−x| = o((t−s)^{3/4}); [Sh26] described in full and its Theorem 1.5 added to Problem 7.3;
  four uses of δ-correlation in time; Remark 5.3 retitled); paper audit 1 (11:03 PT): PASS WITH FIXES (5 fixes, none affecting a theorem:
  CNN22 asserted the sub-ballistic range (abstract, §1.5), Problem 7.3 beyond L², §1.3 wording, Remark 5.3 title, Lemma 2.2 at β = 0).
  Revision 1 done (11:13 PT; 12 pp.; md5 8c3d1489… / 07fde044…; commit 891b809; one text per passage where the audits overlap); both
  confirmations PASS → **paper FINAL** (11:27 PT; 12 pp.).

## Twentieth wave (launched 2026-12-08 10:35 PT; constructors time-boxed ~2 h, to 12:45 PT, because of the deadline)
- bounded-onb-exponentials (P054-Q1 / N187; STILL OPEN; tractability low-medium): constructor A done (11:30 PT; unaudited; commit ab08ea2):
  Thm 5.1 arithmetic progressions of every step and length, C = (π/√3)^{1/2} ≈ 1.35 (Geronimus OPUC with constant Verblunsky coefficients
  transplanted to 3I; main claim); Thm 4.3 separated frequencies (gap ≥ 3.42, C = 1.22); Prop 3.1 lattice subsets (step ≥ 2π/3, C = 1);
  Prop 2.1 polynomials (C = 1); Lemma 1.4 closure under limits; Thm 6.3 polynomial clusters with gaps ≥ 7n^{9/4} (C = 1.03, via Landau's
  Bessel bound); 6.3′ conditional. Gap: two clusters P_{n−1} ⊕ e^{iDx}P_{n−1} with D ≈ n (numerics favour yes). Blind level 1 (12:04 PT):
  H1–H5 all VALID, with better constants: APs C = (9/8)^{1/4} ≈ 1.030 (Verblunsky coefficients −cos(3δ/4)); separated as claimed; lattice C = 1;
  limits valid (ODE parametrisation + weak compactness); clusters with gaps g ≥ 8n_*² (van der Corput; no Bessel bound needed). Hostile (12:12 PT):
  no fatal error; fixes F1–F5 minor; Thm 6.3 and 6.3′ unconditional (Landau 2000; Watson §13.74 (1)); Thm 5.1 NEW AFAWCT (Lemmas 5.2–5.3 classical
  Geronimus; Lemma 5.4 not in the literature); Thm 4.3 = the source's separated case. **VERIFIED → N187 PARTIAL** (12:16 PT; AUDIT.md). Recorded
  12:14 PT (9506559); README rebuilt (52 repo partials). Paper drafted (13:25 PT; 13 pp.; md5 f2245801… / acb2bf8f…; commit 187843e7; flagged:
  (9/8)^{1/4} constant and Lemmas 4.8(b), 4.9(iv) blind-only; Theorem C constructor + hostile only). Paper audit 1 (14:06 PT; AUDIT_paper_1.md,
  md5 38be2e03…): PASS WITH FIXES, 2 required fixes: R1 (Remark 6.1, l. 519: "asks whether" → "has a positive answer if"; converse needs
  inf λ > 0, unproved; (1.1) bounds the barrier by 1), R2 (§6 l. 530: gluing-scale numbers off in the 3rd digit; fix check_clusters.py part (6)).
  Revision 1 done (14:23 PT; md5 294b91b8… / 5ee41c45…; 13 pp.; R1, R2, G1 + S1–S5, O1 (part), O2, O4; check_clusters.py part (6) fixed and rerun;
  REVISIONS.md); confirmations: auditor 2 PASS (14:29 PT), auditor 1 PASS (14:39 PT) → **paper FINAL** (13 pp.; 79 final papers).
  Paper audit 2 (13:58 PT; AUDIT_paper_2.md, md5 479790dd…): PASS WITH FIXES, 1 required fix G1 (drop "smallest open case" at main.tex l. 46,
  119, 522: one cluster of n frequencies plus one frequency at distance ≍ n is smaller and also uncovered); optional S1–S5; Theorems A, B, C,
  Prop 4.10 ((9/8)^{1/4}) and the flagged one-proof items independently re-derived. Revision 1 launched (see below).
- boundary-doubling-lipschitz (P132-Q1 / N099; STILL OPEN for d ≥ 3; tractability medium-low): constructor A done (11:19 PT; unaudited; commit a072d88):
  Thm A (d = 2, any L), Thm B (vertex monotonicity for exact cones, any d), Thm C (polyhedral Lipschitz graphs, any d, any L: S(h) < ∞), Thm D
  (LMNN Lemma 4 at one scale, N(ρ) ≤ (1+84τ)N(2ρ); uniformly Dini-flat ⇒ bounded; explicit growth for C¹ moduli), Thm E (cones with Dini-flat
  sides; log-spiral cones reduce to the vertex, modulo a sketched Lemma G). Gap: general Lipschitz/C¹ in d ≥ 3 (ML1: conical almost-monotonicity).
  Hostile (12:00 PT; audit of md5 b2ed59bd…): no fatal error, all VALID or VALID WITH FIXES (B wording; D.3/D.4 measurability; Theorem E δ_p at
  spine points; E.2 rescaling by Λ_λ and sup_t N_h(0,t)); Lemma G fully proved by the auditor. Novelty: C KNOWN in substance (Cai–Zhuge,
  arXiv:2403.00279, Lemma 4.1: polytopes, any Lipschitz constant); B classical (Kriventsov–Li); D.1 = LMNN Lemma 4; uniformly Dini-flat ⇔ C^{1,Dini}
  (so D.3 known; D.4 explicit constants only); A new AFAWCT but folklore-level; E.1, E, E.2 new AFAWCT, elementary. Blind level 1 (12:08 PT):
  H1–H5 all VALID (H4 with C = 32 by a better centring; 84 holds). **VERIFIED → N099 PARTIAL (modest)** (12:12 PT; AUDIT.md): claim Theorem E
  (cones with Dini-flat sides, any d, any L) and Theorem A (planar, folklore-level); E.2 hostile only (paper audits must check it); credit B, C, D.
  Cai–Zhuge added to the P132-Q1 openness block (OPEN_STATUS.md rebuilt). Recorded 12:10 PT (e2cc818); README rebuilt (51 repo partials).
  Paper drafted (13:22 PT; 13 pp.; md5 306c8c68… / 876896ee…; commit 29dad358; flagged: spiral-cone Prop D, Lemma 4.6 hostile-only, Remark 4.9
  sketch). Paper audit 2 (14:03 PT; AUDIT_paper_2.md): PASS WITH FIXES, 1 required fix R1 (proof of
  Theorem C, main.tex l. 462: absolute continuity of the reflected map on almost every vertical segment, by Fubini, not every); 7 optional; Theorem A,
  Corollary B, Theorem C, Proposition D (with Lemma 8.1, Prop 8.2) and Lemma 4.6 independently re-derived. Paper audit 1 (14:17 PT; AUDIT_paper_1.md,
  md5 7227abea…): PASS WITH FIXES, 3 required: R1 (label Remark 4.9 a sketch), R2 (= audit 2's R1, Fubini), R3 (§9: the heuristic that Prop 4.3's
  proof cannot extend to Problem 2 (= ML1) is FALSE — exact Lipschitz graph cones are star-shaped about εe_d for every ε > 0, and by Euler's identity
  |F − y′·∇F| ≤ C_Lβ|y′| for Θ(T), so star-shapedness about aρe_d with a = O(β) survives; the auditor sketches N(ρ) ≤ (1 + 16C_Lβ)N(2ρ) for
  β < 1/(33C_L), with numerics). Revision 1 done (14:37 PT; md5 9800061b… / c0be8608…; 13 pp.; R1 as a full proof via audit 2 O3, R2 merged,
  R3 at l. 514, 520, 144; optional items except audit 1 O1–O2 and audit 2 O6; REVISIONS.md); confirmations: auditor 1 PASS (14:43 PT; the new
  Remark 4.9 proof airtight), auditor 2 PASS (14:49 PT) → **paper FINAL** (13 pp.; 80 final papers). In parallel,
  constructor B on ML1 = Problem 2 in full
  (targets/boundary-doubling-lipschitz/constructor_B.md; bc-0566d05d…; done 15:10 PT: Theorem F = ML1 positive, N(ρ) ≤ (1 + 34(1+L²)β)N(2ρ) for
  β ≤ 1/(68(1+L²)), constants depending only on L; Theorem G: S(h) < ∞ for stratified uniformly Dini-conical domains (twisting cones, curved
  polyhedral cones, ℝ³ cones over curvilinear polygons); blind B (15:42 PT): H1–H3 VALID (β_0 = 1/(100√(1+L²)), C = 41√(1+L²), d-independent);
  hostile B (15:47 PT): VALID WITH FIXES (7 fixes; Cor F.2 known in substance). **VERIFIED (15:49 PT): Theorem F, Cor F.1, Theorem G → N099 PARTIAL
  (stronger)**; paper v2 drafted (16:30 PT; 22 pp.; md5 44561ad7… / 566d5337…; commit b7df0563; Thm F (c_F < 33.46), Cor F.1, Thm G; flagged: Lemma 9.9
  proof, localization in G.1–G.4, G.3 fan lemma, G.4 constants, Remark 9.13 by the writer; Remark 10.1 hostile-only; [Ho] via DOI only); v2 paper
  audit 2 (17:18 PT): PASS WITH FIXES, 2 required (Theorem G presented as a consequence of F in the abstract/§1.1, though its proof does not use F;
  Remark 9.13 must say the Zhu–Zhuge modulus is uniform); v2 revision 1 done (17:37 PT; md5 e1ffcea0… / c3157a38…; 22 pp.); confirmations: v2 auditor 1
  PASS (17:43 PT), v2 auditor 2 PASS (17:46 PT) → **paper v2 FINAL** (22 pp.); v2 paper audit 1 (17:02 PT): PASS WITH FIXES, 1 required (l. 197:
  "Ω need not have a tangent cone" is false under
  Cor F.1's hypothesis); §9, Remark 10.1, constants, citations, build OK; sheet synced).
- The remaining untargeted open problems are rated low tractability or are verification tasks of claimed 2026 preprints (UNCLEAR: N084,
  N097, N098, N143, N145, N153), which are not targets. (Written before the deadline extension; the 12:45 PT time box stands, and promising
  results can get a constructor B.)

## Twenty-first wave (launched 2026-12-08 11:00 PT, after the extension; ~3 h time box, ≤ 2 cores at nice 10; all STILL OPEN, low-medium)
- bilipschitz-factorization (P034-Q2 / N082): can the quasiconformal map in F = φ(U∘h) be bi-Lipschitz? Constructor A done (11:48 PT; unaudited;
  commit 0b78445): forced phase of every admissible h (Thm 1); NPS map not C¹ at critical points where φ ≠ 1 (Cor 2.3); exact bi-Lipschitz models
  (one critical point of any order, plane waves; Thm 3, Prop 3.4); residue formula, B(conj(G_N)/G_N)(1) = 1 − H_N (ring with a gap); constant-
  amplitude maps not uniformly bi-Lipschitz (Thm 5); **the NPS map is not uniformly bi-Lipschitz, already for q ≡ λ (Cor 5.1)**. Open: another
  amplitude choice (Q2-int). Blind level 1 (12:12 PT): H1–H5 all VALID (H1 as phrased is nearly tautological and needs F ≠ cφ; H5 by a soft
  blow-up + Runge argument, independent of H4). Hostile (12:33 PT): no fatal error; fixes Cor 2.3, F7 (L² holomorphy; localization written out),
  Cor 5.1 (φ bounded above and below); Remark 4.4 exponent wrong. Novelty: Thm 3, Prop 3.4 known in substance; Thm 1 parametrization, Thm 4,
  Prop 4.3, Thm 5, Cor 5.1 new AFAWCT. (Q2-Lip) for the NPS map would suffice for the application and is open (missing lemma: lower bound on the
  local scale factor). **VERIFIED → N082 PARTIAL (modest)** (12:38 PT; AUDIT.md). Recorded 12:34 PT (a316000); README rebuilt (54 repo
  partials). Paper drafted (13:52 PT; 14 pp.; md5 57bb93b9… / 74c974fa…; commit c57f9973); paper audit 2 (bc-349a2815…) running; paper audit 1
  (bc-09c2ef83…) stopped by a content filter at 14:16 PT after writing only a stub; relaunched as a fresh agent (bc-79a7d678…).
  Paper audit 2 (14:34 PT; AUDIT_paper_2.md): PASS WITH FIXES, 2 required: (S6) lower Mori bound with 1/16 false for K > 5 → 16^{−K} (unused in
  proofs); the condition ‖q‖ < ε₀ in (1.1) excludes most of the range of Theorem A and Proposition F → one added sentence. All main results re-derived.
  Paper audit 1 (relaunch; 14:58 PT; AUDIT_paper_1.md): PASS WITH FIXES, 4 required ("forced phase" wording in the abstract and after Theorem D;
  the stream-function/Beltrami reduction is classical, not NPS's; a uniformity-in-N quantifier in Remark 8.2). Revision 1 done (15:31 PT; md5 bb572643… /
  44f71c04…; 14 pp.; six required fixes + optional; a new grid check shows the N = 32 table entries vary by up to 3·10⁻³, table unchanged);
  confirmation by auditor 1: PASS (16:03 PT; the grid-dependence sentence fixes the table's precision; 8192² runs confirm); auditor 2: FAIL (16:08 PT;
  the §9(d) table prints the N = 32 D(b) entries to three decimals but the third decimal is off by up to 3 units → round to −0.88, 0.96, −1.69, 2.00);
  revision 2 done (16:23 PT; md5 836602fc… / 1090230a…; 14 pp.; N = 32 entries rounded to two decimals); confirmations: auditor 1 PASS, auditor 2
  PASS (16:36 PT) → **paper FINAL** (14 pp.; 84 final papers).
- spherical-harmonic-components (P067-Q14 / N089): limsup n^{-2} max N(g) for nodal components of spherical harmonics (known [1/4, 0.691−δ]).
  Constructor A done (11:50 PT; unaudited; commit 7d33e95, constructor_A.md md5 58db3c21…): Prop 1 (N lower semicontinuous; max N = max over
  nonsingular g of D − 1), Prop 2 (resolution formula), Thm 3 (g near Y_{n,m} has N ≤ m(n−m+1): the EJN count is exactly optimal near separable
  harmonics), Thm 4 (c_N ≥ 1/4 + 1.08·10⁻³ by a two-scale construction; CONDITIONAL on Lemma T, outlined). Constructor A resumed for Lemma T in
  full (new file constructor_A_lemmaT.md; bc-c2fcd874…); hostile audit of the frozen file (bc-9dcb8432…); blind level 1 on Prop 1 and Thm 3
  (bc-902a6f36…). After Lemma T: its own audit plus a blind check of Thm 4. Blind level 1 (12:19 PT): Prop 1 and Thm 3 VALID (independent
  proofs; the bound m(n−m+1) attained exactly for (4,1), (4,2), (4,3), (6,3), (6,4), (8,2), (8,4)). Hostile (12:29 PT): no fatal error;
  Thm 3 NEW AFAWCT (fixes: m = 1 wording; U unquantified, at most exponentially small); Prop 2 tube fix; Remark 4(b) and §7 item 2 false
  (cuboctahedral pattern); c_0 = 0.0010820723 confirmed; Lemma T plausible and sufficient but unproved. MUST CITE Leydold's 1993 thesis
  (Thm 1 p. 63; Remark p. 66 conjectures k²+k+1 maximal for nonsingular even degree ⇔ c_N = 1/4): Thm 4 would disprove it.
  **Interim verdict (12:34 PT): VERIFIED Prop 1, Thm 3 → N089 PARTIAL (modest)**; Thm 4 conditional; NOTE §5 and the openness block corrected;
  Leydold added to the openness block. Lemma T proved in full by constructor A (13:00 PT; constructor_A_lemmaT.md, md5 eefbebd5…, commit 4380792):
  Theorem 4 claimed unconditional, c_N ≥ 1/4 + c_0(1/28) = 0.2510821 (n ∈ 28ℕ, n ≥ 1008), which would disprove Leydold's 1993 conjecture for large
  even degree. Checks running: hostile audit of Lemma T + Thm 4 (audit_hostile_lemmaT.md; bc-5eb96163…), blind level 1 on c_N > 1/4 from the
  statement only (blind_reconstruction_T4_L1.md; bc-026d2016…) and, in parallel because of the stakes, blind level 2 with the statements-only file
  blind_statements_T4.md (blind_reconstruction_T4_L2.md; bc-20de0fac…). Blind L1 (13:42 PT): VALID — independent construction, c_N ≥ 0.2510820…,
  certified ≥ 0.2510807. Blind L2 (13:50 PT): Lemma T, Prop C, Thm 4 all VALID, no constant corrected (gain only for n > 1008; paper needs an explicit
  degree from which N(g) > n²/4 + n/2). Hostile audit of Lemma T (13:53 PT; audit_hostile_lemmaT.md, md5 e62cfb37…): no gap; Lemma T VALID WITH FIXES
  (F1 Fact Z only for μ ≥ 1; F2 one line in Lemma T0; cosmetic C1–C3); Prop C, Thm 4 VALID; explicit: proved count > m(m+1) for every n ∈ 28ℕ, n ≥ 2128;
  n = 2268: nonsingular harmonic with ≥ 1 287 577 > 1 287 091 = k²+k+1 nodal domains; NEW AFAWCT.
  **VERDICT (13:58 PT): VERIFIED Theorem 4 — c_N ≥ 1/4 + c_0(1/28) = 0.2510820723…; Leydold's 1993 thesis conjecture (Remark p. 66; nonsingular,
  even degree) DISPROVED for n ∈ 28ℕ, n ≥ 2128 → N089 PARTIAL (substantial)** (b222755f; problems.yaml, sheet, openness block, README updated).
  Paper drafted (14:41 PT; 22 pp.; md5 0f062806… / 48c6e199…; Thm 1.1, Cor 1.2 (liminf form), Cor 1.3 (n ≥ 2128; Leydold 1993 disproved), Thm 1.4,
  Prop 1.5; flagged: rewritten octagon proof §§5–7 and the 2128 argument unseen by verifiers; condition ratios checked in floating point (tightest
  0.992); Remark 8.2 code-only); commit 634bdbc9. Paper audit 1 (15:07 PT; AUDIT_paper_1.md): PASS WITH FIXES,
  4 required (state rigorous verification and ship a certifying script — its interval check confirms every condition; label Remark 8.2 numerical; one false
  sentence in the proof of Prop 7.5; undefined internal names in three proposition titles); all main results hold.
  Paper audit 2 (15:18 PT; AUDIT_paper_2.md): PASS WITH FIXES, 5 required (abstract's range of n; credit to Leydold for the band construction; one
  quotation label; Remark 8.2 numerical; an interval-verification statement in §9); all inequalities hold in interval arithmetic (tightest 0.99212).
  Revision 1 done (15:46 PT; md5 ce328ecf… / bb2f2701…; 22 pp.; 9 required + 15 optional; certify_intervals.py: 61 proof checks + 54 supplementary pass,
  output md5 90b7adff…; tightest ratio 0.99736 at (6188, 0.001), audit 2's (2268, 0.002) claim corrected; 17.7039… → 17.7038…); confirmation by auditor 1:
  FAIL (15:56 PT; the paper states c_N ≤ 0.69 / 0.691 − δ, but the known bound is 4/j₀,₁² − δ = 0.6916… − δ (Pleijel/Bérard–Meyer; tiny δ) — exact fixes
  at l. 46, 73, 897, 899; the catalog block and the N089 sheet corrected the same way); auditor 2: PASS (16:03 PT); revision 2 done (16:14 PT; md5
  e76c8c30… / a956cf46…; 22 pp.; the exact bound fix, Bérard–Meyer Thm II.7 cited, sign-preserving frac — certify output unchanged); confirmations:
  auditor 1 PASS (16:19 PT), auditor 2 PASS (16:20 PT) → **paper FINAL** (22 pp.; 82 final papers).
- barker-larman-planar (P137-Q5 / N116): the planar Barker–Larman problem. Constructor A done (12:54 PT; unaudited; commit f8c0757, md5 36d60ad3…):
  Thm A (first-variation kernel trivial for irrational / odd-denominator rotation numbers), Prop 2 (reproof of Barker–Larman Lemma 2: equal rotation
  numbers p/N, N even ≥ 4), Thm C (uniqueness near discs with q odd in finite-dimensional classes; ≤ 3 intersection components ⇒ K₁ = K₂), Prop 4
  (exact reduction ℓ_K = ℓ_{R_{π/2}K} ⇔ P(v+w) = P(v−w)), formal solution to all orders; NUMERICAL near-counterexample: convex K, R_{π/2}K with chord
  defect ≤ 2·10⁻¹³, bodies differing by up to 0.5. Missing: Lemma L* (an exact solution; one counterexample suffices). Phase 2 (constructor A resumed,
  computer-assisted Newton–Kantorovich or analytic Newton scheme; constructor_A_phase2.md; bc-ca9da313…), hostile audit incl. independent high-
  precision check of the near-counterexample (bc-a00223de…) running; blind level 1 (13:14 PT): Thm A, Prop 2, Thm C all VALID (unique ergodicity of
  σ² for irrational ρ; sign alternation; at least 4 intersection components; bonus: area-identity reproof of Barker–Larman Lemma 2). Hostile (13:35
  PT): no fatal error; near-counterexample confirmed at 40 digits; auditor's own pairs: (K, R_{π/2}K) differing by 0.78 with defect 3.6e−14, (K, −K)
  with 5e−15; Thm A(ii)–(iii), C(b)–(c), Props 3–6 new AFAWCT. **Interim verdict (13:36 PT): VERIFIED Thm A, Prop 2, Thm C(b)–(d) → N116 PARTIAL
  (modest)**; Props 3–6 hostile only; L* open (phase 2 running).
- bm-energy-real-variable (P038-Q2 / N151): real-variable proof of the Beurling–Malliavin energy theorem. Note-writer + constructor A (bc-ae712ec8…)
  hit its time limit at 14:00 PT without writing any file (only literature in /tmp/bmA); resumed the same agent at 14:02 PT with a checkpointed brief
  (NOTE.md within 20 min; constructor_A.md incrementally; full theorem or a clean new class beyond V_β, or a precise missing lemma; timeouts on commands).
  Done 15:12 PT: Theorem A (one-sided class V_β^→ ⊋ V_β gives full admissibility), Proposition B (the two-step method cannot prove the energy theorem),
  Theorem D (quantized test handles log-spike finite-energy weights), missing lemma (QN), Proposition F (a naive local (QN) is false); AUDIT.md created;
  hostile (15:52 PT): nothing invalid; Theorem A known in substance, Prop B NEW AFAWCT, Theorem 1′ known (Baranov–Havin 2006), Theorem D new (modest),
  §8 example wrong (fixed); blind level 1 (15:53 PT): H1 as posed INVALID (block-endpoint spikes), VALID with the endpoint condition = constructor's (A1);
  H2 VALID. **VERIFIED (15:55 PT): Proposition B (new), Theorem A (known in substance) → N151 PARTIAL (modest, negative)** (996efcd9; README 53
  repo partials); sheet synced (16:08 PT).
- Remaining never-attempted STILL OPEN problems (37, all rated low or unassessed): N010 N027 N029 N038 N041 N045 N050 N051 N053 N054 N062 N073
  N081 N086 N088 N091 N108 N109 N110 N112 N113 N114 N115 N118 N122 N155 N156 N160 N164 N169 N174 N183 N189 N190 N205 N213 N219. Candidates for
  later waves (precise, plausible partial results): N205, N139 (attempted? check), N189, N190, N109, N110, N174; plus constructor B passes on
  STILL OPEN problems with partial results.
- Recurring 90-minute checkpoint timer (subscription nazarov-checkpoint-90min): fetch, port the public README format, commit and push.
- New first passes (17:36 PT, 2026-12-09; never-attempted STILL OPEN problems; N174 skipped: two passes in conditional-gauge-proof, closed):
  - u-large-bessel (N139 = P014-Q1, is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β): note-writer + constructor A (bc-fb600b26…).
    Constructor A done (18:32 PT): (Q) not settled; lifting of U^∞ to bounded elements of a closed subspace + N140 inf-projection machinery (conditional on a
    moment bound that fails numerically); Bang route re-weighted (loss L(log L)^(1+η), anticipated by the source) and its O(log) limit; orthonormal L^p (p > 2)
    subclass (routine extension, probably folklore). **Coordinator: no substantive new result; no audits; N139 stays 'no progress'; target closed** (AUDIT.md).
  - one-sided-distribution-uncertainty (N130 = P004-Q6 / P005-Q6, f and f̂ small in distribution only on ℝ_−): note-writer + constructor A (bc-18f6c8c0…).
    Constructor A done (18:23 PT; unaudited): **Theorem M** — sharp one-sided Morgan theorem with ONE side in distribution (f pointwise or L¹-tail e^(−B|x|^p)
    on ℝ_−, |f̂| majorized in distribution by e^(−B′t^(p′)) on ℝ_−, B^(1/p)B′^(1/p′) > b₂(p) ⟹ f ≡ 0; Gaussian critical; roles exchangeable; proof: Jensen in a
    half-disc pulled back to the sector of opening π/p′ + layer-cake); C > 2π and K(p) ≥ b₂(p) necessary; degenerate cases; single-scale quantitative AB−;
    localized/finitely-many-centres versions; missing lemma (LOC). AUDIT.md + blind_statements_A.md written; hostile A (bc-0be89a39…) and blind A (bc-c89d15ca…) launched.
    Blind A done (19:14 PT): Theorem M proved with exactly b₂(p) (sharp, also at the threshold); R2–R4 proved; R5 (= Prop. 4.2) needs f₁, f₂ supported in ℝ₋;
    R6 (Ingham obstruction) false as written, true with c = (1/L)cot(π/(2L|J|)). Awaiting hostile A.
    Hostile A done (19:28 PT): VALID WITH FIXES, no fatal/serious; Theorem M re-derived incl. sharp b₂(p) (Morgan extremals p ≠ 2 checked); moderate: F1 (Prop. 4.2
    support hypothesis), F4 (Rem. 4.4 heuristic claims false), F6 (prior art Dzhrbashyan 1957 gives the non-sharp form), F7 (Ex. 3.3 closing paragraph).
    **VERIFIED → N130 PARTIAL (modest)** (19:31 PT; Theorem M with the sharp constant NEW AFAWCT); AUDIT.md verdict, NOTE status table, YAML, sheet, README updated;
    paper v1 writer (paper/one-sided-morgan-distribution) launched (bc-2d411767…).
    Paper v1 written (20:25 PT): 19 pp.; main.tex md5 c351c37e…, main.pdf e7927867…; coordinator rebuild clean; flagged: Havin–Jöricke / Levin not accessible;
    Dzhrbashyan's one-sided half-line (OCR (0,∞) vs hostile (−∞,0)); one-pass items; Rem. 5.2 (Demange) and Rem. 4.4 (log-integral form) writer-only; constants in
    Steps 4, 6; merged proof of Prop. 7.2; five items without DOI. Source + STATUS + code committed (PDF held back); two paper audits launched:
    auditor 1 bc-0404a16a…, auditor 2 bc-8dbd0c41… (AUDIT_paper_1.md / AUDIT_paper_2.md).
    Paper v1 audit 1 (21:27 PT): PASS WITH FIXES (12: Prop. 7.2 cites Thm 4.3 not M; Ex. 6.3 'consistent with'; [N93] line numbers; translation 'I have not
    been able to obtain'; [N92] announcement vs [N93] proofs; Dzhrbashyan's remark on (0,+∞), reflected; Demange answered (threshold examples of Thm 1.3 for
    1 < p < 2 meet his conditions at ab = sin(π/p)); §8 numerics (four items); three DOIs). Rulings: Demange stated neutrally, no novelty claim; state that
    Havin–Jöricke pp. 128–137 / Levin Lect. 24–25 were not consulted; F9 corrected numbers (no new program); software names kept. Awaiting audit 2.
    Paper v1 audit 2 (21:43 PT): PASS WITH FIXES (12, overlapping audit 1: translation; [N93] line numbers; Cor. 4.8–4.9 hostile-only marker; Demange settled;
    Ex. 6.3 setting; Prop. 7.2 cites Thm 4.3; r2_extremal not converged for q < 2 (471.506, 31.739, range [−5.29, −0.28] at four points); BD vol. 57; DOIs;
    §8 item 8 provenance). Rulings: neutral wording for the one-sided theorem's attribution (S10 + note S4); no novelty claim for the threshold examples;
    copy audit 2's a1_threshold scripts into code/ and quote accurate values (supersedes audit 1's F9 variant); software names kept. Revision 1 by the writer.
    Revision 1 done (22:09 PT): all 24 required fixes merged; 20 pp. (from 19), clean; main.tex e9de86bb…, main.pdf c8cdcbd8…; audit 2's two threshold scripts copied
    into code/. Source + STATUS + code committed (PDF held back). Confirmation requests sent to both auditors.
    Audit 2 confirmation of revision 1 (22:26 PT): FAIL on three text replacements only (r2 non-convergence range: q = 1.25, |x| ≥ 1 and q = 1.5, |x| ≥ 1.5,
    at lines 654 and 689; Demange page range line 171). Revision 2 after audit 1's confirmation.
    Audit 1 confirmation of revision 1 (22:28 PT): FAIL on the same r2 range (F13). Revision 2 (22:28 PT, coordinator, three replacements); 20 pp. clean;
    main.tex bfd7969f…, main.pdf 0fc7e21a…. Confirmation requests sent to both.
    Audit 1 confirmation of revision 2 (22:30 PT): PASS. Awaiting audit 2's.
    Audit 2 confirmation of revision 2 (22:31 PT): PASS → **PAPER FINAL (Paper 96, 20 pp.; md5 bfd7969f… / 0fc7e21a…)**; main.pdf committed; sheet and README updated.

## Twenty-second wave: second passes (launched 2026-12-08 11:58 PT; ~3 h; ranked list `targets/SECOND_PASS_CANDIDATES.md`, all STILL OPEN)
- mini-observations / N146: the |E|^{c+ε} sublevel bound of Borichev–Nazarov–Sodin via equal-mass atomisation + BNS comparison lemma;
  constructor B done (12:27 PT; unaudited; commit d81ee89, md5 fef02414…): Thm 1 the |E|^{c+ε} bound (degree-free BNS lemmas re-proved;
  atomisation + descent); Thm 2 s_0 must depend on δ_0; Thm 3 the log-corrected form κ|E|^c(log(e/|E|))^{c−1} is false (endpoint atom; loss
  exponent doubled). Open: whether κ|E|^c(log(e/|E|))^{−2(1−c)} is sharp. Hostile (12:59 PT): VALID WITH FIXES, no gap; Thm 1 NEW AFAWCT (BNS only
  conjectured it); Thm 2 new, elementary; Thm 3's measure is the classical incomplete-polynomial extremal measure (Mhaskar–Saff 1985; Saff–Varga
  1979), its use new; cite Erdélyi–Li–Saff 1994, Brudnyi 1999. Blind level 1 (13:03 PT): H1–H3 VALID (H1 by a different route, no atomisation),
  and the blind proved the stronger Theorem S: |F| ≥ κ_2|E|^c(log(1/|E|))^{−2(1−c)}, κ_2 = 4^{−c}e^{−2/δ_0}/32 — with Thm 3 this would be the sharp
  order. **VERIFIED Thm 1–3 → N146 SOLVED (progress full)** (13:04 PT; mini-observations AUDIT.md). Theorem S (one proof): hostile
  (audit_hostile_N146_S.md; 13:28 PT: Lemma 1.2 and Theorem S VALID; sharpness VALID WITH FIXES — at every fixed δ the endpoint example gives
  |F|/φ(|E|) → (2δ/e)^{2(1−c)}; upper constant depends on δ; new AFAWCT; the auditor sketches a uniform-in-δ Theorem S′, unaudited) and
  independent blind level 1 (13:42 PT): S1 and S2 VALID (circle means + Cartan + dyadic stopping; explicit constants). **Theorem S VERIFIED
  (13:43 PT): sharp order |E|^c(log 1/|E|)^{−2(1−c)}.** Paper drafted (14:43 PT; standalone, paper/sublevel-logarithmic-potentials; 12 pp.; md5
  1707fb6e… / bfc007c3…; flagged: Lemma 2.4 (writer's replacement for the capacity bound), the Thm 1.1(b) constant, Remarks 6.1–6.2 sketches,
  Ransford theorem numbers); problems.yaml gets an optional `paper` field (N146 → sublevel-logarithmic-potentials; build_index/report/combined honour
  it); commit 44485466; paper audit 2 (15:12 PT): PASS WITH FIXES, 2 wording (Remark 6.2 a sketch; "for ε < 1−c" in the abstract's δ₀
  claim); Lemma 2.4 and the Thm 1.1(b) constant re-derived independently. Paper audit 1 (15:24 PT): PASS WITH FIXES, 1 required (Remark 6.2 a sketch);
  Ransford numbers via secondary citations (book inaccessible); 9 optional. Revision 1 done (15:45 PT; md5 c20309c0… / 546ed67c…; 12 pp.;
  Ransford Thm 3.1.2 verified, the other four by section); confirmations: auditor 2 PASS (15:51 PT), auditor 1 PASS (15:56 PT) → **paper FINAL**
  (12 pp.; 81 final papers).
- gradient-curve-tail / N064: Lemma RS (robust spiral) ⇒ Λ(R) ≤ CR^{3/2}(log R)^{1/4}; constructor B done (12:48 PT; unaudited; commit 290a911,
  md5 4a2c83a4…): A's Lemma RS is FALSE as stated (cut-off end gives a fixed tangential error while v → 0); corrected Theorem RS′ proved (s_a = 2g,
  no taper, η = L^{−2}, L ≥ 10¹²); Cor 5.3′: Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ 5·10¹¹ (chain uses A's Lemma 5.1 + Prop 5.2, hostile-audited
  but never blind-reconstructed). Hostile B (13:25 PT): VALID WITH FIXES (minor): RS′, Lemma C (40 digits), Prop A, Lemma P, Lemma 7.1 VALID;
  Cor 5.3′ valid (one rounding step fixed; constants 25.44 and 26 stand); A's Lemma 5.1 and Prop 5.2 re-derived VALID; Remark 6.1 'A's RS is false'
  proved only for the untapered amplitude (for A's taper heuristic) — reword. Novelty: RS′ and Cor 5.3′ NEW AFAWCT (71 NSV citers screened).
  Blind B level 1 (13:33 PT): H1–H4 all VALID (incl. A's Lemma 5.1, Prop 5.2; own cost bound giving 25.435 < 26). **VERIFIED (second pass;
  13:34 PT): RS′ and Λ(R) ≤ 26R^{3/2}(log R)^{1/4}. N064 stays PARTIAL (stronger).** Paper v2 drafted (14:47 PT; 23 pp., v1 13 pp.; md5 1d483bff… /
  d0a00d64…; commit 59151efa; Theorem D in a new Section 6; flagged: Lemma 6.8, Remark 6.12 (0.52 vs audited 1.79), Lemmas 6.4, 6.5(c), 6.9, Section 8's
  α ≤ 1 heuristic); v2 paper audit 1 (15:14 PT; AUDIT_paper_1_v2.md): PASS WITH FIXES, 1 required (l. 596:
  X points "out of" the strip, not "into"); Remark 6.12's 0.52 holds rigorously; 6 optional.
  v2 paper audit 2 (15:18 PT; AUDIT_paper_2_v2.md): PASS WITH FIXES, 3 required (l. 596 "out of"; two code docstrings cite Section 6, now 7;
  check_spiral.py line 222 prints 1.025731, should be 1.025732); no mathematical error. v2 revision 1 done (15:38 PT; md5 e20ec8df… / dca6fb2e…;
  23 pp.); confirmations: v2 auditor 1 PASS (15:47 PT), v2 auditor 2 PASS (15:49 PT) → **paper v2 FINAL** (23 pp.).
- gef-deviations / N078: sharp log-asymptotics of huge deviations at polynomial scales t = r^β, β > 2 (lower bound by re-centred overcrowding);
  constructor B done (12:25 PT; unaudited; commit ab95bb4, md5 090cfd3f…): Thm B1 (uniform in r ≥ 1 as λ/r² → ∞, continuous h), Thm B4 (rate
  log log Q/log Q), Cor B2 (the target), Cor B3 (t = cr³: (c²/2M²) log c as c → ∞); Lemma U (overcrowding upper bound proved from scratch;
  Krishnapur's arXiv text omits it), Lemma R (Rouché lower bound). Blind B level 1 (12:43 PT): H1–H3 all VALID (own uniform overcrowding bound via
  Hermite interpolation; re-centred Rouché; H3 via the first pass's lattice-cell bound). Hostile B (12:52 PT): VALID WITH FIXES (B3 small-c
  positivity only for h ∈ C²_0); novelty: B1, B4, Lemma U new AFAWCT; B2 upper half and h ≥ 0 case from Krishnapur; B3 large c from Ghosh–Nishry.
  **VERIFIED (second pass; 12:56 PT): B1, B2, B3; B4 hostile only. N078 stays PARTIAL (stronger).** problems.yaml updated. Paper version 2
  v2 done (13:46 PT; 25 pp.; md5 651452d6… / 265c3497…; commit 8d2fbc65; new §6, numerics to Appendix A; title and Problems 7.1, 7.2 unchanged, so the
  companion tsirelson-moderate citations stay valid); v2 paper audit 1 (bc-235a83f6…) running. v2 paper audit 2 (14:15 PT; AUDIT_paper_2_v2.md,
  md5 59be24d6…): PASS, 0 required fixes (Section 6 re-derived independently, 12 exact-quantity checks; 2 optional notes).
  v2 paper audit 1 (14:20 PT; AUDIT_paper_1_v2.md, md5 8284e576…): PASS, 0 required fixes (5 optional). **Paper v2 FINAL** (14:20 PT; 25 pp.;
  8d2fbc65; optional suggestions not applied).
- smooth-backward-uniqueness / N181: Theorem A and Corollary B for quasi-analytic Denjoy–Carleman nonlinearities; constructor B done (12:36 PT;
  unaudited; commit 4415d4b, md5 a45e60b8…): Lemma W (weighted Faà di Bruno), Thm A_M (time regularity for M_l/l! log-convex, no quasi-analyticity;
  Gevrey bonus), Cor B_M/B′_M/C_M (backward uniqueness for quasi-analytic such M; half-line Denjoy–Carleman identity theorem via Rudin 19.11);
  classes covered (Denjoy's l!∏log_i^l, l!(log l)^l, dominated; Rainer–Schindl); limitation example M♯; plain log-convex case [failed].
  Blind B level 1 (12:58 PT): H1–H3 all VALID (H1 with Q = 40 + 6400ζ²K²M₂(ε/ρ)²(1+C/ρ)²; H2 via t = e^s and Rudin 19.11 on ℝ; H3 needs the
  rescaling M_l/M_1^l). Hostile B (13:12 PT): VALID WITH FIXES (wording/attribution); Thm A_M, Cor B_M, Lemma W, Lemma 6.4 new AFAWCT.
  **VERIFIED (second pass; 13:12 PT): Thm A_M, Cor B_M, example class. N181 stays PARTIAL (stronger).** Paper v2 drafted (14:13 PT; 26 pp., v1 16 pp.;
  md5 c6982b9c… / c382699e…; commit c4d1b191; new §1.3 and Section 7; flagged: Q_M exponent in Lemma 7.2(b), the t = e^s proof, the Bang example,
  hostile-only items, Remark 7.20, Denjoy pages, Rudin locators); paper audit v2 1 (14:56 PT; AUDIT_paper_1_v2.md): PASS WITH FIXES, 3 required
  (wording: Remark 3.4's open question fails trivially for M_l = (l!)^{1/2}; Theorem A_M applies to M♯ after domination; the use of strong
  log-convexity misdescribed in one sentence); v2 revision 1 done (15:08 PT; md5 357506b7… / 13b6e42e…; 26 pp.; R1–R3 verbatim; optional audit 1 O1–O3,
  audit 2 O2, O4, O6); confirmations: v2 auditor 1 PASS, v2 auditor 2 PASS (15:15 PT) → **paper v2 FINAL** (26 pp.); paper audit v2 2 (14:45 PT;
  AUDIT_paper_2_v2.md): PASS, 0 required fixes, 6 optional (every new result of §1.3 and Section 7 re-derived; 98 numerical checks).
- lpp-weights / N211: Lemma (M) (linearly many turns) under heavy lower tails; constructor B done (13:09 PT; unaudited; commit c45cae75, md5
  56aec431…): Thm 5.1 = Lemma (M), Thm 6.1 = (M′) under (H) (E e^{t₀ω⁺} < ∞, E ω⁻ < ∞, non-degenerate; atomicity not needed) via zigzag detour
  families over chords of the step profile (disjoint mod 3, ≥ c(β)n long chords, each family loses with probability ≤ e⁻¹ given the weights on π);
  Cor 7.1: Question q:lower answered POSITIVELY (via the paper's Remark rem:reduction, re-checked); Cor 7.2 dichotomy without lower exponential
  moment. Hostile B (13:38 PT): overall VALID (five cosmetic wording fixes; chord lemmas machine-checked, mod-3 needed; per-path rate fixed before κ;
  Remark rem:reduction checked line by line); NEW AFAWCT; for integrable purely atomic laws (T1) ⇔ (T2) ⇔ E e^{tω⁺} < ∞; open: E ω⁻ = ∞ and mixed
  laws. Blind B level 1 (13:39 PT): H1–H3 VALID (independent route: excursions at heights in 4ℤ, max-of-two detours, weak law, laminar bound).
  **VERIFIED (second pass; 13:40 PT) → N211 SOLVED** (for purely atomic integrable laws: (T1) ⇔ (T2) ⇔ E e^{tω⁺} < ∞; not covered: E ω⁻ = ∞, mixed
  laws). Recorded 13:40 PT (29a7028); README: 40 solved in repo. Paper v2 drafted (14:27 PT; 29 pp., v1 21 pp.; md5 3161a089… / d6f6046e…;
  commit 195c487c; Theorem 1.1 = iff exponential upper tail; Theorem C; Section 9 = (M), (M′); flagged: Remark 7.2(a) without moment assumption,
  7.2(b), Section 9 write-up, Remark 9.14 sketch, Nakajima/novelty wording, Table 4); v2 paper audit 2 (15:00 PT; AUDIT_paper_2_v2.md): PASS WITH
  FIXES, 2 required (abstract's "Conversely" sentence must restore "E|ω₀| < ∞ and"; Remark 9.14 labelled a sketch); v2 revision 1 done (15:14 PT;
  md5 39ba4b9f… / 8fff42de…; 29 pp.; R1, R2 verbatim; code reproduced); confirmations: v2 auditor 2 PASS (15:23 PT), v2 auditor 1 PASS (15:27 PT)
  → **paper v2 FINAL** (29 pp.); v2 paper audit 1
  (14:56 PT; AUDIT_paper_1_v2.md): PASS, 0 required fixes (4 optional; Table 4's 60 entries reproduced).
- Tier B launched 13:10 PT (~3 h, all STILL OPEN): N231 natural uniformly bounded version (constructor_B_N231.md; bc-fe5374ab…; done 13:44 PT, commit
  80a14858: ANSWER YES — Thm 1 boundary spectra a.e. in one countable set (squares + fibrewise F. and M. Riesz), Thm A (AP at every z ∈ 𝔻), Thm A′/B
  (log⁺ majorant suffices and is sharp on the Orlicz scale), Cor C (bounded Weyl/Besicovitch versions); hostile (audit_hostile_N231.md; bc-61f8c386…)
  and blind level 1 (blind_reconstruction_N231.md; bc-2e8d7228…; 14:51 PT: H1–H3 VALID); hostile 14:20 PT: VALID WITH FIXES. **VERIFIED (14:52 PT):
  Theorems A, A′, B, C, Cor C → N231 SOLVED** (standalone paper drafted 15:39 PT: paper/almost-periodic-centre, 15 pp., md5 a2ca6507… / 27c3f094…;
  Theorem A stated for H^∞ and a.e. ζ (more general than the constructor's — auditors to check coverage); flagged: second proof of R, the A′ proof,
  the Nevanlinna example blind-only; commit 62ed83a7; paper audit 2 (16:05 PT): PASS WITH FIXES, 1 required (stale theorem numbers in code/checks.py
  and its output; main.tex unchanged), both proofs of R correct, 8 optional; revision 1 done (16:21 PT; md5 12a44649… / 7a1818b8…; 16 pp.); confirmation by
  auditor 1: PASS (16:27 PT), auditor 2: PASS (16:28 PT) → **paper FINAL** (16 pp.; 83 final papers); mini-observations version 2 (correction pointing to it;
  bc-6c763851…; done 16:47 PT, commit 2c47f48b, 9 pp., md5 3adcb650… / 35860e04…; §4 cites [AP], §2 cites [SLP]; one wording change in §2) — correction
  audit 1: PASS (17:00 PT, no fixes); audit 2: PASS (17:03 PT, no fixes) → **mini-observations version 2 FINAL**; paper audit 1
  (16:04 PT): PASS WITH FIXES, 1 required
  (one sentence after Question 3 uses Theorem A(b), which gives only Bochner almost periodicity — replacement from the proof of A(a)); Theorem A proved in
  its full stated scope (H^∞, a.e. ζ, every z); mini-observations paper needs a correction after the paper is final));
  N123 Problem local
  (flotation-homothety constructor_B.md; bc-69661e7b…; done 13:50 PT: Theorem B — Problem local answered POSITIVELY with m = 9, ε = 1/25, absolute γ
  (normalised threshold 2·10⁻⁶); corollaries C1 (C^{9,α} classes) and C2 (uniform neighbourhood on [D_0, ½)); m = 2 open; commit 9e47c29f; hostile B
  (14:23 PT): VALID WITH FIXES (F1: range of B(b) should read D ∈ (23/50, ½), matching ε = 1/25; F2–F4 minor), all new AFAWCT; blind B level 1
  (14:51 PT): H1, H2 VALID (different route; m = 5). **VERIFIED (14:52 PT): Theorem B, (C1), (C2) → N123 PARTIAL (stronger)**; paper v2 drafted
  (15:28 PT; 22 pp.; md5 75b71810… / 2fee416f…; commit c2d59a59; Thm 1.5, Cor 1.6, 1.7; flagged: §§5.2–5.9 rewrite, 1.5(a) constants and Cor 1.6
  hostile-only, Remark 6.5 (m = 5) single-source, unread 2026 survey); v2 paper audit 1 (15:49 PT): PASS WITH
  FIXES, 1 required (§6.5: the proof also closes at M = 8, so "m < 9" → "m < 8" at l. 914, 920, 930); the survey is not yet released (due April 2027);
  v2 paper audit 2 (15:56 PT): PASS WITH FIXES, the same single fix (exact texts); v2 revision 1 done (16:12 PT; md5 1b12e5b8… / b735ff40…; 22 pp.;
  results also hold in C⁸, "m < 8"); confirmations: v2 auditor 2 PASS (16:16 PT), v2 auditor 1 PASS (16:17 PT) → **paper v2 FINAL** (22 pp.);
  sheets synced);
  N068 configuration Θ (skeleton-topology constructor_B.md; bc-c7aee015…; done 14:20 PT: Θ certified to occur with positive probability, computer-assisted
  (Arb, degree-199 real polynomial; answers [Iva1, Q12.4] negatively; NSV Q12.5 open); hostile B (15:06 PT): VALID WITH FIXES, certification
  trustworthy (code fixes: w(s₂) from Arb, P₁ in the distance check, exact box_in_disk); independent re-certification (15:16 PT): VALID (own disk
  arithmetic + mpmath.iv, flow-box chains, winding numbers). **VERIFIED (15:17 PT): Theorem B, Corollary B → N068 PARTIAL (stronger)**; paper v2 drafted
  (16:06 PT; 33 pp.; md5 322fe5a9… / f34ca6d6…; commit 9ef40f45; Thm 1.11, Cor 1.12; certification rerun CERTIFIED ~67 s; flagged: Step 4 by monotonicity,
  three float checks with margins, new 2- and 5-edge faces claim, Neumaier year); v2 paper audit 1 (16:43 PT): PASS WITH FIXES, 2 required (drop the
  "no zero in the tubes" hypothesis of Lemma 8.7; exact (C6) test, given and rerun; certificate CERTIFIED, five broken copies fail); v2 revision 1
  done (17:16 PT; md5 dfc8bf41… / 966be0d2…; 33 pp.; exact (C4)–(C6); CERTIFIED in 76 s); confirmations: v2 auditor 2 PASS (17:24 PT), v2 auditor 1
  PASS (17:28 PT) → **paper v2 FINAL** (33 pp.); v2 paper audit 2
  (16:32 PT):
  PASS WITH FIXES, 4 required (R1: Step 1 wrongly says the tubes contain no zero of g — drop that hypothesis from Lemma 8.7; R2–R4: make the float checks
  (C4)–(C6) exact; the auditor's exact rechecks agree); sheet synced); N210 (NM)
  (saw-maximal-paths constructor_C.md; bc-3bc2e83c…; done 15:18 PT: (NM) open; proved counting reductions, Theorem 5.3 (staircase obstruction),
  (NM) for tight regions conditional on AvgFlex; hostile C (15:51 PT): VALID WITH FIXES — 2.1–2.2 and 5.3 known in substance, 3.2/3.4–3.5 new
  (elementary); the staircase region has a unique Hamiltonian path, so δ ≤ ln(1/q) is forced in (Fat), (NM), AvgFlex; blind C (15:56 PT): Lemma 2.1
  VALID (known), Theorem 5.3 posed on a different statement (inconclusive). Verdict (15:59 PT): no new verified result; N210 stays PARTIAL). Launched 14:35 PT (checkpoint): N069 Statement B on a subregion of Ω / certified barrier
  (sphere-skeletons constructor_C.md; bc-6e5ace54…); N080 Problem DL (rademacher-exponent constructor_B.md; bc-51bfe3e7…; done 15:26 PT: Theorem B
  κ* ≤ 3 (DL up to a log log factor; Lemma B1: losses ∝ μ(E)); exponent 2 for coarse sets and for (sign event) × G; blind B (15:49 PT): H1, H2 VALID
  (b a small random constant; max{1, log log}); hostile B (15:56 PT): VALID WITH FIXES, new AFAWCT, answers paper Problem 8.1. **VERIFIED (15:58 PT):
  Theorem B (κ* ≤ 3), Lemma B1, Theorem B4 → N080 PARTIAL (stronger): 2 ≤ κ* ≤ 3**; paper v2 drafted (16:39 PT; 25 pp.; md5 2fa93214… / 8262ebf0…;
  commit 6a96aff8; flagged: writer's write-ups of Lemma 4.6, Cor 8.6, Remark 8.2(a); Remarks 8.9, 9.3(c) single-verifier; constants); v2 paper audit 2
  (17:13 PT): PASS WITH FIXES, 2 required (Remark 8.2(a) needs an odd-N example; limit the "power below 3 requires…" sentence); v2 revision 1
  done (17:25 PT; md5 c2fb6b8d… / a88c8d66…; 25 pp.; odd-N example checked for 2 ≤ N ≤ 200; §10 sentence merged); confirmations: v2 auditor 1 PASS
  (17:29 PT), v2 auditor 2 PASS (17:33 PT) → **paper v2 FINAL** (25 pp.; N080 sheet's Paper line synced: version 2, 25 pp., final);
  v2 paper audit 1 (17:02 PT): PASS WITH FIXES, 1 required (l. 1089: a heuristic after Problem 10.1 stated as fact → "within the
  spreading schemes of this paper"); κ* ≤ 3 and constants check; sheet synced (16:08 PT)).
- Problem-sheet sync for N078 (second pass), N082, N089, N099, N146 (solved), N187: bc-f3de021a… done (15ba3de0); N089 re-synced for Theorem 4 by the coordinator (13:58 PT).

- Checkpoint 14:32 PT: no external commits; README intro and disks already ours; a runaway sed (13 GB, a paper auditor's word-diff of a PDF) killed
  to protect memory; tier-B queue launched (N069, N080).

- barker-larman-planar (N116) phase 2 (14:51 PT): Lemma L* NOT proved; Theorem 3 (rigorous ε-counterexamples, defect ≤ 2.44·10⁻⁹⁰ at δ = 0.08, gap ≥ 0.1599;
  five more δ), Prop 11 (compactness reduction), §3 (standard CAP impossible); commit ca0f9d46; hostile (15:31 PT): Theorem 3 VALID (certification
  trustworthy), Prop 11 VALID (routine), §3 VALID WITH FIXES (narrower than stated); independent re-certification (15:32 PT): M256 body VALID with
  2.73·10⁻⁹¹ (the brief had named the M128 file by mistake; that body certified at 3.763·10⁻⁵⁸, consistent with Theorem 2). **VERIFIED (15:33 PT):
  Theorems 2, 3 (rigorous ε-counterexamples) → N116 PARTIAL (modest), record upgraded**; sheet synced (15:47 PT; it still said "No progress yet" —
  the first-pass result had never reached it; now 6 pp.).
  Paper drafted (16:52 PT; paper/barker-larman-planar; 14 pp.; md5 223c8504… / f9ac0ddb…; Theorems A–D, Corollary E (weak stability; new); all 12
  certificates rerun in 3 min, identical; flagged: hostile-only (†) items, a remark after Prop 7.1, Lemma 6.2 write-up, independent check only δ = 0.08,
  Barker–Larman 2001 not read in full); commit 85bca35a; paper audit 2 (17:26 PT): PASS WITH FIXES, 4 required (abstract wording; credit to
  Barker–Larman 2001 in §1.5; a missing (†) label after Prop 7.1; an overclaim about L*₁ in §7); certificates and the independent check reproduce,
  130–160-digit evaluations below every bound; revision 1 done (17:50 PT; md5 cdf6d9ce… / 805227a8…; 14 pp.; audit 1 Fixes 1–2, audit 2 H1–H4;
  [BL01] credits now by theorem number, checked against the full text); confirmations: paper auditor 2 PASS (17:56 PT; [BL01] numbers match its full text, `code/` MD5SUMS 49/49, clean 14-page build;
  optional: "for ε ≤ e^{−1}" at l. 167, not applied), paper auditor 1 PASS (18:00 PT; [BL01] numbers checked against the full text) → **paper FINAL** (14 pp.; 85 final papers); paper audit 1 (17:26 PT): PASS WITH FIXES, 2 required
  (Remark 7.2's last sentence contradicts the paragraph after Prop 7.1; the C. A. Rogers credit and the "Lemma 2" label are not in the cited summaries);
  proofs hold, certificates reproduce.

- Sheet consistency (15:50 PT): N064's sheet still showed only the first pass and had no Paper line; sync of N064, N181, N211 sheets against problems.yaml
  and the second-pass verdicts launched (bc-2c9744b2…); done 16:11 PT — all three were behind and are updated (N064 lower bound and window; N181 A_M,
  B_M; N211 solved); N078 sheet's paper line updated to version 2 final.

- Checkpoint 16:02 PT: no external commits; uncommitted files all belong to running agents. N191 constructor B intentionally unaudited (no status
  change). New launches: N116 paper writer (paper/barker-larman-planar; bc-ae248ec0…) and N089 constructor B (better constant via other order ratios /
  three scales; bc-cc8c2def…). Never-attempted STILL OPEN problems remain rated low (N053 medium per the catalog; N056 had an unaudited first pass).

- N069 constructor C (16:03 PT): B on 2514 certified boxes (~78% of Ω) and near the ideal point; fold unreachable by finite barriers; B and Conjecture C open;
  not audited (attack record).

- N089 constructor B (16:51 PT): best ratio 13, c₀(1/26) = 0.0010859513 (+3.9·10⁻⁶ over ratio 28; new odd-ratio cap step); three scales ≈ +10⁻⁸. Not audited
  (gain too small); recorded as attack record — the two-scale method is essentially exhausted.

- Checkpoint 17:32 PT: no external commits; uncommitted files belong to running agents. Dry runs: build_report.py → 237 problems, 94 with results
  (41 solved, 53 partial), 84 final papers (restored the committed REPORT.md draft); build_combined.py → /tmp/paper_test.pdf, 3-page cover + 84 papers,
  1496 pp., 27.6 MB, 25 s. FINAL-BUILD NOTE: update build_report.py's intro ("72-hour … December 6–8") to December 6–11 before the Dec 11 build.
  Launched: N123 constructor C (rigorous m = 5 via the blind route; try lower m; bc-f891caa3…) and a sheet-consistency QA over all verified problems
  (bc-9433a7f1…; mechanical fixes only, NEEDS SYNC list in /tmp/QA_sheets.md). QA done 17:44 PT: 95 sheets checked, 76 edited (page counts/format;
  stale "in preparation" removed in N032, N068, N078, N080, N116, N165, N216, N223, N231; N146 Theorem S marked verified; header labels N018, N023, N076,
  N120, N124, N131, N179, N217; N178/N179 Paper lines). NEEDS SYNC resolved in problems.yaml: N064/N068/N181/N211 "version 2 in preparation" → final;
  N116 "at least four" → "at least N (so at least four)" (as in the audited paper); N179 keeps "disproved" for its main question (a) but now says part (b)
  overlaps N178 and remains open.

- 17:47 PT: new first pass on N053 (P094-Q1, STILL OPEN, catalog tractability medium; AD-regular purely unrectifiable measure with bounded z̄/z²
  singular integral; target targets/ad-regular-zbar-kernel; bc-0246c7c5…). N056 stays paused (first-pass decision: nothing worth auditing).
- ad-regular-zbar-kernel (P094-Q1 / N053): first pass done (18:23 PT; unaudited): not solved. Claims: complex permutation identity
  p_K = −(c²/2)(1+8cosA cosB cosC) (sign-changing); Melnikov–Verdera identity for K; SSC self-similar: bounded ⟺ energy per scale J₀ = 0, for
  rotation-free maps ⟺ all CM fixed-point integrals vanish (converse via Livšic, new); reflectionless line arrangements = one line or three
  equal-weight directions at 60°; four-corner set unbounded (certified CM integral −0.002604(1+i) ± 1.1e−5); uniform ellipses reflectionless for
  k_t iff t = −3/4 − q/4 ∈ (−1,−1/2) (side result; source asks nothing about other t); J_K/J_C ≥ 0.0027 on tested untwisted families. Missing
  lemmas: ML− (AD-regular K-reflectionless ⇒ line or 60° three-line star), ML+ (non-collinear SSC IFS with J₀ = 0). No claim answers Q1 or a
  sub-case → not audited. Constructor B launched (18:29 PT; bc-943a8eab…): no-go theorem for self-similar candidates (rotation-free first;
  sector sign of K on openings ≤ π/3 at hull vertices + refined argument for fatter hulls) and a numerical search of π/3-twisted IFS.
  Constructor B done (19:43 PT; unaudited; constructor_B.md v3): **Theorem B / B∞** — T_K unbounded on every AD-regular measure on a non-collinear
  SSC self-similar 1-set (Σ r_j = 1), for any similarities (homotheties, finite or irrational rotations, reflections); finite groups via a CM word
  with L_w ∈ (2π/3)ℤ and Φ(w) ≠ 0 (cone measures, bianalytic continuation, ∂²_z̄K = −π∂_zδ₀); infinite groups via a twisted Livšic step;
  Corollary 6.4: every non-zero kernel in span{K, K̄, 1/z, 1/z̄} (all k_t, incl. Huovinen's t = −1 ⇒ his set is not SSC self-similar; it uses
  super-fast varying subdivisions) unbounded on the class; twisted numerics min J_K/J_C = 0.0147. Gap: OSC with touching cells; non-self-similar
  sets (the question). Hostile audit B (bc-4c6e33d4…) and blind reconstruction B (bc-236a4bbf…; blind_statements_B.md) launched 19:45 PT.
  Hostile B (20:23 PT; audit_hostile_B.md): no fatal/serious; Theorems B, B∞, Corollaries B′, 6.4, Props 5.1, 6.1 (⇒), 6.3 VALID; numerics
  reproduce (~10⁻¹⁰). Huovinen check: his set is not self-similar for any similarity IFS (o(r)-flat along a sequence of scales at every point);
  freezing m_n = m gives SSC sets where his kernel is unbounded — consistent. Minor: Huovinen proves L² only on a subset (fix the 'from B′'
  wording); novelty overstated for k_t outside the open window; cite David (2001).
  Blind B (21:16 PT; blind_reconstruction_B.md): S1 (sector criterion) proved (CM + Cotlar, and an own proof allowing rotations/reflections); S5
  (Huovinen's set not SSC self-similar) proved; S2 FAILED in general (proved for hull angle ≤ π/3; computer-assisted for the four-corner and
  hexagonal sets; stalls at 'the fixed-point field is not a coboundary'; notes that citing CM with rotations/reflections exceeds its
  hypotheses); S3, S4 failed in general (S4 for rotation-free k_t with t ∉ (−1, 0)). Nothing believed false. → Theorems B, B∞, Cor 6.4 NOT YET
  VERIFIED. Blind B level 2 launched (21:16 PT; bc-593b9bae…; blind_statements_B2.md = the lemma chain L1–L6 for Theorem B, M1–M4 for B∞).
  Blind B level 2 (21:47 PT; blind_reconstruction_B2.md): LEVEL 3 — L1–L6, Theorem B, Corollary B′ (two hints repaired: vector-valued kernel
  over the group for non-isometric transport; support-rigidity Lemma R instead of Weyl for real kernels), M1–M4 (Theorem B∞, rotation averaging,
  all kernels of the span) all proved; nothing false. **VERIFIED → N053 PARTIAL (modest): no SSC self-similar example, for z̄/z² and every
  non-zero kernel in span{K, K̄, 1/z, 1/z̄} (all k_t)** (AUDIT.md created; problems.yaml, sheet, NOTE updated; README rebuilt; recorded
  21:47 PT, f4a0da0; 54 repo partials). Paper writer launched (21:48 PT; paper/ad-regular-zbar-kernel; bc-b44434b0…).
  Paper drafted (22:32 PT; "Singular integrals with kernel z̄/z² on self-similar sets", 17 pp.; md5 b8aa2ceb… / 4447563b…; clean build;
  flagged: Huovinen 2001, David 2001, Jaye–Merchán described from the hostile audit only; book theorem numbers (Hurewicz–Wallman, Mattila)
  unchecked; Remark 2.6, the remark after Prop C and the separation details in Prop D unaudited additions; numerics exclude rounding);
  committed (new paper, draft PDF included); paper audits launched (auditor 1 bc-898131c1…, auditor 2 bc-b46518ec…).
  Paper audit 2 (23:01 PT; AUDIT_paper_2.md): PASS WITH FIXES, 4 required — Lemma 2.12's inclusion false (four-corner counterexample;
  constant 2c₀/δ₁, also Lemma 3.1, Remark 6.4); numerical labels (§1.3, remark after Prop C); credit: Huovinen's thesis + Mattila + a zero–one
  law already give a.e. failure of principal values for every G, so Theorem A's p.v. clause is not new and §11 item 3 is not open; CU15 and
  JM21 descriptions wrong; verification paragraph overstates the first blind stage. Theorems A, B, Props C, D correct.
  Paper audit 1 (23:08 PT; AUDIT_paper_1.md): PASS WITH FIXES, no mathematical error; F1 Lemma 4.1(d) 'finitely many Y_m' only for m < 0;
  F2 numerical labels; F3 Jaye–Merchán's principal-value theorem applies to these sets (cite Adv. Math. 400 (2022)); F4 Chousionis–Urbański
  also prove a.e. p.v. divergence under a stronger separation condition; F5 credit both in Theorem A's novelty clause.
  Revision 1 done (23:19 PT; 18 pp.; md5 c105cadb… / 686572e4…; all required fixes of both audits, merged where they overlap; deviations in
  REVISIONS.md: Ψ^K_j instead of F^K_j in §11 item 3 (F undefined for reflection letters); verification paragraph made more precise);
  confirmations of revision 1: paper auditor 2 PASS; paper auditor 1 FAIL (23:32 PT; C1: §1.2 l. 93, 95 claim rectifiability for every measure
  of linear growth — false, area measure on a square). Revision 2 by the coordinator (C1 verbatim + optional CMT20 sentence; md5 7b87984e… /
  748522c7…; 18 pp., clean); confirmations of revision 2: paper auditor 1 PASS, paper auditor 2 PASS (23:36 PT) → **paper FINAL** (18 pp.;
  86 final papers; sheet synced).
- rademacher-exponent (N080) third pass launched (18:30 PT; constructor C = resumed constructor B, bc-51bfe3e7…): Problem DL (remove the
  log log ⇒ (DI₃)), multi-scale spreading steps to go below 3, or a rigorous lower bound κ* > 2; else the precise missing lemma.
  Done (18:59 PT; unaudited): DL NOT solved; κ* ∈ [2,3] unchanged. **Theorem C**: product sets Ω₁ × G (any event, any measurable G, random
  constants) satisfy the inequality with power 2: ‖f‖² ≤ exp(C log(6/p) log(2A/g)) ∫_E|f−b|² (sharp within product sets: NNS's extremal family is
  of product type); new Lemma C1 (Turán lemma for dist(x(θ),V)², exponent 2d+1, via Cauchy–Binet); unions of K product sets, sections depending
  on s signs (exp(C(s+1) log(2/μ))), stability; so the paper's Cantor-type heuristic sets are not obstructions to the inequality; Lemma C6
  (scale growth), Prop C7 (DL reduces to sets without product subsets of polynomial measure); amortization fails structurally. Hostile audit C
  (bc-45c0c500…) and blind reconstruction C (bc-512e504b…; blind_statements_C.md) launched 19:00 PT.
  Blind C (19:20 PT; blind_reconstruction_C.md): R1–R5 all proved independently (R1–R3 with exactly the stated constants; R3 needs the lift of b
  to an extra coordinate; R5: the NNS extremal sets are product sets, NNS §4 misprints as corrected in the paper).
  Hostile C (19:27 PT; audit_hostile_C.md): no fatal/serious; C1 (exponent 2d+1 provably sharp), C2, Theorem C (25,235-case finite-model test),
  C′, C3, C4, sharpness and Cantor/Problem 10.2 coverage VALID; C5, C6 (N = 1 iff τ > 1/(16n⁵)), C7 VALID WITH FIXES; novelty: not found.
  **VERIFIED → N080 PARTIAL (stronger): exponent 2, sharp, for product sets (Theorem C), new Turán lemma for distances to a subspace (Lemma C1),
  unions / few-sign sections / perturbations** (AUDIT.md third-pass verdict; problems.yaml, sheet item (4), NOTE updated; README rebuilt).
  Paper version 3 writer launched (19:28 PT; bc-e5d33cd4…). Version 3 drafted (20:06 PT; 33 pp.; md5 53fa36d7… / 0f67ab9a…; clean build; † items:
  Cor 10.5(b), Prop 11.3, Lemma 11.5, Prop 11.6 hostile-only; Remark 10.8 blind-only; Prop 11.6 constants new, checked by code/check_v3.py);
  main.tex/STATUS/code committed, main.pdf held back until FINAL; paper audits v3 launched (auditor 1 bc-469a0a29…, auditor 2 bc-137ac985…).
  Paper v3 audit 1 (20:31 PT; AUDIT_paper_1_v3.md): PASS WITH FIXES, 2 required (after Problem 11.7, l. 1400: the 'log n levels' claim
  contradicts Heuristic 8.8 — restrict to η ≍ 1/n or delete; abstract l. 57: add 'heuristically'); clean 33-page build; check_v3 reproduces.
  Paper v3 audit 2: PASS WITH FIXES, the same R1, R2. Revision 1 by the coordinator (20:40 PT; R1 with auditor 2's text, R2, five optional
  texts of auditor 1; md5 eb4fa1eb… / ac73095a…; 33 pp.); confirmations: v3 auditor 1 PASS, v3 auditor 2 PASS (20:43 PT) → **paper v3 FINAL**
  (33 pp.; PDF committed; sheet synced).
- bounded-onb-exponentials (N187) second pass launched (19:02 PT; constructor B, bc-e7b79ecf…): the paper's Problem prob:two (two clusters
  P_{n−1} ⊕ e_D P_{n−1}; first the point 0 of multiplicity n plus one point D ≍ n; weights suppressing endpoint layers, two-scale
  orthogonalisation, matrix orthogonal polynomials, MSS-type arguments).
  Constructor B done (19:59 PT; unaudited): **Theorem B1** — {0^(n), D} (P_{n−1} ⊕ span{e_D}) has a 3.31-good pair for all n ≥ 1 and real D
  (Gram–Schmidt under semicircle weights, interval length 1.24 for D ≤ 1.17(n+1), 3 above; Bessel positivity/ratio bounds, Watson; new
  Lemma 3.3: uniform bound for Jacobi–Anger partial sums by a contour shift); the configuration the paper names as uncovered. Proposition B2:
  two clusters with D ≥ 1.56n have second-cluster remainders ≤ 4.6 on I; missing: orthonormalising them (Gram matrix ‖X*X‖ grows like log n),
  the regime D ≤ n and the window n ≲ D ≲ 3n (numerics: GS flat for D ≥ 3n and for D ≤ n with suitable L). Problem prob:two still open.
  Hostile audit B (bc-a3ed64aa…) and blind reconstruction B (bc-0a5776c0…; blind_statements_B.md) launched 20:00 PT.
  Blind B (20:26 PT; level 2): R1 (Theorem B1) proved with C = 2.86 (2.64 with a sharper R2; interval arithmetic; true constant ≈ 1.503
  numerically), R2 (Jacobi–Anger bound, slightly sharper form) and R3 (remainders) proved; none false. Hostile B still running.
  Constructor C launched (20:31 PT; bc-ee8ee33a…): two clusters in the separated regime D ≥ C·n (missing lemma M1: orthonormalise the bounded
  Constructor C done (19:49 PT; unaudited): (𝒫_3) ⟺ 12 polynomial conditions (Prop. 2.2); excluded near the cube and for symmetric/cyclic data; numerically no positive
  solution; missing Lemma F3 (no positive solution of the 12 equations); n ≥ 4 open. Constructor D launched (19:51 PT) on Lemma F3 (bc-558a1e6e…; LP/Positivstellensatz certificate or elimination).
  Constructor D done (21:04 PT): **Lemma F3 proved** by an exact Pólya certificate (Q with 677 monomials, all coefficients positive integers; verify_F3.py
  VERIFIED, rerun by the coordinator) ⟹ no (𝒫₃) fixed point (conditional on C's Lemma 2.1 / Prop. 2.2); n ≥ 4 system closes (5n−3 eqs, 6n−2 unknowns);
  n = 4 slice certificate floating-point only. Hostile CD (bc-227f0eca…) and blind CD (bc-cf2114fe…) launched (21:07 PT).
  Hostile CD done (22:02 PT): VALID WITH FIXES; (𝒫₃) excluded; independent exact verifier confirms the certificate; D §6 (n ≥ 4 system closes) VALID; moderate:
  classification scope ΠK = TK. Awaiting blind CD. Constructor E launched (22:03 PT) on (𝒫₄) (exact certificate for D's closed system) (bc-088636ec…).
  Blind CD done (22:36 PT): R1–R4 proved independently (own exact certificate, 677 terms, coefficients 4..3072); R5 closure confirmed (non-coordinate quantities enter
  for n ≥ 4). **VERIFIED → N108 third/fourth pass** (22:38 PT): no (𝒫₃) fixed point; fixed points with ≤ 3 atoms are strictly convex or prisms; N108 stays PARTIAL
  (stronger); AUDIT verdict, NOTE §8, YAML, sheet item (vii), README updated. Paper 94 v3 writer to be launched after constructor E reports.
  Constructor E done (00:14 PT): **(𝒫₄) excluded** by an exact certificate with all four masses free (Q: 2229 monomials, coefficients 64..420864; verify_all.py
  ALL VERIFIED, rerun by the coordinator) ⟹ fixed points ΠK = TK with ≤ 4 atoms are strictly convex or prisms; (𝒫₅) exact on five slices (u ∈ {1/10,1/4,1/2,1,4/3},
  equal masses). Hostile E (bc-a5d79c2f…) and blind E (bc-2cb0c068…) launched (00:16 PT). Paper 94 v3 after the verdict (will include (𝒫₃) and (𝒫₄)).
  Hostile E done (00:52 PT): VALID WITH MINOR FIXES; Thm 3.1 and Cor. 3.2 hold; independent verifier confirms cert_P4; exact discrete model n = 3..6;
  non-coordinate quantities reconciled (absorbed into x_l, y_l, e_l). Awaiting blind E.
  Blind E done (00:56 PT): R1–R4 proved (systems rebuilt; certificate verified; implicit (H) planar summands strictly convex). **VERIFIED → N108 fifth pass** (00:58 PT):
  no (𝒫₄) fixed point; fixed points with ≤ 4 atoms are strictly convex or prisms; AUDIT verdict, NOTE T6–T7, YAML, sheet (vii), README updated; Paper 94 v3 writer
  launched (resumed v2 writer).
  Constructor F launched (01:01 PT, bc-3ceca5d3…): exclude (𝒫₅) with u and masses free (parametric certificate in u; V₄ symmetry).
  Constructor F done (02:00 PT; unaudited): **(𝒫₅) excluded** (θ_lm as independent variables, masses free) and **one uniform certificate excludes (𝒫_n) for every n ≥ 3**
  (locality + affine dependence on n; direct checks N = 2..9) ⟹ **Lemma M: fixed points ΠK = TK with finitely many atoms are strictly convex or prisms**;
  coordinator's rerun: ALL certificates and checks pass. Hostile F (bc-a7e8e1c7…) and blind F (bc-f6bc9ffe…) launched (02:04 PT).
  Hostile F done (02:36 PT): VALID (no fatal/serious/moderate; 7 minor): Lemma M holds — every solution of ΠK = TK in ℝ³ with finitely many atoms is strictly
  convex or a linear image of a prism; uniform certificate independently verified for N = 2..10, all-n argument sound. Awaiting blind F.
  Blind F done (02:41 PT): R1–R4 proved, no discrepancy (the orbit convention of cert_uniform.json must be stated; the blind saw the claims-only AUDIT summary —
  disclosed, no effect). **VERIFIED → N108 sixth pass** (02:45 PT): Lemma M — fixed points ΠK = TK in ℝ³ with finitely many atoms are strictly convex or prisms;
  N108 stays PARTIAL (stronger); AUDIT verdict, NOTE T7–T8, YAML, sheet (viii), README updated; Paper 94 v4 writer launched (fresh agent, bc-87fb14e2…).
  Paper 94 v4 written (03:12 PT): 40 pp.; title '… in R³: finitely many atoms, bodies of revolution and a scalar equation'; main.tex 8b0cb4fc…, main.pdf 172561e8…;
  Theorem A two alternatives; Theorem A′ all n ≥ 3; new §4.10 (normalization, locality, affine law, orbit convention, Thm 4.40 uniform certificate, Thm 4.41,
  Cor. 4.42 = Lemma M); v3 slices and per-n certificates as cross-checks (Rem. 4.43); hostile F fixes m1–m7; code adds cert_uniform.json, per-n certificates,
  the hostile's verifiers (N = 2..10); coordinator rebuild clean (40 pp.); flagged: Lemma 4.36(iii) per-residual list; four unmarked one-pass statements in
  Thm 4.40. Source + STATUS + code committed (PDF held back); two v4 paper audits launched: auditor 1 bc-b0fcd5a4…, auditor 2 bc-4887228d… (AUDIT_paper_*_v4.md).
  Paper v4 audit 1 (03:33 PT): PASS WITH FIXES (one minor wording fix in the proof of Lemma 4.36(iii): (Lᵉ_l) has no t_lm s_m η_m summand); own residuals from
  the paper and own expansion: uniform certificate N = 2..11 (coefficients 8–12288, pattern-only), B_M = 0 for all 3054 patterns, prediction from Q^(2..7) = Q^(8..11),
  other orbit reading fails (min −6144 at N = 2); the four Thm 4.40 statements need no †; credits, §8, title, scope accurate. Optional: drop an inert thread
  variable from run_v4.sh (applied in revision 1). Awaiting audit 2.
  Paper v4 audit 2 (03:35 PT): PASS WITH FIXES (no math error; own code from the typeset Prop. 4.18: Thm 4.40 for N = 2..10, 3054 patterns, n_k, B_M = 0; seven
  sign flips break the certificate, two do not as Rem. 4.43(a) predicts); R1 orbit wording in abstract/intro, R2 blind disclosure, R3 attribution sentence †,
  R4 first-version credits. Revision 1 by the coordinator (03:37 PT; 7 replacements + run_v4.sh; 41 pp.; md5 de11343d…; clean build); confirmations requested.
  Audit 1 confirmation of revision 1 (03:43 PT): FAIL on one credit phrase in the R3 sentence (the Q^(7) ≥ 0, Q^(8) ≥ Q^(7) check is constructor F's own
  Theorem 5.3 argument, verified by the hostile audit; checked against AUDIT.md and constructor_F.md l. 220): 'the hostile audit proved the nonnegativity for
  $N\ge7$ by another finite check,' → 'the hostile audit verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check,'; everything else PASS.
  Revision 2 (this phrase) to follow after audit 2's confirmation of revision 1.
  Audit 2 confirmation of revision 1 (03:44 PT): PASS. Revision 2 applied by the coordinator (03:45 PT; the one phrase; 41 pp.; md5 9046125e… / 56592895…;
  clean build); confirmation of revision 2 requested from both auditors.
  Confirmations of revision 2 (03:47 PT): audit 1 PASS, audit 2 PASS → **PAPER 94 v4 FINAL** (41 pp.; md5 9046125e… / 56592895…); main.pdf committed; sheet and README updated.
  Paper 94 v3 written (01:43 PT): 36 pp. (from 28); main.tex f804f3f2…, main.pdf 93b62e65…; new Theorem A′ ((𝒫₃), (𝒫₄) excluded; ≤ 4 atoms ⟹ strictly convex or
  prism, for ΠK = TK), Lemma M for n ≥ 5, certificates and verifiers in code/; flagged: typeset systems checked by hand/writer script, † and ‡ items, a DOI digit.
  Source + STATUS + code committed (PDF held back); two v3 paper audits launched: auditor 1 bc-cd2a22d3…, auditor 2 bc-6f5da4fc… (AUDIT_paper_*_v3.md).
  Paper v3 audit 1 (02:19 PT): PASS WITH FIXES (2 wording: Rem. 4.29(d) 'to leading order'; §9 version-2 rerun sentence); own check from the typeset formulas: 41 checks
  pass (closed (𝒫₃) multipliers; cert_P4 and slices against the typeset system for general θ). Rulings: apply F1, F2 (smallest edit); keep the CFLXX26 DOI …435. Awaiting audit 2.
  Paper v3 audit 2 (02:33 PT): PASS WITH FIXES (no math error; own verifier from the typeset equations confirms all eight certificates; five planted errors
  each break the (𝒫₄) certificate); five fixes (F1 = audit 1's F1; scope of Theorem B under (P2); 'comparable widths'; † on Lemma 4.35; pass names).
  Revision 1 applied by the coordinator (02:35 PT; 8 required + 3 optional replacements; 36 pp.; md5 28b91cb2… / 4c2dce55…; clean build); confirmations requested.
  Audit 2 confirmation of revision 1 (02:38 PT): PASS (the 11 replacements replayed on f804f3f2… reproduce the new main.tex byte for byte; clean 36-page build). Awaiting audit 1's.
  Audit 1 confirmation of revision 1 (02:40 PT): PASS → **PAPER 94 v3 FINAL** (36 pp.; md5 28b91cb2… / 4c2dce55…); main.pdf committed; sheet (paper line, audit record) and README updated.
  Paper 94 v2 written (19:39 PT, bc-7935f777…): 28 pp. (from 15); main.tex md5 aec7a784…, main.pdf 271f9130…; coordinator rebuild clean; (C_n) excluded (Thm 4.10),
  new §6 zonoids of revolution (scalar equation, regularity, near-ball, monotone, polynomial, jets, Jensen = Thm G), corrected numerics + S₄; ‡ items (β > 0 in Prop. 4.13,
  BM completion Rem. 6.14, S₄ integrals) and locators flagged. Source + STATUS + code committed (PDF held back); two v2 paper audits launched:
  auditor 1 bc-50f57b64…, auditor 2 bc-c686032a… (AUDIT_paper_1_v2.md / AUDIT_paper_2_v2.md).
  Paper v2 audit 1 (20:47 PT): PASS WITH FIXES (10: Rem. 6.5(c) gap — convexity argument makes it unconditional; Rem. 6.5(b)/line 198 labels; 'of revolution' after
  Thm 6.17; Jacobian eigenvalue signs (−1)^k and condition number; Table 1 errors; rounding 0.4686/0.4389; S₃ digits; §9 rerun differences; Blaschke for d = 3;
  neutral wording for 2026 preprints). All five ‡ items correct; own solver reproduces S₁–S₄. Coordinator's provisional rulings: F1 convexity argument (‡);
  F5 variant B (neutral wording); F4 drop the condition number; F9, F10 applied; STATUS updated with the fixes. Awaiting audit 2.
  Paper v2 audit 2 (20:50 PT): PASS WITH FIXES (11: abstract — sign-changing solutions numerical, L^p hypothesis; Thm G applied to Thm E needs continuous
  positive ψ; eigenvalues πU, πW vs radii 2πU, 2πW; Blaschke; Rem. 6.5(c) convexity (same as audit 1); polynomial sentence needs rotational symmetry; Jacobian
  signs; S₄ ψ(0) = 28.58014789312917; 'positivity essential in Thm F(b),(c)' unsupported; §9 rerun differences). All ‡ items verified independently.
  Rulings: S₄ quoted to 11 digits (option B), record annotated; Rem. 6.5(c) convexity argument marked ‡; condition number dropped. Revision 1 by the v2 writer.
  Revision 1 of v2 done (21:08 PT): all 21 required fixes merged; 28 pp., clean (0 under/overfull); main.tex 1da31726…, main.pdf a0ae18d3…; flagged: Table 2 σ_min
  values at N = 256/320, '28.57 at n = 80' and the 40-digit S₄ claim rest on runs not stored in code/. Confirmation requests sent to both v2 auditors.
  Audit 1 confirmation of revision 1 (21:24 PT): PASS with two documentation changes: R1 (line 948, drop '; 28.57 at n = 80' — ruling R1a) and R2 (lines 978,
  Audit 2 confirmation of revision 1 (01:21 PT): PASS; recommended dropping the unmarked real-root count in Prop. 5.20. Revision 2 (01:21 PT, coordinator, one clause);
  main.tex d532c4f5…, main.pdf 1c08ee83…; 25 pp. clean. Confirmations requested.
  Audit 2 confirmation of revision 2 (01:23 PT): PASS. Awaiting audit 1's.
  Audit 1 confirmation of revision 2 (01:24 PT): PASS → **PAPER 95 v2 FINAL** (25 pp.; md5 d532c4f5… / 1c08ee83…); main.pdf committed; sheet and README updated.
  1026: copy audit 2's S4_highprec outputs into code/ and cite them — ruling R2a); optional C1 (line 198) applied. Revision 2 after audit 2's confirmation.
  Audit 2 confirmation of revision 1 (21:29 PT): PASS (source for '28.57 at n = 80' needed; line 978 acceptable; with R2a line 1019 must change). Revision 2
  (21:29 PT, coordinator): R1a, R2a.1–2 (+2 files copied into code/), line 1019, C1; 28 pp. clean; main.tex bc6f42de…, main.pdf 95bab6a5…. Confirmations requested.
  Audit 1 confirmation of revision 2 (21:32 PT): PASS (copied files byte-identical; ψ(0) = 28.5801478931291685… at N = 320, 384). Awaiting audit 2.
  Audit 2 confirmation of revision 2 (21:37 PT): PASS → **PAPER 94 v2 FINAL** (28 pp.; md5 bc6f42de… / 95bab6a5…); main.pdf committed; sheet and README updated.
  remainders; endpoint-layer splitting, weighted bounds on (I − X*X)^(−1/2), endpoint-vanishing weights).
  Hostile B (20:50 PT): nothing fatal; Theorem B1 VALID WITH FIXES (S1: δ = 0.625 breaks (3.1) for n ≥ 4565 → δ = 0.62; corrected bounds give
  C < 3.3048); Lemmas 3.1–3.3, Prop B2 VALID; numerics corrected (switched bases 1.69 on I, C ≈ 1.50; S2: two-cluster GS for D ≥ 3n is 1.354 at
  n = 256 and still rising, not flat). **VERIFIED → N187 PARTIAL (stronger): Theorem B1 (3.31-good pair for {0^(n), D}), Lemma 3.3, Prop B2**
  (AUDIT.md second-pass verdict; problems.yaml, sheet item (6), NOTE updated; README rebuilt).
  Constructor C done (21:50 PT; unaudited; constructor_C.md): M1 NOT proved, prob:two open for every D/n; proved identities (degree-order GS of
  the remainders g_m = E p_m − Π(E p_m), so sup_I|g_m| ≤ sup_I|p_m| + sup_I|Π(E p_m)|; |g_m|² = increase of the kernel diagonal; closed-form
  remainder Gram via the discrete Bessel kernel); numerics (ball arithmetic, n = 32–128): D = 3n terms ≤ 1.09 and 0.27, D = 2n sum ≤ 1.90, the
  split fails for D ≤ 1.56n; missing M1a, M1b for D ≥ 2n. No sub-case answered → not audited. Paper v2 writer launched (21:51 PT; bc-c9940f2e…).
  Paper v2 drafted (22:21 PT; 18 pp.; md5 1fd31ffc… / ba44e979…; clean build; flagged: Lemma 6.5, Lemma 6.9(b) hostile-only (constant chain
  checked in ball arithmetic); DLMF 10.2.1–2 newly cited; growth statements labelled numerical; novelty per hostile's search; nothing from
  constructor C); source/STATUS/code committed, main.pdf held back until FINAL; paper audits v2 launched (auditor 1 bc-edbccab4…, auditor 2 bc-dbdd395a…).
  Paper v2 audit 1 (22:46 PT; AUDIT_paper_1_v2.md): PASS WITH FIXES, 5 text fixes (numerical labels in Remark 6.10(b) and §1.3; print r_θ =
  0.4296559… and 3.709798… in the proof of Theorem D; the basis spans the complement of the FIRST cluster; §7's 'no bound for D < 1.56n'
  contradicts Prop 7.2 (bounded for D > √2·n); list the eight n values in Remark 6.10(a)); math correct, reruns match, clean 18-page build.
  Paper v2 audit 2: PASS WITH FIXES (the same four wording fixes; 39 decimals re-certified). Revision 1 by the coordinator (23:04 PT; md5
  0ac9d8b1… / 4d49af7d…; 18 pp.); confirmations: v2 auditor 1 PASS, v2 auditor 2 PASS (23:07 PT) → **paper v2 FINAL** (18 pp.; PDF committed;
  sheet synced).
- Checkpoint 19:02 PT: no external commits; README intro and 20 px disks already generated by build_index.py; running agents = N123 hostile C
  and blind C, N080 hostile C and blind C, N053 constructor B, N187 constructor B (all tracked; nothing stalled).
- flotation-homothety (N123) third pass: constructor C done (18:31 PT; unaudited; bc-f891caa3…): **Theorem C4 (m = 4)** — normalised: (N),
  ‖v‖_{C⁴} ≤ 1.37·10⁻⁴, K^D = λK, λ ≤ 0.4 ⇒ K = B; GL(2) form: D ∈ (½ − 1/9, ½), explicit γ₄ = 3.8·10⁻⁷ (paper v2: C⁹, D ∈ (23/50, ½), γ not
  explicit). New step: Proposition C′ (duality on the degenerate Fourier modes; d₂ ≤ 0.026λ² ⇒ v = 0, no d₁/λ³ condition) + Proposition A
  (d₂ ≤ 189.3λ²d₄, interval arithmetic); variant λ ≤ ½: ε = 0.152; Theorem C5; explicit normalisation constants (C₄ ≤ 357.6); m = 3 fails by a
  factor 1/λ near frequency 1/λ (two-scale estimate missing); m = 2 no foothold. Still open (re-checked). Hostile audit C (bc-418b0997…) and
  blind reconstruction C (bc-d73f5ffa…; statements in blind_statements_C.md) launched 18:32 PT.
  Hostile audit C (19:06 PT; audit_hostile_C.md): VALID WITH FIXES, no fatal/serious — C4(a) VALID; C4(b) VALID (λ < 0.3493); Prop C′ VALID and new
  (Lemma L needs a one-line C² justification); variant ε = 0.152 VALID WITH FIXES (C_A′ = 310.02, so use c₀′ = 0.02173, not 0.0217); C5 VALID
  (second proof: add d₂ ≤ η₀ to Prop C; γ₅′ from unrounded Γ₅); C₄, C₅ (holds at s = 2.742), C₉ VALID WITH FIXES; paper's m = 9 γ ≥ 1.15·10⁻¹⁴
  VALID; code_C reruns byte-identically; all constants reproduced in independent interval arithmetic.
  Blind C (19:19 PT; level 2): C4(a),(b), Prop C′, Prop A all proved with better certified constants (C_A = 15.36, c₀′ = 0.63, Γ₄ = 0.01,
  γ₄ = 10⁻⁴, any ε ≤ 0.1223); C₄ ≤ 357.6 on the full range η ≤ 0.06 not reached (483.4; unused). **VERIFIED → N123 PARTIAL (stronger): uniform
  local rigidity in C⁴, D ∈ (7/18, ½), explicit γ₄ = 3.8·10⁻⁷** (AUDIT.md third-pass verdict; problems.yaml item (2), short_title, sheet item (9),
  NOTE status updated; README rebuilt). Paper version 3 writer launched (19:20 PT; bc-93eb1b2a…). Version 3 drafted (20:17 PT; 27 pp.; md5 460cec35… / 066a07cd…;
  clean reproducible build; 9 scripts rerun byte-identically; flagged: C₄ = 357.6 hostile-only, Corollary 1.6 in C⁴ checked by no pass, Remark
  6.5 derivation new, normalisation lemma range now η ≤ 0.01, C₉ quoted 1.739·10⁸); main.tex/STATUS/code committed, main.pdf held back until
  FINAL; paper audits v3 launched (auditor 1 bc-758657ad…, auditor 2 bc-90a09ef5…).
  Paper v3 audit 1 (20:44 PT; AUDIT_paper_1_v3.md): PASS WITH FIXES, no mathematical error (Corollary 1.6 verified by the auditor; C₄, C₉,
  ξ₁–ξ₃, Table 1 reproduced; scripts byte-identical; build bit-identical, 27 pp.); 3 required: §1.7 replaced by the auditor's shorter paragraph;
  (SA) as equation* (duplicate anchor of (5.2)); abstract: "every origin-symmetric body … and positive radius of curvature".
  Paper v3 audit 2: PASS WITH FIXES, 4 required (C₄ ≤ 357.5728; the same equation*; the abstract; widening inside workdps in chain_interval.py).
  Revision 1 by the coordinator (20:47 PT; md5 abbcc99a… / dda3b16f…; 27 pp.; clean log; chain_interval output unchanged); confirmations launched.
  Confirmations: v3 auditor 2 PASS, v3 auditor 1 PASS (20:53 PT) → **paper v3 FINAL** (27 pp.; PDF committed; sheet synced).

- Checkpoint 20:31 PT: no external commits; README intro/disks generated by build_index.py; running = N080 and N123 paper v3 audits (2 + 2),
  N187 hostile B, N053 blind B, N187 constructor C; v3 draft PDFs of rademacher-exponent and flotation-homothety intentionally uncommitted until
  FINAL (git checkout restores v2 if a v3 cannot be finalised).

- Second passes from targets/SECOND_PASS_CANDIDATES.md (ranks 1–11 and 14 done): launched 21:52 PT — reflectionless-products (N060, rank 16;
  Problem prob:halfline for infinite ν; bc-c4322758…) and turan-small-sets (N234, rank 19; progression of large clusters via the slow-vector
  inequality; bc-b3f726ee…). Both STILL OPEN.
  N234 constructor B done (23:16 PT; unaudited): **Problem Q for the paper's open configuration s ≍ m ≍ √n, every D > 0** (covers the window
  s/x ≪ D ≪ e^{Cs}); more generally dense progressions of clusters with s = o(n) (Corollary Q-prog) and groups at arbitrary positions with
  gaps γ ≥ C(s+w+1) (Theorem G); key: Theorem VW (vector Lemma W: irregular periods ≤ C(s+Λ+1), independent of m, via Lemma G Gaussian
  comparison, Jensen, Harnack) + one good period (Lemma PP, Theorem A), cost e^{O(s)} = e^{o(n)}; eq:missing bypassed. Remaining: frequency sets
  without scale separation, sparse clusters with Λ < D < CΛ. Hostile audit B (bc-7dc03254…) and blind B (bc-14bda657…) launched 23:17 PT.
  Hostile B (23:43 PT; audit_hostile_B.md): no fatal/serious, 12 minor; Lemma G (worst case 0.0099), Theorem VW (a),(b) (no growth in m
  under adversarial search), Theorem P, Theorem G VALID; Corollary Q-prog incl. s ≍ m ≍ √n VALID WITH FIXES (κ′ = 2/c_d); Corollary G VALID WITH
  FIXES (coverage under ω_k − ω_1 ≤ κ′(k−1)γ, not P10's (n−1)γ form for large clusters); numerics valid as evidence; new AFAWCT.
  Blind B (23:57 PT; level 2): R1 (sharp 100/101), R2 for arbitrary frequency sets (polynomial-approximation route), R3, R4 (open configuration,
  every D) proved; R5: Theorem G proved, Corollary G in the restricted form. **VERIFIED → N234 PARTIAL (stronger): Problem Q for progressions of
  clusters with s = o(n), every D (incl. s ≍ m ≍ √n), Theorem VW, Theorem G** (AUDIT.md; problems.yaml, sheet item (v), NOTE updated; README
  rebuilt). Paper v2 writer launched (23:57 PT; bc-96537e29…).
  Paper v2 drafted (00:28 PT; 30 pp.; md5 e1e799cd… / 4008968a…; clean build; flagged: Lemmas 9.3–9.4 and the proof of Theorem 9.2 through them
  (blind route only); Lemma 9.8 stand-alone; explicit constants in Cor 9.7, 9.10(b); Remark 9.5(b),(c); new claim 'Theorem F contains Theorem D
  for bounded s'; §1.5/§12 open configurations; §1.7 verification account; [NSV] page numbers); source/STATUS/code committed, main.pdf held back
  until FINAL; paper audits v2 launched (auditor 1 bc-063ab268…, auditor 2 bc-3323ddaf…).
  Paper v2 audit 2 (01:11 PT; AUDIT_paper_2_v2.md): PASS WITH FIXES, 6 wording fixes (R1 l. 197 restrict to Theorem F and Corollary G; R2 l. 828 §9 does
  not remove the cluster-size bound; R3 l. 1148 'levels off'; R4 l. 1162 'moreover'; R5 l. 1171 add γ ≥ γ₁(s,w) and the spread condition; R6 l. 1183
  dense progressions only); proofs and constants correct; clean 30-page build.
  Paper v2 audit 1 (01:21 PT; AUDIT_paper_1_v2.md): PASS WITH FIXES, 7 wording fixes overlapping audit 2 (F1 l. 1162; F2 l. 1171 conditions for
  hierarchical groups; F3 l. 197 and F5 l. 1183 restrict to Theorem F / Cor 9.10; F4 l. 1175 'constant multiple'; F6 l. 828 Cor G restricted; F7 l. 177
  state the size, interval, density conditions); no mathematical error.
  Revision 1 done (01:33 PT; md5 5494e4f7… / b8f7bdd5…; 30 pp.; all F1–F7, R1–R6, most optional; deviations: l. 828 merged F6+R2, l. 177 F7 + O5,
  'a constant multiple of s+w+1' (O4), and the same restriction applied to nine further sentences — auditors to check); confirmations: v2 auditor 1
  PASS; v2 auditor 2 PASS (01:42 PT) → **paper v2 FINAL** (30 pp.; PDF committed; sheet synced).
  N060 constructor B done (22:34 PT; unaudited): prob:halfline answered NEGATIVELY — t_+^(β/2)dt is k-reflectionless (so (x_d)_+^((s−d+1)/2)dm_d is
  reflectionless for R^s; the paper's Prop G had excluded t_+^(β/2−1)); atomic self-similar half-line examples ν_{λ,κ} for every λ > 1 (hyperplanes
  accumulating at a hyperplane); prob:mixed YES (δ_{−1} + c_β t_+^(β/2)(1/(1+t) + (2−β)/(2β))dt); half-line + ∫^∞τ^(−β)dν < ∞ ⇒ single atom;
  W_ν = c a.e. ⇒ ν = c′m_1 (Fall's Liouville theorem); conjecture: growth o(R^(1+β/2)) ⇒ single atom; examples violate s-growth (consistent
  with JNRT). Hostile audit B (bc-9eae1533…) and blind reconstruction B (bc-159c4c59…; blind_statements_B.md) launched 22:35 PT.
  Blind B (23:05 PT; level 2): R1–R5 all proved analytically, none false (field of t_+^(β/2) is −2/(2−β) on (0,∞); β/2 the only reflectionless
  exponent in (−1, β); the coefficient in B2 unique; R3 without (H1); κ ∈ (β, 1+β) in R4; R5 by Fall and by a Fourier argument).
  Hostile B (23:15 PT): no fatal; B1, B2, B4, B7 VALID; B3 VALID WITH FIXES; serious attribution: B1's identity is the classical σ-harmonicity
  of x_+^σ (Bucur–Valdinoci; Abatangelo–Valdinoci) — credit it; the reflectionless reading appears new. **VERIFIED → N060 PARTIAL (stronger):
  half-space power density reflectionless, atomic accumulating hyperplanes, atom + density, rigidity (finite (−β)-moment; constant field a.e.)**
  (AUDIT.md second-pass verdict; problems.yaml, sheet items (8)–(10), NOTE updated; README rebuilt). Paper v2 writer launched (23:16 PT; bc-a403b584…).
  Paper v2 drafted (00:01 PT; 30 pp.; md5 6456fde1… / d084f751…; clean build; flagged: Bucur–Valdinoci §2.4 ↔ arXiv §3.4 mapping unchecked; INdAM
  volume 33 unconfirmed; κ* uniqueness numerical; new write-ups not covered by either second-pass check — Lemmas 8.1, 8.2, Beta form in 8.3, scale
  selection in 8.9, Remark 6.1(c); Beta form vs quadrature only 2.1·10⁻⁹ at one point); source/STATUS/code committed, main.pdf held back until
  FINAL; paper audits v2 launched (auditor 1 bc-18fdda90…, auditor 2 bc-7f012a17…).
  Paper v2 audit 2 (00:26 PT; AUDIT_paper_2_v2.md): PASS WITH FIXES, 1 wording fix (§1.7 l. 282: the first-pass blind proved only a dimension
  bound for Theorem D(iii), and Corollary E's formulation is the paper's own); no mathematical error; the 2.1·10⁻⁹ discrepancy is quadrature error
  (a quadrature-free evaluation matches the Beta form to 10⁻⁴⁷); 16 scripts byte-identical; clean 30-page build.
  Paper v2 audit 1: PASS WITH FIXES (F1 §1.7 'no fatal and no serious issue … nine minor fixes'; F2 §9.3(k) restrict to the checked pairs).
  Revision 1 by the coordinator (md5 03e358ba… / ecd5df84…; 30 pp.); confirmations: v2 auditor 1 PASS, v2 auditor 2 PASS (00:38 PT) → **paper v2
  FINAL** (30 pp.; PDF committed; sheet synced).

- Checkpoint 22:00 PT: no external commits; README intro/disks generated by build_index.py; 0 restricted-word hits; all 279 PDF links
  in README tracked; running = N053 paper writer, N187 paper v2 writer, N060 constructor B, N234 constructor B (nothing stalled).

- Checkpoint 23:31 PT: no external commits; README intro/disks generated by build_index.py; running = N053 paper confirmation (auditor 1),
  N060 paper v2 writer, N234 hostile B and blind B; launched second passes on density-zero-spectrum (N161, rank 13; Problem prob:dioph;
  bc-1fd251a9…) and chemotaxis-bound (N178, rank 17; Problem prob:kernel, γ-uniform rim bound; bc-ae7f2da2…), both STILL OPEN.
  N161 constructor B done (00:04 PT; unaudited): **Problem prob:dioph answered POSITIVELY** — skeleton A_j = 1, k_j = W(11/2)^j satisfies (S1),
  (S2) and Λ + [−W,W] + cℤ = ℝ for every c (criterion (H): no β ≠ 0 with Σ‖βk_j‖ < ∞); also every non-Pisot θ > 4A+1, random bounded ratios
  a.s.; sharpness: Pisot (5+√29)/2 and integer θ fail, Σ A_j k_j/k_{j+1} < ∞ always fails; the class of Problem 1 is non-empty (Theorem thm:B has
  content); Zak fibres grow like N^0.644; product-type limits nonzero a.e. Main question open (Problem 1′). Hostile B (bc-fe086a53…) and blind B
  (bc-36753f00…; blind_statements_B.md) launched 00:06 PT.
  Blind B (00:23 PT; level 2): R1–R5 proved, none false; precisions: R1 needs every A_j ≥ 1; R2 elementary (answers prob:dioph); R3(a) the cover
  misses 13.78% of every period; R4 non-Pisot part by Pisot 1938 (all real θ > 1); the random part needs a non-concentration condition (bounded
  density suffices; atoms at integers give a counterexample); R5 convergence even in L².
  Hostile B (00:36 PT): no fatal; all claims VALID or VALID WITH FIXES; serious attribution: Berend 1990 ('IP-sets on the circle') has Theorem 2 with
  the same proof and covers Theorem 1(3), Prop 5; with Bugeaud Cor 2.6, Theorem 1 is a short corollary. **VERIFIED → N161 PARTIAL (slightly
  stronger): prob:dioph answered positively (credited to Berend + Bugeaud); class of Problem 1 non-empty; Props 6, 7 new AFAWCT** (AUDIT.md;
  problems.yaml, sheet items (4), (5), NOTE updated; README rebuilt). Paper v2 writer launched (00:37 PT; bc-d9dbe424…).
  Paper v2 drafted (01:12 PT; 22 pp.; md5 272b4fc3… / a66f7de8…; clean build; flagged: Berend's proof as written (Prop 8.1); Lemma 3.5 step in Prop
  8.10(c); Prop 8.12 constants; Prop 8.13 Steps 3–4; new §1.6 Verification; [ET, Th. 5] unchecked; a contradictory v1 sentence 'The paper is not
  final.' in STATUS, now corrected in the record, fff28208); source/STATUS/code committed, main.pdf held back until FINAL; paper audits v2 launched
  (auditor 1 bc-59d2394d…, auditor 2 bc-4a49881d…).
  Paper v2 audit 2 (01:40 PT; AUDIT_paper_2_v2.md): PASS WITH FIXES, 4 wording fixes (R1 after Prop 8.13: a.e. limit needs sup_J‖F_J‖₂ < ∞; R2 §1.3
  random ratios need k₁ > 4W; R3 abstract/§1.3 F₀ nonzero; R4 abstract/§9: Prop 8.12 is about the sets K(α) containing the fibre spectra); §8 proofs
  correct; scripts reproduce; clean 22-page build.
  Paper v2 audit 1: PASS WITH FIXES (R1 Prop 8.8 values in [a,a+κ]; R2 Remark 8.9; R3 k₁ > 4W; R4 L² bound; R5 Bugeaud credit for λ = 1).
  Revision 1 by the coordinator (01:41 PT; md5 a914b028… / c2b26821…; 22 pp.); confirmations launched.
  Confirmations of revision 1: v2 auditor 2 PASS; v2 auditor 1 FAIL on one phrase (§1.3 l. 139: F₀ band-limited dropped). Revision 2 (01:46 PT;
  'If F₀ is nonzero and band-limited, the real functions'; md5 f0247df9… / 3d983cee…; 22 pp.); confirmations of revision 2: v2 auditor 1 PASS,
  v2 auditor 2 PASS (01:49 PT) → **paper v2 FINAL** (22 pp.; PDF committed; sheet synced).

  N178 constructor B done (01:23 PT; unaudited): **Problem prob:kernel PROVED** — e^(H(0)) q_u(r_1,r_1) ≤ 16 + 4√2 u^(−1/2) for all u, γ > 0 (one-
  dimensional resistance argument); Theorem P: plateau sup ≤ 320 + 34γ^(1/4) for radial data, t ≥ 1; Corollary LB: exact order γ^(1/4); boundary layer
  (Theorem P′); delay coefficient ½ log γ (prob:delay open); full sup_{t≥1}‖P_t‖^rad ≲ γ^(1/4) conditional on Lemma F (part proved) and two local
  estimates. Hostile B (bc-305bc066…) and blind B (bc-fe987440…; blind_statements_B.md) launched 01:24 PT.
  Hostile B (01:54 PT): no fatal/serious; Theorem K VALID uniformly in γ (a standard one-ball resistance estimate, new only for this problem);
  Lemmas E, W VALID; Lemma H, Prop A VALID WITH FIXES (constants; total 22.2γ^(1/4) < 25γ^(1/4)); Theorems P, P′, Corollary LB VALID (exact order
  γ^(1/4) on the plateau for radial data); Corollary D VALID WITH FIXES (rem:route, 'nonnegative data'); conditional items unused in proofs.
  Blind B (03:22 PT; level 3): R1–R3 proved (better constants: plateau max{320, 5.1 + 7.0γ^(1/4)}; LB from γ ≥ 10^8). **VERIFIED → N178 PARTIAL
  (stronger): prob:kernel answered (Theorem K), plateau rate exactly γ^(1/4) for radial data (Theorem P, Corollary LB)** (AUDIT.md; problems.yaml,
  sheet, NOTE updated; README rebuilt). Paper v2 writer launched (03:23 PT; bc-3b87f8b6…).
  Paper v2 drafted (04:15 PT; 24 pp.; md5 4ce1ea32… / 9fffb679…; clean build; flagged: three constants corrected while writing (1562.8,
  < 1.25, 18.976; no result changed), Lemma 7.6(b) as a measure statement, Theorem 7.13's proof, constants 10.3 and C_F not seen in this form by
  the checks, four bibliography entries unchecked, Remark 7.4(b) unproved, γ = 10⁴ numerics only for γT ≥ 100, no new novelty search); source,
  STATUS and code committed, main.pdf held back until FINAL; paper audits v2 launched.
  Paper v2 audits: 1 PASS WITH FIXES (6: abstract γ ≥ 100, Remark 7.4(b) proof, §1.8 unseen details, 18.975, 0.19946, μs → ∞ factor 2); 2 PASS
  WITH FIXES (4: abstract, Remark 7.4(b), (D2) → Fukushima JMSJ 2014 Thm 2.4, 0.19946). Revision 1 merged (04:50 PT; md5 2b14d8f9… / 0d3546f9…;
  24 pp.); both confirmations PASS → **PAPER v2 FINAL** (04:56 PT; 24 pp.).
- Checkpoint 01:01 PT: no external commits; README intro/disks generated by build_index.py; 0 restricted-word hits; running = N161 paper v2 writer,
  N234 paper v2 audits (2), N178 constructor B; launched second passes on zygmund-union (N132; the Sidon + displaced-copy test case or Lemma S;
  bc-e417ffab…) and mps-inequality (N138; C(1) > 0 for two-block sets; bc-24419e22…), both STILL OPEN.
  N132 constructor B done (02:24 PT; unaudited): Question 9.1 NOT decided; Lemma D (Q9.1 ⇔ one Sidon set + one set with R ≤ 2; R ≤ 1 variant ⇔ two
  Sidon sets); Proposition F (uniform constants for E = {D₁x ∈ F₁} ∩ {D₂x ∈ H}, F₁ a union of k₁ arcs, H arbitrary, D₁ | D₂ ≥ 2 diam Λ — outside
  Theorem 1.5); Proposition C (computer-assisted: progressions in test-case unions ≤ 9 terms, sharp; c_{9.1}(1/4) ≤ 2.12·10⁻¹⁵); missing: an assembly
  lemma (⇔ Q9.1). Hostile B (bc-595bb3cf…) and blind B (bc-02dccbdd…; blind_statements_B.md) launched 02:25 PT.
  Blind B (02:44 PT; level 2): R1 (padding reduction), R2 (Prop F, from Theorem 1.5 and Lemmas 2.2(b), 2.4 only), R3 (a) hand proof + exhaustive
  checks, (b) ball arithmetic 2.12111·10⁻¹⁵ ± 10⁻³⁵; own 26-element witness gives c_{9.1}(1/4) ≤ 1.389·10⁻¹⁶; none false. Protocol note: the blind
  inadvertently saw NOTE.md §§4–7 (first-pass summary, no second-pass proofs) and states it did not use it.
  Hostile B (02:56 PT): no fatal/serious; Lemma D VALID (Q9.1 is the whole (1,2) case — not 'the simplest'); Prop F VALID (elementary); Prop C
  VALID (rigorous, re-certified exactly; arc set, bounds the constant only); numerics VALID WITH FIXES. **VERIFIED → N132 PARTIAL (slightly
  stronger): Lemma D, Prop F, Prop C** (AUDIT.md; problems.yaml, sheet items (vii)–(ix), NOTE updated; README rebuilt). Paper v2 writer launched
  (02:57 PT; bc-84ad512f…).
  Paper v2 drafted (03:31 PT; 22 pp.; md5 fc11856b… / 79f8f3a8…; clean build; flagged: the writer's exact re-certification of the blind's bound
  c_test(1/4) < 1.3889·10⁻¹⁶ (stated as not verified), the [0,12) enclosure, the ⌈D/2⌉ arc count, Remark 10.10, the new §1.6; proofs of Lemma 10.1,
  Props 10.5, 10.3(a) follow the blind; Lemma T and the 'within 1%' numerics omitted); source/STATUS/code committed, main.pdf held back until FINAL;
  paper audits v2 launched (auditor 1 bc-c7cd1cce…, auditor 2 bc-8a5100ab…).
  Paper v2 audits 1 and 2: PASS WITH FIXES, the same single required fix (§11 'not a special case' → 'not a simplification'). Revision 1
  by the coordinator (03:56 PT; md5 0b970c85… / c4e43096…; 22 pp.); both confirmations PASS → **PAPER v2 FINAL** (03:58 PT; 22 pp.).
  N138 constructor B done (01:44 PT; unaudited): **Theorem A — two-block sets Λ₁ < Λ₂ in cosets α+ℤ, β+ℤ satisfy ∫_I|f| ≥ W(a)/313.5 uniformly**
  (answers the paper's Question 7.1); Theorem D: any lattice run carries weighted mass ≤ 260·∫_I|f|; Corollary E: k runs ⇒ ρ ≥ 1/(260k), near-
  extremals need ≥ 1/(260ρ) − 1 non-integer gaps; method: Ingham absorption, contour identity, MPS duals cut off at z = −1; open: uniformity in k
  (dyadic twists first). Hostile B (bc-b07c97b1…) and blind B (bc-01142236…; blind_statements_B.md) launched 01:45 PT.
  Hostile B (02:13 PT): no fatal/serious; Lemmas R/R′, 2.1, 2.2, 2.4–2.6 VALID (the three flagged steps hold; Ingham at length exactly 1 is
  published, constant ½); Theorem B VALID; Theorem C VALID WITH FIXES (61.94); **Theorem A VALID**; Theorem D, Corollary E VALID; numerics
  reproduce (alternating phases leak ~25× more, still within bounds); new AFAWCT.
  Blind B (02:36 PT; level 2): R1 (c = 1/1008), R2 (C = 958), R3 proved with own duals; none false. **VERIFIED → N138 PARTIAL (stronger): two-block
  sets (answers Q7.1), protected lattice runs, k runs ⇒ ρ ≥ 1/(260k)** (AUDIT.md; problems.yaml, sheet items (iv), (v), NOTE updated; README
  rebuilt). Paper v2 writer launched (02:36 PT; bc-69b8d9df…).
  Paper v2 drafted (03:17 PT; 17 pp.; md5 0e6caafc… / 5be0c04d…; clean build; flagged: Lemma 6.2 via Montgomery–Vaughan (no theorem number), Prop 6.7
  packaging and the Hardy-space paragraph new; [JKSW] Thm 1.4 and survey Lemmas 3.11–3.17 numbering from arXiv v1; Questions 8.1–8.3 new wording;
  bounds_check.txt tail bound too small in an unused part); source/STATUS/code committed, main.pdf held back until FINAL; paper audits v2 launched
  (auditor 1 bc-a44fc227…, auditor 2 bc-18b96d20…).
  Paper v2 audit 1 (03:45 PT; AUDIT_paper_1_v2.md): PASS WITH FIXES, 5 required (Lemma 6.2 cite MV Thm 2 ineq. (1.6); Remark 6.11: 76.15…, 0.214 (not
  0.117), T₀ 0.511; survey [JS] published numbering §3.2, Lemmas 3.9/3.10–3.15/3.13 with v1 numbers in parentheses); constants, Ingham 1950 citation,
  8 scripts byte-identical, clean 17-page build.
  Paper v2 audit 2: PASS WITH FIXES (0.214 and 0.511 in Remark 6.11 = audit 1's F3, F4). Revision 1 by the coordinator (03:49 PT; md5 736429ec… /
  aabd031a…; 17 pp.); both confirmations PASS → **PAPER v2 FINAL** (03:52 PT; 17 pp.).

- Checkpoint 02:31 PT: no external commits; README intro/disks generated by build_index.py; 0 restricted-word hits; running = N178 blind B, N138 blind
  B, N132 hostile B and blind B; launched second passes on lattice-lebesgue (N223; missing lemma ML-B / (Q*₂) for a class of R; constructor_B2.md;
  bc-734a8e4a…) and random-sparse-zygmund (N233; Question q:main for a larger class of E; bc-236ec9ad…), both STILL OPEN.
  N223 constructor B2 done (03:23 PT; unaudited): **ML-B is FALSE** (the diamond / all doubly Lipschitz sets have O(log N) good pairs; random
  halos too) — not a route to (Q*₂), which it does not refute; positive: (Q*₂) for unions of m convex sets (‖R‖ ≥ C_0² ln²N/(1728·9^m)), for
  rectilinear sets with ≤ m cuts per axis (absolute constant 0.00218), thin frames on one side. Remaining: fuzzy protrusions (prob:density).
  Hostile B2 (bc-308a4178…) and blind B2 (bc-baa0d94a…; blind_statements_B2.md) launched 03:24 PT.
  Hostile B2 (04:10 PT): no fatal; Lemmas 1.1–1.3, B2-9 VALID; Theorems 1–4, B2-8 VALID WITH FIXES (10 minor); serious S1: §6.2/§0.1
  conclusion ('no one-matched-witness statement can prove (Q*₂)') does not follow — ML-B for ‖R‖ ≲ ln²N in R-dependent frames remains open and
  would suffice (replacement text); 5 §7 numerics inaccurate (unused); novelty of Thms 3, 4 = uniformity (fixed configurations: Travaglini/Podkorytov).
  Blind B2 (04:16 PT; level 2): R1–R4 proved (better constants: c = 0.00243 in Thm 4; N₀ = (500m√C)^{4·3^{m+1}} in Thm 3); no claim false.
  **VERIFIED → N223 PARTIAL (slightly stronger): ML-B negative (Thms 1, 2); (Q*₂) for unions of convex sets (Thm 3) and rectilinear sets
  (Thm 4)** (AUDIT.md third round; problems.yaml, sheet item (v), NOTE updated; README rebuilt). Paper v3 writer launched (04:17 PT).
  Paper v3 drafted (04:55 PT; 39 pp.; md5 a15bf8b2… / 80d49efd…; clean build; blind's constants 0.00243 (Thm 4) and N₀ with 500 (Thm 3)
  adopted after checking; flagged: thin frame is B2-9 in the sources (B2-8, a robust Thm 4, omitted); hostile-only: halo results, fixed-frames
  corollary (proof by the writer), restricted ML-B; Remark 11.8 blind-only (labelled); unaudited: Lemma 11.4(b), Cor. 11.7 for C ≥ 3/2, the
  verification subsection; Ledoux/Steinhagen/Ash–De Carli not re-read); source, STATUS, code committed, main.pdf held back; paper audits v3 launched.
  Paper v3 audits: 1 PASS WITH FIXES (6: 'classical' only for polygons ×3; 'heuristically' for general random protrusions ×2; C ≥ 2 after Problem
  13.2); 2 PASS WITH FIXES (C ≥ 2 in three places). Revision 1 merged (05:23 PT; md5 26ea66f4… / f68877e5…; 39 pp.); both confirmations PASS → **PAPER v3 FINAL** (05:26 PT; 39 pp.).
  N233 constructor B done (03:10 PT; unaudited): q:main open; proved for two new classes — B1/B2: every fixed E independent of A_n (w.h.p.,
  uniformly, polynomial rate; arc extremal when 1/(1−p) ∉ ℤ) and deterministic families of n^O(1) sets; B4/B4′: rank-K Bohr-type sets with
  k ≲ n^((1−p−ε)/K)/log n arcs (via Bourgain/Talagrand as in the paper), incl. the paper's open test family (rank-2 boxes). Gap: adaptive sets.
  Hostile B (bc-b401d7f4…) and blind B (bc-e3436861…; blind_statements_B.md) launched 03:12 PT.
  Hostile B (03:44 PT): no fatal; Lemmas 2.1, 2.2, B1, B2, B3, B4.0, B5, Prop 6.1(a,b) VALID; B4 VALID WITH FIXES, B4′ VALID (mod Bourgain/Talagrand);
  B2′ main VALID WITH FIXES; the §11 claim accurate (B2′ settles §11's literal family without Bourgain). Serious: (1) B1 novelty overstated — the
  paper's Thm 1.9(b) has 'every fixed set' mod Bourgain; B1 adds uniformity in E, no Bourgain, explicit rate, exponent s₁; (2) B2′'s last sentence
  (q:main on ∪_n B_n) INVALID as stated (moduli > n^C₀ not covered).
  Blind B (03:47 PT; level 2): R1, R2 (fixed m, m ≥ n^−θ, Boolean combinations), R3 (uniform over D, no log loss; §11 settled) proved; 'every m at
  once' false (short arcs, paper's Prop 1.5). **VERIFIED → N233 PARTIAL (stronger): B1 (as qualified), B2, B2′ (restricted m), B4/B4′ (§11 test
  family settled)** (AUDIT.md; problems.yaml, sheet items (vii), (viii), NOTE updated; README rebuilt; a YAML quoting slip during the edit was
  caught by the validator and fixed before commit; the N233 sheet build then failed on an undefined \T and b15e93f0 dropped problem.pdf — fixed and
  restored in 629b6596, no dead links remain). Paper v2 writer launched (03:48 PT; bc-fed275c6…).
  Paper v2 drafted (04:25 PT; 26 pp.; md5 cfb301f8… / bb475f70…; clean build; flagged: Γ(m) via the paper's Fejér bound; NEW in the paper:
  Theorem 1.9(b)'s fixed-set, all-D statement recovered without Bourgain (unverified — audits must check or it is removed); Theorem 1.13(b),
  Corollary 9.10 audit-only, Remark 9.6 blind-only; §1.6 'not yet audited' sentence to update at FINAL; [BT, Prop. 1.9] locator via Tropp);
  source, STATUS and code committed, main.pdf held back until FINAL; paper audits v2 launched.
  Paper v2 audits: 1 PASS WITH FIXES (4: k_0 = 2k and |D_j| ≤ n; abstract Boolean combinations via approximation; §12 μ(E) ≥ n^−θ; rename
  𝒮_K → 𝒢_K) — the Bourgain-free fixed-set all-D claim is CORRECT; 2 PASS WITH FIXES (3: rename; k_0/|D_j| at l. 270 and 1002; l. 273
  overstatement) — the claim fully proved. Revision 1 merged (04:54 PT; md5 a8e7b719… / b51e7907…; 26 pp.); both confirmations PASS → **PAPER v2 FINAL** (04:58 PT; 26 pp.).

## Twenty-third wave (launched 2026-12-09 04:04 PT; ~3 h time box, ≤ 2 cores at nice 10; all STILL OPEN)
- poincare-cube-lp (N205, sharp L^p Poincaré constant κ_p on the cube, 1 < p < 2): note-writer + constructor A (bc-3a2aa2a8…). Mechanisms:
  asymptotics near p = 2 (is 1 − κ_p of order 2 − p like 1 − s_{p'}, or smaller, which would show s_{p'} is not sharp), rigorous test-function
  upper bounds U(p) < 1, numerics. Note: f = x_1 gives κ_p ≤ 1, so the sheet's 'κ_p/s_{p'} → 1' form is automatic (sheet to be corrected once
  the verbatim sentence is recovered).
  Constructor A done (05:10 PT; unaudited): verbatim 'But when p → 2 our constant seems to be pretty good.'; A1: 1 − s_{p'} = σδ + O(δ²), σ =
  0.20534; A2: the dictator x_1 is a strict local minimizer uniformly in n (explicit radius ≈ 0.43 as p → 2); A7: for each fixed n, κ_{p,n} = 1 on
  [p_n, 2) (compactness + first-order Jensen test on the p = 2 extremals); A4: the INV two-point method proves at most 1/s_p (Davis) =
  1 − σδ + O(δ²), so it cannot beat s_{p'} at first order; A5: κ_p < 1 on [1, 1.1122] (certified interval arithmetic); numerics: min R_p = 1
  for p ≥ 1.12 (conjecture κ_p = 1 on [p_*, 2), p_* ≈ 1.1156, so s_{p'} is not sharp near 2); missing lemma: sup_n p_n < 2. Sheet question
  corrected (the ratio form was automatic; now first-order sharpness). Hostile audit A (bc-d4811829…) and blind A (level 1, bc-8c9fc13f…;
  blind_statements_A.md R1–R6) launched.
  Hostile A (05:40 PT): no fatal; A1, A7, ceiling, Boolean VALID; A2, A5 VALID WITH FIXES (radius certified on all of (1,2) by the auditor);
  serious S1: the ceiling is implicit in INV18 §3.2. Blind A (06:13 PT; level 1): R1–R6 proved (η₀ = 1/3 for all p; own certified function on
  {−1,1}^20001). **VERIFIED → N205 PARTIAL (modest)** (06:14 PT; AUDIT.md; problems.yaml, sheet, NOTE updated; README rebuilt). Paper writer launched.
  Paper v1 drafted (06:52 PT; 14 pp.; md5 8744af80… / ec8e0663…; clean build; flagged unaudited new claims: gain (2−p)/8·E g² in
  Theorem A, s_p·s_{p'} ≤ 1, U(1.1122) = 0.99981, κ_p ≤ 0.99764 on [1.11, 1.112]; p = 1 bound 0.63661 (2/π rounded down); Theorem B Case 1b with
  radius 1/3; Appendix A step (c); two script paths changed); source, STATUS, code committed, main.pdf held back; paper audits launched.
  Paper audits: 1 PASS WITH FIXES (2: Table 2 p = 1 cell; §5.3 free levels); 2 PASS WITH FIXES (4: Table 2 cell; Davis hypothesis ‖τ^{1/2}‖_q < ∞;
  0.11877…; 'infimum of admissible p_n'). Revision 1 merged (07:31 PT; md5 94955758… / 6fc59e6d…; 14 pp.); both confirmations PASS → **PAPER FINAL** (Paper 88; 07:35 PT; 14 pp.).
- bonnesen-constant-sections (N110, constant maximal sections + constant projections in ℝ³): note-writer + constructor A (bc-4d15d9bf…).
  Mechanisms: bodies of revolution; exact second-order perturbation near the ball (the odd part is invisible to first order).
  Constructor A done (04:45 PT; unaudited): open; Theorem 1 (M_K ≡ P_K pointwise ⟹ ball, d ≥ 3, no regularity); Theorem 2 (a mirror
  hyperplane ⟹ c_1 = c_2 ⟹ ball; bodies of revolution excluded globally; a counterexample is chiral or S_{4m}); second order: P_K − M_K =
  ½V_f + O(ε³), so the problem at second order is V_φ ≡ const for odd φ; polynomial rigidity (top harmonic β_L proj_{2L}(φ_L²), β_L > 0);
  finite-dimensional local theorem (h_K − 1 ∈ ⊕_{k≤L}H_k near the ball ⟹ ball); analytic families with polynomial leading term are balls;
  missing Lemma V (smooth odd φ with V_φ const ⟹ φ ∈ H_1); numerics to degree 19. Hostile audit A (bc-2dcbfe9f…) and blind A (level 1,
  bc-8b98f1f6…; blind_statements_A.md R1–R6) launched.
  Hostile A (05:12 PT): no fatal; T1, T2 + Cor. 2.1–2.2, Prop. 2.3, Thm 5.1, Thm 6.1, Lemma 7.1 VALID; §4 (C² bounds on ρ) and §8.1 VALID WITH FIXES;
  serious S1: Theorem 1 KNOWN in substance (Petty–Martini CK ⊆ ΠK reduces it to Nazarov's equal-constant case). Blind A (05:12 PT; level 1): R1–R6 all
  proved, no extra hypothesis. **VERIFIED → N110 PARTIAL (modest)** (05:14 PT; AUDIT.md; problems.yaml, sheet, NOTE updated; README rebuilt).
  Paper writer launched (paper/bonnesen-sections/).
  Paper v1 drafted (06:01 PT; 15 pp.; md5 99a7062e… / 7f370bce…; clean build; flagged: new unaudited items not used in A–E (Cor. 5.4,
  Lemma 5.8 radial C² bounds, Cor. 5.9, Remark 6.6(2), the writer's proofs of Props 9.1, 9.4); book theorem numbers unchecked; Petty's thesis,
  Martini 1989, Blaschke 1916 not seen); source, STATUS, code committed, main.pdf held back; paper audits launched.
  Paper audits: 1 PASS WITH FIXES (9: Lemma V scope, C³ families, numerics summary, random starts, Prop. 4.4 credit, 'which implies', Gardner
  update, GG99, RYZ); 2 PASS WITH FIXES (5: 'which implies', NRZ13 Thm 2 even d ≥ 4, κ_3 ≈ 2.9, random starts, RYZ). Revision 1 merged
  (06:37 PT; md5 bbd9a1f0… / dbae3d5f…; 16 pp.); both confirmations PASS → **PAPER FINAL** (Paper 87; 06:43 PT; 16 pp.).
- conditional-gauge-proof (N174, probabilistic proof of the FNV reverse Jensen bound for the conditional gauge): note-writer + constructor A
  (bc-adc73e34…). Mechanisms: model case ℝ^n / ball under Kato-type smallness via path decomposition + 3G + Khasminskii; then towards
  ‖T‖_{L²(ω)} < 1; careful novelty check against conditional gauge theory.
  Constructor A done (04:38 PT; unaudited): no probabilistic proof of (S) under ‖T‖ < 1. Proved: renewal lemma (small m harmless once
  the conditional gauge is bounded); K′: conditional Kato smallness M < 1 ⇒ (S), on ℝ^n θ < 2^{2−n} suffices (known in substance); Kelvin:
  on ℝ^n (S) ⇔ FNV Thm 3.1 (unconditioned), ‖T‖ invariant (new AFAWCT); spherical means of the conditional gauge ≤ 1/(1−θ); reduction of (S_θ)
  on ℝ^n to ML1 (boundary conditional gauge of the unit ball from its centre, uniform under sup Gq ≤ θ < 1); half-space example: Kato-small
  q with M = ∞. Hostile audit A (bc-2a0a0b69…) and constructor B on ML1 (bc-b3b04055…; Kelvin/Bessel-3, scale decomposition, or
  probabilistic Harnack) launched; blind reconstruction after B, on the combined claims.
  Hostile A (05:04 PT): no fatal; items VALID / VALID WITH FIXES (12 minor); serious novelty error: the Kelvin equivalence is in FNV §3 (modifier
  G(·,y)); nothing substantive new (Prop. 4.3, Example 6.2 new but elementary). No status change; N174 stays 'no progress' unless B proves ML1.
  Constructor B timed out (3 h, nothing saved); salvage write-up (07:53 PT): ML1 failed; auxiliary results and a reduction to a probabilistic
  Harnack inequality for g^{−2}∇·(g²∇) (MLB), unaudited. Coordinator: target closed, N174 stays 'no progress' (AUDIT.md decision).
- dilation-transport (N105, second pass, ranked item 27): constructor B (bc-453b3e61…): one global transference plan for the sharp
  Bobkov–Nazarov dilation inequality in n = 1 (then Knothe for n ≥ 2), or an obstruction theorem for a precise class of plans.
  Constructor B done (05:35 PT; unaudited): Theorem R — the ray information (I2) of the single monotone plan μ_C → μ gives the sharp
  inequality in n = 1 with no loss (decomposition of the gaps by the plan's centres + share identity; one canonical map ν_κ → μ); Corollary R′
  (sharp B–N in n = 1 from one global plan); equality ⟹ ≤ 2 gaps; limits (unrestricted plans vacuous; variable-time Jacobian estimate fails
  for one boundary gap, 0.6525 < 0.7202 numerically); K2 (n = 2 Knothe, supergraph cores, monotone ray density) sharp; K′ (ℝ^n via the
  L¹-optimal plan = Klartag's needles) conditional on Klartag's hypotheses; missing: K2 without monotonicity (a 2D L2). Hostile audit B
  (bc-405e5963…) and blind B (level 1, bc-7fc6ec2b…; blind_statements_B.md R1–R5) launched.
  Hostile B (06:06 PT): no fatal; §1–2, Thm R, equality, R′, hierarchy, V0, products VALID; H, K2, K′, global-structure wording VALID WITH FIXES;
  V interval-certified; serious: K′ known route (Klartag memoir p. 65; Tsuji 2021) and localization, 'one map / no superadditivity' wording.
  Blind B (06:07 PT; level 1): R1–R5 proved (equality sharp with two components; K2's Jacobian bound det DT_t ≥ ((1−t)+t√det DT)²; K′ with Klartag's
  hypotheses). **VERIFIED → N105 PARTIAL (stronger): one global plan suffices in n = 1 (answers the source's 'even in dimension one')** (06:09 PT;
  AUDIT.md second pass; problems.yaml, sheet item (iv) + corrected 'Open', NOTE updated; README rebuilt). Paper v2 writer launched.
  Paper v2 drafted (06:44 PT; 24 pp.; md5 2afd78f1… / 09753a61…; clean build; flagged: K2 Jacobian bound already correct (restated),
  title unchanged, Klartag p. 65 via Tsuji's citation, K′ approximation steps listed not written, V certified for its exact data and
  bounded-variation times, a few elementary details new in the paper); source, STATUS, code committed, main.pdf held back; paper audits v2 launched.
  Paper v2 audits: 1 PASS WITH FIXES (6: Tsuji guiding function; 'only information' + Lemma core; κ = 0 and admissible times for the
  obstruction; κ = 0 for whole-segment insufficiency; reflected half-lines; Remark 8.8); 2 PASS WITH FIXES (4: 'only information'; Problem
  highdim known cases; introduce A in needlesK; abstract obstruction). Revision 1 merged (07:19 PT; md5 001e140d… / 34cd005d…; 24 pp.);
  both confirmations PASS → **PAPER v2 FINAL** (07:24 PT; 24 pp.).

## Twenty-fourth wave (launched 2026-12-09 05:33 PT; ~3 h time box, ≤ 2 cores at nice 10; all STILL OPEN)
- bonnesen-klee-uniqueness (N109, do M_K and P_K determine K up to congruence, d odd): note-writer + constructor A (bc-09594bdf…). Mechanism:
  N110's verified second-order machinery; top harmonic of V_φ ↔ square of a binary form (spin-L model), unique factorization ⟹ φ_L up to
  sign, descending induction ⟹ second-order uniqueness; finite-dimensional local uniqueness; symmetric classes.
  Constructor A done (06:39 PT; unaudited): β_{k,l} ≠ 0 for odd k,l ≥ 3 (sign (−1)^{(k+l−2)/2}); Theorem A: V_φ ≡ V_ψ for odd spherical
  polynomials ⟹ ψ = ±φ mod H_1; Theorem B: bounded-degree bodies near the ball with equal M, P are congruent (K_2 = ±K_1 + x); analytic
  families keep one sign; Theorem 6.2: partner of a body of revolution is one in d ≥ 4, in d = 3 up to an odd horizontal decoration
  (constant-width top/bottom faces); Theorem D (formal uniqueness) conditional on Lemmas R, U; missing Lemma U (no zero divisors of B on
  smooth odd functions mod H_1); near zero divisors numerically. Hostile A (bc-c27d94f3…) and blind A (level 1, bc-ca354736…; R1–R6) launched.
  Hostile A (07:02 PT): no fatal; Lemmas 1.1, 2.1, Thm A, Thm B + Cor C, Prop 6.1, Thm 6.2, Remark 6.3, Prop 6.5 VALID; Thm D correctly
  conditional; serious: Prop 6.4(b) unproved as stated. Blind A (07:06 PT; level 1): R1–R6 proved (R2 via V_φ − V_ψ = B(φ−ψ, φ+ψ), no zero divisors
  on odd polynomials mod H_1). **VERIFIED → N109 PARTIAL (modest)** (07:08 PT; AUDIT.md; problems.yaml, sheet, NOTE updated; README rebuilt).
  Paper writer launched (paper/bonnesen-klee-uniqueness/).
  Paper v1 drafted (08:12 PT; 15 pp.; md5 17adf893… / 82ab12f1…; clean build; flagged unaudited new items: Remark 3.2, Remark 4.8(2), proof of
  Prop. 6.1 (formal uniqueness, conditional on Lemma R and Lemma U_m), Remark 6.2 (replaces a constructor claim failing for equal orders); Prop. 6.4(b)
  only as Remark 6.3(b) with the hostile fix; book locators unchecked); source, STATUS, code committed, main.pdf held back; paper audits launched.
  Paper audits: 1 PASS WITH FIXES (5 wording: scope of the missing step; Lemma U_m; 'heuristically'); 2 PASS (no required fix). Revision 1
  (08:42 PT; md5 4131ea25… / 68760f41…; 15 pp.); both confirmations PASS → **PAPER FINAL** (Paper 89; 08:45 PT; 15 pp.).
- central-section-perimeters (N114, Gardner Problem 7.6 existence: constant perimeters of central sections): note-writer + constructor A
  (bc-c126bb3c…). Mechanism: linearization = Funk transform (injective on even functions) ⟹ formal families trivial, finite-dimensional
  local theorem; attack the derivative loss for genuine local rigidity; bodies of revolution.
  Constructor A done (06:56 PT; unaudited): Lemma X (X-ray transform on SS² gains ½ derivative, C_X = 14.57); Theorem A (C²-local
  uniqueness: even ρ_1, ρ_2 with |∇ρ_i|, |∇²ρ_i| ≤ 0.1 min ρ and equal section perimeters coincide; stability; integration by parts along great
  circles removes the derivative loss) ⟹ constant perimeter + ‖ρ/r − 1‖_{C²} ≤ 0.09 ⟹ ball (also local uniqueness for N115); C² families
  trivial (analytic: Rusu 2008); Theorem B (bodies of revolution: C¹ or convex ⟹ ball); Theorem C (non-convex Lipschitz star bodies of
  revolution near the ball with constant perimeters: convexity essential); missing: curvature control for convex Hausdorff-near solutions.
  Hostile A (bc-a2fb6543…) and blind A (level 1, bc-4f7e10d9…; R1–R5) launched.
  Hostile A (07:24 PT): no fatal or serious; §1, Lemma X, §4, §5, numerics VALID; Thm A (notation; margin 0.9847 < 1 rigorous), Thm B/B′
  ('locally Lipschitz'), Thm C (write out local existence/a priori bound) VALID WITH FIXES; novelty: Thm A, C new; Lemma X method standard
  (sharp constant 2π); Thm B C¹ case known (HNRZ). Blind A (07:27 PT; level 1): R1–R5 proved (C_X ≤ 6.60; stability ≤ 0.2772; my paraphrase
  'is rB' corrected to (c/2π)B). **VERIFIED → N114 PARTIAL, N115 PARTIAL (modest)** (07:28 PT; AUDIT.md; problems.yaml, both sheets, NOTE
  updated; README rebuilt). Paper writer launched (paper/central-section-perimeters/).
  Paper v1 drafted (08:14 PT; 18 pp.; md5 99972c41… / e4a21aaf…; clean build; flagged new items: zone-local Remark 5.10, Theorem C existence for
  general fold height, δ² ≤ 0.0429 (stability 0.2743 vs stated 0.2772), proof of Corollary 4.3; blind's K bound off in the 7th digit (paper uses
  K ≤ 1.103); Lemma 3.5 exact computation l ≤ 200 (not needed for uniqueness); HNRZ unseen; some bibliography from memory); source, STATUS, code
  committed, main.pdf held back; paper audits launched.
  Paper audits: 1 PASS WITH FIXES (11: B(201) digit, 0.2743 vs 0.2772, origin-symmetric ×2, abstract wording ×3, Remark 6.4 control, §8.1, §8.2,
  Gardner attribution (2017 slides: star bodies), GN18); 2 PASS WITH FIXES (9, overlapping; state 0.2743; Theorem C bodies not C¹; Remark 6.4 range).
  Revision 1 merged (08:51 PT; md5 3df6f501… / 1cc0446c…; 18 pp.); both confirmations PASS → **PAPER FINAL** (Paper 90; 08:56 PT; 18 pp.).
- mps-inequality (N138, third pass): constructor C (bc-3be42929…): numerical/rigorous search for a counterexample at the critical length
  among sets with many non-integer gaps (a negative answer needs unboundedly many); otherwise extend Corollary E (k-independent constants).
  Constructor C done (06:57 PT; unaudited): no counterexample (large search; free optimum = tapered dilation, ratio to the integer case
  0.568 → 0.549 for N = 128 → 512, extrapolated 0.4–0.5, suggesting C(1) ≈ C_Z/2 > 0); Theorem G (‖λ_k − λ_i‖ ≤ κ log(k/i) ⟹ ∫|f| ≥ W/166.9 at
  κ = 10⁻³; every gap may be non-integer); Theorem H + Corollary I (slowly twisted segments protected, C_H ≤ 583.7; a small constant needs
  ≥ 1/(583.7ρ) − 1 fast twist changes); Lemma M (endpoint model, interpretation heuristic); missing: an L¹ junction estimate at jump ½.
  Hostile C (bc-73f67fb4…) and blind C (level 1, bc-2d58df07…; R1–R3) launched.
  Hostile C (07:30 PT): no fatal or serious; G, H, I VALID WITH FIXES (constants check: 1/166.81, 583.65; lemma numbers 2.x → 6.x; no
  'equidistribution'); Lemma M VALID (one heuristic sentence false); numerics VALID WITH FIXES (0.964). Blind C (07:32 PT; level 1): R1–R3 proved
  with better constants (1/66.46; 272.68; κ < 0.0336). **VERIFIED → N138 PARTIAL (stronger), third round** (07:32 PT; AUDIT.md; problems.yaml,
  sheet item (vi), NOTE updated; README rebuilt). Paper v3 writer launched.
  Paper v3 drafted (08:18 PT; 25 pp.; md5 bd1c0749… / 899a7bed…; clean build; uses the blind's constants 1/66.46, 272.68 (verified by the writer);
  §7 follows the blind proof (unaudited in this form); constructor's recorded 1/166.8, 583.65 corrected to 1/166.82, 583.66 (AUDIT.md note); a
  constructor numerics claim contradicted by its logs, not used; Remark 7.11: 0.25 vs ρ₀; dense_C.py, free_check.py need JSON inputs not shipped);
  source, STATUS, code committed, main.pdf held back; paper audits v3 launched.
  Paper v3 audits: 1 PASS WITH FIXES (6 + code: '≤' at κ = 0, κ range, 'may be unbounded', credits, §8.6 log_mellin 0.607, gap range;
  ship JSON inputs); 2 PASS WITH FIXES (5: κ < 0.010598, Remark 7.8 C(1+δ_N) → C(1), Remark 7.9 growth, gap range, ship JSON + paths).
  Revision 1 merged (09:05 PT; md5 660a188a… / 90f3fd73…; 25 pp.; three JSON inputs shipped); confirmations launched.
  Confirmations: audit 1 PASS; audit 2 FAIL (one point: §1.6 credits must name the sets {j + κ log j}). Revision 2 (09:12 PT; md5 2295cd4f… /
  ffcef49c…); both confirmations of revision 2 PASS → **PAPER v3 FINAL** (09:14 PT; 25 pp.).

## Twenty-fifth wave (launched 2026-12-09 07:01 PT; ~3 h time box, ≤ 2 cores at nice 10; all STILL OPEN)
- bounded-onb-exponentials (N187, fourth pass): constructor D (bc-d03ae134…): the open two-cluster test case {0..n−1} ∪ {D..D+m−1}, D ≍ n
  (C-good pair uniformly, or an obstruction); partial targets m fixed, m = 2, 3, D ≥ (1+c)(n+m).
  Constructor D done (08:23 PT; unaudited): m = 2 with C = 8.88 for all n, D; m = 3 with C = 5266; fixed m, D ≥ (1+ε)(n+m)/√2 explicit C(m,ε);
  every fixed m, all n, D: a C(m)-good pair (non-explicit; analytic continuation of J_{ν+1}/J_ν in ν via Worpitzky + Cauchy estimates), hence
  C(min(n,m)) by swapping; numerics: slow growth for m = n (1.69, 1.89, 2.19 at n = 32, 64, 128); missing: a bounded ONB of the remainder
  space for m ≍ n. Hostile D (bc-d9027b48…) and blind D (level 1, bc-32463230…; R1–R4) launched.
  Hostile D (08:56 PT): no fatal or serious; items 1–5 (Lemma S, R1/R2 + node spacing, Thm 1 C = 8.88, Thm 2, Lemma E/HD₃/Thm 3) VALID; Thm 4,
  Cor 4′, swap, numerics VALID WITH FIXES (citations DLMF 10.10.2, Worpitzky, Muldoon; kernel-density range); novelty: Thms 1–4 new. Blind D level 1
  (09:55 PT): R1 proved (C = 177; qualitative), R4 proved (in the e^{iDx} normalisation, which implies my statement's e^{2πiDx} reading), R2, R3 not
  reconstructed (missing ℓ¹ bound on remainder coefficients for D ≲ n). Level 2 launched (09:57 PT; blind_statements_D_level2.md: Lemmas S, R1,
  H, E, HD₃, A, T, Z, HD_m statements).
  Blind D level 2 (10:12 PT): every lemma proved (Lemma A needs ρ ≤ (1−θ)/2, met by ρ = (1−θ)/3), R2 proved (C = 2190), R3 proved (qualitative).
  **VERIFIED → N187 PARTIAL (stronger), fourth pass: every fixed m, uniformly in n, D** (10:13 PT; AUDIT.md; problems.yaml, sheet item (7), NOTE;
  README rebuilt). Paper v3 writer launched.
  Paper v3 drafted (10:49 PT; 28 pp.; md5 2da3a2b8… / 56d449f6…; clean build; flagged: Landau (not Muldoon) for fixed-argument monotonicity;
  Borwein–Erdélyi now in proofs (not read); blind's constants quoted without proofs; C(m) non-explicit for m ≥ 4; √n ℓ¹ growth from n = 32, 64 only;
  paper calls the fourth pass 'third'); source, STATUS, code committed, main.pdf held back; paper audits v3 launched.
  Paper audit 1 v3 (11:22 PT, bc-7a2d8e6b…): PASS WITH FIXES (17 replacements, compile-checked); no mathematical error in §7, all constants
  reproduce in ball arithmetic, reruns match. Key: [BE]'s theorem carries an extra 2^(1/2) at p = 2 (would give ≈ 7447, not 5266) — the constant-1
  form is BE's first step; prove it in Lemma 7.1(b) (five-line averaging argument supplied); 'only place' sentence corrected (BE also in §8 kernel bound,
  Remarks 2.6, 8.1); Landau not Muldoon; label the blind's constants unproved; explain pass numbering; §8 / Rem. 7.20(c) inferences numerical;
  roundings (649.49 → 649.50, 1.50 → 1.503; 0.560/2.054/1.168 down). Awaiting audit 2.
  Paper audit 2 v3 (11:28 PT, bc-39d734a2…): PASS WITH FIXES; §7 correct (Thm E: C < 8.8733; Thm G: 5265.65 < 5266). Fixes: α₂, α₃ rounded up →
  0.11958, 0.014126; 649.49 → 649.5; drop Muldoon; label blind's constants (2.86, 177, 10.72, T_i, 2190) unaudited/unproved; √n growth, 'cancellation
  needed', 'not uniform in m' as numerical evidence; four passes, not three; essential case min(n,m) → ∞; good-pair constants ≤ 1.503.
  Revision 1 sent to the v3 writer (bc-f91fc634…), merging both audits (incl. audit 1's constant-1 proof of (BE)).
  Revision 1 done (11:54 PT; 29 pp.; md5 65bc3400… / ae906f60…): all required fixes; deviations: 'Landau extends Muldoon' dropped (unverifiable) →
  'a related monotonicity'; ranges recomputed 1.292–1.391, 0.0067; Chebyshev block 'comes close to b_1.24' (actual 1.691188). Optional items skipped
  (sharper kernel constants, docstrings, 2 pt overfull boxes). Source committed (PDF held back); confirmation requests sent to both v3 auditors.
  Confirmations (12:09 PT): audit 2 PASS (constant-1 (BE) proof matches step (3) of [BE]; decimals and n₀ certified), audit 1 PASS → **PAPER v3 FINAL**
  (29 pp.; md5 65bc3400… / ae906f60…); main.pdf committed; sheet and README updated.
- flotation-homothety (N123, fourth pass): constructor D (bc-c4360804…): local rigidity near ellipses in C³ then C² (where does C⁴ enter
  Theorem C4? Proposition C′ already needs only C²).
  Constructor D done (09:53 PT; unaudited): C⁴ enters only via (E3), (E4); exact chord transport identities give C³ forms (‖λ²𝓔″‖ ≤ 1.635λd₃,
  osc(𝓔 − Ψ₂) ≤ 1.703λd₃; order λ sharp) ⟹ d₂ ≤ 100.75λd₃; C³ rigidity for ‖h_{AK} − 1‖_{C³} < 3.3·10⁻⁶(½ − D) and C² rigidity for
  ‖h_{AK} − 1‖_{C²} < 1.37·10⁻³(½ − D)², D ∈ (7/18, ½); obstruction symbol (uniform results need high frequencies); uniform C³ conditional on
  a tame cubic-remainder lemma (numerically ratio ≤ 0.213). Hostile D (bc-9320307b…) and blind D (bc-3cb65634…; R1–R4) launched.
  Blind D (10:24 PT; level 1): R1–R4 proved with better constants (0.6357, 0.9770; γ₃ = 5.3·10⁻⁶; γ₂ = 1.5·10⁻³). Hostile D (10:32 PT): VALID WITH
  FIXES, no fatal/serious; novelty: ANRSY gives C⁰ rigidity at fixed D, so new are the explicit (½−D)^k neighbourhoods, chord identities, sharp λ,
  obstruction. **VERIFIED (incremental) → N123 PARTIAL (stronger)** (10:33 PT; AUDIT.md; problems.yaml, sheet item (10), NOTE). Paper v4 not
  commissioned (incremental; time).
- bergman-angular-mass (N062, Marshall–Smith angular mass without univalence): note-writer + constructor A (bc-86f8abba…): explicit range of
  openings via Huang's Ortel–Smith theorem and an explicit bound on C₀; counterexample search; special classes (real coefficients, k-valent).
  Constructor A done (09:15 PT; unaudited): direct linear-moment bound δ(ε) ≥ (1 − (2C₀₀−1)cos ε)/(2C₀₀(1−cos ε)) (no quasiconformal input);
  C₀₀ ≤ 5.0543 (Forelli–Rudin kernels), C₀ ≤ 5.6114 ⟹ δ(ε) > 0 explicitly for ε > 83.70° (previously derivable ~85.6°, no numbers in MS99);
  linear-moment arguments cannot reach ε ≤ 30°; symmetric sectors (C2); bounded doubling (C3); polynomial infima positive; numerics: no
  counterexample (δ_96(30°) ≤ 0.0343, still decreasing); missing: the half-plane lemma. Hostile A (bc-3bba6ed0…) and blind A (bc-137c2d94…) launched.
  Blind A (09:38 PT; level 1): R1–R6 proved (C₀ < 5.0543, sharper; threshold 83.69699993°). Hostile A (09:59 PT): no fatal; A1, A3 VALID WITH FIXES,
  rest VALID; serious S1 (novelty): A1 is Ortel–Smith 1988 §2 in sharper form (their C < 7 gives 85.91°); new but incremental: constants, 83.70°, C2, A6.
  **VERIFIED → N062 PARTIAL (modest, incremental)** (10:01 PT; AUDIT.md; problems.yaml, sheet, NOTE updated; README rebuilt). Short paper writer launched.
  Paper v1 drafted (10:57 PT; 11 pp.; md5 02c691f8… / 38d55cea…; clean build; flagged: Theorem 1(b) C₀ < 5.0543 checked only by blind (writer reran
  certificate + independent quadrature); new items (recomputed Table 1, numerical C₀₀ ≥ 2.1457 witness, one-line comparison with Ortel–Smith); duality
  remark rests on Huang 1993 (proof not seen); Axler's survey not accessed; LP thresholds numerical only). Source, STATUS, code committed (main.pdf held
  back); paper audits v1 launched.
  Paper audit 1 (11:26 PT, bc-f45ad31f…): PASS WITH FIXES; all theorems and constants independently confirmed. Fixes: abstract — open range
  is every ε ≤ 83.69° (not just 'small sectors'); §7 — open for ε ≤ ε_C = 83.6968975…° (Thm 2 proves (83.6969°, 83.70°]); Table 1 caption 96.30° →
  96.31° (switch at 96.30300007°); §1.1 — MS99's '(1.1)' clashes with the paper's (1.1). OS88 and Axler not accessible. Awaiting audit 2.
  Paper audit 2 (11:38 PT, bc-099f4ea6…): PASS WITH FIXES; Thm 1(b) re-certified independently (ball arithmetic), 19 scripts reproduce. Fixes:
  §1.4 — Huang's unseen proof (Hu93) may contain the same sharp argument; abstract 'show no sign that δ(ε) vanishes' → 'do not decide whether δ(ε)
  vanishes'; §7 open only for ε ≤ 83.6968975…°; Table 1 caption 96.31°. Revision 1 sent to the writer (bc-2cd11322…), merging both audits.
  Revision 1 done (11:49 PT; 11 pp.; md5 d374b9de… / c2e33423…): all fixes applied; §7 phrased with C = inf g (g(α_*) would overstate the open range
  by < 10⁻¹⁸°; 83.6968975…° unchanged, certified in table_thm2.py). Source committed (PDF held back); confirmation requests sent to both auditors.
  Audit 2 confirmation (11:56 PT): PASS (all four fixes in; §7 C = inf g correct, certified, slightly sharper; one optional §9 wording note). Awaiting audit 1.
  Audit 1 confirmation (11:57 PT): PASS (ε_C = 83.69689757° independently certified). Both confirmations PASS → **PAPER FINAL** (Paper 91; 11:57 PT; 11 pp.;
  md5 d374b9de… / c2e33423…); main.pdf committed; sheet and README updated.

## Queue (checkpoint 08:30 PT)
- Load average 22 on 8 cores at this checkpoint (paper audits re-running scripts at nice 0, plus niced constructor searches); new waves deferred
  until the load drops. Next in line: barker-larman-planar (N116) constructor E — turn the verified ε-counterexample (defect ≤ 2.7·10⁻⁹¹, M256
  body) into an exact counterexample by a Newton–Kantorovich argument with explicit constants in an analytic (Gevrey/analytic-strip) class
  (Nash–Moser-lite; the tiny residual may close the scheme), computer-assisted; and a third pass on reflectionless-products (N060, half-line
  measures with growth between R^β and R^(1+β/2)).
- Launched 09:17 PT (load back to 0.1): barker-larman-planar (N116) constructor E (bc-28cb302a…; L*₂ uniform truncation lemma first, then an
  a-posteriori Nash–Moser with explicit constants; an exact counterexample would answer N116) and reflectionless-products (N060) third pass
  (bc-0fc87e20…; half-line classification for intermediate growth, or a non-product reflectionless measure).
  N060 constructor C done (10:21 PT; unaudited): C1 — for every λ > 1 a unique κ* makes Σ_j λ^{jκ*}σ_{λ^j} (concentric spheres) reflectionless:
  rotation-invariant, not a rigid image of a product ⟹ Problem prob:nonproduct answered negatively; C3 — κ* continuous with range (1, 1+β): every growth
  exponent in (d, d+β) occurs; C5 — Theorem L's exponents lie in (1+β/2, 1+β); C6 — self-similar half-line measures with (H1) need κ ≥ 1+β/2, equality
  only for c t₊^{β/2} dt (Conjecture conj:growth in this class). Hostile C (bc-e596f815…) and blind C (bc-78cfaa5d…; R1–R4) launched.
  Hostile C done (10:54 PT): no fatal, no serious; items 1, 2, 3, 5, 7 VALID; 4 VALID WITH FIXES (m1: Lemma 4.1(b) must read |φ^(m)(u)| ≤ Cu^(−s−m),
  m = 0, 1, 2 — the proof gives it); 6 VALID WITH FIXES (m3: the C6 summary must carry the (H1) qualifier); m2 rename c_β; m5 annotate two code outputs
  (Mellin offset; truncated Poisson sums); m4 closes Remark 7.4 — for κ_D < κ < 1+β, μ_{λ,κ} is reflectionless iff κ = κ*(λ) (one-sphere test function);
  novelty provisional (no prior concentric-sphere / non-product example found). Awaiting blind C before the verdict.
  Blind C done (11:43 PT): R1–R4 all proved at level 1, no extra hypotheses (R1 via strict monotonicity of Σ_λ and Poisson summation Σ_λ(1) > 0;
  R4 energy identity on Fourier modes + Re M > 0 on (β, 1+β/2]; R3 corollary). **VERIFIED → N060 third pass** (AUDIT.md verdict; non-product
  reflectionless measures exist; growth exponents (d, d+β); Theorem L exponents in (1+β/2, 1+β); conj:growth for self-similar half-line measures);
  N060 stays PARTIAL (stronger); problems.yaml, sheet items (11)–(14), NOTE, README updated; paper v3 writer launched.
  Paper v3 drafted (12:31 PT; 42 pp.; md5 cdec107c… / f1a18bd4…; clean build; title now ends '…and concentric spheres'; flagged: Remark 9.6 hostile-only;
  Landkof section/DOI and DLMF 5.11.9 wording unverified; writer's own write-ups of Lemma 10.2, Prop. 9.5(a), Theorem P; numerical: κ* increasing, D unique
  zero). Source, STATUS, code committed (PDF held back); paper audits v3 launched.
  Paper audit 1 v3 (13:15 PT, bc-e9732500…): PASS WITH FIXES (wording only): F1 abstract ('conjectured' → asked in v2; drop 'mild' for (H1)); F2 define ω₀
  for d = 2 (n ≥ 1, ω₀ = 2); F3 §11.3(n) quantity from the two Fourier modes; F4 §1.6 credit Poisson summation (not Fejér) to the blind. Remark 9.6, citations,
  reruns, build all fine. Awaiting audit 2.
  Paper audit 2 v3 (13:20 PT, bc-0fffd476…): PASS WITH FIXES; Theorems N, P, Q, S correct; Remark 9.6 confirmed; seven new scripts reproduce. Fixes:
  R1 define ω_(n−1) for n ≥ 1 (ω₀ = 2); R2 abstract — delete 'that are not self-similar' (Theorem S needs (H1) for κ ≥ β); R3 §1.7 — delete 'and not
  self-similar', replace 'settles the self-similar case' by the lower bound cR^(1+β/2) (under (H1) if κ ≥ β); R4 §11.3(m) grid on the closed strip.
  Revision 1 sent to the v3 writer (bc-d1802589…), merging both audits.
  Revision 1 done (13:24 PT; 42 pp.; md5 38e02480… / ef982c08…): all eight required fixes as written; plus audit 1's optional S2 (Im z range
  [−10⁵, −10⁻⁶]). Source committed (PDF held back); confirmation requests sent to both v3 auditors.
  Audit 1 confirmation (13:27 PT): PASS (rebuild identical to main.pdf; scope accurate). Awaiting audit 2.
  Audit 2 confirmation (13:28 PT): PASS → **PAPER v3 FINAL** (42 pp.; md5 38e02480… / ef982c08…); main.pdf committed; sheet and README updated.
  N116 constructor E done (10:45 PT): exact counterexample NOT proved; reductions (fold constraint = hyperplane; one drift equation), conditional route
  via Ekeland–Séré + uniform tame right inverse, high-band non-invariance at a fixed body (modulo an uncertified monotonicity); recorded unaudited in
  AUDIT.md; no audit commissioned; N116 status unchanged.

## Twenty-sixth wave (launched 2026-12-09 10:04 PT; ~3 h time box, ≤ 2 cores at nice 10, save within 20 min; all STILL OPEN)
- ad-regular-zbar-kernel (N053, third pass): constructor C (bc-fe8d1b19…): self-similar sets with touching cells (OSC), else a non-self-similar class.
  Constructor C done (11:38 PT; unaudited; 1543 lines, V8): Thm C — Theorems A and B extend to every OSC self-similar 1-set not in a line (touching
  cells; any G; whole span); among OSC 1-sets T_K bounded iff E in a line; Thm C-GD (graph-directed SOSC); Thm D blow-up principle ⟹ Cor. D′/D‴
  (Moran sets with a periodic point in the orbit closure; a.e. random Moran set); Thm E — T_K unbounded on every finitely-patterned uniformly SSC
  Moran set (any pattern sequence; non-stationary Livšic + cone separation); Thm F — touching Moran sets (uniform OSC + SOSC + non-collinear limits);
  T4/T4R integrals certified. Missing (L4): twist averaging for non-stationary sets. Blind statements C (R1–R6); hostile C and blind C launched.
  Hostile C done (12:17 PT, bc-be4f58ef…): no fatal/serious. VALID: Thms C, D (+ D′–D‴), E; VALID WITH FIXES: C-GD, F, Lemmas F.0, F.2–F.4, 11.5′
  (key: Lemma F.3 proved only for backward paths with infinitely many special letters — restrict F.3, 11.5′ and the proof of F to those paths); nine
  further minor (constants, notation, citations, wording); §10 numerics confirmed at 40 digits. Novelty: E, F, C-GD, C under OSC, 'bounded iff collinear'
  new AFAWCT; D and the Livšic steps known in substance. Awaiting blind C.
- rademacher-exponent (N080, fourth pass): constructor D (bc-9f1d01a7…): the distributional inequality with exponent 3 for all subsets, or a
  larger class / an obstruction / a lower-bound search.
  Constructor D done (11:38 PT; unaudited): (DI₃) for all sets NOT proved. [proved] D2 — one-polynomial-side products: sections taking ≤ K values
  (either variable) ⟹ exp(C L(L+log K)); threshold sets power 2; D11 — θ-sections depending on ≤ s varying signs (b = 0): 10(A/ν)^(2s+2); D12 — ≤ s arcs
  per ω-section ⟹ product ν/2 × ν/(5s) (re-proves Cor. 9.2 elementarily); D13 — spectrum in a window/AP of length N, every E: exp(C log(12/ν) log(20AN/ν))
  ⟹ a counterexample needs spectral spread ≥ exp(cL^(κ−1)); D3/D4 twisted products on windows; D5 log N necessary; D6 twisted fat Cantor sets have no
  product subsets; D8 VC-dim-2 example without large products; D9 conditional on (†). [numerical] best sets log ratio ≈ log²(1/μ). Missing: worst-rotation
  Turán lemma. Blind statements D (R1–R8); hostile D and blind D launched.
  Blind D done (12:02 PT, bc-a85e5236…; level 1): R1–R7 proved with every stated constant, none false; better constants R1(c) 4A, R1(d) 8AK, R3
  m(I) ≥ ν/(4s) and 8As, R4 8AN (sections rearranged into sublevel sets with ≤ N−1 arcs; rotation averaging; Theorem 1.6 with b = 0), R5(a) 3.21; R1(d)
  needed a definition of 'piecewise threshold set'. R8 only partly: for μ₀ < 1 the natural construction has an empty section (one family has VC dim 3);
  holds for μ₀ = 1, for μ₀ ≤ (q+1)/q² (incidence construction), or with empty sections excluded. Awaiting hostile D.
  Hostile D done (12:05 PT, bc-298afb70…): no fatal; S1 (serious in kind, harmless): D8 VC dim ≤ 3 when μ₀ < 1; M1–M10 one-line fixes; D13 adds most.
  **VERIFIED → N080 fourth pass** (12:07 PT; AUDIT.md verdict; D13, D11, D2, D12, D3/D4, D5, D6, D8 fixed; D9 conditional); N080 stays PARTIAL (stronger);
  problems.yaml, sheet item (5), README updated; paper v4 writer launched.
  Paper v4 drafted (12:41 PT; 47 pp.; md5 476d5ab6… / 207eeea8…; check_v4.py 48 checks pass; flagged: Lemma 11.7 gives 3ν/4 → log(8/ν); Thm 1.7(b)
  (8AN) and constants in Cor. 11.22, Rem. 11.9(ii) are the writer's derivations; D9 (Prop. 13.7) conditional; Haemers cited via DSV; §12 reports 44 atom
  cases (not 60); † items one audit pass only). Source, STATUS, code committed (PDF held back); paper audits v4 launched.
  Paper audit 1 v4 (13:06 PT, bc-09eebe40…): PASS WITH FIXES (R1–R11): Prop. 11.20 restatements omit the absolutely-continuous-twist hypothesis (R3 also
  b = 0); spectrum claims need 'together with 0'; π²g³/6 is the smallest value found; §12 numerics are the constructor's (50-digit), 44 runs = 32 distinct
  cases, 14–26 starts per measure, winning-set description corrected; [FPS] mis-cited for projective planes. check_v4.py byte-identical. Awaiting audit 2.
  Paper audit 2 v4 (13:11 PT, bc-0e5f0cfc…): PASS WITH FIXES (three wording fixes: [FPS] cited for its random construction, not projective planes;
  §12 arbitrary-set description (coefficients near-binomial up to 11%; extra pieces also at μ = 2⁻⁵; sections not arcs at 2⁻⁹, 2⁻¹⁰); 44 runs = 32 distinct
  (s, N, g)). Revision 1 sent to the v4 writer (bc-5835cc59…), merging both audits.
  Revision 1 done (13:24 PT; 48 pp.; md5 232e604b… / 9017d084…): deviations — R10/F2 merged per code outputs (arcs need a rotation; X₊ one arc at
  2⁻⁹; error bound 4%, not 5%); R11(b) used instead of F1 (avoids an uncited 'standard example'); optional O5, O6 skipped. Source committed (PDF held
  back); confirmation requests sent to both v4 auditors.
  Audit 2 confirmation (13:33 PT): PASS (deviations match code outputs; no new error). Awaiting audit 1.
  Audit 1 confirmation (13:34 PT): PASS → **PAPER v4 FINAL** (48 pp.; md5 232e604b… / 9017d084…); main.pdf committed; sheet and README updated.
- boundary-doubling-lipschitz (N099, third pass): constructor C (bc-f0d0d06e…): log-spiral vertices (Mellin–Floquet spectral gap), then C¹ in ℝ³.
  Constructor C done (12:01 PT; unaudited; 661 lines): Thm S (pencil spectrum in a double sector of half-angle θ_* = arctan(|β|m_X), |Re μ| ≥ γ₁,
  resolvent bounds), Thm X (Mellin–Floquet expansion), Thm D (dichotomy: bounded doubling index unless infinite-order vanishing), Thm U + Cor. U.1
  (|β|m_X < 1 ⟹ S(h) < ∞ at log-spiral vertices, any Lipschitz constant), Thm U′ gauge form + Props 4.6–4.7 + Cor. 4.8 (beyond U when
  (min ψ)₊ < (max ψ)₊; method limit |β| < (1+(max ψ)₊²)^(1/2)), Cor. 4.9 computer-assisted (ψ = 0.3+0.5cos2x, |β| ≤ 1.15), Prop. P (exact modes with
  periodic non-monotone doubling index); C¹ (ω = 1/log log): non-rotating models only. Missing Lemma M (Paley–Wiener / completeness for the pencil at
  large twist). Blind statements C (R1–R6); hostile C and blind C launched.
  Hostile C done (12:34 PT, bc-733be642…): VALID WITH FIXES, no fatal/serious; nine minor (§0 restatements of X, D; Cor. 4.9 covering and rounding notes;
  Lemma 5.1 regularity citation; §8(a) cite the paper's Theorem E and cor:iterE; Agmon–Nirenberg precedent). Cor. 4.9 certificate reruns identically and
  independently re-certified (sup τ_g ≤ 0.981 < 1). Novelty: proofs of X and U known in substance (Agmon–Nirenberg 1963, Kondrat'ev, Keldysh); statements
  S, D, U, U′, U.1, 4.6–4.9, P new AFAWCT. Awaiting blind C.
  Blind C done (12:59 PT, bc-7632a64a…): R1–R6 proved (R5 by double-precision check with rounding allowances; the angle enters only via Phragmén–Lindelöf
  on the order-≤ 2 resolvent); minor: R2(i) limit is a log-ratio of trigonometric polynomials; R6 at ν = 0 needs Re φ ≢ 0. **VERIFIED → N099 third pass**
  (13:01 PT; AUDIT.md verdict; Problem 3 positive for moderately twisted log-spiral cones); N099 stays PARTIAL (stronger); YAML, sheet item (6), NOTE,
  README updated; paper v3 writer launched.
  Paper v3 drafted (13:45 PT; 35 pp.; md5 fe31f3e6… / 14866729…; clean build; flagged: Lemma 10.11 (trigonometric windows) has a NEW proof — the
  constructor's 'positive almost periodic ⟹ positive infimum' is false (2 − cos s − cos(√2 s + 1)); the paper uses the Gram matrix of e^(iν_k u) on (0,1);
  not covered by the three passes; Lemma 10.17 repackaged; Theorem D renamed Theorem Y; book theorem numbers unchecked; Prop. D hostile-only + v1 paper
  audits; Prop. P non-monotone example numerical). Source, STATUS, code committed (PDF held back); paper audits v3 launched.
  Paper audit 2 v3 (14:11 PT, bc-6fbcdbbb…): PASS WITH FIXES; §10 proofs hold; certificates byte-identical. CORRECTION to the writer's flag (and to the
  note above): the constructor's Lemma 3.2 proof was a complete torus-compactness argument (phases converge on a subsequence; the limit trigonometric
  polynomial vanishes on an interval, so all q_k = 0), accepted by both checks — the writer misread it as the false almost-periodic claim; the paper's
  Gram-matrix proof only adds the explicit constant g₀. Fixes: §1.6 reword ('replaces an incomplete argument' is false); §1.4 cite [Ke] for Keldysh's
  completeness theorem (see also [Ma]). Awaiting audit 1.
  Paper audit 1 v3 (14:13 PT, bc-f1296633…): PASS WITH FIXES; mathematics correct incl. Lemma 10.11; certificates reproduce. Fixes: R1 §1.6 original proof
  complete; R2 Cor. 10.23(a) cross-product check is double precision, not exact; R3 Remark 11.1 rotating-tilt Euler defect omits −|y′|²φ′ψ and 'Cor. 9.5 does
  not apply' shown only in those coordinates; R4 [GGK] Chs. IX and XI; R5 overfull 2.48pt box (Prop. P); R6 cite [Ke]. Revision 1 sent to the v3 writer
  (bc-d682f29c…), merging both audits.
  Revision 1 done (14:21 PT; 36 pp.; md5 71dd587d… / 332149ad…): every required fix as written; audit 1's optional pass-2 sentence adapted (blind B's
  Cor. F.1 constant explicit); v3 audits noted in §1.6. Source committed (PDF held back); confirmation requests sent to both v3 auditors.
  Audit 1 confirmation (14:26 PT): PASS (R1–R6 correct; merged audit-2 changes and pass-2 sentence accurate). Awaiting audit 2.
  Audit 2 confirmation (14:27 PT): PASS → **PAPER v3 FINAL** (36 pp.; md5 71dd587d… / 332149ad…); main.pdf committed; sheet and README updated.
- heat-smoothing-real (N213, Mendel–Naor heat smoothing, real case): note-writer + constructor A (bc-54243146…): large-time regime via
  hypercontractivity, special classes (symmetric, few coordinates, d ≥ n − O(1)), numerics.
  Constructor A done (11:20 PT; unaudited): constant-one form NOT proved. [proved] Thm 0.3: (W) ⟹ (C2) via sectoriality (Cauchy contour; C_p, κ_p
  explicit) — (W) and (C2) are one conjecture; Lemma 3.8 (Clarkson splitting ‖Δg‖^r + ‖(n−Δ)g‖^r ≤ n^r‖g‖^r) + reflection f = w_[n]g give Thm 3.9 /
  Cor. 3.10: for d ≥ θn, (W) ⟺ (C1) ⟺ (C2) ⟺ ‖Δg‖_p ≤ (1−c)n‖g‖_p on degree ≤ (1−θ)n; top tails: K_p^(n−d)e^(−dt) (Thm 3.2), (C1) with c = 1/2 for
  n − d ≤ (n/20)^(1/α_p) (Thm 3.3, via IN Cor. 1.3), any Banach space 2^(n−d)e^(−dt) and n − d ≤ √(n/2) (Thm 3.4; L^∞ limit, Rem. 3.4′); narrow spectrum
  any Banach space T_m(3)e^(−dt/2) (Thm 3.5); large time e^(−d(t−t_p)) KNOWN. [numerical] no counterexample n ≤ 12; symmetric worst case d ≍ n,
  W_6/d = 0.367 at n = 1600. Missing lemma (L1): ‖Δg‖_p ≤ (1−c)n‖g‖_p for deg g ≤ εn. Blind statements A (R1–R9) written; hostile A and blind A launched.
  Blind A done (11:45 PT, bc-3f3261ea…; level 1): R1–R9 reconstructed, none false. R1 constants exactly as claimed with Stein's sector π·min(1/p,1/p′)
  (Stein 1970, Ch. III, Thm 1; Liskevich–Perelmuter gives better constants; real V needs complexification); R3: (C1) constant
  θ^(−1)[1 − (1 − (c′θ)^r)^(1/r)] ≥ c′^r θ^(r−1)/r, all four statements equivalent; R8 stronger: the L^∞ Bernstein sup equals n once
  k ≥ π/(2 arcsin n^(−1/2)) (the literal (1+o(1)) reading only numerical). Awaiting hostile A.
  Hostile A done (11:49 PT, bc-25f27528…): no fatal/serious; M1 real→complex transfer in Thm 0.3 (or the simpler disc/Cauchy proof, C = 2, c = (ln2/2) sin ω_p c′),
  M2 rename ω_p, M3 false intermediate inequality in Cor. 3.10 (constant holds), M4 juntas with n → m, M5 small-k half of Remark 3.4′, M6 numerics wording;
  exact rational arithmetic upgrades p = 6: c′ ≤ 0.3673 in (W), (C1) with HMO rate 10/26 fails. Novelty: Thm 0.3 known in substance; Lemma 3.8 / Thm 3.9 /
  Cor. 3.10 / Thm 3.5 statement new AFAWCT (elementary). **VERIFIED → N213 PARTIAL (modest)** (11:52 PT; AUDIT.md created; problems.yaml, sheet, NOTE,
  README updated). Paper v1 writer launched.
  Paper v1 drafted (12:16 PT; 12 pp.; md5 bda048eb… / bdb9bd7a…; clean build; certificates rerun identically; flagged: exact_p6_poincare.py is the
  ':P' mode of exact_p6_check.py; certified vectors regenerated per run; six-digit bounds (0.36722, 0.361404), sector closed form and Krawtchouk check new and
  unaudited; some bibliography titles from memory). Source, STATUS, code committed (PDF held back); paper audits launched.
  Paper audit 2 (12:44 PT, bc-91c0cbc8…): PASS WITH FIXES; mathematics and constants check out; p = 6 certificates exact, rerun and independently
  confirmed. Fixes: HMO17 Theorem 1.2 (not 1.1); the constant-one bound (eq:EI) for all p > 1 is [EI20, Thm 11] ([IN22, Cor. 1.1] is the weaker form); add ‡
  to the min-comparison and B_p(1) = 1 remarks after Theorem E; add † to Prop. 7.1. Awaiting audit 1.
  Paper audit 1 (12:48 PT, bc-e8e87c7f…): PASS WITH FIXES; proofs check out; p = 6 certificate reruns identically, independent exact check confirms.
  Fixes: HMO17 Thm 1.2 (+ arXiv-numbering note, pages); (1.1) for all p > 1 is [EI20, Thm 11] (proof uses IN22), not [IN22, Cor. 1.1]; Remark 3.1
  'better constants' false for 1.9495 < p < 2.0532; Table 1 caption wrong for four rows (values given). Revision 1 sent to the writer (bc-cd9b9762…).
  Revision 1 done (13:04 PT; 12 pp.; md5 4309da22… / 23337c18…): all required fixes; R3 with the exact crossover (p < 1.94949… or p > 2.05319…); R2
  merges both wordings; skipped optional S8 (would alter the certified script) and a DOI. Source committed (PDF held back); confirmations requested.
  Audit 1 confirmation (13:14 PT): PASS (crossover recomputes exactly; table1_quantiles.py matches; ‡/† correct). Awaiting audit 2.
  Audit 2 confirmation (13:18 PT): PASS → **PAPER FINAL** (Paper 92; 12 pp.; md5 4309da22… / 23337c18…); main.pdf committed; sheet and README updated.

## Twenty-seventh wave (launched 2026-12-09 11:35 PT; ~3 h time box, ≤ 2 cores at nice 10, save within 20 min; both STILL OPEN, never attempted)
- uncentered-maximal-dimension (N029 = P107-Q1, dimension dependence of A(n,p,λ) − 1): note-writer + constructor A (bc-d423204c…): numerics for
  cube/ball uncentered operators as n grows (decide decay vs dimension-free), then dimension-free lower bounds (all f, or indicators / radial /
  cube-symmetric / products), constructions, quantitative λ → 0.
  Constructor A done (12:47 PT; unaudited): question (a) NOT settled. [proved] Prop. 2.1 — cubes: c_cube(n+1,p) ≤ c_cube(n,p) ≤ p/(p−1), so ε* cannot
  grow with n (monotonicity new AFAWCT); Thm 3.3 — conditional on the fractional partition lemma FPL_n (every voxel set has a fractional partition by
  cubes meeting its boundary): ∫_(Mf>t) f ≤ t|{Mf>t}|, hence ε*_cube = (p/(p−1))^(1/p) − 1 exactly in every dimension; Prop. 4.1 — K-radial
  non-increasing f: ratio ≥ p/(p−1); Prop. 4.3 — products grow exponentially (cubes); balls: radial ≥ 2^(n/2−p), slabs ≥ 2^(−p)√((n+2)/2) — conjecture
  c_ball → ∞; Lemma 7.2 M_λ ≥ ((1+λ)/2)^n M_1; Prop. 7.3 balls n ≥ 3, p > n/(n−2): ε* ≤ (n−2)λ + O(n²λ²). [numerical] FPL on 453 voxel sets (exact
  partitions for 93). Missing: FPL_n. Blind statements A (R1–R7); hostile A and blind A launched.
  Blind A done (13:21 PT, bc-7d4e0c52…; level 1): R1–R7 reconstructed, none false, no extra hypothesis (R2 needs |∂{Mf>t}| = 0, true for all but
  countably many t; limit argument for the rest; FPL_{1,1} holds). FPL_{2,1} plausible: 846 voxel sets in ℝ² (and 8 in ℝ³) split exactly into boundary-
  touching squares/cubes (evidence). Minor: in R7 the term (n/2)λ^(n−2) is redundant; R5(b)'s constant weak but correct. Awaiting hostile A.
  Hostile A done (13:50 PT, bc-23652438…): no [proved] claim false; S1 (serious, novelty): the partition lemma is the Bennett–Sharpley tiling problem —
  exact tilings fail (Trotter 1985: square with two tiny holes; polycube balls n ≥ 3), the fractional FPL survives 134 adversarial sets; m1–m10 minor.
  **VERIFIED → N029 PARTIAL (modest)** (13:52 PT; AUDIT.md created; problems.yaml, sheet, NOTE, README updated). Paper v1 writer launched.
  Paper v1 drafted (14:19 PT; 12 pp.; md5 e0cb2ad0… / 48462aef…; clean build; flagged: Trotter/Bennett–Sharpley content from the hostile's reading only;
  Bergh–Burenkov–Persson title unverified; Table 2 R_t at t = 1/2, 1/10 new (‡); MILP partitions floating-point (7 exact); copied hostile scripts edited only
  in import paths/docstrings). Source, STATUS, code committed (PDF held back; 5ee93ba5); paper audits launched.
  Paper audit 2 (15:10 PT, bc-5f3c5850…): PASS WITH FIXES (R1–R14, wording); no mathematical error; constants, 7/7 exact partitions and LP spot checks
  agree. Fixes: quote Trotter §4 verbatim; drop 'it is the motivation of' (Trotter states no inequality); qualify 'no quantitative bound as λ → 0'; credit
  Ivanisvili–Zbarsky for the centred inequality near p = 1; safe wording for Füredi–Loeb and Lerner 2010 '§4'; FPL needed only for the voxel sets V_j; soften
  four overstatements; hostile runs reused the original LP code; the 7 exact partitions were recomputed, not the stored ones. Awaiting audit 1.
  Paper audit 1 (15:12 PT, bc-a31f5758…): PASS WITH FIXES; proofs correct; reruns reproduce. Fixes: Trotter attribution F1–F6 (verbatim quote; do not
  overstate Bennett–Sharpley's intent; credit Ganter and Sands; Thm 5 proof omitted by Trotter; scale ratios / voxel count wording); §7.1 and abstract —
  R_p(1_B) grows faster than 2^(n/2), slab ratio 5 → 4.67; slab values at p = 4 are 0.3% high; 'recomputed' partitions; the 'previously recorded' bound is
  not from the literature. Revision 1 sent to the writer (bc-2ee9fa2c…), merging both audits.
  Revision 1 done (15:35 PT; 12 pp.; md5 37e0613f… / 023a17b6…): fixes merged; R14 per stored outputs (2 original, 4 hostile, 1 further set, as F7); R13
  'recomputed'; F8 credits the openness check. Source committed (PDF held back); confirmation requests sent to both auditors.
  Audit 1 confirmation (15:46 PT): PASS (F1–F11 correct; new scripts byte-identical). Awaiting audit 2.
  Audit 2 confirmation (15:49 PT): PASS → **PAPER FINAL** (Paper 93; 12 pp.; md5 37e0613f… / 023a17b6…); main.pdf committed; sheet and README updated.
- cantor-sums-measure (N190 = P058-Q3, Leb(C_a + C_b) > 0 in the mysterious region; Pisot λ): note-writer + constructor A (bc-5528a556…): exact
  literature map of interval results beyond thickness, computer-assisted interval certification (recurrent-compact-set criterion) for explicit
  pairs/boxes such as (1/4, 1/3), numerics for (b).
  Constructor A done (13:54 PT; unaudited): (1/4, 1/3) NOT certified. [proved, computer-assisted, exact rationals] explicit non-resonant pairs in the
  mysterious region with intervals: (1413/5000, 751/2000) and (283/1000, 3/8) (τ_aτ_b ≈ 0.98, d_a+d_b ≈ 1.256): C_a + C_b ⊇ [0.01, 1.98997]; C_a + λC_b has
  interior for every λ ≠ 0; an explicit box of half-width 10⁻⁷ around the first pair. Criterion = recurrent compact families (Moreira–Yoccoz / Pourbarat,
  known in substance). Novelty: explicit instances NEW AFAWCT but KNOWN in kind — all within 5·10⁻⁴ of Pourbarat's resonant stable-intersection pair
  (γ^(−40), γ^(−31)); every pair farther away collapsed. [proved] usc of λ ↦ Leb, invariance, dense G_δ (known in substance). [numerical] part (b): each
  coincidence 3^m/4^n cuts the measure ≈ 15% once, no decay. Missing: a recurrent family for (1/4, 1/3). Blind statements A (R1–R5); hostile A and blind A launched.
  Hostile A done (14:24 PT, bc-70a02acf…): no fatal/major mathematical error; Lemma 2.1, (V), Thm 3.1, Cor. 3.2, the (283/1000, 3/8) certificate, Thm 3.3
  VALID (certificates reproduce; independent exact checker passes); most serious: the verifiers do not reject the forbidden move (0,0) (a false certificate
  was accepted; shipped certificates do not use it — add assertions); minor: §5 density needs non-resonance, Thm 3.3 holds at every box point, three
  overstated sentences. Novelty: new only as explicit instances; the phenomenon is KNOWN from Pourbarat 2015 — NOT a partial answer to (a). Awaiting blind A.
  Blind A done (14:24 PT, bc-e4d8129b…): R1–R3, R5 proved (own exact checker: 0 failures over 1,209,834 child images; m6 box passes), R4 except 'P open'.
  **Verdict (14:25 PT): mathematics verified, novelty insufficient (known in kind, Pourbarat 2015) — N190 status unchanged (STILL OPEN, no progress
  claimed); no paper.** AUDIT.md and NOTE.md record it; problems.yaml and the sheet unchanged.

## Twenty-eighth wave (launched 2026-12-09 13:04 PT; ~3 h time box, ≤ 2 cores at nice 10; STILL OPEN, never attempted)
- projection-body-fixed-points (N108 = P068-Q2 / P076-Q2, fixed points of Π and Π² for d ≥ 3): note-writer + constructor A (bc-9187967e…). Starting
  observation: every prism C × I over a planar symmetric convex body C (in particular every cylinder) is a fixed point of Π; conjecture in ℝ³:
  ellipsoids and such prisms only. Attack: bodies of revolution (one-variable functional equation), local rigidity near the cube / cylinders,
  zonoids, smooth bodies; numerics.
  Constructor A done (14:07 PT; unaudited): [proved] (FP) ⟹ (P2) with c = |ΠK|/|K| (class reduction; not found stated); products of segments, planar
  bodies and balls solve (FP) (prism constant 4); Weil's theorem for zonotopes/polytopes in every dimension via a matroid (Greene) argument (result known,
  proof new); ℝ³ trichotomy for finitely many atoms (strictly convex / prism / mixed types); exclusions Z + C, Z + I, Z + C + I; bodies of revolution
  solving (P2) are cylinders or strictly convex (new); cylinder repels strictly convex summands, rate in [√2, π/2]. [numerical] strictly convex bodies of
  revolution: only ellipsoids. Missing Lemma S (strictly convex zonoid of revolution with ΠZ = diag(a,a,b)Z is an ellipsoid). Blind statements A (R1–R7);
  hostile A and blind A launched.
  Hostile A done (14:39 PT, bc-a9955fa6…): every [proved] claim VALID or VALID WITH FIXES; no fatal/serious math error. Serious (novelty): Thm 2.2's
  matroid proof KNOWN IN SUBSTANCE (Weil 1971 counts zonotope facets, equality via real projective incidence); moderate: §5 '[proved, formal]' → [formal],
  one first-variation sub-claim fails for general perturbations; minor: degenerate cases in Lemma 3.1, Cor. 1.4, citations, two numbers. r(L) ≈ √2 supported
  independently. Novelty: Thms 3.3, 3.5, 4.1, Cor. 3.6, Prop. 4.2 NEW AFAWCT; Prop. 1.5 KNOWN IN SUBSTANCE. Awaiting blind A.
  Blind A done (14:40 PT, bc-7c7c913a…): R1–R7 reconstructed, no counterexample (R6 sharpened; T = diag(aU, b); r(L) = √2 numerically). **VERIFIED → N108
  PARTIAL (modest)** (14:40 PT; AUDIT.md created; problems.yaml, sheet, NOTE, README updated). Paper v1 writer launched.
  Paper v1 drafted (15:27 PT; 15 pp.; md5 66084da6… / f38137b7…; clean build; flagged: Weil 1971 and Chen–Feng–Li–Xi–Xu not seen; Gardner/Schneider locators
  unchecked; dBE48, Pet71, Kol05 data from memory; two new arguments (face lemma, Case B bookkeeping, ‡) checked by neither pass; r(L) = √2 numerical; cube
  remark formal). Source, STATUS, code committed (PDF held back); paper audits launched.
  Paper audit 1 (15:58 PT, bc-9be19671…): PASS WITH FIXES; face lemma and Case B correct (no gaps); 14 scripts reproduce. Fixes: F1 abstract 'nonzero
  zonoid' (Z = {0} gives a prism, which solves P2); F2 Theorem A (C_n): circles pass through a common atom, add the one-line proof; F3–F5 label r(L) = √2 and
  2.128 numerical, 'only ellipsoids were found'; F6 credit (Weil known, matroid proof known in substance). Awaiting audit 2.
  Paper audit 2 (16:02 PT, bc-059cfee6…): PASS WITH FIXES; no math error (‡ face lemma and Case B reproved). Fixes: Ortega-Moreno–Schuster prove balls only and
  exclude Π; Saroglou's Weil bodies exclude ball factors; Basterfield–Kelly about incidence spaces; drop Gardner 2006 (not searched); replace 'by
  approximation' (line 174) by a directional-derivative proof; 2.128 numerical; test_rev.txt timing line. Revision 1 sent to the writer (bc-05bcdc09…).
  Revision 1 done (16:09 PT; 15 pp.; md5 55510374… / f791835e…): all required fixes; 2.128 per audit 2's text; test_rev.txt not regenerated (timing varies;
  §8 states the exception); three optional suggestions applied. Source committed (PDF held back); confirmation requests sent to both auditors.
  Audit 1 confirmation (16:13 PT): PASS (F1–F6 in place; directional-derivative proof correct). Awaiting audit 2.
  Audit 2 confirmation (16:14 PT): PASS → **PAPER FINAL** (Paper 94; 15 pp.; md5 55510374… / f791835e…); main.pdf committed; sheet and README updated.

## Twenty-ninth wave (launched 2026-12-09 14:32 PT; ~3 h, ≤ 2 cores at nice 10; STILL OPEN)
- busemann-petty-5-8 (N112, N113 = fifth and eighth Busemann–Petty problems): note-writer + constructor A (bc-0ecae38c…): bodies of revolution (1D
  functional equations), structural facts, a quantitative local result, numerics.
  Constructor A done (16:03 PT; unaudited): both problems OPEN, no counterexample. [proved] kink balance — every face of a BP5 body is a point or a strictly
  convex facet (no polytopes, cylinders, double cones; C¹ ⟹ strictly convex; polytopes n ≥ 4 already Zhang 1999); [proved, given Caffarelli/Petty/MSY] BP8
  solutions C^∞₊, BP5 ∧ BP8 ⟹ ellipsoid, K and K° both BP5 ⟹ ellipsoid; ℝ⁴ bodies of revolution: strictly convex, endpoint curvatures and all jets agree with
  the same-axes ellipse, real-analytic ⟹ ellipsoid, Radon meridian ⟹ ellipsoid. [numerical] Conjecture S (Santaló monotonicity of I) implies BP5; 271/271
  tests. Missing Lemma F (smooth meridian with infinite-order contact at pole and equator equals the ellipse). Blind statements A (R1–R6); hostile A and blind
  A launched.
  Blind A done (16:38 PT, bc-512be65a…): R1, R3, R4, R5 proved from scratch (R4 jet recursion also by exact computer algebra); R2 proved given Caffarelli,
  Marini–De Philippis 2014, MSY Thm 1.1 (hypotheses checked); R6 formal second order. Discrepancies: R4's positive-curvature hypothesis redundant; the
  regularity-free Petty theorem is Marini–De Philippis 2014 (Petty covered C² bodies only). Awaiting hostile A.
  Hostile A done (16:42 PT, bc-2c39682a…): VALID WITH FIXES; serious = novelty (no polytopes n = 3 Campi 1999; no double cones Martini–Mustafaev 2012; no
  cylinders Brunn; Thm 1.2 + Alfonseca–Kim ⟹ strict convexity for all n ≥ 4); BP8 items known in substance. **VERIFIED → N112 PARTIAL (modest); N113 no progress
  claimed** (16:43 PT; AUDIT.md created; N112 YAML, sheet, NOTE, README updated). Paper v1 writer (paper/busemann-petty-5) launched.
  Paper v1 writer done (17:26 PT, bc-7164034a…): 14 pp.; main.tex md5 acb3b45d…; coordinator rebuild in /tmp clean (14 pp., no warnings); flagged: most cited papers not read by the writer (AK15, MM12, Campi, Zhang, KYZ11, MdP14, MSY25, Gardner), KYZ11 arXiv number omitted (sources disagree), least-squares restart not reproduced, ‡ proofs of Cor. 2.7(b),(c) checked only by the writer, corrected source numbers (smallest margin 3.8e-7; 266 distinct cases). Draft committed without main.pdf; two paper audits launched.
  Paper v1 audits launched: auditor 1 bc-f8972077…, auditor 2 bc-6e3b7c09… (AUDIT_paper_1.md / AUDIT_paper_2.md; independent checks of Cor. 2.7(b),(c) and Prop. D; KYZ11 entry).
  Paper v1 audit 1 (18:33 PT, bc-f8972077…): PASS WITH FIXES (10: AK15 is Theorem 3.5 of the journal version; KYZ11 = Kim–Yaskin–Zvavitch, Adv. Math. 226 (2011)
  no. 6, 5320–5337, arXiv:1006.1546; BM-neighbourhood wording; typo; MM12 attribution; Lemma 3.8 dependence; rounding of five bounds; ℝ³ non-revolution values
  biased upward (grid max of h_IK; corrected c₃ ≈ 0.69, octahedron 0.691/0.635; Conjecture S still holds, min margin 0.0191); least-squares follow-up reproduced;
  cite Spektor 2026 preprint arXiv:2607.09412 for the multipliers and rate 3/(n+1)). Cor. 2.7(b),(c) and Prop. D independently confirmed. Awaiting audit 2.
  Paper v1 audit 2 (18:59 PT, bc-6e3b7c09…): PASS WITH FIXES (10: BM-neighbourhood wording; ANRY21 locator §1; typo; MM12 (2) vs (3); multipliers of Prop. D already in
  ANRY21 §9, spectral gap in arXiv:2607.09412 — expansion of the volume product new; cylinder listed as non-revolution; polytope values biased (c₃ ≈ 0.69, exponent
  0.635, margins ≥ 0.097); Prop. D gives 9/(n+1)² only as an upper bound; rounding of five bounds; least-squares restarts reproduced). Prop. D recomputed from volumes
  (2.4·10⁻⁹); smallest margin 3.815690·10⁻⁷. Both audits in → revision 1 by the v1 writer (resumed). Record note on c₃ added to targets/busemann-petty-5-8/AUDIT.md.
  Revision 1 done (19:23 PT): all 20 required fixes merged; 15 pp. (from 14), clean; main.tex md5 911fa327…, main.pdf 33a229b2…; auditors' ℝ³ and least-squares scripts
  copied into code/ by origin; source + STATUS + code committed (PDF held back). Confirmation requests sent to both auditors.
  Audit 1 confirmation of revision 1 (19:48 PT): PASS (all F1–F10; AK15 Theorem 3.5/Remark 3.6 correct in the journal version; conical-point explanation confirmed;
  reruns byte-identical); optional O1 (Rem. 2.8 MM12 right half of (3)), O2 (§5.4 'last refinement'), O3 (§7 note on docstrings). Awaiting audit 2's confirmation.
  Audit 2 confirmation of revision 1 (19:50 PT): PASS (no required change; ℓ_p values rechecked by a hull-free method). Revision 2 (19:50 PT, coordinator): the four
  optional clarifications of both audits (Rem. 2.8, §5.3 restart sentence, §5.4 'last refinement', §7 docstring note); 15 pp. clean; main.tex c772e961…, main.pdf 25138a5d….
  Confirmation requests sent to both.
  Audit 1 confirmation of revision 2 (19:54 PT): PASS; optional O4 corrects its own O3 clause ("which are among the sampled directions" exact only for
  polytope3d_all.py; polytope3d_check.py within 1.6·10⁻⁴ rad) — to be applied as revision 3 after audit 2's confirmation.
  Audit 2 confirmation of revision 2 (20:04 PT): PASS, endorses O4. Revision 3 (20:04 PT, coordinator, one clause); main.tex 471cf8a6…, main.pdf aaff4241…; 15 pp.
  clean. Final confirmation requests sent to both.
  Audit 1 confirmation of revision 3 (20:05 PT): PASS. Awaiting audit 2's.
  Audit 2 confirmation of revision 3 (20:06 PT): PASS → **PAPER FINAL (Paper 95, 15 pp.; md5 471cf8a6… / aaff4241…)**; main.pdf committed; sheet and README updated.
  Constructor B launched (20:31 PT, bc-17618155…): extend the ℝ⁴ bodies-of-revolution results (endpoint curvatures, infinite-order contact, analytic/Radon ⟹ ellipsoid) to even n ≥ 6; secondary Lemma F or n = 5.
  Constructor B done (21:33 PT; unaudited): even n Euler form; r_e = (n−4)R(μ′/μ−1) (n ≥ 5), r_e r_p = RZ (n ≥ 3); jet space ℝ^(k−1) (ℝ⁴ argument cannot close);
  Radon meridians ⟹ ellipsoid for every n ≥ 3 with one-point regularity, and with no regularity for even n ≤ 122 (stable manifold / Perron); missing Lemma M₆.
  Hostile B (bc-820b2a98…) and blind B (bc-e307056d…) launched (21:36 PT).
  Hostile B done (22:15 PT): VALID WITH FIXES; serious attribution: r_e formula and strict convexity n ≥ 5 known (Alfonseca–Kim 2015 L5.2, Thm 5.4); T5.7 citation
  chain corrected; inversion formula classical (also affects Paper 95's lem:even 'new' label → fix in Paper 95 v2/erratum); RC_k and no-imaginary-root claims
  independently confirmed. New: r_e r_p = RZ, T3.2, Radon theorems T5.4/5.6/5.7, reduction to moment identities. Awaiting blind B.
  Blind B done (22:44 PT): R1–R5 reconstructed, none false (R4 for k ≤ 64). **VERIFIED → N112 second pass** (22:46 PT); N112 stays PARTIAL (modest, extended); AUDIT
  verdict, NOTE, YAML, sheet item (iv), README updated; Paper 95 v2 writer launched (resumed v1 writer).
  Constructor C launched (23:31 PT, bc-8c8a7c4b…): the ℝ⁶ connection problem (Lemma M₆) — numerical search for non-ellipsoidal solutions and proof attempts.
  Constructor C done (01:39 PT; unaudited): crossing lemma (support vs radial sign changes of planar convex bodies); **Theorem C1**: in every even n ≥ 4 a (BP5)
  body of revolution (R = Z = 1) with finitely many sign changes of ρ − 1 is the ball ⟹ real-analytic solutions of revolution are ellipsoids in every even dimension;
  numerics: only ellipsoids; missing Lemma N₆. Hostile C (bc-20da351d…) and blind C (bc-fb450238…) launched (01:42 PT).
  Hostile C done (02:17 PT): VALID WITH FIXES (no fatal/serious/moderate); Theorem C1 and Cor. 4.2 hold (analytic solutions of revolution are ellipsoids in every even n). Awaiting blind C.
  Blind C stopped with a service error (02:46 PT) after writing complete level-1 proofs of R1–R4 (R5 optional, not reconstructed; no summary). **VERIFIED → N112
  third pass** (02:50 PT): crossing lemma, Theorem C1 (even n, finitely many crossings ⟹ ellipsoid, no smoothness), Cor. 4.1, Cor. 4.2 (analytic ⟹ ellipsoid);
  hostile-only items †; N112 stays PARTIAL (stronger); AUDIT verdict, NOTE ledger, YAML, sheet (v), README updated.
  Paper 95 v3 writer launched (02:55 PT, bc-b0340f53…; adds C1, the crossing lemma and the analytic case; Thm E(c) unconditional). Constructor D launched
  (02:55 PT, bc-90460f51…): Lemma N_n (interior non-oscillation) via a local crossing lemma or interior regularity; endpoint finiteness when r_e = 1; odd n.
  Constructor D done (05:25 PT; unaudited): **every (BP5) body of revolution in even dimension n ≥ 6 is an ellipsoid (no smoothness)** via a same-arc crossing
  lemma D1, no interior accumulation D2 (shrinking windows), the two ends D3, and C1; n = 4 conditional on C²; odd n failed. Hostile D (bc-814cacbf…) and
  blind D (bc-5c63bf6b…; R2 includes C Prop. 4.5) launched (05:30 PT).
  Paper 95 v3 written (03:17 PT): 33 pp. (from 25); title unchanged; main.tex 25c735ce…, main.pdf cba889f2…; new §6 'Finitely many crossings' (monotone normals
  Lemma 6.1, crossing lemma 6.2, quadrant 6.4, Rolle 6.5–6.6, Thm 6.7 = Theorem G with dichotomy, Cors 6.9–6.10); 6.11–6.16 †; Lemma N_n open; Thm E(c) and
  Thm 5.14(b) unconditional for analytic meridians; 14 code files (credited); coordinator rebuild clean (33 pp.); flagged: rewritten proofs of Prop. 6.12(b),
  6.13(b), fact (S4); one ‡ item (even n ≥ 8 consequence after Prop. 6.15); DHH14 bibliography (arXiv only). Source + STATUS + code committed (PDF held back;
  d15a0564); two v3 paper audits launched: auditor 1 bc-b0b1ff9d…, auditor 2 bc-27ccdc33… (AUDIT_paper_*_v3.md).
  Paper 95 v3 audit 2 (03:47 PT): PASS WITH FIXES (no math error; §6 proofs reconstructed incl. polarity step, the extra sign change from F_k(1) = 0,
  τ′ = 1/(RZλ²); own exact tests: polygons vs ellipses 0/3975 mismatches, Rolle chain for step functions 0/720 violations; reruns byte-identical); R1 (minor,
  §8 l. 1000: smooth solutions lack more than the moment identities — reword to 'contact of infinite order … (Cor. contact)'), R2 (trivial: DHH14 published,
  Discrete Comput. Geom. 58 (2017) 1–29). Awaiting audit 1.
  Paper 95 v3 audit 1 (03:49 PT): PASS WITH FIXES (no math error; own exact crossing-lemma test 0/10,813 polygon pairs; star-body negative control; Rolle chain
  0/927); R1 DHH14 → DHH17 (published), R2 credit the DHH16 footnote, R3 the §8 sentence. Revision 1 by the coordinator (03:50 PT; 4 replacements merging both
  audits; 33 pp.; md5 40a07040… / f0753e04…; clean build); confirmations requested.
  Audit 1 confirmation of revision 1 (03:51 PT): PASS (four replacements reproduce the new main.tex byte for byte; no DHH14 left; clean 33-page build). Awaiting audit 2's.
  Audit 2 confirmation of revision 1 (03:56 PT): PASS → **PAPER 95 v3 FINAL** (33 pp.; md5 40a07040… / f0753e04…); main.pdf committed; sheet and README updated.
  Paper 95 v2 written (23:34 PT): 25 pp. (from 15); main.tex d78577e0…, main.pdf 9a99b874…; coordinator rebuild clean; new §5 (higher dimensions), lem:even relabelled
  known in substance, Thm B cites AK15 Thm 5.4; flagged: n ≤ 130 vs hostile's n ≤ 122, † items, one unchecked smoothness step in Thm 5.14, bibliographic data from
  memory (Whi43, CL55, Alf10, Gar06). Source + STATUS + code committed (PDF held back); two v2 paper audits launched: auditor 1 bc-ab7e1396…,
  auditor 2 bc-b030abb8… (AUDIT_paper_1_v2.md / AUDIT_paper_2_v2.md).
  Paper v2 audit 1 (00:43 PT): PASS WITH FIXES (7: † split n ≤ 122 / 124–130 in Thm E(d) and Thm 5.23 and the † definition; 'for 12 ≤ k ≤ 64'; two analytic-h
  sentences; Thm C(b) wording); smoothness step of Thm 5.14 correct; numerics reproduce. Rulings: adopt the † split; record corrected (VERIFIED range n ≤ 122;
  AUDIT note, NOTE, YAML, sheet); no optional new mathematics (O1, O2, O4). Awaiting audit 2.
  Paper v2 audit 2 (00:51 PT): PASS WITH FIXES (AK15 Lemma 5.2 states only C², the equatorial second derivative is in its proof for odd n — 'in substance';
  wording of the blind's independence; scope n ≤ 122 with 124–130 one-pass). Smoothness step of Thm 5.14 correct. Rulings: merge audit 1's † split with audit 2's
  C1–C5; keep ‡ on the smoothness step with a note that both paper audits checked it; record annotated on AK15. Revision 1 by the v2 writer (resumed).
  Revision 1 of v2 done (01:08 PT): all required fixes merged; 25 pp., clean (heightrounded geometry option for two underfull pages); main.tex 850fe146…, main.pdf
  0901e3de…. Source + STATUS committed (PDF held back). Confirmation requests sent to both v2 auditors.
  Audit 1 confirmation of revision 1 (01:15 PT): PASS (all seven fixes verbatim; heightrounded layout-only). Awaiting audit 2's.
- uncentered-maximal-dimension (N029) constructor B (bc-c6211ae1…): the fractional tiling lemma FPL in ℝ² (or a class beyond Trotter's Thms 1–2), a
  structured LP on Trotter's set (cover or dual certificate), n ≥ 3.
  Constructor B done (16:01 PT; unaudited): **FPL_(2,1) is FALSE** [computer-assisted; exact integer dual certificate on V_* = 128×128 square minus two unit holes
  16 apart: ∫w = |V_*| + 2.8785 with ∫_Q w ≤ |Q| for every boundary-touching square; finite check via a breakpoint lemma]; fails in every n ≥ 2 (products,
  slicing; polycube ball in ℝ³); LSA_1 false in every n ≥ 2 (explicit crossing certificate f, ∫f = |V_*| + 0.2382); restricted |{M1_E>t}| ≥ |E|/t false for
  t ≤ 3/4 (so Lerner's C_n(λ) < 1/λ); positive: FPL_(n,2^(n/2)) (C = 2 in the plane) ⟹ ε*_cube(2,p,1) > 0 for p < 2, C_n(λ) ≥ 1/(2^(n/2)λ). The conjectured
  sharp value is not refuted. Missing: a dimension-free covering constant. NOTE: Paper 93 states FPL as open — needs v2 if verified. Blind statements B (R1–R6);
  hostile B and blind B launched.
  Hostile B done (16:34 PT, bc-cd3c9e9b…): VALID WITH FIXES, no fatal/serious (10 minor; e.g. B6 prism threshold 0.012% too small). Thm B5, crossing
  certificate, B2, B4, B8, B10, B11, B12 VALID; B1, B3, B6, B7, B9 VALID WITH FIXES. Independent exact checker (no shared code): zero violations in both
  certificates; both checkers catch 10⁻⁸ one-cell perturbations; the crossing certificate alone gives C ≥ 1 + 1.45·10⁻⁵ (without B1). Novelty: B5, B10, B11,
  B12 NEW AFAWCT; duality lemmas known in substance; sharp constant not refuted. Awaiting blind B.
  Blind B done (16:36 PT, bc-83df9601…): all six reconstructed, none false; own exact checker 0 violations (R2: max excess −8.23e−7; R4: 52.3M families, max
  −4.92e−7); R5 for t ≤ 0.7506. **VERIFIED → N029 second pass** (16:37 PT; FPL_(n,1) false, LSA_1 and restricted inequality false, C = 2^(n/2) positive); N029
  stays PARTIAL (stronger); YAML, sheet, NOTE, README updated; Paper 93 v2 writer launched.
  Paper 93 v2 writer done (17:15 PT, bc-2ee9fa2c…): 20 pp. (from 12); main.tex md5 d14b82cd…; coordinator rebuild in /tmp clean (20 pp., no warnings); hostile fixes m3/m4/m6/m7 not applied (B1/B7/B9 replaced by certificates and slicing); finite reduction labelled "known in substance"; new constants ‡, Thm D(d) †; Table 2 LP not rerun. Draft committed without main.pdf (v1 PDF stays until v2 is final); two version-2 paper audits launched.
  Paper v2 audits launched: auditor 1 bc-66f25810…, auditor 2 bc-4560ef2c… (reports AUDIT_paper_1_v2.md / AUDIT_paper_2_v2.md; each writes its own exact certificate verifier).
  Paper v2 audit 2 (18:16 PT, bc-4560ef2c…): PASS WITH FIXES (8 text fixes F1–F8: Lemma 5.6(b) admissibility sentence; range of the §5.5 maxima; description of the
  mutation/random tests; Thm D(b) restricted constant proved only ≥ 1/(1−9·10⁻⁶) (or add the limit argument S1); finite reduction 'new in this form; routine methods';
  open range from 2¹⁹/698525 = 0.75056…; L integer; cross-reference C(e)). Own integer verifier: inside excess 1509153/2¹⁹ = 2.878480911, crossing 249785/2²⁰, 0 violations;
  paper's checkers and three Table 2 entries reproduce. Coordinator: software names in §11 (Python, NumPy, SciPy, HiGHS) are open-source tools, not company/AI names — kept.
  Paper v2 audit 1 (18:33 PT, bc-66f25810…): PASS WITH FIXES (8: Thm D(b) indicator constant only 1/(1−9·10⁻⁶); Rem. 5.5 'if and only if'; §5.5 counts and
  range of the maxima; open problem 4 literature ([Zb], [PD], [IZ]); open range from 1/W = 0.750564…, Lerner's lower bound; finite reduction 'new in this form,
  routine methods'; abstract 'conjectured sharp value' referent; Lemma 5.6(b) θ = 0). Own exact verifier agrees (1509153/2¹⁹; 249785/2²⁰; 76.5M families).
  Coordinator: weaken line 150 (no new argument S1); label 'new in this form; routine methods'; software names kept. Revision 1 by the v2 writer (resumed).
  Revision 1 of v2 done (18:53 PT): all 16 required fixes (merged), A1 S1–S8 and A2 S2–S4, S6, S8–S10 applied; 20 pp., clean build; main.tex md5 e354fdc7…,
  main.pdf 967bce90…; source + STATUS committed (PDF held back). Confirmation requests sent to both v2 auditors.
  Audit 2 confirmation of revision 1 (19:07 PT): FAIL on one marker only — line 418 'supremum of Φ is 0 …' must be ∗ (\blindonly: blind B states and checks it),
  not ‡ (\newinpaper); optional O1 (line 425: 'Let $1\le C<1+1.454\cdot10^{-5}$'). Everything else PASS. Revision 2 after audit 1's confirmation.
  Audit 1 confirmation of revision 1 (19:12 PT): FAIL on one clause only (line 418: blind reconstruction also tested crossing squares). Revision 2 (19:12 PT,
  coordinator, 4 lines: both required clauses + both optional O1); 20 pp. clean; main.tex md5 512dbe8c…, main.pdf c9ec2158…. Confirmation requests sent to both.
  Audit 2 confirmation of revision 2 (19:15 PT): PASS (exactly the four changes, on lines 418 and 425). Awaiting audit 1's confirmation.
  Audit 1 confirmation of revision 2 (19:16 PT): PASS → **PAPER 93 v2 FINAL** (20 pp.; md5 512dbe8c… / c9ec2158…); main.pdf committed; sheet and README updated.
- ad-regular-zbar-kernel (N053): blind C (bc-8ecd2c6f…) produced no file in 3 h → blind C2 (bc-b4d52eea…) launched with separate output files.
- projection-body-fixed-points (N108) constructor B (bc-c1e62cc3…; launched 16:05 PT): Lemma S (strictly convex zonoids of revolution with ΠZ = diag(a,a,b)Z are
  ellipsoids), then Lemma M (mixed configurations).
  Constructor B done (17:29 PT): Lemma S NOT proved; proved scalar equation ψ(1−s) = U(s)W(s), Jensen ∫log f ≤ 0 (equality only ball), L^p (p>2) ⟹ C^∞ and positive,
  near-ball corollary (with Ivaki), monotone-running-mean and polynomial theorems, jets; (C_n) excluded for all n ≥ 2; (P_n) area conditions only; numerics: no positive
  nonconstant solution, three sign-changing analytic ones. Missing: Lemma S* (reverse Jensen). AUDIT.md second-pass section + blind_statements_B.md written;
  hostile audit B (bc-431171d8…) and blind reconstruction B (bc-ba140adb…) launched.
  Hostile B done (18:25 PT): VALID WITH FIXES, no fatal/serious; moderate: §7.4 certificate invalid (conclusion valid, new example); Thm 9.1 re-derived and
  numerically confirmed; novelty NEW AFAWCT for Thms 2.3, 3.2, 4.1, 5.1, 6.1, 9.1, Cor. 4.2, 5.2, Prop. 9.3. Awaiting blind B.
  Blind B done (18:53 PT): R1–R6 proved, R7 proved for (C_n) all n ≥ 2, R8 confirmed (ψ(0) corrected to 5.0700347870293…; 4th sign-changing solution).
  **VERIFIED → N108 second pass** (18:56 PT): scalar equation, Jensen, L^p regularity, near-ball, monotone, polynomial theorems; (C_n) excluded; N108 stays PARTIAL
  (stronger); AUDIT.md verdict, NOTE ledger §7, YAML, sheet items (v)–(vi), README updated; Paper 94 v2 writer launched (bc-7935f777…).
  Constructor C launched (19:01 PT, bc-72416f70…): exclude the near-pencil type (𝒫_n), n ≥ 3 (complete Lemma M; start with the triangle n = 3); secondary: Lemma S*.
  Blind C (bc-8ecd2c6f…) ended with an activity timeout (14:39 PT), no output; blind C2 continues.
  Blind C2 done (15:15 PT, bc-b4d52eea…): R5 (Thm E) full proof; R6 detailed outline (stronger T*1 = ∞; two steps less checked); R1(a,c,d) from R6, (b) outline;
  R3 from R1(b); R4 reduces to the paper's Thm B; R2 outline. Discrepancy: the final paper's own argument gives T*_K1 = ∞ a.e. for every G (listed open there).
  **VERIFIED → N053 third pass** (15:17 PT; Thm E + Cors D′, D‴ fully; Thm F, C(a,c,d) at outline level; C(b), C-GD, D hostile + outline); N053 → PARTIAL
  (stronger); YAML, sheet items (5)–(6), NOTE, README updated; paper v2 writer launched.
  Paper v2 drafted (16:08 PT; 32 pp.; md5 8de3b349… / 320c5c22…; clean build, max overfull 3.1pt; flagged §: Thm A divergence a.e. for infinite groups (no pass
  checked it); Lemma 9.2 (touching Moran sets purely unrectifiable); Lemma 9.5(d) Livšic recurrence; Thm C(b); Thm G (graph-directed); Thm D for OSC limits;
  writer-only details (4c₀, X_ν, Remark 9.9, Hausdorff identification)). Source, STATUS, code committed (PDF held back); paper audits v2 launched.
  Paper audit 2 v2 (16:40 PT, bc-57a84b3a…): PASS WITH FIXES; no math error (Thm A for infinite G and Thm E reproved; F incl. Lemma 9.2, C(b), D, G checked;
  nine scripts reproduce). Fixes: abstract — add (F3) for touching Moran sets and 'uniformly separated' for the whole-span claim; open problem 2 — when all
  linear parts are ±id the proofs already cover every kernel of the span; open problem 3 — OSC already suffices for Thm G (J. Wang 1997, cite); verification
  list — only Thm E's unboundedness fully reconstructed and audited. Awaiting audit 1.
  Paper audit 1 v2 (16:46 PT, bc-eb662fb6…): PASS WITH FIXES; no math error except a small gap in Thm G (F7: factor 1/min π_v missing). Fixes: F1–F2 abstract and
  intro overstate scope (touching Moran sets need (F3) — explicit counterexample; graph-directed sets need separation; whole span only for uniformly separated);
  F3–F4 first blind C not audited; Thm A for infinite G and Thm E's a.e. divergence / pure unrectifiability not fully checked; F5 cite Wang 1997 (GD OSC ⟹
  SOSC); F6 rotation-free Moran sets already get the whole span; F8 §7.1 'first part' of Thm A. Revision 1 sent to the v2 writer (bc-160f7ea4…).
  Revision 1 done (16:55 PT; 33 pp.; md5 a00ba68e… / 1efab8b7…): all required fixes (merged: abstract touching clause F1+R1; last verification item
  F4+R4; open problem 2 per R2 '±id'; F7 plus S1's choice of S₀). Source committed (PDF held back); confirmation requests sent to both v2 auditors.
  Audit 1 confirmation (17:01 PT): FAIL on one wording fix only (line 217: 'which gives the divergence almost everywhere in Theorem C(a) only for finite G;'
  → 'which gives the unboundedness; it checked the divergence almost everywhere in Theorem C(a) only for finite G, where it follows from the fixed-point
  criterion;'); F1–F8 and merges correct; Thm G proof complete. Revision 2 (this one line) to follow after audit 2's confirmation.
  Audit 2 confirmation (17:03 PT): PASS. Revision 2 applied by the coordinator (17:03 PT; the one line; 33 pp.; md5 66d643ca… / d896919d…; clean rebuild);
  confirmation of revision 2 requested from both auditors.
  Audit 1 confirmation of revision 2 (17:06 PT): PASS. Awaiting audit 2.
  Audit 2 confirmation of revision 2 (17:07 PT): PASS → **PAPER v2 FINAL** (33 pp.; md5 66d643ca… / d896919d…); main.pdf committed; sheet and README updated.

## Thirtieth wave (launched 2026-12-10 03:05 PT; ~3 h constructors, ≤ 2 cores at nice 10; plan `targets/THIRD_PASS_CANDIDATES.md`)
- Planner done (02:59 PT, bc-24e51d87…): 5 tier A (N178, N205, N213, N123, N060), 3 tier B (N082, N029, N105), rest tier C. Flags handled: N123's verified
  fourth pass was in no paper → v4 writer; N151 verified partial without a paper → paper writer; problems.yaml target fields added for N056, N139, N174,
  N190; N230 'claimed, audit pending' → audits launched; ROLES.md: explicit exception for the owner-required acknowledgment sentence and README intro.
- Constructors: chemotaxis-bound (N178) C (bc-d04bc942…; Bessel bounds F2a/F2b, Conjecture L → radial bound ≲ γ^{1/4}); poincare-cube-lp (N205) B
  (bc-e7ecad56…; Gaussian version via Ehrhard symmetrization + compactness); heat-smoothing-real (N213) B (bc-88e48855…; symmetric Bernstein bound (L2));
  flotation-homothety (N123) E (bc-88e65447…; tame estimate (T2a′) → uniform C³ rigidity); reflectionless-products (N060) D (bc-f0e7a20a…; half-line
  classification c·t_+^{β/2}).
  N205 constructor B done (03:58 PT; unaudited): Problem prob:gauss answered positively — (G) for all n and p ∈ [2 − 10⁻⁶, 2) (Ehrhard rearrangement reduces to
  1D nondecreasing; explicit perturbative 1D theorem; gain 1 − 0.00285δ near p = 2); numerical threshold p_* ≈ 1.1156. Hostile B (bc-2c0065e6…) and blind B
  (bc-2a077d0a…) launched (04:05 PT).
  Hostile B done (04:26 PT): VALID WITH FIXES (Theorem 1 = Ehrhard's principle, KNOWN; Lemma 2.6 constant at p = 1.9; all constants of Theorem 2E confirmed,
  δ up to 1.177·10⁻⁶); Theorems 2/2E, Cor. 3/3E NEW AFAWCT. Blind B done (04:51 PT): R1, R4, R5 proved; R2 (the 1D inequality) NOT reconstructed; R3 given R2.
  Blind B2 (level 2, R2 only, qualitative p₀ < 2; bc-ef894317…) launched (04:55 PT). Blind B2 done (05:20 PT): R2 proved (non-explicit p₀, gain δ/40).
  **VERIFIED → N205 second pass** (05:22 PT): prob:gauss positive (Gaussian L^p Poincaré with constant 1, all n, p ∈ [p₀, 2)); explicit p₀ = 2 − 10⁻⁶ †; N205 stays
  PARTIAL (stronger); AUDIT verdict, NOTE, YAML, sheet (vi), README updated; paper v2 writer launched (05:25 PT, bc-e9f8ecdc…).
  N213 constructor B done (04:04 PT; unaudited): power trick — prob:L1 (hence prob:sym) at p ∈ {6, 10, 14, …}; transfer q → mq (m odd), so p ∈ (1, 3] is the
  whole problem; top tails d > (1 − 2/p)n; localization lemma; open: local discrete Freud inequality (L2)_p. Hostile B (bc-9a06dd92…) and blind B (bc-eecd1b9a…)
  launched (04:10 PT). Blind B done (04:21 PT): R1–R5 all proved, exact constants, no discrepancy. Hostile B done (04:39 PT): VALID WITH FIXES (Cor. 3.1 scope:
  d ≥ θn for each θ > 1 − 2/p; literature: unrefereed Nov 2026 Heilman–Ivanisvili note claims failure for 1 < p < 2). **VERIFIED → N213 second pass** (04:42 PT);
  N213 stays PARTIAL (stronger); AUDIT verdict, NOTE, YAML, sheet (vi) + literature, README updated; paper v2 writer launched (04:45 PT, bc-0225864b…;
  told to follow the no-constant-chasing directive).
  N213 paper v2 written (05:08 PT): 19 pp. (from 12); title '… top tails, odd powers and narrow spectra'; main.tex 100e9fa1…, main.pdf 827d0131…; new §9 (Theorem H
  power trick, Corollary I with corrected scope, Proposition J transfer, influence conjecture [numerical], localization lemma, missing lemma); literature: the
  Heilman–Ivanisvili note (unrefereed, 1 < p < 2 only); six audit fixes; 39 code files; coordinator rebuild clean; flagged: check_power_trick.py capped at 300 s
  (47/52 lines match), exact enumeration not repeated; [HI26], [Kos26], [FHKL16] data unchecked; two ‡ items (k = 1 counterexample for p < 2; consistency remark).
  Source + STATUS + code committed (PDF held back; 141d1568); two v2 paper audits launched: auditor 1 bc-eb9644c4…, auditor 2 bc-e0e50779….
  N213 paper v2 audit 2 (05:29 PT): PASS WITH FIXES (R1, R2 numerical summaries 1.142/1.251 and 0.606–0.652; R3 legend, conditional on audit 1 confirming the ‡
  items); Theorem H, Cor. I, Prop. J re-proved independently; exhaustive check n ≤ 6 real and complex. Awaiting audit 1.
  N213 paper v2 audit 1 (05:38 PT): PASS WITH FIXES (R1–R5: §10 numbers, abstract 'not journal-refereed', FHKL16 pages, §11 wording); §9 re-derived; both ‡
  items correct; 86 code files match. Revision 1 by the coordinator (05:41 PT; 7 replacements merging both; a2 R1 resolved by a1 R2's exact roundings; 19 pp.;
  md5 63e9bbb9… / ee63a959…; clean build); confirmations requested.
  Confirmations (05:46 PT): audit 2 PASS; audit 1 FAIL on one token (stored max 0.6521179 > 0.652). Revision 2 (05:48 PT): 0.652 → 0.653 (min 0.6060003 ≥ 0.606 kept);
  md5 e1f575d0… / 60baded1…; clean build; confirmations requested from both.
  Audit 1 confirmation of revision 2 (05:48 PT): PASS. Audit 2 confirmation (05:48 PT): PASS → **N213 PAPER v2 FINAL (19 pp.)**; main.pdf committed; sheet and
  README updated.
  N060 constructor D done (04:15 PT; unaudited): Theorem HL (half-line classification ν = b·t_+^{β/2}), HL′ (Martin representation via Choquet–Deny), GAP (prob:gaps
  positive under (H1)), G (finitely many gaps), AH (two-atom threshold r_* > 2; every number of gaps), IA; missing Lemma AC. Hostile D (bc-ed27364a…) and
  blind D (bc-50ca98dd…) launched (04:20 PT).
  Blind D done (04:36 PT): R1–R6 reconstructed (R6 in outline), r_*(0.5) ≈ 2.40397; no discrepancy. Hostile D done (04:42 PT): VALID WITH FIXES (Lemma P known,
  HL′ known for functions — credits). **VERIFIED → N060 fourth pass** (04:46 PT); N060 stays PARTIAL (stronger); AUDIT verdict, NOTE, YAML, sheet (15)–(16), README
  updated; paper v4 writer launched (04:50 PT, bc-6582a738…).
  N060 paper v4 written (05:22 PT): 57 pp. (from 42); title kept; main.tex 8c73eafb…, main.pdf 28cbabb5…; new §1.6 (Theorems T, U, V, X, Z; Cors W, Y) and §11 (proofs;
  Thm 11.21 IA †); Problem 3 answered under (H1); conj:growth in the finite-gap class; Lemma AC corrected wording; coordinator rebuild clean; flagged: one-pass
  items (Thm 11.21, parts of Thm X, Lemma 11.12, Prop. 11.14), three ‡ additions, bibliographic data of [BB], [FW], [CD], [CLZC] from memory. Source + STATUS +
  code committed (PDF held back; a332a5e9); two v4 paper audits launched: auditor 1 bc-771f8423…, auditor 2 bc-79f1bee1….
  N082 constructor B done (04:42 PT; unaudited): λ_δ ≥ c₀ uniformly in N, α, small δ, without a derivative bound ⟹ Problem prob:lip negative for the NPS map.
  Hostile B (bc-1bc155b6…) and blind B (bc-549785ab…) launched (04:50 PT).
  Hostile B done (05:12 PT): VALID WITH FIXES (one minor: Cor. 3 needs c₁|λ| < 1); Lemma C uniform in N (80-digit test, N ≤ 2000); Theorems 1–2, Cor. 3 NEW AFAWCT.
  Blind B done (05:27 PT): R1–R3 proved (R3 stronger: all small δ). **VERIFIED → N082 second pass** (05:30 PT): prob:lip negative for the NPS map;
  N082 stays PARTIAL (stronger); AUDIT verdict, NOTE, YAML, sheet (5), README updated; paper v2 writer launched (05:32 PT, bc-dc2781f9…).
  N082 paper v2 writer done (05:58 PT): 20 pp. (v1: 14); title '… is not uniformly Lipschitz' (was 'bi-Lipschitz'); new §8 (Lemma 8.2 Belinskiĭ, Lemma 8.4 =
  Lemma C, Prop. 8.6 classical method, Theorem G λ_δ ≥ c₀, Theorem H, Remark 8.11 blind's ring-theorem steps); §9 Cor. 9.2 (prob:lip answered negatively, with
  c₁|λ| < 1); md5 1747e5d0… / 06328fe9…; clean build. Flags: [LV p. 222], [Ah] not accessed; Prop. 8.6 / Remark 8.11 one check each; ‡ quantifier step in Thm H.
  Source + STATUS + code committed (PDF held back; b7d631c3); two v2 paper audits launched: auditor 1 bc-570294ef… (mathematics; ‡ quantifier step; title), auditor 2
  bc-8e785c55… (consistency, credits, bibliography incl. [LV]/[Ah], code).
  N082 paper v2 audit 1 (06:20 PT): PASS WITH FIXES (R1, R2 §10(e) numbers 0.95 / 1.15; R3 Remark 7.6: Theorem H also uses m Lipschitz near z*); proofs, ‡ step and
  the new title verified.
  N082 paper v2 audit 2 (06:23 PT): PASS WITH FIXES (R1 = a1 R1/R2; R2 † for Theorem D (i)(b), (ii); R3 Lemma 8.4 new AFAWCT); [LV p. 222] confirmed. Revision 1
  by the coordinator (06:24 PT; 7 replacements merging both; 20 pp.; md5 32bc6b4c… / 13e9d8ab…; clean build); confirmations requested.
  Audit 1 confirmation (06:26 PT): PASS. Audit 2 confirmation (06:27 PT): PASS → **N082 PAPER v2 FINAL (20 pp.; title '… is not uniformly Lipschitz')**; main.pdf
  committed; sheet and README updated.
  N178 constructor C done (04:17 PT; unaudited): Bessel bounds (F2a sharp, F2b), conj:F, conj:L(iii) strong form, universal on-diagonal bound ⟹ **sup_{t≥1}‖P_t‖^rad
  ≤ max{320, 10.7 + 9.7γ^{1/4}} (exact order γ^{1/4}, prob:radial)**, avoiding conj:L(ii) (which fails as stated for large a, numerically). Hostile C (bc-60b933ae…) and
  blind C (bc-76edd811…) launched (04:22 PT).
  Hostile C done (04:45 PT): VALID WITH FIXES (13 minor); Theorem 5.1 and its independence from single-pass items confirmed; conj:L(ii) failure provable by exact
  scaling; γ^{1/4} bound and index-uniform conj:F NEW AFAWCT. Blind C done (04:59 PT): R1, R2, R4, R5 proved (R5 with better constants, without conj:L), R3 with
  constant ≤ 570, R6 (conj:L(ii) false) proved; paper v2 remark 'sup √y p₁ ≤ 0.1962' false. **VERIFIED → N178 third pass** (05:02 PT); N178 stays PARTIAL (stronger);
  AUDIT verdict, NOTE, YAML, sheet, README updated; paper v3 writer launched (05:07 PT, bc-bef460e4…).
  README fix (05:05 PT): scripts/build_index.py now takes each paper title from main.tex at the commit that last changed main.pdf (or from the working tree
  when main.pdf is staged, i.e. during finalization), so draft titles of papers under revision (N123 v5, N213 v2) no longer leak into the public README.
  N105 constructor C done (04:44 PT): K2 without (b) not proved; weaker sufficient condition (S) (C2), counterexample C7 (boundary rays alone insufficient);
  recorded unaudited (modest; owner directive) — no audit commissioned.
  N123 constructor E done (03:44 PT; unaudited): (T2a′), (T1), (T2b) all proved ⟹ Theorem D.12, uniform C³ local rigidity for D ∈ (7/18, ½) (neighbourhood
  1.87·10⁻⁹ in C³, independent of D); key identity Φ_λ′ = ½ℓh′ + [R(τ⁺) − R(τ⁻)]/(4λ), R = h² + h′²; constants interval-certified. Hostile E (bc-a86d351b…) and blind E (bc-bad606f5…) launched (03:50 PT).
  Blind E done (04:10 PT): R1, R2 (C_N ≤ 4.0788, better than claimed), R4 proved; R5 proved assuming R3 (γ_u = 1.097·10⁻⁶, γ′_u = 8.97·10⁻⁹); R3 (T2b) NOT
  reconstructed (order κ⁻² sharp; heuristic C_L(0.091) ≈ 1.1·10³). Blind E2 (level 2, R3 only; bc-223cab72…) launched (04:15 PT).
  Hostile E done (04:12 PT): VALID WITH FIXES (six minor); all constants confirmed independently incl. C_L(0.091) = 4478.20, γ′_u admissible to 1.8734·10⁻⁹; E.3 and
  E.6(b) NEW AFAWCT. Awaiting blind E2 (R3) for the verdict.
  Blind E2 done (04:32 PT): R3 proved (level 2), C_L(0.091) ≤ 1016.58 (better than claimed), order κ⁻² necessary. **VERIFIED → N123 fifth pass** (04:35 PT): uniform C³
  local rigidity (1.87·10⁻⁹, uniform in D); prob:tame solved; N123 stays PARTIAL (stronger); AUDIT verdict, NOTE, YAML, sheet (11), README updated; paper v5 writer
  launched (04:37 PT, bc-abfa2648…).
  N123 paper v5 written (05:06 PT): 46 pp.; title '… uniform local rigidity in C³ and C² limits as the density tends to one half'; main.tex d4888138…, main.pdf
  8004380a…; Theorem 1.9 (uniform C³: 2.29·10⁻⁷ at the disc, 1.87·10⁻⁹ near ellipses for D ∈ (7/18, ½)); new Section 7 (tame remainder answers old Problem 7.6);
  §1.9 credits (hostile, blind E, level-2 blind E2); coordinator rebuild clean; flagged: rounding in scripts vs paper, κ = 0.091 choice unchecked (stated),
  ‡ C³ corollaries, title. Source + STATUS + code committed (PDF held back; 2d735da3); two v5 paper audits launched: auditor 1 bc-5efcc794…, auditor 2
  bc-d9aac418… (AUDIT_paper_*_v5.md; owner directive: no constant work).
  N123 paper v5 audits (05:29 PT): audit 1 PASS WITH FIXES (R1–R5), audit 2 PASS WITH FIXES (R1–R6; the new proof correct at referee level); no math error.
  Revision 1 by the coordinator (05:30 PT; 12 replacements merging both; 46 pp.; md5 867f75fb… / 1b1ebb3a…; clean build); confirmations requested.
  Audit 1 confirmation (05:38 PT): PASS. Audit 2 confirmation (05:38 PT): PASS → **N123 PAPER v5 FINAL (46 pp.)**; main.pdf committed; sheet and README updated.
- Paper writers: bm-energy-real-variable (N151) v1 (bc-3a556133…; new paper); flotation-homothety (N123) v4 (bc-512719f4…; fourth pass).
  N151 paper v1 written (03:27 PT): 'An obstruction to the two-step real-variable proof of the Beurling–Malliavin energy theorem', 13 pp.; main.tex f1136e82…,
  main.pdf 5d3ce439…; Theorem A (= Prop. B) main; Theorem B known in substance; Theorem C, Prop. D †; Lemma QN open; coordinator rebuild clean; flagged: general
  form/constants of Prop. 3.3 and the ε > 1 extension written by the writer (‡), Vasilyev numbering, [BeHa15] Lemma 1.1, shadow-script constant 20 vs 12.
  Source + STATUS + code committed (PDF held back; e449fbb2); two paper audits launched: auditor 1 bc-154f5c9b…, auditor 2 bc-14fa43d8… (AUDIT_paper_*.md).
  N151 paper audit 2 (03:49 PT): PASS WITH FIXES (no gap; Theorem A reconstructed before reading the proof; Prop. 3.3 constants and the ε > 1 extension correct;
  numerics on the explicit weight; reruns byte-identical); R1 (end of Thm A proof: only the hostile checked this weight, for 0 < ε ≤ 1), R2 (Example 6.2
  overclaims zero multiplicities), R3 (abstract overclaim on the naive local lemma), R4 ([KK24] pages 1866–1874); STATUS code count 18 files (11 .txt). Awaiting audit 1.
  N151 paper audit 1 (03:58 PT): PASS WITH FIXES (no error; all proofs line by line incl. the writer's Prop. 3.3 constants and ε > 1; 14 bibliography entries;
  reruns byte-identical); R1–R6 (attribution precision, citations Wei26/Va22/Va25, markers ‡ Prop. 3.3, † Lemmas 5.1–5.2). Revision 1 by the coordinator
  (04:00 PT; 13 replacements merging both audits; 14 pp.; md5 bfec27ce… / a7005009…; clean build; sheet: Vasilyev Thm. 1); confirmations requested.
  Audit 1 confirmation of revision 1 (04:03 PT): FAIL on audit 2's R4 only — [KK24] pages are 1841–1849 (coordinator checked: Crossref and OpenAlex,
  DOI 10.1134/s1995080224601395, Lobachevskii J. Math. 45(4) 1841–1849); revision 2 = revert '1866--1874.' → '1841--1849.' after audit 2's confirmation of revision 1.
  Audit 2 confirmation of revision 1 (04:06 PT): PASS. Revision 2 applied (04:07 PT; md5 00fea530… / 54ac0c92…; 14 pp.; clean); confirmations of revision 2 requested.
  Confirmations of revision 2 (04:10 PT): audit 1 PASS, audit 2 PASS (R4 withdrawn) → **N151 PAPER FINAL (Paper 97, 14 pp.)**; main.pdf committed; sheet and README updated.
  N123 paper v4 written (03:40 PT): 36 pp. (from 27); main.tex 21a9479b…, main.pdf fcd99a9b…; new Theorem 1.8 (C³ radius 3.3·10⁻⁶(½−D), C² radius
  1.37·10⁻³(½−D)²), Section 6 (proofs, hostile fixes, blind's constants, obstruction), §1.8 pass attribution, Problem 7.6 (tame estimate) + Remark 7.7; five
  scripts (credited); coordinator rebuild clean; flagged: hostile m1 partly wrong (only the correct part applied), [Sh] is a recorded lecture, six bounds
  loosened after rounding, ξ₃′ ≤ 15.9295 needs unrounded enclosures, Prop. 6.8 at λ₀ = ½ counted hostile-only. Source + STATUS + code committed (PDF held
  back; 2b3f58b0); two v4 paper audits launched: auditor 1 bc-b68dab54…, auditor 2 bc-be9f4e46… (AUDIT_paper_*_v4.md).
  N123 paper v4 audit 1 (04:06 PT): PASS WITH FIXES (math of Thm 1.8 and §6 correct; own interval script 55 checks, 0 failed; flagged items: m1 writer right,
  six loosened bounds hold, ξ₃′ ≤ 15.9295 true; reruns byte-identical; [Sh] a recorded lecture); fixes: rounding caveat for both λ₀ (Lemma 6.4, Table 2 caption),
  §1.8 blind bullet (order λ sharp; Prop. 6.8 with Γ₃), markers after Problem 7.6; STATUS misquotes hostile m1. Awaiting audit 2.
  N123 paper v4 audit 2 (04:08 PT): PASS WITH FIXES (own interval arithmetic 63 checks, 0 failed; §6 proofs by hand); R1–R3 (T1), (T2b) only sketched — say so
  in abstract, §1.4, §1.8; R4–R5 obstruction heuristic; R6–R7 rounding (= audit 1). Revision 1 by the coordinator (04:09 PT; 11 replacements merging both audits
  + STATUS m1 wording; 37 pp.; md5 a78f1358… / 27c3f580…; clean build); confirmations requested.
  Audit 2 confirmation of revision 1 (04:14 PT): PASS (diff = the 11 replacements; PDF byte-identical). Audit 1 confirmation (04:15 PT): PASS →
  **N123 PAPER v4 FINAL** (37 pp.; md5 a78f1358… / 27c3f580…); main.pdf committed; sheet updated. (A v5 with uniform C³ rigidity if constructor E is verified.)
- Audits: triangle-dissection (N230) hostile A (bc-0a988a7c…) and blind A (bc-55d838c8…; blind_statements_A.md R1–R6); AUDIT.md created.
  Hostile A done (04:24 PT): VALID WITH FIXES; all six DRAT certificates re-certified; literature: public unrefereed straight-heptiamond tilings (Sirgedas 2021,
  Cain Nov. 2026) give 7j² ∈ S for j ≥ 36 → NOTE.md and the N230 sheet corrected. Awaiting blind A.
  Blind A done (04:26 PT): R1, R3–R6 proved, R2 for n = 7, 42, 14 (n = 21: 14 of 15 cases). **VERIFIED → N230 PARTIAL (modest)** (04:30 PT); AUDIT verdict,
  NOTE, YAML (progress/result/short_title/keywords/recorded), sheet, README updated; paper writer launched.
  N230 paper v1 written (04:45 PT): 'Congruent dissections of the equilateral triangle: certified impossibility for grid-aligned pieces', 10 pp.; main.tex 0fbc3511…,
  main.pdf 3430a2d3…; Theorem A (side 7 / side 11 results; n = 21 †), Theorem B (heptiamonds, known in substance); coordinator rebuild clean; flagged: Laczkovich
  squarefree part 11 ((x,y) = (−25,18), 158400 = 11·120², writer's arithmetic ‡), character lemma marking, blind checker isometry count, four tool references
  from memory. Source + STATUS + code committed (PDF held back; e8fc9240); two paper audits launched: auditor 1 bc-f01250e3…, auditor 2 bc-80b3c7c7….
  N230 paper audit 2 (05:07 PT): PASS WITH FIXES (5 minor, verification-record accuracy: Lemma 3.4 hostile + blind's own version; corner tests solver-only;
  independent encoding's cardinality constraints; certify/recertify roles; 'every dissection reported'); independent solver-free enumerator matches solution
  counts on 15 instances; Laczkovich 158400 = 11·120² confirmed. Coordinator decision: Math.SE / MathOverflow question citations kept (standard mathematical
  references to research Q&A forums, used throughout the sheets; the writing rule targets technology companies, AI labs and their products). Awaiting audit 1.
  N230 paper audit 1 (05:08 PT): PASS WITH FIXES (R1–R11; all proofs of Lemmas 2.1–5.2 checked; CNF md5s, checkers, corner tests, |G′| reproduced; tool
  references verified; squarefree parts 11, 17, 19 occur per MO 435679). Revision 1 by the coordinator (05:10 PT; 18 replacements merging both audits; 10 pp.;
  md5 03d44e00… / 32b87c7b…; clean build); confirmations requested.
  Audit 1 confirmation of revision 1 (05:13 PT): PASS. Audit 2 confirmation (05:13 PT): PASS → **N230 PAPER FINAL (Paper 98, 10 pp.)**; main.pdf committed;
  sheet and README updated.
- Tier B launched (03:58 PT; load ~5 from the N230 SAT audits): bilipschitz-factorization (N082) B (bc-fd351d18…; local scale factor λ_δ ≥ c₀ ⟹ prob:lip
  negative); uncentered-maximal-dimension (N029) C (bc-4ea3629e…; dimension-free covering constant or a growing lower bound); dilation-transport (N105) C
  (bc-41d52793…; Prop. K2 without monotonicity (b)). The last constructor should start by ~18:00 PT on Dec 10.
  N178 paper v3 writer done (05:38 PT): 31 pp. (v2: 24), title unchanged; new §8 (Theorem I radial bound, Theorem J = conj:F, item (iii) strong form, item (ii)
  false — Prop. 8.18), Theorem F at every radius, erratum 0.1962 → ≥ 0.19947; md5 3abfb3fa… / eecbc73d…; clean build. Source + STATUS + code committed (PDF held
  back; b2cea8f8); two v3 paper audits launched: auditor 1 bc-08d7653f… (mathematics), auditor 2 bc-f6bd6373… (consistency, credits, bibliography, code).
  N178 paper v3 audit 2 (06:02 PT): PASS WITH FIXES (5 minor: DLMF 8.2.6; Prop. 8.12 is used in Lemma 8.16; Remark 7.4(d) grid and 0.218; credits: hostile m8, m9
  not applicable; ε(400) = 0.0147); §8 correct; references verified.
  N178 paper v3 audit 1 (06:09 PT): PASS WITH FIXES (R1 Prop. 8.12 coefficients; R2 0.2171; R3 † on Lemmas 8.11, 8.16 and ε(γ), §1.9 sentences; R4 κ; R5 m9 not
  made). Revision 1 by the coordinator (06:10 PT; 14 replacements merging both; 31 pp.; md5 ec2d44e6… / 8b65e9ff…; clean build); confirmations requested.
  Audit 1 confirmation (06:17 PT): PASS. Audit 2 confirmation (06:17 PT): PASS → **N178 PAPER v3 FINAL (31 pp.)**; main.pdf committed; sheet and README updated.
- N029 constructor D done (07:15 PT): claims **Question (a) for EVERY p** (Bourgain's dimension-free L² bound for centred maximal operators + the centred transport:
  ‖M₁f‖_p^p ≥ (1 + κ_n²/(κ_n² + 16(p−1)²A_K²))‖f‖_p^p). Hostile D (bc-7cfaced7…; Bourgain citation + novelty) and blind D (bc-196f13cf…; R1–R4) launched (07:19 PT).
  Blind D (07:35 PT): R1–R4 proved (R2 with 16 → 1). Hostile D (07:35 PT): no error (F1 credit Boman; Bourgain citation confirmed; NEW AFAWCT). **VERIFIED → N029
  fourth pass** (07:38 PT): Question (a) answered for every p; N029 PARTIAL (substantially stronger); AUDIT, NOTE, YAML, sheet (vii), README updated; paper v4 writer
  launched (07:40 PT, bc-4305fc45…).
  N029 paper v4 writer done (07:56 PT): 32 pp. (v3: 26); title 'Lower bounds for uncentered maximal functions: dimension-free bounds for every p and fractional
  covers touching the boundary'; new Theorem E (intro) and Section 7 (D1–D7 as Lemma 7.1–Prop. 7.10, two proofs of D4: write-up's factor 16, blind's factor 1 (∗));
  open problem 5 (λ < 1, p ≥ 1 + λ); 9 new references; md5 0282c9e2… / ac87ba2f…; clean build. Flags: references unchecked (Bojarski, DGM no pages); chain_2d
  slight violation ~1e−3 on two coarse grid levels (stated). Source + STATUS + code committed (PDF held back; e1dc2e5b); two v4 audits launched: auditor 1
  bc-0413a2a7… (mathematics, both proofs of D4, Bourgain), auditor 2 bc-938881a4… (consistency, credits, bibliography, code).
  N029 paper v4 audit 2 (08:16 PT): PASS WITH FIXES (14 pairs: R1 'the proof does not extend to λ < 1'; R2 cite Cor. 7.7; R3 credits; R4, R5, R14 numerics; R6, R7
  quantifier / a.e.; R8 parentheses; R9–R13 bibliography incl. [Al18] published, [Bj88] pages and DOI, [DGM18] pages). Audit 1 (08:18 PT): PASS WITH FIXES (R1–R8: † on
  the ε* bound and class statement; a.e.; λ < 1 wording; [Al18]; 4.34). Revision 1 by the coordinator (08:20 PT; 18 replacements merging both; 32 pp.; md5
  64708b39… / dbb4bbfd…; clean build); confirmations requested.
  Audit 1 confirmation (08:23 PT): PASS. Audit 2 confirmation (08:25 PT): FAIL on one token ('λ < 1' → 'λ ∈ (0,1)': λ = 0 is not open for balls). Revision 2
  (08:26 PT): md5 421f239b… / d4542fce…; clean build; confirmations requested from both.
  Confirmations of revision 2 (08:27 PT): audit 2 PASS, audit 1 PASS → **N029 PAPER v4 FINAL (32 pp.)**; main.pdf committed; sheet and README updated.
- **Ninth follow-up wave (launched 17:34 PT; ~2.5 h; overnight):** N060 constructor I (bc-fc75b765…): decide (NS) — counterexample (fat Cantor set with atoms;
  Lemma C + weak limit) or proof; N029 constructor G (bc-40a77711…): cubes at fixed λ < 1, every p (ML_p or a disproof). Results must be FINAL by ~04:00 PT.
  N060 constructor I done (17:56 PT): (NS) not decided; Proposition I.1 (NS ⟺ non-atomic part lives in int S), Theorem I.4 (conditional on Lemma C_unif),
  numerics against NS; recorded unaudited (modest), no audit commissioned.
  N029 constructor G done (18:57 PT): cubes not settled; gains for radial-in-ℓ∞ convex profiles and nested cubes (order ((1+λ)/2)^p/p); Lemma L isolated; recorded
  unaudited (modest), no audit commissioned.
- **Eighth follow-up wave (launched 13:02 PT; ~2.5 h):** N178 constructor H (bc-78cc5833…): Lemma T (trapped reaction) / the gap regime of τ_C; N060
  constructor H (bc-27058db0…): Lemma NS (ν(A″) = 0) and Lemma H1-loc. Last constructors of the run: results must be audited by ~17:00 PT and in papers by ~19:00 PT.
- **Seventh follow-up wave (launched 10:03 PT; constructors ~2.5 h, ≤ 2 cores at nice 10, incremental saving):** N178 constructor G (bc-c950a5b5…): the main
  question Q1 — general lower bound τ_C ≥ cL²/(γ + log(2 + εM₀L²/γ)) (NOTE C5) and the matching upper bound in the diffusion-dominated regime (the two-sided form);
  N060 constructor G (bc-ba5b72df…): Lemma NS (ν(A′) = 0 under (H1), i.e. atoms + continuous density) and whether (H1) is automatic (or a counterexample without it).
  N178 constructor G done (10:31 PT): Theorem A (lower bound, all parameters, arrival constraint), Lemma B2 (trapping), Theorem B (upper bound
  min{4L²/γ, L²/(4a)} + 2), Corollary C (two-sided in the polynomial regime), Corollary D (additive log γ never needed); gap regime conditional on Lemma T.
  Hostile G (bc-ecb9b3a6…) and blind G (bc-e6176284…; isolated packet /tmp/n178_blindG; outputs in /tmp/n178_blindG/out/) launched (10:36 PT).
  Hostile G (11:18 PT): no main statement fails (fixes R1–R6; R1: credit KNRY Thm 7.3 + remark for 'no additive log γ', KNOWN in substance); Theorem B,
  Lemma B2, Corollary C(c), Theorem A's arrival branch NEW AFAWCT. Blind G (11:37 PT; clean access): R1–R4 proved. **VERIFIED → N178 seventh pass**
  (11:40 PT): two-sided τ_C in the polynomial regime, no additive log γ; N178 PARTIAL (substantially stronger); N179(b) half answered; AUDIT, NOTE, YAML
  (N178, N179), sheets (N178, N179), README updated; paper v7 writer launched (11:44 PT, bc-00f0b4ec…).
  Paper v7 written (12:41 PT; 60 pp.; main.tex e96199fa…, main.pdf 2ca870cb…): new §1.8 (Theorems O, P, Corollary Q), Section 10 split into §§10.1–10.6
  (Lemma 10.4 †, Lemma 10.5 trapping, Lemma 10.7 Harnack with time gap, Proposition 10.8 †, Remark 10.9 on KNRY Lemma 8.2, Proposition 10.11 †); credit KNRY Thm 7.3.
  Paper v7 audits 1 (bc-436db8e6…) and 2 (bc-99707d68…) launched. Audit 2 (13:09 PT): PASS WITH FIXES (abstract: hypotheses of the lower bound; Lemma 10.3
  proof sentence for r < 1/√2; Remark 10.10(a) range only for the blind's runs). Audit 1 (13:10 PT): PASS WITH FIXES (F1 = a2 F2, F2 Lemma 8.2 wording,
  F3 = a2 F3). Revision 1 (13:13 PT): 12 replacements; main.tex 13ce2e31…, main.pdf 3e80436a…, 60 pp.; both confirmations PASS → **paper version 7
  FINAL** (13:18 PT; 60 pp.).
  N178 constructor H done (13:54 PT): **Lemma T proved** (window form C = 1; unit windows with 1/log γ), Theorems H, H′, **Theorem H2 (two-sided τ_C ≍ L²/max{γ,
  log min{εM₀L², M₀/θ}} in all regimes, radial)**, Corollary 4.3 (the source's formula and belief fail in the gap regime). Hostile H (bc-88abc730…) and blind H
  (bc-bca8b0bf…; isolated packet /tmp/n178_blindH) launched (13:58 PT).
  Hostile H (14:34 PT): no numbered result fails (fixes F1–F4: the 'must lose 1/(εθ)' remark conditional; Example 3.7 C^{1,1}; examples (a)/(b) scope; (S6) one check);
  Theorems H, H′, H2, Propositions 3.3, 3.6 NEW AFAWCT. Blind H (14:48 PT; clean access): R1–R6 proved (own route: Itô identity for the well depth, dynamic
  Cramér–Rao). **VERIFIED → N178 eighth pass** (14:52 PT): **N178 ANSWERED for radial data (progress full; result disproved)**; AUDIT, NOTE, YAML, sheet, README
  updated; paper v8 writer launched (14:55 PT, bc-14e6f10f…).
  Paper v8 written (15:53 PT; 72 pp.; main.tex 23e9d03f…, main.pdf 50c62dc3…): Theorem R (two-sided τ_C), Corollary S (formula fails), Theorem T (trapped
  reaction); §§10.7–10.10; † on Lemma 10.17, Remark 10.18(a),(c), Example 10.20 (‡ ramp), Proposition 10.22–Corollary 10.25; Problem 12.4 now asks for the 1/log γ.
  Paper v8 audits 1 (bc-6a8cd781…) and 2 (bc-740f22cc…) launched. Audit 2 (16:24 PT): PASS WITH FIXES (§1.11 'first bound' of Lemma early; N₀(B) ≥ B in Corollary S;
  §12.3 'time integral of the trapped mass'). Audit 1 (16:36 PT): PASS WITH FIXES (force-add three ignored .out files; \onepass restored in Remark 10.12(b);
  §11 item (i) disk; Lemma 10.4 attribution). Revision 1 (16:40 PT): 12 replacements (+ [AKY] citation); main.tex 239b323f…, main.pdf bbc564f5…, 72 pp.; both confirmations PASS →
  **paper version 8 FINAL** (16:46 PT; 72 pp.).
  Hygiene note for the final pass: the prescribed acknowledgment sentence is quoted verbatim in ~200 internal records (allowed by nzsanitize's ALLOWED_LINE);
  BRIEF.md (owner's brief, skipped by the sanitizer) and some audit scripts (grep patterns) contain company names — leave unless the owner asks.
  DONE (19:05 PT): the prescribed acknowledgment sentence is no longer quoted in any paper/*/STATUS.md (32 places in 18 files replaced by 'the prescribed
  acknowledgment sentence'); audit reports (records) left unchanged; the sentence remains in each paper's Acknowledgments and in the README intro.
- **Tenth follow-up wave (launched 19:02 PT; ~2.5 h):** N060 constructor J (bc-d1ef3752…): Lemma C_unif (would refute (NS)); N029 constructor H (bc-814e782b…): Lemma L
  (would give cubes for all p). Results must be FINAL by ~04:00 PT.
  N060 constructor J done (19:59 PT): **(NS) FALSE (Theorem J.1, variational construction ν = Q_#m₁ over monotone Q constant on the holes of a fat Cantor set)**;
  Lemma C_unif not needed. Hostile J (bc-1e853fc4…) and blind J (bc-c10403ff…; isolated packet /tmp/n060_blindJ) launched (20:03 PT).
  Hostile J (20:27 PT): Theorem J.1 sound — (NS) without (H1) FALSE; (NS) under (H1) not refuted (O2); fixes F1–F5 minor; NEW AFAWCT. Blind J (20:36 PT; clean
  access; own construction): R1, R2 proved. **VERIFIED → N060 tenth pass** (20:40 PT): (NS) without (H1) false; N060 PARTIAL (substantially stronger); AUDIT,
  NOTE, YAML, sheet (20), README updated; paper v8 writer launched (20:43 PT, bc-679c7336…; ~60 min box; then audits, revision, confirmations by ~23:30 PT).
  Paper v8 written (21:00 PT; 96 pp., 1.17 MB; main.tex c2aa5bf7…, main.pdf 29727609…): §1.10, Theorem ND, Theorem PS, Section 15 (Lemmas 15.1–15.8; † 15.9–15.14);
  (NS) under (H1) open in Section 16; new refs [NVY], [SS], [SY], [Ve]. Paper v8 audits launched (bc-5154a4f5…, bc-3aa73b2b…); three cited .log outputs
  force-added (guard extended to paper/*/code/*.log). Audit 1 (21:25 PT): PASS WITH FIXES (R1–R5; O1 Lemma 15.4 Step 2). Audit 2 (21:27 PT): PASS WITH FIXES
  (F1–F6). Revision 1 (21:29 PT): 10 replacements; main.tex 120da43e…, main.pdf 8432fafd…, 96 pp.; both confirmations PASS → **paper version 8 FINAL**
  (21:36 PT; 96 pp.).
  N029 constructor H done (20:10 PT): Lemma R and dimension-free gains for indicators, box level sets, ‖x‖_K-radial f; Lemma L general open ((P_n));
  recorded unaudited (modest), no audit commissioned.
  Checkpoint 10:00 PT: remote in sync; README intro/disks from the generator; nothing stalled; load ~0.3. Added N029 constructor F (10:10 PT, bc-9203ce27…):
  (OM_C) and question (a) for fixed λ ∈ (0,1) and every p (dimension-free gain or ε* → 0).
  N029 constructor F done (13:23 PT): (OM_C) with C = 3 (Theorem F1); gain from outside mass (F2); every body p < p_F(λ) (F2′); **question (a) for balls and
  cross-polytopes at every λ ∈ (0,1], every p (Theorem F4)**; cubes at large p open. Hostile F (bc-9c80d777…) and blind F (bc-f32bf4cf…; isolated packet
  /tmp/n029_blindF) launched (13:29 PT).
  Hostile F (14:05 PT): no fatal/serious error; F1b VALID WITH FIXES (example), all else VALID incl. Theorem F1, (OM_C) C = 3, F2, F2′, F4; NEW AFAWCT. Awaiting blind F.
  Blind F (bc-f32bf4cf…) had written nothing by 15:56 PT (2.5 h); backup blind F′ launched (15:57 PT, bc-042b2da6…; same isolated packet, output
  /tmp/n029_blindF/out2/, incremental saving, ~75 min) — the first complete level-1 report decides.
  Blind F timed out (16:26 PT) with no report; blind F′ is the level-1 reconstruction.
  Blind F′ (16:28 PT; clean access): R1–R5 proved (own route: flow preserving dc/δ(c)). **VERIFIED → N029 sixth pass** (16:31 PT): question (a) for balls and
  cross-polytopes at every λ; N029 PARTIAL (substantially stronger); AUDIT, NOTE, YAML, sheet (viii), README updated; paper v5 writer launched (16:36 PT,
  bc-5046d8cf…); v5 written (17:35 PT; 42 pp.; main.tex 16b788f4…, main.pdf ddfa566f…; Theorem F, Section 8); paper v5 audits launched; audit 2 (18:08 PT):
  PASS WITH FIXES (R1 Monte Carlo qualification; R2 Prop 8.21 consequence; R3 'analogue of question (a)'; R4 ≤ for ω = 0). Audit 1 (18:14 PT): PASS WITH
  FIXES (R1–R5). Revision 1 (18:17 PT): 14 replacements; main.tex 9d112e00…, main.pdf 1d5dfbd1…, 42 pp.; both confirmations PASS → **paper version 5 FINAL**
  (18:24 PT; 42 pp.). (A broken
  problems.yaml was pushed in de491ead — an apostrophe in a single-quoted scalar — and fixed in the next commit.)
- N178 constructor E done (07:15 PT): claims **‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ (t ≥ 2) ⟹ exponent exactly ½** (Lemma E4 replaces the false (M2D)). Hostile E
  (bc-3705946f…) and blind E (bc-c727e4f2…; R1–R4) launched (07:19 PT).
  Hostile E (07:35 PT): Theorem E VALID WITH FIXES, Corollary E1 VALID; Lemma 4.5 (one-pass in the ledger) re-derived by this audit; NEW AFAWCT. Blind E (07:37 PT):
  R1–R4 proved (levels a ≥ r₁ and a₁ covered). **VERIFIED → N178 fifth pass** (07:40 PT): exponent exactly ½; N178 PARTIAL (substantially stronger); AUDIT, NOTE,
  YAML, sheet, README updated; paper v5 writer launched (07:42 PT, bc-7afa2399…).
  N178 paper v5 writer done (08:03 PT): 43 pp. (v4: 37); §9.4–9.7 (drawup, upcrossing, shell partition, kernel next to a level, angular-weighted circle lemma, two-clock
  proposition); new Theorem L (Cγ^{1/2}log γ), new Corollary M (exponent ½); old Theorem L kept as Theorem 9.4; (∗) marker for the Lemma 8.16 dependence; md5
  034d2e9f… / 3bf022e1…; clean build. Flags: ‡ Prop. 9.13 extension to |x| ≤ 4γ^{1/2}; drawup proof written for the paper; (∗) vs †. Source + STATUS + code committed
  (PDF held back; 9fdb8d34); two v5 audits launched: auditor 1 bc-61512fe0… (mathematics; drawup; ‡ extension; decide (∗)), auditor 2 bc-8f95fa0c… (consistency, credits, code).
  N178 paper v5 audit 2 (08:26 PT): PASS WITH FIXES (R1 4.19 → 4.2; R2 Remark 9.12(a) growth α^{-1/2}; R3 §1.10 audit scope; R4 ‡ paragraph part (i) 14.2γ^{1/2}; R5
  wording; R6 the T-obstruction only for T ≤ 3/2); Theorem L, Cor. M, Prop. 9.13, Lemmas 9.8–9.11, ‡ extension correct. Audit 1 (08:32 PT): PASS WITH FIXES (R1–R6;
  keep (∗)). Revision 1 by the coordinator (08:36 PT; 11 replacements merging both; 43 pp.; md5 1d55f291… / d7cd60c5…; clean build); confirmations requested.
  Audit 1 confirmation (08:38 PT): PASS. Audit 2 confirmation (08:38 PT): PASS → **N178 PAPER v5 FINAL (43 pp.)**; main.pdf committed; sheet and README updated.
- N060 paper v5 audit 2 (07:37 PT): PASS WITH FIXES (4: T′ credit group; 'repulsion by the exterior mass'; [BHS, §4.4]; 30 digits). Audit 1 (07:44 PT): PASS WITH FIXES
  (R1–R7, 17 pairs; R5: X′ and T′ were never in the blind statements → one pass; the coordinator's fifth-pass ledger corrected, sheet (17) corrected). Revision 1
  by the coordinator (07:46 PT; 19 replacements merging both; 65 pp.; md5 ce1c6aa0… / 0039190a…; clean build); confirmations requested.
  Audit 1 confirmation (07:48 PT): PASS. Audit 2 confirmation (07:50 PT): PASS → **N060 PAPER v5 FINAL (65 pp.)**; main.pdf committed; sheet and README updated.
- N029 constructor E done (09:29 PT): λ < 1 NOT reached; modest results (cubes: the gain at fixed λ < 1 is at most exponentially small in p; the per-level argument
  cannot be repaired; outside-mass bounds; conditional on (OM_C) a larger range). Recorded unaudited; no audit commissioned.
- N112 constructor F done (09:13 PT): odd n NOT reached; modest results (≥ 2 crossings per quadrant for odd n ≥ 5; end-sign structure; conditional m ≥ (n−1)/2);
  sign counting cannot finish odd n; missing lemma O₅. Recorded unaudited; no audit commissioned.
- N060 constructor F done (09:10 PT): claims **(AC-atom⁺): every atom is isolated in the support** (window identity + one-sided pressure) ⟹ Lemma AC in full and
  **prob:full under (H1)** (full support ⟹ b·m₁). Hostile F (bc-b714ec73…) and blind F (bc-b868b793…; R1–R3) launched (09:13 PT).
  Hostile F (09:30 PT): VALID WITH FIXES (wording F1–F4); Theorem I and I.1–I.3, I.7 VALID; NEW AFAWCT. Blind F (09:43 PT): R1–R3 proved;
  disclosed exposure of AUDIT.md lines 196–203 (after its proofs). **VERIFIED → N060 sixth pass** (09:50 PT): atoms isolated; prob:full under (H1); N060 PARTIAL
  (stronger); AUDIT, NOTE, YAML, sheet, README updated. Clean confirmation blind F2 of R1 (bc-f0ddcabe…, isolated packet /tmp/n060_clean; outputs in
  /tmp/n060_clean/out/, to be copied into the target) and paper v6 writer (bc-1ad1dba0…; leaves one sentence on the F2 outcome for the coordinator) launched (09:55 PT).
  Clean blind F2 (10:10 PT): **R1 PROVED** (only lem:pointwise; clean access); copied into the target; AUDIT addendum: Theorem I = hostile + two level-1 blinds.
  Paper v6 written (10:40 PT; 72 pp.; main.tex 75687543…, main.pdf a8ac3107…; the writer already filled the F2 sentence from the AUDIT addendum,
  §1.11 line 507). Paper v6 audits 1 (bc-d7f24df7…) and 2 (bc-b0b45f5a…) launched. Audit 1 (11:07 PT): PASS WITH FIXES (RF1 C₁ wording for |p| > ½;
  RF2 item (q) margins vs signed c; RF3 disclosure wording; optional: two one-sided roundings 34.0 → 33.99, 7.1e−15 → 7.2e−15). Audit 2 (11:10 PT): PASS WITH FIXES (R1 = RF1,
  R2 = RF2; optional O1–O5). Revision 1 (11:11 PT): 12 replacements; main.tex 9c8ce8e3…, main.pdf e786678a…, 72 pp.; both confirmations PASS →
  **paper version 6 FINAL** (11:20 PT; 72 pp.).
- N060 constructor G done (11:21 PT): **the window arguments need no (H1)** (extended pairing at admissible cut points; window identity) ⟹ without (H1):
  atoms isolated, prob:gaps, MP/AC, **prob:full (full support ⟹ b·m₁)**, half-lines, structure up to ν|_{A′}; (H1) holds off A′; NS ⟺ ν(A″) = 0. Hostile G
  (bc-cb60a125…) and blind G (bc-53acf74a…; isolated packet /tmp/n060_blindG; outputs /tmp/n060_blindG/out/) launched (11:26 PT).
  Blind G (12:02 PT; clean access): R1–R6 all proved without (H1), by its own route (good/screened windows; endpoint lemma). Hostile G (12:09 PT): VALID
  WITH FIXES (F1–F3). **VERIFIED → N060 seventh pass** (12:12 PT): prob:full and prob:gaps without (H1); N060 PARTIAL (substantially stronger); AUDIT, NOTE,
  YAML, sheet, README updated; paper v7 writer launched (12:14 PT, bc-6f4d55ea…).
  N060 constructor H done (13:33 PT): NS and H1-loc not reached; partial NS (porosity, separated atoms, Cantor sets) and a heuristic that NS may be false;
  recorded unaudited (modest), no audit commissioned.
  Paper v7 written (13:21 PT; 86 pp., 1.09 MB; main.tex 041ab09f…, main.pdf 342aef49…): new §1.9 and Section 14 (Proposition WI, Theorems IP*, T*, Corollaries
  AC*, M*, V*, Proposition FE; † on the hostile-only items); (H1) versions kept; Problems 1 and 3 answered; (NS) as ν(A″) = 0 and (H1-loc) open. Paper v7 audits launched.
  Paper v7 audit 1 (14:06 PT): PASS WITH FIXES (ν ≠ 0 in §1.9; WI two-pass only in the blind's form, §1.12 and Remark 14.27; optional: defect A²Θg(0)). Audit 2
  (14:10 PT): PASS WITH FIXES (same two points). Revision 1 (14:13 PT): 15 replacements; main.tex dba85253…, main.pdf 0786e93f…, 86 pp.; both confirmations PASS
  → **paper version 7 FINAL** (14:20 PT; 86 pp.).
- N178 constructor F done (09:07 PT): claims **log γ is needed** (‖P_Tρ₀‖_∞ ≥ cγ^{1/2}T⁻¹log γ for γ ≥ γ₀, 1 ≤ T ≤ γ^{1/2}) and the upper bound for all t ≥ 1 ⟹
  **exact order γ^{1/2}log γ on t ∈ [1,2]**. Hostile F (bc-bebcb1f2…) and blind F (bc-dbb011d4…; R1–R6) launched (09:10 PT).
  Hostile F (09:32 PT): F1, F8, F9 VALID (minor fixes 1–4; F8's a < 1 < r₀ hitting-density dependency to disclose); NEW AFAWCT. Blind F (09:36 PT):
  R1–R6 proved (its Lemma 5.3 closes the a < 1 < r₀ dependency). **VERIFIED → N178 sixth pass** (09:40 PT): log γ needed; exact order γ^{1/2}log γ on [1,2];
  N178 PARTIAL (substantially stronger); AUDIT, NOTE, YAML (N178, N179), sheets (N178, N179), README updated; paper v6 writer launched (09:47 PT,
  bc-c0846b7b…; remove (∗) if the blind's Lemma 5.3 covers the weak form of Lemma 8.16).
  Paper v6 written (10:48 PT; 51 pp.; main.tex 798a096a…, main.pdf fa098d52…): Theorem L for t ≥ 1, new Theorem N (log γ needed), Corollary M (exact order
  on [1,2]); (∗) removed everywhere (closed by blind F Lemma 5.3); † on Lemmas 9.15, 9.16 (F-A, F2). Paper v6 audits 1 and 2 launched; the seventh pass (τ_C) will go
  into a version 7 if verified.
  Paper v6 audit 2 (11:18 PT): PASS WITH FIXES (4 text fixes: §1.10 v3 paragraph tense; blind disclosure named F-A/F2 too (AUDIT correction added);
  delay coefficients 1 and 2 in the c⁻¹(·) convention; Remark 7.10(c) 0.453 → 0.4574). Audit 1 (11:23 PT): PASS WITH FIXES (R1 = fix 2, R2 = fix 4;
  optional O1–O4). Revision 1 (11:26 PT): 14 replacements + README; main.tex 1eef525f…, main.pdf 96c2327b…, 51 pp.; both confirmations PASS →
  **paper version 6 FINAL** (11:31 PT; 51 pp.). Next: version 7 with the seventh pass (τ_C) if blind G confirms.
- Sixth wave (launched 08:36 PT; STILL OPEN problems; gaps named by the latest verified passes): uncentered-maximal-dimension (N029) constructor E (bc-56cce811…;
  fixed λ ∈ (0,1), every p: repair the centred transport or a decaying family); chemotaxis-bound (N178) constructor F (bc-1decfdcd…; is log γ needed; T ∈ (1,2),
  N(γ,1)); busemann-petty-5-8 (N112) constructor F (bc-a796ed77…; odd n ≥ 5 bodies of revolution: variation diminishing for the half-order operator, slicing);
  reflectionless-products (N060) constructor F (bc-f3433bbc…; (AC-atom): no interior atom).
- N205 constructor C done (07:39 PT): cube problem NOT reached; partial results (δ-uniform invariance for low-degree low-influence f; conditional on the verified
  Corollary H: bounded-degree low-influence and transitive-symmetric f uniformly in n for p ≥ p₀(d)); missing lemma (7.1). Recorded unaudited; no audit commissioned.
- N112 constructor E done (07:06 PT): claims **n = 4 without smoothness** (E2 ends: one vanishing factor suffices, equator not a ridge; E1 interior with h ∈ C¹;
  E3: every BP5 body of revolution in ℝ⁴ is an ellipsoid ⟹ all even n ≥ 4). Hostile E (bc-b70b5840…) and blind E (bc-842ac41b…; level 1, R1–R4) launched (07:09 PT).
  Hostile E (07:29 PT): VALID WITH FIXES (F1–F4 presentation only); E3, E4 NEW AFAWCT. Blind E (07:33 PT): R1–R4 proved (only h ∈ C¹). **VERIFIED → N112 fifth
  pass** (07:35 PT): BP5 bodies of revolution in every even n ≥ 4 are ellipsoids; N112 PARTIAL (stronger); AUDIT, NOTE, YAML, sheet (vii), README updated; Paper 95 v5
  writer launched (07:37 PT, bc-58e15a23…).
  Paper 95 v5 writer done (07:57 PT): 45 pp. (v4: 39); title '… a positive answer for bodies of revolution in even dimensions'; new §8 'Dimension four' (G1 with the
  exact formula, G2 classical; ends theorem (blind route), interior theorem (write-up + blind's monotonicity lemma); Theorem H for every even n ≥ 4; Cor. 8.11);
  Prop. 7.15 and H(b) removed; † removed from Lemma 7.3; md5 2f9adb5f… / 298a4a07…; clean build. Source + STATUS + code committed (PDF held back; 7bdacedb); two
  v5 audits launched: auditor 1 bc-97d138ff… (re-derive the mixed-route proofs), auditor 2 bc-b8457120… (consistency, credits, novelty, code).
  Paper 95 v5 audit 2 (08:15 PT): PASS WITH FIXES (R1–R4: §9.10 numbers vs scripts, §11 'four scripts'); §8 line by line correct; own literature search: no global
  result. Audit 1 (08:23 PT): PASS WITH FIXES (R1–R3 credits; † removal from Lemma 7.3 justified). Revision 1 by the coordinator (08:25 PT; 7 replacements; 45 pp.;
  md5 2b7a62ef… / 5e6820a7…; clean build); confirmations requested.
  Audit 2 confirmation (08:28 PT): PASS. Audit 1 confirmation (08:32 PT): PASS → **PAPER 95 v5 FINAL (45 pp.)**; main.pdf committed; sheet and README updated.
- N029 paper v3 audit 2 (07:06 PT): PASS WITH FIXES (R1–R8, 11 pairs: range p < 1 + λ (not ≤, not 1/(1 − γ_n)); Theorem 6.6 ≤; annulus/disc; §6.6 checks; Melas,
  Aldaz, Grafakos–Kinnunen cited with bibitems). Audit 1 (07:08 PT): PASS WITH FIXES (7, mostly the same). Revision 1 by the coordinator (07:10 PT; 12 replacements
  merging both; 26 pp.; md5 5e61daf2… / 8a4b7e91…; clean build); confirmations requested.
  Audit 2 confirmation (07:11 PT): PASS. Audit 1 confirmation (07:12 PT): PASS → **N029 PAPER v3 FINAL (26 pp.)**; main.pdf committed; sheet and README updated.
- N205 constructor C launched (07:02 PT, bc-908398e4…): the cube problem uniformly in n near p = 2 (missing lemma K5), suggested dichotomy: low influence via an
  invariance principle and the verified Gaussian gain 1 − c(2 − p); an influential coordinate via an inductive / two-point step.
- Fifth wave (launched 06:45 PT; STILL OPEN problems; the gap named by each latest verified pass): busemann-petty-5-8 (N112) constructor E (bc-a82ed960…; n = 4
  without smoothness: one-sided R6 with h ∈ C¹, regularity at the ends); chemotaxis-bound (N178) constructor E (bc-b3611179…; exact non-radial exponent ½, a
  reformulated short-time lemma replacing the false (M2D)); uncentered-maximal-dimension (N029) constructor D (bc-bc693acb…; Question (a) for p ≥ 2: (M2) gain
  inequality, (M1) kernel with coverage > ½, or a negative family).
- N082 constructor C done (06:42 PT): (Q2-int) NOT settled; structural results (parametrization of admissible amplitudes by ρ, real-amplitude class, exact pole
  model — first-order criterion false, moduli lower bounds); missing lemma (ML) multiscale ρ. Recorded unaudited; no audit commissioned.
- N060 constructor E done (06:17 PT): **Lemma AC proved on atom-free intervals** (displacement convexity ⟹ maximum principle MP; Theorem AC0); structure Theorem S
  (Lemma AC on J iff no atom; interior atoms are two-sided limits of atoms); ⟹ non-atomic classification unconditional, **prob:full under (H1) when the closure of
  the atoms is countable**; missing lemma (AC-atom). Hostile E (bc-2eae1eba…) and blind E (bc-c52146af…; level 1, R1–R5) launched (06:21 PT).
  Hostile E (06:47 PT): VALID WITH FIXES (m1–m6 minor; credit Carrillo–Chipot–Huang, Riesz equilibrium theory, Jaye–Nazarov II §9.1); application NEW AFAWCT.
  Blind E (06:57 PT): R1–R4 proved (R1, R3(c), R4(ii) stronger: prob:full when Ā Lebesgue-null), R5 not reconstructed (AC1 one-pass †). **VERIFIED → N060
  fifth pass** (06:59 PT); N060 PARTIAL (stronger); AUDIT, NOTE, YAML, sheet (17), README updated; paper v5 writer launched (07:01 PT, bc-e539980e…).
  N060 paper v5 writer done (07:18 PT): 65 pp. (v4: 57); title unchanged; new §1.7 and Section 12 (Theorems MP, AC0, R (= constructor's S), W′, prob:full for
  Lebesgue-null closure of atoms, HL″, X′, T′; † on TH, AC1, FAT; m1–m6 applied; 7 new references); md5 94ddd4f2… / 6dfbc779…; clean build. Flags: [BHS 4.4.8],
  [ST], [La] unchecked; Theorem X′'s reliance on where absolute continuity enters. Source + STATUS + code committed (PDF held back; 1a8ac96e); two v5 audits
  launched: auditor 1 bc-d2047933… (mathematics), auditor 2 bc-be65479a… (consistency, credits, bibliography, code).
- N213 constructor C done (06:17 PT): prob:L1 at p = 4 NOT proved; modest results (L⁴ identity, antipodal reformulation, flat case for every p > 2, prob:sym ⟸
  weighted Bernstein); missing lemma (AML₄). Recorded unaudited; no audit commissioned.
- N108 constructor G done (06:13 PT): Lemma S NOT proved; modest results (G1: monotone on [0, ½] ⟹ ψ ≡ 1; G2: non-nesting of solutions of ΠK = TK / Π²K = cK in every
  d ≥ 3; G3 shape of simplest counterexamples). Recorded unaudited; no audit commissioned (owner directive; revisit G2 only if capacity frees).
- N178 constructor D done (05:56 PT): the coordinator's target (γ^{1/4} for all data) was false — the first pass's Theorem A1 gives β ≥ 1/2; proved: data in a fixed
  ball keep the radial order γ^{1/4} (Thm D1, Cor. D1′), and **‖P_t‖_{1→∞} ≤ Cγ^{3/4} for all data, t ≥ 2 (Thm D2)** ⟹ 1/2 ≤ β_2 ≤ 3/4 (source: ≤ Cγ); missing lemma
  (M2D) for γ^{1/2}log γ. Hostile D (bc-905b056c…) and blind D (bc-384c6422…; level 1, R1–R5) launched (06:00 PT).
  Hostile D (06:21 PT): main claims VALID / VALID WITH FIXES (F1–F6), both exponents proved; item 6 INVALID: (M2D) false as stated (short-time 1/v blow-up), D3
  vacuous (F7 retag). Blind D (06:31 PT): R1–R5 proved (C ≤ 790 for R4; far starts even O(γ^{1/4})). **VERIFIED → N178 fourth pass** (06:33 PT): exponent in
  [½, ¾]; (M2D) failed; N178 PARTIAL (stronger); AUDIT, NOTE, YAML, sheet, README updated; paper v4 writer launched (06:35 PT, bc-139794cf…).
  N178 paper v4 writer done (06:52 PT): 36 pp. (v3: 31); new §9 (Lemma 9.1 skew product, Thm 9.3, Theorem K (disk: γ^{1/4}(1+ρ)), Theorem L (all data, t ≥ 2:
  Cγ^{3/4}; far field from the blind), Cor. M (exponent in [½, ¾])); Problem 12.7 (exact exponent); Remark 12.8 ((M2D) false); md5 19236114… / 586945d6…; clean
  build. Flags: Theorem L uses Lemma 8.16 (†) as A(γ) ≤ Cγ^{1/2}; [Ga], [PR] from memory. Source + STATUS + code committed (PDF held back; d8871b2b); two v4
  audits launched: auditor 1 bc-7d96a1d8… (mathematics; decide the Lemma 8.16 dependence), auditor 2 bc-a9f9f518… (consistency, credits, literature, code).
  N178 paper v4 audit 2 (07:18 PT): PASS WITH FIXES (R1a abstract 'For γ ≥ 100'; R1b '{|x| ≤ ϱ}'; R2 Lemma 9.1 remark; R3–R5 wording); [Ga], [PR] correct.
  Audit 1 (07:23 PT): PASS WITH FIXES (R1–R4; Lemma 8.16 weak form not two-pass for a < 1 < r₀, but a cruder two-pass bound suffices: ‡ paragraph, no † needed).
  Revision 1 by the coordinator (07:25 PT; 9 replacements merging both; 37 pp.; md5 89361458… / 52f097e1…; clean build); confirmations requested.
  Audit 1 confirmation (07:27 PT): PASS. Audit 2 confirmation (07:32 PT): PASS (‡ paragraph verified) → **N178 PAPER v4 FINAL (37 pp.)**; main.pdf committed;
  sheet and README updated.
- N205 paper v2 writer done (05:55 PT): 21 pp. (v1: 14); title 'On the sharp constant in the L^p Poincaré inequality on the Hamming cube and in Gauss space for
  1<p<2'; new §8 (Ehrhard reduction credited as known, sketch; Theorem G 1D gain 1 − c(2−p), c = 0.011; Corollary H all n; affine bound 0.044δ; p₀ = 2 − 10⁻⁶
  only in a † remark); Problem 9.1 (Gaussian threshold ≈ 1.1156); md5 51b522e5… / bf09a363…; clean build. Flags: Prop. 8.11 (constant combination) ‡; the level-2
  blind's linear-term lemma has a slip in an intermediate step (paper uses the write-up's lemma); 7 references from memory. Source + STATUS + code committed (PDF
  held back; 6f9cd44f); two v2 paper audits launched: auditor 1 bc-977d9842… (mathematics; Prop. 8.11; decide the blind's slip and the two-pass claim), auditor 2
  bc-92ac3b50… (consistency, credits, bibliography, code).
- N060 paper v4 audits (05:46 / 05:53 PT): audit 1 PASS WITH FIXES (R1–R9), audit 2 PASS WITH FIXES (F1–F7; F2 moderate: Theorem U credit); no math error.
  Revision 1 by the coordinator (05:55 PT; 11 replacements merging both; 57 pp.; md5 4dc20d0d… / e36a69ca…; clean build); confirmations requested.
  Audit 1 confirmation (05:58 PT): PASS. Audit 2 confirmation (05:58 PT): PASS (W_ν ≡ 2/β verified) → **N060 PAPER v4 FINAL (57 pp.)**; main.pdf committed; sheet
  and README updated.
- N112 blind reconstruction D done (05:52 PT; bc-5c63bf6b…): R1–R6 all proved at level 1, incl. **R5: every (BP5) body of revolution in even n ≥ 6 is an
  ellipsoid** (simpler route: one fixed window); unrequested one-pass extra: n = 4 under C^{1,1} of ρ at the ends. Hostile D (06:06 PT): VALID WITH FIXES (F1–F7 minor;
  D4 NEW AFAWCT). **VERIFIED → N112 fourth pass** (06:08 PT): BP5 bodies of revolution in even n ≥ 6 are ellipsoids; N112 PARTIAL (stronger); AUDIT, NOTE, YAML,
  sheet (vi), README updated; Paper 95 v4 writer launched (06:10 PT, bc-b147cadb…).
  Paper 95 v4 writer done (06:45 PT): 39 pp. (v3: 33); title 'The fifth Busemann–Petty problem: faces of solutions, and a positive answer for bodies of
  revolution in even dimensions at least six'; new §7 (Lemma 7.1, Cor. 7.6 with F1, Thms 7.12–7.13, Theorem H(a) even n ≥ 6, H(b)† n = 4 under C² and Lipschitz ρ′
  at the ends); main proofs follow the BLIND route (the hostile audited the constructor's route, given in Remark 7.14 with F2–F6); md5 e6e9db53… / 6301dab0…; clean
  build. Source + STATUS + code committed (PDF held back; db560640); two v4 paper audits launched: auditor 1 bc-e1778817… (the blind-route proofs line by line),
  auditor 2 bc-2f0dabc8… (consistency, credits, literature, code).
  Paper 95 v4 audit 2 (07:06 PT): PASS WITH FIXES (3 wording/count: test_D1 299 polygons 5–37 vertices; abstract and intro: C² near a AND near π/2 − a for n = 4);
  §7 mathematics correct. Audit 1 (07:13 PT): PASS WITH FIXES (R1–R7 wording; §7 line by line). Revision 1 by the coordinator (07:15 PT; 7 replacements merging
  both; 39 pp.; md5 c1c14d99… / 6709cbc4…; clean build); confirmations requested.
  Audit 2 confirmation (07:18 PT): PASS. Audit 1 confirmation (07:19 PT): PASS → **PAPER 95 v4 FINAL (39 pp.)**; main.pdf committed; sheet and README updated.
- N029 constructor C done (05:42 PT): **C^cov_n ≤ 1/κ_n < 2 for every n** (continuous average of maximal centred cubes + ray argument; Whitney discretisation),
  and a dimension-free level-set inequality for M_λ over every symmetric convex body ⟹ **ε*_K(n,p,1) > (p/(2(p−1)))^{1/p} − 1 for 1 < p < 2, all n, all K** (would
  answer Question (a) for p < 2). Coordinator re-derived the ray bound and γ_n(λ). Hostile C (bc-f06536f7…; with a serious novelty search) and blind C
  (bc-662e8d55…; level 1, R1–R5) launched (05:46 PT).
  Blind C (06:14 PT): R1–R5 proved. Hostile C (06:14 PT): C0–C3 VALID, C4–C5 VALID WITH FIXES (F1a, F1b, F2); C1–C4 NEW AFAWCT. **VERIFIED → N029 third pass**
  (06:16 PT): Question (a) answered for 1 < p < 2 (dimension-free, all K); C^cov_n < 2; N029 PARTIAL (stronger); AUDIT, NOTE, YAML, sheet (vi), README updated;
  paper v3 writer launched (06:19 PT, bc-83a4ce7b…). Writer done (06:40 PT): 25 pp. (v2: 20); title '… dimension-free bounds for 1<p<2 and fractional
  covers touching the boundary'; new Theorem D (intro) and §6 (C0–C5 with F1a, F1b, F2; old Theorem D → Prop. 6.10); md5 80966d43… / 26c995c2…; clean build. Flags:
  notation renames, thmCov removed, Melas/Aldaz/Grafakos–Kinnunen without bib entries. Source + STATUS + code committed (PDF held back; a3b57fd2); two v3 paper audits launched: auditor 1 bc-419ae973… (mathematics), auditor 2
  bc-bca2862b… (consistency, credits, literature incl. Melas/Aldaz/Grafakos–Kinnunen, code). N205 paper v2 audit 2 (06:14 PT): PASS WITH FIXES (R1 δ₁ in Prop. 8.11; R2 marks
  paragraph). N205 v2 audit 1 (06:29 PT): PASS WITH FIXES (R1 disclose the blind's slip — real but minor, two-pass claim stands; R2 marks; R3 δ₁).
  Revision 1 by the coordinator (06:31 PT; 3 replacements merging both; 21 pp.; md5 84c5f4da… / f57def33…; clean build); confirmations requested.
  Audit 1 confirmation (06:33 PT): PASS (c₁/(2C₄²) required and correct; the 'other constants' clause accurate). Audit 2 confirmation (06:34 PT): PASS →
  **N205 PAPER v2 FINAL (21 pp.)**; main.pdf committed; sheet and README updated.
- Fourth wave of follow-up passes on STILL OPEN tier-A/B problems (launched 05:38 PT, owner directive: main problems, no constant work), each on the missing lemma
  named by its latest verified pass: reflectionless-products (N060) constructor E (bc-5a8308a8…; Lemma AC: σ-harmonicity on the interior of the support ⟹ prob:full
  under (H1)); projection-body-fixed-points (N108) constructor G (bc-45c1ebeb…; Lemma S / reverse Jensen S*, never attacked directly); chemotaxis-bound (N178)
  constructor D (bc-7eaf68a4…; non-radial exponent β of N(γ,1), target γ^{1/4}; then Q2(b)); heat-smoothing-real (N213) constructor C (bc-69cca212…; prob:L1 at
  p = 4 and other p > 2 not reached by the power trick; fallback prob:sym); bilipschitz-factorization (N082) constructor C (bc-9f852507…; (Q2-int) from test case S8,
  either an amplitude with a uniform bound or a multi-point obstruction).

## Open but attacked (no full solution)
energy-chain uniform bound (W001-Q7; round 4 reduced the zero-data case to front stability ML-W); lp-boundary conjecture (ML); mps-inequality
(C(1) > 0?); basin-tails exact order; smooth backward uniqueness, general C^∞ case (ML∞); cww exact value; N087 optimal exponent (≤ 3 now);
N129 (is A_∞ = 4? open for ratios > 2); N064 exact order of the length tail; N180 smooth case of Nazarov–Zumbrun.

- Checkpoint 22:00 PT (Dec 10): no external commits; README intro and status disks already in build_index.py. Final-assembly dry runs: build_report.py → 237 problems,
  107 with results, 98 final papers, 2093 pp. (committed REPORT.md restored; the intro now says "December 6–11, 2026", the FINAL-BUILD NOTE of 17:32 PT done);
  build_combined.py → /tmp/combined_dryrun.pdf, 4-page cover + 98 papers, 2097 pp., 37.4 MB, 33 s. Guard: the root paper.pdf now capped at 48 MiB
  (was 1 MiB, which would have refused it). Running: N060 constructor K (bc-291f55cd…; files untracked until it returns).
  Sheet QA (mechanical, all 237 sheets): paper versions and page counts match every final paper; one stale header fixed (N099: "version~1 final,
  version~2 in preparation" → "version~3 final"; sheet PDF rebuilt). No new wave: K is the last constructor before final assembly.

- N060 constructor K done (22:29 PT): (NS) under (H1) NOT decided; rigorous reduction to (LG_κ) (gaps next to atoms in finite periodic equilibria, linear in
  the weights, uniformly in the discretization level): (LG_κ) ⟹ PLG ⟹ (H1) for the measure of Theorem ND ⟹ (NS) false, and ν_na ≤ C m₁ (O1). Numerics: (LG) minima
  0.66–0.94. Launched 22:40 PT: constructor L (bc-4db3fa29…, (LG), ~2h15), hostile K (bc-4866748c…), blind K (bc-ef94082d…; R1–R5). If L proves (LG) by ~01:00 PT:
  hostile L + blind L, then paper v9 (writer + 2 audits) before ~05:00 PT; else K (+L) recorded, v8 stays final.
  Blind K (22:48 PT): R1–R6 PROVED (R3 stronger: λ = 1). Hostile K (22:50 PT): VALID WITH FIXES (F1–F7). **VERIFIED → N060 eleventh pass** (22:58 PT): (NS)
  under (H1) reduced to (LG_κ); N060 PARTIAL; AUDIT, NOTE, YAML, sheet item (21), README updated. Paper v9 writer launched (22:59 PT, bc-6f6114a0…).
  Paper v9 writer done (23:17 PT): 104 pp. (v8: 96); new §16 (reduction; Prop 16.2, Lemmas 16.5–16.10, Thm 16.12, Lemma 16.14, Rem 16.16); main.tex 96d2667b…,
  main.pdf 1f9dc0bd…; 24 code files; two paper audits launched (23:19 PT).
- Checkpoint 23:30 PT: no external commits; nothing stalled. Running: N060 paper v9 audits 1, 2 (bc-e6a8e586…, bc-f7be002e…); constructor L (bc-4db3fa29…, due
  ~00:55 PT; interim, unaudited: single-atom case proved (gaps ≥ (1−β)^{1/β}W), (LG) reduced to the medium bound (MED) via a merging comparison principle; (MED)
  follows from a monotonicity property (Stretch), numerically true). Final assembly from ~05:00 PT.
- N060 paper v9 audits (23:38, 23:40 PT): both PASS WITH FIXES (a1 R1–R6, a2 R1–R4). Revision 1 (23:42 PT): 11 replacements (incl. a2 O4 "reduces to" →
  "would follow from"); main.tex 406947e8…, main.pdf 2021ad24…, 104 pp.; confirmations requested.
  Confirmations: a1 FAIL (one more marker fix: Theorem IP*), a2 PASS (+ optional §1.12 wording). Revision 2 (23:50 PT, 2 replacements): both PASS →
  **paper version 9 FINAL** (23:56 PT; 104 pp.; main.tex 14af7aba…, main.pdf a9ae7f5b…).
- N060 constructor L done (23:54 PT): CLAIMS (DG_{2κ_β²}) for every discrete periodic equilibrium (κ_β = (1−β)^{1/β}) via a monotone harmonic measure lemma
  (L.H) and merging monotonicity (L.9) ⟹ with Theorem 16.12: (NS) under (H1) FALSE. Hostile L (bc-8f240f8a…) and blind L (bc-752455d1…; R1–R6) launched
  (00:00 PT). If VERIFIED by ~01:15 PT: N060 update + paper v10 (writer + 2 audits) before final assembly.
  Hostile L (00:13 PT): VALID WITH FIXES (minor). Blind L (00:16 PT): R1–R6 PROVED (own routes; R4 stronger). **VERIFIED → N060 twelfth pass** (00:20 PT):
  **(NS) under (H1) is FALSE** (measures of Theorem ND satisfy (H1), PLG, ν(A″) > 0, bounded density); N060 PARTIAL (substantially stronger); AUDIT, NOTE, YAML,
  sheet item (22), README updated. Paper v10 writer launched (00:21 PT, bc-12f5cbc0…).
  Paper v10 writer done (00:36 PT): 114 pp. (v9: 104); new §17 (gap law; Theorem 17.18: (NS) fails under (H1)); main.tex 49c5e905…, main.pdf bbb52d39…;
  16 code files; verdict wording corrected (L.1, L.1a, L.H2 single pass as statements); two paper audits launched (00:40 PT).
- Checkpoint 01:00 PT: no external commits; nothing stalled. N060 paper v10 audit 2 (00:58 PT): PASS WITH FIXES (R1a–f markers for L.1/L.1a/L.H2; R2 Remark
  17.19 normalization κ_β²ν({a})/M⋆; R3 † on sharpness; R4 wording; R5 ‡ for the every-minimizer extension). Audit 1 running (bc-f53eee31…).
  Audit 1 (01:00 PT): PASS WITH FIXES (F1–F7; F7 abstract: gap divided by the period). Revision 1 (01:02 PT): 13 replacements; main.tex 876f828f…,
  main.pdf de6c77b2…, 114 pp.; confirmations requested.
  Confirmations: a1 FAIL (one stray comma), a2 PASS. Revision 2 (01:15 PT): both PASS → **paper version 10 FINAL** (01:20 PT; 114 pp.; main.tex 934dcd47…,
  main.pdf 4c69a685…).

- N060 constructor M done (01:36 PT, ~10 min): Theorem M claimed — every periodic reflectionless measure minimizes its rearrangement energy (converse of Prop minrefl),
  minimizers = translations on the support, discrete approximation, PLG(2M/κ_β²), (H1), bounded density, gap laws; consequences: (H1-loc) and the singular question
  answered for periodic measures; product measures in ℝ^d periodic transversally. Hostile M (bc-7acad883…) and blind M (bc-8422968a…; R1–R6) launched (01:40 PT).
  Hostile M (01:52 PT): VALID WITH FIXES (F1–F4, no gap). Blind M (01:54 PT): all items PROVED. **VERIFIED → N060 thirteenth pass** (01:58 PT); AUDIT, NOTE,
  YAML, sheet item (23), README, OPEN_STATUS updated. Paper v11 writer launched (02:00 PT, bc-1eb924d7…).
  Paper v11 writer done (02:16 PT): 121 pp. (v10: 114); new §18 (periodic reflectionless measures: Lemma 18.1, Theorem 18.2, Lemma 18.3, Prop 18.5,
  Theorems 18.7, 18.8, Cors 18.10–18.12); main.tex 2ee613a5…, main.pdf 1080f5e6…; two paper audits launched (02:18 PT). Constructor N (non-periodic, bc-1da31fd2…) running.
- Checkpoint 02:30 PT: no external commits; nothing stalled. N060 paper v11 audit 1 (02:28 PT): PASS WITH FIXES (F1 Prop 18.5 proof uses (★) for the limit T;
  F2 §19.1 |S|>0 overclaim; F3 Remark 18.9(b) consecutive atoms; F4a–i remove the two ‡ marks, both thirteenth-pass checks verified them). Audit 2 and constructor N running.
  Audit 2 (02:38 PT): PASS WITH FIXES (R1–R9: the same ‡ removal, R9 blind file list). Revision 1 (02:40 PT): 13 replacements; main.tex b126f465…, main.pdf
  9456fe72…, 121 pp.; confirmations requested.
  Both confirmations PASS → **paper version 11 FINAL** (02:45 PT; 121 pp.; main.tex b126f465…, main.pdf 9456fe72…).
- N060 constructor N done (03:10 PT): CLAIMS (B) answered for ALL k-reflectionless measures (non-atomic part absolutely continuous, locally bounded density near
  two-sided points; window minimality, window harmonic measure/merging, continuum window equilibrium with smooth density); (A) reduced to atom–atom energy.
  Hostile N (bc-335e690d…) and blind N (bc-0328391e…; R1–R7) launched (03:20 PT). If VERIFIED by ~04:30 PT: paper v12 before final assembly (~07:00 PT).
  Blind N (03:32 PT): R1–R7 PROVED (R2(c) corrected: uniform atom cells). Hostile N (03:43 PT): no claim invalid (N.8a fix). **VERIFIED → N060 fourteenth pass**
  (03:48 PT): no k-reflectionless measure has a singular continuous part; (H1) near two-sided points ⟺ atom–atom energy locally finite. AUDIT, NOTE, YAML, sheet item
  (24), README, OPEN_STATUS updated. Paper v12 writer launched (03:50 PT, bc-45ae4584…).
- Checkpoint 04:00 PT: no external commits; nothing stalled. Running: N060 paper v12 writer (bc-45ae4584…); constructor O (fifteenth pass, bc-074a6a52…, 90 min):
  (H1-loc) for non-periodic measures (two-sided atom gap law in windows / periodization / counterexample). Final assembly ~07:00 PT.
  Paper v12 writer done (04:02 PT): 131 pp. (v11: 121); new §19 (Theorem 19.13: no singular continuous part; Cor 19.14); main.tex f674fc41…, main.pdf 335171d8…;
  two paper audits launched (04:05 PT).
  v12 audit 2 (04:16 PT): PASS (no required fixes; Hörmander §18.1 correct; 4 optional wording suggestions). Audit 1 running.
  v12 audit 1 (04:17 PT): PASS WITH FIXES (one: R1, a false clause after Cor 19.14). Revision 1 (04:20 PT): R1 only; main.tex 6af926be…, main.pdf 240030e8…, 131 pp.;
  confirmations requested.
  Both confirmations PASS → **paper version 12 FINAL** (04:24 PT; 131 pp.; main.tex 6af926be…, main.pdf 240030e8…).
- N060 constructor O done (04:47 PT): CLAIMS (H1-loc) at every accumulation point of atoms strictly inside the convex hull of S (O.7) ⟹ (H1) whenever S is
  unbounded on both sides (O.8); edge case conditional. Hostile O (bc-4d5edef4…) and blind O (bc-740f924b…; R1–R4) launched (04:52 PT). Final assembly timer
  moved to ~08:00 PT (nazarov-final-assembly-v3).
  Hostile O (04:59 PT): no gap (minor fixes). Blind O (05:08 PT): R1–R4 PROVED (own route for R3). **VERIFIED → N060 fifteenth pass** (05:12 PT): (H1) near
  every accumulation point of atoms strictly inside [inf S, sup S]; (H1) whenever S is unbounded on both sides. AUDIT, NOTE, YAML, sheet item (25), README,
  OPEN_STATUS updated. Paper v13 writer launched (05:14 PT, bc-b0b5b829…, 40 min).
  Paper v13 writer done (05:24 PT): 139 pp. (v12: 131); new §20 ((H1) near accumulation points; Theorem 20.8, Cor 20.9); main.tex 1ef5d4ad…, main.pdf 820b069b…;
  two short paper audits launched (05:26 PT).
  v13 audits (05:34, 05:36 PT): both PASS WITH FIXES (a1 R1a,b markers; a2 §1.9 stale sentence). Revision 1 (05:38 PT): 3 replacements; main.tex c942d9e9…,
  main.pdf 3ea6a707…, 139 pp.; confirmations requested.
  Both confirmations PASS → **paper version 13 FINAL** (05:44 PT; 139 pp.; main.tex c942d9e9…, main.pdf 3ea6a707…).
- FINAL ASSEMBLY (05:52 PT, commit 9298f6dd): REPORT.md, paper.pdf (2140 pp., 36.2 MiB), README/OPEN_STATUS/CATALOG current; final-assembly timer removed.
  Post-assembly (05:56 PT): N060 constructor P (bc-b7bb79a9…, 90 min) on the edge case ((H1) at a finite end of S in A′). If verified by ~08:30 PT: paper v14 +
  re-assembly (paper.pdf rebuilt once more); otherwise recorded, the assembled deliverable stands.
  Constructor P done (06:14 PT): CLAIMS (H1-loc) at finite ends in A′ ⟹ every k-reflectionless measure satisfies (H1) (P.3 (E2), P.8 (E1′), P.7 uniqueness lemma,
  P.6 self-similar). Hostile P (bc-e1a57b06…) and blind P (bc-2ff4f8dc…; R1–R5) launched (06:18 PT).
  Hostile P (06:28 PT): no fatal error (scope fix). Blind P (06:30 PT): R1–R5 PROVED (re-proved the † Prop 20.10, Lemmas 20.4, 20.5). **VERIFIED → N060
  sixteenth pass** (06:33 PT): EVERY k-reflectionless measure satisfies (H1). AUDIT, NOTE, YAML, sheet item (26), README, OPEN_STATUS updated. Paper v14 writer
  launched (06:35 PT, bc-c59976e1…, 35 min); then 2 audits, then re-assembly (REPORT, paper.pdf).
  Paper v14 writer done (06:41 PT): 143 pp.; new §21 (Theorem 21.6, Cor 21.7: every reflectionless measure satisfies (H1); Cor 21.8; Rem 21.9 scope);
  main.tex 6f55c0d7…, main.pdf 8b433b00…; two short audits launched (06:43 PT).
  v14 audits (06:51, 06:53 PT): both PASS WITH FIXES (a1 R1–R3 marker for the product statement; a2 ≤ fix, §1.13 files). Revision 1 (06:56 PT): 5 replacements;
  main.tex 49d68b49…, main.pdf 66a89c0d…, 143 pp.; confirmations requested.
  Both confirmations PASS → **paper version 14 FINAL** (07:08 PT; 143 pp.; main.tex 49d68b49…, main.pdf 66a89c0d…). Re-assembly follows.
- RE-ASSEMBLY (07:12 PT, commit 29f16c3b): REPORT.md, paper.pdf (2144 pp., 36.3 MiB). Owner: continue until 11:00 PT. Post-assembly (07:20 PT): N060
  constructor Q (bc-ad5df159…, 40 min): variational characterization of ALL reflectionless measures on the line (reflectionless ⟺ window identity ⟺ window
  minimality) and local rigidity. If verified and written by ~10:00 PT: paper v15 + re-assembly; otherwise recorded; the assembled deliverable stands.
  Constructor Q done (07:32 PT); hostile Q (07:40 PT): VALID WITH FIXES; blind Q (07:43 PT): R1–R3 PROVED. **VERIFIED → N060 seventeenth pass** (07:47 PT):
  variational characterization of all reflectionless measures on the line + rigidity off compact sets. Sheet item (27), YAML, NOTE, README, OPEN_STATUS updated.
  Paper v15 writer launched (07:49 PT, bc-40bc0a0d…, 25 min); then audits, then re-assembly (~09:15 PT).
  Paper v15 writer done (07:57 PT): 148 pp.; new §22 (Theorem 22.4, Cor 22.7 rigidity, Cor 22.9); main.tex c9069556…, main.pdf 9e5a97ea…; two audits launched (07:59 PT).
  v15 audits (08:04, 08:05 PT): both PASS WITH FIXES. Revision 1 (08:08 PT): 3 replacements; main.tex ce0d3c53…, main.pdf 07da709c…; confirmations requested.
  Both confirmations PASS → **paper version 15 FINAL** (08:12 PT; 148 pp.; main.tex ce0d3c53…, main.pdf 07da709c…). Re-assembly follows.
- RE-ASSEMBLY (08:17 PT, commit 24f0c6c6): REPORT.md, paper.pdf (2149 pp.). Sheet QA (08:20 PT): 0 issues. Owner: continue. Constructor R (bc-851f04d6…,
  35 min): half-line reflectionless measures of growth o(R^{1+β/2}) are single atoms? Safety rule for the last hours: any v16 is written in a separate draft folder
  and copied into place only after both paper audits confirm; otherwise v15 and the 08:17 PT assembly stand.
  Constructor R done (08:31 PT, partial); hostile R (08:40 PT): cosmetic fixes; blind R (08:42 PT): R1–R3 PROVED. **VERIFIED → N060 eighteenth pass** (08:46 PT):
  half-line regularly varying / power growth below R^{1+β/2} ⟹ single atom (with the exceptional index 1+β not excluded); closure under vague limits. Sheet item (28),
  YAML, NOTE, README, OPEN_STATUS updated. Paper v16 writer launched in paper/reflectionless-products/v16_draft/ (08:48 PT, bc-a37e2779…, 20 min).
  v16 draft done (08:52 PT): 152 pp., v16_draft/main.tex 9bc0f95b…, main.pdf 5044924b… (main.tex in place still v15). Correction recorded: the blind does not
  exclude κ = 1+β. Two paper audits on the draft launched (08:56 PT).
  v16 audits: a2 PASS, a1 PASS WITH FIXES (2 wording); draft revision 1 confirmed by both → copied into place; **paper version 16 FINAL** (09:10 PT; 152 pp.;
  main.tex b28c06d7…, main.pdf de870f32…); v16_draft/ removed. Re-assembly follows.
- RE-ASSEMBLY (09:15 PT, commit 98783ecb): REPORT.md, paper.pdf (2153 pp.). Owner: continue. Constructor S (09:20 PT, bc-388c42de…, 25 min): half-line,
  one-sided bound N = O(R^κ), κ < 1+β/2 ⟹ single atom? / exclude index 1+β. Same safety rule (draft folder; v16 + 09:15 PT assembly stand otherwise).
  Constructor S (09:29 PT) proved the half-line growth conjecture; hostile S + blind S → **VERIFIED → nineteenth pass** (09:40 PT); sheet item (29); paper v17 drafted in
  v17_draft/, audits a1 PASS, a2 PASS WITH FIXES (1), revision confirmed by both → copied into place: **paper version 17 FINAL** (09:55 PT; 154 pp.; main.tex 03aa8eba…,
  main.pdf 06380be5…); v17_draft/ removed. Re-assembly follows.
- RE-ASSEMBLY (09:59 PT, commit 44ee25ae): REPORT.md, paper.pdf (2155 pp.). FINAL STATE for the 11:00 PT deadline; no agent running; checkpoint timer removed.
- FINAL REFRESH (10:24 PT, owner request): all 195 problem PDFs rebuilt (scripts/build.sh, 0 failures, fixed SOURCE_DATE_EPOCH); README index, OPEN_STATUS.md,
  CATALOG.md and REPORT.md regenerated (unchanged, already current); paper.pdf rebuilt with identical content (98 papers, 2155 pp.), committed copy kept.

## Next steps
1. Process returns as above (record verdicts in AUDIT.md/NOTE.md/problems.yaml; sync problem PDFs; papers; audits; revisions; confirmations).
2. More targets from the untargeted medium-tractability list as capacity allows (seventh wave: N006, N022, N135, N152; eighth wave: N036, N209, N137, N233; ninth wave: N031, N163, N004, N105; tenth wave: N032, N104, N223, N170; eleventh wave: N069, N078, N121, N216; twelfth wave: N147, N165, N107, N162; thirteenth wave: N047, N080, N083 (+ N069 constructor B); fourteenth wave: N166 + N228, N077, N140; fifteenth wave: N167, N133; sixteenth wave: N134, N161; seventeenth wave: N059, N055, N056, N191 (+ N210 audit and constructor B); eighteenth wave: N060, N123, N186; nineteenth wave: N095, N215; twentieth wave: N187, N099; remaining e.g. N174 (vague), N084 (UNCLEAR), N062 (≡ Ortel–Smith, skipped)).
3. Cleanup pass of `problems/REVIEW_NOTES.md`: DONE (41 items; report `problems/CLEANUP_REPORT.md`; the 3 proposed yaml changes applied after
   checking the evidence; reported inconsistencies fixed). Remaining: rebuild all PDFs before the final report.
4. Final (on Fri Dec 11: start ~05:00 PT, done well before 11:00 PT; NOT on Dec 8): `python3 scripts/build_report.py` writes REPORT.md (problems checked, what was proved, confirmed open,
   what failed, papers; draft committed 2026-12-07 23:10 PT); `python3 scripts/build_combined.py` builds paper.pdf (cover with table of
   contents + all FINAL papers; pdfunite → Ghostscript → pypdf metadata; ≈ 20 MB, tested; build ONCE at the end to keep the history small);
   README refresh; final STATE.md.

## Standing author rule (owner, 2026-12-06)
Every author line of our outputs (paper/note `\author`, PDF `pdfauthor`, README/REPORT 'by' lines, problem PDFs, citations of our own papers)
reads exactly "Curated by Paata Ivanisvili" — no affiliation, address or e-mail. Tell every paper-writing sub-agent. Git commit author settings
are unchanged. Literature citations of published works co-authored by Paata Ivanisvili keep their normal form.

## README status disks and results table (owner, 2026-12-06)
Last column of every README row (generated by scripts/build_index.py from problems.yaml): yellow if literature_status is SOLVED;
green / half red-half green only if our_status starts with "verified" (hostile audit + blind reconstruction) and `progress` is
`full` / `partial`; red otherwise (no progress, `progress: none`, claims under audit). Whenever an entry becomes verified, set
`progress` in the same edit and rebuild (the build warns if it is missing). Literature links: `solution_refs` / `status_refs`,
each verified with scripts/check_links.py and scripts/check_link_authors.py before merging.
Since commit 2121ef03 (2026-12-08 11:11 PT, owner's public-README change, generated by build_index.py): disks are 20x20 px everywhere (img
width="20" height="20"); open-problem tables put the PDF link under the problem ID (no PDF column); the results table puts each disk next to its
result word in one "Result" column; long formula-like tokens get <wbr> break points; every table fits the 838 px README box. (Before: 56x56 disks.)
Every reference in the Solution / literature-status columns is a link (DOI or journal page, else arXiv abs, else another stable URL
such as a zbMATH record); arXiv numbers and DOIs inside locators are linked automatically by build_index.py.
README section "Results of this project": every entry with a green/half disk, newest first by `recorded` (column "Found (verified)"); each
such entry needs `result` (solved/disproved/partial), `short_title`, `keywords` (at least five) and `recorded` (+ `recorded_commit`). Set the
first three when the entry becomes verified; after committing, run scripts/record_dates.py (fills `recorded` from git: first commit recording
it as verified in problems.yaml or AUDIT.md; a raised progress level partial → full takes the date of the commit recording the new level) and
rebuild. Never type dates by hand.

Counts table (owner, 2026-12-06 20:14 PT): near the top of the README, generated by `counts_section()` in scripts/build_index.py from the
same disk() classification — SOLVED IN THE LITERATURE (yellow), SOLVED IN THIS REPO (green; solved/disproved split), PARTIALLY SOLVED IN THIS
REPO (half), and OPEN (red) split by literature status STILL OPEN / PARTIALLY SOLVED / UNCLEAR, with a Total row; the build stops if the rows do
not sum to the number of problems. Claims under audit are listed under the table and count as open.

## Editing caution
Do not edit STATE.md with scripted find-next-bullet slicing (that is what truncated it at 14:55 PT); use exact-string replacements or rewrite it whole.

## Git
Commits authored "Paata Ivanishvili", no Co-authored-by trailer: `/home/ubuntu/bin/nzcommit "msg" [nopush]`
(runs `/home/ubuntu/bin/nzsanitize.py`, hooks dir `/home/ubuntu/nz-hooks` with only the secret scanners). `.gitignore` keeps target logs
(`!targets/**/*.log`, `!targets/**/*.out`); paper outputs must be `.txt`.

- 2026-12-07 22:05 PT: the owner added a "How to contribute" note directly on the remote (commit c298eef; README.md and scripts/build_index.py,
  so README rebuilds keep it). Integrated by rebase. That manual rebase gave commit 3eb2a3e a committer field other than Paata (author is Paata);
  it was not rewritten (that would need a force push on main). The helper nzcommit now integrates remote changes itself with Paata as author AND
  committer, and push failures are retried after a rebase.
- 2026-12-21 14:35 PT: sixteenth pass launched, 8 constructors (second targets; brief `targets/SIXTEENTH_PASS_BRIEF.md`): F2 bc-cd121e92 (N207/N205, q = 6 and 8; `targets/cube-poincare-even-exponents/`), A2 bc-8ca0d632, B2 bc-3f80af9b, C2 bc-5201a2e0, D2 bc-d67cdc25,
  E2 bc-3a4b76da, H2 bc-bb55455f, G2 bc-b9112bfb. Reports 15:50 PT, hard deadline 16:05 PT; then audit + blind per result; last recording 17:45 PT. Paper on N207/N205: bc-877e04da (`paper/cube-poincare-duality/`), draft due 15:45 PT.
- 2026-12-21 14:41 PT: N118 recorded (commit 5ee694c1; counts now 46 / 47 / 74 / 70). Paper: bc-3f46f201 (`paper/busemann-k-intersection/`), draft due 16:00 PT. N207/N205 and N127: one check passed each, the other pending. N054: both reports nearly complete.
- 2026-12-21 14:43 PT: N054 recorded (commit be1a9e38; counts now 46 / 47 / 75 / 69). Paper: bc-ae191aad (`paper/cauchy-pv-zero-density/`), draft due 16:05 PT.
- 2026-12-21 14:45 PT: N127 recorded (commit 46362b6b; counts now 46 / 47 / 76 / 68). N194 paper audits: bc-63d545c2 (1), bc-31bc492e (2), due 16:10 PT. N002: audit passed ("answer"); waiting for blind A (bc-c2d94ef2), then record as answered and start a paper on the sharp growth of unconditional constants.
- 2026-12-21 17:25 PT: N148 recorded as solved in the stated sense (commit be49d52e; counts now 46 / 56 / 86 / 49). All six papers of the 16:20 PT batch passed both paper audits; merge workers (due 17:42, hard 17:48 PT): N013 bc-d9ec3b8e, N084/N227 bc-39934c08, N108/N112/N113 bc-0a3d4896, N127/N128 bc-96b3ef46, N095(a) bc-ad9ca38b, N095(b) bc-9a57b733.
  Flotation paper (N123): paper audits bc-21aa0cd4 (1), bc-18cbde4c (2), due 17:52 PT. Papers being written (due 17:52 PT): N073/N063 bc-a8d55f17, N174 bc-0263078b, N148 bc-5158b47c, N012 bc-63ef8e78.
  Results in checks: buoyancy in the plane (N123; audit bc-b2fa7c56, blind bc-c6b73128, 17:45 PT); half-space theorem (N052/N051; audit bc-6860f3cf, 18:00 PT); supplements, due 18:10 PT, audit / blind: R6 for N095 bc-2ca51776 / bc-1df1cea4; buoyancy of unconditional bodies for N123 bc-84a1f128 / bc-e8cb3963; one Λ(4)-set for all exponents for N127 bc-d2658fa5 / bc-ebe1abb5;
  one-sided wave operators in rank three for N013 bc-3f1c3427 / bc-68cbe07d. Last recording 18:30 PT, final assembly 18:35 PT, final report before 19:05 PT.
