Curated by Paata Ivanisvili

# REVISIONS: paper/pv-cauchy-gluing

## Version 1.1, 30 December 2026, 05:44 PT (merge of two independent paper audits)

Base: version 1, main.tex md5 2d98e1c10a2f93b3d4cc850bb43070a7. New: md5 1ff13e42b219255e31b7d608dcca551c, 16 pages (before: 14), 12 references (before: 13). 41 changes. No number of a statement, an equation or a section has changed. New statement: Theorem 1.2(c). "Audit 1", "audit 2": `AUDIT_paper_1.md`, `AUDIT_paper_2.md`; "reader": `READER_merge.md`, a third independent reader who read the changed passages. Lines refer to version 1.

**1.** Abstract (line 48). Source: audit 2, 7. Condition (1.2) is mentioned.

Old:

```latex
one gets a list, for gluing rules that are locally finite, and the embedding can be omitted
```

New:

```latex
one gets a list, for locally finite gluing rules for which almost all level curves are closed, and the embedding can be omitted
```

**2.** Abstract, last sentence (line 48). Source: audit 1, 3f; audit 2, e. Third property of typical solutions; "by a positive constant".

Old:

```latex
has the whole plane as its support and has no arc on which its density is bounded from below.
```

New:

```latex
has the whole plane as its support, has no arc on which its density is bounded from below by a positive constant, and has no continuum without charge of the kind used above.
```

**3.** Section 1.2 (line 75). Source: audit 1, 1; audit 2, 8. $0<s<\frac14$ is understood.

Old:

```latex
here $\|\cdot\|$ is the total variation. It is the topology of the following approximation theorem.
```

New:

```latex
here $\|\cdot\|$ is the total variation. Statements on motions of size $s$ or on $V_s[\nu]$ for all $s>0$ are meant for $0<s<\frac14$. The topology is that of the following approximation theorem.
```

**4.** Section 1.2 (line 81). Source: audit 1, optional 1. Exact place in [Arc].

Old:

```latex
\cite[Theorem~1.6]{Arc}
```

New:

```latex
\cite[Theorem~1.6 and the remark after it]{Arc}
```

**5.** Section 1.4, first paragraph (line 94). Source: audit 1, 3a and optional 2. Which discs; potential for all finite measures.

Old:

```latex
and every non-empty open subset of $\cS$ meets $\cS(B)$ for all large $B$.
```

New:

```latex
and every non-empty open subset of $\cS$ meets $\cS(B)$ for all discs $B$ that contain a certain compact set. For $\nu\in\cS$ let $\widehat U_\nu(z)=\int\bigl(\log|z-w|-\log^+|w|\bigr)\,d\nu(w)$; for compact support this is $U_\nu$ up to a constant.
```

**6.** Theorem 1.2 (line 99). Source: audit 1, 3b; audit 2, 2. New part (c).

Old:

```latex
\item[(b)] For a typical $\nu\in\cS(B)$ we have $\supp\nu=\overline B$, and again there are no such $\gamma$ and $c$.
```

New:

```latex
\item[(b)] For a typical $\nu\in\cS(B)$ we have $\supp\nu=\overline B$, and again there are no such $\gamma$ and $c$.
\item[(c)] For a typical $\nu\in\cS$, and also for a typical $\nu\in\cS(B)$, there are no number $u_0$ and no compact connected set $N$ with more than one point such that $\widehat U_\nu=u_0$ on $N$ and $\widehat U_\nu\ge u_0$ in a neighbourhood of $N$.
```

**7.** Section 1.4, text after Theorem 1.2 (line 103). Source: audit 1, 2. The potential is not defined for typical $\nu\in\cS$; "the only domain".

Old:

```latex
So for a typical solution in $\cS$ there is no open set on which the potential is harmonic, and for a typical solution in $\cS(B)$ the only domain free of charge is the outside of the disc.
```

New:

```latex
So for a typical solution in $\cS$ no non-empty open set is free of charge, and for a typical solution in $\cS(B)$ every open set that is free of charge lies outside of the disc.
```

**8.** Section 1.4, text after Theorem 1.2 (line 103). Source: audit 1, 3c; audit 2, 2. Consequence of (c).

Old:

```latex
those in Theorem~\ref{thm:list}, and those in Theorem~\ref{thm:embedding} below form only meager sets.
```

New:

```latex
those in Theorem~\ref{thm:list}, and those in Theorem~\ref{thm:embedding} below form only meager sets. By (c) and Lemma~\ref{lem:hole} the same is true for the solutions in Theorem~\ref{thm:hidden} below, although those in its part (b) are dense in $\cS$.
```

**9.** Theorem 1.3(b) (line 111). Source: audit 2, b. The constant is $0$.

Old:

```latex
$h_*\nu^N=\nu^{N'}$ and $U_{\nu^{N'}}\circ h=U_{\nu^N}+\mathrm{const}$.
```

New:

```latex
$h_*\nu^N=\nu^{N'}$ and $U_{\nu^{N'}}\circ h=U_{\nu^N}$.
```

**10.** Section 1.6, text after Theorem 1.5 (line 142). Source: audit 1, 8b. Credit for $N_D$.

Old:

```latex
The compact sets in (c) form the class $N_D$ of Ahlfors and Beurling \cite[Theorem~6]{AB}.
```

New:

```latex
The compact sets in (c) form the class $N_D$, see \cite[Theorem~6]{AB}.
```

**11.** Section 1.6, text after Theorem 1.5 (line 142). Source: audit 1, 4; audit 2, 3; reader 1. How often a solution occurs in the list (false before).

Old:

```latex
Apart from slits that are glued to themselves and change nothing in $X$, every solution occurs in it only finitely often up to maps $z\mapsto az+b$.
```

New:

```latex
If we do not distinguish two pairs for which, after a rotation of $J$ and after adding a constant to $H$, the functions $H$ and the partners agree for almost every $v$ and the normalized embeddings agree near $\infty$, every solution occurs in the list only finitely often up to maps $z\mapsto az+b$; this follows from the proof of (b). The foldings of two such pairs can differ only by slits that are glued to themselves and by classes of points that are left out of $\mathcal L_0$, because the embeddings are injective. (If only $H$ and the partners agree for almost every $v$, the foldings can also differ by the gluing of slits to each other: the equilibrium measures of $[-2,2]$ and of $[-b,-a]\cup[a,b]$, $0<a<b$, both have $H=0$ and $v^*=-v$ for almost every $v$.)
```

**12.** Definition 1.6 (line 146). Source: audit 1, 5a; audit 2, 4 (same text). (1.3) is asked for continua only.

Old:

```latex
such that $h_*\nu=\nu'$, $U_{\nu'}\circ h=U_\nu+\mathrm{const}$, and
\begin{equation}\label{eq:plus}
```

New:

```latex
such that $h_*\nu=\nu'$, $U_{\nu'}\circ h=U_\nu+\mathrm{const}$, and, if $N$ and $N'$ are full continua,
\begin{equation}\label{eq:plus}
```

**13.** Section 1.7, text after Definition 1.6 (line 153). Source: audit 1, 5b. Why $\nu$ is related to its images under $az+b$.

Old:

```latex
If $N$ and $N'$ are points, then $h(z)=az+b$. So natural data do not change under maps $z\mapsto az+b$.
```

New:

```latex
If $N$ or $N'$ is a point, then both are points and $h(z)=az+b$. Conversely, $\nu$ is related to its image under every map $z\mapsto az+b$, $a\ne0$; for $N$ one can take any point of $\supp\nu$. So natural data do not change under maps $z\mapsto az+b$.
```

**14.** Proposition 1.7, last sentence (line 156). Source: audit 1, 6a; audit 2, 5; reader 2. Analytic arcs; plane trees for $\cF$; "So" was wrong.

Old:

```latex
So the combs and the plane trees of the solutions that are carried by finitely many arcs, and the foldings
```

New:

```latex
Moreover, the combs of the solutions that are carried by finitely many disjoint analytic arcs, the plane trees of the solutions in $\cF$, and the foldings
```

**15.** Section 1.8, first paragraph (line 167). Source: audit 1, 3e; audit 2, 1. Answer for typical solutions.

Old:

```latex
We do not know which of the two is typical.
```

New:

```latex
For a typical $\nu\in\cS(B)$ there is no full continuum $N$ with \eqref{eq:plus}, by Theorem~\ref{thm:typical}(c). So $\nu\sim\nu'$ holds only if $\nu'$ is the image of $\nu$ under a map $z\mapsto az+b$, and then $\nu'$ has the same property. Hence the natural map that takes $\nu$ to its class, for the equivalence relation generated by $\sim$, separates the typical solutions in $\cS(B)$ up to such maps. But this map is not a description. Of the data in Proposition~\ref{prop:natural} only the total mass is left if $\supp\nu=\overline B$, and we do not know explicit natural data that determine a typical solution in $\cS(B)$. (A typical solution in $\cS$ does not have compact support, and the relation $\sim$ says nothing about it.)
```

**16.** Section 1.8, second paragraph (line 169). Source: audit 1, 19. Which Polish space.

Old:

```latex
because $\cS$ is an uncountable Borel subset of a Polish space.
```

New:

```latex
because $\cS$ is an uncountable Borel subset of a Polish space, the finite positive measures with the weak topology.
```

**17.** Section 1.9, "Removable sets" (line 176). Source: audit 1, 8a. Credit for $N_D$ and for Theorem 6 of [AB].

Old:

```latex
The class $N_D$ and its relation to injective holomorphic functions are due to Ahlfors and Beurling \cite{AB}.
```

New:

```latex
The class $N_D$ was considered by Nevanlinna and by Sario before \cite{AB}. Its characterization by injective holomorphic functions, \cite[Theorem~6]{AB}, was stated by Nevanlinna and proved by Sario, as Ahlfors and Beurling say there on p.~112.
```

**18.** Section 1.9, "Typical objects" (line 178). Source: audit 1, 17. Lemma 2.4 does not use (1.1).

Old:

```latex
Both rest on \eqref{eq:B}.
```

New:

```latex
The first rests on \eqref{eq:B}, the second on (A1); see Lemmas~\ref{lem:complete} and~\ref{lem:newarc}.
```

**19.** Section 1.10, conventions (line 185). Source: audit 1, 11; reader 8. Analytic arc, $\rho_+$, $dw$ are explained.

Old:

```latex
under an injective $C^1$ map whose derivative does not vanish. We use
```

New:

```latex
under an injective $C^1$ map whose derivative does not vanish. An \emph{analytic arc} is an arc that is contained in a longer open real-analytic arc. A \emph{rectifiable arc} is a Jordan arc of finite length. Arcs are oriented; the index $+$ means the boundary value from the left side, $-$ that from the right side, and $dw=\tau\,ds$ with the unit tangent vector $\tau$. We use
```

**20.** Section 2.1, text after Lemma 2.1 (line 213). Source: audit 1, 18. The metric is not explicit.

Old:

```latex
with respect to an explicit distance.
```

New:

```latex
with respect to the uniform structure given by the sets $V_s$.
```

**21.** Lemma 2.3, statement (line 239). Source: audit 1, 10a. Number of the arcs.

Old:

```latex
with $\nu'(\C)=\nu(\C)$ such that every arc of $\nu'$ lies in the $s$-neighbourhood of the closure of a component of $E\setminus Y_0$, where $E$ is the union of the arcs of $\nu$.
```

New:

```latex
with $\nu'(\C)=\nu(\C)$ that fills more than $|Y_0|$ arcs, such that every one of these arcs lies in the $s$-neighbourhood of the closure of a component of $E\setminus Y_0$, where $E$ is the union of the arcs of $\nu$.
```

**21b.** Lemma 2.3, beginning of the proof (line 243). Source: reader 9. $T$ is the tree with the new vertices.

Old:

```latex
Add the points of $Y_0$ as vertices of degree $2$ with two horizontal edges.
```

New:

```latex
Add those points of $Y_0$ that are not vertices as vertices of degree $2$ with two horizontal edges, and call the new tree $T$ again.
```

**22.** Lemma 2.3, proof (line 245). Source: audit 1, 10b; reader 9. Number of the arcs.

Old:

```latex
and its arcs are the horizontal edges of $T_h$. At their end points
```

New:

```latex
and its arcs are the horizontal edges of $T_h$. There are more than $|Y_0|$ of them, because $E\setminus Y_0$ has more than $|Y_0|$ components, and the closure of each of them contains at least one horizontal edge of $T$. At their end points
```

**23.** Lemma 2.3, end of the proof (STATUS, point 1) (line 247). Source: audit 1, 10c (one reason added). Position of the arcs: complete argument.

Old:

```latex
So the complement of the image of the outside of these discs lies in the discs of radius $\frac s2$. An arc of $\nu_h$ is outside of them the image of a part of one component of $E\setminus Y_0$. This proves the first claim.
```

New:

```latex
So the complement of the image of the outside of these discs lies in the discs of radius $\frac s2$. We may assume that $s$ is so small that the discs of radius $s$ about the points of $Y$ are disjoint, that each of them meets only those horizontal edges of $T$ that end at its centre, and that none of them contains a horizontal edge. Let $g'$ be an arc of $\nu_h$, and let $e$ be the horizontal edge of $T$ from which it comes. Outside of the discs of radius $\frac s2$ the points of $g'$ are images of points of $e$, so their distance from $e$ is less than $\frac s4$; and there are such points, because $e$ has points outside of the discs of radius $\frac{3s}4$. If $y\in Y$ is not an end point of $e$, these points have a distance of more than $\frac{3s}4$ from $y$. Since $g'$ is connected, it meets only the discs of radius $\frac s2$ about the end points of $e$. So $g'$ lies in the $s$-neighbourhood of $e$, and $e$ lies in the closure of one component of $E\setminus Y_0$. This proves the first claim.
```

**24.** Lemma 2.4, Step 4 (line 285). Source: audit 1, 12a. $|x|\le3$.

Old:

```latex
it tends to $x$ uniformly for $|x|\le2$.
```

New:

```latex
it tends to $x$ uniformly for $|x|\le3$.
```

**25.** Lemma 2.4, Step 5 (line 287). Source: audit 1, 12b. Where $\widetilde\rho=\rho q_{ab}$ holds.

Old:

```latex
Outside of the sets $W_j$ and of a disc about $w$ we have $\widetilde\rho=\rho\,q_{ab}$, since both functions have the same square and the same behaviour at infinity.
```

New:

```latex
For small changes $E'$ lies inside of the loops $\gamma_0,\dots,\gamma_n$. On these loops and outside of them we have $\widetilde\rho=\rho\,q_{ab}$, since both functions have the same square there and the same behaviour at infinity.
```

**26.** Section 3, construction (line 298). Source: audit 1, 13. Why $g_n^{(n)}\subset B(w_n,3\delta_n)$.

Old:

```latex
and an arc $g_n^{(n)}\subset B(w_n,3\delta_n)$ with the end points $a_n,b_n$ and the mass $m_n$; moreover
```

New:

```latex
and an arc $g_n^{(n)}$ with the end points $a_n,b_n$ and the mass $m_n$, which lies in $B(w_n,3\delta_n)$, because its length is at most $2|a_n-b_n|$; moreover
```

**27.** Section 4, end of the proof of (b) (line 332). Source: audit 2, 2 (his proof); audit 1, 3d; reader 5; reader. Proof of Theorem 1.2(c).

Old:

```latex
So $\mathcal U(B')\cap\cS(B)$ is open and dense in $\cS(B)$, and the proof of (a) can be repeated in $\cS(B)$.\qed
```

New:

```latex
So $\mathcal U(B')\cap\cS(B)$ is open and dense in $\cS(B)$, and the proof of (a) can be repeated in $\cS(B)$.

\emph{Proof of \textup{(c)}.} For $k\in\N$ let $\mathcal H_k$ be the set of all $\nu\in\cS$ for which there are $N$ and $u_0$ as in (c) with $N\subset\{|z|\le k\}$, $\diam N\ge\frac1k$, and $\widehat U_\nu\ge u_0$ at all points whose distance from $N$ is less than $\frac1k$. Every $\nu$ for which there are $N$ and $u_0$ as in (c) belongs to some $\mathcal H_k$. The solutions $\nu'\in\cF_0$ all of whose arcs have diameters less than $\frac1k$ are dense in $\cS$ by Lemma~\ref{lem:cut}, and those of them whose arcs lie in $B$ are dense in $\cS(B)$, see the proof of (b). We show that \emph{such a $\nu'$ is not in the closure of $\mathcal H_k$.} Then the closures of $\mathcal H_k$ in $\cS$ and of $\mathcal H_k\cap\cS(B)$ in $\cS(B)$ have no inner points, and (c) follows from Baire's theorem.

Suppose that $\nu_n\in\mathcal H_k$ and $\nu_n\to\nu'$, and let $N_n$, $u_n$ be the sets and the numbers for $\nu_n$. There are motions $S_n$ of sizes $s_n\to0$ such that $\sigma_n=(S_n)_*\nu_n$ satisfies $d_n=\|\sigma_n-\nu'\|\to0$. We pass to a subsequence for which the sets $N_n$ converge in the Hausdorff metric. The limit $N$ is compact and connected, and $\diam N\ge\frac1k$. By $C$ we denote constants that depend only on $k$ and $\nu'$.

\emph{The potentials.} The map $S_n$ changes distances by factors in $[1-s_n,1+s_n]$, and $\bigl|\log^+|S_n(w)|-\log^+|w|\bigr|\le s_n$. So $\bigl|\widehat U_{\sigma_n}\circ S_n-\widehat U_{\nu_n}\bigr|\le Cs_n$. Let $E_n$ be the set of all $z$ with $|z|\le k+1$ and $|\widehat U_{\sigma_n}(z)-\widehat U_{\nu'}(z)|>Cd_n+d_n^{1/2}$, with the constant $C$ of the next estimate. For $|z|\le k+1$ we have $\bigl|\log|z-w|-\log^+|w|\bigr|\le C+\log^+\frac1{|z-w|}$. So $\int\log^+\frac1{|z-w|}\,d|\sigma_n-\nu'|(w)>d_n^{1/2}$ for $z\in E_n$. Let $K\subset E_n$ be a compact set with the logarithmic capacity $\kappa>0$, and let $\mu$ be its equilibrium measure. Then $\int\log\frac1{|z-w|}\,d\mu(z)\le\log\frac1\kappa$ for all $w$, hence $\int\log^+\frac1{|z-w|}\,d\mu(z)\le\log\frac1\kappa+C$ for $|w|\le k+2$; for $|w|>k+2$ the left side is $0$, and $\log\frac1\kappa+C\ge0$, because $\kappa\le k+1$. Integration with respect to $|\sigma_n-\nu'|$ gives $d_n^{1/2}\le d_n\bigl(\log\frac1\kappa+C\bigr)$. So there are numbers $\kappa_n\to0$ such that every compact subset of $E_n$ has a capacity of at most $\kappa_n$, and the area of $E_n$ is at most $\pi\kappa_n^2$.

\emph{The values on $N$.} The function $\widehat U_{\nu'}$ is continuous. Let $z\in N$ and $0<r<\frac1{4k}$. There are $z_n\in S_n(N_n)$ with $z_n\to z$. For large $n$ the diameter of the connected set $S_n(N_n)$ is greater than $2r$. So the part of $S_n(N_n)$ in the disc $\overline{B(z_n,r)}$ contains a compact connected set of diameter at least $r$, and its capacity is at least $\frac r4$. For large $n$ this set is not contained in $E_n$. So there is a point $y_n\in S_n(N_n)$ with $|y_n-z_n|\le r$ and $|\widehat U_{\nu'}(y_n)-u_n|\le C(s_n+d_n)+d_n^{1/2}$. In particular the numbers $u_n$ are bounded, and we may assume that they converge to a number $u_0$. Then $\widehat U_{\nu'}(y)=u_0$ for a point $y$ with $|y-z|\le r$. As $r$ is arbitrarily small, $\widehat U_{\nu'}(z)=u_0$ for all $z\in N$.

\emph{The values near $N$.} Let $\dist(z,N)<\frac1k$. For large $n$ the distance of $S_n^{-1}(z)$ from $N_n$ is less than $\frac1k$. So $\widehat U_{\sigma_n}(z)\ge u_n-Cs_n$, and if $z\notin E_n$, then $\widehat U_{\nu'}(z)\ge u_n-C(s_n+d_n)-d_n^{1/2}$. Since the areas of the sets $E_n$ tend to $0$, almost every $z$ is outside of $E_n$ for infinitely many $n$. So $\widehat U_{\nu'}\ge u_0$ almost everywhere in this neighbourhood of $N$, and by continuity everywhere in it.

So every point of $N$ is a local minimum of $\widehat U_{\nu'}$. Off the arcs of $\nu'$, on a connected set, this function is harmonic and not constant; so it has no local minimum there. Hence $N$ is contained in the union of the arcs, and since $N$ is connected, in one of them. This contradicts $\diam N\ge\frac1k$.\qed
```

**28.** Remark 4.1 (line 335). Source: audit 2, 11. Grammar.

Old:

```latex
A solution that fills finitely many arcs, a solution as in Theorem~\ref{thm:list}, and a solution as in Theorem~\ref{thm:embedding} has a density
```

New:

```latex
Every solution that fills finitely many arcs, and every solution as in Theorem~\ref{thm:list} or in Theorem~\ref{thm:embedding}, has a density
```

**29.** Lemma 5.1(ii) (line 345). Source: audit 1, 14a. $\Gamma_X$ is closed in $X$.

Old:

```latex
$\supp\nu_X$ is contained in a closed set $\Gamma_X\subset X\setminus\{\infty\}$ that is near each
```

New:

```latex
$\supp\nu_X$ is contained in a closed subset $\Gamma_X$ of $X$, $\infty\notin\Gamma_X$, that is near each
```

**30.** Section 5.2, last sentence (line 387). Source: audit 1, optional 3. For these surfaces.

Old:

```latex
So it is the conformal type of $X$ that decides whether the gluing data determine the solution.
```

New:

```latex
So for these surfaces it is the conformal type of $X$ that decides whether the gluing data determine the solution.
```

**31.** Section 5.3, Step 1 (line 392). Source: audit 2, 9. The translation stays in $V_{s_1}[\nu]$.

Old:

```latex
By Lemma~\ref{lem:cut} there is $\nu_1\in\cF_0\cap V_{s_1}[\nu]$, and after a small translation $0$ is not on the arcs of $\nu_1$.
```

New:

```latex
By Lemma~\ref{lem:cut}, with a number smaller than $s_1$, and by a small translation we get $\nu_1\in\cF_0\cap V_{s_1}[\nu]$ such that $0$ is not on the arcs of $\nu_1$.
```

**32.** Section 5.3, Step 2 (line 394). Source: audit 1, 14b. $\sigma$ does not contain an end point of $g$.

Old:

```latex
Let $\sigma\subset g$ be a closed subarc that contains $x_0$ as an inner point,
```

New:

```latex
Let $\sigma$ be a compact subarc of the open arc $g$ that contains $x_0$ as an inner point,
```

**33.** Section 5.3, Step 4 (line 404). Source: audit 2, b. Reason for the constant $0$.

Old:

```latex
is the conformal map of $\C\setminus N$ onto $\C\setminus N'$ in the theorem.\qed
```

New:

```latex
is the conformal map of $\C\setminus N$ onto $\C\setminus N'$ in the theorem. By Lemma~\ref{lem:hole} $U_{\nu^{N'}}\circ h-U_{\nu^N}$ is constant. The constant is $0$, because $h(z)=z+O(1/z)$ and both potentials are $m\log|z|+o(1)$ at infinity.\qed
```

**34.** Section 6.1, first lines (line 410). Source: audit 1, 15. Which coordinate at $\infty$.

Old:

```latex
In a coordinate $z$ at $\infty$ with a simple pole $u=m\log|z|+\kappa+o(1)$; we use the coordinate $z\circ f^{-1}$, that is, $z\in\C$ itself.
```

New:

```latex
The function $f$ is a coordinate of $X$ at $\infty$ with a simple pole. So $u\circ f^{-1}(z)=m\log|z|+\kappa+o(1)$ for $z\to\infty$, with a constant $\kappa$.
```

**34b.** Section 6.1 (line 410). Source: typography. No single letter on a line.

Old:

```latex
is a conformal coordinate; so for every $c$
```

New:

```latex
is a conformal coordinate; so for every~$c$
```

**35.** Remark 6.1 (line 447). Source: audit 1, 16; audit 2, 10. $c_1$ is a point, $v_1$ its angle.

Old:

```latex
Change only one value of $H=0$: let $H(c_1)=1$, and glue the two sides of the slit $\{v=c_1,0<u\le1\}$ to each other
```

New:

```latex
Let $c_1=e^{iv_1}$. Change only one value of $H=0$: let $H(v_1)=1$, and glue the two sides of the slit $\{v=v_1,\,0<u\le1\}$ to each other
```

**36.** Section 6.3, proof of Theorem 1.5(c) (line 453). Source: audit 1, 9a; audit 2, a. Slit maps from [AB] with a formula.

Old:

```latex
By classical results on extremal conformal maps (Gr\"otzsch; see \cite{AB} and \cite[Chapter~III]{AS}) there are for every $\theta\in[0,\pi)$ an injective holomorphic function $p_\theta(z)=z+\frac{\alpha_\theta}z+\dots$ on $f(X)$, which maps it onto the complement of slits in one direction, and numbers $A_0$, $B_0$ with $\alpha_\theta=A_0+B_0e^{2i\theta}$; moreover $B_0=0$ only if every injective holomorphic function on $f(X)$ is a M\"obius map. So here $B_0\ne0$, and the maps $p_\theta\circ f$ are infinitely many different normalized maps.
```

New:

```latex
We use the classical parallel slit maps, see \cite[pp.~109--112]{AB}. Let first $\Omega\ni\infty$ be a domain that is bounded by finitely many analytic curves, and let $p(z)=z+\frac\alpha z+\dots$ and $q(z)=z+\frac\beta z+\dots$ be the conformal maps of $\Omega$ onto domains that are bounded by horizontal and by vertical slits. For $\theta\in[0,\pi)$ let
\[
p_\theta=e^{i\theta}(\cos\theta\,p-i\sin\theta\,q)=z+\frac{\alpha_\theta}z+\dots,\qquad\alpha_\theta=\frac{\alpha+\beta}2+e^{2i\theta}\,\frac{\alpha-\beta}2 .
\]
On every boundary curve $\Im(e^{-i\theta}p_\theta)=\cos\theta\,\Im p-\sin\theta\,\Re q$ is constant. So $p_\theta$ maps the boundary curves into segments, and by the argument principle it takes every value off these segments exactly once; hence it is injective. Now we exhaust $f(X)$ by such domains. In the limit we get, as in \cite[p.~112]{AB}, functions $p$, $q$ and $p_\theta$ on $f(X)$ with the same relations. They are injective, because they are normalized limits of injective functions. By \cite[(20) and Theorem~6]{AB} $\alpha=\beta$ only if every injective holomorphic function on $f(X)$ is a M\"obius map. So here $\alpha\ne\beta$, the numbers $\alpha_\theta$ are different, and the maps $p_\theta\circ f$ are infinitely many different normalized maps.
```

**36b.** Section 7.1, end of the proof of Proposition 1.7 (line 466). Source: reader 2. Missing last step: here $N$ is a point.

Old:

```latex
If $\nu$ is carried by finitely many disjoint analytic arcs, all points of its support are regular.
```

New:

```latex
If $\nu$ is carried by finitely many disjoint analytic arcs, all points of its support are regular. By Lemma~\ref{lem:regular} and $\partial N\subset\supp\nu$ this is impossible if $N$ is a full continuum. So for such $\nu$ the set $N$ is a point, $\nu'$ is the image of $\nu$ under a map $z\mapsto az+b$, and the combs of $\nu$ and $\nu'$ and, for $\nu\in\cF$, their plane trees are the same.
```

**37.** Remark 7.2, last sentence (line 474). Source: audit 1, 7; audit 2, 6. Only up to conformal maps (wrong before).

Old:

```latex
So (a) remains true for maps $D$ that use natural data and the data in (b) together.
```

New:

```latex
So (a) remains true for maps $D$ that use, besides natural data, also the open set $\C\setminus\supp\nu$ and the potential in it, but these only up to conformal maps and additive constants.
```

**38.** References (line 482). Source: audit 1, 9b; audit 2, a. [AS] is no longer quoted.

Old:

```latex
\bibitem[AS]{AS} L.~V.~Ahlfors and L.~Sario, \emph{Riemann Surfaces}, Princeton Mathematical Series \textbf{26}, Princeton University Press, Princeton, N.J., 1960.
```

New:

(deleted)

## Version 1, 30 December 2026

First version.
