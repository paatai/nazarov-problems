Curated by Paata Ivanisvili

# Revisions of paper/near-saddle-connections

## Version 1.1 (final), 30 December 2026, 02:48 PT

- Base: version 1.0 (draft of 30 December 2026, 02:16 PT), `main.tex` md5 `1ef49c631d3f972132b8c2e7b417586b`, 14 pages, 7 references. New: 15 pages, 9 references, `main.tex` md5 `1e9ceb06099ac08c449dff5bd75d6580`.
- Reason: the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`). A1.n and A2.n are the numbers of their lists of necessary changes; "optional" means their lists of optional items.
- **No statement of a theorem, proposition, lemma or corollary changes, and no proof changes in substance.** One reason is completed in the proof of Lemma 5.2, and Definition 1.4 says what is meant if both separatrices of s end at e. New is a paragraph after Definition 1.4, which defines the word "precision" and proves the inequality in it (two lines, audit 2; checked by the merger, who was auditor 1). No number of a statement or an equation changed (70 labels compared). The references [5], [6], [7] are now [6], [7], [8].

### 1. Abstract (line 49 of version 1.0; A2.6, A1 optional 6)

Reason: Theorem 1.2 has the constant C_0.

Old:
```latex
Outside an event of probability $e^{-N^{7/5}}$, at least
```
New:
```latex
Outside an event of probability at most $Ce^{-N^{7/5}}$, at least
```

### 2. Section 1.1 (line 61 of version 1.0; A1.5)

Reason: the question of the source is quoted verbatim.

Old:
```latex
In \cite[Question~12.4]{NSV07} the authors ask for the order of decay of $\PP\{N_z>N\}$ as $N\to\infty$.
```
New:
```latex
Question~12.4 of \cite{NSV07} reads: ``Find the order of decay of $\PP\{N_z>N\}$ as $N\to\infty$.''
```

### 3. Section 1.2 (line 84 of version 1.0; A2.2)

Reason: the word "precision" was used before its definition.

Old:
```latex
the exceptional probability is $C_0\exp(-N^{7/5})$ and the precision is $e^{-2T}=\exp(-2c_0N^{2/5})$.
```
New:
```latex
the exceptional probability is $C_0\exp(-N^{7/5})$, and $e^{-2T}=\exp(-2c_0N^{2/5})$.
```

### 4. Section 1.2, after Proposition 1.3 (line 94 of version 1.0; A1.6)

Reason: Proposition 1.3 is stated for gamma <= 1 only.

Old:
```latex
By \eqref{known} it cannot hold with $\gamma>1$.
```
New:
```latex
By \eqref{known} it cannot hold with $\gamma>1$, because the proof of Proposition~\ref{p:red} works for every $\gamma>0$ and would give $p>\frac75$.
```

### 5. Definition 1.4 and new paragraph after it (line 102 of version 1.0; A2.2, A1.2, A2 optional 6)

Reason: "precision" is defined and proved for every admissible arc, without regularity. So the sentence after Corollary 1.9 is correct as it stands (A1.2). The definition says what is meant if both separatrices of s end at e.

Old:
```latex
(If there is no admissible arc, then $(s,e)$ is $D$-short.)
\end{definition}
```
New:
```latex
(If there is no admissible arc, then $(s,e)$ is $D$-short. If both descending separatrices of $s$ end at $e$, then the condition is meant for both choices of $\delta$.)
\end{definition}

If $(s,e)$ is $T$-thin, then the near-connections have the \emph{precision} $e^{-2T}$ in the following sense. For every admissible arc $J$ and $I$ as in the definition, the points $w\in B(e)$ from which the flow reaches $I$ have $T(w)\ge T$. They fill the area $\int_I\int_0^\infty\abs{\nabla U}\,e^{-2t}\,dt\,\abs{dz}=\frac12\int_I\abs{\nabla U}\,\abs{dz}$. Hence $\int_I\abs{\nabla U}\,\abs{dz}\le2\pi e^{-2T}$. In the regular cells defined below it follows that $\abs{b^\pm-y}\le Ce^{-2T}$ for suitable arcs $J$ (Lemma~\ref{l:thinshort}).
```

### 6. Section 1.3, after Theorem 1.6 (line 129 of version 1.0; A2.3, A2 optional 4)

Reason: independence holds only approximately; why the distance is essential.

Old:
```latex
This is essential: events of precision $e^{-2T}$ are independent only at distances of order $\sqrt T$.
```
New:
```latex
This is essential: in general, events of precision $e^{-2T}$ are almost independent only at distances of order $\sqrt T$. With $R$ of order $\sqrt T$ only about $N/T$ of $N$ cells could be used, and the exponent $mT$ would only be of order $N$.
```

### 7. Section 1.5 (line 155 of version 1.0; A1 optional 7)

Reason: exact places; Section 12.2 states the tail e^(-2t) of the travel time (Lemma 2.1).

Old:
```latex
is also from \cite[Section~8]{NSV07}.
```
New:
```latex
is also from \cite[Sections~8.1 and~12.2]{NSV07}.
```

### 8. Section 1.5 (line 155 of version 1.0; A1.1)

Reason: credit: the description of neighbours by saddles is in the source.

Old:
```latex
The description of neighbours by saddles, and the fact that almost surely there are no gradient curves from saddle to saddle, are from \cite{GB}.
```
New:
```latex
That the neighbours of a basin are given by the saddles joined to its zero is said in \cite[Section~12.3]{NSV07}. The exact form, which allows for double edges and loops (see (E4) in Section~\ref{s:as}), and the fact that almost surely there are no gradient curves from saddle to saddle, are from \cite{GB}.
```

### 9. Section 1.5 (line 155 of version 1.0; A2.1)

Reason: the number of the lemma.

Old:
```latex
along a connection (a Melnikov integral), and
```
New:
```latex
along a connection (a Melnikov integral, \cite[Lemma~3.3]{GB}), and
```

### 10. Section 1.5 (line 155 of version 1.0; A2.1)

Reason: credit: [GB, Lemma 3.4] is a proof and has the device of Lemma 5.1. "this fact" is written out, because a sentence stands between now.

Old:
```latex
and the remark that it does not vanish for a suitable polynomial perturbation. Theorem~\ref{t:price} is a quantitative and joint version of this fact.
```
New:
```latex
and the construction of a polynomial perturbation for which it does not vanish \cite[Lemma~3.4]{GB}. The construction in Lemma~\ref{l:phi}, by polynomial approximation on the curve, is taken from there; new are the same sign along the whole curve, also at saddles in its interior, and the comparison lemma (Lemma~\ref{l:comp}). Theorem~\ref{t:price} is a quantitative and joint version of the statement that there are no gradient curves from saddle to saddle.
```

### 11. Section 1.5, end (line 155 of version 1.0; A1 optional 5, A2 optional 5)

Reason: nearest known result to Proposition 7.2.

Old:
```latex
on the number of solutions of $\ov z=r(z)$ for rational functions $r$.
```
New:
```latex
on the number of solutions of $\ov z=r(z)$ for rational functions $r$. For large classes of Gaussian fields all moments of the number of critical points are finite \cite{GS24}; that theorem applies here directly only to the first two moments, because $G=f'-\ov zf$, whose zeros are the critical points of $U$, satisfies $\partial_{\ov z}^2G=0$.
```

### 12. Section 1.6 (line 158 of version 1.0; A1.4)

Reason: credit.

Old:
```latex
by a theorem of Lavrentiev.
```
New:
```latex
by a theorem of Walsh \cite{Wal27}.
```

### 13. Section 1.6 (line 158 of version 1.0; A1.3)

Reason: a lower bound for the speed is proved only for the first separatrix.

Old:
```latex
Then the separatrix that starts at the saddle $s$ moves to the left, and the separatrix that ends at the saddle at the end of the near-connection, followed upwards, moves to the right, both with a speed that is bounded below.
```
New:
```latex
Then the separatrix that starts at the saddle $s$ moves to the left, with a speed that is bounded below, and the separatrix that ends at the saddle at the end of the near-connection, followed upwards, moves to the right.
```

### 14. Section 2.2, (E1) (line 182 of version 1.0; A1 optional 2)

Reason: reason.

Old:
```latex
have the full degree and simple zeros.
```
New:
```latex
have the full degree and simple zeros, because their coefficients are independent Gaussian variables.
```

### 15. Section 3, Positions (line 270 of version 1.0; A1.8)

Reason: N_0 is a constant in Section 8.

Old:
```latex
Let $N_0\ge N$, and let $b_k,s_k$ be as in \eqref{choice}.
```
New:
```latex
Let $N_z\ge N$ (for $z=0$), and let $b_k,s_k$ be as in \eqref{choice}.
```

### 16. Section 5.1, proof of Lemma 5.1 (line 342 of version 1.0; A1.4)

Reason: credit.

Old:
```latex
By Lavrentiev's theorem, a special case of Mergelyan's theorem \cite[Theorem~20.5]{Rud87}, there is
```
New:
```latex
By Walsh's theorem on polynomial approximation on arcs \cite{Wal27}, a special case of Mergelyan's theorem \cite[Theorem~20.5]{Rud87}, there is
```

### 17. Section 5.2 (line 348 of version 1.0; A1 optional 3)

Reason: used in the proof of Lemma 6.1 for p = q_k(F).

Old:
```latex
are saddles $q_i(F)$ close to $q_i$, $0\le i\le k$.
```
New:
```latex
are saddles $q_i(F)$ close to $q_i$, $0\le i\le k$, and $U_F(q_i(F))$ decreases in $i$.
```

### 18. Section 5.2, proof of Lemma 5.2 (line 364 of version 1.0; A2.5, A1 optional 1)

Reason: the reason was missing.

Old:
```latex
Let $\zeta=q_k$. Then for large $n$ the points $\zeta_n$ lie on $\sigma_{F_n}$, and $\tau$ is the tangent of $\gamma_0$ at its end point $q_k$.
```
New:
```latex
Let $\zeta=q_k$. If $\zeta_n\in\beta_n$, then $U_{F_n}(\zeta_n)-U_{F_n}(q_k(F_n))\to0$; so the part of $\beta_n$ after $\zeta_n$ stays close to $q_k$ and lies on $\sigma_{F_n}$. Hence for large $n$ all points $\zeta_n$ lie on $\sigma_{F_n}$, and $\tau$ is the tangent of $\gamma_0$ at its end point $q_k$.
```

### 19. Section 5.3, proof of Lemma 5.3 (line 382 of version 1.0; A1 optional 4)

Reason: the prime has two meanings.

Old:
```latex
``Left'' and ``right'' are meant for a walk along $\gamma_0$ from $q_0$ to $q_k$.
```
New:
```latex
Here and in Section~\ref{s:product} $F'$ and $F_j'$ are second functions, not derivatives; $F_\theta'$ and $(\,\cdot\,)'$ are derivatives. ``Left'' and ``right'' are meant for a walk along $\gamma_0$ from $q_0$ to $q_k$.
```

### 20. Remark 6.2 (line 473 of version 1.0; A2.4, A1.7)

Reason: the statement is not proved.

Old:
```latex
For $m=1$ and fixed $D,K$ the order $e^{-2T}$ is natural: the distance between a separatrix and a near-connection is a random variable with a bounded density.
```
New:
```latex
For $m=1$ and fixed $D,K$ we expect that the order $e^{-2T}$ cannot be improved, because the distance between a separatrix and a near-connection should have a density that is positive near $0$. We do not prove this.
```

### 21. References (line 601 of version 1.0; A2 optional 3)

Reason: theorem numbers are quoted, so the version is given.

Old:
```latex
\emph{Neighbouring basins of the gradient flow of the Gaussian entire function potential}, preprint, 2026.
```
New:
```latex
\emph{Neighbouring basins of the gradient flow of the Gaussian entire function potential}, preprint, version of 22~December 2026.
```

### 22. References (line 602 of version 1.0; A2 optional 3)

Reason: theorem numbers are quoted, so the version is given.

Old:
```latex
\emph{Tails of the number of neighbouring basins for the gradient flow of the Gaussian entire function potential}, preprint, 2026.
```
New:
```latex
\emph{Tails of the number of neighbouring basins for the gradient flow of the Gaussian entire function potential}, preprint, version of 22~December 2026.
```

### 23. References (line 603 of version 1.0; A2 optional 3)

Reason: theorem numbers are quoted, so the version is given.

Old:
```latex
\emph{Tail estimates for the basins of the gradient flow of a Gaussian entire function}, preprint, 2026.
```
New:
```latex
\emph{Tail estimates for the basins of the gradient flow of a Gaussian entire function}, preprint, version of 22~December 2026.
```

### 24. References (line 604 of version 1.0; A1 optional 5, A2 optional 5)

Reason: new reference.

Old:
```latex
\bibitem{KN06} D.~Khavinson
```
New:
```latex
\bibitem{GS24} L.~Gass, M.~Stecconi, \emph{The number of critical points of a Gaussian field: finiteness of moments}, Probab.\ Theory Related Fields \textbf{190} (2024), no.~3--4, 1167--1197, doi:10.1007/s00440-024-01273-5, arXiv:2305.17586.
\bibitem{KN06} D.~Khavinson
```

### 25. References (line 606 of version 1.0; A1.4)

Reason: new reference.

Old:
```latex
\emph{Real and complex analysis}, third edition, McGraw-Hill, New York, 1987.
```
New:
```latex
\emph{Real and complex analysis}, third edition, McGraw-Hill, New York, 1987.
\bibitem{Wal27} J.~L.~Walsh, \emph{\"Uber die Entwicklung einer Funktion einer komplexen Ver\"anderlichen nach Polynomen}, Math.\ Ann.\ \textbf{96} (1927), 437--450, doi:10.1007/BF01209180.
```

## Older versions

**Version 1.0, 30 December 2026, 02:16 PT** (md5 1ef49c631d3f972132b8c2e7b417586b): first version, draft.
