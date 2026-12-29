Curated by Paata Ivanisvili

# Check of a proof that answers N189 and part (a) of N190 for the pairs (1/3, 1/4), (1/3, 1/5), (1/3, 1/6)

Reader: literature searcher of 29 December 2026 (one automated reader). Reading finished 11:45 PT.

**Text.** Silas Hokanson, *Sums of missing-digit Cantor sets in independent bases at algebraic ratios*, public repository `shok-ing/maths-2026`, folder `papers/cantor-two-bases`, commit c0dc6d1b50, 23 December 2026, 02:07 UTC (22 December, 18:07 PT). 34 pages; read in the LaTeX source. Unrefereed. The author writes that the proofs were developed by automated tools under his direction, that he has "little to no understanding of the details of the proofs", and that no human has checked them.
**Second text of the same author and commit** (statements read only): *Sums of digit series in several independent bases at the dimension threshold*, `papers/cantor-several-bases`: any number of pairwise independent integer bases, arbitrary real digit sets, sums that need not have an algebraic scaling if the digits are suitable.

## 1. What is claimed, and what it answers

**Theorem 1.1 (iv), (v).** Let a, b ≥ 2 be multiplicatively independent integers, D ⊂ {0,…,a−1}, E ⊂ {0,…,b−1} digit sets with at least two elements, p and p′ positive probability vectors on them, X = Σ d_j a^{−j}, Y = Σ e_j b^{−j} with independent digits, and λ ≠ 0 a real **algebraic** number.
- (iv) If 1 ≤ q ≤ 2 and H_q(p)/log a + H_q(p′)/log b > 1, then the law of X + λY has a density in L^r for some r > q.
- (v) If log|D|/log a + log|E|/log b > 1, then K_D + λK_E has positive Lebesgue measure.

**Corollary 1.3.** For m = 4, 5, 6 and every real algebraic λ ≠ 0 the set C_{1/3} + λC_{1/m} has positive measure, and the natural measure on it has a density in L².

Checked: C_{1/m} is K_{{0,m−1}} in base m; d_{1/3} + d_{1/m} = 1.1309, 1.0616, 1.0178 for m = 4, 5, 6 and 0.9871 for m = 7; d_{1/4} + d_{1/5} = 0.93. So these are all pairs of reciprocal integers ≥ 3 with d_a + d_b > 1 and an irrational ratio of logarithms.

| Our sheet | Question | Answer from this text |
|---|---|---|
| N189 | "It is still possible that μ_a ∗ μ_b is absolutely continuous whenever d_a + d_b > 1 and log b/log a ∉ ℚ" | **yes for (1/3, 1/4), (1/3, 1/5), (1/3, 1/6)**, with a density in L². The question for all pairs stays open |
| N190(a) | "whether C_a + C_b has positive Lebesgue measure whenever d_a + d_b > 1 and log b/log a ∉ ℚ" | **yes for the same three pairs**. Other pairs a, b ∈ E below the thickness line stay open |
| N190(b) | null sets C_a + λC_b for Pisot numbers | nothing new: his remark (a dense G_δ set of λ for 3 and 4) is the integer case, known since J. Branch, 1 December 2026. Our Theorem B (pairs that are not both integers) was recorded on 21 December, 17:06 PT (commit 1e28e46d8), before his text, and does not overlap with it |

Sentences on our sheets that are out of date if the proof is right:
- N189, "What remains open": "for example (1/4, 1/3)"; "Among the pairs (a, b) of the question that are given in closed form we know of none …"; "For the pairs in Theorem B we know of no λ in closed form …" (now every algebraic λ ≠ 0).
- N190, "What remains open": "The answer is not known for a = 1/4, b = 1/3, the example of the source"; "nor for any of the pairs with d_a + d_b > 1 in Theorem B(i)" (that part of the theorem contains the three integer pairs, which are settled now, and pairs that are not both integers, which stay open).
- N190, "Previous results", the scalings (2/3)·4^m·3^{−k}: "It is not known which of the two is true" (now: positive measure for all of them). The same for Leb(C₃ + C₄) > 0 and for the question of Hochman in the case of these digit sets.
- N190, subsection C: "we know of no λ in closed form with Leb(C_{1/p} + λC_{1/q}) > 0".
- Index entries N189 and N190 (`problems.yaml`) and `paper/cantor-sums`: the same sentences.

Neither the author nor his archive is cited in this repository so far.

## 2. The proof, step by step

Notation: A = a^L, B = b^L for a long block length L, θ = log A/log B, F_{d,n,t} a finite product of periodic masks (n factors in base A, about θn in base B, offset d, tilt t), P_{d,n,t} the logarithm of the sum of F_{d,n,t} over the integers of modulus at most A^n.

| Step | Content | Result of the reading |
|---|---|---|
| Section 2 | necessity (i)–(iii) | correct; not needed for our questions |
| Sections 3, 4 | Matveev's bound for γ·A^d·B^{−e} − 1 (Lemma 3.3); near-coincidences of two geometric progressions, counted with the interval result of Evertse and Ferretti | correct. Both quotations were compared with the sources: Evertse–Ferretti, Ann. of Math. 177 (2013) = arXiv:1008.2340, Theorem 1.2 with (1.3), (1.5)–(1.7): same constants, same form of the exceptional space. Matveev's bound as in Ddamulira–Gómez–Luca, arXiv:1707.07519v2, Theorem 2: same |
| Section 5 | coding lemma: an integer frequency is determined by a short header and rounded readings at a few places | correct |
| Section 6 | masks after conditioning on a label for each block (the last digit of every block stays free), Fourier majorant with exponent p_* < 2, comparison of sums and integrals, pressure step, **local bound** (Proposition 6.8) P_{d,n,s/2} ≤ Γ(n) + C log(2+d) + H₀ with Γ(n) = exp(C(log n)^{1/30}) and an exponential moment for H₀ | correct, given the initial moment (Section 8) |
| Section 7 | **transport** (Proposition 7.1): from the local bound to sup_n P_{0,n,s} ≤ C + (1+δ)H₀. Contact point of a convex function; restricted law; rounded states and corrections; K = e^{(log W)^4} independent copies and their sum; summaries, records, kept stages; at a kept stage the states near it are a function of the earlier states, the boundary reports and the corrections in a later window, because otherwise λ·p/q·A^h·B^{−k(h)} would be too close to 1 for Matveev's bound; growth over (log W)^{13} scales against a range (log W)^4 | correct; every inequality was followed. This is the only place where λ must be algebraic (the height of λp/q must be O(r)) |
| Section 8 | **initial moment** (Proposition 8.1) E exp(χP_{d,n,0}) ≤ e^{o(n)}, χ = 1 − 1/Q, from H_Q(p)/log a + H_Q(p′)/log b > 1: bound for the mass of an interval given the labels; average over the slope λB^y, y ∈ [0,1]; subadditivity along the rotation by θ and Weyl's theorem, uniformly in y | correct; the exponent e_L = χ(δ_Q − 1) − O(log L/L) recomputed |
| Section 9 | conclusion: ∫|σ̂_ω|^{p_*} has a moment of every order η < χ, Hausdorff–Young, interpolation with exponent 1 − 1/r < χ, mean over the labels; (v) from (iv) with q = 1 and uniform digits | correct |
| Section 10 | order of the constants | consistent: no constant depends on the environment, on H₀, d or n |

**Result: no gap found.** One reader, one complete reading; this was not a check by an independent reconstruction. The step with the most parameters is Section 7.

## 3. Numerical test (not a proof)

I(T) = ∫_{|ξ|≤T} |μ̂_{1/3}(ξ)|²|μ̂_{1/m}(ξ)|² dξ, midpoint rule with step 1/8, T = 3^k up to 4.8·10⁶:

| m | d_a + d_b | I(3⁸) | I(3¹⁰) | I(3¹²) | I(3¹⁴) |
|---|---|---|---|---|---|
| 4 | 1.1309 | 0.910 | 0.949 | 1.012 | 1.019 |
| 5 | 1.0616 | 1.052 | 1.166 | 1.236 | 1.301 |
| 6 | 1.0178 | 1.119 | 1.316 | 1.415 | 1.584 |
| 7 | 0.9871 | 1.367 | 1.566 | 1.715 | 1.954 |

For m = 4 the growth has nearly stopped. For m = 5, 6 the expected decay per factor 3 is only 0.935 and 0.981, so nothing can be read off. The numbers do not contradict the claim. Since 1 = ∫f ≤ ‖f‖₂·Leb^{1/2} for the density f, the measure of C_{1/3} + C_{1/m} is at least 1/I(∞); so if the part of the integral beyond 5·10⁶ is small for m = 4, the measure of C_{1/3} + C_{1/4} ⊂ [0, 2] is at least about 0.95.

## 4. Is there anything on other bases? (13:30 PT)

An extension of the method to reciprocals of algebraic integers is being written in this project (`hokanson_second_reading/extension_algebraic_integers.md`). For its priority I looked for texts on sums of two digit series, or two Cantor sets, whose bases are not integers:

- all abstracts of arXiv (created or renewed since 1 November), Hexagon and DataCite (20 to 29 December) with one of the words Pisot, algebraic integer, independent bases, multiplicatively independent, two bases, together with Cantor, convolution, self-similar, absolutely continuous, Bernoulli convolution or fractal: 17 texts, none on this question;
- the archives of authors who work on neighbouring questions: S. Hokanson (66 papers; *Sums of digit series in several independent bases* has integer bases only, *Sharp L^s densities for algebraic digit series* and *Rényi dimensions of self-similar measures with overlaps* have one algebraic ratio or its powers), E. Cohen (`EladCohen08/bernoulli-convolutions`, seven manuscripts, 18 December: one algebraic ratio), S. Kittle and C. Kogler (`ckkogler`, one ratio; Furstenberg measures), Banthia, Gounder and Schmidt (one ratio);
- several web searches and the citation lists of Nazarov–Peres–Shmerkin and Peres–Shmerkin in three indexes.

Nothing was found that treats λ = 1, or any given λ, for two different bases that are not integers. Known for Pisot numbers 1/a, 1/b: the Fourier transform of μ_a*(μ_b∘S_λ^{−1}) tends to 0 for algebraic λ ≠ 0 (Nguyen, arXiv:2604.18875; a rate by T. A. Salem, DOI 10.5281/zenodo.24685731), both already on the sheet.
