Curated by Paata Ivanisvili

# Sweep 3, letter A: repositories that the earlier searches did not cover (22 December 2026)

Problems: N002 N004 N005 N006 N012 N018 N019 N020 N021 N022 N023 N024 N031 N036 N059 N061 N062 N063 N064 N065 N068 N070 N071 N072 N073 N077. Dates and times without "UTC" are Pacific Time. **FINAL**, 02:06.

**Result.**
- **N063: an earlier complete proof, which our files treat as a claim that does not count** (Section 1.1). Together with the known theorem for 𝒮 it answers all three parts of the question. For N073 it covers the size of the displacements, but nothing about correlations.
- N065: a manuscript with the same answer, four days later than ours; only its abstract is accessible (Section 1.2).
- N031: one credit line for an upper bound (Section 1.3).
- N020, N021: nothing beyond the two preprints that are already on the sheets (Section 1.4).
- The other 21 problems: no earlier proof and no stronger result found.

## 1. Hits that change something

### 1.1 N063 (and the tail in N073): invariant matchings at the scale of holes

**Reference.** Z. He, *Signed flux and invariant matchings at the scale of holes*, version 1.0, DOI 10.5281/zenodo.25225186. Registered on 15 December 2026, 06:16 UTC (14 December, 22:16). The repository removed the record on 18 December 2026. Not refereed. 5–6 pages.

**Text.** The DOI now leads to a removal page, so there is no stable public copy. The text is still in the index of a web search tool; I read that copy. It has one gap, see "Completeness".

**What is proved.** Lattice ℤ^d, processes of intensity 1, h(r) = probability that the ball of radius r about 0 contains no point.
- *Theorem 1.1.* There is a perfect matching M of ℤ² with the zeros of the Gaussian entire function, and one with the infinite Ginibre process, both invariant in law under ℤ², with e^{−Cr⁴} ≤ h(r) ≤ P(|M(0)| ≥ r) ≤ Ce^{−cr⁴} for large r.
- *Theorem 1.2.* The same with r^d log r in the exponents for lattices with i.i.d. perturbations whose tails lie between two powers, d ≥ 2, also with infinite mean.
- Not in the manuscript: a matching that is a function of the points; other processes; any statement on correlations.

So all parts of the restatement on sheet N063 are answered: (ii) and the part of (iii) on 𝒢 are Theorem 1.1; (i) follows, if each z is sent to the partner of the lattice point in its cell; the part of (iii) on 𝒮 is due to Elboim, Spinka and Yakir.

**Proof.** Proposition 2.1 (additive fluxes through the sides of dyadic squares; each square sends out at most half of its sites; Hall's theorem; averaging over translations), Proposition 4.1 (such fluxes from bounds for smooth linear statistics), exponential moments for discs and mixtures of discs for Ginibre, the logarithmic potential on a mesh for the zeros.

**Completeness.** I read the text twice and checked Propositions 2.1 and 4.1, Lemma 3.1 and Sections 3–6 line by line; I found no error. In my copy the end of the section on Ginibre and the beginning of the section on the zeros, with formula (18), are missing. The text after the gap shows what stood there, and all of it is standard. I supply it, so that the check is complete:
- *Ginibre, variance.* Var Ξ[g] = ½∬|g(z)−g(w)|² e^{−π|z−w|²} dz dw ≤ (1/2π)‖∇g‖₂².
- *Ginibre, holes.* h(r) = ∏_j P(Γ(j,1) > πr²). The factors with j ≤ Cr² are at least e^{−πr²} each, and the product of the others is bounded from below. So h(r) ≥ e^{−C'r⁴}.
- *Zeros, second moments.* U(w) = log|G(w)| − (π/2)|w|² + γ/2, with Euler's constant γ, has the same law at every point, mean 0, and E e^{s|U|} < ∞ for s < 2. Since ΔU = 2π(Ξ−λ), we get ‖(Ξ−λ)[g]‖_{L²} ≤ C‖Δg‖₁.
- *Zeros, formula (18).* E exp(s Σ_{w∈A}|U(w)|) ≤ C^{#A} for finite subsets A of a translate of aℤ², a = 3/2, and fixed s < 2. The covariance matrix of the variables G(w)e^{−π|w|²/2}, w ∈ A, has the diagonal 1; the moduli of the other entries of a row have a sum of at most Σ_{0≠m∈ℤ²} e^{−πa²|m|²/2} < 0.13. So its eigenvalues lie in (½, 3/2), the joint density is at most ∏(2/π)e^{−2|ζ_w|²/3}, and the expectation is at most a product of #A equal finite integrals.

With these facts the manuscript contains a complete proof of Theorem 1.1. This is a single reading.

**Our dates.** Matching with the zeros (N073; N063 (i), (ii)): 21 December, 17:08–17:10. Matching with 𝒢: 21 December, 18:06. The manuscript was public six days earlier.

**Recommended action.**
1. A second, independent reading (the path of the copy is in my message to the coordinator).
2. If it agrees, treat N063 as N020 and N021 were treated: "found already solved in the literature (preprint, proof checked)", with Theorem 1.1 as the first complete proof. N073 stays ours: its question is about weak correlations.
3. Correct the places that call the result only "claimed": sheet N063 (the item "A removed claim. … It is not counted"; the credit after the theorem for the zeros; the credit for 𝒢, "we know of no other available proof"); `our_status` and `literature_status` of N063 in `problems.yaml`; sheet N073 (credits); `paper/gef-zeros-weakly-correlated-lattice/main.tex` (line 136, item (6) in line 152, bibliography entry in line 716); `targets/ginibre-lattice-matching/AUDIT.md` line 11; `targets/weakly-correlated-lattice/AUDIT.md` line 16; `catalog/recheck/C.md` lines 46–60 ("cannot be verified").

Proposal for the credit: "Invariant matchings of the lattice with 𝒵 and with 𝒢 with the tail e^{−cR⁴} were first constructed in an unrefereed manuscript of 15 December 2026 [He26, Theorem 1.1]. Its repository removed the record on 18 December; we have read a copy and checked the proof. Our construction was found later and is different: the fluxes are integers, the matching is explicit, and Hall's theorem is not used."

What stays new: the integer flow, the quasi-local dependence on independent labels, the decay of correlations, and the criterion for general processes.

*On the word "independent".* According to `targets/weakly-correlated-lattice/constructor_A.md` (line 466) the text was read only after the first version of the proofs had been written. But the registered abstract, which describes the method, has been known to the project since 20 December (`C.md`). "Found later, by a different construction" is safe; "independent" needs this explanation.

### 1.2 N065: E N_z < 8/3

**Reference.** Z. He, *Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds*, DOI 10.5281/zenodo.25026503. Registered on 10 December 2026, 00:56 UTC (9 December, 16:56). Record removed on 18 December 2026. Not refereed.

**What is stated.** E N_z < 8/3 for every z: one chosen saddle for each pair of neighbours, mass transport, and double edges of positive probability near f_A(w) = (w²−A)e^{w⁴/4}, A > 2 close to 2. I found only the abstract (about 2,500 characters), no copy of the text. The outline is sound and close to our proof.

**Our dates.** Recorded on 5 December, 23:31. So ours is earlier by four days.

**Recommended action.** One sentence on sheet N065: the same answer was given later in this manuscript (only the abstract was seen). Nothing else changes.

### 1.3 N031: an upper bound with constants independent of the dimension

**Reference.** A. Limani, S. Pott, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981 (version 1 of 15 December, version 2 of 21 December 2026), Theorem 1.2. For p = 2 already A. Limani, S. Pott, *Sparse Lerner operators in infinite dimensions*, arXiv:2103.17005 (version 4 of 4 May 2022), Theorem 2.1. Preprints with complete proofs.

**What is proved.** The operators Σ ψ_Q⟨φ_Q f⟩_Q over a sparse family, |ψ_Q|, |φ_Q| ≤ 1, have norm at most C[W]^{κ_p} on L^p(W) for operator weights W, κ_p = 1 + 1/(p−1) − 1/p, with a constant that does not depend on the dimension. For p = 2 the exponent is 3/2. The authors note that κ_p is best possible for this larger class, by the lower bound for the Hilbert transform of Y. Jiao, X. Quan, L. Wu and G. Xie, *On the matrix A_p conjecture*, arXiv:2609.14584. They do not discuss lower bounds for the positive operators L_𝒮⊗I_d.

**Consequence.** Our result (3/2 is sharp for L_𝒮⊗I_d, d ≥ 3) stands. The item "Upper bound 3/2" on sheet N031 has only bounds with constants that depend on d.

**Recommended action.** One credit line in this item.

### 1.4 N020, N021: the one-sided bump conjecture

Only the two known preprints: M. Pavlov, DOI 10.5281/zenodo.25449018 (20 December 2026), and Y. Zhou, arXiv:2610.35949 (version 2 of 8 November 2026). I found no third proof, no withdrawal and no public criticism. Nothing to do.

## 2. Near misses

| Problem | Paper | Why nothing changes |
|---|---|---|
| N002 | C. Xu, J. Dong, arXiv:2609.28521; N. Chalmoukis, G. Tsikalas, D. Yakubovich, *Operators with small Kreiss constants*, arXiv:2512.10025 | Bergman projection with operator weights; the exponent in Nikolski's bound as a function of the basis constant is still called unclear. Both known to our audit of N002 |
| N004, N005 | D. Chung, W. Huang, J. C. Moraes, M. C. Pereyra, B. D. Wick, *Weighted inequalities for t-Haar multipliers*, J. Geom. Anal. 35 (2025), DOI 10.1007/s12220-025-02011-6 | Redundancy of some conditions, but for one weight. Not on our sheets; a citation is optional |
| N004, N005 | M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, I. Uriarte-Tuero, J. London Math. Soc. 113 (2026), DOI 10.1112/jlms.70385 | The scalar T1 theorem fails for Riesz transforms and pairs of doubling measures, p ≠ 2; no Haar multipliers |
| N006 | Z. He, DOI 10.5281/zenodo.24801815 (3 December 2026) | Sharp constants in the Green potential embedding on the disc; no weights, no Hilbert transform |
| N012 | E. Dobronravov, arXiv:2608.08783; S. Aggarwal, S. Hernandez, I. Holmes Fay, J. Mackenzie, arXiv:2510.00247 | Structure of minimal locally concave functions; one Bellman function as the least supersolution. No general statement on necessity or sufficiency |
| N018–N022 | Y. Wu, arXiv:2612.24322; Z. He, DOI 10.5281/zenodo.24804336, 24804996, 24804329 (4 December 2026) | Quotient estimates; fractional integrals and their commutators. No Calderón–Zygmund operators with separated bumps |
| N019 | S. Treil, A. Volberg, arXiv:1408.0385 | Entropy bumps: the underlying measure may be general, but the weights have densities. The sheet says so |
| N023, N024 | A. K. Lerner, arXiv:2601.19272; J. Madrid, arXiv:2609.12440; V. Ciccone, M. Hormozi, J. Madrid, J. Niksiński, arXiv:2610.10247; V. Ciccone, B. Wróbel, arXiv:2607.06041; J. Wu, arXiv:2612.32660; X. Huang, DOI 10.5281/zenodo.25483139; Z. He, DOI 10.5281/zenodo.24766717 | Upper bounds, extremizers, high dimensions, variation. No bound ‖Mf‖_p ≥ (1+ε)‖f‖_p for the centred operator in a fixed dimension, no sharp lower constant for the uncentred one |
| N036 | K. Li, arXiv:2611.30870 | T1 theorem under Dini regularity; the four weak boundedness conditions are not compared |
| N059 | B. Jaye, T. Wang, arXiv:2606.24461; T. M. Le, arXiv:2608.30166 | Square functions and rectifiability; no structure theorem for φ-symmetric measures |
| N063, N073 | Y. Spinka, O. Yakir, arXiv:2601.08983; Z. He, DOI 10.5281/zenodo.25031982 (10 December 2026) | Factor matchings on non-amenable graphs; quadratic transport cost of the finite Ginibre spectrum |
| N068 | R. Bañuelos, arXiv:2610.32920, 2611.41035, 2611.41068; Y. Li, arXiv:2611.29324 | Hot spots on simply connected planar domains. None of these texts treats the Neumann problem with a sink on the boundary. The wording on the sheet is right |
| N070–N072 | J. Antezana, M. Levi, J. Marzo, J. Ortega-Cerdà, arXiv:2606.08304; X. Zhu, F. Guo, arXiv:2610.23697; Q. Ai, F. Guo, Q. Zhou, arXiv:2609.06583 | Variances for functions of bounded variation; sum rules; another process. No theorem on asymptotic normality for these test functions |

## 3. Table

Numbers of queries: Z = deposits on Zenodo (through the DOI registry), H = HAL, A = arXiv, C = postings in Crossref since March 2026 (SSRN, Preprints, Research Square, Authorea and others), O = OSF, F = figshare, G = GitHub (repositories, files, one registry). A query for a group of problems is counted for each problem of the group. In addition, for all problems together: 24 queries with the names of the authors of the questions. "Citing works": works that cite the source, total / since June 2025; the titles of all of the latter were read.

| Problem | Key words | Z | H | A | C | O | F | G | Citing works | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| N002 | operator weights, Carleson embedding, unconditional bases, basis constant | 7 | 6 | 10 | 5 | 3 | 11 | 2 | source not in the index | no hit |
| N004 | two-weight, Haar multipliers, martingale transforms, testing, p ≠ 2 | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 319 / 9 | no hit |
| N005 | the same, independence of the conditions | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 319 / 9 | no hit |
| N006 | two-weight Hilbert transform, Green potential, Sarason | 10 | 7 | 12 | 9 | 5 | 9 | 2 | 319 / 9 | no hit |
| N012 | Bellman function, viscosity, supersolution, locally concave, Burkholder | 4 | 2 | 6 | 3 | 2 | 2 | 1 | 91 / 3 | no hit |
| N018 | bump conditions, Orlicz bumps, one weight | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 34 / 1 | no hit |
| N019 | bumps for general measures, singular measures, entropy bumps | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 34 / 1 | no hit |
| N020 | separated and one-sided bump conjecture | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 9 / 1 | only the known preprints (1.4) |
| N021 | the same, integrability restriction | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 9 / 1 | only the known preprints (1.4) |
| N022 | Bellman function for one-sided bumps | 4 | 2 | 6 | 3 | 2 | 2 | 1 | 9 / 1 | no hit |
| N023 | centred maximal function, lower bounds, fixed points, iterates | 4 | 3 | 8 | 4 | 2 | 3 | 3 | 8 / 1 | no hit |
| N024 | uncentred maximal function, sharp lower bound | 4 | 3 | 8 | 4 | 2 | 3 | 3 | 8 / 1 | no hit |
| N031 | matrix weights, sparse operators, convex body domination | 7 | 6 | 8 | 5 | 3 | 9 | 2 | 92 / 29 | credit line (1.3) |
| N036 | weak boundedness, T1, Tb, non-doubling measures | 3 | 2 | 6 | 2 | 2 | 4 | 1 | 364 / 17 | no hit |
| N059 | symmetric measures, uniform measures, square function, rectifiability | 5 | 4 | 8 | 3 | 2 | 4 | 2 | 8 / 3 | no hit |
| N061 | entire functions, argument, sectors, small order, value distribution | 4 | 3 | 7 | 2 | 2 | 5 | 2 | 1 / 0 | no hit |
| N062 | Bergman, sector, univalence, extremal dilatation, Hamilton sequence | 5 | 3 | 10 | 4 | 2 | 5 | 3 | 1 / 0, 13 / 0, 6 / 0 | no hit |
| N063 | matching, transport, zeros, Ginibre, perturbed lattice | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 62 / 8, 9 / 7 | **earlier proof (1.1)** |
| N064 | gradient flow, basins, length of curves, allocation | 11 | 9 | 24 | 8 | 5 | 8 | 7 | 62 / 8 | no hit |
| N065 | neighbouring basins, saddles, 8/3 | 11 | 9 | 24 | 8 | 5 | 8 | 7 | 62 / 8, 11 / 3 | later manuscript (1.2) |
| N068 | skeleton, topology, Neumann problem, critical points, hot spots | 13 | 10 | 27 | 10 | 7 | 8 | 8 | 62 / 8 | no hit |
| N070 | linear statistics of zeros, asymptotic normality | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N071 | the same, condition on the variance | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N072 | the same, unbounded test functions | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N073 | perturbed lattice, correlations, factor matchings, hyperuniform | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 48 / 4 | tail: see 1.1; correlations: no hit |
| N077 | moderate deviations, cumulants, linear statistics | 11 | 9 | 22 | 8 | 5 | 8 | 7 | 48 / 4 | no hit |

## 4. How the search was made, and its limits

- **Zenodo.** Its own search has refused our network since 01:11 ("unusual traffic"); I did not try to get around this. I used the DOI registry instead, which has titles and abstracts of the deposits, also of removed ones: 78 queries, about 2,900 different titles. The full texts were not searched.
- **arXiv.** Besides the queries in the table (about 2,100 papers): all titles submitted from 18 to 21 December 2026 in math.CA (60), math.CV (40), math.PR (119) and math.FA (95).
- **OpenAlex** was not available (daily limit of the shared network). The citing works come from Semantic Scholar.
- **OSF** can be searched only by single words of the title. **figshare** finds an entry only if every word matches; so short terms were used. For SSRN there were 11 more queries on its own DOI prefix.
- **GitHub.** 19 searches for repositories, 11 for files. The files found are copies of known papers, bibliographies, or on other subjects.
- **Other collections**, searched for these problems without result: a public collection of 756 manuscripts of 6 October 2026, a public list of 706 problems with machine solutions, two servers for automated manuscripts (17,819 and 7,795 entries), and a public registry of open physics problems with submitted solutions.
- **MathOverflow** (15 queries) and about 17 web searches: nothing new.
- Titles and abstracts were read, and the text where they touched a question. A result that is hidden in a long paper under other words would be missed.

## 5. For the other letters

- N015, N016: K. Domelevo, S. Petermichl, *The Bellman function of the Beurling–Ahlfors transform*, arXiv:2612.35448, and *On the norm of the vector Riesz transform*, arXiv:2612.35445 (both 21 December 2026). Not in our files.
- N226, perhaps: A. Khaitan, L. Fowl, T. Ortega, A. Kontorovich, *The Gaussian boundary area of a convex body can exceed two: an explicit cube in dimension nine*, DOI 10.5281/zenodo.24464910 (23 November 2026).
- N092–N094, perhaps: two submissions to the public registry of physics problems. No. 947 (14 December 2026): the rescaled number of nodal domains converges to the Nazarov–Sodin density, also in dimensions d ≥ 3, if the eigenfunctions converge locally to the random wave. No. 4450 (21 December 2026): a lower bound 0.011 for the normalized nodal count of the random plane wave. I have not read the proofs.
