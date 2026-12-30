Curated by Paata Ivanisvili

# STATUS: paper/leja-superpolynomial-uniformly-perfect

**Status: DRAFT, paper audit pending**

*A uniformly perfect plane set whose Leja points have Lebesgue constants of superpolynomial growth*. Version 0.91, 30 December 2026, 10:11 PT. Problem N162 (solved, the answer is no; after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). Written by the constructor of the result.

| | |
|---|---|
| Pages | 28, 11 references, `amsart`, one TikZ picture, 3 tables |
| `main.tex` | md5 c62217dc404cc824e9ef58ee66a6c72d (version 0.9: e3e70293fadb5adc031a34f6c6f955dc) |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes |
| Source | `targets/leja-general-2/constructor_A2_up.md`, md5 17bed3ac62c782bebee8254feac3065b, with `constructor_A2_up_errata.md`, version 2 |
| Checks of the source | `targets/leja-general-2/AUDIT_U.md`: two hostile audits (Theorem 12 VALID), one blind reconstruction of level 2 (all statements PROVED) |
| Programs | `code/` (only for the illustration in Section 8 and for Remark 2.5), unchanged |

## Main results

- **Theorem 1** (Theorem 12 of the target). There is a uniformly perfect compact K in the plane such that for every Leja sequence of K and every A > 0 there are infinitely many n with min_{k<n}|w_n'(x_k)| <= n^{-A}||w_n||, hence Lambda_n >= n^A/diam K. K is totally disconnected (Remark 7.3).
- **Theorem 2** (Proposition 10 and Lemma 11 of the target). Finite unions of arcs, uniformly perfect with one absolute constant, with log n <= C_1 M/sqrt(p) + 6 log M and a loss of at least e^M.
- Consequences in Section 1.2: no bound of the form of the source for this K, whatever the exponent; no Key Lemma with a power of D/delta for the pieces of its Leja sequences.

## The issues of the two hostile audits of the target

| Issue | Place in the paper | Since |
|---|---|---|
| A1 F5 = A2 1, p >= P_0 | Lemma 2.4 | 0.9 |
| A2 2, factor 2 | first line of Section 3; (3.2) | 0.9 |
| A2 3, partial layers | (3.10) with proof, for every subset S of a layer; explicit form of Lemma 3.1(b) | 0.9 |
| A1 F1 = A2 4, radius 1.95 | proof of Lemma 6.1 | 0.9; reason added in 0.91 |
| A2 5, dependence on the outer clusters | Table 1, Steps 4 to 6 | 0.9; explicit list in 0.91 |
| A2 6, conditions on eta; choice of M | (E1), (E2), parts (b), (c) in the proof of Lemma 7.1 | 0.91 |
| A2 7 = A1 F4, supremum finite and attained | Step 3 | 0.91 |
| A1 F2, N <= e^(M/4) not used in Proposition 5.2 | no such remark in the paper | 0.9 |
| A1 F3, Harnack constants | Lemma 5.1 | 0.9 |
| A1 F6, K totally disconnected | Remark 7.3(b); after Theorem 1 | 0.9; 0.91 |

## Correspondence with the target

| Paper | Target | Remarks |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3, 2.4 | Lemmas 1, 2, 3, 4 | |
| Section 3, Lemma 3.1 | Section 2, Lemma 5 | (b) has a new explicit form: excess = (a/2)k^2 + O(1+k) for k layers outside, 2\|k\| + O(1) inside, a = p log X. The three claims of the target follow, see (3.16), (3.17) |
| Lemmas 4.1, 4.2 | Lemma 6 and the text after it | the zeros of w are found by counting (N different zeros, degree N) |
| Lemma 4.3 | (3.5) | with proof |
| Lemma 4.4 | Lemma 7 | all sums written out |
| Lemma 5.1 | "Harnack chains" before Proposition 8 | new formulation: domain, removed discs, admissible points, dependence of the constant |
| Proposition 5.2, Steps 1 to 6 | Proposition 8, Steps 1 to 6 | same proof |
| Lemma 6.1, Proposition 6.2, Lemma 6.3 | Lemma 9, Proposition 10, Lemma 11 | the way through the corridor is proved with the strong Markov property |
| Lemmas 7.1, 7.2, proof of Theorem 1 | Lemma 13, (7.1), construction | same proof |

Notation: P_0, g, D_I, Lambda, Lambda_1, K_I, h_I of the target are B, Delta, N_I, L, R (sans serif), J_I, chi_I in the paper.

## What a paper auditor should attack

1. Lemma 3.1(b): new form, read only by the writer.
2. Lemma 5.1: is every use of Harnack's inequality in Section 5 and in Lemma 6.1 of this form? (m = 1 in Steps 3, 4 and in Lemma 6.1; m = k_1+4 in Step 5.)
3. Steps 3 to 5 of Proposition 5.2: constants independent of M and of the layer.
4. Order of the constants (Table 1): theta and Delta depend only on eps_0; the numbers log(1/theta) cancel in Step 6.
5. Lemma 4.4: the constants C_a do not depend on theta, Delta, p, G.
6. Lemma 6.1: the way through the corridor (strong Markov property), and Lemma 7.1(c) for small r with (E1), (E2). Both proofs are written in a new form.
7. Section 1.3: the comparison with the positive results.

## Points without a proof in the paper

- Theorems quoted from other papers: Section 1.1 to 1.3 and 9.2 (all from published papers, from the preprint of Pouchol, or from final papers of this project). None of them is used in the proofs of Theorems 1 and 2. The consequences (a), (b) in Section 1.2 use the Hoelder continuity of the Green function (Carleson, Totik), the distances of the nodes ([PS], Section 2.3) and an inequality of the source.
- Section 1.4 explains the mechanism without proofs. Section 9.1 is a remark on the method.
- Section 8: 22 runs of small models; 18 with the predicted order, 4 not. The six runs of Table 3 were repeated with the packaged program on 30 December 2026.
- The mention of the unaudited Theorem 10 (`constructor_A2_single.md`) in Section 9.2 of version 0.9 has been deleted. Nothing in the paper refers to Theorems 8, 9, 10 of the target.

## References

The data of all entries are copied from the final papers `leja-planar-sets` and `leja-graphs-cantor` of this project; their STATUS files say which sources were opened. For this paper I did not open them again.
