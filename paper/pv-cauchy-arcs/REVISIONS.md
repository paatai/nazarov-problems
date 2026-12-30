Curated by Paata Ivanisvili

# REVISIONS: paper/pv-cauchy-arcs (problem N054)

## Version 2.1, 30 December 2026 (merger of the two audits of version 2)

From version 2 (`main.tex` md5 d8f6b8c25ccf9396526559e64fafe4b4, 28 pages) to version 2.1 (md5 894fbdec9652892838055e111d17f845, 28 pages). No number of a section, statement or equation changed. In the statements only the wording of Theorem 1.12(b) and the hypothesis of Lemma 8.1 changed.

In this entry A1 is `AUDIT_paper_v2_1.md` and A2 is `AUDIT_paper_v2_2.md`; A1-V4 is item V4 of A1, A2-3 is issue 3 of A2. Lines are those of version 2; every old text occurs there exactly once.

### 1. Theorem 1.12(b), line 234 (minor; A1-V1, A2-1)

nu_T is one fixed measure for each T; a measure of the class is only an affine image of it. Both reports have the same text.

Old:

```latex
\item[(b)] Every measure in $\mathcal A$ is $\nu_T$ for exactly one decorated plane tree $T$.
```

New:

```latex
\item[(b)] For every $\nu\in\mathcal A$ there is exactly one decorated plane tree $T$ such that $\nu$ is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$.
```

### 2. Section 1.1, last sentence, line 59 (minor; A2-2, A1-V3)

Too general. The text of A2 is taken: "carried" (A1) is defined only in Section 1.2.

Old:

```latex
Here we give such a description for the positive solutions on finite unions of arcs.
```

New:

```latex
Here we give such a description for the positive solutions that fill finite unions of arcs, and for all positive solutions on finite unions of disjoint real-analytic arcs.
```

### 3. Definition 1.11, line 216 (cosmetic; A1-V6)

Theorem 1.12 uses the beginning of a folded edge.

Old:

```latex
where $t\in(0,l_e)$ is the distance from one end of $e$, such that
```

New:

```latex
where $t\in(0,l_e)$ is the distance from one end of $e$, the \emph{beginning} of $e$, such that
```

### 4. paragraph after Theorem 1.12, line 238 (optional, in both reports; A1-O4, A2-O2)

Both reports make "can be chosen freely" exact, each in one point; both points are taken.

Old:

```latex
a finite pattern, finitely many lengths and levels, and on every folded edge an upper semicontinuous function with prescribed upper limits at the ends that satisfies (H2).
```

New:

```latex
a finite pattern, finitely many lengths and levels (on a vertical edge the upper end has the higher level), and on every folded edge an upper semicontinuous function that is bounded from above, satisfies (H2), and has prescribed upper limits at the ends that are not tips.
```

### 5. Section 1.8, line 245 (addition; task of the merger)

One sentence names the general text (sheet N054, Theorem 1; paper pv-cauchy-gluing).

Old:

```latex
nor the solutions with infinitely many gaps on analytic arcs that meet. Measures with atoms are not treated here.
```

New:

```latex
nor the solutions with infinitely many gaps on analytic arcs that meet. For all positive solutions with compact support a description by combs with a gluing rule and a conformal embedding is given in \cite[Theorem~1]{N054}, and what such data cannot do is the subject of the companion preprint \cite{Gl}. Measures with atoms are not treated here.
```

### 6. Section 1.9, last sentence, line 260 (minor (credit); A1-V5)

Two special cases of Theorem 1.12 are discussed in the same section; the sentence should not claim them as new. A2 has no remark on this place.

Old:

```latex
or of Theorems~\ref{thm:unique}, \ref{thm:circles}, \ref{thm:rigid} and~\ref{thm:decorated}.
```

New:

```latex
or of Theorems~\ref{thm:unique}, \ref{thm:circles}, \ref{thm:rigid} and~\ref{thm:decorated}. (Two special cases of Theorem~\ref{thm:decorated} are discussed above: for one interval it is the description by combs, and for solutions that fill their arcs it is contained in Theorem~\ref{thm:trees}.)
```

### 7a. Lemma 8.1, hypotheses, line 732 (minor; A1-V2a)

Without a condition on the values -infinity the first statement (v is continuous, mu has no atoms) is false: if h = -infinity on an interval, v jumps. A2 found the lemma valid; in the applications h > -infinity almost everywhere, so nothing else changes.

Old:

```latex
Let $h:(-a,a)\to[-\infty,\infty)$ be upper semicontinuous, $h<c_0$, and
\[
```

New:

```latex
Let $h:(-a,a)\to[-\infty,\infty)$ be upper semicontinuous, $h<c_0$, and $h>-\infty$ on a dense set. Let
\[
```

### 7b. Lemma 8.1, first lines of the proof, line 744 (minor; A1-V2b)

Goes with 7a; the old sentence is no proof at prime ends whose impression contains the point at infinity.

Old:

```latex
The impression of a prime end of $N$ over $v_0$ lies on $\{v=v_0\}$. So $v$ is continuous on $(-1,1)$.
```

New:

```latex
Suppose that $\Im G(z)$ has two limit values $v_1<v_2$ as $z$ tends to a point $x_0$ of $(-1,1)$. We choose $v_1<v'<v''<v_2$ with $h(v')>-\infty$ and $h(v'')>-\infty$. There are half-circles about $x_0$, with radii that tend to $0$, whose images under $G$ have spherical diameters that tend to $0$. These images separate points of $N$ with imaginary parts close to $v_1$ and close to $v_2$ from the line $u=c_0+1$. So they meet the half-lines $\{v=v',\ u>h(v')\}$ and $\{v=v'',\ u>h(v'')\}$, and their diameters cannot tend to $0$. This is a contradiction. So $v$ is continuous on $(-1,1)$.
```

### 8. Lemma 8.1, Step 2, line 749 (optional; A2-O1)

The exact place. The merger read this theorem in the article; it says what is used.

Old:

```latex
so by a theorem of Lehto and Virtanen \cite{LV}
```

New:

```latex
so by a theorem of Lehto and Virtanen \cite[Theorem~2]{LV}
```

### 9. Lemma 8.1, Step 3, line 751 (optional, in both reports; A2-O3, A1 (Section 3.1 of the report))

The comparison needs a positive lower bound of Y on the whole arc. Both reports say how to get it; the text is that of A2.

Old:

```latex
We compare it in this sector with
```

New:

```latex
We may assume that the closed sector without $P$ lies in $N$. We compare $Y$ in this sector with
```

### 10. Section 8.2, "Vertices with two folded edges", line 765 (cosmetic; A2-5, A1-V7)

If there is an up-edge at x, the glued neighbourhood is not a piece of O. The text of A2 is taken, because it is shorter and exact.

Old:

```latex
then $\mathcal N^\pm$ is a piece of $O$.)
```

New:

```latex
then $\mathcal N^\pm$ is a piece of $O$, or two such pieces that are glued along this up-edge.)
```

### 11. Section 8.2, "nu is a solution", line 774 (minor; A1-V4)

Theorem 1.12(a) follows the lines until they reach the support or a critical point; that the half-lines of O end at such points was not said.

Old:

```latex
if this vertex is an end $x$ of a folded edge, then $t=0$ or $t=l_e$, and the level is $u(x)+u_0$.
```

New:

```latex
if this vertex is an end $x$ of a folded edge, then $t=0$ or $t=l_e$, and the level is $u(x)+u_0$. All these end points belong to the support of $\nu$ or are critical points of $U$. Indeed a vertex off $E$ has at least two down-edges. The vertices on $E$ belong to the support, because every piece of a folded edge at one of its ends has a positive measure. An end point $z\in E$ outside the support is an inner point of a gap of the support; $U$ has at $z$ its largest value on this gap, and $\nabla U(z)=0$ by the symmetry of $U$.
```

### 12. Section 8.2, "Uniqueness", first paragraph, line 776 (cosmetic; A1-V8)

Used in change 13 and in Step 5 of Section 8.3.

Old:

```latex
As in Section~\ref{ss:bijection} it follows that $D'=D(E')$, and the lines from infinity fill $\C\setminus(E'\cup D')$.
```

New:

```latex
As in Section~\ref{ss:bijection} it follows that $D'=D(E')$, and the lines from infinity fill $\C\setminus(E'\cup D')$. Every point of $Z'$ is the image of a vertex, because at least two lines of $D'$ go down from it, while $U$ is strictly monotone along a vertical edge. So every vertical edge is one line, and the ends of the lines of $D'$ are the images of the ends of the vertical edges.
```

### 13. Section 8.2, "Uniqueness", the case of a tip, line 787 (minor; A2-3)

That the line continues along e down to p needs that there is no critical point between x and p. A1 had checked this (item 5 of its Section 2) but asked for no change.

Old:

```latex
No line of $D(E')=D'$ ends at $x$. Hence $x$ is not a critical point, because otherwise a line outside $E'$ would go down from $x$. So exactly one line outside $E'$ ends at $x$; it comes down from infinity, and by (ii) it continues along $e$ down to $p$.
```

New:

```latex
No line of $D(E')=D'$ ends at $x$ or at an inner point of $e$. Hence $x$ is not a critical point, because otherwise a line outside $E'$ would go down from $x$. So exactly one line outside $E'$ ends at $x$; it comes down from infinity, and by (ii) $U$ is strictly decreasing along $e$ from $x$ to $p$. There is no critical point between $x$ and $p$, because from such a point, too, a line outside $E'$ would go down. So the line continues along $e$ down to $p$.
```

### 14. Section 8.3, Step 2, line 804 (cosmetic; A2-4)

Lemma 7.4 stands in a section on a pair of solutions.

Old:

```latex
and (H2) is Lemma~\ref{lem:T}.
```

New:

```latex
and (H2) is the first statement of Lemma~\ref{lem:T}, whose proof uses only one solution.
```

### 15. bibliography, line 856 (addition; task of the merger)

New entry, for change 5.

Old:

```latex
\bibitem[JN]{JN}
```

New:

```latex
\bibitem[Gl]{Gl} Curated by Paata Ivanisvili, \emph{Positive measures with vanishing Cauchy transform: gluing data, hidden continua and typical solutions}, companion preprint, 2026.
\bibitem[JN]{JN}
```

## Version 2, 30 December 2026 (addition: all positive solutions on finitely many analytic arcs)

From version 1.1 (`main.tex` md5 51cbe83e0d53ab13c0e8d1c40ba50df6, 22 pages) to version 2 (md5 d8f6b8c25ccf9396526559e64fafe4b4, 28 pages).

Added: Section 1.7 (Definition 1.11, Theorem 1.12, Corollary 1.13), Section 8 (proof of Theorem 1.12), Section 9 (proof of Corollary 1.13), the references [LV] and [Ran]. Nothing is removed. Statements 1.1 to 1.10, Sections 2 to 7 and their equations keep their numbers; old 1.7, 1.8 are 1.8, 1.9.

Sentences of version 1.1 that changed:
- Abstract: one sentence is added before the last one ("All positive measures with vanishing Cauchy transform that live on such arcs are again parametrized by plane trees, ...").
- Section 1.1, last sentence: "for the positive solutions that fill finite unions of arcs" is now "for the positive solutions on finite unions of arcs".
- After Theorem 1.1: "Section 7" is now "Sections 7 to 9".
- Section 1.8 (old 1.7): Theorem 1.12 is named; not described are now "the solutions with infinitely many gaps on analytic arcs that meet".
- Section 1.9 (old 1.8), "Combs": the condition has the name (H2), and Theorem 1.12 is in the list at the end.
- Section 1.10 (plan of the paper): Sections 8 and 9.

No other line of version 1.1 changed.

## Version 1.1, 30 December 2026 (merger of the two paper audits)

From version 1 (`main.tex` md5 686b5fb0dac4b7ab88ca74353dcc474b, 20 pages, the text that both auditors read) to version 1.1 (md5 51cbe83e0d53ab13c0e8d1c40ba50df6, 22 pages).

No theorem, lemma or equation has a new number. The hypotheses and the conclusions of all statements are the same, up to the description of D in Theorem 1.5(a) and the wording of (c). A1 is `AUDIT_paper_1.md`, A2 is `AUDIT_paper_2.md`; A1-N6 is item N6 of A1, A2-5b is item 5b of A2. "Merger" marks what is in neither report. (A1 counts Section 1.8 as 1.7 and Section 1.7 as 1.6; the numbers below are those of the PDF.)

Lines are those of version 1. Every old text occurs there exactly once.

### 1a. abstract, line 44 (credit; task of the merger; A1-N6)

The formula is known for disjoint arcs; the abstract has to say so.

Old:

```latex
nothing is assumed about the density except that it is integrable. A finite linear system
```

New:

```latex
nothing is assumed about the density except that it is integrable. For disjoint arcs this is known (Muskhelishvili for H\"older continuous densities, Pritsker for integrable ones); here the arcs may also meet. A finite linear system
```

### 1b. abstract, line 44 (minor; A1-N1, A2-2)

The linear system gives only the space V(E); the existence of a positive measure needs a condition on signs, too. The two reports have the same content; the sentence is that of A2, with "a condition on signs" from A1.

Old:

```latex
A finite linear system decides whether given arcs carry a positive measure of this kind, and this measure is unique
```

New:

```latex
A finite linear system and a condition on signs decide whether given arcs carry a positive measure of this kind, and this measure is unique
```

### 1c. abstract, line 44 (credit; task of the merger; A1-N9, A2-5b)

What is known about the parametrization has to be said in the abstract, too.

Old:

```latex
by finite plane trees whose edges have arbitrary positive lengths. On disjoint real-analytic arcs
```

New:

```latex
by finite plane trees whose edges have arbitrary positive lengths. For connected sets this is known (Tamrazov, Ortega-Cerd\`a and Pridhnani). In general the existence and the uniqueness of the measure that belongs to a tree can also be derived from known theorems on quadratic differentials (Solynin, Emel'yanov) and on positive measures (Shapiro, Takemura and Tater; Baryshnikov and Shapiro); new, as far as we know, is the parametrization by free lengths. On disjoint real-analytic arcs
```

### 1d. abstract, line 44 (minor; A1-N2, A2-1)

False as printed, because all multiples of one measure occur. The text of A1 is more exact: "of this kind" means before "with a density that is not zero almost everywhere on the arcs", and this is not meant here (A2 keeps "of this kind").

Old:

```latex
Such arcs carry infinitely many positive measures of this kind if and only if they contain the full preimage of an interval under a polynomial.
```

New:

```latex
Such arcs carry infinitely many positive measures with vanishing Cauchy transform, no two of which are proportional, if and only if they contain the full preimage of an interval under a polynomial.
```

### 1e. abstract, last sentence, line 44 (minor; merger)

Found during the merger, in neither report. Theorem 1.6 is on measures that fill finite graphs. For measures that are only carried by finite unions of arcs the sentence is not proved.

Old:

```latex
are in general not limits, in total variation, of such measures on finite unions of arcs.
```

New:

```latex
are in general not limits, in total variation, of such measures whose density is different from zero almost everywhere on a finite union of arcs.
```

### 2. Section 1.1, line 58 (cosmetic; A2-8)

The page number is that of the arXiv version; the journal pages are 599--638.

Old:

```latex
\cite[p.~4]{JN}
```

New:

```latex
\cite[p.~4 of the arXiv version]{JN}
```

### 3. Section 1.2, after Theorem 1.1, line 80 (cosmetic; credit; A1-N3, A2-7; credit: A1-N6)

A statement without proof or reference. A2 cites part (E)(c) of the sheet, A1 cites [S, Theorem 4(a)]. The second is taken: it is exactly this statement, with a printed proof. The last sentence is the credit at the theorem itself.

Old:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution. Solutions on a part of $E$ are treated in Section~\ref{s:rigid}.
```

New:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution \cite[Theorem~4(a)]{S}. Solutions on a part of $E$ are treated in Section~\ref{s:rigid}. For disjoint arcs Theorem~\ref{thm:formula} is known, see Section~\ref{ss:literature}.
```

### 4. end of Section 1.3, line 113 (optional, in both reports; A2-O2, A1-optional 2)

Both auditors propose this example. It shows that p need not be the polynomial with which the set is defined.

Old:

```latex
\subsection{All positive solutions that fill finite graphs}\label{ss:trees}
```

New:

```latex
For example, let $E=\{z:z^2\in[1,2]\cup[3,4]\}$. This set consists of four intervals of the real line. So $n_0=4$, and the theorem holds with $p(z)=z$, but not with $p(z)=z^2$.

\subsection{All positive solutions that fill finite graphs}\label{ss:trees}
```

### 5. Theorem 1.5(a), line 130 (minor; A1-N4, A2-4)

D was not described, so the claim D' = D in Section 5.4 was not true as printed. The text of A2 is taken: it also says that U is strictly increasing along a vertical edge, which Step 2(ii) of Section 5.4 uses.

Old:

```latex
Every vertical edge is mapped onto an arc along which $\nabla U$ is tangential, and $U$ grows on it by the length of the edge, from the lower to the upper end.
```

New:

```latex
The vertical edges are mapped onto arcs whose union is $D$. Along each of these arcs $\nabla U$ is tangential, and $U$ is strictly increasing from the lower to the upper end and grows by the length of the edge.
```

### 6. Theorem 1.5(c), line 132 (minor; A1-N5, A2-3)

nu_T is one fixed measure for each T; a solution is only an affine image of it. The text of A1 is taken, because the order of the quantifiers is explicit.

Old:

```latex
\item[(c)] Every positive solution that fills a finite graph is $\nu_T$ for exactly one marked plane tree $T$.
```

New:

```latex
\item[(c)] For every positive solution $\nu$ that fills a finite graph there is exactly one marked plane tree $T$ such that $\nu$ is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$.
```

### 7. Section 1.4, after Theorem 1.5, line 138 (credit; A1-N9, A2-5b)

The credit at the theorem itself; the details are in Section 1.8.

Old:

```latex
$5N-5$ for the set $E$ up to maps $z\mapsto az+b$, and the total mass.
```

New:

```latex
$5N-5$ for the set $E$ up to maps $z\mapsto az+b$, and the total mass. For connected sets $E$ the statements (a)--(c) are known. In general the existence and the uniqueness in (a)--(c) can also be derived from known theorems; see Section~\ref{ss:literature}. Figure~\ref{fig:example} shows an example with $N=2$.
```

### 8. Section 1.8, "The formula", first two sentences, line 186 (MAJOR (credit); A1-N6)

For disjoint arcs the case of integrable densities is Lemma 3.1 of Pritsker (2008). Report 2 has no remark on this place.

Old:

```latex
For disjoint arcs and H\"older continuous densities Theorem~\ref{thm:formula} is classical, see the chapter on inversion formulae for arcs in Muskhelishvili \cite{Mu}. The point here is that the density is only integrable.
```

New:

```latex
For disjoint arcs Theorem~\ref{thm:formula} is known. For H\"older continuous densities it is classical, see the chapter on inversion formulae for arcs in Muskhelishvili \cite{Mu}. For densities that are only integrable, on disjoint Ahlfors regular arcs, it is a lemma of Pritsker \cite[Lemma~3.1]{Pr}; in his proof the step from integrable boundary values to vanishing contour integrals is only indicated. Here the edges may also meet. We give all details, because Section~\ref{s:rigid} uses the lemmas of the proof, too.
```

### 9. Section 1.8, "The formula", last sentence, line 186 (minor (credit); A1-N7)

Ul'yanov was missing.

Old:

```latex
For the disc see Aleksandrov \cite{Al}, and for Cauchy integrals of finite measures Aliev \cite{Ali}.
```

New:

```latex
For Cauchy integrals of integrable densities on the circle and on closed Lyapunov curves this is due to Ul'yanov, see the introduction of \cite{Ali}. For the disc see also Aleksandrov \cite{Al}, and for Cauchy integrals of finite measures Aliev \cite{Ali}.
```

### 10. Section 1.8, "Quadratic differentials", line 188 (minor (credit); A1-N8, A2-5)

The text of A2 (critical measures) with the exact place Lemma 5.5 of A1. The merger compared every quotation with the arXiv version of [MFR] and added what the source needs: "the points of a finite set", "without atoms", "that do not lie on a line", "in general position". He also added the statement after Conjecture 5.13 of [MFR], which is in neither report.

Old:

```latex
is standard, see Mart\'inez-Finkelshtein and Rakhmanov \cite[Theorem~5.1]{MFR}. Shapiro, Takemura and Tater \cite{STT} and Baryshnikov and Shapiro \cite{BS} characterize the rational functions $R$ for which there is a real measure with $(\cC\nu)^2=R$, and they show that at most one such measure is positive.
```

New:

```latex
is standard, see Mart\'inez-Finkelshtein and Rakhmanov \cite[Lemma~5.5 and Theorem~5.1]{MFR} (we quote the arXiv version). They study the measures that are critical for the logarithmic energy with respect to all smooth variations of the plane that fix the points of a finite set $A$. For such a measure $C(\nu)=0$ at all regular points of the support \cite[Lemma~5.10]{MFR}, and if it is positive, the complement of the support is connected \cite[Proposition~5.21]{MFR} (compare Proposition~\ref{prop:forest}(b)). Conversely, a positive measure without atoms with a rational $(\cC\nu)^2$ is critical with respect to the set of the poles \cite[Proposition~5.23]{MFR}; by Theorem~\ref{thm:formula} this applies to every positive solution that fills a finite graph. So these solutions are the positive measures that are critical with respect to some finite set. After Conjecture~5.13 in \cite{MFR} it is stated without details that a positive measure on finitely many analytic arcs that is absolutely continuous and satisfies $C(\nu)=0$ $\nu$-almost everywhere is critical with respect to some finite set. By Theorem~\ref{thm:formula} this is true if the density is different from $0$ at almost every point of the arcs. Without this condition it is false in general; the first counterexample that we know is due to Koide, see the section on previous results in \cite{N054}. If $A$ consists of three points that do not lie on a line, all positive critical measures are described in \cite[Theorem~8.16]{MFR}; for larger sets $A$ in general position a description by finitely many cells, with the masses of the arcs as coordinates, is stated in \cite[Section~9.2]{MFR}, and a part of it is proved there. In these results the set $A$ is given. In Theorem~\ref{thm:decision} the arcs are given, and in Theorem~\ref{thm:trees} neither of them is.

Shapiro, Takemura and Tater \cite{STT} and Baryshnikov and Shapiro \cite{BS} characterize the rational functions $R$ for which there is a real measure with $(\cC\nu)^2=R$. They show that at most one such measure is positive, and they decide by the critical graph of $-R\,dz^2$ whether there is a positive one; see \cite[Section~2]{STT} and \cite[Section~6]{BS}.
```

### 11. Section 1.8, "Connected graphs", last sentence, and a new paragraph, line 190 (MAJOR (credit); A1-N9, A2-5b)

Both reports restrict the claim to the parametrization. The text of A1 is taken, because it names the theorems from which existence and uniqueness follow; the words "parametrization by free data" are those of A2. The numbers of the propositions in [STT] and [BS] differ between the versions; so the sections are cited.

Old:

```latex
New is the case of several components, that is, the vertical edges with their free lengths and the rules (T1)--(T3).
```

New:

```latex
\emph{Several components.} If $E$ is not connected, existence and uniqueness can also be derived from known theorems. Let a positive solution $\nu$ fill $E$. The trajectories of the quadratic differential $-(\cC\nu)^2dz^2$ that end at its zeros and simple poles are pieces of level lines of $U$. They form a graph on the sphere, and its faces are ring domains and one disc, which contains infinity. Conversely, take any graph on the sphere whose faces are discs and ring domains and no component of which is a cycle. Prescribe the lengths of its edges and the heights and twists of the ring domains; the only condition is that the two boundary curves of a ring domain have the same length. Then there is a quadratic differential with these data, and it is unique up to M\"obius maps. This is \cite[Theorem~7]{So2}. Solynin had proved it in \cite{So} for faces that are discs, and he attributes the extension to ring domains to Emel'yanov \cite{Em}. If only one face is a disc, and if it contains infinity, then there is a positive measure with this quadratic differential if and only if no edge of the graph is attached to a simple cycle from inside \cite[Section~6]{BS}, after \cite[Section~2]{STT}. New, as far as we know, is the parametrization by free data, that is, the description by plane trees with vertical edges and the rules (T1)--(T3). For the graphs above the lengths have to satisfy one equation for every ring domain; here every choice of positive lengths belongs to a positive solution.
```

### 12. Section 1.8, "Preimages of intervals", line 192 (minor; A1-N10, A2-9)

Part (E)(d) of the sheet needs compact support and gives a preimage up to length zero. The text of A2 with the explicit set of A1; "under a polynomial" was missing in both.

Old:

```latex
On a real-algebraic curve already one positive solution forces the curve to contain a full preimage \cite[part~(E)(d)]{N054};
```

New:

```latex
On a real-algebraic curve already one positive solution with compact support forces the curve to contain, up to a set of length zero, the full preimage $p^{-1}(E_0)$ of a set $E_0\subset\R$ of positive length under a non-constant polynomial $p$ \cite[part~(E)(d)]{N054};
```

### 13. Section 5.4, Conclusion, line 468 (minor; A2-3b)

Goes with change 6.

Old:

```latex
If $\nu$ is $\nu_T$ and also $\nu_{T'}$, then $T=T_\nu=T'$ by Step 2.
```

New:

```latex
If $\nu$ is the image of $\nu_T$ and also of $\nu_{T'}$ under maps $z\mapsto az+b$, then it has the properties in (a) for both trees, and $T=T_\nu=T'$ by Step 2.
```

### 14. Section 7.4, proof of Lemma 7.5(b), second paragraph, line 609 (minor; A1-N11)

V' is multivalued off E; Case 2 uses one branch near the point a'. Report 2 found the proof correct without this remark; the remark makes the step complete. The last reason is shortened to the condition that the proof has at this place.

Old:

```latex
and let $U'$, $V'$ be the potential of $\nu'$ and its conjugate.
```

New:

```latex
and let $U'$, $V'$ be the potential of $\nu'$ and its conjugate. The set $\{u+iv\in O:|v-w_0|<\delta\}$ contains with every point the half-line on which $u$ grows; so it is simply connected, and $V'$ has a single-valued branch on its image under $\Psi$. We use this branch. The image contains a one-sided neighbourhood of every point of $\widehat V^{-1}(w_0)$, because $V$ is continuous up to $\mathcal L$ and $w_0\notin\Lambda$.
```

### 15. Section 7.5, Step 4, end, line 650 (cosmetic; A2-6)

The equation was shown only for the points x with values outside B_1; one sentence was missing.

Old:

```latex
On $E$ we get $\overline{p(x)}=\alpha p(x)+\gamma$.
```

New:

```latex
Hence $\overline{p(x)}=\alpha p(x)+\gamma$ for these $x$. On every arc $G_j$ they form a non-empty open set, because $\nu_1(G_j)>0$, and $p$ is real-analytic on $G_j$. So the equation holds on $E$.
```

### 16a. bibliography, line 673 (credit; A1-N12a)

New entry, for change 11.

Old:

```latex
\bibitem[EY]{EY}
```

New:

```latex
\bibitem[Em]{Em} E.~G.~Emel'yanov, \emph{A sewing theorem for quadratic differentials}, J. Math. Sci. (N.Y.) \textbf{166} (2010), no.~2, 162--166.
\bibitem[EY]{EY}
```

### 16b. bibliography, line 681 (credit; A1-N12c)

New entry, for change 8.

Old:

```latex
\bibitem[S]{S}
```

New:

```latex
\bibitem[Pr]{Pr} I.~E.~Pritsker, \emph{How to find a measure from its potential}, Comput. Methods Funct. Theory \textbf{8} (2008), no.~2, 597--614; arXiv:1307.5457.
\bibitem[S]{S}
```

### 16c. bibliography, line 685 (credit; A1-N12b)

New entry, for change 11.

Old:

```latex
\bibitem[Ste]{Ste}
```

New:

```latex
\bibitem[So2]{So2} A.~Yu.~Solynin, \emph{Fingerprints, lemniscates and quadratic differentials}, preprint, arXiv:2011.03855, 2020.
\bibitem[Ste]{Ste}
```

### 16d. bibliography, [STT], line 683 (cosmetic; A2-5c)

The arXiv number.

Old:

```latex
Comm. Math. Phys. \textbf{311} (2012), no.~2, 277--300.
```

New:

```latex
Comm. Math. Phys. \textbf{311} (2012), no.~2, 277--300; arXiv:0904.0650.
```

### 17a. preamble, line 3 (optional, in both reports; A2-O4, A1-optional 7)

For the figure.

Old:

```latex
\usepackage{amsmath,amssymb,amsthm}
```

New:

```latex
\usepackage{amsmath,amssymb,amsthm}
\usepackage{tikz}
```

### 17b. Section 1.4, before "The folded comb", line 140 (optional, in both reports; A2-O4, A1-optional 7)

The figure of A2 (two words of the caption changed). The merger computed all six lengths again with another method (code_merge/fig_check.py); they agree in all printed digits.

Old:

```latex
\emph{The folded comb.} Walk around $T$ once, with $T$ on the left.
```

New:

```latex
\begin{figure}[ht]
\centering
\begin{tikzpicture}[scale=0.8]
\draw[very thick] plot[smooth] coordinates {(-4.08,-0.60) (-3.85,-0.54) (-3.63,-0.48) (-3.40,-0.42) (-3.18,-0.35) (-2.96,-0.28) (-2.73,-0.21) (-2.51,-0.14) (-2.29,-0.05) (-2.08,0.03) (-1.86,0.13) (-1.66,0.24) (-1.46,0.37) (-1.28,0.51) (-1.12,0.68) (-0.99,0.88) (-0.90,1.09) (-0.84,1.32)};
\draw[very thick] plot[smooth] coordinates {(1.08,-1.20) (1.15,-0.98) (1.26,-0.77) (1.39,-0.59) (1.56,-0.42) (1.74,-0.28) (1.93,-0.15) (2.14,-0.04) (2.34,0.06) (2.56,0.15) (2.77,0.23) (2.99,0.31) (3.21,0.39) (3.43,0.46) (3.65,0.53) (3.87,0.59) (4.10,0.66) (4.32,0.72)};
\draw[dashed] plot[smooth] coordinates {(0.08,0.07) (-0.17,0.17) (-0.42,0.28) (-0.66,0.40) (-0.90,0.53) (-1.12,0.68)};
\draw[dashed] plot[smooth] coordinates {(0.08,0.07) (0.35,-0.04) (0.62,-0.15) (0.89,-0.28) (1.14,-0.43) (1.38,-0.60)};
\fill (-1.12,0.68) circle(1.4pt);
\fill (1.38,-0.60) circle(1.4pt);
\fill (-4.08,-0.60) circle(1.4pt);
\fill (-0.84,1.32) circle(1.4pt);
\fill (1.08,-1.20) circle(1.4pt);
\fill (4.32,0.72) circle(1.4pt);
\fill (0.08,0.07) circle(1.4pt);
\node[below] at (-4.08,-0.65) {$-1.7-0.25i$}; \node[above] at (-0.84,1.35) {$-0.35+0.55i$};
\node[below] at (1.08,-1.25) {$0.45-0.5i$}; \node[above] at (4.32,0.75) {$1.8+0.3i$}; \node[above right] at (0.02,0.05) {$z_0$};
\begin{scope}[xshift=10cm]
\draw[very thick] (-3.2,-0.6)--(-1.3,0.5)--(-1,1.7) (1,-1.7)--(1.3,-0.5)--(3.2,0.6);
\draw[dashed] (-1.3,0.5)--(0,0)--(1.3,-0.5);
\foreach \p in {(-3.2,-0.6),(-1.3,0.5),(-1,1.7),(1,-1.7),(1.3,-0.5),(3.2,0.6),(0,0)} \fill \p circle(1.8pt);
\node[above left] at (-2.2,0) {$1.2253$}; \node[left] at (-1.15,1.15) {$0.3186$}; \node[above right] at (-0.8,0.2) {$0.1464$};
\node[below left] at (0.85,-0.2) {$0.1755$}; \node[right] at (1.15,-1.15) {$0.3320$}; \node[below right] at (2.2,0) {$1.2657$};
\end{scope}
\end{tikzpicture}
\caption{Left: two arcs $E$ (thick) that are filled by a positive solution of mass $1$ with $\cC\nu=(z-z_0)/\rho$, $z_0\approx0.0321+0.0295i$, and the two lines of steepest descent that start at $z_0$ (dashed). Right: its marked plane tree with the lengths of the edges. The horizontal edges (thick) have the total length $\pi$, and $z_0$ is the upper end of the two vertical edges (dashed). Here $N=2$ and $5N-4=6$. All numbers are rounded.}\label{fig:example}
\end{figure}

\emph{The folded comb.} Walk around $T$ once, with $T$ on the left.
```

## Version 2.1, dated note (30 December 2026, 13:13 PT): a credit

From `main.tex` md5 `894fbdec9652892838055e111d17f845` to `578cf2d2885440c424ec7019db822a76`. Every old text occurs exactly once in the old file.

1. Old:
```
show that they parametrize these continua. For equal lengths
```
   New:
```
show that they parametrize these continua. (\emph{Note added on 30~December 2026:} The existence, the uniqueness and the structure of these continua, a problem of Chebotarev, are results of Gr\"otzsch \cite{Gro} and Lavrentiev \cite{La1,La2}; we know these papers only from \cite[Section~1]{OP} and from \cite[Section~8.2]{Sta}.) For equal lengths
```

2. Old:
```
\bibitem[JN]{JN} B.~Jaye and F.~Nazarov,
```
   New:
```
\bibitem[Gr]{Gro} H.~Gr\"otzsch, \emph{\"Uber ein Variationsproblem der konformen Abbildung}, Ber. Verh. S\"achs. Akad. Wiss. Leipzig Math.-Phys. Kl. \textbf{82} (1930), 251--263.
\bibitem[JN]{JN} B.~Jaye and F.~Nazarov,
```

3. Old:
```
\bibitem[LV]{LV} O.~Lehto
```
   New:
```
\bibitem[La1]{La1} M.~A.~Lavrentiev, \emph{Sur un probl\`eme de maximum dans la repr\'esentation conforme}, C. R. Acad. Sci. Paris \textbf{191} (1930), 827--829.
\bibitem[La2]{La2} M.~A.~Lavrentiev, \emph{On the theory of conformal mappings}, Trudy Fiz.-Mat. Inst. Steklov. Otdel Mat. \textbf{5} (1934), 159--245 (Russian).
\bibitem[LV]{LV} O.~Lehto
```

4. Old:
```
\bibitem[Ste]{Ste} E.~M.~Stein,
```
   New:
```
\bibitem[Sta]{Sta} H.~R.~Stahl, \emph{Sets of minimal capacity and extremal domains}, preprint, arXiv:1205.3811 (2012).
\bibitem[Ste]{Ste} E.~M.~Stein,
```
