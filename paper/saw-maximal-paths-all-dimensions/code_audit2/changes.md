Curated by Paata Ivanisvili

# Changes proposed by paper audit 2

Basis: `main.tex`, md5 2afef38f39a6989bc49d7f5c14811037. All changes are MINOR. Every old text occurs exactly once. `apply_changes2.py IN OUT` applies all of them; `fixes.diff` is the same as a patch (`patch -p1`). With all changes the paper compiles without warnings and without overfull lines (30 pages).

## C1 — Section 1.4 (conventions)

The bound is true, but the argument with a walk gives 9^{dv}, not (e3^d)^v. The number of such subtrees is a Fuss-Catalan number, at most the binomial coefficient.

Old:

```latex
In the same way there are at most $(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site.
```

New:

```latex
There are at most $\binom{3^dv}v\le(\mathrm e3^d)^v$ $*$-connected sets of $v$ sites that contain a given site, because their number is at most the number of the subtrees with $v$ vertices that contain the root of a tree in which every vertex has $3^d$ children.
```

## C2 — Section 7.1

"A piece D has neighbours in exactly one site" says something else.

Old:

```latex
A piece $D$ has neighbours in exactly one site of $\cB$, which we denote by $u(D)$. Indeed, if it had neighbours in two sites of $\cB$, then $\cB$ together with a path through $D$ between these two sites would be a larger $2$-connected graph.
```

New:

```latex
For every piece $D$ there is exactly one site of $\cB$ with a neighbour in $D$, which we denote by $u(D)$. Indeed, if there were two such sites, then $\cB$ together with a path through $D$ between them would be a larger $2$-connected graph.
```

## C3 — proof of Lemma 10.2, (T2)

The cited lemma gives a positive probability only. The lower bound follows from its proof; this is one sentence. Checked: P(v_i not regular | J) <= epsilon/(1-2 n_0 epsilon), because at most n_0 positions of J have a cube that meets the cube of v_i, and the others are independent of v_i.

Old:

```latex
By the local lemma of Lov\'asz \cite{EL} all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$, if $4n_0\epsilon\le1$.
```

New:

```latex
If $4n_0\epsilon\le1$, then all these positions are regular with a probability of at least $(1-2\epsilon)^{I+1}$. This follows from the proof of the local lemma of Lov\'asz \cite{EL}: by induction on the size of a set $J$ of these positions, the conditional probability that a position $v_i\notin J$ is not regular, given that all positions in $J$ are regular, is at most $\epsilon/(1-2n_0\epsilon)\le2\epsilon$.
```

## C4 — Section 12, Remark (2)

The proof of Lemma 8.1 uses both parts of Lemma 6.10: part (1) in Step 2, part (2) in Step 3.

Old:

```latex
the isoperimetric inequality of Lemma~\ref{l:well}(2), and the translation invariance
```

New:

```latex
the two properties of well connected cubes in Lemma~\ref{l:well}, and the translation invariance
```

## C8 — Section 6.2, after (g2)

K_z is used as a function of the block z when two different cubes are compared (Section 10.4, Step 1). Uniqueness is immediate.

Old:

```latex
Otherwise $z$ is \emph{bad}. This depends only on the sites in $b_z^+$.
```

New:

```latex
There is at most one such cluster, because by (g2) it is itself a connected set as in (g1). If there is none, then $z$ is \emph{bad}. This depends only on the sites in $b_z^+$.
```

## C5 — abstract, last sentence

The logic of the last sentence was hard to follow.

Old:

```latex
This is impossible, because its area is finite.
```

New:

```latex
But an interface of finite area is almost flat near most of its points, a contradiction.
```

## C6 — before Lemma 6.11 (credit)

Credit: the linear number of disjoint crossings of a cube is stated there for site percolation (text opened).

Old:

```latex
If the state of one site is changed, then $F(P)$ changes by at most $1$.
```

New:

```latex
If the state of one site is changed, then $F(P)$ changes by at most $1$. For cubes with sides parallel to the axes a statement like the following lemma is \cite[Section~5(d)]{GM}; we need it for plates in every direction.
```

## C7a — beginning of Section 9 (credit)

Credit: Caccioppoli sets as limits of percolation clusters (text opened; bond percolation on Z^3).

Old:

```latex
The proof is an argument by contradiction with a limit $\ell\to\infty$.
```

New:

```latex
The proof is an argument by contradiction with a limit $\ell\to\infty$. That sets of finite perimeter describe the interfaces of large percolation clusters is known from the work on the Wulff crystal; see Cerf \cite{Ce}.
```

## C7b — bibliography

New entry of the bibliography for C7a.

Old:

```latex
\bibitem[DKNPS]{DKNPS}
```

New:

```latex
\bibitem[Ce]{Ce}
R.~Cerf, \emph{Large deviations for three dimensional supercritical percolation}, Ast\'erisque \textbf{267} (2000), vi+177~pp.

\bibitem[DKNPS]{DKNPS}
```
