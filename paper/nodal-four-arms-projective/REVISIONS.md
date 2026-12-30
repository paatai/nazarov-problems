Curated by Paata Ivanisvili

# Revisions of paper/nodal-four-arms-projective

**30 December 2026, 14:17 PT: one word.** In the dated note at the end of Section 9 the word `(drafts)` is deleted: the cited papers `nodal-four-arms-projective-2` and `nodal-lines-topology-transport` are final now (version 1.1 each, two paper audits each). Old: `in two later papers of this collection (drafts), \emph{` New: `in two later papers of this collection, \emph{` No other change. `main.tex` md5 `15d6d5f522feeffaa0a42582b40d7bde` (before: `8e22a31fed34bba7baa5a6354cc94004`), `main.pdf` md5 `d5906a2401d37289a9d9c445cd050ab8` (changes with every build), 21 pages as before.

## Version 2.1 (final), 30 December 2026, 02:16 PT

- Base: version 2.0 (draft of 30 December 2026, 01:14 PT), `main.tex` md5 `ff48eb6845d20b4af2fb1a712634a01a`, 20 pages, 19 references. New: 20 pages, 20 references, `main.tex` md5 `491857f45b38a25accd7d2dd264a5592`.
- Reason: the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`). A1.n and A2.n are the numbers of their lists of necessary changes.
- **No proof changes in substance:** one hypothesis that was used and not written is added in Section 8.2 (15, 16), and a few reasons are completed (11, 12, 13, 14, 17, 19). Two statements say more than before: Theorem 1.1(b) holds for all T >= C R^C (before: T >= T_0(R)), as Section 8.3 shows, and Corollary 1.2 has a part (c) on the plane wave. Both auditors confirm both points. No number of a statement or an equation changed (86 labels compared).

### 1. First line, preamble (line 1 of version 2.0; A1.5)

Reason: rule of the collection.

Old:
```latex
\documentclass{amsart}
```
New:
```latex
% Curated by Paata Ivanisvili
\documentclass{amsart}
```

### 2. Preamble (line 40 of version 2.0; A1.5)

Reason: two macros that are not used.

Old:
```latex
\DeclareMathOperator{\Var}{Var}
\DeclareMathOperator{\sgn}{sgn}
```
New:
```latex
(deleted)
```

### 3. Abstract (line 55 of version 2.0; A2.7)

Reason: range of n, as in Theorem 1.3.

Old:
```latex
For even $n$ this has probability
```
New:
```latex
For even $n\ge4$ this has probability
```

### 4. Section 1.1 (line 63 of version 2.0; A2.4)

Reason: the question of the source is quoted verbatim.

Old:
```latex
In \cite[Question~6.2]{NS10} they asked for the mean number of components that are much larger, for instance of those whose diameter is comparable to $n^{-\alpha}$, $0<\alpha<1$.
```
New:
```latex
In \cite[Question~6.2]{NS10} they asked: ``Estimate the mean number of large components of the nodal set whose diameter is much bigger than $1/n$. For instance, of those whose diameter is comparable to $n^{-\alpha}$ with $0<\alpha<1$.''
```

### 5. Theorem 1.1(b) (line 74 of version 2.0; A1, optional O1)

Reason: optional item O1 of audit 1; Section 8.3 gives this value of T_0(R), and audit 2 derived it, too.

Old:
```latex
For all $R\ge1$ and all $T\ge T_0(R)$
```
New:
```latex
For all $R\ge1$ and all $T\ge CR^C$
```

### 6. Section 1.1 (line 81 of version 2.0; A2.5)

Reason: "at least" was missing.

Old:
```latex
there is at least one component of diameter $R/n$ with probability
```
New:
```latex
there is at least one component of diameter at least $R/n$ with probability
```

### 7. Corollary 1.2, new part (c) (line 86 of version 2.0; A1.2)

Reason: the plane wave; the sheet N091 says that the paper contains it (optional item 1 of audit 2).

Old:
```latex
and at most $C\,n^{1+\alpha-c(1-\alpha)}$.
```
New:
```latex
and at most $C\,n^{1+\alpha-c(1-\alpha)}$.
\item[(c)] With the same $C_*$, for all $R\ge2$ and all sufficiently large $T$ (depending on $R$), the mean number of components of $\{F=0\}$ in the disc $\{|x|<T\}$ with a diameter between $R$ and $R^{C_*}$ is at least $T^2R^{-C_*}$.
```

### 8. Section 1.2 (line 119 of version 2.0; A1.1, A2.1)

Reason: the bound was stated without a range of r; for all r it contradicts Theorem 1.3. Text of audit 2.

Old:
```latex
Such bounds, $\pi_4^F(r)\le Cr^{-a}$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ with some $a>0$, are proved in \cite{NFA};
```
New:
```latex
Such bounds, $\pi_4^F(r)\le Cr^{-a}$ for $r\ge1$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ for $1\le r\le cn$, with some $a,c>0$, are proved in \cite[Theorem~1.1]{NFA};
```

### 9. Section 1.3 (line 122 of version 2.0; A2.6)

Reason: hypothesis and reference.

Old:
```latex
For positively correlated planar fields crossing estimates of the type of Russo, Seymour and Welsh are available;
```
New:
```latex
For positively correlated planar fields with the symmetries of the square crossing estimates of the type of Russo, Seymour and Welsh are available \cite{KST23};
```

### 10. Heading of Section 3.2 (line 264 of version 2.0; A2.11)

Reason: PDF bookmark without mathematics.

Old:
```latex
\subsection{A path from $f$ to $-f$}\label{ss:path}
```
New:
```latex
\subsection{A path from \texorpdfstring{$f$}{f} to \texorpdfstring{$-f$}{-f}}\label{ss:path}
```

### 11. Proof of Lemma 4.1 (line 338 of version 2.0; A2.3)

Reason: range of the quoted formula. The letter t instead of x, because x is a point of the plane in this proof.

Old:
```latex
give, up to the convention for the sign,
```
New:
```latex
give, up to the convention for the sign (the first formula is stated there for arguments larger than $1$; both sides are polynomials in the argument $t$ and in $(t^2-1)^{1/2}$, so it holds for $t=\cos\frac rN$, too),
```

### 12. Proof of Theorem 1.5 (line 531 of version 2.0; A2.8)

Reason: s = 0 is not allowed in Proposition 7.1.

Old:
```latex
Let $p=\pi_4^{(n)}(4R)$.
```
New:
```latex
Let $p=\pi_4^{(n)}(4R)$. In (a) we may assume that $p>0$.
```

### 13. Section 7.4 (line 690 of version 2.0; A2, optional 3)

Reason: optional item 3 of audit 2: why Lemma 7.6 is not applied to g.

Old:
```latex
By Lemma~\ref{lem:stable} for $f_y$ and $f-f(y)\chi_y$ we have $\rho_g(y)\ge\rho_0-t^{0.2}$, and by
```
New:
```latex
By Lemma~\ref{lem:stable} for $f_y$ and $f-f(y)\chi_y$ we have $\rho_g(y)\ge\rho_0-t^{0.2}$, because $g=f-f(y)\chi_y$ in $B(y,r_*-1)$. (The lemma is not applied to $g$ itself: near the boundary of $B(y,r_*)$ there may be points of the discs about other contacts, where $\nabla(g-f)$ can be of the order $s\,t^{-0.1}$.) By
```

### 14. Proof of Lemma 7.8, Step 3 (line 745 of version 2.0; A2, optional 4)

Reason: optional item 4 of audit 2.

Old:
```latex
moves there by an isotopy with the speed $|\partial_ug_u|/|\nabla g_u|$.
```
New:
```latex
moves there by an isotopy with the speed $|\partial_ug_u|/|\nabla g_u|$; in particular no component of it appears or disappears there.
```

### 15. Section 8.2, Step 3 (line 813 of version 2.0; A2.2)

Reason: a hypothesis that is used was not written.

Old:
```latex
Let $\Omega$ be the event that $\nm{f-F}_{C^4(D_{4r})}\le n^{-1.9}$ and that no $z\in D_{4r}$ satisfies
```
New:
```latex
Let $\Omega$ be the event that $\nm{f-F}_{C^4(D_{4r})}\le n^{-1.9}$, that $\nm F_{C^2(D_{4r})}\le\log n$, and that no $z\in D_{4r}$ satisfies
```

### 16. Section 8.2, Step 3 (line 813 of version 2.0; A2.2)

Reason: its probability.

Old:
```latex
as $(F(z),\nabla F(z))$ has a bounded density, $\P(\Omega^c)
```
New:
```latex
as $(F(z),\nabla F(z))$ has a bounded density, and as by (Q7) the norm of $F$ exceeds $\log n$ with probability at most $Cr^2e^{-c\log^2n}$, we have $\P(\Omega^c)
```

### 17. Section 8.3 (line 822 of version 2.0; A2, optional 5)

Reason: optional item 5 of audit 2: reason for the bound by critical points.

Old:
```latex
The number of components in a disc is at most the number of critical points in it, and by Lemma~\ref{lem:crit} this has a bounded second moment, uniformly in $n$.
```
New:
```latex
The number of components in a disc is at most the number of critical points in it: the nodal domain next to a component on its inner side lies in the disc and contains a critical point, and different components have different such domains. By Lemma~\ref{lem:crit} the number of critical points has a bounded second moment, uniformly in $n$.
```

### 18. Section 8.3, end (line 822 of version 2.0; A1, optional O1)

Reason: value of T_0(R), see Theorem 1.1(b).

Old:
```latex
So $\E N_{R-1}(T;F)\ge c\,T^2R^{-K}$. This proves Theorem~\ref{thm:main}(b). \qed
```
New:
```latex
So $\E N_{R-1}(T;F)\ge c\,T^2R^{-K}$ for $T\ge4C_8R^K$. This proves Theorem~\ref{thm:main}(b). \qed
```

### 19. Section 8.4, (a) (line 825 of version 2.0; A1.3, A2.9)

Reason: the case in which R^(C_*) lies between cn and n. Text of audit 2.

Old:
```latex
(a) By Theorem~\ref{thm:main}(a) the mean number in question
```
New:
```latex
(a) By Theorem~\ref{thm:main}(a), whose upper bound holds for $1\le R\le n$ with another constant because $N_R$ decreases in $R$, the mean number in question
```

### 20. Section 8.4, end (line 825 of version 2.0; A1.2)

Reason: proof of Corollary 1.2(c).

Old:
```latex
(b) is Theorem~\ref{thm:main}(a) with $R=n^{1-\alpha}$. \qed
```
New:
```latex
(b) is Theorem~\ref{thm:main}(a) with $R=n^{1-\alpha}$. (c) follows from Theorem~\ref{thm:main}(b) in the same way as (a). \qed
```

### 21. Section 9, (1) (line 833 of version 2.0; A1.4, A2.10)

Reason: "one or two" explained. Text of audit 2.

Old:
```latex
there are at least one or two components of this size with probability close to $1$ \cite{LNC}.
```
New:
```latex
with probability close to $1$ there is at least one component of this size, and for even $n$ at least two, since then no component is invariant under $x\mapsto-x$ \cite{LNC,EJN07}.
```

### 22. References (line 877 of version 2.0; A2.6)

Reason: new reference [12]; the later numbers of the references move by one.

Old:
```latex
\bibitem{NDB}
```
New:
```latex
\bibitem{KST23}
L.~K\"ohler-Schindler and V.~Tassion, \emph{Crossing probabilities for planar percolation}, Duke Math. J. \textbf{172} (2023), no.~4, 809--838; arXiv:2011.04618.

\bibitem{NDB}
```

### 23. References, [NFA] (line 884 of version 2.0; merger)

Reason: version of the companion paper that is quoted now with a theorem number (merger).

Old:
```latex
\emph{Zero saddles with four arms and the variance of the number of nodal components of random spherical harmonics}, companion paper, 2026.
```
New:
```latex
\emph{Zero saddles with four arms and the variance of the number of nodal components of random spherical harmonics}, companion paper, version~1.1, 2026.
```

### 24. References (line 892 of version 2.0; merger)

Reason: formatting only: the last reference stays on page 20 (merger).

Old:
```latex
\bibitem{NS20}
```
New:
```latex
\enlargethispage{26pt}
\bibitem{NS20}
```

## Older versions

**Version 2.0, 30 December 2026, 01:14 PT** (md5 ff48eb6845d20b4af2fb1a712634a01a). New main theorem (power bounds at all scales). Numbers of the theorems, version 1.0 -> 2.0: Theorem 1.1 -> 1.3 (even n); Theorem 1.2 -> 1.4 (four arms, power bound); Theorem 1.3 (window of diameters, with the upper bound for four arms as input) -> contained in Corollary 1.2(a), now without this input; Corollary 1.4 -> Corollary 1.2(b). New: Theorem 1.1, Theorem 1.5, Sections 7 and 8. Removed: old Section 7. Sections 2 to 6 unchanged, except: (Q3) is stated for Borel marks, (Q6) contains the intersection of two non-contractible curves, (Q8) is new. The equation with the upper bound for four arms is removed; `paper/nodal-four-arms` is only mentioned.

**Version 1.0, 30 December 2026, 00:24 PT** (md5 c6439dc44750b40ff77040bb3ec8cd15): first version.
