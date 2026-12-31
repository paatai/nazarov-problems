Curated by Paata Ivanisvili

# REVISIONS: paper/leja-superpolynomial-uniformly-perfect

## Dated notes, 30 December 2026, 16:25 PT (the paper stays FINAL, version 1.0)

Section 9.2(a) and (b): later results on connected sets and on the largest possible growth (N162, sheet). No theorem, proof or number changed. `main.tex` md5 a1d267ee7e3687ff03786141a0a98fa1 (before: c8a7f15b51ada77816d9c255e4ed9f50).

## Two dated notes, 30 December 2026, 11:36 PT (the paper stays FINAL, version 1.0)

Section 1.3, first paragraph, and Section 9.2(b): the upper bound exp(C log^4 n) for uniformly perfect sets has been improved to exp(C log^3 n loglog n) (N162, theorem on the upper bound on the sheet). No theorem, proof or number changed; 28 pages. `main.tex` md5 c8a7f15b51ada77816d9c255e4ed9f50 (before: 7c596c564904d9421037a6148e71b3f6).

## Version 1.0, 30 December 2026, 10:56 PT (FINAL)

Base: version 0.91, `main.tex` md5 c62217dc404cc824e9ef58ee66a6c72d. New: md5 7c596c564904d9421037a6148e71b3f6. Fixes of the two paper audits (`AUDIT_paper_1.md` = A1, `AUDIT_paper_2.md` = A2) and four optional items. No error was found in a proof. The only change in a theorem is the normalization in Theorem 2 ("in the closed unit disc"), which the proof gives. No number of a theorem, lemma, equation or table changed. Each old text occurred exactly once.

### 1. Theorem 2

*A1-M1, minor.* Normalization of K: "in the closed unit disc".

Old:
```latex
Then there are a finite union $K$ of pairwise disjoint analytic arcs, which is uniformly perfect with constant $\kappa_0$, and an integer $n$ with
```
New:
```latex
Then there are a finite union $K$ of pairwise disjoint analytic arcs in the closed unit disc, which is uniformly perfect with constant $\kappa_0$, and an integer $n$ with
```

### 1b. end of Section 6, proof of Theorem 2

*A1-M1, minor.* One sentence of proof for the normalization.

Old:
```latex
It is a finite union of disjoint analytic arcs, and it is uniformly perfect with the constant $\kappa_0$ by Lemma~\ref{l:up}.
```
New:
```latex
It is a finite union of disjoint analytic arcs. They lie in the closed unit disc, because all clusters do. $K$ is uniformly perfect with the constant $\kappa_0$ by Lemma~\ref{l:up}.
```

### 2. Section 1.2, after Theorem 2

*A1-M1, A2-1, minor.* What follows from Theorem 2: no bound C n^C with C depending on the constant of uniform perfectness only; the lower bound for the Lebesgue constant; why a normalization is needed.

Old:
```latex
For large $M$ the right side of \eqref{fin2} is at most $n^{-c\sqrt p}\norm{w_n}$ with $c=1/(2C_1)$. So the exponent in a polynomial bound cannot be controlled by the constant of uniform perfectness.
```
New:
```latex
For large $M$ the right side of \eqref{fin2} is at most $n^{-c\sqrt p}\norm{w_n}$ with $c=1/(2C_1)$, and so $\Lambda_n\ge\frac12n^{c\sqrt p}$, because $\diam K\le2$. (A normalization of $K$ is needed in Theorem~\ref{t:finite}, since \eqref{fin2} is not invariant under dilations.) So there is no bound $\Lambda_n\le Cn^C$ $(n\ge1)$ with a number $C$ that depends only on the constant of uniform perfectness.
```

### 3. Section 1.3, after the list

*A2-1, minor.* The same correction: not "the exponents are not bounded".

Old:
```latex
Theorem~\ref{t:finite} says that the exponents are not bounded if $p\to\infty$, although all these sets are uniformly perfect with the same constant $\kappa_0$.
```
New:
```latex
By Theorem~\ref{t:finite} the numbers $C$ in the bounds $\Lambda_n\le Cn^C$ $(n\ge1)$ for these sets are not bounded if $p\to\infty$, although all these sets are uniformly perfect with the same constant $\kappa_0$.
```

### 4. Section 1.3, after the list

*A1-M2, minor.* "not contained in a finite graph" was false (a totally disconnected compact plane set lies on a Jordan arc); true for the graphs, curves and arcs of the list.

Old:
```latex
It is not contained in a finite graph, and it is not uniformly disconnected:
```
New:
```latex
By Theorem~\ref{t:main} it is not contained in a graph or in a union of curves and arcs as in the second item, and it is not uniformly disconnected:
```

### 5. Section 4.1, before (4.4)

*A2-2, minor.* The constants in eps_1 and in the products C_a eps_1 are absolute (by Section 1.5 they could have depended on eps_0).

Old:
```latex
This has two consequences. First, with $\varepsilon_1=C_a\varepsilon_0\log\frac1{\varepsilon_0}$
```
New:
```latex
This has two consequences. First, let $\varepsilon_1=C_a\varepsilon_0\log\frac1{\varepsilon_0}$. In this definition and in all products $C_a\varepsilon_1$ below the constants $C_a$ are absolute, so that $\varepsilon_1$ and $C_a\varepsilon_1$ are small if $\varepsilon_0$ is small. We have
```

### 6. Section 8, last sentence

*A2-3, minor.* Which runs are recorded in the folder code.

Old:
```latex
The programs are contained in the folder \texttt{code} that belongs to this paper.
```
New:
```latex
The programs, and the commands and the output for the six runs of Table~\ref{tabnum}, are contained in the folder \texttt{code} that belongs to this paper; the other $16$ runs are not recorded there.
```

### 7. proof of Lemma 5.1, last sentence

*A1-C1, A2-4, cosmetic.* The central cluster never occurs for mu = M.

Old:
```latex
and the outer clusters (and the central cluster if $M=m$), and they do not depend on $M$ for $M>m$.
```
New:
```latex
and the outer clusters, and they do not depend on $M$.
```

### 8. Section 1.2, after Theorem 1

*A1-O2 (A2, Section 2, item 1), optional.* The numbers n do not depend on the Leja sequence; what is not claimed. Reason: The proof gives it (n_j depends only on K); audit 2 uses the same fact. The introduction now says itself what is not claimed.

Old:
```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}.
```
New:
```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}. The proof shows that the numbers $n$ can be chosen such that they depend only on $K$ and $A$ and not on the Leja sequence. We do not claim \eqref{main} for all large $n$, and we do not know whether a connected set can have this property, see Section~\ref{ss:open}.
```

### 9. Section 1.3, first item of the list

*A2-O1, optional.* One more class with polynomial growth: convex arcs [PL]. Reason: Completeness of the list of known cases; compared with the abstract of [PL].

Old:
```latex
$K$ contained in a circle \cite{PC}.
```
New:
```latex
$K$ contained in a circle \cite{PC}, or in a convex arc whose chord directions lie in an angle of size $\frac\pi4$; such an arc may have a dense set of corners \cite{PL}.
```

### 10. proof of Lemma 6.1, through the corridor

*A2-O2 (A1, Section 4, item 8), optional.* The condition on alpha written out. Reason: Both audits computed this condition; it is satisfied, because B_0 >= 24 e^10.

Old:
```latex
because $p\ge B$ is large, so that $\alpha$ is small, and because
```
New:
```latex
because $p\ge B$ is so large that $\alpha\le\log\frac{1.95}{1.9}$, and because
```

### 11. end of the proof of Lemma 6.1

*A2-O3, optional.* The lower bound for M depends on p. Reason: One clause that prevents a misreading of "large M".

Old:
```latex
and this gives \eqref{Nbound} for large $M$.
```
New:
```latex
and this gives \eqref{Nbound} for large $M$; how large, depends on $p$, because $C$ does.
```

### Not applied

- A1, O1: a remark that for every fixed tau in (0,1] the same proof gives a set K_tau for all tau-Leja sequences. Reason: only one reader has checked it. The complete text and proof are in `AUDIT_paper_1.md`, Section 3.
- A2, optional item 4: a column with the margin in Table 3. Reason: it is the difference of two neighbouring columns.
- A2, Section 5: a line on page 25 that seems to be 3 pt too long. Reason: TeX reports no overfull box; the extraction of the ligature "ff" gives a wrong width.

## Version 0.91, 30 December 2026, 10:11 PT

Base: version 0.9, `main.tex` md5 e3e70293fadb5adc031a34f6c6f955dc. New: md5 c62217dc404cc824e9ef58ee66a6c72d. 18 replacements; each old text occurred exactly once, and applied in this order they give the new file. No statement of a theorem, proposition or lemma was changed. No number of a theorem, lemma, equation or table changed; Section 9.3 is now Section 9.2.

### 1. Section 1.1: reference for the notion "uniformly perfect"

*Source: credit*

Old:
```latex
It is \emph{uniformly perfect} if this holds for some $\kappa>0$.
```
New:
```latex
It is \emph{uniformly perfect} if this holds for some $\kappa>0$; see Pommerenke \cite{Pom}.
```

### 2. References: new entry [Pom]

*Source: credit, reference*

Old:
```latex
\bibitem{Po} C. Pouchol,
```
New:
```latex
\bibitem{Pom} Ch. Pommerenke, \emph{Uniformly perfect sets and the Poincar\'e metric}, Arch. Math. (Basel) \textbf{32} (1979), 192--199.

\bibitem{Po} C. Pouchol,
```

### 3. After Theorem 1: K is totally disconnected

*Source: audit 1, F6*

Old:
```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}.
```
New:
```latex
The set $K$ does not depend on $A$, and the statement holds for every starting point $x_0$ and for every choice of the maximum points in \eqref{leja}. Our set $K$ is totally disconnected, see Remark~\ref{r:cantor}.
```

### 4. Section 1.4: why the potential can be prescribed (remark of audit 1)

*Source: audit 1, Section 8.2*

Old:
```latex
and the polynomials $L_I$ prescribe the value of the potential at each cluster $I$ (Section~\ref{s:set}).
```
New:
```latex
and the polynomials $L_I$ prescribe the value of the potential at each cluster $I$ (Section~\ref{s:set}). These values can be prescribed independently of each other: a cluster has at least $M^4$ leaves, and a change of its value by $CM^2$ only multiplies the radius of the curve on which its leaves lie by a factor $1+O(M^{-2})$.
```

### 5. Proof of Lemma 6.1: why the region ends at 1.95

*Source: audit 2, issue 4 = audit 1, F1*

Old:
```latex
The central cluster lies in $\abs z\le\varepsilon_0r_0$ and the outer clusters lie in $\abs z>1.95$.
```
New:
```latex
The central cluster lies in $\abs z\le\varepsilon_0r_0$. The outer clusters lie in $\abs z\ge1.99$, because $\abs{c_I}\ge2$ and $s_I\le\frac{\varepsilon_0}{100p}$; this is why $W$ ends at $\abs z=1.95$ and not at $\abs z=2$.
```

### 6. Step 3 of Proposition 5.2: the maximum exists and is finite

*Source: audit 2, issue 7 = audit 1, F4*

Old:
```latex
The function $v$ is harmonic in the interior of $\cG$, and $v\to-\infty$ at $\infty$. So the maximum $\bar v_\mu$ is attained at a point $z_2$ that lies on
```
New:
```latex
The set $\cG$ is closed, $v$ is continuous on $\cG$ and harmonic in its interior, and $v\to-\infty$ at $\infty$, because $\sigma\ne\emptyset$. So the maximum $\bar v_\mu$ exists and is finite, also for $\mu=M$, and it is attained at a point $z_2$ that lies on
```

### 7. Dependence of the constants

*Source: audit 2, issue 5*

Old:
```latex
We claim that there is a constant $k_0$, which depends on $p$, $G$, $\Iout$ and the constants chosen before, but not on $M$, $\lambda$ and the sequence, with
```
New:
```latex
We claim that there is a constant $k_0$, which depends on $p$, $G$, $\Iout$ and on $\varepsilon_0,\theta,\Delta,B$, but not on $M$, $\lambda$ and the sequence, with
```

### 8. Dependence of the constants

*Source: audit 2, issue 5*

Old:
```latex
there is a number $M_1(k_1)$, which depends also on $p$, $G$, $\Iout$ and the constants chosen before, such that
```
New:
```latex
there is a number $M_1(k_1)$, which depends also on $p$, $G$, $\Iout$ and on $\varepsilon_0,\theta,\Delta,B$, but not on $\lambda$ and the sequence, such that
```

### 9. Dependence of the constants

*Source: audit 2, issue 5*

Old:
```latex
We show that for a suitable $k_1$, which does not depend on $M$ and $\lambda$,
```
New:
```latex
We show that for a suitable $k_1$, which depends on the same constants as $k_0$ and not on $M$ and $\lambda$,
```

### 10. Proof of Lemma 7.1: conditions on eta, choice of M

*Source: audit 2, issue 6*

Old:
```latex
If $\eta$ is small, depending on $K'$, then for every $z\in K'$ the set $K'\cap\Dc(z,5\eta)$ is a part of one arc of $K'$; this part is connected, its tangent direction changes by less than $\frac1{100}$, and at least one of its two ends lies on the circle $\abs{z'-z}=5\eta$. For $z=0$ both ends lie on this circle. Let
```
New:
```latex
We assume that $\eta\in(0,1)$ is so small that the following two conditions hold.
\begin{enumerate}[label=\textup{(E\arabic*)},leftmargin=*]
\item For every $z\in K'$ the set $K'\cap\Dc(z,5\eta)$ is a connected part of one arc of $K'$. The tangent direction changes by less than $\frac1{100}$ on this part, and at least one of its two ends lies on the circle $\abs{z'-z}=5\eta$.
\item For $z=0$ both ends lie on this circle. So $K'\cap\Dc(0,5\eta)$ is an almost straight arc through $0$, and all other points of $K'$ have a distance larger than $5\eta$ from $0$.
\end{enumerate}
Both conditions hold for all small $\eta$, because $K'$ consists of finitely many disjoint compact smooth arcs without double points. By (E1) different arcs of $K'$ have a distance larger than $5\eta$. Let
```

### 11. Proof of Lemma 7.1: conditions on eta, choice of M

*Source: audit 2, issue 6*

Old:
```latex
The numbers $\rho$ and $A$ are fixed. So for large $M$ we have $\rho^{-1}e^{-M}\le n^{-A}$, and $n\ge N\ge M^4\ge A$. We fix such a number $M$.
```
New:
```latex
The numbers $\rho$ and $A$ are fixed. We choose $M$ so large that $\frac34M\ge\log\frac1\rho+6A\log M$ and $M^4\ge A$, in addition to the conditions of Proposition~\ref{p:depth}. Then $\rho^{-1}e^{-M}\le n^{-A}$ and $n\ge N\ge M^4\ge A$.
```

### 12. Proof of Lemma 7.1: conditions on eta, choice of M

*Source: audit 2, issue 6*

Old:
```latex
We have to choose the direction such that this is true.
```
New:
```latex
We have to choose the direction such that this is true, that is, such that we do not come to the hole $\abs{z'}<\frac52$ of $\cN$.
```

### 13. Proof of Lemma 7.1: conditions on eta, choice of M

*Source: audit 2, issue 6*

Old:
```latex
then $b$ lies in the almost straight arc $\rho^{-1}K'\cap\Dc(0,5\eta/\rho)$. We move away from $0$ on this arc.
```
New:
```latex
then $b$ lies in the almost straight arc $\rho^{-1}K'\cap\Dc(0,5\eta/\rho)$ by (E2). (Without (E2) $b$ could be a point of another part of $K'$ that is close to the hole.) We move away from $0$ on this arc.
```

### 14. Section 9.2 of version 0.9 deleted (unaudited Theorem 10)

*Source: Section 9.2 deleted*

Old:
```latex
\subsection{An explicit rate for a larger class of sets}\label{ss:rate}
The construction gives no explicit rate in Theorem~\ref{t:main}, because the numbers $M_1(k_1)$ and $n_j$ are not estimated. For the larger class of compact sets with a H\"older continuous Green function there is a different mechanism with an explicit rate. We mention it without proof. Our proof has not been checked independently yet, and nothing in this paper depends on it. There are a compact set $K$, the union of the closed unit disc and of countably many closed discs that accumulate only at the point $1$, with a H\"older continuous Green function, and a Leja sequence of $K$ with $\Lambda_n\ge\frac13\exp\bigl(c(\log n/\log\log n)^{3/2}\bigr)$ for infinitely many $n$. There the rings of sites need no gap. The discs of $K$ are extremely small compared with their mutual distances, so that a point in one of them raises the potential there above the level for the rest of the process. For the same reason these sets are not uniformly perfect.
```
New:
```latex
(deleted)
```

### 15. Section 9.1: no claim without a reason

*Source: Section 9.1*

Old:
```latex
If $\alpha$ is smaller, then the corridor is narrower than necessary. With complete circles of sites instead of arcs the proof would give sets with $\log n\le CM$ and a depth of at least $M$, that is, an exponent that is bounded in terms of the constant of uniform perfectness. So it is the common gap that makes the exponents unbounded.
```
New:
```latex
If $\alpha$ is much smaller, then the lemma is still true, but the corridor is narrower than necessary, and the estimate in Lemma~\ref{l:hm} becomes worse. For complete circles of sites there is no corridor, and the proof of Lemma~\ref{l:hm} does not work, see Section~\ref{ss:mech}. So the proof uses the common gap of the layers in an essential way.
```

### 16. Remark 7.3(c): reason added

*Source: Remark 7.3(c)*

Old:
```latex
(c) In the construction we can start with any finite union $K^{(0)}$ of disjoint arcs. So the sets with the property of Theorem~\ref{t:main} can be found arbitrarily close to $K^{(0)}$ in the Hausdorff metric.
```
New:
```latex
(c) Every finite union $K^{(0)}$ of pairwise disjoint arcs is uniformly perfect. So in the construction we can start with such a set in place of $[0,1]$, and we can take $\eta_1$ as small as we like. Hence there are sets with the property of Theorem~\ref{t:main} arbitrarily close to $K^{(0)}$ in the Hausdorff metric.
```

### 17. Section 9.2(b), before 9.3(b)

*Source: Section 9.3(b)*

Old:
```latex
Theorem~\ref{t:main} gives no rate, and it gives a lower bound only for infinitely many $n$.
```
New:
```latex
Theorem~\ref{t:main} gives no rate, because the numbers $M_1(k_1)$ and $n_j$ are not estimated, and it gives a lower bound only for infinitely many $n$.
```

### 18. Section 1.4: reason added

*Source: Section 1.4, no claim without a reason*

Old:
```latex
If the layers were complete circles, $\omega$ would be about $e^{-cM}$ with a constant $c$ that depends on $\Delta$, and then $\log n$ and the height $2M$ of the centre would be of the same order.
```
New:
```latex
If the layers were complete circles, then a Brownian motion would be stopped in each layer with a probability that is bounded from below. So $\omega$ would be at most $e^{-cM}$ with a constant $c>0$ that depends on $\Delta$, and $\log n$ would be at least of the order of the height $2M$ of the centre.
```

## Version 0.9, 30 December 2026 (first version, draft)

Written from the audited text `targets/leja-general-2/constructor_A2_up.md` (md5 17bed3ac62c782bebee8254feac3065b). Differences from this text are listed in `STATUS.md` and in `targets/leja-general-2/constructor_A2_up_errata.md`.
