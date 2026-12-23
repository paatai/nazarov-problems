Curated by Paata Ivanisvili

# Sweep 3, letter D: repositories that the earlier searches did not cover (22 December 2026)

FINAL VERSION, 22 December 2026, 02:22 PT.

Problems. Open: N026 N028 N038 N058 N088 N091 N093 N101 N122 N153 N164 N183 N197 N203. Partial: N010 N013 N017 N027 N029 N033 N034 N037 N041 N045 N047 N049 N050 N051 N052 N053 N054 N055 N056. This list is older than some sheets. N026, N038, N153, N197 and the case n = 3 of N122 now count as solved; for these the question is whether there is an earlier or an independent proof. Dates of texts are those of the repositories (UTC); times are Pacific Time.

**Result.**
- **No text settles a printed question that is still open or partial here.** No earlier proof of a result of our own (N026 and the partial results).
- **N197: a better lower bound, now checked.** α*₃ ≥ 0.445464, α*₄ ≥ 0.400880, α*₅ ≥ 0.365276, α*₆ ≥ 0.336039. I read the proof and repeated the computation with my own program: no gap, all printed digits agree (Section 1.1). The sheet says "not checked".
- **N122**: three texts are missing on the sheet (Section 1.2). n ≥ 4 stays open.
- **N203**: the manuscript wutv-gb4e does give a better upper bound than Burudgunte–Valiant–Wang, and it is on the sheet (Section 1.3).
- **N028, N093, N153, N038/N040**: credit lines (Sections 1.4–1.7).
- The other problems: no hit.

## 1. Hits that change something

### 1.1 N197: certified lower bounds for d = 3, 4, 5, 6

**Reference.** T. Correia, *Certified local algorithms for independent sets and Max-Cut in large-girth regular graphs*, version 1.0, DOI 10.5281/zenodo.25269244, 16 December 2026, 7 pages. Not refereed; automated assistance disclosed by the author.

**What is proved.** Theorem 1: every d-regular graph of sufficiently large girth has an independent set of density at least

| d | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| this preprint | 0.445464 | 0.400880 | 0.365276 | 0.336039 |
| best earlier values | 0.445327 (Csóka) | 0.404073 (Csóka) | 0.35930 (Hoppen–Wormald) | 0.33296 (Hoppen–Wormald) |
| upper bound (Harangi) | 0.450786 | 0.411095 | 0.379171 | 0.352900 |

The earlier values come from numerical solutions of differential equations; Csóka says that his have no proved error bound. For d = 3 the best earlier bound with a complete proof was 0.4361. The algorithm of the new preprint is analysed in the pairing model with a fixed number of rounds, so its numbers are lower bounds for α*_d as well.

**The proof (Section 3 of the text).** Nodes of degree 1 and 2 (for d ≥ 4 also 3 and 4) are folded in stars, other nodes are deleted. The masses of all types of nodes follow an exact integer recursion; every rounding is a real thinning of the random process. Then the rounds are reversed. An excluded node may carry permissions on some of its edges. The invariant is: on every open edge at most one end is selected or permitted. With it a deleted node, or one leaf of a fold, can be selected later without a conflict.

**Check, one reader (22 December).**
- *Reading.* I read Section 3 line by line (Lemma 3.1, rules (i)–(iii), Proposition 3.2, the deduction of Theorem 1). Points that I verified: the active stubs have the mass z(z−e), so e² stubs stay open; the ceiling in e gives a ≤ x_k; the leaves of a used star are hit once, so used stars are disjoint, and the other passive nodes meet only dummies and unused or deleted centres; a fold is worth 1 if excluded and 2 if selected; the invariant holds for each kind of edge that is reattached; the offers to a deleted centre come from different nodes with independent futures, and the thinning makes the binomial law exact; lower bounds enter only with nonnegative coefficients. No gap.
- *Numbers.* My own program, written from the text and not from the author's program, uses exact integers. It gives 51,654, 7,165, 9,493, 12,641 rounds and the densities 0.44546478…, 0.40088083…, 0.36527661…, 0.33603948…. The numbers of rounds and all digits of Table 2 of the text agree.
- *Simulation.* I ran the algorithm itself, with the reversal, on random graphs with 1 to 4 million vertices (coarse step). The sets are independent without exception. Along the simulated path the predictions of the recursion hold within 0.4·n^{−1/2} for all four degrees.
- Programs and output: `catalog/recheck/code_N197_bounds/`.
- Not checked: Theorem 2 of the text (Max-Cut).

**What changes on the sheet.** (a) "Lower bounds": the words "not checked by this project". Proposal: "T. Correia [Cor26, Theorem 1] (preprint of 16 December 2026, computer-assisted, unrefereed, automated assistance disclosed by the author) proves α*₃ ≥ 0.445464, α*₄ ≥ 0.400880, α*₅ ≥ 0.365276 and α*₆ ≥ 0.336039; the proof was read and the computation repeated once by this project." (b) "Further questions" (i): "For d = 3: 0.445464 ≤ α*₃ ≤ 0.45078521." The status word does not change. If a line on the sheet needs two readers, a second one is needed; the text is short.

### 1.2 N122: Meissner bodies, and simplex symmetry for n ≥ 4

The sheet has n = 3 as solved (Liu) and n ≥ 4 as open. This stays so. Missing are three unrefereed texts (automated assistance is disclosed for items 1 and 2). I read the statements, not the proofs.

1. *Local volume minimality of Meissner's bodies*, manuscript curated by A. Prymak, Hexagon 2611.01235v1, 28 November 2026, 15 pages. Theorem 1.1: vol(K) − vol(M) ≥ c·δ(K, M)^{3/2} for each Meissner body M and all bodies K of width one near M. So M is a strict local minimizer. Theorem 1.2: the exponent 3/2 is best possible. The curator has not verified the proofs. The text is mentioned in `catalog/recheck/E.md`, not on the sheet.
2. H. Wang, *Symmetric volume descent from U4 and a four-dimensional lower bound*, Hexagon 2610.00650v2, 29 October 2026, 21 pages. The simplex-symmetric body U₄ is not a local minimizer. The appendix (by A. Prymak) shows the same for U_n and every n ≥ 4, even among the bodies with the symmetries of the simplex.
3. H. Wang, *Volume computation and comparison for four-dimensional bodies of constant width*, Hexagon 2610.00561v2, 26 October 2026, 22 pages. A certified order of the volumes of several explicit bodies.

**Recommended action.** Two credit lines: item 1 under "Earlier results for n = 3"; items 2 and 3 under "All dimensions". Item 2 matters for n ≥ 4, because it excludes a natural candidate in every dimension.

### 1.3 N203: the upper bound of the two manuscripts of 5 October 2026

This answers the question about DOI 10.83295/wutv-gb4e.

- *Uniform quasipolynomial-time trace reconstruction* (wutv-gb4e), 29 pages, Theorem 1.1: for all n ≥ 2 and rational p = 1−q the string is recovered from exp(C·p⁻¹(log n)·X²(1+log X)⁶) traces, X = 1 + log n/(1+log(1/q)), in time polynomial in n, the number of traces and the length of p. For fixed p this is **exp(O((log n)³(log log n)⁶))**.
- *A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction* (argy-99np), 15 pages: the same bound for the number of traces, for all real p, without an algorithm.
- Burudgunte–Valiant–Wang have exp(p^{−7/3}(log₂n)^C) with an absolute constant C that is not specified. So the new bound is better in both parameters. It does not settle the order of growth: the lower bound is n^{c log log n}.
- Both manuscripts are on the sheet ([UB2] and [UB1], in "A better upper bound that is not counted yet"), with the right bound.

**Recommended action.** Nothing on the sheet now. The bound can be counted after a second complete reading of argy-99np; the first one found no gap (`deep_check_N203_A.md`, Section 10). In the saved collections there is no other text on the worst-case problem.

### 1.4 N028: what sparse domination loses

The question is a programme. Three recent papers belong to it; the sheet has none of them.

- J. Li, *Local endpoint characterizations via oscillatory sparse domination*, arXiv:2611.33783v2, 25 November 2026: for a Calderón–Zygmund operator T the function T1 is bounded, and not only in BMO, if and only if T satisfies uniform local estimates BMO → exp L. A sparse form with mean oscillations gives the sufficiency. The usual sparse bound does not see this difference. (Used in `targets/sparse-information-loss/`.)
- F. Di Plinio, *Sparse domination modulo polynomials*, arXiv:2610.09771v2, October 2026: a sparse domination that keeps cancellation and polynomial approximation, and polynomial testing conditions that characterize the operators for which it holds. (Used there too.)
- X. Cen, *A counterexample to the one-supremum conjecture and sharp logarithmic weighted bounds for Calderón–Zygmund operators*, arXiv:2611.22097, 17 November 2026: the bound that takes both factors of the mixed characteristic on the same cube fails already for one fixed Hilbert transform; the loss is a power of a logarithm, and the power is found. (On sheet N020.)

**Recommended action.** Credit lines when the sheet is updated with our own result.

### 1.5 N093: two neighbours for the additive fields

- V. Jandhyala, *Universal exponents for corner percolation with biased line labels*, Hexagon 2612.02840v1, 16 December 2026, 10 pages: Pete's exponents (1+√17)/4 and (5−√17)/4 hold for all label probabilities. This is the class of additive Brownian motion. Our exponent in `targets/nodal-domain-tail/` belongs to stationary additive fields. Neither result contains the other.
- Z. He, *Simultaneous uniqueness of additive Gaussian excursion components in dimensions at least three*, DOI 10.5281/zenodo.25026462, 10 December 2026, record removed later, only the abstract is accessible: for f = g₁(x₁)+…+g_d(x_d), d ≥ 3, almost surely {f ≤ ℓ} has exactly one unbounded component, for all ℓ at the same time. This would complete Muirhead's Theorem 1.5, which the sheet cites. It says nothing in dimension 2.

**Recommended action.** Cite the first one in `nodal-domain-tail` next to Pete. The second one is optional.

The planar random wave stays open. An entry of 19–22 December 2026 in a public registry of open physics problems (problem 1535) claims a faster decay of arms at levels ℓ < 0 and says that the absence of percolation at ℓ = 0 "remains open". Its reviewer asked for two corrections.

### 1.6 N153: an independent computation for degree 3

A. Ranjan, *How fast does a lemniscate shrink? Sharp stability for the Erdős–Herzog–Piranian problem*, DOI 10.5281/zenodo.24894615, 6 December 2026, unrefereed. Theorem S: a linear stability estimate for cubics near z³−1. As a by-product, the conjecture for degree 3 by interval arithmetic, without Dahlke's preprint. The proof for degree 3 is only an outline with certificates, so it does not count by our rules; it is an independent confirmation of the case that Zhang takes from Dahlke. I found no objection to Zhang's proof and no withdrawal. A public list of problems still has the problem as open, because the proof is not refereed (16 December).

**Recommended action.** Optional line.

### 1.7 N038, N040: the exponent of the logarithm

The public repository with the formal version of the estimate belongs to the first author of arXiv:2612.32861 (Marshall, Uriarte-Tuero). It is not an independent proof. It has an earlier manuscript, dated 30 November 2026, with a proof of Fav(K_N) ≤ C(log(N+2))²⁶/N. The sheet says that the authors do not optimize the exponent; the value 26 could be added. The files became public on 18 and 19 December.

The preprint of Peng, Tang and Zheng: versions 1 and 2 are both of 14 December 2026; version 1 is no longer available. No criticism found.

**Recommended action.** Optional line on N040.

## 2. Near misses

| Problem | Text | Why nothing changes |
|---|---|---|
| N101 | L. Eriksson, DOI 10.5281/zenodo.24644598 (29 November 2026) | Stability constants for the smoothed octagon, and an exact recomputation of two numerical claims in Hales's text; useful for the second reading. No gap and no withdrawal reported for the known proofs |
| N164 | X. Xu, DOI 10.5281/zenodo.25499189; Z. Wang, DOI 10.5281/zenodo.25514305; L. Silvestre, Hexagon 2612.02082 | Inviscid equation (N169). Nothing with dissipation |
| N164 | U. K. Yuzbasioglu, arXiv:2612.15191 | Critical dissipation |
| N183 | V. Theofilis, DOI 10.21203/rs.3.rs-11882906/v1; E. Roohi, arXiv:2612.19447, 2611.31996 | Numerical shock profiles |
| N183 | Z. Wang, Hexagon 2612.05829v1; arXiv:2610.22660; R. Duan, R. Li, arXiv:2609.36567; C. Li and others, arXiv:2612.33893 | Fluid models |
| N088, N091 | L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842; F. Grotto, arXiv:2606.06489; D. Beliaev, A. Hegde, arXiv:2606.15630; M. Stecconi, A. P. Todino, arXiv:2607.09946; S. Muirhead, I. Wigman, arXiv:2604.22567; L. Maini, arXiv:2610.37113; E. Spodarev, D. Zaporozhets, arXiv:2612.26297 | Local functionals or the excursion set, not the number of components |
| N088 | Z. He, DOI 10.5281/zenodo.25042776 (10 December 2026) | Critical points of sums of single waves in high dimension |
| N122 | D. Radchenko, Hexagon 2612.02091v1; A. Hall, A. Prymak, C. Sujsuntinukul, arXiv:2606.30960; Y. Onoda, Hexagon 2612.02754v1, 2612.03308v1; A. Nishioka, arXiv:2606.01754; Z. He, DOI 10.5281/zenodo.24669895 | Self-dual cones; the spherical problem; special classes of bodies; an older bound for n = 3; approximation by finite configurations |
| N153 | Y. Yu, DOI 10.5281/zenodo.24715364, .24730907, .24730876, .24729828; B. Chatelet, .22086610; K. A. Mendoza, .20087919; A. Uyar, .24765135; A. Borisov, .22832490; H. Wang, .25003970 | Special cases, a conditional proof, computations for 3 ≤ n ≤ 14, a formal version of a known step; the last two concern another problem |
| N197 | T. P. Chan, Hexagon 2612.04811v1; T. B. Hughes, DOI 10.5281/zenodo.25185470; P. Graham, Hexagon 2612.03373v1; Q. Peng, P. Wu, DOI 10.5281/zenodo.25021467; A. Galanis, X. Zhang, arXiv:2612.25081 | Chromatic number; hard-core model |
| N203 | C. Atwell, DOI 10.5281/zenodo.23618396; S. Schubr, DOI 10.5281/zenodo.24736266; D. Ganz, Hexagon 2612.02695, 2612.02496 | Circular traces; posterior laws; capacity of the channel |
| N010 | A. Limani, K.-M. Perfekt, E. Rydhe, arXiv:2612.24626 (known); M. Paparizos, G. Psaromiligkos, arXiv:2611.29082; K. M. Dyakonov, arXiv:2609.33242 | Bidisc, products of trees, scalar Hankel operators |
| N013 | X. Tang, arXiv:2611.21495; S. A. Denisov, arXiv:2611.19545 | Normal dilations; wave operators for Jacobi matrices with absolutely continuous spectrum |
| N017 | J. Li and others, arXiv:2612.32079 (known); K. Li, arXiv:2611.30870 | The first is on the sheet, the second has no weights |
| N026, N027 | K. Domelevo, S. Petermichl, arXiv:2612.35448; R. Bañuelos, M. Hormozi, A. Volberg, arXiv:2611.11788, 2611.19539; T. Gałązka and others, arXiv:2610.09515 | Unweighted, or the maximal operator. No weighted weak-type Bellman function |
| N029 | M. Mirek and others, arXiv:2612.25621; Z. Wang, arXiv:2612.20851 (known); J. Wu, arXiv:2612.32660; Z. He, DOI 10.5281/zenodo.24766717; R. R. Kawane, DOI 10.5281/zenodo.25139857 | Upper bounds, special functions, or the weak type. No lower bound for all f |
| N033, N034 | arXiv:2611.39778, 2611.39239, 2611.39248 | Several parameters, other square functions; no sharp constant |
| N049 | A. Merlo and others, arXiv:2610.40135 (known); M. Fernàndez-Vilaseca, arXiv:2606.26401 | No local Tb theorem without buffers |
| N058 | S. Bortz and others, arXiv:2611.22866 | Square functions and rectifiability in the parabolic setting |
| N037, N041–N056 | M. Cao, arXiv:2612.21895; J. Hoffman, arXiv:2610.32534; J. Hoffman, M. Hyde, M. Mourgoglou, arXiv:2610.42142; K. Jia and others, arXiv:2610.22908; L. Chen and others, arXiv:2609.32179 (known) | Heisenberg group, parabolic setting, projections. Nothing on non-integer s, on the maximum principle or on reflectionless measures beyond our sheets |
| N053 | Z. Wang, DOI 10.5281/zenodo.25473752 (21 December 2026) | Elliptic measure on a purely unrectifiable set; another operator |
| N054 | Koide, DOI 10.6084/m9.figshare.35233315 (known); Z. Xu, DOI 10.5281/zenodo.24372833 | The second one is an area integral for one Cantor set |

## 3. Table

Queries: Z = Zenodo, own search (01:11–01:37); R = Zenodo through the DOI registry; H = HAL; C = Crossref postings since March 2026 (Research Square, SSRN, Preprints and others); O = OSF; F = figshare; A = arXiv; G = GitHub; X = hexagonmath.org. Problems of one group share their queries. For every problem I also searched these complete lists for one to six patterns in titles and abstracts: 10,342 records of one author on Zenodo; 6,064 texts of hexagonmath.org (September–December 2026); 734 records with the DOI prefix 10.83295; 2,662 arXiv postings of 1 November – 21 December 2026 in math.CA, CV, FA, MG, SP; about 17,800 entries of a second server for automated manuscripts.

| Problem | Z | R | H | C | O | F | A | G | X | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| N026, N027 | 3 | 3 | 2 | 2 | 0 | 2 | 4 | 0 | 4 | no hit |
| N028 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 0 | 3 | credit lines (1.4) |
| N038 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 3 | no independent proof (1.7) |
| N058 | 1 | 1 | 1 | 1 | 0 | 0 | 3 | 0 | 3 | no hit |
| N088, N091, N093 | 4 | 3 | 3 | 2 | 1 | 1 | 13 | 2 | 7 | N088, N091: no hit. N093: neighbours (1.5) |
| N101 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | no new proof, no objection |
| N122 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 3 | credit lines (1.2); n ≥ 4: no hit |
| N153 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | confirmation of degree 3 (1.6) |
| N164 | 5 | 2 | 1 | 1 | 1 | 1 | 4 | 1 | 3 | no hit |
| N183 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | no hit |
| N197 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 4 | **better lower bounds, checked (1.1)** |
| N203 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | known texts only (1.3) |
| N010 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 0 | 4 | no hit |
| N013 | 1 | 1 | 2 | 1 | 0 | 0 | 3 | 0 | 4 | no hit |
| N017 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 3 | no hit |
| N029 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0 | 2 | no hit |
| N033, N034 | 1 | 1 | 1 | 1 | 0 | 0 | 3 | 0 | 3 | no hit |
| N049 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 2 | no hit |
| N037, N041, N045, N047, N050–N056 | 4 | 8 | 7 | 8 | 2 | 2 | 17 | 0 | 13 | no hit |

## 4. Limits

- **Zenodo.** Its own search refused our network later. All problems were searched again through the DOI registry, which also has the removed records. The registry has titles and abstracts, not full texts.
- **Further queries for all problems together:** 7 with the names of the authors of the questions; 14 in the DOI prefix 10.13140 (nothing for our problems); 27 in the public registry of open physics problems (Section 1.5; the entry on constant width there gives a weaker bound than Liu's theorem).
- **OpenAlex** was not available (daily limit of the shared network). A second index gave the citing works of 21 source papers; I read all titles since July 2026, nothing new. It did not answer for the sources of N047, N088 and N093; these and all others were covered by the second sweep on 21 December.
- **OSF** can be searched by words in the title only.
- I read titles and abstracts, and the text where it touched a question. A result that is hidden in a long paper under other words would be missed.

## 5. Seen on the way, for other problems

- G. Ren, X. Zhao, *Analytic capacity equals Cauchy capacity on every compact plane set*, DOI 10.13140/RG.2.2.15665.62564, 4 December 2026 (no abstract, not accessible); A. D. Sarkar, *Subadditivity of analytic capacity*, arXiv:2612.12389, 8 December 2026. Perhaps for the analytic capacity questions of paper P049.
- Z. Long, *Zygmund's differentiation conjecture and directional Hilbert transforms*, arXiv:2612.22769, 14 December 2026. Not in our files.
- S. Zhang, *Gaussian averages of Hessian measures and Nazarov-type bounds for skeleta of polyhedra*, Hexagon 2612.04319v1, 19 December 2026: the weighted Gaussian volume of the codimension-k faces of a polyhedron with p faces is at most (2 log(p+1))^{k/2}. Perhaps for the letter that has the Gaussian surface area problems.
