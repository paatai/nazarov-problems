Curated by Paata Ivanisvili

# Paper audit 1 — paper/cantor-sums, draft 1 ("Sums and convolutions of two central Cantor sets")

Audited file: `main.tex`, md5 c015bbebf2055ccc022d49762b960eaf (unchanged at the end of the audit); `main.pdf`, md5 8f78323500303b1b0e6be4c9e0a75033. Started 22 December 2026, 05:51 PT. First version 06:28 PT.
Read besides the paper: `STATUS.md`, `/tmp/coord/RULES_PAPERAUDIT4.md`, the two rule files that it names, the sheets N189 and N190. The files of the other auditor were not opened.
Disclosure: I wrote the blind reconstruction of the zero–one law (`targets/cantor-sums-pisot-2/blind_reconstruction_A.md`). Section 2 of the paper proves it in another way, with one-sided inequalities and without the invariance under a^{−1} and b^{−1}; I checked this proof from the beginning.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 6. All theorems, propositions, lemmas and remarks are correct as stated, and all proofs are complete. The fixes concern credit, two references, and one hint in a remark. The exact replacements are in `code_audit1/fixes.diff` (tested, Section 6).

| No. | Place | Issue | Fix |
|---|---|---|---|
| M1 | Section 1.3, "Null scalings for integers" | The null scalings for (1/3,1/4), (1/3,1/5), (1/3,1/6) answer a question of Hochman (ICM 2018 survey, Problem 4.10) in the negative: C_{1/p} is closed and invariant under multiplication by p modulo 1. The preprint [An] says this, and the web article [We] refers to the same question. The paper does not mention it. | one sentence and a reference [Ho]; I checked the problem in the author's version of the survey |
| M2 | Section 7.1, first paragraph | "Corollary 3 excludes return sets with interior points" is the wrong reference. Corollary 3 is about stable intersection. Return sets with interior points are excluded by Lemma 4.1, and only for log b/log a ∉ ℚ. | "By Lemma 4.1, such a pair with log b/log a ∉ ℚ has no return set with interior points." |
| M3 | Section 7.2, item (1) | That the scalings (2/3)·4^m·3^{−k} are all null scalings or none of them is does not need the identity in [We, Theorem 3.7(ii)]. For every pair, D(λ) is a union of two translates of D(bλ), and also of two translates of aD(λ/a). So λ, bλ and λ/a are null scalings together. This gives the statement for all k, m ∈ ℤ, not only k, m ≥ 0. | the short argument; [We] stays as a "see also" |
| M4 | Remark 3.6 (other digits) | The hint in brackets is not quite right. If min D_i ≠ 0, the position of the interval in (3.1) depends on k; and K_2 need not lie in [0,1], as is used for y ∈ C_b. Both are harmless, because K_i can be translated and η can be made smaller. | hint corrected |
| M5 | Section 1.2 after Corollary 5; Section 1.3 "Thickness" | "The first alternative in Theorem 1(b) occurs also there. This is known from a theorem of Pourbarat." Theorem 1(b) is only for irrational log b/log a, and Pourbarat's pair has the ratio 31/40. The conclusion needs stability and Corollary 2. | both places say how it follows |
| M6 | Abstract | "asked whether μ_a∗μ_b is absolutely continuous": the source only remarks that this is possible (the introduction says it correctly). For integers the null scalings are due to Branch; the abstract does not say this. | "left open whether"; "by a theorem of Branch" |

With the fixes the paper has 16 pages; four lines of the bibliography are on the last page.

## 2. Items that only one reader had checked (list in STATUS.md)

1. **Remark 4.3 (Pisot pairs below the thickness line): proof complete and correct.** Checked line by line:
   * θ and ρ are Pisot numbers: the cubic has a negative local maximum, so one real zero, and the product of the zeros is 2; no rational zero.
   * |z²−3z−2|² = 18+6cos t−8cos²t ≥ 4 on |z| = 1; Rouché's theorem gives n+1 zeros of P_n inside, one outside and none on the circle; since P_n(0) = 1, P_n is irreducible; so θ_n is a Pisot number of degree n+2.
   * P_n(1/0.28079) ≤ P_6(1/0.28079) = −0.4505 < 0 for n ≥ 6 and P_n(θ) = 1, so x_0 < θ_n < θ. For n = 5 the sign is positive, so the restriction n ≥ 6 is needed for this argument.
   * All pairs lie in the interior of Q_1; the product of the thicknesses is at most 0.97206 < 0.973 there; the degrees 3 and 2 or n+2 ≥ 8 exclude θ_n^m = ρ^k, also for θ.
   * Conclusion with Proposition 4.2 for Q_1 and Lemma 4.1.
2. **Proposition 4.2 for Q_1: verified by my own program** (Section 3), for the whole rectangle, not only for some pairs. The same program verifies Q_0.
3. **Remark 2.5, second part: proof complete and correct.** For λ ≥ 1 the inclusion D(bλ) ⊂ D(λ) gives f_i(λ) ≥ f_i(b^nλ) ≥ m_0. For 0 < λ < 1, aD(λ/a) ⊂ D(λ) gives f_i(λ) ≥ a^m f_i(a^{−m}λ) ≥ a^m m_0, and a^{−m}λ < 1/a gives a^m > aλ. Proposition 2.2 gives m_0 > 0, for intervals as well.
4. **Remark 5.2 (a* transcendental): proof complete and correct.** With the additional sets W_i we have F(I_0)/|I_0| ≤ 10(1/500 + 2^{−9}) < 0.04; the additional error in step j is Σ_{i>4j}2^{−i−9} = 2^{−4j−9}, and 2^{−4j−9}/|I_{j+1}| = (20/512)·8^{−j} ≤ 0.04·8^{−j}; the total is below 0.25. The list ζ_i can be computed, because one can decide whether a real algebraic number lies in J.
5. **Remark 6.2 (λ* transcendental): proof complete and correct.** A closed interval of length ℓ/2 meets at most two of the closed intervals of length ℓ. With Q ≥ 2+2^{n+4}(M_0+1) intervals, the mean over the remaining Q−2 is at most M_n Q/(Q−2) ≤ M_n + 2^{−n−3}, since M_n ≤ M_0+1. The sum of the increments is Σ4·2^{−n−3} = 1. ζ_n lies in the discarded part, so λ* ≠ ζ_n.

## 3. Computer-assisted part (Proposition 4.2)

`code_audit1/my_return_set.py` was written from the text of Section 4.2, before I read the paper's program. It uses exact integers. A box [M_k,M_{k+1}] × {c} counts as good only if, for one of the four maps, the image of the box lies in one interval of the intersection of all sets R_j over the slabs that it can meet, for all (a,b) in the rectangle. The lower bounds for c are rounded up and the upper bounds down; intervals are joined only if they touch, so every real c is covered. The final test runs after the search and does not use it.

| Set | grid | slabs | rounds | intervals | shortest longest interval | c-range over μ = 1 |
|---|---|---|---|---|---|---|
| Q_0 | the paper's | 9602 | 22 | 16,907 | 0.20167534 | 0.99982323 |
| Q_1 | the paper's | 9602 | 19 | 19,094 | 0.20044561 | 0.99979462 |
| Q_0 | another unit, step and range | 12,310 | 24 | 21,692 | 0.20172443 | 0.99988584 |
| Q_1 | another unit, step and range | 12,310 | 26 | 24,909 | 0.20046302 | 0.99979823 |

The first two rows are the numbers of the paper. `orbit_test.py` follows 300 random orbits for each rectangle in exact rational arithmetic; all stay in the set, and the formula in the proof of Lemma 4.1 holds at every step. The paper's own programs were run once more: same output, including the 136,397 and 285,944 boxes of the second test.

## 4. The other proofs, line by line

* **Section 2.** Lemma 2.1; Proposition 2.2 (the closure of {f < ε} contains λ·a^{−m}b^n; the zero in [1,1/b]); Lemma 2.3, for f_3 with the constant 1/a > 2; Lemma 2.4 (changing finitely many digits moves the sum by an element of the group G, so the event is a tail event); Theorem 1, Corollaries 2 and 3; Remarks 2.5, 2.6 and 2.7. All correct.
* **Section 3.** Lemma 3.1 (partial fractions; e_n is a coefficient of 1/P at infinity); Lemma 3.2(a), (b), (c) and Lemma 3.3; Theorem 4(i): the decomposition (3.1), the intervals J_1, J_2 and J of length (1+L)/2, the nested intervals, and the density argument; Theorem 4(ii): the invariant (3.3) of the splitting and the choice of ρ. Corollary 5 with all inequalities. Remarks 3.4, 3.5 and 3.6 (see M4). All correct.
* **Section 4.** Lemma 4.1 (the formula for c by induction; n, m → ∞ because μ′ stays in a compact subset of (0,∞)); Theorem 6 (751 divides none of 1413, 2000, 5000; the product of the thicknesses is 353721/360884).
* **Section 5.** the sets G_ℓ and E in (5.1) agree with the definitions in [Sh]; (5.2); the count (5.3) of the sequences, with m_0, m_1 ≤ 5^k also for k = 1 because they are integers; (5.4) and (5.5); the bisection with (5.6) and (5.7). The proof of Theorem 7 uses exactly the hypotheses of [Sh, Theorem 1.3]. Remark 5.1 is correct.
* **Section 6.** Lemma 6.1; Step 1 with the constant 16pqΛ_1/δ_0; the Lipschitz constant 2πN² in (6.1); the recursion for M_n; Step 3. All correct.
* **Section 7.** Proposition 7.1; the comment on digits, and the use of [Ng, Theorem 1.6] for algebraic λ. Correct.
* **Numbers.** `code_audit1/constants.py` checks every numerical claim of the text again with rational or interval arithmetic: all hold.
* **Sheets.** The paper claims nothing beyond the sheets N189 and N190, apart from the items in Section 2 above and two small extensions that are proved in the text and correct: the abstract form of Proposition 2.2, and the range b > 0.2854 in Remark 5.1 (the sheet has b = 1/3).

## 5. Sources, credits, novelty

* Opened: Nazarov–Peres–Shmerkin, Shmerkin 2014, Shmerkin–Solomyak (Theorems D, E), Eroğlu (Theorem 2.13 of the arXiv version), Pourbarat arXiv:1306.5879 (Theorem 2, Proposition 3), 1306.5880v12 (proof of Theorem 1) and 2411.14861v4 (Lemmas 1, 2), Simon–Vágó (Theorem 10, Remark 2), Nguyen (Theorem 1.6), Tsoukalas et al. (lower density 0), Takahashi, Gorodetski–Luna–Wood, Rute (Proposition 4), Lerma, the anonymous preprint (Theorem 3.2), the web article (Theorems 3.1, 3.5, 3.7), Hochman's survey (author's version). The quoted statements and hypotheses agree with the sources, and the quotation from [NPS, Section 5] is exact.
* Bibliographic data: all journal entries agree with Crossref.
* Not opened: Astels (I saw Theorem 2.2(1) only in an excerpt, and it agrees), Mendes–Oliveira, Pourbarat 2018, Pourbarat 2023 (abstract only; the numbers 6/97 and 2/3 of Example 2 are not checked), Moreira–Yoccoz, Newhouse, Jessen–Wintner, Salem, Senge–Straus (statement as in [NPS]), Schnorr (statement as in Rute), Peres–Schlag–Solomyak (as in Simon–Vágó), Solomyak 1997 (as in Takahashi), Stewart, Cassels, Becher–Figueira(–Picchi), Branch (as in [An] and on the sheet). The theorem of Mendes–Oliveira and Pourbarat 2018 that C_a+λC_b ≠ [0,1+λ] below the thickness line has a short proof, which I checked: near the left end point the sum has a gap if a^m/b^n lies in a certain interval, and by irrationality this happens.
* Newer papers that the paper does not mention, checked for conflicts and for the claims of novelty: Jin–Sahlsten, arXiv:2611.12607 (positive length of all sums uK+L under a Diophantine condition; the authors say themselves that their theorem does not apply to a pair of homogeneous systems, so there is no conflict with Theorem 4(i)); Algom–Rodriguez Hertz–Wang, arXiv:2609.36035 (absolute continuity for every scaling if one factor is genuinely nonlinear); Jiang–Xi, arXiv:2612.30267 (two factors of the same integer base, all algebraic irrational scalings). None of them affects a claim of the paper. A sentence on them in Section 1.3 is possible but not necessary.
* The claims of novelty ("as far as we know") are fair.

## 6. Writing, house style, test of the fixes

* Author line, `pdfauthor` and the sentence in the Acknowledgments are exactly as required; no other project members, companies or e-mail addresses; no internal terms.
* `fixes.diff` applies with `patch -p1` inside the paper folder to the audited file. Three runs of pdflatex: no errors, no warnings, no undefined references, no over- or underfull boxes.
* **Optional addition**, not part of the verdict: `code_audit1/optional.diff`, to be applied after `fixes.diff` (also tested). It adds Λ*(N) = 1/(N−1) for integers N ≥ 2, with a short proof, to Lemma 3.2(a). Then the condition of Remark 3.6 for integers is the condition of [An, Theorem 3.2]; the paper says that this case is contained there, but proves only Λ*(N) ≤ 1/(N−1). **It needs a second check before it is used.**

## 7. Files

| File in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` | 39aae66df133d0a168cbf706bb289677 |
| `optional.diff` | b6132cd54c6b75d689222aa6fb08210a |
| `my_return_set.py` | 6d65119a259395cb539ae11abc0a967d |
| `orbit_test.py` | 8df4692443ac18a1c9ee8222ea2e0120 |
| `results.txt` (outputs) | 32fc753bee86090f092319437ecc5682 |
| `constants.py`, `constants.txt` | 4afed232c889db52f094fa74b053d0e7, f8fcbbb65aea6791ca68dc07a8eb5891 |

*Final version: 06:28 PT, 22 December 2026.*
