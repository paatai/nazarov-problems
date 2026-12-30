Curated by Paata Ivanisvili

# Revisions of paper/cauchy-combs

- Version 1, 30 December 2026, 05:33 PT: first complete version, written directly for all finite positive measures. No earlier version was published. Changes against the target texts: one compactness lemma for both existence proofs; the rules (C1) to (C6) for the lines of a measure are proved once, for arbitrary measures, and this gives the criterion (Theorem 1.7) and a part of Theorem 1.4.
- Version 1.1, 30 December 2026, 06:49 PT: the fixes of two independent paper audits (`AUDIT_paper_1.md` = P1, `AUDIT_paper_2.md` = P2; both ACCEPT WITH FIXES, no fatal and no major issue). 25 replacements. No statement changed except for the clause on the zeros of l in Proposition 12.1 and the letter in (3.3); no number of a section, statement or equation changed.

## The replacements of version 1.1, exact texts

1. **abstract** (P1 m2)
   - old: `We characterize the combs that occur by rules for sets that do not cross and by one condition at almost every line that does not end at an atom. For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg.`
   - new: `The combs satisfy rules for sets that do not cross and one condition at almost every line that does not end at an atom, and every such comb without atoms occurs. For measures on a line the combs are the comb-like domains of Melnikov, Poltoratski and Volberg, and the condition extends the one that they found for rectifiable domains.`
2. **Proposition 1.8(c)** (P1 c9)
   - old: `For an atom $x_j$ the integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`
   - new: `Let $x_j$ be an atom. The integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`
3. **1.7, Example (7)** (P1 m1)
   - old: `every measurable way to pair the points of a circle without crossings is realized almost everywhere by the outside of a compact connected set.`
   - new: `every measurable way to pair the points of a circle that preserves length and has no crossings is realized almost everywhere by the outside of a compact connected set.`
4. **1.7, Example (10)** (P1 m4)
   - old: `They have lines, by the symmetry $z\mapsto\overline z$; here $A=\Sm$, and the conditions (iii) and (iv) are empty.`
   - new: `They have lines: a primitive $U+iV$ of $F$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>h(v)\}$, the inverse map together with its reflection $z\mapsto\overline z$ is a system of lines (compare Section~\ref{s:line}), and $h=-\infty$ almost everywhere, because almost every line ends on the support. So $A=\Sm$, and the conditions (iii) and (iv) are empty.`
5. **1.9, combs** (P1 c11)
   - old: `The folded comb was suggested by an anonymous reader of an earlier version of \cite{N054}.`
   - new: `The folded comb was suggested in a review of an earlier version of \cite{N054} within the same project.`
6. **1.9, weldings** (P1 m5)
   - old: `and the complement of the image can be any full continuum.`
   - new: `and the complement of the image can contain an arbitrary full continuum \cite[Theorem~1.3]{Glue}.`
7. **1.10, (Q4)** (P2 I-2)
   - old: `This follows from a structure theorem of Tolsa \cite[Theorem~1.3]{To}, see also \cite[Theorem~2]{S},`
   - new: `At $\nu$-almost every point $x$ without mass $C(\nu)$ exists, so $\sup_{\eps>0}\bigl|\int_{|x-w|>\eps}\frac{d\nu(w)}{x-w}\bigr|<\infty$, and the claim follows from a structure theorem of Tolsa \cite[Theorem~1.1]{To}, see also \cite[Theorem~2]{S},`
8. **proof of Lemma 1.12** (P2 I-7c)
   - old: `The measures $\nu_\rho(A)=\rho^{-1}\nu(x+\rho A)$ converge`
   - new: `The measures $\nu_\rho(E)=\rho^{-1}\nu(x+\rho E)$ converge`
9. **proof of Lemma 1.12** (P1 c1)
   - old: `converges in $L^1(B(0,K))$ to $\pm\pi g(x)n$ on the two sides of $\R l$,`
   - new: `converges in $L^1(B(0,K))$ to $\pi g(x)n$ on the two sides of $\R l$,`
10. **proof of Lemma 3.1** (P2 I-7a)
   - old: `Let $A_i$ be the set of all $v\in\Sm_1$ with $C_u(v)=C^i$ up to a null set. The sets $A_i$ cover almost all of $\{H<u\}$. For almost every $w\in C^i$ we have $C_u(w)=C^i$, so $C^i\subset A_i$ up to a null set. Conversely $J(v,w)<u$ for almost all $(v,w)\in A_i\times C^i$. So for almost every $w\in C^i$ almost all of $A_i$ lies in $C_u(w)$, which is $C^i$. Hence $A_i=C^i$ up to a null set,`
   - new: `Let $V_i$ be the set of all $v\in\Sm_1$ with $C_u(v)=C^i$ up to a null set. The sets $V_i$ cover almost all of $\{H<u\}$. For almost every $w\in C^i$ we have $C_u(w)=C^i$, so $C^i\subset V_i$ up to a null set. Conversely $J(v,w)<u$ for almost all $(v,w)\in V_i\times C^i$. So for almost every $w\in C^i$ almost all of $V_i$ lies in $C_u(w)$, which is $C^i$. Hence $V_i=C^i$ up to a null set,`
11. **Lemma 3.4, (3.3)** (P1 c2 = P2 I-7b)
   - old: `\iint_{A}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(A)}\varphi\,dA\qquad\text{for measurable $A\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`
   - new: `\iint_{S}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(S)}\varphi\,dA\qquad\text{for measurable $S\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`
12. **proof of Lemma 3.9** (P1 c3 = P2 I-4)
   - old: `We consider levels $u$ for which $\{U=u\}$ has area $0$, Proposition`
   - new: `We consider levels $u$ for which $\{U=u\}$ has area $0$, $\{H=u\}$ has length $0$, Proposition`
13. **Proposition 4.4(iii)** (P1 c4)
   - old: `By (i) and (ii) $a(v)$ is unique; so the map $a$ is measurable.`
   - new: `By (i) and (ii) $a(v)$ is unique. So the graph of $a$ is a measurable set, and $a$ is measurable.`
14. **6.2, choice of delta** (P2 opt. 2)
   - old: `We choose $\delta$ such that $(N+1)\delta'\le\frac{\eps a}{100}$.`
   - new: `We choose $\delta\le\frac1{10}$ such that $(N+1)\delta'\le\frac{\eps a}{100}$.`
15. **Lemma 6.3, (T0)** (P1 c5)
   - old: `By \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`
   - new: `Since $V'\cap A=\varnothing$, by \eqref{eq:atomsets} the part of $V'$ in the sets $\{e_n=x_j\}$, $j\le j_k$, has a measure that tends to $0$. So by \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`
16. **7.1** (P1 c6)
   - old: `are at most the integral of $|F\cdot\mathbf n|$, where $F\cdot\mathbf n$ is the component of $\nabla U$ in the direction normal to the segments.`
   - new: `are at most the integral of $|\nabla U\cdot\mathbf n|$, where $\mathbf n$ is the unit normal of the segments.`
17. **8.2** (P1 m3)
   - old: `consists of $2N$ points $q_1,\dots,q_{2N}$ of $\Sm$ in the positive order, an involution`
   - new: `consists of $2N$ points $0\le q_1<\dots<q_{2N}<2\pi m$ of $\Sm=\R/2\pi m\Z$, an involution`
18. **9.2** (P1 c7 = P2 I-5)
   - old: `By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.`
   - new: `By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself up to a null set.`
19. **9.4, end of the proof of Theorem 1.5(b)** (P2 I-3)
   - old: `So \eqref{eq:Crho} holds for $\nu$-almost every $x$ without mass.`
   - new: `So \eqref{eq:Crho} holds for $\nu$-almost every $x$ without mass. At an atom it holds, too, because $\rho\,C_\rho(x)\to0$ as $\rho\to0$ for every $x\in\C$, by dominated convergence.`
20. **10.1, proof of Corollary 1.9** (P2 I-1)
   - old: `By (E1), (E2) and (E3) $Z$ is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies`
   - new: `By Proposition~\ref{prop:lines0}(b) $Z$ is bounded on $\{B<u<u_1\}$ for every $u_1$, so by (E1), (E2) and (E3) it is locally in $W^{1,2}$ on $\{u>B\}$ and satisfies`
21. **12.2** (P2 opt. 3)
   - old: `Then (T) holds, because $J(v,w)=H(v)$ for $w$ near $v$.`
   - new: `The finite combs of Section~\ref{ss:finite} are finite in this sense. Then (T) holds, because $J(v,w)=H(v)$ for $w$ near $v$.`
22. **Proposition 12.1** (P1 c8 = P2 I-6)
   - old: `The numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`
   - new: `If the zeros of the lengths $l$ on the atoms are fixed, the numbers $\beta_1,\dots,\beta_n$ in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`
23. **12.3, (C3)** (P2 opt. 5)
   - old: `(C3) holds because the components are disjoint intervals.`
   - new: `(C3) holds because the components are disjoint intervals and the pairs in one component are nested.`
24. **references, [Arc]** (P1 c10a)
   - old: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2, 2026.`
   - new: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2.1, 2026.`
25. **references, [Glue]** (P1 c10b)
   - old: `gluing data, hidden continua and typical solutions}, companion preprint, 2026.`
   - new: `gluing data, hidden continua and typical solutions}, companion preprint, version~1.1, 2026.`
