Curated by Paata Ivanisvili

# N162: paper audit 1 of `paper/leja-all-compact-sets`, version 0.9, and of the sheet

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 1 (M1, formula (1.6) in the section on ideas; the same on the sheet, S1). Cosmetic: 5 (C1 to C5). Optional: 2. None of them is in a proof.

- Read: `main.tex` at commit 1eafa9aae, md5 55bd4de6554bb777cc4ea5e9218ad6b5 (773 lines), `main.pdf`, md5 0d7bc9044b934573f0b03da2cc04a858 (15 pages); sheet at 62cf844aa, md5 c99c08b2e705a57a92408434dc35c4ad.
- Time: 11:54 PT, 30 December 2026. Automated reader. I did not open `n162_AUDIT_paper_all_2.md`.
- **All proofs are complete and correct, also those that only one reader had seen.** I derived every step with its constants. No theorem, lemma, proof or number of a statement has to be changed. One displayed inequality in the section on ideas says more than the proof gives (M1).

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1 (i), (ii), (iii) | VALID | scaling; minimum principle near the nodes in D(x_l,100 eps); (iii) with delta_n/n; no regularity of K is used; finite K with more than n points is allowed |
| Corollary 2 (i)-(iv) | VALID | separation 2 tau d/e >= tau d/2; (5.3) in the discs, in the bounded components, for dist <= 2d and in O (harmonic at infinity); area integral 2 pi eps^2, at most 64 r^2/delta^2 discs |
| Corollary 3 | VALID | 2d = (An)^{-1/b}; n >= 3 |
| Theorem 4(a) | VALID | also for finite K; h_n[k] with the weight; V <= 2 sqrt n |
| Theorem 4(b), (c) | VALID | m(r_i/r_i' - 1) >= 2; 4R^2 < n <= 9R^2; K_o: complement connected, length, the points avoid the gaps, 2^{p^2-4p} >= 2^{p^2/2} for p >= 8 |
| Corollary 5 | VALID | separation of a weighted sequence, starting point |
| Corollary 6, Remark 6.4 | VALID | K = {y_0,...,y_q} in Theorem 4(a); D/Delta = 4R and 2^{3p-2} |
| (1.6), Section 1.4 | VALID WITH FIX | the middle term C H/lambda is not what Lemma 4.2 gives (M1) |
| Lemma 2.1 | VALID | 12/13 log 50 = 3.611 > log 25 = 3.219; infimum at infinity |
| Lemma 2.2, (2.5) | VALID | inverse matrix; lambda_s >= log(100/delta) >= lambda |
| Lemma 2.3(a), (b), (c) | VALID | both computations of B; t = j in (b); 4 lambda |
| Proposition 3.1, Lemma 3.2, (3.6), (3.7) | VALID | signs of all omitted terms |
| Proposition 4.1, Lemmas 4.2, 4.3, 4.4 | VALID | see Section 4 |
| Lemmas 6.1, 6.2, Proposition 6.3 | VALID | both cases of 6.2(c); s' = 0, same circle, other circle |

## 2. Fixes, with exact replacement texts

### M1 (minor). Section 1.4, formula (1.6), line 188

The proof does not give the middle term. By Lemma 4.2 the sum is at most a constant times Y = 1+(H+lV+Gamma)/lambda, where Gamma = sum (n-t)p_t c_t is the gain in (3.7). Gamma is bounded by C lambda V, see (4.1), but not by C H. I do not claim that the bound C H/lambda is false; it is not proved, and it is not used: the rest of the paragraph needs only the bound C'V.

Old:

```latex
\E\sum\frac{p_t}{p_l}\le C\,\frac H\lambda\le C'V ,
```

New:

```latex
\E\sum\frac{p_t}{p_l}\le C'V ,
```

### C1 (cosmetic). Section 1.4, paragraph before (1.6), line 184

This is exact for tau = 1 only. In (3.2) the term h_t[t] costs at most l = log(1/tau) for each visited node, see (3.6). The conclusion H <= C lambda V is correct.

Old:

```latex
which lies between $\lambda$ and $4\lambda$, and nothing else costs anything.
```

New:

```latex
which lies between $\lambda$ and $4\lambda$, and at most $\ell$ because $\tau$ may be less than $1$; nothing else costs anything.
```

### C2 (cosmetic). abstract, third sentence, line 40

For n = 2 the number log log n is negative. For n >= 3 the sentence is correct as it stands, also with diam K/delta_n in place of e diam K/delta_n: four points of the plane have diam K/delta_n >= sqrt 2, so the factor e goes into the constant.

Old:

```latex
We show that the exponent $n-1$ can be replaced by $C\log^2n\,\log\log n$ with an absolute constant $C$,
```

New:

```latex
We show that for $n\ge3$ the exponent $n-1$ can be replaced by $C\log^2n\,\log\log n$ with an absolute constant $C$,
```

### C3 (cosmetic). sentence before Theorem 1, line 69

The same point; this is the exponent of the theorem.

Old:

```latex
The following theorem replaces the exponent $n-1$ by $C(\log n)^2\log\log n$.
```

New:

```latex
The following theorem replaces the exponent $n-1$ by $C(\log n)^2\log(2+\log n)$.
```

### C4 (cosmetic). Theorem 4(c), line 149

The constants C (length) and c (in the last formula) are not introduced in (c).

Old:

```latex
\textup{(c)} There is a continuum $K_\circ\subset\C$ with the following properties.
```

New:

```latex
\textup{(c)} There are a continuum $K_\circ\subset\C$ and absolute constants $c>0$ and $C$ with the following properties.
```

### C5 (cosmetic). Section 7, item 3, last sentence, line 734

(3.4) is written for sequences without weight. The reason for the sentence is that the same inequalities hold for the weighted sequences of Theorem 4(c), see Section 6.1.

Old:

```latex
By Theorem~\ref{t:w}\,(c) a proof of polynomial growth for $K_\circ$ has to use more than the inequalities \eqref{lev}.
```

New:

```latex
The inequalities \eqref{lev} hold for weighted Leja sequences, too, see the proof of Theorem~\ref{t:w}\,(a). So by Theorem~\ref{t:w}\,(c) a proof of polynomial growth for $K_\circ$ has to use more than these inequalities.
```

## 3. Optional

**O1.** Remark in Section 4.5: K may be finite (remark 7 of the hostile audit of B7), line 531. Old:

```latex
\begin{remark}
The bounds hold for all pairs of indices up to $n$ at the same time:
```

New:

```latex
\begin{remark}
The proof uses only the points $x_0,\dots,x_n$ and the numbers $\norm{w_t}$, $t\le n$; so it holds for finite sets $K$ with more than $n$ points, too. The bounds hold for all pairs of indices up to $n$ at the same time:
```

**O2.** Section 1.3: why weighted sequences have a trivial bound with this exponent, line 138. Old:

```latex
For weighted sequences the exponent $n-1$ of the trivial bound can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```

New:

```latex
For weighted sequences the trivial bound has the exponent $n-k-1$ and the additional factor $\tau^{-1}$, by \eqref{wleja} at the index $k$. This exponent can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```

**S1 (sheet N162, line 149), minor, twin of M1.** Old:

```latex
This implies $\E\sum p_t/p_l\le CH/\lambda\le C'V$,
```

New:

```latex
This implies $\E\sum p_t/p_l\le C'V$,
```

Each old text occurs exactly once in its file. With all changes the paper compiles without warnings and keeps 15 pages and all numbers of statements and formulas.

## 4. The points of STATUS.md

1. *Lemma 2.1.* W(z_0) = -a log 25 gives a <= 0, W(x_i) = u[i]+m-a log 50, Harnack factor 48/52. The set F with the point infinity is connected; for sum a_i < 0 the function tends to plus infinity, for sum a_i = 0 infinity is an interior point.
2. *Lemma 2.3.* B = c_t - lambda_t p_t and B = c_t - G_t(j); for t = j the first sum in (b) is c_j - lambda_j by (2.4), which is the same formula with p_j = 1.
3. *(3.3), (3.7).* Lemma 3.2 is used for h_a at indices i >= b > a only; the omitted terms (first sum, all h_t[i] with i > t) are nonnegative.
4. *Section 4.1.* The pair (j,n) is extremal among all pairs up to N; the chain lives on x_0,...,x_n; kappa and 1/N belong to N >= n. All bounds need only n <= N.
5. *Lemma 4.4.* In (4.2) only consecutive visited blocks are compared; the oscillation inside a block is v_i^+ - v_i^-, and it telescopes. 5.5 kappa + Lambda kappa is enough.
6. *Elimination of Y.* x <= alpha+gamma sqrt x gives x <= 2 alpha+gamma^2; log_2 245 = 7.94; y <= 24+4 log beta+6 log kappa; H <= 196 beta^2 lambda kappa I. The dependence (1+l)^2 log(2+l) is correct.
7. *Theorem 1(iii):* only delta_n and (i). 8. *Section 5:* correct, see the table.
9. *Theorem 4(a) for finite K, Corollary 5:* correct. 10. *Proposition 6.3:* alpha = 1 needs m(rho-1) >= 2 and holds, since rho-1 >= 1/(2R-1); alpha = p needs |zeta| >= 3 and holds, since the ratio is at least 4.
11. *Literature:* see Section 5.

**Numerical tests of my own** (evidence only). 60 random sets and 25 greedy sequences (tau = 1, 0.5, 0.05; three kinds of sets; 61 points): pi > 0, lambda_s/lambda between 1.57 and 3.993; errors in Lemma 2.3(a), (b), (3.2), (3.3) at most 4.3e-14; no violation of Lemma 3.2, (3.6), (3.7). 400 further random sets: 0.065 <= c_s and c_s/(2 lambda) <= 0.9973. The two programs with their output can go into `code_audit1/` in the merge. The programs of the paper give exactly the printed output.

**The source texts B7.** I read the claims of version 2, the table and the seven remarks of the hostile audit, and the verdicts of the blind report; I did not compare the proofs of B7 line by line, because the paper is self-contained and I derived its proofs from the paper alone. The statements agree: the paper has log(2+log n) where B7 has log(2+L_n log n), as the blind reader found, and this follows from the choice eps = delta^2/100. Of the seven remarks, 3 (dependence on l) and 6 (reference [CT, pp. 562-563]) are carried out; 1, 4 and 5 are settled by the new formulation (diam K is explicit in Theorem 1; V and X(k_1,k_2) run over all visited indices, and the indices with p_t < 1/N contribute at most 1 to V; the extremal pair of Section 4.1 has n <= N with kappa and 1/N taken for N); 7 (finite K) is stated in the introduction, see O1; 2 concerns a sentence that is not in the paper.

## 5. Introduction, literature, sheet, formal points

- Opened and compared: [AN] (Key Lemma, I_tau, Section 5: the elementary bound uses the triangle inequality only, so it holds in the plane), [NJ, Section 3] (the sentence is there), [JWZ, Theorem 2.1] (Q = |x|^alpha, alpha > 1), [Po, Theorem 1.1, Section 3.1], [Ch, Theorem 2.2] (2^{sigma(k)}), [PS, Theorem 4, Corollary 5, Section 2.3, Section 8] (dyadic blocks and dyadic classes are there), [PC] (separated points with log I_1 >= c log^2(D/Delta)), [PD] (abstract), [PX]. All are described correctly. The credits are careful.
- Not opened: [CP], [CT], [TT], [To] (for the last two the abstracts agree). Crossref confirms the data of [CP], [Ch], [JWZ], [NJ], [TT], [To]; [CT] was not found there, so its data are not confirmed by me.
- **Sheet N162:** the theorem on the upper bound (n >= 3), the idea of the proof (except for S1), the credit, the note in the result on all regular sets and open question 2 agree with the paper. After the merge three places are out of date: "15 pp.; draft, paper audits to come", "This version of the proof has had one reader so far", and "for (window) this has had one reader so far".
- A new build gives exactly the same text; 15 pages, no warnings; author line, pdfauthor and acknowledgments sentence correct; no names of companies or products elsewhere, no e-mail addresses; 14 references, all cited.
