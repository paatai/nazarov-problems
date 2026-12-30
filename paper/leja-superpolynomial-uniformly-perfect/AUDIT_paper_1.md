Curated by Paata Ivanisvili

# N162: paper audit 1 of `paper/leja-superpolynomial-uniformly-perfect`, version 0.91, and of the sheet

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2 (M1: Theorem 2 has no normalization and is trivially true as printed; M2: one false sentence in Section 1.3). Cosmetic: 1 (C1). One of the minor points also concerns the sheet (S1).

- Read: `EX/n162_paper091/main.tex`, md5 c62217dc404cc824e9ef58ee66a6c72d (1279 lines), and `main.pdf`, md5 f52231f3ed4b0a180b7f9a301ef0b194 (28 pages); sheet at commit 89780e7a1, md5 34736c8ce0035e8719245ac44a475328.
- Time: 10:33 PT, 30 December 2026. Automated reader. I did not open the file `n162_AUDIT_paper_2.md`.
- **All proofs are complete and correct.** Every step was derived again, with all constants. **Theorem 1 is proved as printed**: one uniformly perfect set K; true Leja sequences (tau = 1); every starting point; every choice of the maximum points; every A; infinitely many n. So the answer to the question about polynomial growth for all uniformly perfect plane sets is no.
- (An earlier file with the name of this report, the audit of `paper/leja-planar-sets`, is byte-identical in the repository: `paper/leja-planar-sets/AUDIT_paper_1.md`, md5 92a65b11af3d07a4242c97f5463300e1.)

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1 | VALID | from Lemmas 7.1, 7.2; 2n^{-j} <= n^{-A} for j >= A+1 |
| Theorem 2 | VALID WITH FIX | M1: add "in the closed unit disc" (the proof gives it) |
| Consequences (a), (b) in Section 1.2 | VALID | compared with [AN] |
| Lemmas 2.1, 2.2, 2.3, 2.4 | VALID | 12 = 9*4/3; both cases of 2.2; (2.8) at both ends of the middle interval; b^p >= 1/2 |
| Remark 2.5 | correct | program run again |
| Lemma 3.1, with the explicit form of (b); (3.16), (3.17) | VALID | all cases k = -1, 0, >= 1, the central and the outer clusters; constants for sites independent of G |
| Lemmas 4.1, 4.2, 4.3, 4.4 | VALID | mu_I >= 0; winding number; counting of the zeros; C_a independent of theta, Delta, p, G |
| Lemma 5.1 | VALID | every use is of this form; C1 in its proof |
| Proposition 5.2, Steps 1 to 6 | VALID | see Section 4 |
| Lemma 6.1, Proposition 6.2, Lemma 6.3 | VALID | 1.95 and 1.9; strong Markov property; 2M - M/4 - M/4; kappa_0 independent of p, G, M |
| Lemma 7.1 with (E1), (E2) | VALID | both conditions hold for small eta; eta, p, N, G', M in this order |
| Lemma 7.2 | VALID | |
| Remark 7.3 (a), (b), (c) | VALID | 4 eta < 5 eta; diameters of the arcs |
| Section 1.3, comparison | VALID WITH FIX | M2 |
| Section 8, Table 3 | correct | lines 1 and 5 computed again: identical |
| Section 9 | correct | |

## 2. Issues, with exact replacement texts

### M1a (minor). Theorem 2, line 94

The quotient |w_n'(x_k)|/||w_n|| is not invariant under dilations: it is multiplied by 1/c if K is replaced by cK. So as printed Theorem 2 is trivial: K = [0,L] with L >= 100 e^M and n = 2 satisfies (1.3) and (1.4) for every Leja sequence, with kappa_0 = 1/2. The proof gives a set in the closed unit disc; this has to be in the statement. Theorem 1 is not affected (K is fixed there, and Lemma 7.1 uses Proposition 6.2, with the factor 1/rho). In the source text Proposition 10 speaks about the concrete set, so nothing was missing there.

Old:

```latex
Then there are a finite union $K$ of pairwise disjoint analytic arcs, which is uniformly perfect with constant $\kappa_0$, and an integer $n$ with
```

New:

```latex
Then there are a finite union $K$ of pairwise disjoint analytic arcs in the closed unit disc, which is uniformly perfect with constant $\kappa_0$, and an integer $n$ with
```

### M1b (minor). after Theorem 2, line 104

The conclusion after Theorem 2 ("the exponent in a polynomial bound cannot be controlled") needs diam K <= 2.

Old:

```latex
For large $M$ the right side of \eqref{fin2} is at most $n^{-c\sqrt p}\norm{w_n}$ with $c=1/(2C_1)$.
```

New:

```latex
For large $M$ the right side of \eqref{fin2} is at most $n^{-c\sqrt p}\norm{w_n}$ with $c=1/(2C_1)$, and so $\Lambda_n\ge\frac12n^{c\sqrt p}$, because $\diam K\le2$. (A normalization of $K$ is needed, since \eqref{fin2} is not invariant under dilations.)
```

### M1c (minor). proof of Theorem 2 (end of Section 6), line 1110

One sentence of proof for the new words.

Old:

```latex
It is a finite union of disjoint analytic arcs, and it is uniformly perfect with the constant $\kappa_0$ by Lemma~\ref{l:up}.
```

New:

```latex
It is a finite union of disjoint analytic arcs. They lie in the closed unit disc, because all clusters do. $K$ is uniformly perfect with the constant $\kappa_0$ by Lemma~\ref{l:up}.
```

### M2 (minor). Section 1.3, after the list, line 119

False as it stands. K is totally disconnected (Remark 7.3), and by a theorem of Moore and Kline (1919) every totally disconnected compact plane set lies on a Jordan arc, hence in a finite graph. True and sufficient is the statement for the graphs, curves and arcs of the second item of the list: it follows from Theorem 1 itself and [PG, Theorems 1, 2]. (The sheet says it correctly.)

Old:

```latex
It is not contained in a finite graph, and it is not uniformly disconnected:
```

New:

```latex
By Theorem~\ref{t:main} it is not contained in a graph or in a union of curves and arcs as in the second item, and it is not uniformly disconnected:
```

### C1 (cosmetic). proof of Lemma 5.1, last sentence, line 810

For mu = M = m we have mu-m-1 = -1, so V = {|z| > r-hat_{-1}} without discs. The central cluster is not in V. With r_{-1} = X^{-M-1} the sets V, F are the same for all M >= m.

Old:

```latex
then $V$ and $F$ contain only the layers $M-m,\dots,M-1$ and the outer clusters (and the central cluster if $M=m$), and they do not depend on $M$ for $M>m$.
```

New:

```latex
then $V$ and $F$ contain only the layers $M-m,\dots,M-1$ and the outer clusters, and they do not depend on $M$.
```

### S1 (minor, sheet). `problems/N162-.../problem.tex`, Theorem (finite version), line 90

The same missing normalization as in M1.

Old:

```latex
there are a finite union $K$ of disjoint analytic arcs, uniformly perfect with the constant $\kappa_0$, and an integer $n$
```

New:

```latex
there are a finite union $K$ of disjoint analytic arcs in the closed unit disc, uniformly perfect with the constant $\kappa_0$, and an integer $n$
```

## 3. Optional improvements

**O1.** after Remark 7.3 (new Remark 7.4; no other number changes), line 1207. A stronger form of the answer, with complete proof. The question of the source also concerns tau-quasi Leja sequences. The greedy rule enters the proof only through v <= F on K and through the lower bound for v(z_0). I went through all steps: Step 1 (choice of theta), Steps 2 to 5 (they use only (5.3), (5.4), (5.7)), Step 6 (choice of Delta), Proposition 6.2 (sigma is empty, y-bar is the minimum of F), Lemma 6.3 (kappa_0 depends on theta), Lemmas 7.1, 7.2. Old:

```latex
arbitrarily close to $K^{(0)}$ in the Hausdorff metric.
\end{remark}
```

New:

```latex
arbitrarily close to $K^{(0)}$ in the Hausdorff metric.
\end{remark}

\begin{remark}[$\tau$-Leja sequences]\label{r:tau}
Let $0<\tau\le1$. A sequence $(x_t)$ in $K$ is a \emph{$\tau$-Leja sequence} if $\abs{w_t(x_t)}\ge\tau\norm{w_t}$ for all $t\ge1$. For every $\tau$ there is a uniformly perfect compact set $K_\tau$ such that \eqref{main} holds for infinitely many $n$ for every $\tau$-Leja sequence of $K_\tau$. The proof is the same up to the choice of two constants. Let $\bar y$ in Section~\ref{ss:return} be the minimum of $F-u$ on $K$. Then $v\le F$ on $K$ and $v(z_0)\ge F(z_0)-\log\frac1\tau$. So \eqref{v4} holds with the additional term $-\log\frac1\tau$ on the right side, and this is the only change in Sections~\ref{s:order} and~\ref{s:depth}. Therefore $\log\frac1\theta$ in Step~1 and $\Delta/2$ in Step~6 have to be larger than before by $\log\frac1\tau$. Then $\theta$, $\Delta$, $B$, $C_1$, $p_0$, $\kappa_0$ and $\kappa_1$ depend on $\tau$. Lemma~\ref{l:stable} holds for $\tau$-Leja sequences with the same proof. As $\kappa_1$ tends to $0$ in our construction if $\tau\to0$, we do not get one set for all $\tau$.
\end{remark}
```

**O2.** after Theorem 1, line 89. The introduction could say itself what is not claimed; and the numbers n = n_j are the same for all Leja sequences. Old:

```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}.
```

New:

```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}. The proof shows that the numbers $n$ can be chosen such that they depend only on $K$ and $A$ and not on the Leja sequence. We do not claim \eqref{main} for all large $n$, and we do not know whether there is a connected set with this property, see Section~\ref{ss:open}.
```

Each old text occurs exactly once in its file. With all changes the paper compiles without warnings and keeps 28 pages; no number of a statement or formula changes.

## 4. The points to attack

1. **Lemma 3.1(b), explicit form: correct.** For a cluster I that is not a main cluster the maximum in (3.7) is T - 2Lambda + O(C), where T is the sum of the complete layers inside: for states with lambda' >= Lambda the excess -(lambda'-Lambda) is lost, for lambda' < Lambda the gain Delta >= 3 per layer wins against 3(Lambda-lambda'). The lower bound is attained at the states (Lambda, empty), (0, empty), (M-1, empty). So the excess is T - 2Lambda - M(lambda,S) + O(C) = (a/2)k^2 + O(1+k) outside and 2|k| + O(1) inside. The two forms (3.16), (3.17) that are used in Steps 3 and 5 follow.
2. **Lemma 5.1: correct, and every use has this form:** m = 1 in U_{mu+1} (Step 3, also for mu = M-1, where the cluster is in the layer M-1), in U_{lambda+1} and U_{lambda(I*)} (Step 4), in U_{mu+1} (Lemma 6.1); m = k_1+4 in U_mu (Step 5: mu-m <= lambda-3). The removed discs contain all unvisited leaves.
3. **Supremum in Step 3: finite and attained,** because v is continuous on the closed set G and tends to minus infinity if there are unvisited leaves. For mu = M it is attained on a circle around an unvisited leaf, and this gives the start of the recursion without any a priori bound. The constants in (5.9)-(5.12) do not depend on M, lambda and the sequence.
4. **Order of the constants: eps_0, theta, Delta, B, p, G, I_out, k_0, k_1, M. No circle.** In Step 6 the numbers log(1/theta) cancel exactly, because the same number stands in (5.4) and (5.5); the C_a there depend on eps_0 only. k_0 uses (5.9), (5.10), k_1 uses k_0 and X, M_1(k_1) comes last. In Theorem 1: n_j, then eta_{j+1} (from K^(j), n_j), then rho, p, the net N, G', and M at the end.
5. **(E1), (E2): correct.** They hold for all small eta, since K' consists of finitely many disjoint embedded arcs. (E2) is needed for |b| <= 2 eta/rho, and there it gives a way that increases |z'|.
6. **Uniform perfectness of K: correct.** kappa_1 is absolute; the factors 1-eta_i have a positive product; the property passes to the Hausdorff limit.
7. **From the finite stage to the limit: true Leja sequences, every starting point.** Lemma 7.2 uses only that a limit of Leja sequences of sets that converge to K' starts like a Leja sequence of K'. Nothing is lost except the factor 2. For tau < 1 the paper claims nothing; see O1.
8. **The corridor (Lemma 6.1): correct.** alpha <= log(1.95/1.9) = 0.026 is satisfied, because p >= B >= 24 e^10.
9. **Consistency.** With [PS, Corollary 5] (exp(C log^4 n), C depends on kappa only) Theorem 2 forces M >= c p^{2/3}; this agrees with "M large depending on p".

## 5. Introduction, abstract, literature

- The abstract and the introduction say "for infinitely many n", "totally disconnected", and Section 9.2 says that connected sets and all large n are open. Nothing more is promised than is proved, except for M1b (corrected).
- [AN] (arXiv:2111.04607): the quotation is verbatim and stands in Section 2; bound, G(d) and Key Lemma as described; the inequality |L_{k,n}| <= I(x_k,...,x_{n-1},x) and the separation lemma hold in the plane.
- **Subexponential growth is Totik's theorem:** the abstract of [To] says that on a set of positive capacity the Lebesgue constants of Leja points are subexponential (also for tau-Leja points). The paper gives him the credit in the abstract and in Section 1.1. [TT]: "many compact sets", as in the paper.
- [Po, Theorem 1.1], [PS, Corollary 5, Section 2.3, open question (a)], [PG, Theorems 1, 2, 3, open question (a)], [PC], [PL]: as quoted. The novelty claim is careful.
- Not opened: [CT] (pp. 562-563; [AN] quotes the same pages for the same fact), [Pom], [Ou], and the full texts of [To] and [TT].

## 6. Sheet

Main Theorem, "What this says about the question", Key Lemma, idea, outline (1)-(5) and "No contradiction" agree with the paper and are correct, except for S1. If O1 is accepted, the sheet can add one sentence after "It does not say that every tau-quasi Leja sequence of K with tau < 1 has this property."

## 7. Formal points and programs

- A new build gives exactly the same text; 28 pages, no warnings, no undefined references. Author line, pdfauthor and the sentence in the acknowledgments are correct; no names of companies or products elsewhere, no e-mail addresses. 11 references, all cited.
- Repeated: lines 1 and 5 of Table 3 (N = 33790 and 14333, unvisited leaves, order: identical with `table2.txt`), and `arc_layer_test.py` (factors 0.61 to 0.62, "about 0.6 B_0").
- STATUS.md: no wrong statement found. REVISIONS.md: only the headings and the first replacements were read.
