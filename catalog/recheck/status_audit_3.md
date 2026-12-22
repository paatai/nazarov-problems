Curated by Paata Ivanisvili

# Status audit, group 3: N029, N067, N235, N049, N181, N188, N116, N099, N109, N092

FIRST VERSION, 22 December 2026, 06:05 PT (work from 05:48 PT). The later problems N161, N125, N115, N186, N095 are still recorded as partial (06:02 PT); they are looked at again at the end.

Read for every problem: the complete sheet, the entry in `problems.yaml`, the `AUDIT.md` of the target (parts on the question, the verdicts and what is open), and the passage of the source. The proofs were not checked again.

## Table

| Problem | Verdict | Why | Proposed change |
|---|---|---|---|
| N029 | **B** | Answers the question that the source asks in words (how does the gain depend on the dimension): no decay. If the question is read as in the title of the sheet ("on n and on λ"), the order in λ is known only in part | `short_title` (it says "order λ²" without the restrictions); sheet and `our_status` are right |
| N067 | **A** | Both points are answered: the mean is less than 8 (it is exactly 8 if a basin is counted once for each of its sectors), and −log P(M ≥ m) is of order m | none |
| N235 | **B** | "u_j(t) ≤ 100, say": answered with an absolute constant; the literal number 100 is not proved | none: sheet, `our_status` and `short_title` say so |
| N049 | **B** | Every pair (p,q) is decided for test functions on the dyadic cubes, which is the setting of the source. With test functions on every cube, as the problem is stated by Martikainen–Mourgoglou–Tolsa, the negative half is recorded only for p, q < 2 | one clause in `our_status`, "dyadic" in `short_title`; one sentence on the sheet (done) |
| N181 | **A** | The counterexample is in the class of the question: A bounded and self-adjoint (even compact, injective, positive), 𝒢 with all conditions of (1.2) | none |
| N188 | **B** | The source does not say which condition replaces "log b/log a irrational" for several ratios. Disproved under two readings (irrational for some pair; for all pairs), open under a third one (no exact relation between products of ratios) | `short_title` should name the open case; sheet and `our_status` are right |
| N116 | **A** | The question asks for K₁ ≠ K₂ with equal chords, also near the unit disc; both are answered. K₂ is a rotation of K₁, which the question allows | none (optional: say in `short_title` that K₂ is a rotation of K₁) |
| N099 | **A** | No for every d ≥ 3, for arbitrary and for small Lipschitz constant, even for C¹ domains; yes for d = 2 | none |
| N109 | **A** | The printed question (Problem 2 of the survey, ℝ³, also near the ball) is answered, and so is the case of every odd dimension | none |
| N092 | **B** | The question is vague. Disproved for individual eigenfunctions; for random combinations of eigenfunctions the expected law holds (windows of growing width; clusters on the round sphere) | `short_title` should say "individual eigenfunctions"; sheet and `our_status` are right |

No C. No earlier complete solution was found for any of the ten problems.

## Details for B, with replacement texts

### N029
*Source* (arXiv:1602.05895, p. 2): "This dependence is a direct consequence of our use of the Besicovitch covering lemma, and we do not know what the true dependence should be." This sentence is about n only. About λ the source says that ε "must (in general) tend to zero as λ → 0" and that its own argument is qualitative. The quotation on the sheet is exact.
*Reading used:* fixed λ ∈ (0,1] and p, dependence on n. Completely answered: two positive constants that depend neither on n nor on K; for λ = 1 and balls the exact constant.
*Other reading:* the sharp dependence on n and λ. Open there: the order as λ → 0 for balls and p = n/(n−2) (between λ² and λ), for bodies other than ellipsoids if n ≥ 3 and p is large, and the best power of λ in bounds uniform in n. The sheet (head line, "Still open") and `our_status` name all of this.
*Problem:* the `short_title` claims "order λ² in the centring parameter" without any restriction. This is proved only for balls, n ≥ 3 and p > n/(n−2); for all bodies there is only the lower bound cλ², and for p < n/(n−2) there is no decay at all.
*Replacement for `short_title`* (198 characters):
> Lower bounds for uncentered and almost centered maximal functions do not decay with the dimension, for any symmetric convex body (solved); the order in the centring parameter λ is known only in part

### N235
*Source* (archived page, problem 7): "Can one conclude that u_j(t) ≤ 100, say, for all j and for all t." The quotation is exact. "Say" makes the number an example, so an absolute constant is the natural reading. Under the literal reading the question is open; proved are u_k ≤ 100 for the sites k ≤ 6800 and growing explicit bounds. All three texts say this. No change.

### N049
*Source* (arXiv:1206.0907v2): Definition 2.3 and Theorem 2.10 use systems "indexed by all dyadic cubes"; the abstract says "Every cube is assumed to support two non-degenerate functions". Martikainen–Mourgoglou–Tolsa (arXiv:1512.02950, p. 1) state the problem with a test function "for every cube Q". So the second reading is reasonable.
*Reading used:* dyadic cubes. Every pair (p,q) is decided.
*Other reading:* all cubes. The positive half is the same. The negative half is recorded for p, q < 2 only; not settled: d ≥ 4, max(p,q) ≥ 2, 1/p + 1/q > d/(d−1). (`AUDIT.md`: there is a proof for this case, with one reading only.)
The sheet names the difference; I made the sentence in "What remains" explicit. In `our_status` the open variant is missing.
*Replacement in `our_status`:* the last sentence, "Open variants with stronger hypotheses, for d ≥ 3 and 1/p + 1/q > d/(d − 1): the same test functions for all truncations of T at once (the formulation of the last two papers), and antisymmetric kernels", becomes
> Open variants with stronger hypotheses, for d ≥ 3 and 1/p + 1/q > d/(d − 1): the same test functions for all truncations of T at once (the formulation of the last two papers); antisymmetric kernels; and, if max(p, q) ≥ 2 (so d ≥ 4), test functions given on all cubes and not only on the dyadic ones

*Replacement for `short_title`* (191 characters):
> Local Tb theorem with L^p test functions on dyadic cubes: testing Tb_Q on Q itself suffices for all exponents if d ≤ 2; for d ≥ 3 exactly if 1/p + 1/q ≤ d/(d − 1), with counterexamples beyond

### N188
*Source* (arXiv:0905.3850v1, pp. 18–19): "we do not know if Theorem 1.1 is valid for measures on arbitrary self-similar measures." Exact. Theorem 1.1 is about the correlation dimension; the abstract names the Hausdorff and packing dimensions as well.
*Readings used:* log λ_i/log λ′_j irrational for some i, j (this is the condition of Peres–Shmerkin for sets, whose terminology the source borrows), and for all i, j. The answer is no in both.
*Other reading:* no exact relation ∏λ_i^{n_i} = ∏(λ′_j)^{m_j}. Open; true under a Diophantine condition and the open set condition by an unrefereed preprint of 2026, which the sheet and `our_status` call a preprint. For the Hausdorff and packing dimensions the answer is yes (known; with overlaps by a preprint of 2023).
The `short_title` does not say that a case is open.
*Replacement for `short_title`* (193 characters):
> Convolutions of self-similar measures: the correlation dimension can be too small although all quotients of logarithms of the ratios are irrational; open if the ratios satisfy no exact relation

### N092
*Source* (arXiv:1003.4237, p. 30): "It is tempting to expect that Theorem 5.7 models what is happening when M is the two-dimensional sphere S² endowed with a generic Riemannian metric g that is sufficiently close (with several derivatives) to the constant one." Exact. The source speaks of a "'randomly chosen' high-energy Laplace eigenfunction".
*Reading used for "disproved":* individual eigenfunctions, reading (ii). The later texts of M. Sodin (2016, 2020) support this reading. Every neighbourhood of the round metric contains an open set in which the law fails for generic metrics; so "generic and sufficiently close" is refuted. Open there: generic metrics outside this open set; whether some portion of the eigenfunctions follows the law.
*Other reading:* random combinations, reading (i). There the expectation is right for windows of growing width on every metric (law of large numbers known, exponential lower tail new) and for single clusters on the round sphere; open are windows of bounded width on perturbed metrics and the upper tail. Sheet and `our_status` say all this.
*Replacement for `short_title`* (198 characters):
> Perturbed sphere: most individual eigenfunctions violate the random-wave count of nodal components, for generic metrics in open sets that reach the round one and for an open cone of small potentials

## Remarks on A

- **N067.** Source (arXiv:math/0510654v3, p. 52 of the PDF; ICM text, p. 14): "we expect that its average equals 8. It is also interesting to look at the decay of the tails of M." Exact. "Order of decay" is answered in the sense of the theorems of the source (different constants in the exponent of the two bounds).
- **N181.** Source, p. 18: exact. (1.1)–(1.2) is the general class; the motivating case 𝒢(x) = B(x,x) (Boltzmann equation) is positive for small solutions and open for large ones. This is named on the sheet and in `our_status`.
- **N116.** Source (preprint of the survey, p. 22): exact. The question is "do there exist …", so the answer is "yes"; "disproved" refers to the conjecture of Barker and Larman, and the sheet explains this. *Optional `short_title`* (183 characters): "Two different planar convex bodies (rotations of each other) with real-analytic boundaries, near any disc of radius r ≥ 1, can have equal chords on all tangent lines of the unit circle".
- **N099.** Source (arXiv:2104.09012, p. 6): exact. The source does not say whether the Lipschitz constant is small; both cases are covered.
- **N109.** Sources: exact (the emphasis of "every" is in the original). The version with equal central sections in addition is open for odd d and is named in all texts; the question of Bonnesen does not contain it. The remark of the first author on MathOverflow (question 70391) also describes Bonnesen's question by maximal sections and projections only.

## Literature (05:51–06:02 PT)

For each problem: arXiv (phrase queries, and the newest papers since June 2025 on 14 topics), Crossref, zbMATH, DataCite, Hexagon; web searches for N029, N181, N188, N099, N109, N116. World Research State: its search page was not usable without the bulk files, which the site excludes for robots; a web search gave no entry on N116. No earlier complete solution was found. Looked at more closely because of their titles: arXiv:2608.01683 (harmonic functions in a half-space whose boundary jet vanishes on a set of positive measure; the function does not vanish on an open part of the boundary, so it does not concern N099); arXiv:2610.10247 (norms of maximal operators, not lower bounds for all functions; does not concern N029).
Results that rest on unrefereed manuscripts are named as such on the sheets and in `our_status` (N049, N188, N092, N116). None of the ten main results depends on one.

## House style

All ten sheets: author line and pdfauthor right, disclosure sentence exactly once, no e-mail address, no name of a company, product, model or assistant.

## Changes made on the sheets (rebuilt: 0 overfull, 0 undefined)

- **N049.** After the quotation: the equations called (H1), (H2) on the sheet have the numbers (1.1), (1.2) in the source. In "What remains": the reading with test functions on every cube, and exactly what is not settled in it.
- **N188.** Page numbers of the quotation: pp. 18–19 instead of p. 19 (twice).
