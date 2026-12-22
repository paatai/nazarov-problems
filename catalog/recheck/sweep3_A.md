Curated by Paata Ivanisvili

# Sweep 3, letter A: repositories that the earlier searches did not cover (22 December 2026)

Problems: N002 N004 N005 N006 N012 N018 N019 N020 N021 N022 N023 N024 N031 N036 N059 N061 N062 N063 N064 N065 N068 N070 N071 N072 N073 N077. All dates and times without "UTC" are Pacific Time. VERSION OF 01:55, not final.

**Result.**
- One earlier complete proof that our files do not count: **N063** (Section 1.1). It also covers the tail statement in N073, but not the statement on correlations.
- One independent proof of a recorded result, four days later than ours: **N065** (Section 1.2).
- One credit line for an upper bound: **N031** (Section 1.3).
- **N020, N021**: nothing beyond the two preprints that are already on the sheets.
- The other 20 problems: no earlier proof, no stronger result.

## 1. Hits that change something

### 1.1 N063 (and the tail in N073): translation-invariant matchings at the scale of holes

**Reference.** Z. He, *Signed flux and invariant matchings at the scale of holes*, version 1.0, DOI 10.5281/zenodo.25225186. Registered on 15 December 2026, 06:16 UTC (14 December, 22:16). The repository removed the record on 18 December 2026. Not refereed. 5–6 pages.

**Text.** The DOI now leads to a removal page. The text is still in the index of a web search tool; I have read that copy. It has a gap, see below.

**What is proved.** Lattice of covolume 1, processes of intensity 1, h(r) = probability that the disc of radius r about 0 contains no point.
- *Theorem 1.1.* There is a perfect matching M of ℤ² with the zeros of the Gaussian entire function, and one with the infinite Ginibre process, both invariant in law under ℤ², with e^{−Cr⁴} ≤ h(r) ≤ P(|M(0)| ≥ r) ≤ Ce^{−cr⁴} for large r.
- *Theorem 1.2.* The same with r^d log r in the exponent for lattices with i.i.d. perturbations whose tails lie between two powers, d ≥ 2, also with infinite mean.
- Not in the manuscript: a matching that is a function of the points, transportations (they follow from the matching), other processes, any statement on correlations.

**Proof.** Proposition 2.1 (additive fluxes through the sides of dyadic squares; each square sends out at most half of its sites; Hall's theorem; averaging over translations), Proposition 4.1 (such fluxes from bounds for smooth linear statistics), exponential moments for discs and mixtures of discs for Ginibre, the logarithmic potential on a mesh for the zeros.

**Completeness.** I checked Propositions 2.1 and 4.1, Lemma 3.1 and Sections 3–6 line by line and found no error. In my copy the end of the section on Ginibre and the beginning of the section on the zeros, with formula (18), are missing. The later text shows what stood there. All of it is standard; I supply it so that the check is complete:
- *Ginibre, variance.* Var Ξ[g] = ½∬|g(z)−g(w)|² e^{−π|z−w|²} ≤ (1/2π)‖∇g‖₂².
- *Ginibre, holes.* h(r) = ∏_j P(Γ(j,1) > πr²). The factors with j ≤ Cr² are at least e^{−πr²} each, and the product of the others is bounded from below; so h(r) ≥ e^{−C'r⁴}.
- *Zeros, second moments.* U(w) = log|G(w)| − (π/2)|w|² + γ/2, with Euler's constant γ, has the same law at every point, mean 0 and finite exponential moments E e^{s|U|}, s < 2. Since ΔU = 2π(Ξ−λ), we get ‖(Ξ−λ)[g]‖_{L²} ≤ C‖Δg‖₁.
- *Zeros, formula (18).* For finite subsets A of a translate of aℤ² with a = 3/2, E exp(s Σ_{w∈A}|U(w)|) ≤ C^{#A}. The covariance matrix of the variables G(w)e^{−π|w|²/2}, w ∈ A, has the diagonal 1, and the moduli of the other entries in a row have the sum at most Σ_{0≠m∈ℤ²} e^{−πa²|m|²/2} < 0.13. So its eigenvalues lie in (½, 3/2), the joint density is at most ∏(2/π)e^{−2|ζ_w|²/3}, and the expectation is at most a product of #A equal finite integrals.

So the manuscript, with these standard facts, contains a complete proof of Theorem 1.1. This is one reading by one person.

**Our dates.** N073 (field with tails e^{−cR⁴} for the zeros) and N063 for the zeros: 21 December, 17:08–17:10. N063 for Ginibre: 21 December, 18:06. So the manuscript was public six days earlier.

**What becomes wrong in our files.** They call the result a claim that does not count.
- Sheet N063: the item "A removed claim" ("It is not counted"), the credit after the theorem for the zeros, and "we know of no other available proof" in the credit for 𝒢.
- Sheet N073: the credits ("was also claimed").
- `paper/gef-zeros-weakly-correlated-lattice/main.tex`: Section 1.3 (line 136) and the bibliography entry (line 716).
- `targets/ginibre-lattice-matching/AUDIT.md` line 11, `targets/weakly-correlated-lattice/AUDIT.md` line 16, `catalog/recheck/C.md` lines 49–60 ("unverifiable").

**Recommended action.** A second independent reading. If it agrees: credit Theorem 1.1 of this manuscript as the first complete proof of the tail e^{−cR⁴} for matchings, for the zeros and for Ginibre. Proposal: "An invariant matching with the tail e^{−cR⁴}, for 𝒵 and for the Ginibre process, was first constructed in an unrefereed manuscript of 15 December 2026 [He26, Theorem 1.1]; its repository removed the record on 18 December. We have checked the proof. Our construction was found later and is different: the fluxes are integers and no form of Hall's theorem is used." What stays new: the integer flow, the quasi-local dependence on independent labels, the decay of correlations, the explicit transportation, and the criterion for general processes.

*On the word "independent".* The constructor of N073 read the text only after the first version of his proofs (`constructor_A.md`, line 466). But the registered abstract, which describes the method, was in `catalog/recheck/C.md` since 20 December. "Found later, by a different construction" is safe; "independent" needs this explanation.

### 1.2 N065: E N_z < 8/3

**Reference.** Z. He, *Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds*, DOI 10.5281/zenodo.25026503. Registered on 10 December 2026, 00:56 UTC (9 December, 16:56). Record removed on 18 December 2026. Not refereed.

**What is claimed.** E N_z < 8/3 for every z, by one chosen saddle for each pair of neighbours, mass transport, and double edges of positive probability near f_A(w) = (w²−A)e^{w⁴/4}, A > 2 close to 2. Only the abstract is accessible (about 2,500 characters); I found no copy of the text. The outline is sound and close to our proof.

**Our dates.** Recorded on 5 December, 23:31; so ours is earlier by four days.

**Recommended action.** One sentence on sheet N065: the same answer was given later and independently in this manuscript (abstract only seen). No other change.

### 1.3 N031: an upper bound with constants independent of the dimension

**Reference.** A. Limani and S. Pott, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981 (version 1 of 15 December, version 2 of 21 December 2026), Theorem 1.2; for p = 2 already arXiv:2103.17005 (version 4, 2022), Theorem 2.1. Not refereed. Complete proofs.

**What is proved.** Operators Σ ψ_Q⟨φ_Q f⟩_Q with |ψ_Q|, |φ_Q| ≤ 1 over a sparse family have norm at most C[W]^{κ_p} on L^p(W), κ_p = 1 + 1/(p−1) − 1/p, for operator weights, with a constant that does not depend on the dimension. For p = 2 the exponent is 3/2. The authors note that κ_p is best possible for this larger class; the lower bound comes from the Hilbert transform (Jiao, Quan, Wu, Xie, arXiv:2609.14584). They say nothing about lower bounds for the positive operators L_𝒮⊗I_d.

**Consequence.** Our result (3/2 is sharp for L_𝒮⊗I_d, d ≥ 3) stands. The item "Upper bound 3/2" on sheet N031 cites only bounds with constants that depend on d.

**Recommended action.** One credit line in this item.

### 1.4 N020, N021: the one-sided bump conjecture

Only the two known preprints: M. Pavlov, DOI 10.5281/zenodo.25449018 (20 December 2026) and Y. Zhou, arXiv:2610.35949 (version 2 of 8 November 2026). No third proof, no retraction, no public criticism found. Nothing to do beyond the current readings.

## 2. Near misses

| Problem | Paper | Why nothing changes |
|---|---|---|
| N002 | C. Xu, J. Dong, arXiv:2609.28521; N. Chalmoukis, G. Tsikalas, D. Yakubovich, arXiv:2512.10025 | Operator weights in Bergman spaces; Carleson embeddings. No statement on the strong (A_{p,0}) condition. Known to our audit of N002 |
| N004, N005 | D. Chung, W. Huang, J. C. Moraes, M. C. Pereyra, B. Wick, weighted inequalities for t-Haar multipliers, J. Geom. Anal. (2025), DOI 10.1007/s12220-025-02011-6 | One weight; there some of the conditions are redundant. Not on our sheets; a citation is optional |
| N004, N005 | M. Alexis, J. L. Luna-Garcia, E. Sawyer, DOI 10.1112/jlms.70385 | Failure of a T1 theorem for Riesz transforms and doubling measures, p ≠ 2 |
| N006 | Z. He, DOI 10.5281/zenodo.24801815 (3 December 2026) | Sharp constants in the Green potential embedding of H²; no weights, no Hilbert transform |
| N012 | E. Dobronravov, arXiv:2608.08783; A. Aggarwal, I. Hernandez, I. Holmes Fay, arXiv:2510.00247 | Structure of minimal locally concave functions; one Bellman function as the least supersolution. No necessity or sufficiency in general |
| N018–N022 | Y. Wu, arXiv:2612.24322; Z. He, DOI 10.5281/zenodo.24804336, .24804996, .24804329 (4 December 2026) | Fractional integrals and their commutators, not Calderón–Zygmund operators |
| N019 | S. Treil, A. Volberg, arXiv:1408.0385 | Entropy bumps. The underlying measure may be general, but the weights have densities. The sheet says this already |
| N023, N024 | A. K. Lerner, arXiv:2601.19272; J. Madrid, arXiv:2609.12440; O. Ciccone, M. Hormozi, J. Madrid, A. Niksiński, arXiv:2610.10247; V. Ciccone, B. Wróbel, arXiv:2607.06041; J. Wu, arXiv:2612.32660; X. Huang, DOI 10.5281/zenodo.25483139; Z. He, DOI 10.5281/zenodo.24766717 | Upper bounds, extremizers, high dimensions, other operators. No lower bound of the form ‖Mf‖_p ≥ (1+ε)‖f‖_p for the centred operator, no sharp lower constant for the uncentred one |
| N036 | K. Li, arXiv:2611.30870 | T1 theorem under a Dini condition; the four weak boundedness properties are not compared |
| N059 | B. Jaye, M. Wang, arXiv:2606.24461; T. Le, arXiv:2608.30166 | Square functions and rectifiability; no structure theorem for φ-symmetric measures |
| N063, N073 | Y. Spinka, O. Yakir, arXiv:2601.08983; Z. He, DOI 10.5281/zenodo.25031982 (10 December 2026) | Matchings on non-amenable graphs; quadratic transport cost of the finite Ginibre spectrum |
| N068 | R. Bañuelos, arXiv:2610.32920, 2611.41035, 2611.41068; Y. Li, arXiv:2611.29324 | Hot spots for simply connected planar domains. None of these texts treats the Neumann problem with a sink on the boundary. The wording on the sheet is right |
| N070–N072 | J. Antezana, D. Levi, J. Marzo, J. Ortega-Cerdà, arXiv:2606.08304; Zhu, Guo, arXiv:2610.23697; Ai, Guo, Zhou, arXiv:2609.06583 | Variances for functions of bounded variation; sum rules; another process. No theorem on asymptotic normality |

## 3. Table

Numbers of queries: Z = deposits on Zenodo through the DOI registry, H = HAL, A = arXiv, C = Crossref postings since March 2026 (SSRN, Preprints, Research Square, Authorea and others), O = OSF, F = figshare, G = GitHub (repositories and code). Queries for groups of problems are counted for each problem of the group. To each line belong 24 further queries with the names of the authors of the questions. The last but one column: works that cite the source of the problem, total / since June 2025; all of the latter were read by title.

| Problem | Key words | Z | H | A | C | O | F | G | Citing works | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| N002 | operator weights, Carleson embedding, unconditional bases, basis constant | 7 | 6 | 10 | 5 | 3 | 11 | 2 | source not found in the index | no hit |
| N004 | two-weight, Haar multipliers, martingale transforms, testing, p ≠ 2 | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 319 / 9 | no hit |
| N005 | the same, independence of conditions | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 319 / 9 | no hit |
| N006 | two-weight Hilbert transform, Green potential, Sarason | 10 | 7 | 12 | 9 | 5 | 9 | 2 | 319 / 9 | no hit |
| N012 | Bellman function, viscosity, supersolution, locally concave, Burkholder | 4 | 2 | 6 | 3 | 2 | 2 | 1 | 91 / 3 | no hit |
| N018 | bump conditions, Orlicz bumps, one weight | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 34 / 1 | no hit |
| N019 | bumps for general measures, singular measures, entropy bumps | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 34 / 1 | no hit |
| N020 | separated and one-sided bump conjecture | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 9 / 1 | only the two known preprints (1.4) |
| N021 | the same, integrability restriction | 7 | 5 | 9 | 6 | 5 | 9 | 3 | 9 / 1 | only the two known preprints (1.4) |
| N022 | Bellman function for one-sided bumps | 4 | 2 | 6 | 3 | 2 | 2 | 1 | 9 / 1 | no hit |
| N023 | centred maximal function, lower bounds, fixed points, iterates | 4 | 3 | 8 | 4 | 2 | 3 | 3 | 8 / 1 | no hit |
| N024 | uncentred maximal function, sharp lower bound | 4 | 3 | 8 | 4 | 2 | 3 | 3 | 8 / 1 | no hit |
| N031 | matrix weights, sparse operators, convex body domination | 7 | 6 | 8 | 5 | 3 | 9 | 2 | 92 / 29 | credit line (1.3) |
| N036 | weak boundedness, T1, Tb, non-doubling measures | 3 | 2 | 6 | 2 | 2 | 4 | 1 | 364 / 17 | no hit |
| N059 | symmetric measures, uniform measures, square function, rectifiability | 5 | 4 | 8 | 3 | 2 | 4 | 2 | 8 / 3 | no hit |
| N061 | entire functions, argument, sectors, small order, value distribution | 4 | 3 | 7 | 2 | 2 | 5 | 2 | 1 / 0 | no hit |
| N062 | Bergman, sector, univalence, extremal dilatation, Hamilton sequence | 5 | 3 | 10 | 4 | 2 | 5 | 3 | 1 / 0; 13 / 0; 6 / 0 | no hit |
| N063 | matching, transport, zeros, Ginibre, perturbed lattice | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 62 / 8; 9 / 7 | **earlier proof (1.1)** |
| N064 | gradient flow, basins, length of curves, allocation | 11 | 9 | 24 | 8 | 5 | 8 | 7 | 62 / 8 | no hit |
| N065 | neighbouring basins, saddles, 8/3 | 11 | 9 | 24 | 8 | 5 | 8 | 7 | 62 / 8; 11 / 3 | **later proof (1.2)** |
| N068 | skeleton, topology, Neumann problem, critical points, hot spots | 13 | 10 | 27 | 10 | 7 | 8 | 8 | 62 / 8 | no hit |
| N070 | linear statistics of zeros, asymptotic normality | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N071 | the same, variance condition | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N072 | the same, unbounded test functions | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 70 / 7 | no hit |
| N073 | perturbed lattice, correlations, factor matchings, hyperuniform | 11 | 9 | 19 | 8 | 5 | 8 | 7 | 48 / 4 | tail: see 1.1; correlations: no hit |
| N077 | moderate deviations, cumulants, linear statistics | 11 | 9 | 22 | 8 | 5 | 8 | 7 | 48 / 4 | no hit |

## 4. How the search was made, and its limits

- **Zenodo.** Its own search refused our network from 01:11 on ("unusual traffic"); I did not try to get around this. The replacement is the DOI registry, which has the titles and abstracts of all deposits, also of removed ones. The full texts were not searched.
REGISTRY_REMAINDER
- **arXiv.** Besides the queries: all titles in math.CA (60), math.CV (40), math.PR (119) and math.FA (95) submitted from 18 to 21 December 2026.
- **OpenAlex** was not available (daily limit of the shared network). The citing works come from Semantic Scholar.
- **OSF** can be searched by single title words only; **figshare** finds an entry only if every word matches, so short terms were used. For SSRN there were 11 more queries on its own DOI prefix.
- **GitHub.** 19 repository searches, 11 code searches. The files found are copies of known papers, bibliographies, or unrelated.
- **Other collections.** A public collection of 756 manuscripts of 6 October 2026, a public list of 706 problems with machine solutions, two preprint servers for automated manuscripts (17,819 and 7,795 entries), and a public registry of open physics problems with submitted solutions: none of the 26 problems, except as said above.
- **MathOverflow** (15 queries) and about 17 web searches: nothing new.
- Titles and abstracts were read, and the text where they touched a question. A result that is hidden in a long paper under other words would be missed.

## 5. For the other letters

- N015, N016: K. Domelevo, S. Petermichl, *The Bellman function of the Beurling–Ahlfors transform*, arXiv:2612.35448 (21 December 2026), and *On the norm of the vector Riesz transform*, arXiv:2612.35445 (the same day). Not in our files.
- N226, perhaps: *The Gaussian boundary area of a convex body can exceed two: an explicit cube in dimension nine*, DOI 10.5281/zenodo.24464910.
- N092–N094, perhaps: a proof, submitted on 14 December 2026 to the public registry of physics problems (submission 947), that the rescaled number of nodal domains converges to the Nazarov–Sodin density in dimensions d ≥ 3 if the eigenfunctions converge locally to the random wave; and a lower bound 0.011 for the normalized nodal count of the random plane wave (submission 4450 of 21 December 2026, not yet reviewed there). I have not read the proofs.
