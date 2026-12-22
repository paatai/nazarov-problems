Curated by Paata Ivanisvili

# Second audit of `paper/cantor-sums` (draft 1, 15 pages)

"Sums and convolutions of two central Cantor sets" (problems N189 and N190). Audited file: `main.tex`, md5 `c015bbebf2055ccc022d49762b960eaf` (`main.pdf`, md5 `8f78323500303b1b0e6be4c9e0a75033`), unchanged at the end of the audit. 22 December 2026, 05:51–06:20 PT. I read every line of the text and of both programs. I did not open the report or the files of the other paper audit.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6.**

All statements are correct and all proofs are complete, also those that only one reader had checked before. The computer-assisted Proposition 4.2 was confirmed for Q₀ and for the whole rectangle Q₁ with a program of my own. The findings concern credit (1, 2), a sentence that is much weaker than what is obvious (3), and wording (4–6).

`code_audit2/fixes.diff` contains all fixes (13 replacements; tested: `patch -p1` applies, three runs of pdflatex, no warnings, 16 pages, md5 of the result `539b69d3e08b2783b14ea55312d341ca`).

## 2. Statements that only one reader had checked (STATUS.md)

| Statement | Verdict | What I checked |
|---|---|---|
| **Proposition 4.2 for Q₁** | proof complete and correct | own program with exact integers: a set with property (P) for the whole rectangle, 19 094 intervals, shortest longest interval 0.20044561, \|c\| ≤ 0.99979462 over μ = 1; the same numbers as in the paper. The paper's program, rerun, gives its printed output (both tests). In addition 12 000 exact tests at random points and corners, no failure |
| **Remark 4.3** | proof complete and correct | \|z²−3z−2\|² = 18+6cos t−8cos²t ≥ 4; n+1 zeros of P_n inside, one outside, none on the circle; irreducibility from P_n(0) = 1; P_6(1/0.28079) = −0.45…; 1/θ = 0.2807764…, 1/ρ = 0.3760858…, 1/θ_6 = 0.2807857… lie in the intervals of Q₁; product of the thicknesses at most 0.9721; irrational quotient of the logarithms from the degrees 2, n+2 ≥ 8 and 3 |
| **Remark 2.5** (bound c·min(1,\|λ\|)) | proof complete and correct | f_i(λ) ≥ f_i(bⁿλ) and f_i(λ) ≥ a^m f_i(a^{−m}λ) from (2.2); a^m > aλ; case λ < 0 by symmetry |
| **Remark 5.2** (a* transcendental) | proof complete and correct | start 0.02+10·2^{−9} ≤ 0.04; additional error 2^{−4j−9}, divided by \|I_{j+1}\|: (20/512)·8^{−j}; sum below 1 |
| **Remark 6.2** (λ* transcendental) | proof complete and correct | at most two intervals are lost; mean over the rest ≤ M_n(1+2/(K−2)) ≤ M_n+2^{−n−3} for K ≥ 2+2^{n+4}(M_0+1); Σ4·2^{−n−3} = 1 |

## 3. The other proofs

| Statement | Verdict | Remarks |
|---|---|---|
| Lemma 2.1, Proposition 2.2 | correct | only one-sided inequalities are used; compact K, Baire in ℝ∖{0}; zero in [1,1/b] |
| Lemma 2.3 | correct | symmetry, scaling with C = 1/a (2 < 1/a for f₃), semicontinuity of all three functions, zeros of f₃ |
| Lemma 2.4 | correct | countable group, Kolmogorov's law |
| Theorem 1, Corollaries 2 and 3, Remarks 2.6, 2.7 | correct | last sentence of Theorem 1 from Shmerkin–Solomyak, Theorem D(i), whose hypotheses hold; no circle between Corollary 3 and Theorem 4 |
| Lemmas 3.1–3.3 | correct | partial fractions, Λ(θ) recomputed for all numbers that occur |
| Theorem 4(i) | correct | (3.1), (3.2), nested intervals, density argument; tested at three resonances for ((3+√13)/2, 2+√5) |
| Theorem 4(ii) | correct | the case distinction keeps (3.3); ρ < (1−2a)/a ≤ b/(1−2b) |
| Corollary 5, Remarks 3.4–3.6 | correct | all numerical values recomputed |
| Lemma 4.1, Theorem 6 | correct | n and m both tend to infinity; 751 is prime; 353721/360884 |
| Section 5.2–5.4, Theorem 7, Remark 5.1 | correct | (5.2) with 2β²−3β−1 ≥ 0 for β ≥ 2; m_0, m_1 ≤ 5^k (for k = 1 because m_1 is an integer ≤ 5.21); entropy bound; (5.4); the factor 2·0.7⁴ < ½ in the bisection; M ≤ 722 (exact bound 722.34) |
| Lemma 6.1, Theorem 8 | correct | constants 2r and C_0 = 16pqΛ_1/δ_0; (6.1); the choice of ℓ gives a variation below 1 |
| Section 7.1, Proposition 7.1 | correct | weak convergence to Lebesgue measure on ℝ/ℤ; c_p > 0 since p ≥ 3 |

Definitions: E in (5.1) is the set in the proof of [Sh, Theorem 1.3], with the sets G_ℓ of [Sh, Proposition 2.2].

## 4. Findings (all MINOR)

**1. Credit: a question of Hochman, and two recent preprints (Sections 1.3 and 7.2).** M. Hochman, ICM 2018, Problem 4.10, asked whether π_V(Y_a×Y_b) has positive Lebesgue measure for all V not parallel to the axes, if Y_a, Y_b are closed and invariant under multiplication by a and by b modulo 1, a and b are multiplicatively independent, and dim Y_a×Y_b > 1. The sets C_{1/p}, C_{1/q} are of this kind, so the null scalings for (1/3,1/4) give a negative answer. The anonymous preprint [An], which the paper cites, says this and credits Branch; the paper does not mention it. Insert after "both texts are unrefereed preprints of December 2026." three sentences on Hochman's question and one on Y. Miwa, arXiv:2609.03400 (September 2026), who uses a related obstruction modulo 1, with the same condition d/(p−1)+e/(q−1) < 1, for radial projections. In item (4) of Section 7.2 add that for equal bases closed forms are known: K. Jiang and L. Xi, arXiv:2612.30267 (18 December 2026), Theorem 1.2, give an L² density of ν^λ_{1/3,1/3} for every algebraic irrational λ. (Texts and entries [Ho], [Mi], [JX] in `fixes.diff`.)

**2. Credit: Pourbarat (Sections 1.3 and 4.1).** The orbit argument is credited to an unrefereed preprint only. In that preprint, after Theorem 1, the author says that the case of homogeneous Cantor sets is in his paper *On the sum of two homogeneous Cantor sets*, Discrete Contin. Dyn. Syst. 45 (2025), no. 6, 1745–1766.
- Old: `to all points of a dense orbit. For the property`
- New: `to all points of a dense orbit. (For homogeneous Cantor sets, such as $C_a$ and $C_b$, he refers to his earlier paper \cite{Pou6}.) For the property`

The first statement of Lemma 4.1 is known as well: a point t belongs to K−sK′ if and only if (s,t) has a relatively compact sequence of images under these maps ([Po4, Section 1], where [Po5] is given as the source). Add one sentence with this credit after "for which every point has to be mapped into the interior."

**3. The scalings (2/3)·4^m·3^{−k} (Section 7.2(1), Remark 2.5).** The paper says that by an identity in the web article [We] these scalings are all null scalings or none of them is. This holds for every pair (a,b), every λ and all integer exponents, and it follows at once from (2.2) and
D(aλ) = aD(λ) ∪ (aD(λ)+1−a), D(λ/b) = D(λ) ∪ (D(λ)+(1/b−1)λ).
Add this to Remark 2.5 (text in `fixes.diff`) and write in Section 7.2: `For $(\frac13,\frac14)$ it is not known either whether $\lambda=\frac23$ is a null scaling, that is, whether the set of all sums $\sum_{j\ge1}(\omega_j3^{-j}+\omega_j'4^{-j})$ with $\omega_j,\omega_j'\in\{0,1\}$ is a null set. By Remark~\ref{r:quant} the scalings $\frac23\,4^m3^k$, $k,m\in\Z$, are all null scalings or none of them is; for $k\le0\le m$ see also the identity in \cite[Theorem~3.7(ii)]{Web}.`

**4. What is open for (Q2) (Section 7.2(1)).** "Questions (Q1) and (Q2) for pairs with a,b ∈ E. This includes all pairs of reciprocals of Pisot numbers" is not correct for (Q2): for the pairs of Theorem 4(ii) and of Remark 4.3 the answer is known.
- New: `\item \emph{Question \textup{(Q1)} for all pairs with $a,b\in E$, and question \textup{(Q2)} for those of them for which it is not known that $C_a+C_b$ contains an interval.} All pairs of reciprocals of Pisot numbers belong to $E\times E$. The answers are not known for $(\frac13,\frac14)$.`

**5. Definition of stable intersection (Section 1.2).** "Sufficiently close" needs a topology. In the C¹ topology no pair of regular Cantor sets has stable intersection (Moreira, arXiv:0901.3131, Theorem 1); the theorem of Moreira and Yoccoz is about the C^{1+ε} topology. Corollary 3 is true in both.
- New end of the sentence: `that are sufficiently close to $K$ and $K'$, respectively, in the $C^{1+\eps}$ topology; for the definitions see \cite{MY}.`

**6. Digits (Section 7.1, after Proposition 7.1).** The numbers p(q−1)pⁿ/((p−1)q) need not be integers, and "a positive proportion of the digits" is then not defined. New: `of the base-$q$ digits of the integer parts of the numbers`.

## 5. Citations

- Read in the sources; statement, hypotheses and number are correct: [NPS] (quotation in Section 1.1 exact; Theorems 1.1 and 4.1, Lemma 4.2, Section 5, the remark on [SeS] in Section 1), [Sh] (Theorem 1.3 with its proof, Propositions 2.2 and 2.3, Lemma 2.1, remark on explicit elements), [ShS] (Theorems D(i),(ii) and E), [Er] (Theorem 2.13), [PS], [Po1] (Theorem 2, Proposition 3; 1.0321^{−40}, 1.0321^{−31}, 0.98006), [Po3], [Po4], [SV] (Theorem 10, Remark 2; it also confirms Proposition 8.1 of [PSS] and the credit to Lindenstrauss), [Ng] (Theorem 1.6), [Ru] (Proposition 4), [Ta], [GLW], [Ts] (Erdős problem 125), [We] (Theorems 3.1, 3.5, 3.7), [An] (Theorem 3.2), [Le].
- [Po2, Theorem 2] was read in the earlier version arXiv:1306.5880v10: part II is the statement that the paper quotes. [MO, Theorem D] was not accessible, but the statement is easy to verify: if τ(C_a)τ(C_b) < 1, there are m, n with v/u ∈ (b/(1−2b), (1−2a)/a) for u = a^m, v = λbⁿ, and then the open interval between u+v and min(u(1−a)/a, v(1−b)/b) is a gap of C_a+λC_b.
- Not accessible: [Po5] (its abstract agrees with the text), the 2025 paper in finding 2, [Br] (quoted through [An]), [As], [Sa], [Sc], [St], [So] (review read).
- Bibliographic data of all journal papers compared with Crossref or zbMATH: correct. No entry is uncited or missing.

## 6. Novelty

Searches on 22 December 2026 in arXiv, Crossref, zbMATH, HAL, DataCite and Zenodo, and the index of the World Research State: sums and differences of (central, middle, homogeneous) Cantor sets, null or exceptional scalings, zero–one laws for projections, stable intersection, computable parameters. I found no statement of Theorem 1, no result on null scalings for Pisot numbers that are not integers, and no explicit pair as in Theorem 6. The careful wording of the paper ("new as far as we know", "combines two known arguments") is right.

## 7. Comparison with the sheets, and house style

The paper claims nothing beyond the sheets N189 and N190 except the statements in Section 2 above, all of which have complete proofs in the paper. Author line and pdfauthor are correct, the disclosure sentence is there once, no forbidden names, no e-mail addresses, no internal words. The abstract has 1724 characters. My compilation of draft 1 has no warnings and gives the same text as `main.pdf`.

## 8. Own computations (`code_audit2/`)

| file | content |
|---|---|
| `check_return_set.py/.txt` | Proposition 4.2 for Q₀ and Q₁: greatest set with property (P) by a work list, exact integers; 2 × 12 000 exact random tests; expansions of 2 × 40 points with 60 maps |
| `check_lemmas.py/.txt` | Λ(θ) by partial fractions; t_kD(λ) modulo 1 at resonances; the numbers of Remark 4.3; constants and (5.2) of Section 5; Lemma 6.1; the ratios in finding 3 |

Everything agrees with the paper.
