Curated by Paata Ivanisvili

# Sweep 3, letter C: repositories that the earlier searches did not cover (22 December 2026)

FINAL VERSION, 02:31 PT.

Problems: N170 N171 N174 N178 N179 N180 N181 N182 N185 N187 N188 N194 N196 N204 N205 N209 N211 N216 N217 N218 N227 N228 N229 N231 N237. All of them are counted as solved by this project. The question of this sweep: was somebody earlier, or is there a stronger result?

## Result

- **No earlier proof and no stronger theorem was found for any of the 25 problems**, beyond the works that are already on the sheets.
- **N185**: somebody else claimed the same theorem three days after this project. The text was removed from its repository. One sentence on the sheet (Section 1.1).
- **N196**: the theorem is not touched. A related question of Kun, which the sheet lists as open, has a negative answer for free groups (complete proof, December 2026). Two sentences of the sheet are out of date (Section 1.2).

All times are UTC unless marked PT (Pacific time).

## 1. Hits that change something

### 1.1. N185 (rate of Bernoulli factories for integer smoothness, Conjecture 34 of Holtz, Nazarov and Peres)

- **Reference.** Z. He, *Integer-Zygmund Bernoulli factories with the full endpoint rate*, version 1.0, Zenodo, DOI 10.5281/zenodo.25034628 (DOI of the version: 10.5281/zenodo.25034629).
- **Dates.** Registered on 10 December 2026, 05:47. Removed by the repository on 18 December 2026, 09:24; the reason given is "spam", with the note "User was blocked". Under this author name about 10,300 texts were registered, almost all of them between 30 November and 18 December.
- **What is claimed** (abstract, which survives in the DOI registry). For every integer a ≥ 1 and every f with values in (0,1) in the Zygmund class of order a on [0,1] there is a factory with P_x(N > n) ≤ C_f · max{√(x(1−x)/n), 1/n}^a for all x in [0,1] and all n ≥ 1, in the model with fair coins. "This proves the integer-order sufficiency in Holtz–Nazarov–Peres Conjecture 34." This is the theorem of the sheet. The method named in the abstract: signed pointwise approximation, a weighted inverse estimate for the Bernstein operator, buffers.
- **Completeness.** Cannot be judged. The files are gone and I found no copy (web archive, DOI registry, arXiv, web search); only the abstract is left. Not refereed. By the rules it does not count.
- **Priority.** This project was earlier. The result was recorded on 6 December 2026, 16:49 PT; the claim was pushed to the repository on 7 December, 00:17, and the paper (14 pages) on 7 December, 01:47. That is three days before the deposit. (I did not check on which day the repository became public. A web page of P. Occil, version of 16 December, already links to another manuscript in it.)
- **Recommended action.** One sentence on the sheet, for example: "A manuscript of 10 December 2026, which its repository removed on 18 December, claimed the same theorem; only its abstract is available." Nothing else changes. So far the deposit is mentioned only in `H1.md`, under N186.

### 1.2. N196 (FIID perfect matchings of Cayley graphs): the open question at the end of the sheet

- **Reference.** Z. Nie, *Measurable perfect matchings in Schreier graphs of free groups*, version 2.0, 27 pages, dated 13 December 2026. Self-archived on GitHub, repository GhoulRabbit/matchings-rotation-factors, file `paper.pdf`.
- **Dates.** Version 2.0 was committed on 14 December 2026, 08:45. The "version 1" of 5–6 December in the same repository is a different paper (matchings on paths, rotation factors) and does not contain the theorem. No arXiv version and no DOI were found.
- **What is proved** (Corollary 2.2). For every 1 ≤ d ≤ ∞ the free group F_d has an essentially free p.m.p. action in which every standard generator is ergodic and every measurable spanning subgraph of constant finite degree is, up to a null set, a union of generator classes. In particular the Schreier graph has no measurable perfect matching.
- **Why it matters here.** Kun (arXiv:2106.02013, Question 5.1) asks which finitely generated groups have a measurable perfect matching in the Schreier graph of every free ergodic p.m.p. action, for every finite symmetric generating set. He adds: "We do not know any non-amenable group without this property", and names the free group as a candidate. For 2 ≤ d < ∞ the corollary shows that F_d does not have the property. It also answers Question 5.1 of Kun and Tóth (arXiv:2512.17071), due to Thornton.
- **Completeness.** Yes: a complete proof that a reader can follow, about four pages (Section 2, pp. 3–7). Not refereed; automated assistance is disclosed, and the author also reports a formal verification of this corollary, which I did not check. I read Section 2 line by line and found no gap:
  1. The action lives on ∏ J_n with |J_1| = 4 and |J_{n+1}| = |J_n|³. At level n one generator F_i is changed so that the centred n-th digit h_n satisfies h_n∘F_i + εh_n = β except on a set of measure at most 1/|J_n|. Here ε = ±1 and β = 1_A − 1_B for two cylinder cells A, B of the earlier digits. For the other generators the sum is 0. The map is a bijection because the columns over A and B form one cycle.
  2. The changes are summable, so the maps converge. The errors, summed over all generators, tend to 0 in L².
  3. If p_i is the indicator of the edges of type i that are used, the matching equation is Σ(p_i∘F_i^{−1} + p_i) = 1. Integration against h_n (mean zero) gives ∫p_i β = 0 for all tests β. So every p_i is constant, hence 0 or 1, and the degree of every vertex is even. This excludes a perfect matching.
  4. The case ε = −1 gives the ergodicity of every generator and shows that no reduced word has fixed points.
- **What does not change.** The theorem of the sheet concerns factors of i.i.d. labels. The Bernoulli shift of F_d does have a measurable perfect matching (Lyons–Nazarov; Csóka–Lippner).
- **Recommended action.** A second reading of these four pages, then a credit line. (a) In "Most recent confirmation of openness" the sheet says that searches up to 21 December found no answer to these questions; for Kun's question this is no longer correct. (b) In "What remains open" replace "the non-amenable case of [Kun, Question 5.1]" by, for example: "for which non-amenable groups Kun's Question 5.1 has a positive answer. For free groups of finite rank d ≥ 2 with the standard generators the answer is negative (Z. Nie, December 2026, unrefereed)." (c) The manuscript `paper/fiid-perfect-matchings/main.tex` has the same sentence in its remarks on open questions ("As far as we know, the question of Kun … is open for non-amenable groups in general"). It is still correct as a statement about all non-amenable groups, but it should mention the free groups.

## 2. Near misses

"On file" means that the project already cites or mentions the work.

- **N170, N171.** T. Phan, A. Stefanov, arXiv:2610.42125 (30 October 2026): decay to rarefaction waves for fractional Burgers equations of order between 1 and 2. No text on uniqueness of distributional solutions or on continuity at time 0 for the critical equation. On file.
- **N174.** The two newest works that cite the source, arXiv:2610.32821 and arXiv:2611.22870, only apply the theorem. On file.
- **N178, N179.** J. An, A. Kiselev, Y. Yao, arXiv:2508.13704, and C. Andrade, A. Kiselev, arXiv:2412.19940: other chemotaxis models. On file.
- **N180–N182.** Two papers of 1 December 2026 (arXiv:2612.01386 and arXiv:2612.01420, not on file) answer Problems 26 and 12 of the problem list arXiv:2410.00416, but not the question on backward uniqueness for u′ = A(t)u. X.-D. Cao, C.-J. Xu, Y. Xu, arXiv:2605.26993: a positive theorem for ultraparabolic operators, on file.
- **N185.** C. D. Long, *Positive polynomial and rational approximation for Bernoulli factories*, Hexagon 2612.01365v1 (12 December 2026), Theorem 2.2: consistent coefficient arrays with undecided probability O(n^{−r/2}), the same bound for all biases x, if r is an integer and f^{(r−1)} is Lipschitz; under extra conditions f may also reach 0 or 1 at an endpoint. For f with values strictly inside (0,1) this is weaker than the sheet: Lipschitz instead of Zygmund, and no gain near x = 0 and x = 1. It neither states nor cites Conjecture 34. Mentioned in `H1.md` only.
- **N185, N186.** Z. He, *Nonadaptive Bernoulli factories on the closed interval*, DOI 10.5281/zenodo.25066607 (10 December 2026, removed): a budget chosen before the tosses. It concerns N186 and is on file there.
- **N187.** All new work on uniformly bounded orthonormal bases concerns polynomials on spheres (Rudin's problem and its real version). arXiv:2610.14160, 2610.29946, 2611.41316 and 2612.12442 are on file; M. Lewko's explicit construction of 9–11 October 2026 (entry PALOMAR-2026-10-09-000004 of a registry of formal proofs) is not. No result for exponentials with arbitrary frequencies. J. McBee, *Sharp leverage bounds for sparse Fourier sums* (Hexagon 2612.01750v1): on file.
- **N188.** G. Cheng, X. Fang, X. Ma, H. Zhang, arXiv:2610.09902 (7 October 2026), not on file: the correlation dimension of the Bernoulli convolutions of quartic Salem numbers is less than 1. This concerns one homogeneous measure with overlaps, not the formula for D(μ∗μ′). A. Hu, Hexagon 2612.02957v1: exact overlaps, for the Hausdorff dimension.
- **N188, a possible remark.** X. Jin, T. Sahlsten, arXiv:2611.12607 (9 November 2026, unrefereed), Corollary 1.8: μ∗μ′ is absolutely continuous if the logarithms of all contraction ratios satisfy a joint Diophantine condition with exponent τ and D(μ)+D(μ′) > 1+2τ. The paper is on file for N189 and N190, but not for N188. Its condition does not exclude exact relations, so its hypotheses can hold for examples of the kind on the sheet. Take the example with x/3 and (x+2)/3, but with eight maps c_i x + t_i, c_i < 1/3000, in the middle gap instead of one. For almost every choice of the c_i the condition holds for all τ > 1/8, and D(μ)+D(μ′) > 1.26; so μ∗μ′ is absolutely continuous. Nevertheless its upper correlation dimension is at most (log(8/3) + 2 log(1/p))/log 3 < 1, where p > √(8/9) is the mass of the two maps of ratio 1/3 (one numerical sample: at most 0.957). Hence there is no contradiction: absolute continuity does not repair the formula for the correlation dimension. This is my own short computation, not checked by a second reader; it would make a good remark on the sheet.
- **N194.** J. Noel, Hexagon 2612.02531v1 (15 December 2026; draft of 23 November): a hyperfinite family of planar triangulations with measurable chromatic number 5. It does not settle the planar case that the sheet lists as open: each component has exactly 24 four-colourings, and a uniform choice among them is an invariant random 4-colouring. Z. He, DOI 10.5281/zenodo.24766262 (3 December 2026, removed): a graphing with almost proper but no proper measurable 3-colouring; on file.
- **N196.** Z. He, DOI 10.5281/zenodo.24794570 (3 December 2026, removed): every finitary coding of the invariant matching of the 3-regular tree has infinite expected coding volume. It starts from the theorem of Lyons and Nazarov and does not concern Cayley graphs without a matching. Not on file. S. Murray, arXiv:2612.10338: on file.
- **N204, N205, N209.** T. S. Tomar (first public on 21 October 2026) and B.-X. Han, Y.-H. Wang, arXiv:2611.09620: the case p = 1, on file (N206). Nothing on 1 < p < 2, on the improved Beckner inequality or on the necessity of two-point conditions.
- **N211.** Z. He, *The exponential number of exact critical Seppäläinen–Johansson geodesics*, DOI 10.5281/zenodo.25033069 (10 December 2026, removed): an exponential number of minimal paths in one model with costs 0 and 1. The weights are bounded and take two values. It is not a case of the theorem on the sheet, which is about countably many values and unbounded weights. Not on file.
- **N216.** Z. He, *Critical power tails of the continuum directed polymer in weak disorder*, DOI 10.5281/zenodo.25031968 (10 December 2026, removed): the upper tail of the partition function in the continuum model, that is, the tail which for the lattice is known from Junk and Lacoin (2025). Nothing on P(Φ > u). Not on file; a credit line for the left tail of Φ in the continuum case is optional. S. Junk, H. Lacoin, arXiv:2612.34815 (21 December 2026): behaviour near the critical temperature; on file for N214.
- **N217, N218.** C. Gan, arXiv:2609.03856 (3 September 2026): worst initial profiles. The paper states that it does not address the comparison for a common initial profile, which is N217. On file. J. Zuo, arXiv:2605.08783, and Z. He, DOI 10.5281/zenodo.25038539: averaging over edges with random initial data; on file. N. Gupta, arXiv:2609.21215: mixing time of repeated averages, another question.
- **N228.** C. Rada, *On the geometry of inner projections and their Toeplitzness*, Rend. Circ. Mat. Palermo (2) 76 (22 October 2026), DOI 10.1007/s12215-026-01523-6. The project had noted that the text was not accessible. The abstract on the journal page settles the matter: it treats Beurling projections and words in isometries of the Cuntz algebra, not composition operators. No recent text on the coefficients of powers of a self-map of the disc.
- **N229.** T. Correia, *A counterexample to Parseval's integral identity for Laplace transforms on the open right half-plane*, DOI 10.5281/zenodo.24794723 (registered 4 December 2026, two days before our record). The title is close, the question is not: for two explicit functions f, φ with Laplace transforms F, Φ the integrals ∫fΦ and ∫φF converge absolutely and differ by 1. This is a failure of Fubini's theorem. It says nothing about integrable functions with disjoint spectra. Not on file; no action.
- **N231.** Nothing close.
- **N237.** Y. Chen, Z. Ji, X. Wang, arXiv:2612.23352, and Z. Sun, Hexagon 2612.02087v1 (both 14 December 2026), not on file: Stein's rough maximal operator is not of weak type (1,1) in dimension n ≥ 2. There a single function is averaged with a rough angular kernel; N237 has different functions f_k on the line with different dilations, and was settled here on 6 December. A parallel that may deserve a remark: there the weak-type constant is comparable to 1 plus the entropy of the weights (Sun), here the best constant for K functions is of the order log K.

## 3. Queries and results, problem by problem

Number of different queries per source. DC = DataCite (Zenodo, figshare and other repositories with DOIs, removed records included); aX = arXiv; HAL; Hex = Hexagon; CR = Crossref posted content (SSRN, Preprints.org, Research Square, OSF and others); oth = OSF, figshare, GitHub and a registry of formal proofs; cit = lists of citing works read.

| problem | DC | aX | HAL | Hex | CR | oth | cit | result |
|---|---|---|---|---|---|---|---|---|
| N170 | 8 | 6 | 2 | 2 | 2 | 5 | 1 | no hit |
| N171 | 3 | 3 | 1 | 0 | 1 | 0 | 0 | no hit |
| N174 | 8 | 6 | 2 | 2 | 2 | 4 | 2 | no hit; none of the 34 works citing the source announces a probabilistic proof (titles read) |
| N178 | 7 | 5 | 2 | 1 | 2 | 3 | 1 | no hit; 16 works cite the source, the two on reaction enhancement are on the sheet |
| N179 | 5 | 4 | 0 | 0 | 1 | 0 | 0 | no hit |
| N180 | 7 | 5 | 2 | 1 | 2 | 3 | 3 | no hit |
| N181 | 7 | 5 | 2 | 1 | 3 | 5 | 2 | no hit |
| N182 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | no hit |
| N185 | 8 | 4 | 1 | 2 | 3 | 7 | 1 | **later claim of the same theorem, text removed: Section 1.1** |
| N187 | 8 | 6 | 1 | 1 | 2 | 2 | 1 | no hit |
| N188 | 8 | 5 | 1 | 1 | 2 | 4 | 1 | no hit; a possible remark, Section 2 |
| N194 | 10 | 6 | 1 | 1 | 2 | 6 | 1 | no hit beyond the preprint of Ferudun, which is on the sheet |
| N196 | 9 | 6 | 1 | 1 | 2 | 4 | 2 | theorem: no hit; **a related question listed as open is answered for free groups: Section 1.2** |
| N204 | 8 | 5 | 2 | 2 | 2 | 7 | 2 | no hit |
| N205 | 4 | 4 | 0 | 0 | 1 | 0 | 2 | no hit (the endpoint p = 1 is on the sheet) |
| N209 | 5 | 4 | 0 | 0 | 1 | 2 | 0 | no hit |
| N211 | 7 | 5 | 1 | 2 | 2 | 3 | 1 | no hit |
| N216 | 6 | 5 | 2 | 2 | 2 | 3 | 1 | no hit |
| N217 | 8 | 6 | 1 | 1 | 2 | 6 | 2 | no hit; Gan (arXiv:2609.03856) says that the question is not addressed there |
| N218 | 6 | 3 | 0 | 0 | 1 | 0 | 1 | no hit beyond Gan–Peres–Zuo, which is on the sheet |
| N227 | 7 | 6 | 2 | 2 | 2 | 4 | 1 | no hit beyond Z. Wang, which is on the sheet (priority already given) |
| N228 | 8 | 5 | 2 | 2 | 2 | 5 | 1 | no hit |
| N229 | 5 | 4 | 1 | 1 | 2 | 2 | 0 | no hit |
| N231 | 5 | 5 | 2 | 1 | 1 | 1 | 0 | no hit |
| N237 | 6 | 5 | 1 | 1 | 2 | 3 | 0 | no hit |
| **total** | 166 | 120 | 30 | 27 | 45 | 79 | 26 | |

In addition several complete lists were searched locally with the key words of every problem (Section 4).

## 4. How the search was done, and its limits

- **Zenodo.** Every query was run through the DOI registry DataCite, restricted to Zenodo and without a date limit. The registry also keeps the metadata of removed records. All 72 queries were answered; 25 of them gave no record at all. The only relevant records which Zenodo's own search (used at first, until 01:34 PT) had not shown are removed ones of Z. He.
- **The removed deposit of Z. He.** All titles and abstracts registered under this name (10,326, from two independent downloads) were searched for all 25 problems. The texts themselves are not available. Relevant here are only the records named in Sections 1.1 and 2. The comparison with all 237 problems is in `sweep3_G_he.md`.
- **Complete lists searched locally** (titles and abstracts, with patterns for every problem):
  - Zenodo through DataCite, 1 September to 22 December 2026: the 46,330 records whose title or description contains a word such as conjecture, question, counterexample, theorem, proof, sharp or inequality; the texts of Z. He were searched separately.
  - arXiv, 14 categories of mathematics and mathematical physics, 1 September to 21 December 2026: 29,682 papers.
  - Hexagon, from its first day, 1 September, to 22 December 2026: 7,813 papers.
  - HAL, mathematics, 1 March to 22 December 2026: 12,417 deposits (list compiled for letter F).
  - aiXiv, corpus file of 22 December 2026: 17,819 entries. DOI prefix 10.83295: 734 texts. Proofs and People: project index.
- **Citing works** were taken from Semantic Scholar, because the daily limit of OpenAlex was used up. Its lists lag behind for papers of the last weeks: for example, the list for the source of N217 and N218 lacks Gan's paper.
- **Web search** (N170, N181, N185, N194, N205, N211, N228): nothing beyond the works named above.
- **Not covered:** the full texts of repositories (only titles and abstracts were searched); texts without a DOI on personal pages, except as far as web searches and the search for GitHub repositories show them. The search inside GitHub files was not available (rate limit).
- Test of the tools: the known record 10.5281/zenodo.25449018 is found.
