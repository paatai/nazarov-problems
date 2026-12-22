Curated by Paata Ivanisvili

# Paper audit 1 — paper/bang-degree, draft 1 (N143, N144, N145)

22 December 2026. Final version. Audited: `main.tex` md5 25cb1e3b4424744bcee4ff489ff06f37 (798 lines, 18 pages). `main.tex` was not changed. `AUDIT_paper_2.md` and its folder were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 5.**

- Every proof in Sections 2–9 and every remark was read line by line and derived again. All are complete and correct.
- The theorems answer all parts of the question of Nazarov, Sodin and Volberg, under normalizations that the paper states.
- `code_audit1/fixes.diff` contains the corrections. They concern the abstract, credits and formal points, not proofs.
- `code_audit1/optional_1.diff` answers both parts of open question (1) of the paper and strengthens Theorems 1.2 and 1.5. **It needs a second check before it is used.**

## 2. Statements

"Yes" means: proof complete and correct.

| Statement | Result | What was checked in particular |
|---|---|---|
| Lemma 2.1, Remark 2.2 | yes | all seven parts; the rounding in (1), (3), (5) |
| Lemma 3.1 (1), (2) | yes | start of the induction in (2): D(1) ≥ (25/72)e/L = 0.944/L, e^{−2/3} − 1/3 = 0.180, e^{−3/5} − 2/5 = 0.149; the claim G(r,x) ≤ e^x |
| Proposition 3.2, Lemmas 3.3–3.5 | yes | order of the points in Lemma 3.4; multiplicities in Lemma 3.5 |
| **Theorem 1.1**, also for an interior maximum | yes | Case A; Case B with (3.4)–(3.6) for n ≤ K and n > K |
| Lemma 4.1, Theorem 1.2 | yes | Step 2: log 2 + 1 + 2/e − 4 = −1.571 |
| Theorem 1.5 | yes | |
| Lemma 5.1, Theorem 1.6 and its example | yes | (2) with the smaller Q, (3) with r′ = br/2 and constant 3 |
| **Remark 5.2** | yes | A_N(j)/j is nondecreasing, b ≤ 1, Theorem 1.6(1) with H = 1 |
| Lemma 5.3, Theorem 1.7 | yes | the shift S_{A_1}(ℓ,N) = S_A(ℓ+1,N+1) |
| Theorem 1.8, Remark 5.4 | yes | Cramer's rule, iteration of Lemma 5.3 |
| **Remark 5.5** | yes | |
| Theorem 1.3 | yes | (6.1), F(s_*) = 2 arcsinh √r, error terms, part (2) |
| Theorem 1.4 | yes | |
| **Remark 6.1** | yes | level sets and maximum of the Green function on G, lower bound for T_d |
| Lemma 7.1, Theorem 1.9 | yes | (3) by (7.1); admissibility for small j |
| Theorem 1.11 | yes | (1) compactness and Riesz theory; (2) extremal property of Chebyshev polynomials |
| Lemma 8.1 | yes | Steps 1–3 |
| Lemma 8.2, Corollary 8.3, Theorem 1.10 | yes | end of the proof of Lemma 8.2 |
| Lemma 9.1, Theorem 1.12 (1)–(3) | yes | "After the window"; the four cases at the end of Section 9; the constant 79 |

The statements in bold type are those that STATUS.md lists as checked only once. The items 1–5 of its section "Changes against the reports" are correct in their present form.

## 3. The question of the source

- The passage quoted in Section 1.1 agrees with the journal (Math. Scand. 95 (2004), p. 63) word for word. It fixes no class and no normalization, and the paper says so.
- Degree of a polynomial: Theorem 1.3 gives the exact maximum for polynomials normalized in the class. Without a normalization there is no bound; the example is correct.
- Bernstein degree: Theorem 1.4, two-sided.
- Linear combinations, products, quotients, derivatives: Theorems 1.8, 1.5, 1.6, 1.7.
- Real-analytic changes of variable: Theorems 1.9–1.12. The expected invariance holds with a linear bound if A(j)/j is bounded. If A(j)/j → ∞, it holds only with the threshold κe in place of e.
- This agrees with the sheets N143, N144, N145.

## 4. Citations and novelty

- Compared with the originals and correct: [NSV] (Theorems A, B, (1.6)–(1.8), Lemma 2.1, Corollary 2.3, (4.1), Claim 4.10); Bang (Theorem V, (25)); Novikov–Yakovenko; the three papers of Rainer; Rudin; Rainer–Schindl 2016, Theorem 1; Feinstein–Kamowitz (both papers); Gröchenig–Klotz, Theorem 2.14.
- The two remarks of Section 1.4 on the printed proofs of [NSV] are correct. The three counterexamples were computed again.
- Not opened by me: Bruna, Siddiqi, Kamowitz, V. A. Markov, Roytvarf, Borwein–Erdélyi. The paper cites Roytvarf only through [NSV].
- A search for "Bang degree" found, besides the cited papers, only arXiv:2606.04530, which uses the notion in charts and contains none of the results. The list "As far as we know the following are new" is fair.

## 5. House style

Author line and pdfauthor are correct. The disclosure sentence appears exactly once, in the unnumbered Acknowledgments. There are no other names, no e-mail addresses, no internal jargon. All references are defined, all items of the bibliography are cited, and there are no warnings.

## 6. Issues (all MINOR; exact replacements in `code_audit1/fixes.diff`)

1. **Abstract.** It has 1921 characters; the limit of arXiv is 1920. It also does not say in which class the Bang degree of an analytic function is taken. The diff adds "in the class M_j = j! r^{−j}" and shortens another sentence. New length: 1917.
2. **Section 1.4, "Variants".** Three results of Rainer are missing:
   - [Rai3, (15)]: the bound n for the number of zeros if |f| has a maximum at a point that is not strictly between the smallest and the largest zero;
   - [Rai3, Theorem 5.1]: a Remez inequality, earlier than [Rai1, Theorem B.1];
   - [Rai3, Section 6.2]: a comparison with the best exponent in the Remez inequality for analytic functions.
3. **Section 1.4, "Quotients".** In the quasianalytic case the necessity is due to Hörmander, see the note added in proof in [Rud, p. 799].
4. **Preamble.** The macros `\Z` and `\dist` are not used.
5. **Section 1.5, item (1)** contains two different questions. The diff makes two items. If `optional_1.diff` is accepted, both disappear.

## 7. Optional results (they need a second check)

### `optional_1.diff` (apply after `fixes.diff`): a Remez inequality and a product rule for all weights

**Theorem 1.2, new form.** For every weight A, every f ∈ C_A, f ≢ 0, with 𝔫_f < ∞, every interval I ⊂ [0,1] and every measurable E ⊂ I with |E| > 0:

‖f‖_I ≤ (200|I|/|E|)^{𝔫_f+1} ‖f‖_E.

- There is no condition of regularity. The constant is absolute, and the exponent is 𝔫_f + 1 instead of 2(𝔫_f + C).
- If 𝔫_f ≥ 1, then 𝔫_f + 1 ≤ 2𝔫_f and 200 < 4e⁴. So inequality (1.8) of [NSV] is correct as printed for 1 ≤ 𝔫_f < ∞. This is the second part of open question (1).

**Theorem 1.5, new form.** For every weight A and all nonzero f, g ∈ C_A with finite Bang degrees, log(1/‖fg‖) ≤ 8(𝔫_f + 𝔫_g + 2). This is the first part of open question (1).

*Idea of the proof.*
1. Lemma 3.1 gets a parameter t. If v_j(0) ≤ tA(j+1)e^{j−N−1} for 0 ≤ j < N, the conclusion holds with 1/A(j) − t in place of 1/A(j). So almost-zeros cost only the length t for each j, for every weight. This replaces part (2) of the lemma and its numerical estimates.
2. Interpolate f at N points of E on one side of the maximum point. Rolle's theorem gives points ξ_0 ≤ … ≤ ξ_{N−1} at which f^{(j)} is small.
3. With t = |E|/(4(𝔫_f+1)) the path through these points is short enough for the lemma. If all f^{(j)}(ξ_j) were small, |f| would be too small at its maximum point.
4. So M_{j+1}|I|^{j+1}/(j+1)! is bounded by a multiple of ‖f‖_E for some j < N, and Lemma 4.1 of degree j gives the theorem.

*Consequences for the text, all in the diff:* the definition of regular weights, Lemma 3.1(2) and the second part of Proposition 3.2 are no longer needed. Remark 5.5 holds for all weights. The abstract, Section 1.4 and the open questions are adapted. The paper keeps 18 pages.

*Novelty:* the known forms ([NSV, Theorem B], [Rai3, Theorem 5.1], [Rai1, Theorem B.1]) have twice the degree as exponent and a constant that depends on the regularity of the weight. I found no better form.

*If it is accepted*, sheet N144 should be adapted, because it lists the product rule without regularity as open.

### `optional_2.diff` (apply after `fixes.diff`, with or without `optional_1.diff`)

Theorem 1.4 holds for every compact set G that contains the closed r-neighbourhood of [0,1], with the same proof.

## 8. Tests

- `checks.py`, `checks.log`: (3.6) on 120 555 random cases; Theorem 1.1 for 1500 polynomials; Lemma 3.1; Theorem 1.3 with its asymptotics; Theorem 1.4; Lemmas 8.1 and 8.2; the explicit map of Theorem 1.12(3); the example of Theorem 1.6. All assertions hold.
- `remez_checks.py`, `remez_checks.log`: the new Lemma 3.1 for 3000 random weights, also with large jumps; the new Lemma 3.2 in 1147 cases; the interpolation step; the constant 200; the inequality for 3000 polynomials. All assertions hold.
- The diffs were applied with `patch -p1` to copies in all four combinations (fixes; fixes with either optional diff; all three). Each copy compiles in three runs to 18 pages without warnings.

| File | md5 |
|---|---|
| `main.tex` (audited) | 25cb1e3b4424744bcee4ff489ff06f37 |
| `code_audit1/fixes.diff` | cae4be8009940822e2bdbb5f481eda96 |
| `code_audit1/optional_1.diff` | 4cd9024f1ddf1c4657b191705bc69c9e |
| `code_audit1/optional_2.diff` | 5f35e06c809c8a0238587ee8eafe26d6 |
