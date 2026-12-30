Curated by Paata Ivanisvili

# REVISIONS: paper/dilation-homogeneous

## Version 1.0, 30 December 2026, 12:42 PT: merge of the two paper audits

Base: version 0.9, `main.tex` md5 2c83b779692312d7c8f127e3a461ef99. New: md5 dfb881f9e180a8160bf0319216203324. 17 changes; each old text occurred exactly once.

### 1. Date line (version)



Old:
```latex
\date{Version 0.9, 30 December 2026}
```
New:
```latex
\date{Version 1.0, 30 December 2026}
```

### 2. Abstract (Audit 1, issue 9)

For n = 1 the measure is log-concave.

Old:
```latex
For $|x|^d\,dx$, $d>0$, on narrow cones both are false,
```
New:
```latex
For $|x|^d\,dx$, $d>0$, on narrow cones in $\R^n$, $n\ge2$, both are false,
```

### 3. Section 1.1, last sentence (Audit 1, issue 7; Audit 2, issue 4)

Unboundedly many dimensions are used, not one more.

Old:
```latex
We show that the missing parameter is found one dimension higher.
```
New:
```latex
We show that the missing parameter is found in higher dimensions: there \eqref{eq:df} can be applied to bodies with two ends that are chosen freely.
```

### 4. Section 1.3 (Audit 2, issue 7)

"For caps" is used for (1.8), too.

Old:
```latex
We say that one of these inequalities holds \emph{for caps} if it holds whenever $A$ is a cap of $K$.
```
New:
```latex
We say that one of these inequalities, or \eqref{eq:S} below, holds \emph{for caps} if it holds whenever $A$ is a cap of $K$.
```

### 5. Section 1.4, after Theorem 1.3 (Audit 1, issue 1; Audit 2, issue 2 and optional 1)

"Cannot be replaced by a weaker one" was too wide: infinitely many m are enough. Proved are the four listed cases.

Old:
```latex
So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by a weaker one: not by \eqref{eq:D} with a constant $c<1$, not by \eqref{eq:D} with an exponent $\delta'>\delta$, not by its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and not by \eqref{eq:D} in a bounded number of dimensions.
```
New:
```latex
So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by any of the following weaker ones: \eqref{eq:D} with a constant $c<1$, \eqref{eq:D} with an exponent $\delta'>\delta$, its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and \eqref{eq:D} in a bounded number of dimensions. (But infinitely many $m$ are enough in (ii), because the first case in the proof of Proposition~\ref{prop:caps} uses only a sequence $m\to\infty$.)
```

### 6. Section 1.6 (Audit 2, issue 5)

Only a sequence of dimensions is used.

Old:
```latex
It is used in all high dimensions, and only for caps.
```
New:
```latex
It is used in arbitrarily high dimensions, and only for caps.
```

### 7. Section 1.7, [Seg] (Audit 2, optional 3)

The theorem of [Seg] has conditions (finite families that are fixed before A, or one copy of A).

Old:
```latex
In \cite{Seg} it is shown for $n\ge2$ that applications of
```
New:
```latex
In \cite{Seg} it is shown for $n\ge2$, under conditions that are stated there, that applications of
```

### 8. Section 1.7, "The first two parts" (Audit 1, issue 2)

Credit: the device with balls of a growing dimension is known.

Old:
```latex
New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used.
```
New:
```latex
New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used. The bodies in this proof, with balls of a growing dimension that produce the weight $e^{ct}$, are a well-known device; see \cite{Kla}.
```

### 9. Section 1.7, "The third part" (Audit 1, issue 4)

Extension by Bobkov and Melbourne.

Old:
```latex
The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}.
```
New:
```latex
The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}. Bobkov and Melbourne \cite[Theorem~1.3]{BM} extended the inequalities of \cite{BN,Fra} to locally convex spaces.
```

### 10. Section 1.8 (Audit 2, optional 2)

The proof of (v) => (vii) quotes nothing either (checked by the merger: Fubini, Lebesgue points, continuity of concave functions).

Old:
```latex
and for (ii) $\Rightarrow$ (vi) $\Rightarrow$ (iv) and (iii) $\Rightarrow$ (vi) in Theorem~\ref{thm:equiv}, nothing is quoted
```
New:
```latex
and for (ii) $\Rightarrow$ (vi) $\Rightarrow$ (iv), (iii) $\Rightarrow$ (vi) and (v) $\Rightarrow$ (vii) in Theorem~\ref{thm:equiv}, nothing is quoted
```

### 11. Proposition 5.1, first line of the proof (Audit 1, issue 6)

The function M needs alpha >= 1.

Old:
```latex
Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means
```
New:
```latex
By Lemma~\ref{lem:alpha} we have $\alpha\ge n\ge1$, so we can use the function $M$ of Section~\ref{s:segment}. Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means
```

### 12. Lemma 6.1 (Audit 2, issue 6)

For mu(L) = 0 the number s_0 is infinite.

Old:
```latex
Let $L\subset\Gamma$ be a convex body, $g$ a non-constant affine function, $W(s)=
```
New:
```latex
Let $L\subset\Gamma$ be a convex body with $\mu(L)>0$, $g$ a non-constant affine function, $W(s)=
```

### 13. Proposition 6.2, Step 3 (Audit 1, issue 8)

Step 1 is stated for v != 0.

Old:
```latex
\emph{Step 3: $\alpha>n\ge2$.} Let $v\in\Gamma$ and $w\in\R^n$,
```
New:
```latex
\emph{Step 3: $\alpha>n\ge2$.} Then $0\notin\Gamma$, because $p(0)=r^{\alpha-n}p(0)$ would give $p(0)=0$. Let $v\in\Gamma$ and $w\in\R^n$,
```

### 14. Proof of Theorem 1.3 (d) (Audit 1, issue 10)

Condition of (c).

Old:
```latex
If $1-\tau\le r<1$, we use (c).
```
New:
```latex
If $1-\tau\le r<1$, we use (c), for $\eps$ as there.
```

### 15. Section 10, last sentence (Audit 2, issue 1)

False as printed: it spoke of all small sets. For mu^eps and exponentially small sets of much smaller measure Theorem 1.3 (a) gives more than the trivial inequality.

Old:
```latex
So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for the powers of $\mu$ nothing better than the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is true for small sets, on an exponential scale.
```
New:
```latex
So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for every $\delta_0$ there is $\kappa>0$ such that the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is an equality up to a factor $1-e^{-\kappa N}$ for some caps $A$ with $\mu_{k,m}(A)\le e^{-\kappa N}\mu_{k,m}(K)$, in dimensions $N\to\infty$. This does not concern all small sets: for $\mu^\eps$ and much smaller sets Theorem~\ref{thm:weak}\,(a) gives more than the trivial inequality.
```

### 16. References (Audit 1, issue 5)

New entry [BM].

Old:
```latex
\bibitem[BN]{BN}
```
New:
```latex
\bibitem[BM]{BM} S.~G.~Bobkov and J.~Melbourne, \emph{Hyperbolic measures on infinite dimensional spaces}, Probab. Surv. \textbf{13} (2016), 57--88; arXiv:1405.2961.

\bibitem[BN]{BN}
```

### 17. References (Audit 1, issue 3)

New entry [Kla].

Old:
```latex
\bibitem[KLS]{KLS}
```
New:
```latex
\bibitem[Kla]{Kla} B.~Klartag, \emph{Marginals of geometric inequalities}, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math. \textbf{1910}, Springer, 2007, 133--166.

\bibitem[KLS]{KLS}
```

## Version 0.9, 30 December 2026, 12:16 PT

First complete draft, the object of both paper audits.
