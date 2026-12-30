Curated by Paata Ivanisvili

# N191: paper audit 2 of `paper/packing-cantor-sums-exceptional` ("Packing measure of sums of Cantor sets: exceptional sets of dimension zero")

**VERDICT: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2. Cosmetic: 4. I derived every proof line by line and found no wrong step. No theorem, constant or number has to be changed.

- main.tex md5 691eb3e314bbb581d44f1eb12f72661a, commit 2fa3287e9, 12 pages.
- Time: 29 December 2026, 23:40–23:52 PT. The report of the other paper auditor was not opened. The target folder was opened only after my own reading (AUDIT.md only).
- All replacements are in `n191_paper_audit2_code/fixes.py`; each old text occurs exactly once; the result compiles (13 pages, no undefined references, no overfull boxes, label numbers unchanged).

## 1. Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1.1 | VALID | Borel set E contains the exceptional set; (5.1); interval of length C a^m in lambda; Fatou |
| Theorem 1.2 | VALID | fix 1 concerns the order of the choices of j_0 and of the measure; the proof is right |
| Corollary 1.3 | VALID | the example with E_K: fix 2 |
| Definition 1.4, (1.2), (2.1)–(2.5) | VALID | ranges of U, V; C_0 = 3+lambda+w_+; P([c]); weight 2^{(2+alpha)h(rho)m} |
| Lemma 2.1 | VALID | Vitali for Radon measures, outer measure; covers: fix 5 |
| Lemma 3.1 | VALID | both cases, opposite signs, lambda_jk in W, exponent k(n)-k-m' bounded by 1+log(w_+/lambda)/log(1/b), uniform on compact sets; also tested by brute force |
| Theorem 1.5 | VALID | mu(A_n) >= 2^{-H(1+N_1)}, Markov on A_n, limsup, Z is Borel |
| Lemma 4.1 | VALID | (i) all n; (ii) Hochman 1.7, 1.8: infinitely many n for b, all n for a |
| Lemma 4.2 | VALID | model of [Sh, Lemma 7.1], weights p, (1-p)/2, (1-p)/2, p > 1/3; uniform in y; transfer from Y to compact sets with the atom p^{l'} |
| Proposition 4.3 | VALID | p^{1+alpha} = a^{s_p}; epsilon = rho log g/(2 log(1/a)); uniform in j and lambda |
| Remark 5.1 | VALID | |
| Lemma 6.1, Proposition 6.2 | VALID | eta = 1/(1+tau); arc depends on c only; sum over m <= A log N |
| Lemma 6.3 | VALID WITH FIX | fix 1: j_0 depends on a and I only |
| Remark 6.4 | VALID | |
| Theorem 1.7 | VALID | first and second part; N/2 good n remain |
| Lemma 8.1, Theorem M | VALID | seminorm and Northcott; [BMS, Theorem 9.4] for real fields |
| Lemma 8.2 | VALID | 4M+1 gaps for at most 4M positions; R gamma = 1 gives d <= E_M; C_5 does not depend on C_M |
| Lemma 8.3, Theorem 1.6 | VALID | number of bad n; N < N_0; also tested numerically |
| Section 9 | VALID | a = (sqrt3-1)/2; E_{a,b} is invariant under a and 1/b, so empty or dense; s(1/4,1/5) = 0.9307 |

## 2. Issues with replacement texts

**Issue 1 (minor). Lemma 6.3 and Section 6.3: dependence of j_0.**

Lemma 6.3 introduces the measure first and then says "There are j_0 and C". So, as printed, j_0 may depend on the measure. In Section 6.3 the order is the opposite: j_0 is fixed ("let j_0 be large"), T_n, A_N and the set E are defined with it, and then a measure on E is chosen. This would be a circle. The proof of Lemma 6.3 shows that there is none: j_0 is only used for C^{-1}j <= k <= Cj and for k/b-C >= k, and both depend on a and I only. The statement has to say this.

*(1a), line 377.* Old:
```latex
There are $j_0$ and $C$ such that for all $j\ge j_0$, $m\ge1$ and $\rho\in(0,\frac12]$
```
New:
```latex
There are $j_0$, which depends only on $a$ and $I$ and not on $\varrho$, and $C$ such that for all $j\ge j_0$, $m\ge1$ and $\rho\in(0,\frac12]$
```

*(1b), line 394.* Old:
```latex
Let $I$ be one of them, and let $j_0$ be large.
```
New:
```latex
Let $I$ be one of them, and let $j_0$ be the number of Lemma~\ref{l:trans} for $I$; it does not depend on the measure that is chosen below.
```

**Issue 2 (minor). Section 1.2, the example after Corollary 1.3.**

Corollary 1.3 needs pi(B(x,r)) <= C r^beta for the image of H^{delta_K} under alpha -> a^{1/alpha}. The text only gives 0 < H^{delta_K}(E_K) < infinity, and the change of variable is not mentioned. The upper regularity holds, since E_K is the limit set of a finite conformal system with the open set condition (sheet N191, item (7), uses this), and the map is bi-Lipschitz on [1/(K+1),1]. Also a < 1/3 is not repeated, while the next sentence speaks of all a < 1/2.

*(2), line 96.* Old:
```latex
and so $0<\cH^{\delta_K}(E_K)<\infty$ \cite{MU}. For $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair
```
New:
```latex
and so $0<\cH^{\delta_K}(E_K)<\infty$ and $\cH^{\delta_K}(E_K\cap B(x,r))\le Cr^{\delta_K}$ for all $x$ and $r>0$ \cite{MU}. The map $\alpha\mapsto a^{1/\alpha}$ is bi-Lipschitz on $[\frac1{K+1},1]\supset E_K$. So for $0<a<\frac13$ and for $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair
```

**Issue 3 (cosmetic). Section 1.2, after Theorem 1.2.**

The set in the theorem contains only the b with d_a+d_b < 1; "dense" refers to this interval.

*(3), line 88.* Old:
```latex
contains the countable dense set of all $b$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}.
```
New:
```latex
contains all $b$ with $d_a+d_b<1$ for which $\log b/\log a$ is rational \cite[Proposition~3.2]{I1}; they form a countable dense subset of $\{b:d_a+d_b<1\}$.
```

**Issue 4 (cosmetic). Section 1.5.**

The letter h is the binary entropy in Section 2, and the weight in (2.5) is 2^{(2+alpha)h(rho)m}, not e^{h(rho)m}.

*(4), line 153.* Old:
```latex
The remaining configurations have a total weight $e^{h(\rho)m}$ with $h(\rho)\to0$, and so
```
New:
```latex
The remaining configurations have a total weight of at most $2^{(2+\alpha)h(\rho)m}$, where $h$ is the binary entropy and $h(\rho)\to0$ as $\rho\to0$, and so
```

**Issue 5 (cosmetic). End of the proof of Lemma 2.1.**

The definition of the packing measure uses covers, not decompositions.

*(5), line 201.* Old:
```latex
If $Z=\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge2^sT^{-1}\sum_i\nu(E_i)\ge2^sT^{-1}\nu(Z)$.
```
New:
```latex
If $Z\subset\bigcup_iE_i$, then $\sum_i\cP^s_0(E_i)\ge\sum_i\cP^s_0(E_i\cap Z)\ge2^sT^{-1}\sum_i\nu(E_i\cap Z)\ge2^sT^{-1}\nu(Z)$.
```

**Issue 6 (cosmetic). Section 6.3: why the sets G_tau are Borel sets.**

One half-sentence is missing.

*(6), line 404.* Old:
```latex
These are Borel sets, and we claim that $\varrho(\bigcup_\tau G_\tau)=1$.
```
New:
```latex
These are Borel sets, because \eqref{e:sep} is a closed condition on $b$ for given $R$ and $n$, and $\alpha(b)$ is continuous. We claim that $\varrho(\bigcup_\tau G_\tau)=1$.
```

## 3. Optional improvements

1. Section 9.1: Theorem 1.2 holds, with the same proof, for every a in (0,1/2) for which the first inequality in (1.1) holds for *all* n with some R, for example for algebraic a that are not roots of polynomials with coefficients in {-2,...,2}. Lemma 4.1(ii) uses no other property of a < 1/3.
2. Proof of Lemma 4.2: the dilation is called S_y, while S_lambda(j,m) is the weighted sum and (S) the separation condition. Another letter for the dilation would help.
3. Section 2.2: besides [TT, Theorem 5.4] one can cite [Ma, Theorem 6.11], which is easier to find.

## 4. Sheet N191 (problem.tex, md5 7eec8badf3d0f85446dff4452383b2f7)

Items (11), (12), (13) agree with Theorems 1.1, 1.2, 1.5–1.7 (the paper has the weaker condition (S) in place of a, b < 1/3 in 1.1 and 1.7). Items (7) and (9), which the paper quotes, say what is quoted. No wrong sentence found. When both paper audits are finished, two status phrases have to be changed: in the block "Our progress" `second paper (draft) for items (11)--(13)`, and at the end `draft, paper audits pending`.

## 5. The four points of the task

1. *Criterion.* The factor 2^{n+k(n)-j-k-3} and the exponent k(n)-k-m' were recomputed. The exceptional indices are removed by the event A_n, which costs only the factor 2^{-H(1+N_1)}, because N_jk vanishes if omega_j = omega'_k. No irrationality is used. Brute force (`lemma31.py`: six triples (a,b,lambda) with n = 4, four of them also with n = 6, 1500 random points each): no violation; mean of N_jk at most 0.70 of the bound.
2. *Few nonzero digits.* Weight at most 2^{(2+alpha)h(rho)m}. For the parameter lambda: interval of length C a^m. For the parameter b: F' >= k. For depths m <= A log N: discrepancy, with A chosen before rho. Sparse configurations: `alive.py` counts the indices j that are alive at n (pairs (1/4,1/5), (1/8,1/3), (1/4,1/9), M = 1, 2): median and 90 % quantile are the same for N = 125, 250, 500, 999.
3. *Uniformity.* [Sh, Theorem 1.11] is uniform in x, and Y = [gamma_2/gamma_1, 1/gamma_1) is exactly the parameter range of [Sh, Lemma 7.1]. Proposition 4.3 is used for each b separately, so no uniformity in b is needed there. Proposition 6.2 is uniform for b in G_tau. The only flaw is issue 1.
4. *Measurability.* The sets E in Sections 5 and 6.3 are Borel sets that contain the exceptional sets; that the exceptional sets themselves are Borel is not claimed and not needed.

## 6. Sources

- **Opened** (arXiv): [NPS] (quotation verbatim, Theorem 4.1), [Er] (Theorem 2.13), [Sh] v3 (Definition 6.1, Theorem 1.11, Lemma 7.1, Theorem 7.2 with proof), [Ho] (Theorems 1.7, 1.8), [ShSo] (Theorem E), [Or], [Po] v12, [BMS] (Theorem 9.4); in the repository [I1] (Theorem A, Proposition 3.2), [I2] (its Lemma "diameter" is the extension of [H1, Lemma 4.3]), [N191].
- [PSS, Proposition 1.3] was seen only through arXiv:1204.2121, (1.11); [H1] only through [I2].
- **Not opened:** [BG], [KN], [Ma], [Mat], [MU], [TT] and the text of [PSS] and [H1]. [TT, Theorem 5.4] was confirmed by an auditor of the first paper on N191. The numbers [Ma, 2.8, 8.8] and [KN, Chapter 2, Theorem 2.5] agree with my memory; they should be looked up once.
- Bibliographic data of Er, Or, PSS, ShSo, TT, NPS, Mat, MU, Ho, Sh confirmed by Crossref. One web search: no earlier result with exceptional sets of dimension 0 for packing measures of these sums. This is not an exhaustive search.
- Credits: the averaging argument (PSS), the counterpart for s > 1 (ShSo), the comparison lemma (H1, I2) and the empty-or-dense argument (Po) are named correctly. Formal points: title page, pdfauthor, acknowledgment sentence right; no other product names; 19 references, all cited.

## Working notes
- 23:41 PT: read lines 1-262. (1.1)-(1.3), (2.1)-(2.5), Lemma 2.1, Lemma 3.1 (both cases, W, opposite signs, exponent k(n)-k-m' bounded, uniform on compact sets of lambda), Theorem 1.5 (Markov, limsup, Borel set Z), Lemma 4.1 (Hochman 1.7/1.8, shift n -> n-1), (4.1): derived, correct.
- 23:42 PT: lines 256-333: Lemma 4.2 (reduction to eta_{g1}*S_y eta_{g2}, L^q -> Frostman, transfer from Y to compact sets, atom p^{l'}), Prop. 4.3, proof of Theorem 1.1 (Borel sets, Frostman, N_2, (5.1), Fatou), Remark 5.1: derived, correct, provided that [Sh, 1.11, 7.1, 7.2] say what is quoted (to be checked in the source).
- 23:43 PT: lines 333-424 (Section 6): Lemma 6.1 (Erdos-Turan, exponents), Prop. 6.2 (arc mod 1 depends on c only, (6.1), sum over m <= A log N), Lemma 6.3 (F' >= k/b-C >= k, number of k and l, interval), Section 6.3 (Borel sets E, G_tau; union of G_tau has full measure; A = 4/(beta log 1/a) before rho; a^{beta m/2} = N^-2 at m = A log N; pairs (n,m) <-> (j,m); Fatou on G_tau), Remark 6.4: derived, correct.
- 23:43 PT: [Sh] arXiv v3 opened: Theorem 1.11 (uniform in x, general digit weights), Lemma 7.1 (Y = [l2/l1, 1/l1) matches exactly), proof of Theorem 7.2 (hypotheses, separation of both numbers for the same infinitely many n): quoted correctly.
- 23:44 PT: lines 424-530 (Sections 7-9): Theorem 1.7 first part; Lemma 8.1 (seminorm, Northcott, finite type); truncation; Lemma 8.2 (positions l and l/alpha, 4M+1 gaps, l Y <= m, R gamma = 1 -> d <= E_M, R gamma != 1 excluded, C_5 independent of C_M); Lemma 8.3; Theorem 1.6 (L_N, bad n, N < N_0); second part of Theorem 1.7 (|H(n)| <= H and Markov, N/2 good n); Section 9 (a = (sqrt3-1)/2, E_{a,b} invariant under a and 1/b, s(1/4,1/5) = 0.9307): derived, correct.
- 23:44 PT: sources: [NPS] quotation verbatim (arXiv v1, Section 5), Theorem 4.1 (Pisot) right; [Er, Theorem 2.13] right; [PSS, 1.3] seen through arXiv:1204.2121, (1.11); [ShSo, Theorem E] right; [Ho, 1.7, 1.8] right.
- 23:46 PT: sources: [Or] (parameter u, log3/log4, no total overlaps) right; [BMS, 9.4] real field, right; [Po] (dense set for Hausdorff measure, orbit argument) right; [I1] Theorem A and Prop. 3.2 right. Sheet N191 items (7), (9), (11)-(13) agree with the paper.
- 23:47 PT: bibliographic data of Er, Or, PSS, ShSo, TT, NPS, Mat, MU, Ho, Sh confirmed by Crossref; [Sh, Def. 6.1] (nonzero polynomials of degree <= n, coefficients in E-E) matches (S).
- 23:49 PT: own program n191_paper_audit2_code/lemma31.py: brute-force classification of all counted cylinders for 6 triples (a,b,lambda) with n = 4, four of them also with n = 6, 1500 random points each: signs opposite, lambda_jk in W, k >= k(n)-c_2 in the first case, bound for the mean of N_jk: no violation (largest ratio 0.70).
- candidate issues: (1) example with E_K: Corollary 1.3 needs H^d(E_K cap B(x,r)) <= C r^d, text gives only 0 < H^d < infinity; a < 1/3 not repeated; (2) idea of proofs: "e^{h(rho)m}" but h is later the binary entropy and the weight is 2^{(2+alpha)h(rho)m}.
- 23:50 PT: candidate issue (3, minor): Lemma 6.3 says "Let rho be a probability measure on I ... There are j_0 and C": j_0 may depend on the measure; Section 6.3 fixes j_0 ("let j_0 be large"), defines T_n, A_N, E with it and only then chooses the measure on E. The proof of Lemma 6.3 shows that j_0 depends on a and I only (C^-1 j <= k <= C j and k/b - C >= k), so the argument is right, but the statement has to say it.
