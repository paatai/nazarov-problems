Curated by Paata Ivanisvili

# REVISIONS — paper/cantor-sums

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | c015bbebf2055ccc022d49762b960eaf | 696 lines, 15 pages; read completely by both paper auditors |
| **final** | 65c7ae9fff4eb31066e93f429989d08d | 714 lines, 16 pages; this version (22 December 2026, 06:38 PT) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (M1–M6, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (findings 1–6, `code_audit2/fixes.diff`). These are all changes. No theorem, proof, number or constant changed.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract | Nazarov, Peres and Shmerkin "left open whether"; before: "asked whether". For independent integers the statement on stable intersection holds "by a theorem of Branch" | A1-M6 | A1 |
| Section 1.2, before Corollary 3 | stable intersection: closeness in the C^{1+ε} topology, definitions in [MY]. In the C¹ topology no pair has stable intersection (Moreira, arXiv:0901.3131) | A2-5 | A2 |
| Section 1.2, after Corollary 5; Section 1.3, "Thickness" | how the first alternative of Theorem 1(b) below the thickness line follows from Pourbarat's theorem: stability gives a neighbourhood U of his pair and an open set V of scalings, and Corollary 2 gives all λ for pairs in U with an irrational quotient of the logarithms | A1-M5 | A1; the set V has a name |
| Section 1.3, "The zero–one law" | for homogeneous Cantor sets Pourbarat refers to his earlier paper [Po6] | A2-2 | A2 |
| Section 1.3, "Null scalings for integers" | Branch's theorem answers a question of Hochman [Ho, Problem 4.10] in the negative, as [An] notes; the question in words; (Q2) for two integers is a part of it that stays open. Problem 4.10 was compared with the author's version of the survey by both auditors | A1-M1, A2-1 | merged |
| the same paragraph | Miwa [Mi]: a related obstruction modulo 1, with the same condition on the digits, for radial projections | A2-1 | A2 |
| Remark 2.5, end | the set of null scalings is invariant under multiplication by a^m b^n, m, n ∈ ℤ, for every pair | A1-M3, A2-3 | A2 |
| Remark 3.6 | hint for other digits: translate K_i so that min D_i = 0; the condition on η contains max K_2 | A1-M4 | A1 |
| Section 4.1, before Lemma 4.1 | the first statement of the lemma is part of a description of K−sK′ that is due to Pourbarat | A2-2 | A2 |
| Section 7.1, first paragraph | return sets with interior points are excluded by Lemma 4.1, for log b/log a ∉ ℚ; before: "Corollary 3 excludes" | A1-M2 | A1 |
| Section 7.1, after Proposition 7.1 | digits of the integer parts of the numbers | A2-6 | A2 |
| Section 7.2, item (1) | (Q2) is open only for those pairs in E×E for which no interval in C_a+C_b is known | A2-4 | A2 |
| Section 7.2, item (1) | λ = 2/3 as a question on sums of digits; the scalings (2/3)·4^m·3^k for all k, m ∈ ℤ, by Remark 2.5; the web article only as "see also" | A1-M3, A2-3 | A2 |
| Section 7.2, item (4) | for p = q = 3 scalings in closed form are known: Jiang and Xi [JX, Theorem 1.2] | A2-1 | A2 |
| Bibliography | new entries [Ho], [JX], [Mi], [Po6] | A1-M1, A2-1, A2-2 | A2; in [Ho] the remark on the numbering is from A1 |

Not applied: `code_audit1/optional.diff` (Λ*(N) = 1/(N−1) for integers N ≥ 2). It is optional, and its proof has been checked by the second auditor (correct).

## Other files changed at the merge

- Sheet N190: Hochman's question with the credit to Branch; the pairs of Remark 4.3 in part B, in the head and in "What remains open"; reference to Pourbarat 2025; link to the paper.
- Sheet N189: Hochman's question with the credit to Branch; "digits of the integer parts" in part C; link to the paper.

## Version 1.1 (21:09 PT, 29 December 2026): λ = 1 and algebraic λ are settled for all pairs of algebraic numbers; the paper stays FINAL

1. `main.tex`, line 37 (abstract, last sentence; changed)
   - Old:
```
The case $\lambda=1$ remains open for these three pairs.
```
   - New:
```
For algebraic $\lambda\neq0$, in particular for $\lambda=1$, positive measure and absolute continuity are now known for all algebraic $a,b$, by a preprint of Hokanson for integers $1/a,1/b$ and a companion paper in general.
```
2. `main.tex`, line 65 (Section 1, after (Q1)--(Q3); inserted)
```
\emph{Added on 29 December 2026.} After this paper was written, (Q1) and (Q2) were answered in the affirmative for all pairs of integers $\frac1a,\frac1b$ by Hokanson \cite{Hok} (an unrefereed preprint) and, with an extension of his method, for all pairs of algebraic numbers in \cite{CSA}, also with every algebraic $\lambda\neq0$ in place of $1$. We refer to these results where they change the state of knowledge.
```
3. `main.tex`, line 141 (Section 1, after Theorem 8; inserted)
```
; for every algebraic $\lambda\neq0$ the measure $\nu^\lambda_{1/p,1/q}$ has a density in $L^2(\R)$ by \cite{Hok}
```
4. `main.tex`, line 148 (Section 1.3, paragraph "Null scalings for integers"; changed)
   - Old:
```
is a part of the question that stays open.
```
   - New:
```
is a part of the question; it has the answer yes by \cite{Hok}, also for every algebraic $\lambda\neq0$ in place of $1$. In particular, if $d_{1/p}+d_{1/q}>1$, then all null scalings for $(\frac1p,\frac1q)$ are transcendental.
```
5. `main.tex`, line 561 (Section 7.1, first sentence; changed)
   - Old:
```
We explain why the known methods do not reach $\lambda=1$ for the pairs of Pisot numbers with a null scaling.
```
   - New:
```
We explain why the methods of this paper and of \cite{Sh} do not reach $\lambda=1$ for the pairs of Pisot numbers with a null scaling. The method of \cite{Hok,CSA} is different: it uses the Subspace Theorem and, for algebraic $\lambda$, lower bounds for linear forms in logarithms.
```
6. `main.tex`, line 586 (Section 7.2, item 1; changed)
   - Old:
```
\item \emph{Question \textup{(Q1)} for all pairs with $a,b\in E$, and question \textup{(Q2)} for those of them for which it is not known that $C_a+C_b$ contains an interval.} All pairs of reciprocals of Pisot numbers belong to $E\times E$. The answers are not known for $(\frac13,\frac14)$. For the pairs in Theorem~\ref{t:pisot}(i) the null scalings are dense; so a proof that $|C_a+C_b|>0$ has to use $\lambda=1$, and it cannot be stable under small changes of $\lambda$. For $(\frac13,\frac14)$ it is not known either whether $\lambda=\frac23$ is a null scaling, that is, whether the set of all sums $\sum_{j\ge1}(\omega_j3^{-j}+\omega_j'4^{-j})$ with $\omega_j,\omega_j'\in\{0,1\}$ is a null set. By Remark~\ref{r:quant} the scalings $\frac23\,4^m3^k$, $k,m\in\Z$, are all null scalings or none of them is; for $k\le0\le m$ see also the identity in \cite[Theorem~3.7(ii)]{Web}.
```
   - New:
```
\item \emph{Questions \textup{(Q1)} and \textup{(Q2)} for transcendental ratios.} By \cite{Hok,CSA} the answers are yes for all pairs of algebraic numbers. They are not known for pairs with $a,b\in E$ of which at least one is transcendental (for \textup{(Q2)}: and for which it is not known that $C_a+C_b$ contains an interval). For the pairs in Theorem~\ref{t:pisot}(i) with $d_a+d_b>1$ all null scalings are transcendental. For $(\frac13,\frac14)$, for example, the set of all sums $\sum_{j\ge1}(\omega_j3^{-j}+\omega_j'4^{-j})$ with $\omega_j,\omega_j'\in\{0,1\}$, which corresponds to $\lambda=\frac23$, has positive measure; by Remark~\ref{r:quant} this is equivalent to the same statement for each of the scalings $\frac23\,4^m3^k$, $k,m\in\Z$; for $k\le0\le m$ see also the identity in \cite[Theorem~3.7(ii)]{Web}.
```
7. `main.tex`, line 587 (Section 7.2, item 2; inserted)
```
 If $d_a+d_b>1$, then every null scaling of such a pair is transcendental by \cite{CSA}.
```
8. `main.tex`, line 589 (Section 7.2, item 4; changed)
   - Old:
```
\item \emph{Closed forms.} We know of no number in closed form that is proved to lie outside $E$, and for the pairs of Theorem~\ref{t:scaling} of no $\lambda$ in closed form for which $|C_{1/p}+\lambda C_{1/q}|>0$ is proved. (For $p=q=3$ such $\lambda$ are known: by \cite[Theorem~1.2]{JX}, an unrefereed preprint, $\nu^\lambda_{1/3,1/3}$ has a density in $L^2(\R)$ for every algebraic irrational $\lambda$.)
```
   - New:
```
\item \emph{Closed forms.} We know of no number in closed form that is proved to lie outside $E$. For the pairs of Theorem~\ref{t:scaling} every algebraic $\lambda\neq0$ satisfies $|C_{1/p}+\lambda C_{1/q}|>0$ by \cite{Hok}. For $p=q=3$ every algebraic irrational $\lambda$ does: by \cite[Theorem~1.2]{JX}, an unrefereed preprint, $\nu^\lambda_{1/3,1/3}$ has a density in $L^2(\R)$ for these $\lambda$.
```
9. `main.tex`, line 615 (bibliography, new entry [CSA]; inserted)
```
\bibitem[CSA]{CSA}
Curated by Paata Ivanisvili, \emph{Sums of two central Cantor sets with algebraic ratios}, companion preprint, 2026.
```
10. `main.tex`, line 627 (bibliography, new entry [Hok]; inserted)
```
\bibitem[Hok]{Hok}
S.~Hokanson, \emph{Sums of missing-digit Cantor sets in independent bases at algebraic ratios}, unrefereed preprint, 22 December 2026 (automated assistance disclosed by the author), public repository \url{https://github.com/shok-ing/maths-2026}, folder \texttt{papers/cantor-two-bases}, commit c0dc6d1b50.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `c34f7a77cba08690c25caf7d052df12e`, `main.pdf` md5 `ca220e7711a46b8e82b781516fb9219d`, 16 pages. The text before: `main.tex` md5 `65c7ae9fff4eb31066e93f429989d08d`, `main.pdf` md5 `a797a561f000c988f4b6482464a560fc`.
