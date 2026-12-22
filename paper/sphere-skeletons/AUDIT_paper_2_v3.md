Curated by Paata Ivanisvili

# Paper audit 2 of `paper/sphere-skeletons/main.tex`, version 3 (problem N069)

22 December 2026, 04:02 PT.

Object: `main.tex`, md5 10a062aca26d7f8357bb91f1690e4d29 (222996 bytes, 1650 lines, 42 pages; draft of 03:06 PT). The md5 is the same at the start (03:09 PT) and at the end of the audit.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11.

- Every new statement is true, and its proof is complete and correct. One step needs one more sentence: m1, in the proof of Theorem 1.13(a).
- The other findings concern wording, one claim in Section 13 without a proof (m2), and credits (m6–m9).
- `code_audit2_v3/fixes.diff` contains all fixes. It was tested on a copy: 43 pages, no warnings, no overfull or underfull boxes.
- Two additions with complete proofs are in separate optional diffs (Section 4): $\alpha<3\pi$ in Question 13.4, and a Morse–Smale configuration of four points with a vertex of degree two. They need a second check before use.

I did not open any report or code of the first auditor. I derived every step from the text of the paper, not from the reports of the targets.

## 2. Proof check of the new parts

"Before" is the number of independent checks according to `STATUS.md`.

| Statement | Before | Proof in the paper |
|---|---|---|
| Proposition 8.1 (inequality for meromorphic functions) | 2 | complete and correct |
| Lemma 8.2, Theorem 1.12(a) | 2 | complete and correct |
| Theorem 1.12(b), no critical point if the area is at most $2\pi$ | 2 | complete and correct |
| Theorem 1.12(b), "strictly decreasing along every hyperbolic geodesic that ends at the sink" | 0 | complete and correct |
| Theorem 1.12(c) | 2 | correct; wording and the converse: m2 |
| Lemma 8.3 (comparison), Proposition 8.4 for $C^1$ boundary | 0 in this form | complete and correct |
| Theorem 1.11(a), (b) as printed (all configurations with nondegenerate critical points) | 1 | complete and correct |
| Theorem 1.13(a) (degree two, $N\ge4$) | 1 | correct; complete with m1 |
| Theorem 1.13(b) (loop saddles, $N\ge13$) | 1 | complete and correct |
| Lemmas 10.1–10.5, Theorem 1.10, Theorem 1.8(c) | 2 | complete and correct |
| Remark 10.6, first part | 2 | complete and correct |
| Remark 10.6, second part (example $\{i\varepsilon,-i\varepsilon,\alpha\}$) | 0 | complete and correct |
| Corollary 11.15 | 1 | complete and correct |

What I recomputed, for the places where an error would do damage:

1. **Proposition 8.1.** $\frac14\Delta L=\rho_\psi$; (8.3); $\lambda=\sum n\|f_n\|^2$; the term $-\beta$ (the two integrals over $|\eta|=\varepsilon$ are $2\pi\beta$ each, with the factor $-\frac14$); $|\langle f_1,f_0\rangle|\le P-\frac12\|f_1\|^2$ and $(1+|\beta|)^2\le\frac{1+P}{1-P}$; monotonicity in $\lambda$; $\delta'>0$ from $(1-P)^3(1+P)=1-2P+2P^3-P^4$; $P_r$ does not decrease in $r$; the limit $r\to1$.
2. **Theorem 1.12(b), monotonicity.** (8.8) for $\Phi\circ T$ gives a negative derivative at every point of the geodesic, in the direction of the sink. This is what the statement needs.
3. **Lemma 8.3.** The growth bound (Koebe), the even reflection, Weyl's lemma, and Liouville's theorem with $1-|\zeta|^2\ge\cos\varphi/t$.
4. **Proposition 8.4 for $C^1$ boundary.** On the shifted domains $D_\tau$ only the uniform continuity of $\nabla V$ up to the boundary is used, so $C^1$ is enough.
5. **Theorem 1.11(b).** $\deg m=0$ is excluded; $I_\varepsilon$ is one open arc; the sign in (9.1), the exhaustion by $W'$ and the contribution of $\Gamma\setminus\Gamma'$; the length–area estimate; the sets $E_j$ shrink to one point of $\mathbb T$. No regularity of $\partial W$ is used. The area is at most $4\pi/N\le2\pi$, also for $N=2$.
6. **Theorem 1.13(a).** $9b^2=12NB$; the discriminant $N(N-2)(4\eta-\frac N2)$; the coefficient $-2B$ of $y^4$; $+By^4$ along $x=\xi(y)$; $K=-2\eta+4By^2+\dots$; the flow in the coordinates $(X,y)$; both barriers of $\mathcal G$ with $C_2=4C_1/c_0$; the slope of the separatrix is at most half of the slope of the barrier.
7. **Theorem 1.13(b).** $1+\varsigma^2=N/(n+\frac12)$ makes the circle invariant; $U=\log h(x)+\mathrm{const}$; $\Lambda=(2n+1)(1-\frac{2n+1}{2N})$; $p(1)=\int_0^1p^2=\frac12(n+1)(n+2)$; the two differences are positive exactly for $n\ge6$ (exact arithmetic for $n\le40$).
8. **Section 10.** The sign in Lemma 10.1; $\lambda<-\frac12$ on $(p,q_k]$; the side of each boundary arc on which $\Delta_i(p)$ lies; the "almost every" argument in Lemma 10.4; $\sum|w_i|^2=3$ in Lemma 10.5; the directions $\Lambda_1\to\Lambda_2$, $\Lambda_1\to\Lambda_3$, $\Lambda_2\to\Lambda_3$; the three index counts; $|\tau|^2=6\sum y_i^2$ and the factor $3(x_i-x_j)(y_k-1)$.
9. **Corollary 11.15.** The quotient $|w+\zeta_k|/|w|^2$ and the three farthest points.

**Old parts** (Sections 2–7, 11, 12). Read once more, and compared line by line with version 2.1 (md5 1b3e96fe8ac357b976d45b2a1213bb2e). The differences are the edits listed in `REVISIONS.md`. I found no contradiction to the new parts, no wrong number of a statement, and no reference to a removed statement.

## 3. Findings (all MINOR)

Each old text occurs exactly once in `main.tex`. `fixes.diff` contains all of them together.

### m1. Section 9.3, "The degree of 0" and "Perturbation": one step is not proved for the perturbed configuration

The proof that the ascending separatrices of $s^\pm$ in $\mathcal O$ start at $0$ uses $U(s^+)=U(s^-)$. The paragraph "Perturbation" repeats this argument for $A'$ ("As in the previous paragraph, this critical point has degree two"). For $A'$ the two values can be different, and then a separatrix of the lower saddle could, as far as this argument goes, start at the higher one. The following reason does not need the equality and works for $A'$ as well.

**m1**, line 1023. Old:

```latex
As $t\to-\infty$ it converges to a critical point in $\overline{\mathcal O}$ at which $U$ is larger than $U(s^+)=U(s^-)$, that is, to $0$.
```

New:

```latex
As $t\to-\infty$ it converges to a critical point in $\overline{\mathcal O}$. This point is neither $s^+$ nor $s^-$, because the descending separatrices of these two saddles lie on $J$; so it is $0$.
```

### m2. Section 8.2, end of the proof of Theorem 1.12(c), and Section 13

(i) "this number is smaller than 1 if and only if $c^2>3$" is false for $c^2<1$ (the number is negative) and has no meaning for $c=1$. (ii) Section 13 says "for spherical caps the bound $3\pi$ is exact". The paper proves only one direction: a critical point exists if the area is larger than $3\pi$. The other direction needs the short computation below; Theorem 1.12(b) gives it only up to $2\pi$.

**m2**, line 893. Old:

```latex
This vanishes at $x=2/(c^2-1)$, and this number is smaller than $1$ if and only if $c^2>3$, that is, $\Area(D)>3\pi$.
```

New:

```latex
If $c^2>3$, that is, $\Area(D)>3\pi$, then this vanishes at $x=2/(c^2-1)\in(0,1)$, and by symmetry $-2/(c^2-1)$ is a critical point of $v$. If $\Area(D)\le3\pi$, then $v$ has no critical point in $\DD$: the equation $2\partial_\zeta v(\zeta)=0$ is equivalent to $(1+c^2)\bar\zeta=(1-c^2)|\zeta|^2-2$, so $\zeta$ is real, and for $\zeta=-x$ it says that $(1-x)\bigl(2-(c^2-1)x\bigr)=0$, which has no solution with $|x|<1$ when $c^2\le3$.
```

### m3. Abstract and Section 1.1: "vertices" and "isthmuses" for flows that may have saddle connections

The skeleton is defined only for Morse–Smale configurations, and after Theorem 1.13 the paper says that it is not known whether the open sets of that theorem contain such configurations. So Theorem 1.13 gives local maxima of degree two and loop saddles, but not yet a map in $\mathcal T_N$ with a vertex of degree two or with an isthmus. The abstract and the introduction should be worded accordingly.

**m3a**, line 54. Old:

```latex
Vertices of degree exactly two occur for every $N\ge4$, and saddles whose two descending curves end at the same point, which give rise to isthmuses, for every $N\ge13$.
```

New:

```latex
With positive probability there are local maxima at which exactly two edges end, for every $N\ge4$, and saddles whose two descending curves end at the same point, for every $N\ge13$; when there are no saddle connections, such saddles correspond to the isthmuses of the skeleton.
```

**m3b**, line 77. Old:

```latex
Vertices of degree two occur for every $N\ge4$, and loop saddles, which lead to isthmuses, for every $N\ge13$ (Theorem~\ref{thm:small-degree}).
```

New:

```latex
Local maxima of degree two occur with positive probability for every $N\ge4$, and loop saddles, which correspond to isthmuses when there are no saddle connections, for every $N\ge13$ (Theorem~\ref{thm:small-degree}).
```

### m4. Sections 1.8 and 12: "they are rare"

The random samples have $N\le8$. So they say nothing about how rare loop saddles are for $N\ge13$.

**m4a**, line 316. Old:

```latex
by Theorem~\ref{thm:small-degree} loop saddles exist for $N\ge13$ and the other two phenomena for $N\ge4$, but they are rare.
```

New:

```latex
by Theorem~\ref{thm:small-degree} the last two phenomena exist for every $N\ge4$, and loop saddles exist for $N\ge13$, where we did not take random samples.
```

**m4b**, line 1519. Old:

```latex
local maxima of degree two and, for large $N$, loop saddles exist, but they are too rare to be seen in samples of this size.
```

New:

```latex
local maxima of degree two exist for every $N\ge4$, but they are too rare to be seen in samples of this size. (Loop saddles exist for $N\ge13$, where we did not take random samples.)
```

### m5. Section 1.5 and beginning of Section 10: the crossing direction changes twice

By Lemma 10.1 and the remark after it, the direction in which the flow crosses the great circle changes at the critical point $p$ and at the midpoint $-\frac12w_k$. Both introductions speak of one change.

**m5a**, line 250. Old:

```latex
It uses that the great circle through a critical point and a point of $A$ is crossed by the gradient curves in one direction only, except for one change that can be located.
```

New:

```latex
It uses that the gradient curves cross the great circle through a critical point and a point of $A$ in one direction only, except that the direction changes at the critical point and at one further point, which can be located.
```

**m5b**, line 1061. Old:

```latex
Its main point is that the great circle through a critical point and a point of $A$ is crossed by the flow in one direction only, except for one change that can be located.
```

New:

```latex
Its main point is that the flow crosses the great circle through a critical point and a point of $A$ in one direction only, except that the direction changes at the critical point and at one further point, which can be located.
```

### m6. Credit to the companion paper [Iva3]

Theorem 1.12(c) is [Iva3, Proposition 2.5(c)]. Lemma 8.2, the proof of Theorem 1.12(a), Lemma 8.3 and Proposition 8.4 follow [Iva3, Section 2] almost word for word. Section 1.7 lists all of Theorem 1.12 as new. (The new result is part (b), with Proposition 8.1.)

**m6a**, line 279. Old:

```latex
On the sphere the density is $4|\Phi'|^2(1+|\Phi|^2)^{-2}$, and by (c) a condition on the area is needed.
```

New:

```latex
On the sphere the density is $4|\Phi'|^2(1+|\Phi|^2)^{-2}$, and by (c), which is also in~\cite[Proposition~2.5(c)]{Iva3}, a condition on the area is needed. Part (a), Lemma~\ref{lem:comparison} and Proposition~\ref{prop:classical} are proved as in~\cite[Section~2]{Iva3}, with this density in place of $|\Phi'|^2$.
```

**m6b**, line 313. Old:

```latex
Theorems~\ref{thm:three}, \ref{thm:degree}, \ref{thm:sink} and~\ref{thm:small-degree}, Proposition~\ref{prop:ineq} and Theorem~\ref{thm:A}.
```

New:

```latex
Theorems~\ref{thm:three}, \ref{thm:degree}, \ref{thm:sink}(b) and~\ref{thm:small-degree}, Proposition~\ref{prop:ineq} and Theorem~\ref{thm:A}.
```

### m7. Section 1.7: a more general claim of Tyurin is not mentioned

[Tyu15], Section 3, second example: "it is not hard to see that for a generic polynomial of degree d we should get essentially the same picture", that is, two minima joined by $d$ separatrices. This is a claimed answer to Question 12.6 for every $N$. By Theorem 1.9(c),(d) it does not hold for a generic polynomial. The paper should say so in one sentence. The quotation from [Tyu23] is correct: it is the text of the published version; the arXiv version has "three vertices".

**m7**, line 299. Old:

```latex
He also writes that for a generic section of $\mathcal O(3)$ the skeleton is ``a 3-valent graph on the 2-sphere with two vertices and three edges'' \cite[Section~4, Example]{Tyu23}, that is, the theta graph. By Theorem~\ref{thm:small}(c) this is true exactly for those Morse--Smale configurations for which $U_A$ has two local maxima; the figure-eight occurs with positive probability as well.
```

New:

```latex
He also writes that for a generic polynomial of degree $N$ one should get ``essentially the same picture'' as for equally spaced points \cite[Section~3]{Tyu15}, and that for a generic section of $\mathcal O(3)$ the skeleton is ``a 3-valent graph on the 2-sphere with two vertices and three edges'' \cite[Section~4, Example]{Tyu23}, that is, the theta graph. By Theorem~\ref{thm:small}(c) the latter is true exactly for those Morse--Smale configurations for which $U_A$ has two local maxima; the figure-eight occurs with positive probability as well. For every $N\ge3$, skeletons with only one vertex occur with positive probability (Theorem~\ref{thm:families}(c),(d)).
```

### m8. Section 1.7: Newton flows

(i) Theorems A and B of [JJT91] characterise the graphs that are equivalent to a "Newton graph". That these are the graphs $G(f)$ is Theorem 1.1 there. (ii) The earlier paper of the same authors has the planar analogue of Theorem 1.10(b) and Remark 10.6: Example 3.1 says that the flow of a cubic polynomial with noncollinear zeros is structurally stable if and only if the triangle of the zeros has exactly one longest side. It should be cited.

**m8a**, line 301. Old:

```latex
Jongen, Jonker and Twilt~\cite[Theorems~A and~B]{JJT91} proved
```

New:

```latex
Jongen, Jonker and Twilt~\cite[Theorems~1.1, A and~B]{JJT91} proved
```

**m8b**, line 305. Old:

```latex
Hence the theorem of~\cite{JJT91} does not answer Question~12.6, and the results of this paper are not contained in it.
```

New:

```latex
Hence the theorem of~\cite{JJT91} does not answer Question~12.6, and the results of this paper are not contained in it. For three points there is a planar analogue of Theorem~\ref{thm:three}(b) and Remark~\ref{rem:isosceles}: if the zeros of a cubic polynomial $f$ do not lie on a line, then its Newton flow is structurally stable if and only if the triangle of the zeros has exactly one longest side~\cite[Example~3.1]{JJT88}.
```

**m8c**, line 1593. Old:

```latex
\bibitem[JJT91]{JJT91}
```

New:

```latex
\bibitem[JJT88]{JJT88}
H.~Th. Jongen, P. Jonker and F. Twilt, \emph{The continuous, desingularized Newton method for meromorphic functions}, Acta Appl. Math. \textbf{13} (1988), no.~1--2, 81--121.

\bibitem[JJT91]{JJT91}
```

### m9. Section 1.7: an earlier result of the same kind as Theorem 1.12(b)

P. S. Griffin, T. R. McConnell and G. Verchota (1993), Theorem 2.1 and the remark after it: for Brownian motion in a simply connected planar domain of finite area, killed at the boundary and conditioned to end at a boundary point $\beta$, the expected lifetime increases as the starting point moves along a hyperbolic geodesic away from $\beta$. The proof is an inequality for Taylor coefficients in the conformal coordinate. It is a different boundary value problem and does not imply Theorem 1.12, but it is the closest earlier result that I found. (It is even closer to the planar theorem [Iva3, Theorem 1.5].)

**m9a**, line 309. Old:

```latex
We have not found a statement on its critical points.
```

New:

```latex
We have not found a statement on its critical points. A result of the same kind is known for Brownian motion in a simply connected planar domain of finite area that is killed at the boundary and conditioned to end at a given boundary point: its expected lifetime is strictly monotone in the starting point along every hyperbolic geodesic that ends at this point~\cite[Theorem~2.1]{GMV93}; there, too, the proof is an inequality for Taylor coefficients.
```

**m9b**, line 1581. Old:

```latex
\bibitem[Hat02]{Hat02}
```

New:

```latex
\bibitem[GMV93]{GMV93}
P.~S. Griffin, T.~R. McConnell and G. Verchota, \emph{Conditioned Brownian motion in simply connected planar domains}, Ann. Inst. H. Poincar\'e Probab. Statist. \textbf{29} (1993), no.~2, 229--249.

\bibitem[Hat02]{Hat02}
```

### m10. Section 9.1: contradictory sentence

"do not meet $J_s$ and cross it transversally at $s$".

**m10**, line 957. Old:

```latex
the ascending separatrices of $s$ do not meet $J_s$ and cross it transversally at $s$; so one of them, $\sigma$, lies in $D$.
```

New:

```latex
the ascending separatrices of $s$ do not meet $J_s$, and together with $s$ they form a smooth curve that crosses $J_s$ transversally at $s$ (Lemma~\ref{lem:limits}(c)); so one of them, $\sigma$, lies in $D$.
```

### m11. Section 9.3: the letter $\mathcal O$ has two meanings

In Theorem 1.13(a) $\mathcal O$ is a set of configurations, in its proof a domain of the sphere (and in Section 1.7 $\mathcal O(N)$ is a line bundle). Write $\mathcal Q$ for the domain. With m1, the new sentence of m1 also gets $\overline{\mathcal Q}$; `fixes.diff` does this.

**m11a**, line 1023. Old:

```latex
So one of the components of $S^2\setminus J$, which we call $\mathcal O$, is contained in $\Sigma\cup D_+\cup D_-$.
```

New:

```latex
So one of the components of $S^2\setminus J$, which we call $\mathcal Q$, is contained in $\Sigma\cup D_+\cup D_-$.
```

**m11b**, line 1023. Old:

```latex
leads to the boundary of $\Sigma$, so it lies outside $\mathcal O$, and the part between $s^-$ and $s^+$, which contains $0$, lies in $\mathcal O$. So $0$ is the only critical point in $\mathcal O$, and $\mathcal O$ contains no zero of $F$. The domain $\mathcal O$ is invariant under the flow. Each of the saddles $s^\pm$ has exactly one ascending separatrix in $\mathcal O$.
```

New:

```latex
leads to the boundary of $\Sigma$, so it lies outside $\mathcal Q$, and the part between $s^-$ and $s^+$, which contains $0$, lies in $\mathcal Q$. So $0$ is the only critical point in $\mathcal Q$, and $\mathcal Q$ contains no zero of $F$. The domain $\mathcal Q$ is invariant under the flow. Each of the saddles $s^\pm$ has exactly one ascending separatrix in $\mathcal Q$.
```

**m11c**, line 1023. Old:

```latex
an ascending separatrix that starts at $0$ stays in $\mathcal O$ and converges to $s^+$ or $s^-$.
```

New:

```latex
an ascending separatrix that starts at $0$ stays in $\mathcal Q$ and converges to $s^+$ or $s^-$.
```

**m11d**, line 1025. Old:

```latex
They bound a domain close to $\mathcal O$ that contains
```

New:

```latex
They bound a domain close to $\mathcal Q$ that contains
```

**m11e**, line 1025. Old:

```latex
are removed from a neighbourhood of $\overline{\mathcal O}$.
```

New:

```latex
are removed from a neighbourhood of $\overline{\mathcal Q}$.
```

## 4. Optional additions (complete proofs; a second check is needed before use)

Both diffs apply after `fixes.diff`, each alone or both in this order. All combinations compile without warnings (43, 43 and 44 pages). No existing number changes.

**O1, `optional_1.diff`: $\alpha<3\pi$ in Question 13.4, and Theorem 1.12(c) with "if and only if".** At present the paper supports $\alpha<3\pi$ only by a numerical evaluation. New Remark 8.5 proves it. Let $\Phi(\zeta)=c\zeta-\varepsilon\zeta^3$ and let the sink be at $1$. If the second normal derivative $q$ of $v$ at the boundary point $-1$ is positive, then $V$ has a critical point in $D$, by the intermediate value theorem on the real axis. At $c=\sqrt3$, $\varepsilon=0$ (the cap of area $3\pi$) one has $q=0$, $\partial_\varepsilon\mathrm{Area}=0$ and $\partial_\varepsilon q=\frac{\sqrt3}4>0$. So for $c=\sqrt3-\frac\varepsilon2$ and small $\varepsilon>0$ the area is smaller than $3\pi$ and $q>0$. The numerical sentence in Section 13 is then not needed. The "if and only if" in (c) follows from m2.

**O2, `optional_2.diff`: for $N=4$ the configuration of Section 9.3 is Morse–Smale.** New Remark 9.1. For $\eta=0$ all critical points can be computed exactly: $0$, the real zero $x_0$ of $x^3-3x+2\sqrt3$, and $t^\pm$ with $|t^\pm|^2=\frac{3+\sqrt6}{1+\sqrt6}$, $\Re t^\pm=|t^\pm|^2/\sqrt2$. The value of $U$ at $t^\pm$ is smaller than $U(0)$, so for small $\eta$ there is no saddle connection. Hence $\mathcal T_4$ contains a map with a vertex of degree two, and zero graphs with parallel edges occur for Morse–Smale configurations. This answers, for $N=4$ and part (a), the question that the paper leaves open after Theorem 1.13. A stronger statement is in another target, see Section 8; if that is used, O2 is not needed.

## 5. History and references

Checked at the source:

- [NSV07], Section 12.4: the quotation with Questions 12.5 and 12.6 (arXiv version 3, pages 50–51). [HPZ21]: the quotation in Section 1.1, Proposition 1, Theorem 4.
- [JJT91]: full text. "Connected plane graph of order greater than two", loops and multiple edges allowed, and the inequalities for all cycles are as in the paper; see m8.
- [Tyu15], Section 3; [Tyu23], Section 4, published text; [Tyu25], the case $N=3$; see m7.
- [DJYZ26]: abstract; the hypotheses (closure in an open hemisphere, $\mu_2>2$) are reproduced correctly. [SSH06]: abstract; the sentence on the stereographic projection is correct.
- [Pom92]: Theorem 1.3, Corollary 1.4 (Koebe) and Theorem 2.6 (Carathéodory), confirmed by independent texts that quote the book. `STATUS.md` lists this as open.
- [Iva3], md5 73f2d6017759727cc1a5d3f179ec8906: Theorems 1.4–1.7, Remark 2.7 and Section 3.4 have the content for which they are cited. [Iva1], Theorem B: as cited.
- Bibliographic data of [Boc04], [CFL03], [CGS18], [HPZ21], [JJT91], [KhN06], [KiN00], [LSL15], [NSV07], [Pei62], [SSH06], [Sun15], [Tyu23], [Tyu25] agree with Crossref, those of the preprints with arXiv. Every entry is cited, and every citation has an entry.

Search for missed earlier work on Theorems 1.10–1.13 and Proposition 8.1 (narrow escape and Neumann functions, conditioned Brownian motion, Newton flows, vortices on the sphere, Question 12.6): the items in m7–m9, nothing that contains a new theorem of the paper.

## 6. Form

- Author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili"; the creator and producer entries of the PDF are empty.
- The disclosure sentence occurs exactly once, in the unnumbered subsection Acknowledgments. There are no other names of companies, products or assistants, no e-mail addresses, and no internal vocabulary.
- Build of a copy: 42 pages, no warnings, no undefined or multiple labels, no overfull or underfull boxes.
- `STATUS.md` and `REVISIONS.md` agree with the file: page number, md5, list of new statements, table of old and new numbers.

## 7. Numerical tests

Own programs in `code_audit2_v3/`, floating point unless stated otherwise; evidence only.

| File | Result |
|---|---|
| `sink_inequality.py` | 60 random $\psi$: (8.3), (8.4) with error at most $2\cdot10^{-14}$; (8.5) holds in all cases. Caps: critical points exactly for area larger than $3\pi$. Example of Section 13: $\Phi$ is injective, area $2.96378\pi$, and the left side of (8.2) divided by the right side is $1+1.589\cdot10^{-5}$, by two different methods. So the sentence in Section 13 is correct, but the margin is small. |
| `three_points.py` | 240 random triples (54 with two maxima) and 48 triples on a great circle: ends of all separatrices, saddles in $\mathcal T$ or on $C$, number of saddles in each lune, maxima in $\Lambda_1$: no deviation. Lemma 10.1 at 2000 points. The example of Remark 10.6 for nine pairs $(\varepsilon,\alpha)$. Theorem 1.11 for random configurations with $N=4,\dots,7$. |
| `small_degree.py` | Theorem 1.13(a), $N=4,5,6,7,9$: maximum of degree two, both saddles with the same pair of zeros, complete list of critical points. Theorem 1.13(b), $N=13,\dots,22$: invariant circle, second derivatives as in the paper; $N=13$ with 40 digits: for a perturbation of size $10^{-15}$ both descending separatrices end at the point close to $1$. |
| `below_three_pi.py`, `four_points.py` | O1 and O2. |

Remark on Theorem 1.13(b), no change needed. Deviations from the invariant circle are amplified along a half-circle by a factor of at least about $10^{11}$ for $N=13$ and $10^{32}$ for $N=14$. So the open set exists, but it is extremely small. For a perturbation of size $10^{-6}$, and in computations with double precision, the separatrices leave the circle before they reach the point $1$; this is no contradiction to the theorem.

## 8. Context: sentences that another target makes outdated (not findings)

`targets/skeleton-sphere-general/AUDIT.md` (recorded 03:34 PT; I read it after my own check) states as checked twice: for every $N\ge4$ some map in $\mathcal T_N$ has a vertex of degree two and its zero graph has a double edge; for all large $N$ some map in $\mathcal T_N$ has an isthmus. The present text is not wrong, but these passages can be made stronger if the results are added with proofs or cited: the two sentences after Theorem 1.13 ("We do not know whether …", "If almost every configuration …"); the sentence "so if almost every configuration is Morse–Smale, then $G_A$ is not always simple" in Section 13; and the text after Question 13.2. `STATUS.md` still says that the second check of the supplements S1–S3 is running; according to the same file it is finished (VALID, 03:29 PT).

## 9. Files

I wrote only this report and the files below, and I used no git command that writes.

| File | md5 |
|---|---|
| `code_audit2_v3/fixes.diff` | 12ee2e30a7b2611238fec26b8d677ade |
| `code_audit2_v3/optional_1.diff` | 3df2be3e1347bb1e07526090cd8e68ec |
| `code_audit2_v3/optional_2.diff` | 4781c87961eb3ca0e806e4489e5575ad |
| `code_audit2_v3/flow.py` | 7d03dd2c9af554246b77eb8cc4631be1 |
| `code_audit2_v3/sink_inequality.py` | 32d5120bf74f41d8dba11bfe264979c0 |
| `code_audit2_v3/sink_inequality.txt` | bf6b3266cac2e6f1a82fcd9a02a45ce6 |
| `code_audit2_v3/three_points.py` | 5e76efa0c690eb2affec286b2c4a0c36 |
| `code_audit2_v3/three_points.txt` | fee659d3758f88e31366e5573128e2e5 |
| `code_audit2_v3/small_degree.py` | 5399bf0fdd50a2eda90f41b2c03d017e |
| `code_audit2_v3/small_degree.txt` | 77c8f3ce1ce548bb04880436ea656387 |
| `code_audit2_v3/below_three_pi.py` | 1f6ba9aa12729a1ba378e346a56a9122 |
| `code_audit2_v3/below_three_pi.txt` | f31308717296ef1a71d27981d46d6f57 |
| `code_audit2_v3/four_points.py` | 279f1cef829d0974c3cc41be9d959e96 |
| `code_audit2_v3/four_points.txt` | 54e18918ca1ca3a218a1ce07043b67a0 |
