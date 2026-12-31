Curated by Paata Ivanisvili

# REVISIONS: paper/planar-flat-surface-embeddings

## Dated notes (31 December 2026, 00:07 PT); the version number stays 1.0

Base: `main.tex` md5 94f0c1fc5d130a3ec63845fc047c216a. New `main.tex`: md5 b14299f4e5af4272b6c818579605ffd6, 33 pages. 3 replacements; each old text occurs exactly once; no number has changed. Reason: `STATUS.md`.

**N1.** Section 1.3, What is not described.
OLD:
```latex
except if the embedding is unique (Remark~\ref{rem:balance}).
```
NEW:
```latex
except if the embedding is unique (Remark~\ref{rem:balance}). (\emph{Note added on 31 December 2026.} If all ends are isolated, with the branch constant near them, there is a criterion now, see the third paper \cite{III}. In general no Borel condition on the surface and the branch decides it, Theorem~3(a) of the problem sheet \cite{N054}.)
```

**N2.** Remark 9.6.
OLD:
```latex
the equations at the atoms choose among them, and we have no criterion.
```
NEW:
```latex
the equations at the atoms choose among them, and we have no criterion. (See the note added in Section~\ref{ss:not}.)
```

**N3.** bibliography.
OLD:
```latex
\bibitem[JN]{JN}
```
NEW:
```latex
\bibitem[III]{III} Curated by Paata Ivanisvili, \emph{Point masses in Nazarov's question on vanishing Cauchy transforms: isolated atoms}, companion preprint, version~1.0, 2026.
\bibitem[JN]{JN}
```

## Version 1.0 (30 December 2026, 18:23 PT): both paper audits merged, FINAL

Base: version 0.9, `main.tex` md5 a30441a485c0dd813080bf3e1c716a7c (33 pages), the text that both auditors read. New `main.tex`: md5 94f0c1fc5d130a3ec63845fc047c216a, 33 pages. 40 replacements. No number of a theorem, lemma, remark, equation or section has changed (all 161 labels compared), and the list of references is the same. "1 F5" means issue F5 of `AUDIT_paper_1.md`, "2 issue 3" means issue 3 of `AUDIT_paper_2.md`.

**1.** abstract (minor; 1 F5; 2 issue 3).
OLD:
```latex
the embedding is unique; so the surface and the sign determine the measure.
```
NEW:
```latex
the embedding is unique up to M\"obius maps; so the surface and the sign determine the measure up to M\"obius maps.
```

**2.** 1.2, after Theorem 1.3 (cosmetic; 2 issue 16).
OLD:
```latex
that was left open in \cite{C} and in the problem sheet \cite{N054}.
```
NEW:
```latex
that was left open in \cite{C} and in earlier versions of the problem sheet \cite{N054}.
```

**3.** 1.3 (optional; 2 optional 1).
OLD:
```latex
which surfaces have an embedding that satisfies these equations
```
NEW:
```latex
which surfaces with two or more ends have an embedding that satisfies these equations
```

**4.** 1.4, first paragraph (cosmetic; 2 issue 17).
OLD:
```latex
is the potential of these two points, and it is harmonic on $X$.
```
NEW:
```latex
is the potential of these two points, and it is harmonic on $X$ outside of them.
```

**5.** 1.4, first paragraph (cosmetic; 2 issue 17; 1 O2).
OLD:
```latex
For planar surfaces every closed polygon that consists of pieces of orbits has two sides.
```
NEW:
```latex
For planar surfaces every simple closed polygon that consists of pieces of orbits has two sides.
```

**6.** Figure 1, caption (optional; 2 optional 5).
OLD:
```latex
maps the surface into a ring.}
```
NEW:
```latex
maps the surface into a ring; the radial segments do not belong to the image.}
```

**7.** 1.4, second paragraph (minor; 1 F6).
OLD:
```latex
the construction above gives an embedding with its zero and its pole at the images of $x_1$ and $x_2$; for this we show that
```
NEW:
```latex
the construction above gives an embedding. If it is $L\circ Z_0$ with a given embedding $Z_0$ and a M\"obius map $L$, then $L$ has its zero and its pole at $Z_0(x_1)$ and $Z_0(x_2)$ (Lemma~\ref{lem:pole}); for this we show that
```

**8.** 1.4, last paragraph (optional; 1 O3).
OLD:
```latex
and the principal value of this transform is $0$ on every arc.
```
NEW:
```latex
and on every arc the principal value of this transform is $0$ almost everywhere with respect to the measure.
```

**9.** 2.1, after Definition 2.1 (cosmetic; 2 issue 6; 1 C3).
OLD:
```latex
(after a rotation of $dW$, so that almost all orbits exist for all times).
```
NEW:
```latex
(almost all orbits exist for all times; the first condition in (P) below holds after a rotation of $dW$).
```

**10.** Lemma 2.6(a) (minor; 1 F1).
OLD:
```latex
and for almost every $y\in M$ with $z=y$, no common point
```
NEW:
```latex
and for almost every $y\in M$ with $z=y$ and with $z=\iota y$, no common point
```

**11.** Lemma 2.6(b) (minor; 1 F1).
OLD:
```latex
and for almost every $y\in M$ with $z=y$, the continuous versions
```
NEW:
```latex
and for almost every $y\in M$ with $z=y$ and with $z=\iota y$, the continuous versions
```

**12.** Lemma 2.6(b), hypothesis (minor; 1 F2; 2 issue 1).
OLD:
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$, and if $f$
```
NEW:
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$ through points for which Lemma~\ref{lem:areas} holds, and if $f$
```

**13.** proof of Lemma 2.6(a) (minor; 1 F1).
OLD:
```latex
As $\mu$ is invariant, the claim follows.
```
NEW:
```latex
As $\mu$ is invariant, the claim follows. For $z=\iota y$ the proof is the same: with $x=\phi_{-a}y$ we have $\phi_a\iota y=\iota x$ and $\psi_by=\psi_b\phi_ax$, and $\iota$ preserves $\mu$. [This case is needed for the common points in $X$ of the two orbits through one point: $\phi_sx=\iota\psi_tx$ means that $\phi_sx=\psi_{-t}\iota x$.]
```

**14.** proof of Lemma 2.6(b) (minor; 1 F2).
OLD:
```latex
which in the second case is defined near $t=0$.
```
NEW:
```latex
which in the second case is defined near $t=0$ for almost every $p$, because by \eqref{eq:crossings}, with $\phi$ and $\psi$ exchanged, almost every orbit of $\psi$ has only finitely many common points with $\sigma$ in bounded times.
```

**15.** 3.1, definition of a Jordan polygon (minor; 1 F3).
OLD:
```latex
a \emph{Jordan polygon} is a closed polygon that passes through every vertex at most once.
```
NEW:
```latex
a \emph{Jordan polygon} is a closed polygon with at least one edge that passes through every vertex and along every edge at most once (the first vertex, which is also the last one, is counted once).
```

**16.** 3.2, first paragraph (cosmetic; 2 issue 7).
OLD:
```latex
By (P), applied to all these points and to $\max(l,l')$, every common point $p$
```
NEW:
```latex
By (P), applied to all these points and to $\max(l,l')$, and by (S4), applied to the end points of the segments, every common point $p$
```

**17.** 3.3, hypothesis on sigma (minor; 1 F2; 2 issue 1).
OLD:
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments of orbits of $\phi$.
```
NEW:
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments $\{\phi_sx:|s|\le\rho\}$ of orbits of $\phi$ through points $x$ for which Lemma~\ref{lem:areas} holds; so by \eqref{eq:crossings}, with $\phi$ and $\psi$ exchanged, almost every orbit of $\psi$ has only finitely many common points with $\sigma$ in bounded times.
```

**18.** 3.4, first paragraph (cosmetic; 2 issue 8).
OLD:
```latex
here only the null sets in (P) matter.
```
NEW:
```latex
here only the null sets in (P) and in Lemma~\ref{lem:areas} matter.
```

**19.** 5.1, after Lemma 5.1 (cosmetic; 1 C7).
OLD:
```latex
on a surface of higher genus the fluxes of $u$ through closed polygons are not multiples of one number.
```
NEW:
```latex
on a surface of higher genus the fluxes of $u$ through closed polygons are in general not multiples of one number.
```

**20.** end of Section 5 (cosmetic; 2 issue 9).
OLD:
```latex
So $e^{-a}q$ has the properties of an embedding except that it may jump across the plates.
```
NEW:
```latex
So $e^{-a}q$ satisfies (E2) and, except for possible jumps across the plates, (E1).
```

**21.** 6.3, second paragraph (cosmetic; 1 C2).
OLD:
```latex
(Hilbert, Koebe, Courant) also starts
```
NEW:
```latex
(Hilbert, Courant) also starts
```

**22.** 6.3, second paragraph (minor; 2 issue 2; 1 C2).
OLD:
```latex
and the second test says that its mean over a circle is $1$.
```
NEW:
```latex
and the second test says that for almost every argument of $q$ the mean of this number over $|q|$, with respect to $d|q|/|q|$, is $1$.
```

**23.** Example 6.4 (cosmetic; 1 C5).
OLD:
```latex
\phi:&\quad s=a\ \text{ for }a<0;
```
NEW:
```latex
\phi:&\quad s=a\ \text{ for }a\le0;
```

**24.** Example 6.4 (cosmetic; 1 C5).
OLD:
```latex
\psi:&\quad t=b+\tau(b)\ \text{ for }a<0;
```
NEW:
```latex
\psi:&\quad t=b+\tau(b)\ \text{ for }a\le0;
```

**25.** heading of 7.1 (cosmetic; 1 C6).
OLD:
```latex
\subsection{Two results of Paper~I}
```
NEW:
```latex
\subsection{Two results of the companion paper}
```

**26.** proof of Lemma 7.4 (cosmetic; 2 issue 10).
OLD:
```latex
such that almost every $y$ is joined with $z_{i_0}$ by a polygon $\gamma$ in some $G^l(y,\bz_n)$.
```
NEW:
```latex
such that for almost every $y$ there is a polygon $\gamma$ from $z_{i_0}$ to $y$ in some $G^l(y,\bz_n)$.
```

**27.** 7.4, (b) implies (a) (cosmetic; 1 C8; 2 optional 6).
OLD:
```latex
maps two disjoint small discs onto the same disc
```
NEW:
```latex
maps two disjoint small open sets onto the same disc
```

**28.** head of Section 8 (minor; 1 F6).
OLD:
```latex
that the embedding obtained has its zero and its pole at the images of $x_1$ and $x_2$, and
```
NEW:
```latex
that the embedding obtained has its zero and its pole at the images of $x_1$ and $x_2$ in the sense of Lemma~\ref{lem:pole}, and
```

**29.** 9.3, before Corollary 9.3 (minor; 2 issue 4; 1 F4).
OLD:
```latex
By \cite[Lemma~4.4]{I} (N) does not depend on the embedding; so every other embedding of the surface of an item gives again an item with the same branch.
```
NEW:
```latex
If $(M,\iota)$ is connected, then (N) does not depend on the embedding, by \cite[Lemma~4.4]{I}, and every other embedding of the surface of such an item gives again an item with the same branch.
```

**30.** Example 9.4(2) (optional; 2 optional 3).
OLD:
```latex
are equivalent by \cite[Theorem~1.3]{I}.
```
NEW:
```latex
are equivalent by \cite[Theorem~1.3(c)]{I}.
```

**31.** Remark 9.6 (optional; 2 optional 2).
OLD:
```latex
Moreover, \emph{if $\nu$ is a solution with
```
NEW:
```latex
Moreover, \emph{under this assumption, if $\nu$ is a solution with
```

**32.** head of Section 10 (cosmetic; 1 C4).
OLD:
```latex
then bounded sequences of Dirichlet functions on their surfaces, regarded as functions in the plane, converge to functions in $W^{1,2}(\Sph)$.
```
NEW:
```latex
then every bounded sequence of Dirichlet functions on their surfaces, regarded as functions in the plane, has a subsequence that converges to a function in $W^{1,2}(\Sph)$.
```

**33.** 10.2, definition of Lipschitz arcs (minor; 2 issue 5; 1 F7).
OLD:
```latex
we shall use Lipschitz arcs, that is, images of compact intervals under bi-Lipschitz maps.
```
NEW:
```latex
we shall use Lipschitz arcs, that is, arcs that are near each of their points the graph of a Lipschitz function over a line.
```

**34.** head of Section 12 (cosmetic; 2 issue 11; 1 C1).
OLD:
```latex
on positive measures on Section~\ref{ss:onesided}, and on the proofs
```
NEW:
```latex
on positive measures, on Section~\ref{ss:onesided}, and on the proofs
```

**35.** 12.1, first paragraph (cosmetic; 2 issue 12).
OLD:
```latex
if its density with respect to length is not $0$ almost everywhere on it.
```
NEW:
```latex
if its density with respect to length is different from $0$ almost everywhere on it.
```

**36.** proof of Lemma 12.2(a) (cosmetic; 2 issue 13).
OLD:
```latex
(iv) holds because the ends $e'$ of $Z'$ are of the form $e'=f_0\circ e$ almost everywhere with a Borel map $f_0$, by \cite[Theorem~1.6(c)]{C}.
```
NEW:
```latex
(iv) By \cite[Theorem~1.5(b)]{C} the image of $dv/2\pi$ under the ends $e'$ of $Z'$ is a solution off its atoms, and up to a constant it has the same comb; so $e'=f_0\circ e$ almost everywhere with a Borel map $f_0$, by \cite[Theorem~1.6(c)]{C}.
```

**37.** proof of Proposition 12.5, beginning (minor; 2 issue 5; 1 F7).
OLD:
```latex
and let $\sigma_n=\nu_n-\widehat\nu_n$ and $\Gamma^n=S_n(\Gamma)$.
```
NEW:
```latex
and let $\sigma_n=\nu_n-\widehat\nu_n$ and $\Gamma^n=S_n(\Gamma)$. For large $n$ the set $\Gamma^n$ is a finite union of disjoint Lipschitz arcs, and it consists of a bounded number of graphs, over lines in suitable directions, of functions with bounded Lipschitz constants: short pieces of $\Gamma$ are graphs with a small Lipschitz constant, and the Lipschitz constant of $S_n-\mathrm{id}$ is at most $s_n$.
```

**38.** proof of Proposition 12.5, (beta) (minor; 2 issue 5; 1 F7).
OLD:
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$, because they are images of $\Gamma$ under maps with uniform bi-Lipschitz constants.
```
NEW:
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$, by the remark on $\Gamma^n$ at the beginning of the proof; the constant in \cite{MM} depends only on the Lipschitz constant of the graph.
```

**39.** 12.4, first paragraph (cosmetic; 2 issue 14).
OLD:
```latex
Since $Z_n'$ and $Z_{\nu_n}$ are injective outside of null sets,
```
NEW:
```latex
Since $Z_n'$ and $Z_{\nu_n}$ are injective outside of null sets by \cite[Lemma~3.4 and Proposition~3.6]{C},
```

**40.** 12.4, last paragraph (cosmetic; 2 issue 15).
OLD:
```latex
So \cite[Theorem~13.2(c)]{C} applies,
```
NEW:
```latex
The comb satisfies (T) by \cite[Theorem~1.4(b)]{C}, hence also (T0) of \cite[Section~3.1]{C}. So \cite[Theorem~13.2(c)]{C} applies,
```

## Version 0.9 (30 December 2026, 14:39 PT)

First complete text, written by the constructor of the target `cauchy-transform-zero-9` (folder `paper_II` there, `main.tex` put together from one file per section). Sources: `constructor_B1`, `constructor_B2`, `constructor_B3` (Theorems B1, B2, B3, B3+, B3e). New against these sources: Lemma 2.8, Lemma 3.3 (one random sequence for joining points), the short proof of (b) => (a) in Section 7.4, one treatment of the three spaces of complex measures in Sections 10 and 11, Section 1.4 and Figure 1.
