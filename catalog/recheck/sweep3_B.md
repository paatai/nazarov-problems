Curated by Paata Ivanisvili

# Sweep 3, letter B: repositories that the earlier searches did not cover (22 December 2026)

Problems: N080 N081 N083 N107 N120 N123 N124 N128 N135 N136 N137 N140 N143 N144 N145 N146 N147 N148 N150 N151 N152 N155 N157 N163 N166 N167. All are counted as solved here. Question for each: was somebody earlier, or is there a stronger result?

FINAL VERSION, 22 December 2026, 02:24 PT.

**Result.**
- No earlier proof and no stronger result was found for 25 of the 26 problems.
- **N107**: two things change. (a) The scalar periodic case I^mK = cK is now stated and proved in version 2 of a preprint that we cite in version 1 (Section 1.1). (b) A manuscript whose title could mean the full answer is not accessible from this machine (Section 1.2). Both are later than our result of 7 December. The sheet and the paper have been corrected (Section 1.1).
- **N166**: one optional line of related work (Section 1.3).
- Outside this list: eight public notes of 16–18 December on the fifth Busemann–Petty problem (**N112**) deserve a line on that sheet (Section 4).

## 1. Hits that change something

### 1.1 N107: periodic points of the intersection body operator, scalar case

**Reference.** Youjiang Lin, Zhongwen Tang, *Fixed and periodic shapes of bi-dual intersection operators with integer indices*, arXiv:2611.23812v2, submitted 15 December 2026, 11:36 UTC, public since 16 December (UTC). 66 pages, not refereed. Version 1 (18 November 2026, 04:16 UTC) had one author (Y. Lin) and the title *Fixed and periodic points of bi-dual intersection operators*; its classification covered only section dimensions m ≤ n−2.

**What is proved.** n ≥ 3; star bodies with positive continuous radial functions; I is the intersection body operator.
- *Theorem 1.1.* For 1 ≤ m ≤ n−1, 1 ≤ q ≤ n and every r ≥ 1: I_{m,q}^r K = cK for some c > 0 if and only if K is a centred ball (q < n), a centred ellipsoid (q = n, m ≥ 2), or K = −K (q = n, m = 1).
- *Formula (7.31).* I_{n−1,n} = ((n−1)/σ_n) I². So Theorem 1.1 with m = n−1, q = n contains: I^r K = cK for some r ≥ 1 implies that K is a centred ellipsoid. This is the scalar case of N107.
- *Theorem 1.2* (proof in Section 8, Lemma 8.1). The functional E_{m,q} does not decrease along orbits; equality only at fixed shapes.
- *Proposition 7.3, (7.13)–(7.14).* Covariance under GL(n) for q = n.

**What is not in it.** The twisted equation I^m K = TK with T ∈ GL(n) is not stated. It follows in one line: by (7.13) the functional is GL(n)-invariant for q = n, so it is constant along the orbit; then Theorem 1.2 and Theorem 7.10 apply. This is our proof with other references. Our results on the dynamics (Theorems B, C, D of `paper/intersection-twisted`) are not in it.

**Completeness.** Complete human-readable text. For this report I read the introduction, Section 7.2 with Proposition 7.3, (7.31), Section 8 and the proof of Theorem 1.1. For N107 only Theorem 1.2 matters, together with the theorem of Milman, Shabelman and Yehudayoff (Invent. Math. 241 (2025), 509–558) that we also use.

**Our dates.** Answer recorded on 7 December, 12:28 PT; paper final on 7 December, 14:06 PT. So ours is eight days earlier than version 2, and version 1 is already credited.

**What was wrong in our files** (corrected on 22 December, 02:15 PT: sheet N107; paper, version 1.1, with `REVISIONS.md`; four catalogue files). The numbering of version 1 ((1.6), (1.12), Theorem 1.2, Lemma 7.1, (7.3)) is not that of version 2, and some sentences are true only for version 1.
- `problems/N107*/problem.tex`: "1 ≤ m ≤ n−2 (different operators)" (lines 100–103); "What remains open: (a) Periodic points of period m ≥ 3 globally" and the quotation from July 2026 (lines 105–113); the credit (lines 128–130); the bibliography (lines 155–156).
- `paper/intersection-twisted/main.tex`: lines 115, 117 ("This consequence is not stated in [Lin26]"), 119, and the bibliography (lines 730–731).
- `catalog/openness/D_convex.md` line 152 ("periodic points of other operators").

**Action.** Done. The sheet and the paper now cite both versions with their own numbers and dates, say that the scalar case is stated and proved in version 2, and name as new only the twisted case, the description of the twists and the dynamics.

### 1.2 N107: a manuscript that we could not read

**Reference.** Chuang Zhong, Yaping Mao, *Finite returns of the intersection body operator*, DOI 10.13140/RG.2.2.27801.25443, registered 13 December 2026, 15:05 UTC. Preprint, not refereed.

**What is known.** Only the title and the names; the registration has no abstract. The site that hosts it refuses requests from this network. No copy on arXiv, HAL, in the DOI registries or in the web search; the search engine has only the title, too.

**Assessment.** By its title it may treat I^mK = cK or the full question. It was registered six days after our result, so our priority is not touched, but "new as far as we can tell" should be checked against it.

**Action.** Done: one item on the sheet (the title suggests the periodic case; the text was not available to us).

### 1.3 N166 (and N167): Cesàro means for inner symbols

**Reference.** H. Bahajji-El Idrissi, H. El Azhar, Y. Omari, *Composition operators with inner symbols on ℓ^p_A*, arXiv:2612.32726v1, submitted 20 December 2026, 01:59 UTC, public since 22 December (UTC). Not refereed.

**What is proved.** Theorem 2.4 (with Proposition 2.6 and Lemma 2.7): let Θ be an inner function that is not a monomial λz^m, and M_n = sup_k |(Θⁿ)^(k)|, the largest modulus of a Taylor coefficient of Θⁿ. Then the arithmetic means of M_1², …, M_N² tend to 0. Complete, short proof.

**Relation to the sheets.** N166 asks for (φⁿ)^(n−k) → 0 for every fixed k and every admissible φ. The new theorem is uniform over all coefficients, but it needs an inner symbol and gives convergence in the mean only. Neither statement implies the other. The preprint does not mention Toeplitz-type properties.

**Recommended action.** Optional line of related work on N166. No change of status.

## 2. Near misses

"Known" = already cited in our files. "New" = not cited; no action needed unless stated. Zenodo numbers stand for 10.5281/zenodo.<number>.

- **N080.** Angst–Mansanarez–Pham–Poly, arXiv:2612.30202 (known): the exponent of the logarithm is still 6.
- **N081, N083.** Z. Wang, arXiv:2609.11444 (known): harmonic functions, not eigenfunctions. Muirhead–Wigman, arXiv:2604.22567 (known): random eigenfunctions. New: D. Goel, Zenodo 25323553 (17 December 2026): length of nodal sets on surfaces with boundary; W. Jiang, J. Ye, Zenodo 22905335 (22 September 2026): the same for metrics with isolated non-analytic points. Neither treats the distribution of signs.
- **N107.** Spektor, arXiv:2607.09412 and Lin–Xiong, arXiv:2510.26381 (known). New: S. Chen, *Rigidity and iteration of centroid bodies*, Zenodo 23903157 (3 November 2026): the analogous question for the centroid body operator; fixed points in dimensions 3–25 and in all large dimensions, convergence of the iterates in large dimensions. A possible reference for the introduction of our paper.
- **N120.** Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635 (known).
- **N123, N124.** Known: Stancu, arXiv:2612.31613 (18 December 2026); Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229; Zawalski, arXiv:2507.11850; the talk of Shaw, 10.14288/1.0452427 (30 April 2026); Dann–Herscovici–Myroshnychenko, arXiv:2605.09776. New: W. Xie, Zenodo 24911243 (7 December 2026): stability from cap data; on Ulam's floating body problem, which is another question: arXiv:2611.18381, arXiv:2611.11309 and two public notes of 16–17 December 2026 (`Destopirow/open-math-notes`, `ulam-finite-density-tests` and `ulam-half-density-two-observables`).
- **N128.** Saucedo–Tikhonov, arXiv:2603.21950 and Limani, arXiv:2604.24900: nothing on the logarithmic integral.
- **N135–N137.** Kolomoitsev–Liflyand, arXiv:2004.12236; Liflyand–Podkorytov 2026 (hyperbolic crosses): other sets.
- **N140.** Krachun–Balitskiy on the affine plank conjecture (server hexagonmath.org, 2612.01526v2); U. Erol, Zenodo 25323539 (17 December 2026) on multiple plank coverings: other problems.
- **N143–N145.** Rainer, arXiv:2606.08183 and arXiv:2610.21725 (known); Belotto da Silva–Kiro, arXiv:2610.40265 (known); Bhowmik–Pradhan, arXiv:2606.04524 and arXiv:2606.04530 (new): no estimates of the degree.
- **N146–N148.** A. Uyar, Zenodo 25418342 (19 December 2026): a problem of Eremenko. Koehler–Wu, arXiv:2512.04371 (new): quantitative Denjoy–Carleman theorem and density of polynomials under Carleman's condition; another statement, a possible reference for N148.
- **N150, N151.** L. Wei, arXiv:2611.35593; Poltoratski, arXiv:2608.28801; Bergman, arXiv:2512.07271 and arXiv:2509.21229; Lissy, arXiv:2502.04859 (known). New: Zhao–Wei–Duan, arXiv:2608.15126, and *Universal completeness of exponentials*, arXiv:2609.20805 (17 September 2026): not the question.
- **N152.** None.
- **N155.** Colbrook–Drysdale, arXiv:2610.31546; Gorbachev, arXiv:2607.02669; Ortega-Cerdà–Radchenko–Seip, arXiv:2612.21879 (known). New: H. Wu, Zenodo 24280406; H. Yang, Zenodo 22106774 (26 August 2026: ten certified digits of the Bernstein constant): numerical values only, no conformal map.
- **N157.** The two preprints of Lai (known); D. Goel, Zenodo 25344862 (known). New: Z. Xu, Zenodo 23437592 (endpoint, special symbols); D. Goel, Zenodo 25444070 (20 December 2026: reverse square function estimates for cones); X. Chen, Zenodo 23965051 (4 November 2026: critical local smoothing for convex homogeneous phases); J. Chen, Zenodo 25443721, 25443676, 25443652 (20 December 2026: Bochner–Riesz means and half-waves); 10.83295/ty8r-9mmj (local smoothing, d = 3) and 10.83295/gxu2-2ny8 (Bochner–Riesz, d = 3), both dated 6 October 2026, DOI registered 31 October; F. Temur, 10.13140/RG.2.2.16577.31844 (8 October 2026). None has the characterization for all radial multipliers.
- **N163.** Cassese–Ramos, arXiv:2503.15733; Lysen, arXiv:2509.17600; Bondarenko–Seip, arXiv:2608.13468 (known). New: S. Vaseghi, Zenodo 24399573; Szehr, arXiv:2509.14953; Kayaalp–Szehr, arXiv:2603.16242; a discrete Hardy uncertainty principle, arXiv:2605.03679; J. Martin, Zenodo 23238745 (8 October 2026: spaces of crystalline measures); D. Radchenko, *Fourier uniqueness pairs and interpolation formulas*, European Congress of Mathematics 2026, 975–990 (survey; mentions the theorem of Kulikov–Nazarov–Sodin, nothing on convergence in the Schwartz space).
- **N166, N167.** Abi-Khuzam, arXiv:1909.06634 (known). New: Rada, 10.1007/s12215-026-01523-6; Manhas–Zhao, 10.1007/s40840-025-02026-w; Lin–Lu–Zu, arXiv:2607.04102; Bellavita–Stylogiannis, arXiv:2409.10014; Lorenzo, arXiv:2611.27387; Charpentier–Zarouf, arXiv:2611.17392: other operators, other spaces, or no statement about the diagonals.

## 3. Table

Columns: number of queries on Zenodo (Z), on all DataCite repositories (D), HAL (H), arXiv (A), Crossref posted content (C), web search (W); number of Zenodo records of 2025–2026 that match the key words of the problem and were looked through (R); number of papers citing the source or the closest later papers (Cit). Problems that share a row share the queries.

| Problem | Z / D / H / A / C / W | R | Cit | Result |
|---|---|---|---|---|
| N080 | 5 / 7 / 3 / 5 / 2 / 1 | 105 | 32 | no hit |
| N081 | 6 / 8 / 3 / 5 / 2 / 1 | 68 | 63 | no hit |
| N083 | as N081 | 68 | 63 | no hit |
| N107 | 5 / 7 / 2 / 4 / 2 / 3 | 95 | 17 | Sections 1.1 and 1.2 |
| N120 | 5 / 7 / 2 / 4 / 2 / 1 | 47 | 6 | no hit |
| N123 | 6 / 9 / 3 / 6 / 3 / 1 | 128 | 27 | no hit |
| N124 | as N123, one more web search | 128 | 27 | no hit |
| N128 | 6 / 8 / 2 / 5 / 2 / 1 | 220 | 1 | no hit |
| N135 | 6 / 8 / 3 / 7 / 3 / 2 | 182 | – | no hit |
| N136 | as N135 | 182 | – | no hit |
| N137 | as N135 | 182 | – | no hit |
| N140 | 5 / 7 / 2 / 5 / 2 / 1 | 483 | – | no hit |
| N143 | 5 / 9 / 3 / 6 / 2 / 1 | 38 | 40 | no hit |
| N144 | as N143 | 38 | 40 | no hit |
| N145 | as N143 | 38 | 40 | no hit |
| N146 | 7 / 10 / 3 / 7 / 3 / 1 | 887 | 7 | no hit |
| N147 | as N146 | 887 | 7 | no hit |
| N148 | as N146, another web search | 887 | 7 | no hit |
| N150 | 6 / 8 / 2 / 6 / 2 / 1 | 208 | 42 | no hit |
| N151 | as N150 | 208 | 42 | no hit |
| N152 | 4 / 7 / 2 / 5 / 2 / 1 | 389 | 6 | no hit |
| N155 | 5 / 7 / 3 / 5 / 2 / 1 | 69 | 10 | no hit |
| N157 | 5 / 7 / 2 / 4 / 2 / 1 | 404 | 71 | no hit |
| N163 | 6 / 8 / 3 / 5 / 2 / 2 | 129 | 29 | no hit |
| N166 | 7 / 9 / 2 / 6 / 3 / 2 | 488 | 34 | Section 1.3 (optional) |
| N167 | as N166 | 488 | 34 | no hit |

**For every problem also:** one to four patterns on titles and abstracts of these complete lists: the server hexagonmath.org (6,064 texts, September–December 2026); DOI prefix 10.83295 (734 texts); arXiv postings of 1 November – 21 December 2026 in math.CA, CV, FA, MG, SP (2,662); the 10,342 Zenodo records of one author, most of them removed later; the records since June 2026 of seven further authors with many entries (6,607). Shared by all problems: 20 queries on Crossref posted content, 16 on OSF, 18 on figshare, 18 on public code repositories, 52 title words in the DOI prefix 10.13140 (373 titles).

**Not in any earlier sweep:** N107, N120, N124, N135, N136, N137, N152, N163, N166, N167. For these I also looked at the older literature (citing papers, except for N135–N137; web search).

## 4. Seen on the way, for other problems

- **N112 (fifth Busemann–Petty problem).** The public code repository `Destopirow/open-math-notes` (section "Convex geometry and intersection bodies") has eight notes of 16–18 December 2026. Unrefereed, automated assistance disclosed, with written proofs. I read the first one once, without checking every estimate; of the others only the statements.
  - `busemann-petty-fifth-four-dimensional-rotational` (16 December, 14:52 UTC): in ℝ⁴ a strictly convex C² body of revolution that solves the equation is an ellipsoid. We have this without smoothness since 10 December, 15:34 UTC. So this is a special case, dated six days later.
  - `busemann-petty-fifth-polar-regularity`, `…-dimension-three-regularity` (16 December, 20:01 and 21:27 UTC): a solution with C^{1,1} radial function is smooth with positive curvatures, for every n ≥ 3. Not on our sheet.
  - `…-brunn-local-patch`, `…-single-exceptional-equator`, `…-contact-orders` (16 December): local curvature conditions that imply C^{1,1}; a relation between the orders of contact at pole and equator.
  - `…-split-gauge` (17 December): if K = {g_A(x)^p + g_B(y)^p ≤ 1} with arbitrary origin-symmetric convex bodies A, B in orthogonal subspaces, then p = 2 and A, B are ellipsoids. Not contained in our result on O(p)×O(q)-invariant bodies.
  - `bp5-complex-polarity-rigidity` (18 December): a solution whose section function is a finite sum of spherical harmonics is a ball.
  - *Action:* one paragraph on sheet N112 after a check of the proofs.
- **N109, N110.** Z. He, *What maximal section perimeters fail to determine*, Zenodo 24913750 (7 December 2026, record removed): bodies in ℝ³ other than balls whose maximal section perimeters are constant. The sheets ask for maximal section areas.
- **N112.** F. de Melo, Zenodo 24842078 (5 December 2026): L² stability near the ball.
- **N118.** L. Eriksson, Zenodo 25249203 (15 December 2026): inclusions between classes of k-intersection bodies; not the volume inequality.
- **N188–N190**: 10.83295/svyc-4bc5, 10.83295/raq8-webh. **N108**: 10.83295/4kne-g5h3, 10.83295/gjst-u3bk. **N193**: 10.83295/zq3p-fmpe, 10.83295/uj5s-f2rq. **N159, N219**: 10.83295/ty8r-9mmj, 10.83295/gxu2-2ny8. Abstracts only.

## 5. Limits

- **Zenodo.** The first pass (22 December, 01:11–01:31) used the site itself. All its queries were repeated through DataCite, which also lists removed records; the lists in column R are complete for January 2025 – 22 December 2026 and contain nothing that changes the first result. For N163 a broader query (1,765 records, 800 read) gave nothing more.
- **Citing papers** come from one citation index. It did not answer for the sources of N135–N137 and N140.
- **The site behind the prefix 10.13140** refuses this network; only its registered titles were searched.
- Searches read titles and abstracts. A text was opened only where Sections 1, 2 or 4 say so. A result under an unusual name could be missed.
