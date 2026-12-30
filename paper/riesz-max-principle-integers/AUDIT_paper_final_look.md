Curated by Paata Ivanisvili

**OK TO PUBLISH.** No necessary change. One optional correction of one symbol (below).

Final look 2 at the merged paper/riesz-max-principle-integers, main.tex md5 316de5210a36c9b044bb8ec25decb39f, main.pdf md5 0baa9728de6a58803dca8d9d13f5a6c5. 07:20 PT, 30 December 2026.

## What was read

Pages 12 to 14 of the PDF, line by line, every step derived again: Section 4.5 (Lemma 4.4, Proposition 4.5), Section 5.1 (proof of Theorem 2) and the beginning of 5.2 up to (5.2). The other changes of the merge were read only as a word-by-word comparison with babe29bbb; the rest of the paper was not read again, and the sheet in the merge folder was not checked. My own build has the same text as the PDF on all 22 pages.

## Points of the request

- **Order of choice.** L_0 depends only on d, n, a_1, l_0. In 5.2 the order is a_1, l_0, then T_i, delta_i, l^i, eps_i, mu_i, and L_i -> infinity last, slowly, with delta_i L_i^2 -> 0. So L >= L_0 and L >= L(zeta) hold for large i. Correct. L_0 is needed for 3e^(-(i-1)L) <= 1/2, for the density of gv, and for keeping |v-u| comparable along the averaging.
- **Averages.** The map (theta, X) -> gv is a submersion at scale kappa|v|, so the density bound C(kappa|v|)^(-d) holds uniformly. The formula for P is exact, with the rotation inside the mean. No symmetry of the law of X is needed: in Proposition 4.5 the replacement costs O(kappa), with a constant that depends on zeta and k only.
- **Near the diagonal.** For |v-u| < kappa^(1/2)|v| the mean of |gv-g'u|^(1-s-2a_i) is finite uniformly, because s-1+2a_1 < d-1. The step from l to |v-u| uses (4.1) with 2l_0 < s-1. This is exactly the point where the old proof failed; it is now correct.
- **Away from the diagonal.** The gradient bound with the factor l_3/|v-u| is correct (the kernel is Lipschitz at |v| = |u| after symmetrization), and the error is kappa * l_3/|v-u| <= C kappa^(1/2).
- **Step (4).** Difference of the P-terms, the bound for A_r, Fubini with 2 kappa, and the total kappa^(1/2) are correct; the range of theta(x,8r) stays below 1 for L >= L_0.
- **Used later.** Section 5.2 uses only the statement of Proposition 4.5, which is unchanged. Section 6 uses a constant exponent and no smoothing.

**Comparison with my own repair.** Same idea and same error terms. The merged text is shorter: a general law of (theta, X) instead of a class function, one threshold kappa^(1/2)|v| instead of two, and no condition L >= L(zeta,k). Nothing of mine is missing.

**Numerical test** (Monte Carlo, evidence only; d=4, s=2, L=2,3,4, a between -0.12 and 0.95, up to 260 random pairs in the window for each case, ratio |v|/|u| up to e^(2L)). Largest constants: (4.7) for the frozen kernel 1.06; gradient bound 5.2; averaging error divided by kappa^(1/2) 0.09; mean near the diagonal 1.91. No growth in L.

**New citations in Section 1** ([MP] Prop. 3.7, [CI] Thm 1, [Z] Thm 1): compared with the companion papers, correct.

## Optional (page 14, proof of Theorem 2)

The function in this integral is f_j = f - c_j f_0. Old text (occurs once):

```latex
where $1-g(x)$ and $f(y)$ do not vanish
```

New:

```latex
where $1-g(x)$ and $f_j(y)$ do not vanish
```

With this change: 22 pages, no undefined reference, main.tex md5 4cbb302dfb4498c43e8dcb87e2ea7354.
