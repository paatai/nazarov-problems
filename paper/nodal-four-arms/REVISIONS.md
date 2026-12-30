Curated by Paata Ivanisvili

# Revisions of paper/nodal-four-arms

**30 December 2026, 14:17 PT: one word.** In the dated note at the end of Section 12 the word `(draft)` is deleted: the cited paper `nodal-four-arms-projective-2` is final now (version 1.1, two paper audits). Old: `in a later paper of this collection (draft), \emph{` New: `in a later paper of this collection, \emph{` No other change. `main.tex` md5 `8d052ef8f1dccd0cfdba7c6dd6c6d127` (before: `4817b5d2fcf054ddf4a1338d8f8ee39c`), `main.pdf` md5 `9a223d78da2ecd6500244b88bad7289d` (changes with every build), 26 pages as before.

## Version 1.1 (final), 30 December 2026, 01:39 PT

- Base: version 1.0 (draft of 30 December 2026, 00:17 PT), `main.tex` md5 `5483fa18cd59c2b026953c3d69a704dc`, 25 pages, 18 references. New: 26 pages, 21 references, `main.tex` md5 `d18d0cb17d70f9e807df2ee7260e882c`.
- Reason: the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`). A1.n and A2.n are the numbers of their lists of necessary changes.
- **No statement of a theorem and no proof is changed**, except that Lemma 9.3 is now stated for every interval in [a_1,ρ] (same proof), that one missing case is added in the proof of Lemma 5.1, and that one reason in Section 11.2 is completed. No number of a statement or an equation changed.

### 1. Abstract (line 56 of version 1.0; A1.1, A2.2)

Credit: the method of proof is B. Chen's.

Old:
```latex
For the random plane wave B.~Chen had proved that the probability tends to $0$.
```
New:
```latex
For the random plane wave B.~Chen had proved that the probability tends to $0$; our proof of the estimate uses his method.
```

### 2. Section 1.1, after (1.1) (line 68 of version 1.0; A1.2)

The best known upper exponent was missing.

Old:
```latex
for large $n$ \cite[Theorem~1]{VL}, \cite[Theorem~1.1]{VU}.
```
New:
```latex
for large $n$ \cite[Theorem~1]{VL}, \cite[Theorem~1.1]{VU}; the exponent $\frac52$ can be lowered by a positive number that is not explicit \cite[after Theorem~1.2]{VU}.
```

### 3. Section 1.3, after Theorem 1.2 (line 96 of version 1.0; A1.3)

The earlier bounds for the plane wave were missing.

Old:
```latex
\end{theorem}

\begin{theorem}\label{thm:max}
```
New:
```latex
\end{theorem}
For the random plane wave the bounds $cR\le\Var N(R;F)\le CR^{5/2}$ for large $R$ were known \cite[Theorem~2]{VL}, \cite[Theorem~1.1(b)]{VU}.

\begin{theorem}\label{thm:max}
```

### 4. Section 1.4, "Four-arm saddles" (line 110 of version 1.0; A1.7)

For squares the probability is 1/2 by symmetry.

Old:
```latex
not even crossing estimates for boxes are known;
```
New:
```latex
not even crossing estimates for rectangles are known, except for squares, where the probability is $\frac12$ by symmetry;
```

### 5. Section 1.4, "Four-arm saddles" (line 110 of version 1.0; A1.8)

F denotes the plane wave; the quoted paper treats general fields.

Old:
```latex
of the mean density of the components of $\{F\ge\ell\}$, as a function of $\ell$, from
```
New:
```latex
of the mean density of the components of $\{G\ge\ell\}$ for planar Gaussian fields $G$, as a function of $\ell$, from
```

### 6. Section 1.4, "The theorem of Chen" (line 112 of version 1.0; A1.1, A2.1)

Credit: complete description of what is taken from Chen's text (text of audit 2; the sentence on o(R) from audit 1).

Old:
```latex
The method of our Sections~\ref{s:entropy}--\ref{s:divergence} is his: the relative entropy of the signs of the near-critical values, the directions $V_p$ of Section~\ref{s:directions}, and the conjugation that is used for their divergence. We do not quote anything from his text; all statements are proved here.
```
New:
```latex
The method of our Sections~\ref{s:setup}--\ref{s:divergence} is his, and in the following points we follow his text closely: the rectangles about the saddles, the random selection of the switches and the graph with its terminals in Section~\ref{ss:switches}; the treatment of the points with a small $2$-jet in Lemma~\ref{lem:good}; the exploration inequality and the bound for the entropy in Lemmas~\ref{lem:explore} and~\ref{lem:entropy}, which are his inequalities (1) and (2); the weights $m^\tau$, the operators $A$ and $B_p$, the directions $V_p$ and the integration by parts with its jump terms in Section~\ref{s:directions}; the conjugation and the estimate of the terms of the derivative in Section~\ref{s:divergence}. He relates the exploration to the two-ghost inequality of Hutchcroft \cite{Hut20}. None of his results is used without proof.
```

### 7. Section 1.4, "The theorem of Chen" (line 112 of version 1.0; A1.1, A2.1)

Credit: complete description of what is taken from Chen's text (text of audit 2; the sentence on o(R) from audit 1).

Old:
```latex
The number of large clusters is not bounded in our situation; that it is smaller by a power than the number of the saddles that can be switched follows from our estimate for the number of long nodal arcs \cite[Theorem~8]{NDB}, see (Q4) below, and this gives the rate $R^{-a}$.
```
New:
```latex
The number of large clusters is not bounded in our situation. Chen shows by an ergodic argument that it is $o(R)$ in the mean. That it is smaller by a power than the number of the saddles that can be switched follows from our estimate for the number of long nodal arcs \cite[Theorem~8]{NDB}, see (Q4) below, and this gives the rate $R^{-a}$. The splitting $f=\alpha u+\delta v$ of \cite{NS20}, here with fixed $u$, and the estimates under the Palm law in Section~\ref{s:palmend} make the other errors powers of $R$, too.
```

### 8. Section 1.4, "The theorem of Chen" (line 112 of version 1.0; A2.3)

Credit: known exact covariance formulas (in the text of audit 2 "saddles" was replaced by "critical points", because extrema count in both quoted papers).

Old:
```latex
and the identity \eqref{eq:identity}, on which they rest, are new.
```
New:
```latex
and the identity \eqref{eq:identity}, on which they rest, are new. Exact covariance formulas in which the critical points at the given level enter with a sign and are integrated against the covariance kernel are due to Beliaev, Muirhead and Rivera \cite{BMR20} for topological events and to Beliaev, McAuley and Muirhead \cite{BMM25} for the number of components; \eqref{eq:identity} is a formula of this kind for the covariance with a functional of the critical points of $u$.
```

### 9. Section 1.5 (line 121 of version 1.0; A1.6)

A factor was missing in words.

Old:
```latex
see \eqref{eq:identity}: it is the integral over $x$ of the Palm mean of
```
New:
```latex
see \eqref{eq:identity}: up to the factor $\delta p_0$, with $p_0$ the density of $(f(x),\nabla f(x))$ at $0$, it is the integral over $x$ of the Palm mean of
```

### 10. Proof of Lemma 5.1 (line 476 of version 1.0; A1.4)

The case in which the critical point lies on the circle.

Old:
```latex
those with two tangencies, or with a tangency and $s_y=0$, a set of dimension at most $D-2$. Here one uses that $P_z,\partial_\tau P_z,\partial_\tau^2P_z$, and the pairs at different points, are independent, by Lemmas~\ref{lem:sep} and~\ref{lem:close}.
```
New:
```latex
those with two tangencies, or with a tangency at $z$ and $s_y=0$ for a point $y_y\ne z$, a set of dimension at most $D-2$. If $y_y=z$, then $f(z)=0$ and $\nabla f(z)=0$ at a point of the circle, and this is again a set of dimension at most $1+D-3$. Here one uses that $P_z,\partial_\tau P_z,\partial_\tau^2P_z$, that $P_z,\partial_1P_z,\partial_2P_z$, and that the vectors belonging to two different points are independent, by Lemmas~\ref{lem:sep} and~\ref{lem:close}.
```

### 11. Lemma 9.3 (line 806 of version 1.0; A2.4)

The lemma is applied to intervals that do not begin at a_1.

Old:
```latex
For $1\le\rho\le\frac{\pi n}2$ and $0<\delta\le1$ with $\delta\log n\le1$, $\EP_x[\cY_{[a_1,\rho]}(x)^2]\le C\delta\rho$.
```
New:
```latex
For $1\le\rho\le\frac{\pi n}2$, every interval $I\subset[a_1,\rho]$ and $0<\delta\le1$ with $\delta\log n\le1$, $\EP_x[\cY_I(x)^2]\le C\delta\rho$.
```

### 12. Section 11.2 (line 904 of version 1.0; A1.5)

Nested curves can enclose the same critical point.

Old:
```latex
$N(R;F)$ is at most the number of critical points of $F$ in $D_R$, because each closed nodal curve encloses one.
```
New:
```latex
$N(R;F)$ is at most the number of critical points of $F$ in $D_R$: a closed nodal curve is the outer boundary of a nodal domain, which contains a critical point, and different curves belong to different domains.
```

### 13. References (line 963 of version 1.0; A2.3 bib)

References for A2.3.

Old:
```latex
\bibitem{BS02}
```
New:
```latex
\bibitem{BMM25}
D.~Beliaev, M.~McAuley, and S.~Muirhead, \emph{A covariance formula for the number of excursion set components of Gaussian fields and applications}, Ann. Inst. Henri Poincar\'e Probab. Stat. \textbf{61} (2025), no.~1, 713--745; arXiv:2303.07823.

\bibitem{BMR20}
D.~Beliaev, S.~Muirhead, and A.~Rivera, \emph{A covariance formula for topological events of smooth Gaussian fields}, Ann. Probab. \textbf{48} (2020), no.~6, 2845--2893; arXiv:1811.08169.

\bibitem{BS02}
```

### 14. References (line 981 of version 1.0; A2.1 bib)

Reference for A2.1.

Old:
```latex
\bibitem{MRV23}
```
New:
```latex
\bibitem{Hut20}
T.~Hutchcroft, \emph{Locality of the critical probability for transitive graphs of exponential growth}, Ann. Probab. \textbf{48} (2020), no.~3, 1352--1371; arXiv:1808.08940.

\bibitem{MRV23}
```

### 15. Preamble (line 45 of version 1.0; A2.5)

First line of all files of the project; unused macro.

Deleted:
```latex
\DeclareMathOperator{\re}{Re}
```

### 16. Line 1 (line 1 of version 1.0; A2.5)

First line of all files of the project; unused macro.

Added:
```latex
% Curated by Paata Ivanisvili
```

### 17. Eight headings (A1.9)

PDF bookmarks without mathematics, to remove the warnings of the build. The printed headings are unchanged. New:
```latex
\section{\texorpdfstring{The directions $V_p$ and the integration by parts}{The directions V\_p and the integration by parts}}
\section{\texorpdfstring{The divergence of $V_p$}{The divergence of V\_p}}
\subsection{\texorpdfstring{The derivative of $Z_{p,\tau}$}{The derivative of Z}}
\subsection{\texorpdfstring{The terms with $U$}{The terms with U}}
\section{\texorpdfstring{Estimates for the identity and proof of Theorem~\ref{thm:var} for $f_n$}{Estimates for the identity and proof of Theorem 1.2 for the spherical harmonics}}
\subsection{\texorpdfstring{The point next to $x$}{The point next to x}}
\subsection{\texorpdfstring{Angular modes about $x$}{Angular modes about x}}
\subsection{\texorpdfstring{Types that are decided near $x$}{Types that are decided near x}}
```
