Curated by Paata Ivanisvili

# REVISIONS: `paper/one-sided-uncertainty-critical-distances`

## Version 1.0, 30 December 2026, 12:29 PT (main.tex md5 8fdbb9a4186fd1c9c815a611ea9b9da1)

Against version 0.96 (md5 60f1a98e70b57309708b5712b4015df0). All changes come from the two paper audits. No proof, constant, or number of a statement, formula or reference has changed. "1-2" means audit 1, item 2.

**1. Section 1.7, second and third sentence** (minor; audit 1-1 and 2-1): (Q1) is asked for all exceptional sets, the quoted theorems are for measures that tend to infinity; the general case for a condition on the whole line is Lemma 6.5 (both reports).

Old:

```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes \cite[Theorem~C]{SHARP}. If one of the two exceptional sets is an interval $(-a,0)$, then the answer is yes with a sharp constant \cite{SOU}.
```

New:

```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes. For exceptional sets whose measures tend to infinity with $M$ this is \cite[Theorem~C]{SHARP}. In general let the condition on $f$ hold on the whole line, and let $(1+|E|)(1+|\Sigma|)\le cM$ for a sequence $M\to\infty$, with a small absolute constant $c$. Then Lemma~\ref{l:period} with $\xi_*=0$ and $\Xi=\Sigma$ gives $\hat f=0$ on $\Rm$, and with $\Xi=[\xi_0,\xi_0+1)$ it extends this from $(-\infty,\xi_0)$ to $(-\infty,\xi_0+1)$. So $f=0$. If one of the two exceptional sets is an interval $(-a,0)$, then the answer is yes, with a sharp constant, for exceptional sets whose measures tend to infinity with $M$ \cite{SOU}.
```

**2. Section 1.6, third paragraph** (minor; audit 2-2): x and xi were exchanged: the next sentences explain the bound (4.1) for xi near -r and all x.

Old:

```latex
The polynomial approximation at $x\approx-r$ needs a bound for the density at all $\xi$, also at $\xi>0$, where nothing is known.
```

New:

```latex
The polynomial approximation at $\xi\approx-r$ needs a bound for the density at all $x$, also at $x>0$, where nothing is known.
```

**3. Section 1.1, before (1.1)** (cosmetic; audit 1-2): (1.1) is Theorem 2.2 of [5]; Corollary 2.3 is its form for majorants.

Old:

```latex
Nazarov proved an uncertainty principle for this kind of smallness on the whole line \cite[Corollary~2.3]{N93}:
```

New:

```latex
Nazarov proved an uncertainty principle for this kind of smallness on the whole line \cite[Theorem~2.2 and Corollary~2.3]{N93}:
```

**4. Section 1.7** (cosmetic; audit 1-3): Morgan treats decay for x -> +-infinity, not on half-lines; one condition in [6] is in distribution.

Old:

```latex
For pointwise decay on half-lines see Morgan \cite{Mor}, Nazarov \cite[Section~2.3]{N93} and \cite{OSM}.
```

New:

```latex
The model for pointwise decay is Morgan's theorem \cite{Mor}. For pointwise decay on half-lines see Nazarov \cite[Section~2.3]{N93} and, with one of the two conditions in distribution, \cite{OSM}.
```

**5. Section 1.3, after Corollary 1.3** (cosmetic; audit 1-5 and 2-7): English.

Old:

```latex
Another case are \emph{critical chains}: suppose
```

New:

```latex
Another case is that of \emph{critical chains}: suppose
```

**6. reference [3]** (cosmetic; audit 1-6 and 2-8): the article is accepted under a longer title; text of audit 2 (the entry of part I).

Old:

```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions decreasing rapidly on a half-line}, arXiv:2310.20188 (2023).
```

New:

```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions and distributions decreasing rapidly on a half-line}, Amer. J. Math., to appear; arXiv:2310.20188 (there with the title \emph{Spectral clumping for functions decreasing rapidly on a half-line}).
```

**7. preamble** (cosmetic; audit 1-7): macro that is not used.

Old:

```latex
\DeclareMathOperator{\supp}{supp}
```

New:

```latex
(line deleted)
```

**8. Section 1.5** (cosmetic; audit 2-3): "(ii)" was ambiguous after Theorem 1.4.

Old:

```latex
because of the logarithms in (ii): products
```

New:

```latex
because of the logarithms in condition (ii) of Theorem~\ref{t:C}: products
```

**9. Remark 9.1** (cosmetic; audit 2-4 (and 1, optional O1)): factor 1/n; without it the sum over n of the squared norms diverges.

Old:

```latex
$|f_1(-n+\tau)|\le C_\eta e^{-(2\pi-\eta)n|\tau|}$
```

New:

```latex
$|f_1(-n+\tau)|\le\frac{C_\eta}ne^{-(2\pi-\eta)n|\tau|}$
```

**10. Section 1.6, fourth paragraph** (cosmetic; audit 2-5): credit: the main tool of [9] is Theorem A.

Old:

```latex
It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}, which is also the main tool for the case in which one of the two conditions holds on the whole line.
```

New:

```latex
It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}. This is a consequence of \cite[Theorem~A]{SHARP}, which is the main tool for the case in which one of the two conditions holds on the whole line.
```

**11. proof of Proposition 5.2, end of Step 5** (cosmetic; audit 2-6): wording: what is needed about the factor l^2.

Old:

```latex
By \eqref{eq:N}, and since $\ell^2$ is smaller than every power of $e^{N/10}$, this is at most $\frac12\eps_0$ for large $M$.
```

New:

```latex
By \eqref{eq:N}, and since every fixed multiple of $\ell^2$ is at most $e^{N/10}$ for large $M$, this is at most $\frac12\eps_0$.
```

**12. Section 1.5** (cosmetic; audit 2-7): English.

Old:

```latex
Left are the functions for which, for all large $M$, the critical scales are so many that they cannot be covered as in Theorem~\ref{t:C}.
```

New:

```latex
What is left are the functions for which, for all large $M$, there are too many critical scales to cover them as in Theorem~\ref{t:C}.
```

**13. Section 1.6, first paragraph** (cosmetic; audit 2-7): English.

Old:

```latex
Let $x$ be of the size $-r$, $r\ge r_0$.
```

New:

```latex
Let $x\approx-r$ with $r\ge r_0$.
```

**14. Section 1.6, end of the first paragraph** (cosmetic; audit 2-7): English.

Old:

```latex
for $\xi$ of the size $-r$ and $|x|\le8r$
```

New:

```latex
for $\xi\approx-r$ and $|x|\le8r$
```

**15. Section 1.6, third paragraph** (optional; audit 1, optional O3): near 0 the function need not be small outside of Sigma (Step 2 of Proposition 4.1: only for xi < -1.2r).

Old:

```latex
is analytic in the lower half-plane, and on $\Rm$ it is small outside of $\Sigma$.
```

New:

```latex
is analytic in the lower half-plane, and far out on $\Rm$ it is small outside of $\Sigma$.
```

**16. Section 1.1** (optional; audit 1, optional O2): the question of the source in its own words, as in part II.

Old:

```latex
Then he asked what happens if the smallness is known only on a half-line \cite[end of Section~2.3]{N93}.
```

New:

```latex
Then he asked: ``What happens if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)?'' \cite[end of Section~2.3]{N93}.
```

**17. Section 1.2, last paragraph** (optional; audit 2, optional 1): a word on the trivial range.

Old:

```latex
But the loss in \eqref{eq:removed} is additive, and it is small if $\om$ is small. So the theorem can be applied many times.
```

New:

```latex
But the loss in \eqref{eq:removed} is additive, and it is small if $\om$ is small. So the theorem can be applied many times. If $C_0k\ge M$, the theorem is trivial.
```

**18. Section 1.1, before (Q1)** (optional; audit 2, optional 2): (Q1) is slightly stronger here than in [8].

Old:

```latex
The following questions are open (compare \cite[Section~1.3]{OSU2}).
```

New:

```latex
The following questions are open (compare \cite[Section~1.3]{OSU2}, where (Q1) is asked only for measures that tend to infinity).
```

**19. Theorem 1.2 (i)** (optional; audit 2, optional 4): J is the number of elements of the union.

Old:

```latex
All $n$-critical integers lie in a union of at most $n$ intervals of integers with $J$ elements altogether.
```

New:

```latex
All $n$-critical integers lie in a union of at most $n$ intervals of integers, and this union has $J$ elements.
```

## Dated note, 30 December 2026, 15:33 PT (version number and status unchanged)

`main.tex` md5 ffce5178643146165f9a26e3972b42e4, before 8fdbb9a4186fd1c9c815a611ea9b9da1. No theorem, no proof and no number was changed. The new sentences were not read by the auditors of this paper.

**Section 1.5.** New, after `For such functions we know nothing better than \eqref{eq:log2}.`:

```latex
(For two regular cases see the note at the end of Section~\ref{s:rem}, added on 30~December 2026.)
```

**Section 9, after "Open questions".** New paragraph, after `Theorem~\ref{t:T} avoids this comparison, but it loses a part of $M$ for each scale.`:

```latex
\emph{Note added on 30~December 2026.} The three questions are still open, but in two regular cases critical distances at all scales do no harm. Let $\sigma,K\ge1$ be fixed, let $f\in L^2(\R)$, and suppose that for a sequence $M\to\infty$ there are exceptional sets $E,\Sigma\subset(-X,0)$ of $f$ with $\log_2X\le e^{M/400}$. (1)~If $E$ and $\Sigma$ form a critical chain with the constant $K$, and if $|x|\dist(x,\Z)\le\sigma M$ for all $x\in E\cup\Sigma$ with $|x|\ge M^3$, then $f=0$. (2)~Suppose that $(1+|E|)(1+|\Sigma|)\le M^{1/4}$, and that on the left of $-\frac12e^{\sqrt M}$ both sets consist of clusters of diameter at most $\sigma M/|x|$ with mutual distances at least $M^{-1/20}$, where each cluster is a union of at most $M^{1/20}$ intervals of total length at most $M^{1/20}/(|x|\log|x|)$. Then $f=0$. So the critical chains described above are excluded near a lattice, and also elsewhere if they are regular in the sense of~(2). In general they are not excluded. These two statements are not proved in this paper. They are Corollary~U and Theorem~W on the sheet of problem N130 in the repository of this project.
```

## New text of the dated note, 30 December 2026, 16:13 PT (version number and status unchanged)

`main.tex` md5 9ebc6e5ab2a8eacb1e9fea889a7c9bc4, before ffce5178643146165f9a26e3972b42e4. No theorem, no proof and no number was changed. The note was not read by the auditors of this paper.

**Section 1.5.** The sentence in parentheses is now:

```latex
(For sets near a lattice see the note at the end of Section~\ref{s:rem}, added on 30~December 2026.)
```

**Section 9, after "Open questions".** The paragraph is now:

```latex
\emph{Note added on 30~December 2026.} The three questions are still open. But for exceptional sets near a lattice (Q1) is true up to a power of $\log M$, and the answer to (Q3) is yes, also with critical distances at all scales. Let $\sigma\ge1$ and $f\in L^2(\R)$, $f\ne0$. For all $M\ge M(f,\sigma)$ and all exceptional sets $E,\Sigma\subset(-X,0)$ of $f$ with $\log_2X\le e^{M/400}$ and with $|x|\dist(x,\Z)\le\sigma M$ for all $x\in E\cup\Sigma$, $|x|\ge M^3$, we have $(1+|E|)(1+|\Sigma|)\ge M/\log^6M$. In particular critical chains do not exist near a lattice. A similar bound holds near pairs of model sets (cut-and-project sets). At arbitrary places critical chains are excluded if they consist of separated clusters with few pieces. What remains open of (Q3) are exceptional sets that are not near a lattice or a model set and have critical distances at a power of $M$ dyadic scales. These statements are not proved in this paper. They are on the sheet of problem N130 in the repository of this project (Corollary~Z1, the extension to model sets, and Theorem~Y there).
```
