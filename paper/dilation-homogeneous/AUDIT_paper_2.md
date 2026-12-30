Curated by Paata Ivanisvili

# Paper audit 2: paper dilation-homogeneous (N104), draft 0.9

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3 (one of them on the sheet), cosmetic 5. No error in any theorem or proof.
main.tex md5 2c83b779692312d7c8f127e3a461ef99 (643 lines, 15 pages). Finished 12:37 PT, 30 December 2026. The report of auditor 1 was not opened.

## 0. What was done

- main.tex read completely; every proof derived again step by step, constants recomputed. The page texts of the PDF agree with my own build; the layout of all 15 pages was looked at in reduced size. The PDF was not read a second time word by word.
- Of the target folder nothing was opened (no constructor text, audits, blind reconstruction or programs).
- Sheet: the version of commit 18b36ff80. Status, the full proof of Theorem 1, and Theorems 2 to 4 were checked; the older results in its Section 5 were only read.
- Own programs in `n104_AUDIT_paper_H_2_code/`. Three of them had an error of mine in the first version (noted in Section 4).

## 1. Statements

| Statement | Result |
|---|---|
| Theorem 1.1; Lemmas 2.1, 2.2; Proposition 2.3 (both cases); Proposition 3.1; Lemmas 3.2, 3.3; Lemma 4.1; Proposition 5.1 | VALID |
| Theorem 1.2: (i) => (ii) => (vi) => (iv) => (v) => (vii) => (i), (iii) and (iii) => (vi); Lemmas 6.1, 6.3; Propositions 6.2, 6.4 | VALID (6.1: cosmetic issue 6) |
| Theorem 1.3 (a), (b), (c), (d), (e); Lemmas 8.1, 8.2 | VALID |
| Proposition 1.4 | VALID |
| Theorem 1.5; Remarks 2.4, 3.4, 7.1 | VALID |
| Remark 9.1 | heuristic, marked as such; agrees with the numbers in Section 4 |
| Section 10, last remark: the displayed statement | VALID |
| Section 10, last sentence | FALSE as printed, issue 1 |
| Section 1.4, sentence after Theorem 1.3 | wider than its proof, issue 2 |

## 2. The questions of the task

**Is any inequality used that is not (1.1) of the source, here (1.2)/(1.5)?** No. In the proof of Theorem 1.1 the hypothesis is used once, for caps, in Proposition 2.3. After that only its consequence (3.1) is used: in (3.2), Lemma 3.2 and Lemma 3.3. Lemma 4.1 uses the concavity from Lemma 3.3 and monotonicity; the bisection and the limit use no statement on volumes. The inequality (1.3) is quoted only for (vii) => (i), (iii) and for Theorems 1.3 and 1.5, as Section 1.8 says.

**The points of STATUS.md.** (1) Lemma 4.1: the first point y, z <= e', a gap with one end point in C, and the choice of b (possible because X_1 <= X_1/X <= 1-X_2) are correct. (2) Proposition 5.1, Step 2: a = b gives a point in C and F; for a < b the bound psi_j <= alpha/(b_j-a_j) excludes loss of mass; vanishing p is covered by a_j, b_j. (3) Lemma 6.3, Step 1, and the gluing, also for Gamma = R^n, are correct. (4) Last remark: see issue 1. (5) Credits: three web searches found no earlier form of Proposition 2.3 or of the converse; this is weak evidence. (6) Wording: Section 1.6 is correct except for issue 5, Section 10 except for issue 1.

**Is a claim wider than its proof?** Yes, issues 1 and 2, and issue 3 on the sheet.

## 3. Issues

**1 (minor; false as printed). Section 10, last sentence.** The proof gives some exponentially small caps for which the trivial inequality is almost an equality. The sentence speaks of small sets in general. This contradicts Theorem 1.3 (a): for mu^eps and r = mu(A_delta)/mu(K) <= e^(-rho N) it gives mu(A)/mu(A_delta) >= (cos eps)^(dk) r^(-(1-delta)), which is exponentially large if rho > (d/n)|log cos eps|/(1-delta).

Old (line 600, occurs once):

```latex
So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for the powers of $\mu$ nothing better than the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is true for small sets, on an exponential scale.
```

New:

```latex
So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for every $\delta_0$ there is $\kappa>0$ such that the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is an equality up to a factor $1-e^{-\kappa N}$ for some caps $A$ with $\mu_{k,m}(A)\le e^{-\kappa N}\mu_{k,m}(K)$, in dimensions $N\to\infty$. This does not concern all small sets: for $\mu^\eps$ and much smaller sets Theorem~\ref{thm:weak}\,(a) gives more than the trivial inequality.
```

**2 (minor). Section 1.4.** "Cannot be replaced by a weaker one" is not proved and not true in general: (1.6) for a sequence m -> infinity is weaker and suffices, because the first case of Proposition 2.3 uses only m -> infinity. Proved are the four listed cases.

Old (line 136, occurs once):

```latex
the inequality \eqref{eq:D} cannot be replaced by a weaker one: not by \eqref{eq:D} with a constant $c<1$, not by \eqref{eq:D} with an exponent $\delta'>\delta$, not by its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and not by \eqref{eq:D} in a bounded number of dimensions.
```

New:

```latex
the inequality \eqref{eq:D} cannot be replaced by any of the following weaker ones: \eqref{eq:D} with a constant $c<1$, \eqref{eq:D} with an exponent $\delta'>\delta$, its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and \eqref{eq:D} in a bounded number of dimensions.
```

**3 (minor, sheet N104, after its Theorem 2, line 216).** There is no argument that proves the sharp inequality for all homogeneous measures, since it is false for some of them.

Old:

```latex
An argument that proves \eqref{e:S} for all homogeneous measures cannot do without \eqref{e:D}, because both are false whenever $p$ is not log-concave.
```

New:

```latex
So every assumption on a homogeneous measure that implies \eqref{e:S} also implies \eqref{e:D}, and both are false whenever $p$ is not log-concave.
```

**4 (cosmetic). Section 1.1.** The proof needs unboundedly many dimensions, and by Theorem 1.3 (b) one more dimension is not enough for homogeneous measures. The sheet has the same phrase in Section 1 ("such a parameter is found one dimension higher"); there it is explained.

Old (line 65, occurs once):

```latex
We show that the missing parameter is found one dimension higher.
```

New:

```latex
We show that the missing parameter is found in higher dimensions.
```

**5 (cosmetic). Section 1.6.** Only a sequence of dimensions is used.

Old (line 152, occurs once):

```latex
It is used in all high dimensions, and only for caps.
```

New:

```latex
It is used in arbitrarily high dimensions, and only for caps.
```

**6 (cosmetic). Lemma 6.1.** For mu(L) = 0 the number s_0 is infinite.

Old (line 358, occurs once):

```latex
Let $L\subset\Gamma$ be a convex body, $g$ a non-constant affine function, $W(s)=
```

New:

```latex
Let $L\subset\Gamma$ be a convex body with $\mu(L)>0$, $g$ a non-constant affine function, $W(s)=
```

**7 (cosmetic). Section 1.3.** "For caps" is defined for (1.6) and (1.7) and used for (1.8) in Theorem 1.2 (v).

Old (line 89, occurs once):

```latex
We say that one of these inequalities holds \emph{for caps} if it holds whenever $A$ is a cap of $K$.
```

New:

```latex
We say that one of these inequalities, or \eqref{eq:S} below, holds \emph{for caps} if it holds whenever $A$ is a cap of $K$.
```

**8 (cosmetic, STATUS.md).** "Lemma 3.2 (densities on thin slabs)" in the table and "the use of Lemma 3.2" in point 2: the number is 3.3. Lemma 3.2 is alpha >= n.

## 4. Numerical tests (evidence, not proof)

- `sharp_false_exact.py`: the sharp inequality fails for |x|^2 dx on plane cones, eps = 0.3, 0.1, 0.02 and delta = 0.1, 0.5, 0.9, for caps of an explicit quadrilateral. Exact integration and interval arithmetic; relative violation between 2.6e-12 and 4.6e-6.
- `segment_lp.py`: the largest nu(F) as a linear program. Lemma 4.1: 199 random cases, smallest margin 7.6e-7, equality in the example of the paper. Lemmas 8.1, 8.2: 3000 cases each, and Theorem 1.3 (a), (b), (c) on segments for d = 0.5, 2, 10: no violation beyond rounding. In Lemma 8.2 the quotient (sup nu(F) - delta t)/(delta t^2) was at most 0.55 for 0.02 < t < 1/2; the proof gives 10. (First version: cases t >= 1/2 were mixed into this quotient.)
- `dimension_threshold.py`: the first N at which caps of tubes violate (1.2) has N eps^2 between 1.4 and 77 for d = 0.5 to 5, eps = 0.2 to 0.05, below C_d log^2(1/eps) and above c_d. The explicit choice in the proof works for small eps only, for example not for d = 2, eps = 0.1; this agrees with "eps <= eps_2(d)". (First version: no usable beta for large N.)
- `converse_test.py`: E_1 in four cases, the kink of Lemma 6.3, the exponents of the second case of Proposition 2.3 and of Section 10. (First version: sigma was on the borderline.)

## 5. Sources

Opened and compared: [BN] (quotation on p. 55 word for word, "opposit" as printed; Theorem 1.1), [NSV] (closed sets; log-concave measures in the remark on p. 7 of the arXiv version), [Fra] Theorem 1, [FG] Theorem 2 (text extract of the HAL version; the hypotheses, s <= 1/2 and upper semicontinuity, are satisfied), [CEK] p. 1, first pages of [CRS] and [MR]. The descriptions of [Avg] (abstract and theorems read), [Obs] and [Seg] (abstracts read) are correct. **Not opened:** [BL], [Bor], [KLS], [LS], [Pre], [PW]; of [DL] only the abstract.

## 6. Formal points

First page, pdfauthor and acknowledgments correct; no other product or company names, no e-mail address; 17 references, all cited; no undefined reference, no overfull box. With the six replacements in main.tex (issues 1, 2, 4, 5, 6, 7; script `apply_corrections.py`): 15 pages, no undefined reference, md5 ccd1327b745c9374778e5576f0a9a8ff.

## 7. Optional

1. After Theorem 1.3: "(Infinitely many m are enough in (ii).)"
2. Section 1.8: (v) => (vii) is self-contained as well.
3. Section 1.7, [Seg]: its result is for finite families fixed before A, or for one copy of A, with delta bounded below in one case.
