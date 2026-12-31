Curated by Paata Ivanisvili

# REVISIONS: paper/leja-all-compact-sets

## Dated notes, 30 December 2026, 16:25 PT (the paper stays FINAL, version 1.0)

Section 7, questions 1 and 3: later results on connected sets and on the largest possible growth (N162, sheet). No theorem, proof or number changed. `main.tex` md5 1e6e48b7e78c3701a9f4c229e0f20df0 (before: cbe04c5205cef7f8c33bbe3e2949ac51).

## Version 1.0, 30 December 2026, 12:48 PT (FINAL)

Base: version 0.9, `main.tex` md5 55bd4de6554bb777cc4ea5e9218ad6b5. New: md5 cbe04c5205cef7f8c33bbe3e2949ac51. Fixes of the two paper audits (`AUDIT_paper_1.md` = A1, `AUDIT_paper_2.md` = A2) and one optional item (No. 12). No error was found in a proof. No number of a theorem, lemma or formula changed. Each old text occurred exactly once, except for No. 11.

**1.** *A1-C2, cosmetic.* Abstract, third sentence: log log n needs n >= 3.

Old:
```latex
We show that the exponent $n-1$ can be replaced by $C\log^2n\,\log\log n$ with an absolute constant $C$,
```
New:
```latex
We show that for $n\ge3$ the exponent $n-1$ can be replaced by $C\log^2n\,\log\log n$ with an absolute constant $C$,
```

**2.** *A2-6, minor.* Abstract, last but one sentence: the lower bound is for weights that depend on n; the constant in the upper bound does not depend on the weight.

Old:
```latex
For weighted Leja sequences the same identities give the exponent $C\sqrt n$, and here no exponent smaller than $c\sqrt n/\log n$ is possible.
```
New:
```latex
For weighted Leja sequences the same identities give the exponent $C\sqrt n$, with a constant that does not depend on the weight, and no exponent smaller than $c\sqrt n/\log n$ is possible for all weights.
```

**3.** *A1-C3, cosmetic.* Section 1.2, sentence before Theorem 1: the exponent of the theorem, for all n >= 2.

Old:
```latex
The following theorem replaces the exponent $n-1$ by $C(\log n)^2\log\log n$.
```
New:
```latex
The following theorem replaces the exponent $n-1$ by $C(\log n)^2\log(2+\log n)$.
```

**4.** *A2-5 (A1-O2), minor.* Section 1.3, before Theorem 4: why the trivial bound holds for weighted sequences, and with which factor.

Old:
```latex
For weighted sequences the exponent $n-1$ of the trivial bound can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```
New:
```latex
By \eqref{wleja} for the index $k$ we have $\abs{w_k}e^{-Q}\le\tau^{-1}\abs{w_k(x_k)}e^{-Q(x_k)}$ on $K$. So the trivial bound is true for weighted sequences, too, with the additional factor $\tau^{-1}$. Its exponent $n-1$ can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```

**5.** *A1-C4, cosmetic.* Theorem 4(c): the constants c and C are introduced.

Old:
```latex
\textup{(c)} There is a continuum $K_\circ\subset\C$ with the following properties.
```
New:
```latex
\textup{(c)} There are a continuum $K_\circ\subset\C$ and absolute constants $c>0$ and $C$ with the following properties.
```

**6.** *A2-4, minor.* Section 1.3, after Corollary 5: the case Q = 0 is a result of the companion paper [PL]; merger: 'In Corollary 5' instead of 'In the corollary', because the new sentence ends with Corollary 3.

Old:
```latex
In the corollary the point $x_0\in K$ may be arbitrary,
```
New:
```latex
For $Q=0$ this bound was proved in \cite[Theorem~3]{PL}, and Corollary~\ref{c:up} is better. In Corollary~\ref{c:w} the point $x_0\in K$ may be arbitrary,
```

**7.** *A2-3, minor.* Section 1.4, first paragraph: credit: the average over choices of the reference points is in [AN, Section 5].

Old:
```latex
(On the line, random reference points and the expected cost of a node were introduced by Pouchol \cite[Section~3.1]{Po}.
```
New:
```latex
(On the line, an average over many choices of the reference points is used in \cite[Section~5]{AN}; the probabilistic form, with random reference points and the expected cost of a node, is due to Pouchol \cite[Section~3.1]{Po}.
```

**8.** *A1-C1, cosmetic.* Section 1.4, end of the first paragraph: the additional cost for tau < 1; wording by the merger.

Old:
```latex
which lies between $\lambda$ and $4\lambda$, and nothing else costs anything.
```
New:
```latex
which lies between $\lambda$ and $4\lambda$, and at most $\ell$ in addition; nothing else costs anything.
```

**9.** *A1-M1, minor.* Section 1.4, formula (1.6): the middle term is not what the proof gives.

Old:
```latex
\E\sum\frac{p_t}{p_l}\le C\,\frac H\lambda\le C'V ,
```
New:
```latex
\E\sum\frac{p_t}{p_l}\le C'V ,
```

**10.** *A2-1, minor.* Section 1.4, end of the paragraph on weighted sequences: credit: the configuration is from [PC, Section 8].

Old:
```latex
The examples in Theorem~\ref{t:w} consist of points on concentric circles, which are visited from the inside to the outside.
```
New:
```latex
The examples in Theorem~\ref{t:w} consist of points on concentric circles, which are visited from the inside to the outside. A configuration of this kind, with radii whose quotient is $3$, was used in \cite[Section~8]{PC} to show that the Key Lemma fails in the plane.
```

**11.** *A2-7, cosmetic.* Proof of Lemma 4.4: the letter of the Lebesgue constant is not used for a second purpose: Lambda becomes theta at all 11 places of this proof.

Old: `\Lambda`, new: `\theta`, 11 times between `\begin{lemma}\label{l:I}` and the heading of Section 4.4. The Lebesgue constant does not occur there.

**12.** *A1-O1, optional.* Remark in Section 4.5: why K may be finite (stated in Section 1.2).

Old:
```latex
\begin{remark}
The bounds hold for all pairs of indices up to $n$ at the same time:
```
New:
```latex
\begin{remark}
The proof uses only the points $x_0,\dots,x_n$ and the numbers $\diam K$ and $\norm{w_t}$, $t\le n$; so it holds for finite sets $K$ with more than $n$ points, too. The bounds hold for all pairs of indices up to $n$ at the same time:
```

**13.** *A2-2, minor.* Section 6.3, before Lemma 6.2: credit: the case |zeta| = 1 of part (b) is known, too.

Old:
```latex
and part (a) of the next lemma is known \cite{CP,Ch}.
```
New:
```latex
and part (a) of the next lemma and the case $\abs\zeta=1$ of part (b) are known, see \cite{CP} and \cite[Theorem~2.2]{Ch}.
```

**14.** *A1-C5, cosmetic.* Section 7, question 3, last sentence: why (3.4) is a statement on weighted sequences, too.

Old:
```latex
By Theorem~\ref{t:w}\,(c) a proof of polynomial growth for $K_\circ$ has to use more than the inequalities \eqref{lev}.
```
New:
```latex
The inequalities \eqref{lev} hold for weighted Leja sequences, too, see the proof of Theorem~\ref{t:w}\,(a). So by Theorem~\ref{t:w}\,(c) a proof of polynomial growth for $K_\circ$ has to use more than these inequalities.
```

**15.** *A2-4, minor.* References: new entry [PL].

Old:
```latex
\bibitem{PG}
```
New:
```latex
\bibitem{PL} Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points in the plane: the disc, convex arcs and general compact sets}, preprint, 2026.

\bibitem{PG}
```

## Version 0.9 (30 December 2026, 11:21 PT)

First draft, from the text B7 of constructor B, its blind reconstruction, and Theorems 2 and 3 of the text B5. Two paper audits to come.
