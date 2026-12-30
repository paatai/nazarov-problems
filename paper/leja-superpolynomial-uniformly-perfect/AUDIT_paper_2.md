Curated by Paata Ivanisvili

# Paper audit 2 (hostile, independent): `paper/leja-superpolynomial-uniformly-perfect` (N162), version 0.91

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (one conclusion drawn from Theorem 2 is too strong, one convention on constants is circular as written, 16 numerical runs are not documented). Cosmetic: 1 in the paper, 3 on the sheet. All theorems, propositions and lemmas are correct as printed; no proof and no number in a proof has to be changed.

- Text read: `EX/n162_paper091/main.tex`, md5 c62217dc404cc824e9ef58ee66a6c72d (1279 lines), `main.pdf`, md5 f52231f3ed4b0a180b7f9a301ef0b194 (28 pages); sheet N162 of the branch head 89780e7a1, md5 34736c8ce0035e8719245ac44a475328.
- Time: 30 December 2026, 10:18 to 10:47 PT. The report of the other auditor was not opened.
- Method: every proof was derived by hand, line by line, with all constants. The six runs of Table 3 and the arc test were repeated with the packaged programs. My own programs (Section 4) treat small models of the set, the lemmas of Section 2 and the corridor.

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1 | VALID | construction, choice of eta_(j+1), factor 2 in Lemma 7.2, both inequalities in (1.2) |
| Theorem 2 | VALID | absolute constants C_1, p_0, kappa_0; n = N+pM-1 does not depend on the sequence |
| Consequences (a), (b) in Section 1.2 | VALID | G(d) <= C d^b; pieces of Leja sequences, separation n^(-C) |
| Sentence after Theorem 2 and its twin in Section 1.3 | VALID WITH FIX 1 | the factor in front of the power |
| Lemma 2.1 | VALID | H(z_1) = log 3, Harnack factor 2, a/12 |
| Lemma 2.2 | VALID | \|(1+s)c-c'\|^2 = s^2+(1+s)\|c-c'\|^2; both cases; all discs lie in \|z\| > 1+d/4 |
| Lemma 2.3 | VALID | p = 2 included; (2.4), (2.5); 4b/3 >= 1 because b > 3/4 |
| Lemma 2.4 (partial layers) | VALID | product (b^(p-1)/a)(a/12)B_0^gamma_0, b^(p-1) >= 1/2; (2.7) |
| (3.1)-(3.5), Lemma 3.1, (3.16), (3.17) | VALID | (B-1)p >= B; (Delta-2)k >= Delta/2-1+k; constants C_p in (a) independent of G; all cases of (b) with outer clusters and the centre |
| Lemma 4.1 | VALID | positive measure on the half circle, variation 4 pi, error C M^2 |
| Lemma 4.2 | VALID WITH FIX 2 | root of order N_I, winding numbers, N zeros of degree N |
| Lemma 4.3 | VALID | the complete layers cancel, every other site occurs at most once |
| Lemma 4.4 | VALID | C_a independent of theta, Delta, p, G; (4.30)-(4.32); differences of tau_I for all pairs |
| Lemma 5.1 | VALID (cosmetic 4) | finitely many pairs (V,F) up to similarity, independent of M and mu |
| Proposition 5.2, Steps 1-6 | VALID | see Section 2 |
| Lemma 6.1 | VALID | see Section 2 |
| Proposition 6.2 | VALID | 2M - M/4 - M/4 - 5 log M - C >= M |
| Lemma 6.3 | VALID | no constant depends on p |
| Lemma 7.1 | VALID | (3.3), (3.4) for the outer trees; 16 rho <= kappa' eta^2; the two cases for b in part (c) |
| Lemma 7.2, Remark 7.3 | VALID | compactness; components have diameter <= eta_j + 4 eta_(j+1) |
| Remark 2.5, Section 8, Table 3 | CORRECT, fix 3 | all six runs and the arc test reproduced |

## 2. The points named in the task

1. *Can a later stage spoil an earlier one?* No, at both levels. Inside Proposition 5.2 every step uses only the state (lambda,S) at the time of the return, and (b) for the last return gives (5.2). In the proof of Theorem 1 all changes after the stage j have a sum of at most (4/3) eta_(j+1) <= 2 eta_(j+1), and Lemma 7.2 was applied to K^(j) with exactly this radius before K^(j+1) was built. So the limit K itself keeps the inequality for n_j, with the factor 2.
2. *Potential theory.* (4.3): Fourier coefficients of a nonnegative function; (4.5): 4(1/15 + small) <= 0.3. Harnack: factors 2 (Lemma 2.1), 7/3 (Step 1), 3/7 (Step 2), 9 (Step 6: (5/3)*3 = 5 is enough). Step 3: the recursion needs Lemma 5.1 only with m = 1, so the factor 1-c is the same for all layers; the sum in (5.12) converges geometrically. Step 4: the quadratic lower bound for E meets the linear bound C(1+k*) from (5.10); the passage over many layers costs nothing, because circular means of a subharmonic function increase. Step 5: the unvisited leaf gives log N_I >= 4 log M, while all other terms depend on k_1 only.
3. *Order of the constants.* eps_0; theta(eps_0); Delta(eps_0); B; p; G; outer clusters; k_0; k_1; M. No circle, if the constants in front of eps_1 are absolute (fix 2). In Step 6 log 1/theta cancels and Delta > 2 C_a is enough.
4. *Corridor (Lemma 6.1).* (M + 1/2) log X + log 1.9 <= M log X + 1 holds because log X <= log 2. The rectangles stay in W if alpha <= log(1.95/1.9) = 0.0259; this is true, since B_0 >= 24 e^10 in the proof of Lemma 2.4 and p >= B. C_1 = (B/2) log(1/c_4).
5. *Counting.* N_0 omega_I <= N_I <= N_0 omega_I + 1, N <= 2 N_0, n = N + pM - 1 <= 2N.
6. *Quotation.* The passage of arXiv:2111.04607 (Section 2, page 5) is quoted exactly. It is right that it is no conjecture, that the first statement of the source extends to the plane by Totik's theorem, and that the second one does not.

## 3. Necessary changes

**1 (minor). Section 1.2, after Theorem 2 (line 104), and Section 1.3 (line 119).** Theorem 2 gives for each set one number n. It does not exclude bounds C_K n^A with one exponent A for all these sets and a factor C_K that depends on K. So "the exponents are not bounded" is not proved. What follows is that no bound C n^C with one number C holds for all sets with the constant kappa_0 (these sets have a diameter of at most 2, so Lambda_n >= e^M/2; and Lambda_n does not change under similarities). The same sentence is on the sheet (line 125).

OLD:
```latex
So the exponent in a polynomial bound cannot be controlled by the constant of uniform perfectness.
```
NEW:
```latex
So there is no bound $\Lambda_n\le Cn^C$ $(n\ge1)$ with a number $C$ that depends only on the constant of uniform perfectness.
```
OLD:
```latex
Theorem~\ref{t:finite} says that the exponents are not bounded if $p\to\infty$, although all these sets are uniformly perfect with the same constant $\kappa_0$.
```
NEW:
```latex
By Theorem~\ref{t:finite} the numbers $C$ in the bounds $\Lambda_n\le Cn^C$ $(n\ge1)$ for these sets are not bounded if $p\to\infty$, although all these sets are uniformly perfect with the same constant $\kappa_0$.
```

**2 (minor). Section 4.1, line 542.** By Section 1.5 the letters C_a may depend on eps_0. Then "eps_1 = C_a eps_0 log(1/eps_0)" need not be small for small eps_0, but Lemma 4.2 and (4.18)-(4.20) use that eps_1 and C_a eps_1 are small. The proof gives absolute constants here (numerically the constant in (4.4) is about 0.7); this has to be said.

OLD:
```latex
This has two consequences. First, with $\varepsilon_1=C_a\varepsilon_0\log\frac1{\varepsilon_0}$
```
NEW:
```latex
This has two consequences. In this formula and in all products $C_a\varepsilon_1$ below the constants $C_a$ are absolute, so that $\varepsilon_1$ and $C_a\varepsilon_1$ are small if $\varepsilon_0$ is small. First, with $\varepsilon_1=C_a\varepsilon_0\log\frac1{\varepsilon_0}$
```

**3 (minor). Section 8, last sentence.** The folder `code` contains the commands and the output of the six runs of Table 3 only. The statements on 22 runs (18 as predicted, all 14 with p <= 8, margins 0.31 and 0.37) cannot be checked by a reader. Best: add a file with the parameters and the output of all 22 runs. If this is not possible:

OLD:
```latex
The programs are contained in the folder \texttt{code} that belongs to this paper.
```
NEW:
```latex
The programs, and the commands and the output for the six runs of Table~\ref{tabnum}, are contained in the folder \texttt{code} that belongs to this paper; the other $16$ runs are not recorded there.
```

**4 (cosmetic). Proof of Lemma 5.1, line 810.** For mu = M the set V is {|z| > r-hat_(M-m-1)}, also if M = m. So the central cluster never occurs.

OLD:
```latex
and the outer clusters (and the central cluster if $M=m$), and they do not depend on $M$ for $M>m$.
```
NEW:
```latex
and the outer clusters, and they do not depend on $M$.
```

## 4. Own examples and programs

- *Small models of the whole set* (my own Python and C++ code; four candidate points in each leaf, random starting point, in two models also three outer clusters as in Section 7): (p,M,X,d) = (6,5,1.9,0.5), the same with outer clusters, (8,5,1.7,0.6) with outer clusters, (4,8,2,0.5), (8,6,1.6,0.7); N = 9513, 24039, 38233, 27415, 36191 leaves. In all five models the first pM returns are in the main clusters, once in each, layer after layer; at each return all leaves of the layers <= lambda+1 have been visited; n = N+pM-1; the height of the centre, log(||w_n||/|w_n'(x_k)|) + log(1/delta), agrees with d(M-1)+beta_(I_0) up to 1.9.
- *Section 2, complete search over all subsets S* for p = 2, 4, 6, 10, 12: min |v|/a = 0.22 in Lemma 2.1 (bound 1/12); left side of (2.6) = 0.63 B_0 to 1.0 B_0; quotient in (2.7) at most 0.33 (bound 12); neighbours at most 9.5 d_c apart (bound 6 pi).
- *Corridor* (capacity matrix, p = 16 to 128, B = 4 and 8): the slope of log(1/omega_(I_0)) per layer is 0.52 to 0.73 times B/sqrt p, as in Lemma 6.1. Without the gap it is 1.3 to 1.9 per layer for all p, as Section 1.4 says.
- *(4.3), (4.4)* for random systems of six discs: |a_k| at most 0.08 of the bound; constant in (4.4) about 0.7.
- *Packaged programs:* all six lines of Table 3 reproduced exactly, also the last one (site 14 of 16 in the layer 0 comes as return 18, after two returns in the layer 1); arc test: e^gain/B_0 between 0.60 and 0.62 for all 12 pairs, as in Remark 2.5.

## 5. Literature, sheet, formal points

- *Opened:* arXiv:2111.04607 (Theorem 1, Lemma 2, the inequality for L_(k,n) at an arbitrary point x of K, pp. 562-563 of Carleson and Totik as quoted there), arXiv:2607.01836v2 (Theorem 1.1; exponents), the companion papers [PC], [PL], [PS] (Section 2.3, Corollary 5, open question (a)), [PG] (Theorems 1 to 3, open question (a)), arXiv:1607.02006 (Ounaies). All are described correctly. *Not opened* (no access): Totik 2023, Taylor-Totik, Carleson-Totik, Pommerenke; the statements used agree with the quotations in the two preprints above and with the abstracts. Journal data agree with Crossref where it has the item.
- *Novelty:* a search on 30 December 2026 (arXiv list for "Leja" and "Lebesgue", web) shows no earlier example of superpolynomial growth on a uniformly perfect set.
- *Sheet N162:* statement, answer, consequences, outline and numbers agree with the paper. To change: line 125 "The theorem says that the exponents are not bounded for sets with the same constant of uniform perfectness" as in fix 1; the comment in line 15 ("hostile audit 2 not yet complete") is out of date; line 301 "draft, paper audits to come" after acceptance. (Line numbers of the version at 89780e7a1. The sheet was extended in the meantime by results that do not belong to this paper, commit 7153bc7e8; I compared the difference: the part on the Main Theorem is unchanged. The new blocks were not audited.)
- *Figure 1, Tables 1-3:* the angles in Figure 1(a) are those of (2.2) for p = 16; Table 1 has the right order; Table 3 agrees with the output.
- *Formal:* first page, pdftitle, pdfauthor and acknowledgments as prescribed; no names of companies, no e-mail addresses; no undefined, double or uncited references. One line on page 25 is about 3 pt too long.

## 6. Optional improvements

1. Section 1.3: [PL] also has polynomial growth for uniformly perfect subsets of convex arcs with chord directions in an angle of size pi/4, even with a dense set of corners; it could be added to the list.
2. Section 6.1: write the condition alpha <= log(1.95/1.9) explicitly.
3. Proof of Lemma 6.1, end: say that C depends on p here (sites far from the corridor have a much smaller harmonic measure than the centre), so that "large M" in (6.1) depends on p.
4. Section 8: name the margin of the runs in Table 3 (gain minus d) in a column.
