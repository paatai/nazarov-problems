Curated by Paata Ivanisvili

# Second hostile audit of paper/sparse-information-loss-different-weights-2 (N028, "II: all components")

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2 (1 paper, 1 sheet), cosmetic 3. All theorems are true as printed and all proofs are complete. Read: main.tex md5 15a739288a4e776ce3d2450f600cd154 (version 0.1, 15 pages), main.pdf md5 a4260ecfcd54c79a48a6293b246c1e43, sheet problem.tex md5 64e7b3faef28b0fd3215bbbac30d60ba, branch head 5251227ed. Started Wednesday 30 December 2026, 11:04 PT, finished 11:19 PT. The report of auditor 1 was not opened. Numbers of theorems and equations are those of the PDF; "l." is a line of main.tex. [I] is Part I, paper/sparse-information-loss-different-weights (md5 513f8e839c9961f21f94cf74cfc9e65b).

The statements that STATUS.md lists as read only by the integrator (printed proofs of Theorems 1(a), 3(a), 3(c), smaller powers of the logarithm) were derived again line by line: **all VALID**.

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| Section 2, (2.1)-(2.11), Lemma 2.1, cases (alpha), (beta), (gamma) | VALID | compared with [I]: (2.5), (2.9), (3.2), Lemmas 2.1, 2.2, 2.4, 3.4, 5.1, Section 5.3; H_R in E_R; at most B integers g in (gamma); a <= C_9 N |
| Lemma 3.1 | VALID | every F in F_0 lies in a child; 1/2+1/(2 sqrt2) = theta_0; induction |
| Lemma 3.2 | VALID | pi_i(R) strictly inside R_0; Hoelder in z; Cauchy-Schwarz with kappa = 2r; q <= 2 |
| Lemma 3.3 | VALID | U_j decrease; D sigma(U_D) <= sigma(R)/t; E'_R disjoint; duality for p_l > 2; sum over r with the exponents p_k, 1/T |
| Lemma 3.4, Proposition 3.5, Theorem 1(a) | VALID | tau_R^e >= c/a; e(I) >= e also for one spread function; one logarithm |
| Proposition 4.1(i), (iii) | VALID | first kind and other cubes, sum over 2^i words, [-1,1]^n; power of 2^{-k}: s+1-T-b = 1 |
| Proposition 4.1(ii) | VALID | (a)-(g): local terms, r_*, (4.5), (4.6) with b-s = -T, strict inclusion in (c), oddness and Burkholder in (d) for T <= 1/2 and T > 1/2, T_0-beta = T-1 in (e), chain of nodes in (f), far variables in (g) |
| Theorems 1(b), 3(b) | VALID | exponents eps_k, kappa_k; (k-T)/eps_k < 1/2; N_2 -> infinity |
| Lemma 5.1 | VALID | R^flat; packing: classes z above and below A |
| (5.2), Lemma 5.2 | VALID | Xi_G <= Xi(R_0)/2; pi_l(R) = Q; G_1+1; in (b) left side a Sigma^T, tail G/8, Carleson embedding for p_i > 2 |
| Proposition 5.3, Lemmas 5.4, 5.5, Theorem 3(a) | VALID | Y^{1/2} = (Y^{T-1/2})^{1/(2T-1)}; crossing point; at most CB levels; B^2 |
| Section 5.4, Theorem 3(c) | VALID WITH FIX | issue 1; [I, Section 6.4 (a)-(c)] and Lemma 6.5; e' = 5-2T; 1/4 <= 1/(1+p_min) |
| Corollary 2, Section 6.2 | VALID | equivalences for m = 2, 3, 4 and all m >= 5; exact test |
| Corollary 4, Section 6.3, example table | VALID WITH FIX | issue 1; exact test |
| Introduction, abstract, Section 7 | VALID | every sentence against the theorems and [I]; see O1 |
| Sheet: Theorem 13(d), (e), flat weights, page 1, open lists, credit | VALID WITH FIX | issue 2; flat weights compared with A5, Theorem 8 |

## 2. Issues

**1. minor. Theorem 3(c), l. 132; Corollary 4(c), l. 141; Remark 5.6, l. 627.** For n = 1, m = 2, p_min > 2 the proof uses [I, Lemma 6.3], which is verified by a computation. This stands only in Remark 5.6, and that remark does not say that Corollary 4(c) is concerned, too; a reader of the introduction does not learn it. (STATUS.md plans the change.) In l. 132 replace "Let $n=1$, $m=2$ and $\pmin>2$." by
```latex
\textup{(}Computer-assisted, see Remark~\ref{r:comp}.\textup{)} Let $n=1$, $m=2$ and $\pmin>2$.
```
in l. 141 "If $n=1$, then $\beta_2=1+\frac1{1+\pmin}$." by
```latex
If $n=1$, then $\beta_2=1+\frac1{1+\pmin}$ \textup{(}computer-assisted\textup{)}.
```
and in l. 627 put before "All other results":
```latex
So Theorem~\ref{t:norm}(c), and with it Corollary~\ref{c:norm}(c) for $n=1$, is computer-assisted.
```

**2. minor. Sheet, problem.tex l. 671 (main steps of Theorem 13, "All components").** "one gets the exponent $1/(p\psi)$. The number $2m-2+2/p_{\max}$ in $\psi$ comes from families": psi is not defined on the sheet any more. Its definition stood in the old form of Theorem 13(d), which the present version has replaced. Replace these words by
```latex
one gets the exponent $1/(p\,\psi)$ with $\psi=\min\bigl(m+2-2/p_{\min},\,2m-2+2/p_{\max}\bigr)$; for $p_{\min}>2$ the first of the two numbers is improved below. The number $2m-2+2/p_{\max}$ comes from families
```
(The old number is not larger than the new ones: e(I) >= |I|+2(s-T) = m+1+sum_{l in C}(1-2/p_l) >= m+2-2/p_min.)

**3. cosmetic. Section 2.2, l. 192.** eps_1 is the small number of [I, Lemma 5.1] here and an exponent in (1.3) and Theorem 1. Replace the two places by $\eps_*$, for instance
```latex
Let $\eps_*$ be the small number that is called $\eps_1$ in \I{Lemma~5.1}; here $\eps_1$ is the number in \eqref{e:exps}. A cube $R$ is \emph{split} if there is no cube $Q$ of side $\eps_*\ell(R)$ with
```

**4. cosmetic. Section 2.1.** beta_l and gamma_l(R) for l = 2 look like the infima beta_2, gamma_2 of Corollaries 4 and 2. Add after the definition of beta_l:
```latex
(For $l=2$ this is not the infimum $\beta_2$ of Corollary~\ref{c:norm}, and the numbers $\gamma_l(R)$ in Section~\ref{ss:stop} have nothing to do with $\gamma_2$ in Corollary~\ref{c:char}.)
```

**5. cosmetic. Section 5.2, l. 520.** The superadditivity of Xi is stated for disjoint cubes, but the bound Y <= CK^C uses it for the sets E_R. Replace "for disjoint cubes $E_j\subset E$." by
```latex
for disjoint cubes $E_j\subset E$, and also for disjoint measurable sets $E_j\subset E$ if $\Xi(E_j)$ is defined in the same way.
```

## 3. Quoted results

- **[I] (Part I):** opened and compared: Theorems 1, 2(b), 3, Corollary 4(b), Lemmas 2.1, 2.2, 2.4, 3.4, 5.1, 6.2, 6.3, 6.5, Sections 1.4, 2.1, 2.4, 5.3, 5.4, 6.4 (a)-(c), 7.1, 7.2, 7.3, 8 (item 1), formulas (2.5), (2.9), (3.2). All numbers and all uses are right. Lemma 5.1 and Section 5.3 do not depend on a computation.
- **[2, Theorem 2] (one weight, companion paper):** opened; (a) is the statement used for p >= 2.
- **[LN]:** arXiv version opened; Theorem 13.2, Lemma 6.6, Section 14 (the question), Theorem 17.1 as quoted.
- **Sheet, new credit [Ler20, Lemma 2.4]:** opened (arXiv:1910.07245v1); it is the L log L inequality on a cube with all Riesz transforms, as the sheet says.
- Bibliographic data of the four published references of the paper ([1], [3], [4], [5]) and of [Ler20] on the sheet agree with Crossref. (STATUS.md speaks of five published references; the paper has four.) Not opened: the full texts of [LOPTT], [GT], [Bur]; only standard facts are used (boundedness without weights, square function).
- The sheet's sentence on flat weights agrees with `constructor_A5.md`, Theorem 8 (same definition, same two bounds, eta_0 depends only on n and m). I read the step from Theorem 7 to Theorem 8, not the proof of Theorem 7.

## 4. Own tests (folder n028_AUDIT_paper_dw2_2_code; no part of a proof)

- `exponents_own.py` (exact fractions, 60000 random exponent vectors, m = 2 to 8, with ties and boundary cases; 10000 of them with all index sets I): (1.4), e(I) >= e, kappa(I) >= n, the equivalences of Corollary 2, Corollary 4, the sheet's "min eps_k = eps_1 if p_min <= 2", the proof of Theorem 1(b), and the example table. All true.
- `lemmas_test.py` (260 random dyadic trees of depth 11, n = 1): attempts to refute Lemmas 3.1, 3.2, 5.1, Lemma 3.3(a) and (5.2). No violation: Lemma 3.1 at most .41 of the bound, Lemma 3.2 quotient at most 1.17, Lemma 5.1 packing at most .99(1+log_2 of the threshold), (5.2) at most 1.000. (In Lemma 3.3(a) the sets U_D were empty in all these trees, so only the norm bound was tested; sigma(U_D) <= sigma(R)/2 rests on the proof.)
- Consistency of the examples with the upper bounds: (2.11) and Lemma 5.2(b) with a = K, Y = J ask for N_2 >= cK and N_2 >= cKJ^{T-1/2} up to logarithms; Proposition 4.1(ii) has N_2 <= CKJ^{T-theta}L^T, so both are met. For s = 1 and s = m the three formulas are those of [I, Propositions 5.4 and 7.1].
- `apply_fixes.py` inserts the texts of Section 2 into copies: no LaTeX errors, no undefined references, 15 pages (paper) and 27 pages (sheet).

## 5. Optional improvements

- **O1.** Section 7, item 1: "for $n=1$ the number $2/q_{m+1}$ in $\fe$ can be replaced by $2/\max_{i\le m}p_i$" is true, but no reason is given. Add: "(for $i=M$ one gets the exponent $2m-1+2/p'$ as in \I{Section~6.4}, and $2/\max_{i\le m}p_i<1$, since $\max_{i\le m}p_i\ge mp>2$; the unbalanced intervals lead to families with two spread functions)".
- **O2.** Section 1.1: print the question of \cite{LN} itself, as in Part I: "How much information will be lost on this way? This question is still awaiting its answer because the fit is pretty tight but not perfectly tight."
- **O3.** Section 4: b is the index of a node in Section 4.1 and the number s-T from Section 4.2 on. In step (f) the index is called r; use r in Section 4.1, too.

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Sentence in the acknowledgments: yes, no other name of a company or product, no e-mail address, no undefined reference (paper and sheet). pdftitle agrees with the title. The sheet calls the paper "draft, paper audits pending" (to be changed at the end).
