Curated by Paata Ivanisvili

# Paper audit 1: `paper/trace-reconstruction-few-letters` (N203), draft 1

22 December 2026. First version 10:30 PT. Audited: `main.tex`, md5 c94e8f798d99ddfd4b4ed0922a51b010 (11 pages). The other auditor's files were not opened.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 5)

All statements are correct as printed, and all proofs are complete; the new induction (Lemma 3.2), Remark 5 with Section 6 and Remark 6 are confirmed. The issues are about credit (an earlier paper with the one-scale construction is not cited; the goal of Chen et al. also follows from [QLB] in a more direct way than the paper says) and two small points of precision.
`code_audit1/fixes.diff` contains all fixes. It was applied to a copy with `patch -p1`: three runs of `pdflatex`, no warnings, 11 pages.

## Statements, line by line

I derived every step again. "Before" is the state of the checks according to `STATUS.md`.

| Statement | Before | Result |
|---|---|---|
| Theorem 1(a), (b), (c), agreement with the sheet and the record | twice | correct; same statements, (c) for sums needs only (4.3) |
| Lemma 2.1 | twice | correct; `m_l ≥ m/(2i)` needs `i ≤ m`, which is assumed |
| **Lemma 2.2** (new form with commuting translations) | method twice | **correct, complete**; see 1 |
| **Lemma 2.3(b)** (division by `(1-X)^r`) | new proof | **correct, complete**; even `binom(L-1,r)` |
| (2.5), (2.6), length of the words | twice | correct |
| **Lemma 3.2 with the Addition, Proposition 3.1** | proof not checked | **proof complete and correct**; see 2 |
| **Section 3.2 (i)–(iv)** | method twice | **correct, complete**; see 3 and m3 |
| Section 4, constants independent of `k` | twice | correct; see 4 |
| (4.3), sums of functions | twice | correct |
| Corollaries 2, 3, 4 | 3, 4 twice; 2 in the record | correct |
| **Remark 5 and Section 6** (length of the trace, adaptive reading) | one author, new proof | **proof complete and correct**; see 5 |
| **Remark 6, first part** (every `γ < 1/6`) | (a) once | **correct**, for (a) and (b) |
| **Remark 6, second part** (signs of Thue and Morse) | not checked | **proof complete and correct**; see 6 |
| **Section 1.4, "The upper bound in (1.1)"** (power three) | record | **correct**; see 7 |

1. **Lemma 2.2.** In the coordinates `d_i = a_i - a_{i-1}` a motion of the group `J` changes only `d_{i_-}` and `d_{i_+ + 1}`. `D_J = E_1(E_2-1) + (E_1-1)`, the operators commute, `Σ binom(r,i) = 2^r`, and Lemma 2.1 is applied with `i ≤ m_2` and `r-i ≤ m_1`; this is where `r ≤ m_0` is used.
2. **Lemma 3.2.** *Addition:* a place outside `U` carries the information to which sets `M` it belongs, a place in `U` lies in `M` exactly if `U ⊂ M`; the constant `ε_j` does not depend on the set of letters. *One sign:* the lemma for `j` is used with `B_{c'}` in place of `U`; the sets `U ⊃ B_{c'}` and `B_c`, `c ≠ c'`, are admissible, and conditions on `I_{B_{c'}}` are allowed because the function in the lemma depends on this set. *Many places:* two different middle words cannot both contain `2^j` of fewer than `2^{j+1}` places. For each of at most `L` steps the loss is `ε_j + 2(L-1)ε_j`. The sign of the term is `+` for `σ_c = 1` and `-` for `σ_c = -1`. `ε_{j+1} = 2L²ε_j + 2k²η` agrees with the closed formula, and `ε_b ≤ 2k²(2L²)^b η`.
3. **Section 3.2.** `m_0 ≥ LS²` is exactly the hypothesis `pK ≥ 10kL`. (ii) `m ≤ km_0 = pKS²/10 ≤ Np/4`, Chernoff gives `e^{-Np/8} ≤ e^{-pKS²/20}`. (iii) The places of the group stay in `U`, since there are `KS²` letters on both sides of the middle part; a place outside the group has distance at least `LS` from the old and at least `S` from the new position of `a_{i_0}`, so it lies in neither of the two words. All letters agree. (iv) `Λ` and `φ` are well defined, because the motion is a bijection between the sets of vectors that are not exceptional and have positive weight. Factor: `4C_q²S²r·10k/(pKS²) = 40C_q²kr/(pK)`.
4. **Section 4.** `λ` is chosen after `C_1` and `C_q`, then `Q_0`; none of them depends on `k`. `Q ≥ (log n)^{48}` in the whole range, `1/6 - 1/7 = 1/42`, `100/42 > 2.3`, `100/56 > 1`. `κ = 1/3, 1/9, 1/21` and `1/(6k-3) ≤ κ ≤ 1/(3k)`.
5. **Section 6.** `ρ_{m+1} = n` holds exactly if the trace has length `m` and `ξ_n = 1`. So the length is one more place that is fixed at `n`. This place is never in `U`, so it never belongs to the group and is not moved; the sums over the restricted set are bounded by the full sums. `pK ≥ 20kL ≥ 10(k+1)L`. At most `2^k` courses for each `m`. The replacement of the traces one after another is correct also if the reading of one trace depends on the others, because all other traces are fixed in the step.
6. **Remark 6.** `r = ⌊¼log_2 K⌋`, `L ≤ K^{1/4}`; the bound is `K^{1/4}K^{-r/8} = exp(-c(log K)²)` and `log K ≥ c(k)log n`; the constant does not depend on `q`, only `n_0` does. First part: `c_0 = ¼(1/6-γ)` gives `n^{(1/6-γ)/k} ≥ (log n)^4`; this absorbs `(log n)²` also when `n^{γ/k}` is only a power of `log n`.
7. **The power three.** In [UQT] (4.22) has the terms `k log(n/p)`, `(1+R)E_h`, `(1+R)4^h A_0`; with `1+R ≤ CY^α/p`, `4^h ≤ CY²`, `E_h ≤ CA_0Y^t`, `A_0 ≤ Q(1+log Y)`, `QY ≤ C log n` they are at most `(C/p)(log n)Y²` times `1`, `Y^{t+α-3}(1+log Y)`, `Y^{α-1}(1+log Y)`, and `t+α < 3`. The sixth power appears only in (4.23). [UQT, Theorem 2.2] is stated for all real `p ∈ (0,1)`, so (1.1) holds for every real `q`; see m5.

Tests (evidence only): `check_induction.py` — the reduction to one word in Lemma 3.2 in exact arithmetic with random functions, the motion in Section 3.2 for 30482 random configurations, (4.3) and (6.1) exactly; `check_lemmas2.py` — Lemmas 2.1–2.3; `check_words.py` — for `p = 1/2` and words of length 1200 the largest difference for one letter is 5·10⁻⁵ with one scale and with two scales; for two letters it is 6·10⁻³ with one scale and falls with the length for two scales.

## Issues

- **m1. MINOR: earlier work on single letters is not cited.** Holenstein, Mitzenmacher, Panigrahy and Wieder (SODA 2008), Theorem 3.1, (3.8), and Section 3.2: two words that differ by the pattern of Thue and Morse, for which the probabilities of `Y_s = 1` are closer than any negative power of `n`. This is the one-scale case of the method of the paper: signs with vanishing moments, smoothed by the deletions themselves. [NP17], [DOS19] and [QLB] cite it. The sentences "Here the deletions themselves produce them" (Section 1.4) and the end of the abstract need this credit. *Fix:* one sentence in Section 1.2, one in "The method", a half-sentence in Remark 6, one reference.
- **m2. MINOR: the goal for `k = 2` and [QLB].** The abstract and the text after Corollary 3 say that the paper proves the statement of Chen et al., and only Section 1.4 says that it also follows from [QLB]. Moreover the derivation there is indirect, and it uses (1.1), which is stated for success probability above `1/2`, while a simulated algorithm of Corollary 3 only has success probability above `1/2 - o(1)`. [QLB, Theorem 1.2] gives more directly: for every `A` there are two words whose traces have total variation distance at most `n^{-A}`; so statistical queries of *arbitrary* size need a tolerance below every negative power of `n`. *Fix:* half a sentence in the abstract, one sentence after Corollary 3, new version of the paragraph "Unrestricted estimators".
- **m3. MINOR: Section 3.2 (iv).** "since `0 ∉ J`" was derived in (iii) from the existence of a vector that is not exceptional. *Fix:* assume `Λ ≠ ∅`; otherwise there is nothing to prove.
- **m4. MINOR: Section 1.4, "The method".** In [QLB] the factors are likelihood ratios minus 1 (scores), not likelihood ratios. *Fix:* two words.
- **m5. MINOR: Section 1.4, "The upper bound in (1.1)".** [UQT, Theorem 1.1] is for rational `p`; the reader should be told that Theorem 2.2 there is for all real `p`, because (1.1) is claimed for every fixed `q`. *Fix:* one short sentence.

## Credits and references

- *Sources opened:* Nazarov–Peres (quotation exact; Theorem 1.2 as described), De–O'Donnell–Servedio (Theorem 1.2, Section 7), Chen–De–Lee–Servedio in both versions (quotation exact; Theorems 6 and 15, Claim 24 as described, same numbers in both versions; traces are continued by zeros), Cheng et al. (Theorem 2, "k-bit statistics"), Burudgunte–Valiant–Wang (Theorem 43, "k-th order statistic", success probability 2/3), the three unrefereed manuscripts ([QLB] Theorems 1.1, 1.2 and Section 1.2; [LAI] Theorem 1 and the last step, where the test is a sum of weighted products over `k`-tuples of places, `k = O((log n)³)`; [UQT] Theorems 1.1, 2.2, Section 4), Holenstein et al.
- "The quasipolynomial upper bounds are based on statistics of few letters at distant places" is right for all three texts.
- The dates of the three manuscripts are those of their title pages; the three DOIs lead to the titles in the bibliography. The bibliographic data agree with Crossref, DataCite and arXiv.
- Searches: all arXiv entries on trace reconstruction since January 2024 (list of titles and abstracts), three web searches for bounds with `k ≥ 2` letters at arbitrary places. Nothing beyond Claim 24 of Chen et al. and [QLB].

## Style

Author line, `pdfauthor`, Acknowledgments subsection: as required; the disclosure sentence occurs exactly once. "New as far as we know" is limited to `k ≥ 2`, and "We claim nothing new on T(n)" stands in the abstract and in Section 1.1. No internal jargon. No overfull lines.

## Corrections for other files

None. The sheet N203 already has the reference to Holenstein et al.
