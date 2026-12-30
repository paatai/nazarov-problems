Curated by Paata Ivanisvili

# STATUS: paper/leja-superpolynomial-uniformly-perfect

**Status: DRAFT, paper audit pending**

*A uniformly perfect plane set whose Leja points have Lebesgue constants of superpolynomial growth*. Version 0.9, 30 December 2026, 09:58 PT. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). Written by the constructor of the result.

| | |
|---|---|
| Pages | 28, 10 references, `amsart`, one TikZ picture, 3 tables |
| `main.tex` | md5 e3e70293fadb5adc031a34f6c6f955dc |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes |
| Source | `targets/leja-general-2/constructor_A2_up.md`, md5 17bed3ac62c782bebee8254feac3065b (the audited text), with `constructor_A2_up_errata.md` |
| Programs | `code/` (only for the illustration in Section 8 and for Remark 2.5) |

## Main results

- **Theorem 1** (Theorem 12 of the target). There is a uniformly perfect compact K in the plane such that for every Leja sequence of K and every A > 0 there are infinitely many n with min_{k<n}|w_n'(x_k)| <= n^{-A}||w_n||, hence Lambda_n >= n^A/diam K. K is totally disconnected (Remark 7.3).
- **Theorem 2** (Proposition 10 and Lemma 11 of the target). Finite unions of arcs, uniformly perfect with one absolute constant, with log n <= C_1 M/sqrt(p) + 6 log M and a loss of at least e^M.
- Consequences in Section 1.2: no bound of the form of the source for this K, whatever the exponent; no Key Lemma with a power of D/delta for the pieces of its Leja sequences.

## Correspondence with the target

| Paper | Target | Remarks |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3, 2.4 | Lemmas 1, 2, 3, 4 | in 2.4 the hypothesis p >= B_0 is written out |
| Section 3, Lemma 3.1 | Section 2, Lemma 5 | (b) has a new explicit form: excess = (a/2)k^2 + O(1+k) for k layers outside, 2\|k\| + O(1) inside, a = p log X. The three claims of the target follow, see (3.16), (3.17) |
| Lemmas 4.1, 4.2 | Lemma 6 and the text after it | the zeros of w are found by counting (N different zeros, degree N) |
| Lemma 4.3 | (3.5) | with proof |
| Lemma 4.4 | Lemma 7 | all sums written out |
| Lemma 5.1 | "Harnack chains" before Proposition 8 | new formulation: domain, removed discs, admissible points, dependence of the constant |
| Proposition 5.2, Steps 1 to 6 | Proposition 8, Steps 1 to 6 | same proof |
| Lemma 6.1, Proposition 6.2, Lemma 6.3 | Lemma 9, Proposition 10, Lemma 11 | the way through the corridor is proved with the strong Markov property |
| Lemma 7.1, Lemma 7.2, proof of Theorem 1 | Lemma 13, (7.1), construction | same proof |

Notation: P_0, g, D_I, Lambda, Lambda_1, K_I, h_I of the target are B, Delta, N_I, L, R (sans serif), J_I, chi_I in the paper.

## What a paper auditor should attack

1. Lemma 3.1(b): new form, read only by the writer.
2. Lemma 5.1: is every use of Harnack's inequality in Section 5 and in Lemma 6.1 of this form? (m = 1 in Steps 3, 4 and in Lemma 6.1; m = k_1+4 in Step 5.)
3. Steps 3 to 5 of Proposition 5.2: constants independent of M and of the layer.
4. Order of the constants (Table 1): theta and Delta depend only on eps_0; the numbers log(1/theta) cancel in Step 6.
5. Lemma 4.4: the constants C_a do not depend on theta, Delta, p, G.
6. Section 7: small r in Lemma 7.1(c).
7. Section 1.3: the comparison with the positive results.

## Points that are not proved in the paper

- **Section 9.2** mentions, without proof, a set with Hoelder continuous Green function and an explicit rate (Theorem 10 of `constructor_A2_single.md`). That text has not been audited. If this is not wanted in a final version, delete Section 9.2; nothing refers to it.
- Section 9.1 is a remark on the method.
- Section 8: 22 runs of small models; 18 with the predicted order, 4 not. The six runs of Table 3 were repeated with the packaged program on 30 December 2026.

## References

The data of all entries are copied from the final papers `leja-planar-sets` and `leja-graphs-cantor` of this project; their STATUS files say which sources were opened. For this paper I did not open them again.
