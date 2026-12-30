Curated by Paata Ivanisvili

# REVISIONS

## Version 1.1, 30 December 2026, 06:26 PT: final

Fixes of both paper audits (A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`). Every old text occurred exactly once in draft 1 (md5 6cb9cadeb665feb75040de9daa7dd47f). No number of a theorem, lemma, remark or equation has changed; the references after [7] have moved by one.

### F0 (merger): date line

Old:

```latex
\date{Draft 1, 30 December 2026}
```

New:

```latex
\date{Version 1.1, 30 December 2026}
```

### F1 (A2 issue 1, A1 issue 3): Section 1.1: words of the source, relation of the two settings, completeness, what is answered

Old:

```latex
He asked \cite[p.~282]{Na} whether the finite subsystems decide:
\begin{quote}
\textbf{Question.} Let $X$ be finitely $C$-large for some $C<\infty$. Must $X$ be large?
\end{quote}
He writes that ``nobody can prove or disprove the result that general''. The question is open, and we do not answer it.
```

New:

```latex
He writes \cite[p.~282]{Na} that ``nobody can prove or disprove the result that general (namely, it is not known whether it is always enough to check that $X$ is large with respect to all finite subsystems of the system $\{\psi_j\}$ (which you may assume even exactly orthogonal) with uniform estimate for the norm to conclude that $X$ is large)''. In our terms this is the following question.
\begin{quote}
\textbf{Question.} Let $X$ be finitely $C$-large for some $C<\infty$. Must $X$ be large?
\end{quote}
In \cite{Na} $X$ is a space of functions as in the main example. This is no restriction: up to the common kernel of the $x_j$, which plays no role, every $X$ is of this kind, because for every orthonormal system $\{\psi_j\}$ the map $f\mapsto\sum_jx_j(f)\psi_j$ is a contraction from $X$ to $L^2$ \cite[Section~1.1]{CPR}. We assume that $X$ is complete, which is not said in \cite{Na}; without completeness the answer is no \cite[Proposition~3.7]{LS}. The question is open, and we do not answer it: Theorems~\ref{t:union} and~\ref{t:stable} reduce it to finite-dimensional statements that are open, too, and Theorems~\ref{t:sections} and~\ref{t:spill} give a positive answer under additional hypotheses.
```

### F2 (A1 issue 2): Section 1.2, last sentence

Old:

```latex
So it would be enough to answer the following question on the union of two large systems: \emph{let
```

New:

```latex
So a positive answer to the following question on the union of two large systems would be enough: \emph{let
```

### F2b (A1 issue 2): Section 1.3, after Theorem 2: the bound in (b) is automatic

Old:

```latex
\begin{theorem}\label{t:stable}
```

New:

```latex
In (b) the uniform bound is automatic. If (U) is false for some $C$, then for every $n$ there is a body $K_n\subset B^{m_n}$ that is $C$-large on $A_n$ and on $B_n$, $A_n\cup B_n=\{1,\dots,m_n\}$, but not $n$-large on $\{1,\dots,m_n\}$. The $\ell^2$-sum of the spaces with the unit balls $K_n$, with all coordinates as functionals, satisfies \eqref{eq:B}. It is $C$-large for the union of the sets $A_n$ and for the union of the sets $B_n$, but it is not large. So (U) is true if and only if the question at the end of Section~\ref{ssec:split} has a positive answer for every $C$. In the same way one sees that a positive answer to the question of Section~\ref{ssec:question} would give a bound for the constant of largeness that depends only on $C$.

\begin{theorem}\label{t:stable}
```

### F3 (A1 issue 1, A2 issue 2): Section 1.4, after Corollary 5: credits

Old:

```latex
In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```

New:

```latex
For real scalars part (a) is not new: it is in \cite[Section~1.3]{CPB}, after Theorem~8 there, even under the weaker hypothesis that for all $c<1$ and all $b\in\ell^2_+$ some $f\in X$ with $\|f\|\le1$ has $\sum_jb_j|x_j(f)|\ge c|b|$; and it follows from \cite[Theorem~5.3]{LS}, because the solutions $v$ in the proof below vanish outside of the support of $b$. Part (b) was known with $2M_1C$ in place of $M_1C$ if the projections map $\cK$ into $M_1\cK$ for all $q$ \cite[Corollary~5.4]{LS}.

In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```

### F3b (A1 issue 1): Section 1.7: claim of novelty

Old:

```latex
As far as we know, the theorems of this paper are new; the fact that
```

New:

```latex
As far as we know, the theorems of this paper are new (on Corollary~\ref{c:sections} see the remark after it); the fact that
```

### F4 (A2 issue 3, A1 issue 4): Section 1.6: Bang's method needs a lower bound for the norms

Old:

```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space.
```

New:

```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space with $\|x_j\|^2\ge c_0>0$ for all $j$.
```

### F4b (A2 issue 3): Section 1.6: the constant

Old:

```latex
such that $\ip{V(y)}y$ is as large as possible, solves all right sides.
```

New:

```latex
such that $\ip{V(y)}y$ is as large as possible, solves all right sides with the constant $1/c_0$.
```

### F5 (A1 issue 4, A2 optional O3): Section 1.6, after Theorem 8: relation to Bang's argument

Old:

```latex
For $B=\emptyset$, a linear symmetric positive $V$ and $\eps\to0$ this is Bang's argument.
```

New:

```latex
For a linear symmetric $V$ and $\eps\to0$ this is Bang's argument; there \eqref{eq:V4} is needed only for multiples of the unit vectors, because the signs can be changed one after another.
```

### F6 (A1 issue 5, A2 issue 4): Section 1.7: UMD spaces

Old:

```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM} or a UMD space \cite{MM},
```

New:

```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive (for example a UMD space) \cite{MM}, for $X=C(T;Y)$ with a compact space $T$ and a UMD space $Y$ \cite{MM},
```

### F7 (A1 issue 6, A2 issue 5): abstract: complex scalars

Old:

```latex
a statement on convex bodies in $\R^m$ with constants that do not depend on $m$
```

New:

```latex
a statement on convex bodies in $\R^m$ (in $\C^m$ for complex $X$) with constants that do not depend on $m$
```

### F7b (A2 issue 5): abstract: two theorems, not one hypothesis

Old:

```latex
in particular if $X$ has the finite property with every constant $C>1$, and if the spill of approximants to later coordinates stays bounded.
```

New:

```latex
in particular if $X$ has the finite property with every constant $C>1$. The same holds if the spill of approximants to later coordinates stays bounded.
```

### F8 (A1 issue 7): Section 3.2: sum of the terms

Old:

```latex
and the other terms are at most $\frac18R_k$ if $q_{k-1}$ is large enough
```

New:

```latex
and the sum of the other terms is at most $\frac18R_k$ if $q_{k-1}$ is large enough
```

### O1 (optional: A2 O1): Section 1.5: reflexive spans; Theorem 7 in the setting of the source

Old:

```latex
The space $X$ in Theorem~\ref{t:one} is a quotient of $\ell^1$.
```

New:

```latex
If the closed linear span of the $x_j$ in $X^*$ is reflexive, the condition on finite subsystems for $a$ alone is always sufficient \cite[Proposition~6]{MM}. The space $X$ in Theorem~\ref{t:one} is a quotient of $\ell^1$. The common kernel of the $x_j$ is $\{0\}$; so by Section~\ref{ssec:question} it can be regarded as a space of functions with an orthonormal system.
```

### O2 (optional: A1 O2, A2 O2): Section 1.7: exponent for C close to 1

Old:

```latex
then $a$ has a solution on $\N$ \cite{CPB}.
```

New:

```latex
then $a$ has a solution on $\N$ \cite{CPB}; if $C\le1/(1-\eps)$ with a small $\eps$, then $\gamma=66\eps$ is enough \cite[Theorem~3(b)]{SC}.
```

### O2b (optional: A1 O2, A2 O2): references

Old:

```latex
\bibitem{dLKK}
```

New:

```latex
\bibitem{SC}
Curated by Paata Ivanisvili, \emph{The method of successive corrections in the coefficient problem}, companion preprint, version~1.1, 2026.

\bibitem{dLKK}
```
