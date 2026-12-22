Curated by Paata Ivanisvili

# Status audit, group 3: N029, N067, N235, N049, N181, N188, N116, N099, N109, N092; later N161, N125, N115, N186, N095

FINAL, 07:52 PT, 22 December 2026 (work from 05:48 PT; first version 06:05 PT). Of the later problems N161 (recorded 06:09 PT), N115 (06:34 PT), N125 (06:40 PT) and N095 (07:10 PT) are included. N186 is still recorded as partial at 07:52 PT; a prepared verdict and a second reading of its Theorem 1 are below.

Read for every problem: the complete sheet, the entry in `problems.yaml`, the `AUDIT.md` of the target (parts on the question, the verdicts and what is open), and the passage of the source. The proofs were not checked again (exceptions: the short proof on the sheet N161, the proof of N125, the proof for all cubes in N049, and Theorem 1 of N186).

## Table

| Problem | Verdict | Why | Proposed change |
|---|---|---|---|
| N029 | **B** | Answers the question that the source asks in words (how does the gain depend on the dimension): no decay. If the question is read as in the title of the sheet ("on n and on λ"), the order in λ is known only in part | `short_title` said "order λ²" without the restrictions: **applied** 06:41 PT; sheet and `our_status` are right |
| N067 | **A** | Both points are answered: the mean is less than 8 (it is exactly 8 if a basin is counted once for each of its sectors), and −log P(M ≥ m) is of order m | none |
| N235 | **B** | "u_j(t) ≤ 100, say": answered with an absolute constant; the literal number 100 is not proved | none for the reading: sheet, `our_status` and `short_title` say so. The last sentence of `our_status` ("version 2 is in preparation") is outdated since 07:04 PT |
| N049 | **B** | Every pair (p,q) is decided for test functions on the dyadic cubes, which is the setting of the source. With test functions on every cube, as the problem is stated by Martikainen–Mourgoglou–Tolsa, the negative half is recorded only for p, q < 2; for max(p,q) ≥ 2 a proof exists that waited for a second check | **A** if my second reading below is accepted (texts below); otherwise "dyadic" in `short_title` |
| N181 | **A** | The counterexample is in the class of the question: A bounded and self-adjoint (even compact, injective, positive), 𝒢 with all conditions of (1.2), bounded and even small solutions (the question for Lipschitz 𝒢 is a separate problem, N182) | none |
| N188 | **B** | The source does not say which condition replaces "log b/log a irrational" for several ratios. Disproved under two readings (irrational for some pair; for all pairs), open under a third one (no exact relation between products of ratios) | `short_title` should name the open case; sheet and `our_status` are right |
| N116 | **A** | The question asks for K₁ ≠ K₂ with equal chords, also near the unit disc; both are answered. K₂ is a rotation of K₁, which the question allows | none (optional: say in `short_title` that K₂ is a rotation of K₁) |
| N099 | **A** | No for every d ≥ 3, for arbitrary and for small Lipschitz constant, even for C¹ domains; yes for d = 2 | none |
| N109 | **A** | The printed question (Problem 2 of the survey, ℝ³, also near the ball) is answered, and so is the case of every odd dimension | none |
| N092 | **B** | The question is vague. Disproved for individual eigenfunctions; for random combinations of eigenfunctions the expected law holds (windows of growing width; clusters on the round sphere) | `short_title` should say "individual eigenfunctions": **applied** 07:01 PT (last words changed); sheet and `our_status` are right |
| N161 | **B** | The question asks for a function F ∈ L²(ℝ), F ≠ 0, on a set of finite measure with a spectrum of uniform density zero; the answer is yes, with arbitrarily slow growth. If one reads it for indicator functions (the source has them in its theorem as an additional property), it is open | none: sheet, `our_status` and `short_title` say so |
| N115 | **B** | The question itself ("Does it follow that K₁ = K₂?") is answered completely: no, even for C^∞ bodies of positive curvature, and even up to congruence. The source adds that the answer is unknown also near the unit ball; the counterexamples are far from the ball. Near the ball uniqueness holds if one of the bodies is C²-close to it; if both are only Hausdorff-close to the ball it is open | `short_title` should say "far from the ball"; sheet and `our_status` are right |
| N095 | **B** | The source says "other ensembles considered here" and gives no list and no condition. Proved for both of its examples (trigonometric polynomials, Kostlan's ensemble) and their limit fields, in every dimension, in both directions, at the natural speed. Read for all fields of its Theorem 1, the statement is false; which spectral measures are admissible is open | one sentence in `our_status` on parts without a blind reconstruction; sheet and `short_title` are right |
| N125 | **A** | Problem 1 of the paper of 1992 is answered as printed: yes, for all n, l ≥ 1 with one absolute δ; also the inequality that the paper of 1993 asks for | none |

No C. No earlier complete solution was found for any of these problems.

N029 and N092 are applied. The other proposals for the index are still to be decided and are ready as files `/tmp/coord/status_audit_3/Nxxx.yaml` (N188, N115, N095, N235, two versions for N049, optional N116), tested on a copy of `problems.yaml`. They change only `short_title` or `our_status`; so use `KEEP_RECORDED=1` with `apply_yaml.py`.

## Details for B, with replacement texts

### N029
*Source* (arXiv:1602.05895, p. 2): "This dependence is a direct consequence of our use of the Besicovitch covering lemma, and we do not know what the true dependence should be." This sentence is about n only. About λ the source says that ε "must (in general) tend to zero as λ → 0" and that its own argument is qualitative. The quotation on the sheet is exact.
*Reading used:* fixed λ ∈ (0,1] and p, dependence on n. Completely answered: two positive constants that depend neither on n nor on K; for λ = 1 and balls the exact constant.
*Other reading:* the sharp dependence on n and λ. Known in part. Open there (record of 07:02 PT, which contains new results of this morning): the order at the critical exponent p₀(K), for balls n/(n−2) (between λ² and λ); above it for bodies that are neither of class C³ nor polytopes, and a logarithm for polytopes; the best power of λ in bounds uniform in n. The sheet (head line, "Still open") and `our_status` name all of this.
*Problem:* the old `short_title` claimed "order λ² in the centring parameter" without any restriction; this is proved for balls and smooth bodies above the critical exponent only, and below it there is no decay at all.
*Replacement for `short_title`* (198 characters; applied 06:41 PT):
> Lower bounds for uncentered and almost centered maximal functions do not decay with the dimension, for any symmetric convex body (solved); the order in the centring parameter λ is known only in part

### N235
*Source* (archived page, problem 7): "Can one conclude that u_j(t) ≤ 100, say, for all j and for all t." The quotation is exact. "Say" makes the number an example, so an absolute constant is the natural reading. Under the literal reading the question is open; proved are u_k ≤ 100 for the sites k ≤ 6800 and growing explicit bounds. All three texts say this. *Only the last sentence of `our_status` is outdated:* version 2 of the paper is final since 07:04 PT. File `N235.yaml` replaces it by
> Paper final (version 2: the theorem with proof; version 1 contains more explicit bounds and was written before the theorem)

### N049
*Source* (arXiv:1206.0907v2): Definition 2.3 and Theorem 2.10 use systems "indexed by all dyadic cubes"; the abstract says "Every cube is assumed to support two non-degenerate functions". Martikainen–Mourgoglou–Tolsa (arXiv:1512.02950, p. 1) state the problem with a test function "for every cube Q". So the second reading is reasonable.
*Reading used:* dyadic cubes. Every pair (p,q) is decided.
*Other reading:* all cubes. The positive half is the same. The negative half is recorded for p, q < 2 only; for d ≥ 4, max(p,q) ≥ 2, 1/p + 1/q > d/(d−1) the record says: there is a proof, but with one check only, so it is not counted.
Since the update of 06:19 PT the sheet and `our_status` name this reading and what is missing in it. `short_title` does not say "dyadic".

*Second reading of the proof for all cubes (first pass finished 06:18 PT, Section 10 gone through once more 06:26 PT).* This is Theorem C, Section 10 of `targets/local-tb-unbuffered/blind_reconstruction_C.md` (final version, md5 edaf373caa6a019765c1ce4b09cb19d4). I read it line by line, and everything on which it rests: Lemmas 1–3 and Sections 3, 4, 7, 8. I had no part in this target before; I knew the statement and the first remarks of `AUDIT.md`. **Verdict: VALID, no correction needed**, for all p, q ∈ (1,∞) with 1/p + 1/q > d/(d−1), d ≥ 3.

| Step | Check |
|---|---|
| Lemma 1 (walk, s < 2) | phase step (v,w) → (w/π − v, 2v) and (−v, 2v), exit probabilities π and π²/(1−π)², coefficients of the induction, starts in later runs: ✓ |
| Lemma 3 (two companions) | block: w → w − σgτZ; type I needs θ > 1/p′ and p < 2, type II needs θ < 1/q; a further phase is independent of the variables Z: ✓. Constants of the induction recomputed |
| Section 8 (T₀ for q ≥ 2) | the symbol (1−t)(1−t/4) vanishes at the frequencies ±w, ±2w, so φ̃ ∗ ρ = 0 and φ̃ ∗ ρ² = 1; norm at least L/3 − 2: ✓ |
| (10.1) | steps below, at and above the level of Q; step k+1 for type II by conditioning on one event of probability at least π: ✓ |
| (10.2) flux identity | all cases of levels and types by hand; own random model with four levels: defect 7·10⁻¹⁵ |
| 10.3 skeleton | projected balls cover less than ω^⊥; d ≥ 3 used only for the paths; (d−1)(1/p+1/q) > d makes all balls of radius ρ free of cost and all kernels (C2)–(C5) small, with a power of ρ to spare: ✓ |
| (10.4), (10.5) | rays stay in Q or leave it through the side of the larger coordinates; two balls further everything is outside: ✓, also 20,000 random cubes |
| (C1)–(C5) | compatibility conditions and telescoping sums: ✓ by hand and in the model; the gate ball costs C\|R\| in L^p and L^q, and the error there costs C\|R\| in L^{q′} and L^{p′} |
| 10.6 | cross terms tend to 0 with ρ; collar of R harmless, because α vanishes near ∂R: ✓ |

Programs: `catalog/recheck/code_status_audit_3/n049_check10.py`, `n049_lemma3.py`, output `n049_output.txt`.

*If this reading is accepted as the second check,* the answer is the same for test functions on all cubes. Then N049 is **A**, `short_title` stays as it is, and the following texts change (index: file `N049_second_reading.yaml`).
- `our_status`, the sentence "Its test functions are given on the dyadic cubes; … at once." becomes
> Its test functions are given on the dyadic cubes. For every such pair (p, q) there are also counterexamples with test functions on all cubes with sides parallel to the axes at once (two proofs if p, q < 2, always the case if d = 3; one proof, checked line by line by two readers, if max(p, q) ≥ 2).

- `our_status`, end of the last sentence: "…; antisymmetric kernels; and, if max(p, q) ≥ 2 …" becomes "…, and antisymmetric kernels".
- Sheet, "Dyadic cubes and all cubes", the last two sentences become
> For $d\ge4$ and $\max\{p,q\}\ge2$ there are such operators as well, by another construction. Its proof (\texttt{blind\_reconstruction\_C.md}, Theorem~C, in the folder of the audit record) was checked line by line by two readers; it is not in the paper.

- Sheet, "What remains", from "In this form the positive half" to the end of the paragraph becomes
> In this form the answer is the same, for all $p,q\in(1,\infty)$.

*If it is not accepted,* only `short_title` changes (191 characters, file `N049.yaml`):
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
*Other reading:* random combinations, reading (i). There the expectation is right for windows of growing width, for every metric (law of large numbers known, exponential lower tail new), and for single clusters of −Δ + V on the round sphere. Not settled: windows of bounded width on perturbed metrics (the law of large numbers is known in substance for clusters of Zoll metrics and indicated in the literature for unit windows and generic metrics; no bound with a rate), and the upper tail. Sheet and `our_status` say all this.
*Replacement for `short_title`* (198 characters; applied 07:01 PT with "for small potentials in an open cone" at the end):
> Perturbed sphere: most individual eigenfunctions violate the random-wave count of nodal components, for generic metrics in open sets that reach the round one and for an open cone of small potentials

### N161
*Source* (arXiv:1701.09114v1, Remark at the end of Section 2, p. 4): "It remains an open question, however, if Q can have uniform density 0". Exact. The remark starts with "In the conditions of the Theorem"; the Theorem is about F ∈ L²(ℝ) supported by a set of finite measure, and adds: "In addition, F can be chosen as the indicator function of S."
*Reading used:* F ∈ L²(ℝ). Completely answered; the bound ω(R) → ∞ is best possible.
*Other reading:* F = 1_S. Open, even whether the uniform density of spec 1_S can be less than 1. All three texts say this. No change.
*Extra check.* `AUDIT.md` says that the arrangement of the proof on the sheet had not been read by a second person. I read it line by line (steps (1)–(6) and Remark (c)): correct. In step (1) the coefficient c_jl contains the factor e^{−ijl} of modulus 1; only |c_jl| is used later, so nothing changes.

### N115
*Source* (authors' preprint of the survey, Section 7, p. 22): "Problem 4. (Gardner [Ga, Problem 7.6]). Let K₁ and K₂ be two origin-symmetric convex bodies in ℝ³ whose central sections have equal perimeters. Does it follow that K₁ = K₂?" and, after Problem 5, "We do not know the answer to any of these questions even in a small neighborhood of the unit ball." Exact.
*Reading used:* the question without the last sentence. Answered completely (no). The counterexample is inside the class: origin-symmetric, convex, dimension 3, all central sections; it is smooth with positive curvature, and the bodies need not be congruent.
*The last sentence:* near the ball the answer is yes if one of the two bodies is C²-close to the ball (since the update of 07:15 PT the other one may be close to it in the Hausdorff metric only), and open if both are close only in the Hausdorff metric. The sheet and `our_status` say this. In N109 and N116, where the same sentence of the survey applies, the examples are near the ball; here they are not, so the short title should not leave this open.
*Replacement for `short_title`* (193 characters, file `N115.yaml`):
> Origin-symmetric convex bodies in ℝ³ are not determined by the perimeters of their central sections: smooth counterexamples, far from the ball (for bodies C²-close to the ball uniqueness holds)

*Literature.* Gardner's update, Version 3.0 (14 September 2026), report on Problem 7.6: "The problem as stated, in all its versions, is still open." (read by me). Web search of 06:10 PT: no later text.

### N095
*Source* (arXiv:1507.02017v1, Section 1.6.3, pp. 14–15): "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components […]. Even in the univariate case, the question about the exponential concentration in Theorem 1 remains open". Exact. Section 2 of the source ("Examples") treats exactly two ensembles: trigonometric polynomials (degree at most n in each variable) and Kostlan's ensemble.
*Reading used:* these two ensembles, their limit fields, and "suitable conditions on ρ" for stationary fields. Answered in every dimension m ≥ 2, at the speed that the sheet asks for in its restatement; m = 1 is known (Basu–Dembo–Feldheim–Zeitouni; Nguyen–Zeitouni).
*Other reading:* all stationary fields of Theorem 1 of the source, or all tame ensembles. For the fields the bound is false in general (items (18), (23) of the sheet), so a condition is needed; a necessary and sufficient condition is open, and so is the upper tail for other ensembles (sections of L^d, other manifolds, clusters). Sheet and `our_status` say this in their first sentences. `short_title` names the classes (199 characters, no room for more).
*Proposal.* The sheet says in its line on the audit records which parts have no blind reconstruction; `our_status` begins with "passed hostile audit and blind reconstruction" and does not say it. Add after "…and for small α the order n^(m+1) is right." (file `N095.yaml`):
> (Two further readers have checked the proofs, but there is no blind reconstruction, for: the joint tails, the statement on αn^m components, the upper bound for κ components of band-limited fields, and in part (a) the fields with compactly supported spectral density at levels ℓ ≠ 0 or in sets other than cubes.)

*Literature.* arXiv (newest papers on nodal components, concentration, Kostlan), web search 07:12 PT: nothing beyond the works named on the sheet.

### N186 (not yet recorded; state of 07:52 PT)
The index still says partial. Hostile audit A: all claims valid. Blind reconstruction (07:16 PT): necessity, the equivalences 2 ⟺ 3 ⟺ 4, Theorem 2 and most corollaries valid; the sufficiency half of Theorem 1 not reconstructed.
*Second reading.* I read the proof of Theorem 1 in `targets/bernoulli-factory-moments-2/constructor_A.md` (md5 9119fd8d710ef3ae6e020f95f2bda513) line by line, Sections 2–7, both directions. **VALID, no correction needed**, for (U) and (P) and every α > 0. Not read: Section 8 (Theorem 2) and Section 9 (corollaries). No own numerical test.
*Verdict if it is recorded as solved:* **B**. The source asks "which functions f can be simulated with a finite α moment" and adds "We suspect that the precise criterion should involve the Besov smoothness of f, with proper attention to boundary effects". Theorem 1 answers "which functions" by a necessary and sufficient condition on f alone. But the condition contains a free ranking of the scales for every pair (scale, point); who reads the question as asking for a norm or an explicit formula will call it partly answered, and the suspected form (a usual Besov condition) is false.
*What the texts must say then.* (1) Headline, `our_status` and `short_title`: "by local approximation numbers, with a free ranking of the scales". (2) Open: a criterion without a free choice, for example a formula for the best ranking. (3) B^{2α}_{∞,1} is sufficient and not necessary; B^{2α}_{∞,∞} is necessary and not sufficient. (4) Literature: the unrefereed preprint of C. D. Long (12 December 2026) has a dual characterization of the attainable moments and proves that the local condition fails in both directions; both complete readings of this project call its Theorem 1.1 correct but a reformulation. The literature status can then not stay "UNCLEAR"; "PARTIALLY SOLVED (preprint)" is what both readings recommend.
*Possible `short_title`* (194 characters):
> Bernoulli factories with a finite α-th moment: the functions f are characterized by errors of local polynomial approximation, with a free ranking of the scales; no usual Besov condition is exact

## Remarks on A

- **N067.** Source (arXiv:math/0510654v3, p. 52 of the PDF; ICM text, p. 14): "we expect that its average equals 8. It is also interesting to look at the decay of the tails of M." Exact. "Order of decay" is answered in the sense of the theorems of the source (different constants in the exponent of the two bounds).
- **N181.** Source, p. 18: exact. (1.1)–(1.2) is the general class; the motivating case 𝒢(x) = B(x,x) (Boltzmann equation) is positive for small solutions and open for large ones. This is named on the sheet and in `our_status`.
- **N116.** Source (preprint of the survey, p. 22): exact. The question is "do there exist …", so the answer is "yes"; "disproved" refers to the conjecture of Barker and Larman, and the sheet explains this. *Optional `short_title`* (184 characters): "Two different planar convex bodies (rotations of each other) with real-analytic boundaries, near any disc of radius r ≥ 1, can have equal chords on all tangent lines of the unit circle".
- **N099.** Source (arXiv:2104.09012, p. 6): exact. The source does not say whether the Lipschitz constant is small; both cases are covered.
- **N109.** Sources: exact (the emphasis of "every" is in the original). The version with equal central sections in addition is open for odd d and is named in all texts; the question of Bonnesen does not contain it. The first author of the 2013 paper describes Bonnesen's question in the same way on MathOverflow (question 70391, answer of 4 January 2012: "the possibility to recover a convex body from the volumes of its maximal sections and projections in odd dimensions").
- **N125.** Sources: I compared the first quotation with the scan of the Russian paper (pp. 119–120) and the second one with the author's draft of the paper of 1993: both exact. "ни при каком l ∈ ℕ" means for no l ≥ 1; this is what is proved. The stronger hypothesis (H) (no more than n−1 zeros in discs of radius εn) is not part of the question and is named as open on the sheet and in `our_status`. *Extra check:* I read the proof in `constructor_A.md` line by line at 06:20 PT, before the record (VALID, no correction; own test `code_status_audit_3/n125_check.py`), and now also the shortened proof on the sheet, Steps 1–5 and the lower bound C ≥ 1: correct. Literature: queries on arXiv, Crossref, zbMATH and a web search (06:42 PT) gave only bounds with a coefficient larger than 1 in front of n−1, as on the sheet.

## Literature (05:51–07:14 PT)

No earlier complete solution was found for any of the ten problems, nor for N161, N115, N125 and N095.

- *Queries for each problem.* arXiv (phrase queries; the newest papers since June 2025 for 14 groups of words), Crossref, zbMATH, DataCite (two queries per problem, 2025–2026), Hexagon, one web search or more (three for N181, two for N109). OpenAlex: the works since 2025 that cite the sources; for N067 the newest twelve of 75. (Several Crossref and zbMATH queries returned errors; they were not all repeated.)
- *World Research State.* The site has no search page, and its robots file excludes the index. I searched the copy of the index that the third sweep had saved (12,195 titles, 17,678 questions; the same size at 06:02 PT) with patterns for each problem. The only near ones are the known text on N065 and a text on maximal section perimeters (N109: other quantity), both already in `sweep3_G_he.md` and `sweep3_B.md`.
- *Earlier sweeps.* `sweep3_C.md` to `sweep3_F.md` (last night) searched complete lists for the same ten problems, also the 734 texts with the DOI prefix 10.83295; no hit.
- *Looked at more closely because of their titles.* arXiv:2608.01683: harmonic functions in a half-space whose boundary jet vanishes on a set of positive measure; the function does not vanish on an open part of the boundary, so it does not concern N099. arXiv:2610.10247: norms of maximal operators, not lower bounds for all functions; it does not concern N029. Z. He, DOI 10.5281/zenodo.25026503 (9 December 2026, cites the source of N067): neighbours of a basin, not basins at a maximum; it belongs to N065 and is cited there.
- *Later problems.* Web searches and arXiv queries for N161, N115, N125 (06:10–06:45 PT) and N095 (07:12 PT): no earlier solution.
- *A report that could be misread.* For N109 a workshop report and a list of solved problems (both 2026) mention Bonnesen's problem among the solved ones. The sheet discusses both: they mean the even dimensions. A new web search (06:06 PT) found no text on odd dimensions.

**Unrefereed manuscripts.** None of the main results of the fourteen recorded problems rests on one (N125: the preprint of Novak on the stronger hypothesis is not used and not counted; the sheet says so). Where the sheets and `our_status` use such texts for partial or neighbouring results, they are marked (N049, N188; N092 and N116 on the sheets). Optional, N116, `our_status`: "The counterexamples of 2026 in dimensions 3 and 4 compare a body with a ball" → "The counterexamples of 2026 in dimensions 3 and 4 (unrefereed manuscripts) compare a body with a ball".

## House style

All fifteen sheets (N186 in its present form): author line and pdfauthor right, disclosure sentence exactly once, no e-mail address, no name of a company, product, model or assistant.

## Changes made on the sheets (rebuilt: 0 overfull, 0 undefined)

- **N049.** After the quotation: the equations called (H1), (H2) on the sheet have the numbers (1.1), (1.2) in the source. In "What remains": the reading with test functions on every cube, and exactly what is not settled in it (reworded by the recorder at 06:18 PT).
- **N188.** Page numbers of the quotation: pp. 18–19 instead of p. 19 (twice).
