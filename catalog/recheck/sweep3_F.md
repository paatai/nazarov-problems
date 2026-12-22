Curated by Paata Ivanisvili

# Third literature sweep, batch F (N132 N133 N134 N138 N139 N141 N142 N149 N156 N159 N160 N161 N162 N165 N186 N189 N190 N191 N193 N207 N210 N213 N214 N215 N219 N223 N225 N230 N233 N234 N235)

First version, 22 December 2026, 01:50 PT. Work in progress: some searches are still running (marked in Section 4).

**Result so far.** Nobody has a complete solution of any of the 31 questions. No status changes. Three preprints that the project did not know give partial information on N189 and N190 and deserve a line on these sheets (Section 1).

**Caution.** Identifiers "Hexagon 2612.0xxxx" belong to the server hexagonmath.org and "aiXiv 2612.0xxxx" to the server aixiv.online; the arXiv papers with the same numbers are unrelated.

## 1. Hits that change something (credit lines only)

**1.1. N189 (and N190): an effective rate for the Fourier decay at algebraic λ.**
- *Reference.* T. A. Salem, *An effective rate in Salem's third problem*, Zenodo record 24685731, doi:10.5281/zenodo.24685731, public since 30 November 2026, 5 pages.
- *What is proved.* Let θ₁, θ₂ > 1 be multiplicatively independent Pisot numbers and let a, b > 0 be real algebraic numbers. With G_θ(v) = ∏_{n≥0} cos(πvθ^{−n}) one has |G_{θ₁}(au)·G_{θ₂}(bu)| ≤ exp(−c·log log u / log log log u) for all u ≥ u₀, with computable c > 0 and u₀ (Theorem 1).
- *Translation.* The absolute value of the Fourier transform of μ_a at ξ is |G_{1/a}((1−a)ξ)|. So if 1/a, 1/b are Pisot numbers, log b/log a ∉ ℚ and λ ≠ 0 is algebraic (in particular λ = 1), then the Fourier transform of μ_a∗(μ_b∘S_λ^{−1}) is O(exp(−c log log|ξ| / log log log|ξ|)).
- *Relation to the sheet.* The sheet N189 has the qualitative statements of Senge and Straus (λ = 1) and of Nguyen, arXiv:2604.18875 (algebraic λ). The rate is new. It is far too weak for absolute continuity; it does not answer the question.
- *Completeness.* Complete human-readable proof (good windows of the two digit expansions, a height bound, Matveev's theorem on linear forms in logarithms). I read it once in full and found no error. Not refereed; automated assistance disclosed by the author.
- *Action.* Credit line on sheet N189, next to the item on algebraic λ; optional on N190.

**1.2. N189, N190: a quantitative form of the dimension theorem for integer bases; near-linear counting for the discrete version.**
- *References.* Y. Yu, *Erdős Problem #125: quantitative moment and counting bounds for a ternary–quaternary sumset*, Zenodo record 24701353, and *An explicit near-linear counting bound for Erdős Problem #125*, Zenodo record 24704535, both public since 1 December 2026, about 5 pages each.
- *What is proved.* (i) (24704535, Theorem 1) Let b, c ≥ 2 be multiplicatively independent integers and D ⊂ {0,…,b−1}, F ⊂ {0,…,c−1} digit sets containing 0 with log_b|D| + log_c|F| > 1. If a, a′ are uniform on the integers with m digits from D in base b and v, v′ uniform on the integers with ⌊m log_c b⌋ digits from F in base c, all independent, then P(a+v = a′+v′) ≤ b^{−m} exp(Cm/log m) for large m. (ii) For the sets A, B of sums of distinct powers of 3 and of 4: #((A+B)∩[0,N)) ≥ N·exp(−C log N/log log N). (iii) (24701353) For the bases 3 and 4 the same loss for the p-th moments of the representation counts, 2 ≤ p < 2/(2−log₃2−log₄2) ≈ 2.30.
- *Relation to the sheets.* (i) is a quantitative version, with an explicit rate, of the theorem of Nazarov, Peres and Shmerkin that ν^λ has correlation dimension 1, for a = 1/b, a′ = 1/c with integers b, c. (ii) is the discrete form of N190(a) for (1/3, 1/4). Positive density, and hence Leb(C_{1/3}+C_{1/4}) > 0, stays open; the notes say so.
- *Completeness.* Complete human-readable proofs. I read (i) and (ii) in full (Baker–Wüstholz theorem, discrepancy of the rotation, an averaged collision estimate for one block, iteration over blocks) and found no error; (iii) I only skimmed. Not refereed; the notes state that they were produced by an automated pipeline and had no human review.
- *Action.* Credit line on N190 (where the numbers #(A_k+B_m) are used) and on N189.

## 2. Near misses (opened or read in abstract; no action needed unless stated)

- **N193.** M. Bowen, A. Máthé, O. Pikhurko, *Local independent sets and colourings of triangle-free graphs*, Hexagon 2610.00677v1 (31 October 2026, 29 pp., draft with automated assistance): measurable colourings with (1+ε)D/ln D colours of triangle-free graphs of maximal degree D, for large D. For the tree T_d this is the asymptotic value that the sheet already has (Bernshteyn; Rahman–Virág). Chan Tin Ping, Hexagon 2612.04811v1 (20 December 2026): the chromatic number of random d-regular graphs for every large fixed d; no information on T_d beyond the known asymptotics. J. A. Noel, Hexagon 2612.02533 and 2612.02531: four colours for planar percolation maps; other graphs.
- **N141, N142.** D. Krachun, A. Balitskiy, *Bang's conjecture is true*, Hexagon 2612.01526v2 (13 December 2026, 12 pp.): the affine plank conjecture. Our core question concerns ℓ²-type conditions on symmetric bodies, where the plank theorem has been known since Ball; no consequence found. Also: Bakaev–Polyanskii arXiv:2607.27483 and 2611.00379, Ambrus et al. arXiv:2610.18770, M. Lucius, Zenodo 21628557 and 21895464 (planks for a triangle).
- **N189–N191.** S. Kittle, C. Kogler, arXiv:2610.10511 (exact overlaps conjecture on the line); A. Hu, Hexagon 2612.02957v1 (exact overlaps in ℝ^d); classification of singular Bernoulli convolutions (release collection of manuscripts without named human authors, 3 October 2026); G. Cheng et al., arXiv:2612.33422 (rational Bernoulli convolutions). None treats a convolution of two Cantor measures or a sum of two Cantor sets with different ratios.
- **N219, N159, N160.** The only open case is d = 3 without loss. All new texts either have an arbitrarily small loss for d = 3 or concern other operators: the release collection (24 September and 25 October 2026), B. An, W. Li, H. Wang, arXiv:2610.27004 (endpoint for the *maximal* function of the half-wave propagator), F. Temur, arXiv:2610.12681 (square function for the cone in ℝ⁴), J. Chen, Zenodo 25443653, X. Lai, S. Liu, Hexagon 2612.04362v3 (planar maximal means). Two GitHub repositories that announce "extensions" of local smoothing (October 2026) prove no better exponent, by their own abstract.
- **N156.** H. Wu, Zenodo 24280406 (already on the sheet, with the concept DOI 24280405), and H. Yang's certified digits (already on the sheet). A data repository of December 2026 with certified brackets for finite n contains no formula.
- **N230.** V. Bonfioli, Zenodo 24345081 (version 6, 18 November 2026): a prime p is the number of congruent *triangles* tiling some triangle if and only if p = 3 or p ≢ 3 mod 4. Triangular tiles only; the author is already on the sheet. T. Colthurst, arXiv:2612.29651 (no planar 2-reptile is a 3-reptile). G. Barria, Hexagon 2610.00015 (equilateral triangle, at most five lattice trapezoids, not congruent).
- **N233.** M. Lewko, Hexagon 2612.04943v1 (20 December 2026, 46 pp.): O(s log N) random rows of the discrete Fourier matrix suffice for restricted isometry of order s; W. Burstein, A. Iosevich, B. Krause, arXiv:2609.22568. By duality these control only very small sets E, not arbitrary sets of positive measure.
- **N234.** J. McBee, *Sharp leverage bounds for sparse Fourier sums*, Hexagon 2612.01750 (13 December 2026): an L² bound of order s for the integrated leverage score of sums of s exponentials. It gives no inequality on sets of small measure with a factor e^{−B(|E|)n}, B(0+) = 0.
- **N213, N207.** S. Li, *Enflo type, Hamming cubes and edge Markov type*, Hexagon 2612.04590; Z. Fang et al., arXiv:2611.24382 and 2612.05384 (Enflo type). No statement on heat smoothing for tails or on the constants c_p, T_p with 1 < p < 4/3. The L¹ constant (Han–Wang; Tomar) is on the sheets.
- **N162.** P.-A. Hofmann, M. Hecht, arXiv:2610.40177 (Leja grids from conformal images of the disc) and D. V. Toan et al., arXiv:2612.12279 (Newton interpolation on the circle) are known to the project.
- **N186.** H. Ma, W. Zhang, Zenodo 24663756; R. Barritz, Zenodo 23744049; S. Vaseghi, Zenodo 24015702: other questions on Bernoulli factories (Bernstein coefficients, number of states); no moment criterion.
- **N165.** X. Xu, Zenodo 25499189 (inviscid equation; known to the project). J. S. Penman, Zenodo 18405432 and 18405794 (January 2026): no bound for the gradient.
- **N235.** M. Dai, X. Yang, arXiv:2612.22930, T. Kim, arXiv:2611.32870 (known); J. Chen, Zenodo 25439379 (energy loss for the dyadic model on a tree): other coefficients.
- **N161.** J. Liang, Zenodo 22988607 (spectral sets of finite measure on the line); D. Goel, Hexagon 2612.00652v4 (tilings at level zero): different questions.

## 3. Table

To be completed in the final version.

## 4. Sources

Zenodo (own API), DataCite (covers Zenodo, figshare, OSF, university repositories and arXiv), HAL (all 12,417 mathematical deposits from March to December 2026, searched locally), arXiv (queries since 1 September 2026; all postings of November and December 2026 in twelve categories, searched locally), Hexagon (whole catalogue of 7,795 works, searched locally), the aiXiv corpus (17,819 entries from all servers) and its problem tracker, Crossref posted content (SSRN, Preprints.org, Research Square, Authorea, Cambridge Open Engage), OSF, figshare, GitHub, the Stack Exchange sites, web search. Control: the Zenodo record 25449018 was found by the DataCite search. Not available: OpenAlex and Semantic Scholar (daily limit), viXra (refuses scripts).
