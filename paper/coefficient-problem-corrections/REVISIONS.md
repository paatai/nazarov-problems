Curated by Paata Ivanisvili

# REVISIONS

## Version 1.1, 30 December 2026, 04:15 PT: final

Fixes of both paper audits. Every old text occurred exactly once in version 1.0 (md5 f1b4f29cc23fbd0a0829a866453f55f4).

### F1 (A1 item 1): abstract

Old:

```latex
A conjecture of Nazarov on the coefficient problem in Banach spaces, which he expects to be false, is equivalent to
```

New:

```latex
An old conjecture on the coefficient problem in Banach spaces, which Nazarov recalled in 1997 and believed to be false, is equivalent to
```

### F2 (A1 item 2, A2 issue 3): abstract

Old:

```latex
We describe the method by a game and show that its cost is between
```

New:

```latex
We describe the method by a game and show that for small $\eta$ its cost is between
```

### F3 (A1 item 3, A2 issue 3): abstract

Old:

```latex
if $d(V)\ge1-\eps$, and a version for all real and complex Banach spaces
```

New:

```latex
if $d(V)\ge1-\eps$ with a small $\eps$, and a version for all real and complex Banach spaces
```

### F4 (A2 issue 4): abstract

Old:

```latex
can be reached with $\log^*(m)+1$ vectors in place of one.
```

New:

```latex
can be reached with $\log^*(m)+1$ vectors of a fixed multiple of $V$ in place of one.
```

### F5 (A2 issue 5): Section 1.1, definition of L(V)

Old:

```latex
L(V)=\max_a\min\{\lambda\ge0:
```

New:

```latex
L(V)=\sup_a\min\{\lambda\ge0:
```

### F5b (A2 issue 5): Section 1.1, definition of L(V)

Old:

```latex
where $a$ and $b$ run through the unit vectors with nonnegative entries.
```

New:

```latex
where $a$ and $b$ run through the unit vectors with nonnegative entries, and $\min\emptyset=\infty$.
```

### F6 (A1 item 4, A2 issue 2(1); optional: A2 no. 1): Section 1.2, after Corollary 2

Old:

```latex
and no refinement of the method that uses only \eqref{eq:answer} can remove the dependence on $m$. This is a statement about the method and not about $L(V)$.
```

New:

```latex
and no choice of the functions $\beta$ and of the signs in the game can remove the dependence on $m$. This answers a question that was left open in \cite[Section~1.4]{RED}. It is a statement about the method and not about $L(V)$.
```

### F6b (A2 issue 2(1), A1 item 4; optional: A1 O3): Section 1.2, end

Old:

```latex
In \cite[Proposition~9]{RED} a lower bound for a smaller class of procedures was shown, in which a coordinate is either left alone or overwritten.
```

New:

```latex
A body also allows two things that are not moves of the game: one may add a multiple $su$ with $|s|<1$, because $V$ is convex, and one may ask for several answers before one chooses their signs. Theorem~\ref{t:game}(b) does not say whether this helps. In \cite[Proposition~9]{RED} the lower bound $c(\eta)(\ln m)^{\eta/3}$ was shown for a smaller class of procedures, in which a coordinate is either left alone or overwritten; so for small $\eta$ these procedures are worse than the strategy in (a).
```

### F7 (A1 item 5, A2 issue 1): Proposition 6(b)

Old:

```latex
Suppose that for every $n\ge1$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with
```

New:

```latex
Suppose that for infinitely many $n$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with
```

### F7b (A1 item 5b (A2 issue 1(2) has a shorter text)): after Proposition 6

Old:

```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$.
```

New:

```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$. If $m_n=m_0^n$, as for repeated compositions of a body in $\R^{m_0}$ with itself, then $\ln(em_n)\le A^n$ holds for every $A>1$ and all large $n$. So a composition of this kind under which $d$ and $L$ are at least multiplicative would give $L(V_0)\le d(V_0)^{-6}$ for all $V_0$.
```

### F7c (A1 item 5c, A2 issue 1(3)): Section 7, proof of (b)

Old:

```latex
for all $n$. Take $n$-th roots and let $n\to\infty$.
```

New:

```latex
for infinitely many $n$. Take $n$-th roots and let $n\to\infty$ along these $n$.
```

### F8 (A2 issue 2(2)): Section 1.5

Old:

```latex
To prove \eqref{eq:Q} one has to use more of $V$, for example the convexity for several vectors that belong to the same $b$, or the fact that the answers of $V$ do not depend on the current vector.
```

New:

```latex
To prove \eqref{eq:Q} one has to leave the game and to use more of $V$, for example the convexity (multiples of an answer, or combinations of several answers to the same $b$), or the fact that the answers of $V$ do not depend on the current vector, so that the signs can be chosen after several answers.
```

### F9 (A1 item 6): Section 1.5

Old:

```latex
A counterexample has to give the answers of the opponent in Theorem~\ref{t:game}(b), or answers that are as harmful, without knowing the current vector.
```

New:

```latex
If \eqref{eq:Q} fails for bodies with $d(V)$ close to $1$, then the answers of these bodies make the cost of every strategy unbounded, as those of the opponent in Theorem~\ref{t:game}(b) do, although a body does not know the current vector.
```

### O1 (optional: A1 O1): Theorem 1(b)

Old:

```latex
\textup{(b)} Let $0<\eta\le\frac12$, $\mu\{j\}=\frac1m$ and $\K=\R$. There is $c(\eta)>0$, which does not depend on $m$, such that for every strategy of the solver there is an opponent against whom the solver does not win with a total cost below $c(\eta)(\ln m)^{\eta^2/24}$.
```

New:

```latex
\textup{(b)} Let $0<\eta\le\frac12$ and $\mu\{j\}=\frac1m$. There are $c(\eta)>0$, which does not depend on $m$, and for every $m$ an opponent against whom no strategy of the solver wins with a total cost below $c(\eta)(\ln m)^{\eta^2/24}$.
```

### O1b (optional: A1 O1b): Section 3, first lines

Old:

```latex
We prove Theorem~\ref{t:game}(b). Now $J=\{1,\dots,m\}$, all scalars are real, and
```

New:

```latex
We prove Theorem~\ref{t:game}(b). Now $J=\{1,\dots,m\}$, the opponent answers with real functions, so that all scalars are real also if $\K=\C$, and
```

### O2 (optional: A1 O2): after Theorem 3

Old:

```latex
For a general constant $c$ in \eqref{eq:dual} the statement (b) is known
```

New:

```latex
The proof also shows: if only $0<a_j\le1$ and $\sum_ja_j^2\le1$, then for arbitrary $z_j\in\K$ some $F\in X$ with $\|F\|\le20$ has $|z_j+x_j(F)|\ge a_j(\ln\frac e{a_j})^{-33\eps}$ for all $j$; see \eqref{eq:step1}. For a general constant $c$ in \eqref{eq:dual} the statement (b) is known
```

### O3 (optional: A2 no. 2): end of Section 4

Old:

```latex
because $\ln\frac e{A_j}\le\ln\frac e{a_j}$. So $2F$ has the required properties.
\end{proof}
```

New:

```latex
because $\ln\frac e{A_j}\le\ln\frac e{a_j}$. So $2F$ has the required properties.
\end{proof}

\emph{The exponents.} If one chooses $f$ in \eqref{eq:answerX} with $\sum_jb_j|x_j(f)|\ge(1-1.1\,\eps)|b|^2$, one can take $\eta^2=2.2\,\eps$ and $\sigma=6.6\,\eps$. As $1.1\cdot6.6/\ln\frac32<18$, the same proof then gives $18\eps$ and $36\eps$ in place of $33\eps$ and $66\eps$.
```

### O4 (optional: A2 no. 3): after Theorem 4

Old:

```latex
The difficulty is to add the vectors without destroying what has been reached.
```

New:

```latex
The difficulty is to add the vectors without destroying what has been reached. The proof gives the same for $m$ functionals $x_1,\dots,x_m$ on a real or complex Banach space $X$ with \eqref{eq:bessel} and \eqref{eq:dual}: there are $F^1,\dots,F^k\in X$ with $\|F^1\|\le C(c,\delta)$, $\|F^i\|\le\delta2^{-i}$ $(2\le i\le k)$ and $\max_i|x_j(F^i)|\ge a_j$ for all $j$.
```

### O5 (optional: A2 no. 5): Section 3.4(a)

Old:

```latex
on $H_k$ let $w_j=|x_j|$. Such indices exist:
```

New:

```latex
on $H_k$ let $w_j=|x_j|$. (As $\rho_km\ge\rho_0m\ge m^{2/3}\ge1$, we have $\lceil5\rho_km\rceil\le6\rho_km$.) Such indices exist:
```

### O6 (optional: A2 no. 6): Section 1.5, credits

Old:

```latex
were studied by Spencer \cite{Sp}; there
```

New:

```latex
were studied by Spencer \cite{Sp} and B\'ar\'any \cite{Bar}; there
```

### O6b (optional: A2 no. 6): references

Old:

```latex
\bibitem{CPB}
```

New:

```latex
\bibitem{Bar}
I.~B\'ar\'any, \emph{On a class of balancing games}, J. Combin. Theory Ser. A \textbf{26} (1979), no.~2, 115--126.

\bibitem{CPB}
```

### V (version): date line

Old:

```latex
\date{Version 1.0, 30 December 2026}
```

New:

```latex
\date{Version 1.1, 30 December 2026}
```

## Version 1.0, 30 December 2026, 03:24 PT: draft

First complete text (commit 50bea60e9).
