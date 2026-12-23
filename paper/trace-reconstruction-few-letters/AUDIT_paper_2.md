Curated by Paata Ivanisvili

# Paper audit 2 — `paper/trace-reconstruction-few-letters/main.tex` (N203)

**Final version**, 22 December 2026, 10:11–10:30 PT. Audited version: md5 c94e8f798d99ddfd4b4ed0922a51b010 (484 lines, 11 pages), unchanged at the end. The report and the files of the other paper auditor were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 5.** No theorem and no step of a proof has to be changed. The fixes are in `code_audit2/fixes.diff` (md5 06c1e01fd0dbc076f3bdd35592006d3b; applies with `patch -p1`, compiles in three runs without warnings, overfull or underfull boxes, 11 pages; the result has the md5 e0d082effbc7e58b1830143b3764953c).

**Statements that had fewer than two checks before:** all of them are complete and correct as printed.

| Statement | Result of this audit |
|---|---|
| Proposition 3.1 with Lemma 3.2 and its "Addition": the new proof by induction on the scales | complete and correct |
| Lemma 2.3 (b), division by (1 − X)^r | complete and correct |
| Theorem 1 (c) for sums | complete and correct |
| Remark 5 and Section 6: lengths of the traces, adaptive reading | complete and correct |
| Remark 6, first part (every γ < 1/6) and second part (signs of Thue and Morse) | complete and correct |

The other statements (Theorem 1 (a), (b), Corollaries 2–4, Lemmas 2.1–2.3 (a)) are complete and correct, too.

## 2. Issues (all MINOR; exact texts in `fixes.diff`)

1. **Section 1.4, single letters.** The polynomials in the proofs of Nazarov–Peres and De–O'Donnell–Servedio are not small "on an arc of the unit circle". They are small on a neighbourhood of the point 1; the integrals run over the circle |z − q| = p. Fix: "small in a neighbourhood of the point 1".
2. **Section 3.2 (iv).** Lemma 2.2 needs 0 ∉ J. This was shown in (iii) only if there is a vector in some Ω_c that is not exceptional. If there is none, Λ is empty. One half-sentence says so.
3. **Proof of Lemma 2.2.** Lemma 2.1 is stated for exponents i ≥ 1, and it is used for i = 0 as well, where the norm is 1. One sentence.
4. **Section 6.** The number h + 1 of places may be equal to 2^b, while the hypotheses of Proposition 3.1, which are in force in Section 3, contain k < 2^b. This hypothesis is used only for the step from Lemma 3.2 to Proposition 3.1; it is said now.
5. **Section 1.4, the upper bound in (1.1).** The letters R, E_h, h, A_0, Y belong to the cited manuscript, and Y means the trace in this paper. Fix: "We use the notation of [UQT]", and X ≤ Y ≤ 2X.

## 3. The proofs, point by point

- **Lemma 2.1.** Ratio qd/(d − m + 1), unimodality, |1 − qe^{iθ}|² = p² + 4q sin²(θ/2), max ν_m ≤ C_q m^{−1/2}, splitting of m into i parts of at least m/(2i): correct.
- **Lemma 2.2.** In the coordinates d_i = a_i − a_{i−1} the motion of the group changes only d_{i_−} and d_{i_++1}. D_J = E_1(E_2 − 1) + (E_1 − 1) with commuting operators; the binomial formula gives the factor 2^r. Correct also for i_+ = k.
- **Lemma 2.3.** (a) At most 2^r L^{r²} values against 2^L. (b) B is the product of the polynomial with (1 − X)^{−r}, and the partial sums of binom(i+r−1, r−1) give binom(l+r, r) ≤ binom(L, r). Correct.
- **Lemma 3.2.** I checked in particular: the signs of z^+ and z^−; that a set 𝒜′ is defined by the sets I_U, I_{B_c} only, so that the addition applies (U contains B_{c′}, the other B_c are disjoint from it); that at most one of the L words in the middle contains 2^j or more places if |I_U| < 2^{j+1}; the count (1 + 2(L − 1))ε_j for each of at most L steps; σ_cE_c for both signs; the recursion for ε_j; ε_b ≤ 2k²(2L²)^bη.
- **Section 3.2.** m_0 = pKS²/(10k) ≥ LS² by the hypothesis; (3.6) from (2.3), also for the index 0; (3.7): m ≤ ½Np and N ≥ ⅖KS² for K ≥ 20, Chernoff's bound e^{−Np/8}; (3.8) uses K ≥ 2L and that U contains all integers with distance at most KS² from B_c; (3.9): a place outside the group has distance at least LS − (L − 1)S = S from the moved point, so it is in none of the two words; the letters agree because z* has the period S on U. Then φ is well defined on Λ, the vectors with μ = 0 do no harm, and Lemma 2.3 (b) and Lemma 2.2 give 2L·binom(L,r)·(40C_q²kr/(pK))^{r/2}. At most k² sets I. Correct.
- **Section 4.** The order of the constants is C_1, C_q; λ; Q_0; n_0, and none of them depends on k. Q ≥ (log n)^{48}, 1/6 − 1/7 = 1/42, 100/42 > 2.3, 1/7 − 1/8 = 1/56. The expansion f = Σ f_R uses |f| ≤ 1 on all of {0,1,⊥}^n, as the theorem says. Remark 6: 2/(1/6 − γ) ≥ 12; with L ≤ K^{1/4} and binom(L,r) ≤ L^r the bound is K^{1/4 − r/8}. Correct.
- **Section 5.** Correct; the estimator may be randomized, and the places may differ from trace to trace.
- **Section 6.** ρ_{m+1} = n if and only if ℓ = m and ξ_n = 1, and ξ_n is independent of the trace. The place a_{h+1} = n is not in U, so it does not belong to the group, and the restriction to a_{h+1} = n is compatible with Λ. At most 2^k courses and n + 1 lengths. In the last paragraph the letters may be read in any order, also alternately in different traces: if the other traces are fixed, the t-th one is still read adaptively. Correct.

**Program** (`code_audit2/check_main.py`, output `check_main.txt`; evidence only, written without looking at other programs): the law of three letters from (2.1), (2.2) against all deletion patterns, exactly; formula (6.1) exactly in rational arithmetic; Lemma 2.3 (b); bounded constants in Lemmas 2.1 and 2.2 for q = 0.2, 0.5, 0.8; the decomposition in the proof of Lemma 3.2 for all 39711 vectors of a small example with b = 2 and random g; the claims (3.9) for 48579 random configurations. For two letters and b = 2 the total variation distance, divided by the one for two texts that differ in one word W_1, decreases like K^{−r/2} (quotients 1.39, 1.37 for r = 1 and 1.82, 2.00 for r = 2 when K is doubled; theory 1.41 and 2).

## 4. Citations and claims

*Opened and compared:* Nazarov–Peres (question, Theorem 1.2, Section 4), De–O'Donnell–Servedio (Theorem 1.2, Sections 6, 7), Chen–De–Lee–Servedio (Section 1.3: quotation word by word; Theorems 6 and 15; Claim 24; traces continued by zeros), Cheng et al. (Theorem 2, k-bit statistics), Burudgunte–Valiant–Wang (Theorem 43, order statistics), and the three manuscripts of 2026: [QLB, Theorem 1.1], [LAI, Theorem 1], [UQT, (1.1), Theorems 1.1 and 2.2, (4.2), (4.19), (4.22), (4.23)]. All quotations and numbers are right, except issue 1. The sentence on the power three in (1.1) is right: the exponents are t + α − 1 = 1.9974 and 1 + α = 1.001, both smaller than 2.
*Bibliographic data:* Crossref and DataCite, no error.
*Searches of today:* ten arXiv queries and two web searches. No earlier bound for statistics of k ≥ 2 letters at arbitrary places except Claim 24. A later manuscript of Burudgunte, Valiant and Wang (2 November 2026) is mentioned on the web; its main theorem has the same bound (there Theorem 44), so (1.1) does not change.
*Claims:* the abstract and the introduction claim nothing beyond the theorems. The paper says clearly that nothing new is claimed on T(n), that the unrefereed lower bound already implies the statement for k = 2, and that stronger bounds are known for k = 1 and for consecutive letters. The paper goes beyond the sheet in Theorem 1 (c) and Remarks 5 and 6, with complete proofs.
*House style:* author line, pdf data and acknowledgment as prescribed; no names of companies or tools elsewhere; no e-mail address; no internal language.

## 5. Optional addition (`code_audit2/optional_three_letters.diff`; to be applied after `fixes.diff`; needs a second reader)

Section 1.6 says that it is not known whether statistics of two letters permit a larger tolerance than single letters. **For three letters this is known in substance**, and the paper could say so:

*Claim.* Let 0 < q < 1. For any two different words x, y of length n there is a product of at most three letters of the trace (blanks read as zeros) whose means for x and y differ by at least exp(−C_q n^{10/33}). With products of at most 3^j letters, j fixed, the exponent is ⅓(10/11)^j.

*Proof, from [BVW].* Let d be the first place where x and y differ, p_0 = ⅓min(¼, p), and R = ⌈n^{10/11}⌉ with n large. Continue the words to the left by zeros.
(1) *Start.* Lemma 42 there, for the parts of the words that begin at the place d − 2R (first difference after 2R letters; p_0 ≥ 8(2R)^{−1/2} for large n), gives one place 1 + j at which the means at retention probability p_0 differ by at least τ = exp(−C_0(2R)^{1/3}p_0^{−1/3}), with C_0 = max(1, 2C*)² and j ≤ 2Rp_0 + C*p_0^{1/3}(2R)^{2/3} ≤ 2Rp_0 + (Rp_0 log(1/τ))^{1/2}.
(2) *One step.* Proposition 36 there with k = 1: its hypotheses p_0 ≤ 1/12 and 4 log R ≤ log(1/τ) ≤ R^{0.8}p_0² hold for large n. It gives a product of at most three letters at a retention probability P ∈ [p_0, 3p_0], so P ≤ p, for the parts of the words that begin at d − R − R′ with R′ ≥ 3R^{1.1} ≥ 3n, and a difference of at least τ^C = exp(−C_q n^{10/33}).
(3) *Back to the trace of x.* As d − R − R′ ≤ 1, these parts are 0^M x and 0^M y with the same M. A trace at retention P arises from a trace at retention p by independent deletions, and a trace of 0^M x is a random number of zeros followed by a trace of x; both random choices do not depend on the word. So the mean in (2) is an average of means of products of at most three letters of the trace of x, where a place in the zeros at the beginning gives the product 0. Hence one of these products has a difference of at least the same size.
For small n the claim is true with a large constant C_q, because the means of single letters determine the word. For j steps one starts with p_0 = 3^{−j}min(¼, p) and R of the order n^{(10/11)^j}. ∎

Since single letters need a tolerance below exp(−cn^{1/3}), three letters permit a larger tolerance. The proof rests on [BVW], which is not refereed.

## 6. Files

| File | md5 |
|---|---|
| `code_audit2/fixes.diff` | 06c1e01fd0dbc076f3bdd35592006d3b |
| `code_audit2/optional_three_letters.diff` | 45afd8945d202b98fd84e7272cf89c92 |
| `code_audit2/check_main.py`, `check_main.txt` | program and output |
