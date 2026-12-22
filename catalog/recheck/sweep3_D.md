Curated by Paata Ivanisvili

# Sweep 3, letter D: repositories that the earlier searches did not cover (22 December 2026)

FIRST VERSION, 22 December 2026, 02:10 PT. The final version follows.

Problems. Open: N026 N028 N038 N058 N088 N091 N093 N101 N122 N153 N164 N183 N197 N203. Partial: N010 N013 N017 N027 N029 N033 N034 N037 N041 N045 N047 N049 N050 N051 N052 N053 N054 N055 N056. (The list is older than some sheets: N026, N038, N153, N197 are counted as solved now, and so is the case n = 3 of N122. For these the question is whether there is an earlier or an independent proof.) Dates are those of the repositories (UTC), times without "UTC" are Pacific Time.

**Result so far.**
- No complete solution of a problem that we count as open or partial.
- **N197**: a stronger numerical result, certified lower bounds for α*_d, 3 ≤ d ≤ 6. The sheet mentions the preprint as "not checked". A check is in progress (Section 1.1).
- **N122**: three texts that are not on the sheet: the Meissner bodies are strict local minimizers; two negative results for the simplex-symmetric bodies in dimension n ≥ 4 (Section 1.2).
- **N153**: a second proof of degree 3, computer-assisted, with a stability estimate (Section 1.3).
- **N028**, **N093**, **N038/N040**: credit lines (Sections 1.4–1.6).
- The other problems: no hit.

## 1. Hits that change something

### 1.1 N197: certified lower bounds for the independence ratio, d = 3, 4, 5, 6

**Reference.** T. Correia, *Certified local algorithms for independent sets and Max-Cut in large-girth regular graphs*, version 1.0, DOI 10.5281/zenodo.25269244, 16 December 2026. 7 pages, with exact integer data and programs. Not refereed; automated assistance disclosed by the author.

**What is proved.** Theorem 1: for each d there is a girth g such that every d-regular graph with girth at least g has an independent set of density at least

| d | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| Correia, lower bound | 0.445464 | 0.400880 | 0.365276 | 0.336039 |
| upper bound (Harangi) | 0.450786 | 0.411095 | 0.379171 | 0.352900 |

The algorithm is analysed in the configuration model, so the numbers are also lower bounds for α*_d.

**Completeness.** The text has a complete human-readable proof that the recursion gives a valid bound (Section 3: folding of stars, rounds of deletions, a reversal argument with one-sided permissions for edges, Proposition 3.2). The numbers come from the recursion in exact integer arithmetic, with 51,654 rounds for d = 3 and 7,165, 9,493, 12,641 rounds for d = 4, 5, 6. All definitions and constants are in the text, so the computation can be repeated without the author's programs.

**What it changes.** The sheet has "0.4361 ≤ α*_3 ≤ 0.45078521" as the established bounds and mentions this preprint as not checked. If the check is positive, the lower bound becomes 0.445464. It is also slightly better than the value 0.4453 of Csóka, which needs a simulation.

**Recommended action.** Reading of Section 3 and an own computation; then change the line on the sheet.

### 1.2 N122: Meissner bodies, and simplex symmetry in dimension n ≥ 4

The sheet has n = 3 as solved (Liu, 12 December 2026) and n ≥ 4 as open. This stays so. Three texts are missing there. All are unrefereed, with automated assistance disclosed.

1. A. Prymak (curator), *Local volume minimality of Meissner's bodies*, Hexagon 2611.01235v1, 28 November 2026, 15 pages. Each Meissner body M is a strict local minimizer: vol(K) − vol(M) ≥ c·δ(K, M)^{3/2} for bodies K of the same constant width near M, and the exponent 3/2 is the best one. The curator says that no human has checked the text. (It is mentioned in `catalog/recheck/E.md`, not on the sheet.)
2. H. Wang, *Symmetric volume descent from U4 and a four-dimensional lower bound*, Hexagon 2610.00650v2, 29 October 2026. The simplex-symmetric body U₄ is not a local minimizer. Appendix A (by A. Prymak) proves this for the body U_n in every dimension n ≥ 4, even among the bodies with the symmetries of the simplex. Lower bound m₄(1) > 0.19409618.
3. H. Wang, *Volume computation and comparison for four-dimensional bodies of constant width*, Hexagon 2610.00561v2, 26 October 2026. Certified volumes of explicit four-dimensional bodies.

The later text of the same author (Hexagon 2612.03774v1, 18 December, on the sheet as [Wan26]) contains the better bounds 0.206553 < m₄(1) < 0.221836.

**Recommended action.** Credit lines: item 1 with the earlier results for n = 3; item 2 with "All dimensions", because it excludes a natural candidate for the minimizer in every dimension n ≥ 4.

### 1.3 N153: a second proof of degree 3

**Reference.** A. Ranjan, *How fast does a lemniscate shrink? Sharp stability for the Erdős–Herzog–Piranian problem*, DOI 10.5281/zenodo.24894615, 6 December 2026. Not refereed.

**What is proved.** A linear stability estimate for cubic polynomials; as a by-product, a computer-assisted proof of the conjecture in degree 3 that does not use Dahlke's preprint.

**Why it matters.** The proof of the full conjecture (Zhang, 9 November 2026) takes degree 3 from Dahlke's unrefereed preprint. Now there is a second source.

**No criticism found.** I found no objection to Zhang's proof and no withdrawal. The public problem list (problem 114) still shows the problem as open, because the proof is not refereed (16 December).

**Recommended action.** One credit line.

### 1.4 N028: what sparse domination loses

The question is a programme, not a yes/no question. Three recent papers belong to it; the sheet has none of them. (Two are used in `targets/sparse-information-loss/`.)

- J. Li, *Local endpoint characterizations via oscillatory sparse domination*, arXiv:2611.33783, 25 November 2026: a sparse form with mean oscillations; the domination is equivalent to the T1 conditions and to local endpoint estimates. So this form loses nothing at that level.
- F. Di Plinio, *Sparse domination modulo polynomials*, arXiv:2610.09771v2, October 2026: a sparse form that keeps cancellation.
- X. Cen, *A counterexample to the one-supremum conjecture and sharp logarithmic weighted bounds for Calderón–Zygmund operators*, arXiv:2611.22097, 17 November 2026: a sharp logarithmic loss in weighted bounds. (On sheet N020.)

**Recommended action.** Credit lines in the section on previous results. None of the papers gives a general answer.

### 1.5 N093: bounded nodal domains

No result on N093 itself. Two texts are neighbours of our theorems on additive fields G(x) + H(y):

- V. Jandhyala, *Universal exponents for corner percolation with biased line labels*, Hexagon 2612.02840v1, 16 December 2026, 10 pages. The exponents of corner percolation for all label probabilities. This is the class of additive Brownian motion; our exponent (5 − √(13+4√5))/2 belongs to stationary additive fields. The two results do not contain each other.
- Z. He, *Simultaneous uniqueness of additive Gaussian excursion components in dimensions at least three*, DOI 10.5281/zenodo.25026462, 10 December 2026: for f(x) = Σ g_i(x_i), d ≥ 3, almost surely the set {f ≤ ℓ} has exactly one unbounded component for all ℓ at the same time. Only the abstract is accessible. In dimension 2 it says nothing.

**Recommended action.** Cite both in the paper on additive fields and in the targets `nodal-domain-bounded`, `nodal-domain-tail`.

### 1.6 N038, N040: the exponent of the logarithm

The repository with the formal version of the endpoint estimate belongs to the authors of arXiv:2612.32861 (Marshall, Uriarte-Tuero). It is not an independent proof. It contains an earlier manuscript, dated 30 November 2026, with a complete proof of Fav(K_N) ≤ C (log(N+2))^{26}/N. The files became public on 18–19 December. The sheet says that the authors do not optimize the exponent; the explicit value 26 could be added.

The preprint of Peng, Tang and Zheng: versions 1 and 2 are both of 14 December 2026; version 1 is no longer available. No criticism found.

**Recommended action.** Optional line.

## 2. Near misses

| Problem | Text | Why nothing changes |
|---|---|---|
| N101 | L. Eriksson, DOI 10.5281/zenodo.24644598 (29 November 2026) | Stability constants for the smoothed octagon; an exact recomputation of two numerical claims in Hales's text, useful for a check. No gap and no withdrawal reported for the four known proofs |
| N164 | X. Xu, DOI 10.5281/zenodo.25499189; Z. Wang, DOI 10.5281/zenodo.25514305 | Inviscid equation on the plane (sheet N169); nothing with dissipation |
| N164 | U. K. Yuzbasioglu, arXiv:2612.15191 | Critical dissipation only |
| N183 | V. Theofilis, DOI 10.21203/rs.3.rs-11882906/v1; E. Roohi, arXiv:2612.19447, 2611.31996 | Numerical shock profiles |
| N183 | Z. Wang, Hexagon 2612.05829v1; arXiv:2610.22660; R. Duan, R. Li, arXiv:2609.36567 | Fluid models |
| N088, N091 | L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842; F. Grotto, arXiv:2606.06489; D. Beliaev, A. Hegde, arXiv:2606.15630; M. Stecconi, A. P. Todino, arXiv:2607.09946; S. Muirhead, I. Wigman, arXiv:2604.22567; L. Maini, arXiv:2610.37113 | Local functionals or the excursion area; not the number of components |
| N088 | Z. He, DOI 10.5281/zenodo.25042776 (10 December 2026) | "Random plane waves" are here sums of single harmonics in high dimension; critical points, not nodal domains |
| N122 | D. Radchenko, Hexagon 2612.02091v1; A. Hall, A. Prymak, C. Sujsuntinukul, arXiv:2606.30960; A. Nishioka, arXiv:2606.01754 | Self-dual cones; the spherical problem; an older lower bound for n = 3 |
| N153 | Y. Yu, DOI 10.5281/zenodo.24715364, .24730907, .24730876, .24729828; B. Chatelet, .22086610; K. A. Mendoza, .20087919; A. Uyar, .24765135 | Special cases, a conditional proof for n = 3, computations for 3 ≤ n ≤ 14, a formalization of a known step |
| N153 | A. Borisov, DOI 10.5281/zenodo.22832490; H. Wang, DOI 10.5281/zenodo.25003970 | Another problem of the same three authors |
| N197 | T. P. Chan, Hexagon 2612.04811v1; T. B. Hughes, DOI 10.5281/zenodo.25185470; P. Graham, Hexagon 2612.03373v1; Q. Peng, P. Wu, DOI 10.5281/zenodo.25021467; A. Galanis, X. Zhang, arXiv:2612.25081 | Chromatic number; free energy, occupancy fraction and sampling for the hard-core model |
| N203 | C. Atwell, DOI 10.5281/zenodo.23618396; S. Schubr, DOI 10.5281/zenodo.24736266 | Circular traces; posterior laws. The two known preprints decide what is known |
| N010 | A. Limani, K.-M. Perfekt, E. Rydhe, arXiv:2612.24626; M. Paparizos, G. Psaromiligkos, arXiv:2611.29082; K. M. Dyakonov, arXiv:2609.33242 | Bidisc (known), products of trees, scalar Hankel operators |
| N017 | arXiv:2612.32079 (known); K. Li, arXiv:2611.30870 | One paper is on the sheet; the other is a T1 theorem without weights |
| N027 | K. Domelevo, S. Petermichl, arXiv:2612.35448; T. Gałązka, Y. Jiao, A. Osękowski, L. Wu, arXiv:2610.09515 | Strong type for the Beurling–Ahlfors transform; the multilinear maximal operator |
| N029 | M. Mirek, J. Niksiński, T. Z. Szarek, B. Wróbel, arXiv:2612.25621; J. Wu, arXiv:2612.32660; Z. He, DOI 10.5281/zenodo.24766717; R. R. Kawane, DOI 10.5281/zenodo.25139857 | Upper bounds, short intervals, radial functions in high dimension, the weak-type constant of the centred square. No lower bound for all f |
| N033, N034 | arXiv:2611.39778, 2611.39239 | Flag and multi-parameter versions, no sharp constants |
| N049 | arXiv:2610.40135 (known); M. Fernàndez-Vilaseca, arXiv:2606.26401 | Tb theorem for suppressed kernels; no local Tb theorem without buffers |
| N037–N056 | M. Cao, arXiv:2612.21895; J. Hoffman, arXiv:2610.32534; J. Hoffman, M. Hyde, M. Mourgoglou, arXiv:2610.42142; K. Jia and others, arXiv:2610.22908 | Heisenberg group, parabolic setting, projections. Nothing on non-integer s |
| N053 | Z. Wang, DOI 10.5281/zenodo.25473752 (21 December 2026) | Elliptic measure on a purely unrectifiable set; another operator |
| N054 | Koide, DOI 10.6084/m9.figshare.35233315 (known); Z. Xu, DOI 10.5281/zenodo.24372833 | The second is an area integral for one Cantor set |

## 3. Table

(The final version has the numbers of queries.)

| Problems | Result |
|---|---|
| N197 | stronger certified lower bounds, d ≤ 6 (1.1) |
| N122 | credit lines (1.2); n ≥ 4 stays open |
| N153 | second proof of degree 3 (1.3) |
| N028 | credit lines (1.4); no general answer |
| N093 | two neighbours (1.5) |
| N038 | explicit exponent in N040 (1.6); no independent proof |
| N026 N058 N088 N091 N101 N164 N183 N203 | no hit |
| N010 N013 N017 N027 N029 N033 N034 N037 N041 N045 N047 N049 N050 N051 N052 N053 N054 N055 N056 | no hit |

## 4. Sources and limits

- **Zenodo**: 01:11 to 01:37 with its own search (all my queries had real answers), then again for every problem through the DOI registry, which also lists removed records. One author has about 10,300 records there; I searched the complete list of their titles and abstracts for the key words of all problems.
- **HAL, OSF, figshare, GitHub, arXiv** (since June 2026), **Crossref** postings (Research Square, SSRN, Preprints and others, since March 2026), and two preprint servers for automated manuscripts (about 17,800 and 7,800 entries).
- **OpenAlex** was not available (daily limit of the shared network). The citing works were read in the second sweep on 21 December.
- Titles and abstracts were read, and the text where they touched a question. A result that is hidden in a long paper under other words would be missed.
