Curated by Paata Ivanisvili

# REVISIONS: paper/cauchy-planar-flat-surfaces

## Dated notes (31 December 2026, 00:07 PT); the version number stays 1.0

Base: `main.tex` md5 4c799aa8a90cb043bebbae57d1cc0cd2. New `main.tex`: md5 2c505ed8818be2f5af2be570b3312522, 51 pages. 3 replacements; each old text occurs exactly once; no number has changed. Reason: `STATUS.md`.

**N1.** Section 1.4, What is not given.
OLD:
```latex
We do not decide which surfaces with ends have an embedding with \eqref{eq:balance}.
```
NEW:
```latex
We do not decide which surfaces with ends have an embedding with \eqref{eq:balance}. (\emph{Note added on 31 December 2026.} If all ends are isolated, with the branch constant near them, there is a criterion now: see the third paper \cite{III}, and for several components also Theorem~4(g) of the problem sheet \cite{N054}. In general no Borel condition on the surface and the branch decides it, Theorem~3(a) of \cite{N054}.)
```

**N2.** Section 13, last paragraph.
OLD:
```latex
and we do not know which surfaces with ends have a balanced embedding.
```
NEW:
```latex
and we do not know which surfaces with ends have a balanced embedding. (See the note added in Section~\ref{ss:scope}.)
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

## Version 1.0 (30 December 2026, 18:30 PT): both paper audits merged, FINAL

Base: version 0.9, `main.tex` md5 4ddee485b9c42e20d076bf1998c74278 (50 pages), the text that both auditors read. New `main.tex`: md5 4c799aa8a90cb043bebbae57d1cc0cd2, 51 pages. 45 replacements; each old text occurs exactly once. No number of a theorem, lemma, remark, equation or section has changed (all 178 labels compared), and the list of references is the same. "Audit 1" is `AUDIT_paper_1.md`, "audit 2" is `AUDIT_paper_2.md`. Reasons, and the items that were not applied: `STATUS.md`.

**1.** abstract (cosmetic; audit 2, issue 17).
OLD:
```latex
and if it is mapped into the sphere by a map that is conformal and injective in a weak sense.
```
NEW:
```latex
and if it is mapped into the sphere, with the end at $\infty$, by a map that is conformal and injective in a weak sense.
```

**2.** Section 1.1 (minor; audit 1, issue 1; audit 2, issue 13).
OLD:
```latex
write Jaye and Nazarov \cite[Section~1.2]{JN}, and for complex measures without atoms
```
NEW:
```latex
write Jaye and Nazarov about the non-negative solutions \cite[Section~1.2]{JN}, and for complex measures without atoms
```

**3.** Section 1.1, With atoms (new sentence, asked for by the coordinator; Theorem C2).
OLD:
```latex
and we do not decide which surfaces with ends have an embedding that satisfies it.
```
NEW:
```latex
and we do not decide which surfaces with ends have an embedding that satisfies it. In fact no Borel condition on the surface and the branch, in the topology of the convergence in measure, decides whether there is such an embedding; this will be shown in a separate paper.
```

**4.** Section 1.4 (minor; audit 2 of Paper II, remark for Paper I).
OLD:
```latex
and by \cite[Theorem~1.3]{II} this is so for typical solutions.
```
NEW:
```latex
and by \cite[Theorem~1.3]{II} this is so for typical solutions without atoms and for typical solutions off their atoms.
```

**5.** Section 1.4, Tests (minor; audit 1, issue 8; audit 2, issue 9).
OLD:
```latex
The solutions with a rational square on three disjoint arcs belong to
```
NEW:
```latex
Those of them that live on three disjoint arcs belong to
```

**6.** Section 1.5 (minor; audit 2, issue 12; audit 1, issue 14).
OLD:
```latex
So $Z_\phi^{-2}$, which is the square of the function in \eqref{eq:dictionary}, has an approximate limit at $Z(b)$, while the function itself has none.
```
NEW:
```latex
So $Z_\phi^{-2}$, which is the square of the function in \eqref{eq:dictionary}, is close to a constant near $Z(b)$ on every small scale, after a normalization that varies slowly with the scale, while the function itself takes two opposite values.
```

**7.** Section 1.5 (minor; audit 2, issue 12; audit 1, issue 14).
OLD:
```latex
By a criterion from \cite{At}, in which nothing is assumed about the measure, $C(\nu)=0$ at almost every jump.
```
NEW:
```latex
A blow-up then shows that $C_r\nu$ is small in comparison with $|\nu|(B(\cdot,r))/r$ at almost every jump, and with the structure theorem of \cite{S} and the theorem of \cite{Z} we get $C(\nu)=0$ there.
```

**8.** Section 1.6 (cosmetic; audit 1, issue 15; audit 2, issue 14).
OLD:
```latex
the present approach is different, and it does not use the potential.
```
NEW:
```latex
the present approach is different, and it does not use the potential. Gluing data and typical positive solutions are studied in \cite{Glue}.
```

**9.** Section 2.2, after Definition 2.1 (minor; audit 1, issue 2).
OLD:
```latex
Condition (S4) cannot be omitted without a replacement: there are connected spaces with (S1), (S2) and (P) that have no embedding \cite[Example~6.4]{II}.
```
NEW:
```latex
The conditions (S3) and (S4) cannot both be omitted: there are connected spaces with (S1), (S2) and (P) that have no embedding \cite[Example~6.4]{II}; in this example (S4) and the last part of (S3) are violated.
```

**10.** Lemma 2.8(b) (minor; audit 1, issue 3).
OLD:
```latex
For almost every $x$ and all $l,\om$ the sets $T$ in \textup{(S)} can be chosen for small $r$ such that $W=\{\phi_s\psi_tx:|s|<l,t\in T\}$ and $\iota W$ are disjoint.
```
NEW:
```latex
For almost every $x$, all $l,\om>0$ and all small $r$ one can remove from the set $T$ in \textup{(S)} a set of measure $\le\om r$ such that afterwards $W=\{\phi_s\psi_tx:|s|<l,t\in T\}$ and $\iota W$ are disjoint.
```

**11.** proof of Proposition 3.1, Setting (minor; audit 1, issue 3).
OLD:
```latex
Let $T,\Sigma$ be the corresponding sets, $T$ as in Lemma~\ref{lem:halfturn}(b).
```
NEW:
```latex
Let $T,\Sigma$ be the corresponding sets. Until the end of Step~4 we remove from $T$ a set of measure $o(r)$ as in Lemma~\ref{lem:halfturn}(b).
```

**12.** proof of Proposition 3.1, Setting (minor; audit 1, issue 3).
OLD:
```latex
preserve the measure and satisfy $|\Theta_r(s,t)-(s,t)|\le2N\om(r)$.
```
NEW:
```latex
preserve the measure and satisfy $|\Theta_r(s,t)-(s,t)|\le2N\om(r)$; the points that $\Theta_r$ maps to the part removed from $T$ form a set of measure $o(1)$, too.
```

**13.** proof of Proposition 3.1, Step 2 (cosmetic; audit 2, issue 11).
OLD:
```latex
the vector product with the point is the complex structure of the unit sphere.
```
NEW:
```latex
for a suitable identification of $\Sph$ with the unit sphere the vector product with the point is the complex structure.
```

**14.** proof of Proposition 3.1, end of Step 4 (minor; audit 1, issue 3).
OLD:
```latex
since $\widetilde R_r(\tU_r)$ is contained in $R_r(\{rt\in T\})$ up to a set of measure $o(r^2)$.
```
NEW:
```latex
since $\widetilde R_r(\tU_r)$ is contained in $R_r(\{rt\in T\})$ up to a set of measure $o(r^2)$. The points of $U_r$ with $rt$ in the part that was removed from $T$ are treated like those of $V'$; so (b) and (c) hold for the original set $T$, too.
```

**15.** proof of Proposition 3.2(a) (minor; audit 1, issue 3).
OLD:
```latex
here we choose the sets $T$ inside of the sets $T_x$ and $T_y\cap(-T_{\iota y})$ of \eqref{eq:separation}.
```
NEW:
```latex
here we choose the sets $T$, after the removal of sets of measure $o(r)$, inside of the sets $T_x$ and $T_y\cap(-T_{\iota y})$ of \eqref{eq:separation} and as in Lemma~\ref{lem:halfturn}(b).
```

**16.** proof of Lemma 6.1 (cosmetic; audit 1, issue 15; audit 2, issue 14).
OLD:
```latex
agree off $O$ up to a polar set. Their difference
```
NEW:
```latex
agree off $O$ up to a polar set, see \cite[Chapter~4]{Ran}. Their difference
```

**17.** proof of Lemma 6.4(c) (minor; audit 2, issue 6; audit 1, issue 4).
OLD:
```latex
By (a) the total variations of all measures are at most $\|\nu\|+2\sum_j|m_j|$. Since $\sum_j\rho_j<\infty$, the length of $c_l\cap\bigcup_{j>N}B_j$ and $|\nu|(\Om\cap\bigcup_{j>N}B_j)$ tend to $0$ as $N\to\infty$; so the measures converge in total variation, and we get the formula for $\Om$.
```
NEW:
```latex
We may assume that $r_*\le1$; so by (a) the total variations of all measures are at most $\|\nu\|+2\sum_j|m_j|$. Let $\Om^N=\C\setminus\bigcup_{j\le N}B_j$. By (b) the discs $B_l$, $l>N$, do not meet $c_1,\dots,c_N$. So the measure that belongs to $B_1,\dots,B_N$ differs from $\nu^\Om$ in total variation by at most $|\nu|(\Om^N\setminus\Om)+2\sum_{j>N}|m_j|$. This tends to $0$ as $N\to\infty$, and we get the formula for $\Om$.
```

**18.** Section 7.5, before Proposition 7.2 (minor; audit 1, issue 5).
OLD:
```latex
the measure $dv$ and the flux of the lines at their starting points differ by at most $2\pi\|\nu_n^\Om-\nu^\Om\|$.
```
NEW:
```latex
the measure $dv$ and the flux of the lines at their starting points differ by at most $2\pi\|\nu_n^\Om-\nu^\Om\|$. So for a subsequence the density of the flux with respect to $dv$ tends to $1$ in measure on $V$, and in the limits below the flux can be replaced by $dv$.
```

**19.** proof of Proposition 7.2, the maps T_n (optional; audit 2, optional item 3).
OLD:
```latex
Hence $T$ maps $dv$ to the measure of $V^-$.
```
NEW:
```latex
Hence $T$ maps $dv$ to the measure of $V^-$. For almost every $v$ there is a $k$ such that $v$ is $k$-good for infinitely many $n$; then $T(v)$ lies in the compact set $K(k)$, and so $T$ has values in $V^-$.
```

**20.** Section 8.2 (cosmetic; audit 1, issue 9).
OLD:
```latex
equal to $-F^\pm(x)\tau_x\ell$ with $b=-\Im(F^\pm(x)\tau_x)\ell+o(r)$, where $|\ell|$ is the distance of the points;
```
NEW:
```latex
equal to $-F^\pm(x)\tau_x\ell$ with $b=-\Im(F^\pm(x)\tau_x)\ell+O(\om'r)$, where $|\ell|$ is the length of the part of $K^n$ between the points;
```

**21.** proof of Lemma 9.1 (minor; audit 1, issue 5).
OLD:
```latex
The measure of $\{\zeta_n\in A_{j,n}\}$ is $\int_{A_{j,n}}|F_n^\Om|^2dA+o(1)\to\int_{A_j}|F^\Om|^2dA$, and by \eqref{eq:isomorphism} this is the measure of $\{\zeta\in A_j\}$. So the part of $\{\zeta_n\in A_{j,n}\}$ on the lines that do not stay in $A_{j',n}$ has a measure whose upper limit is at most the integral of $1-\alpha_{j'}(v)$ over $\{(s,v):\zeta(s,v)\in A_j\}$; this tends to $0$ as $j'\to\infty$.
```
NEW:
```latex
For the measure $|F_n^\Om|^2dA$ the set $A_{j,n}$ has the measure $\int_{A_{j,n}}|F_n^\Om|^2dA\to\int_{A_j}|F^\Om|^2dA$, and by \eqref{eq:isomorphism} this is the measure of $\{\zeta\in A_j\}$. So the points of $A_{j,n}$ that do not lie on lines which start at points of $V$ and stay in $A_{j',n}$ have a measure whose upper limit is at most the integral of $1-\alpha_{j'}(v)$ over $\{(s,v):\zeta(s,v)\in A_j\}$; this tends to $0$ as $j'\to\infty$, and it also gives the $o(1)$ above.
```

**22.** proof of Lemma 9.4, the strip (cosmetic; audit 1, issue 10).
OLD:
```latex
$|(-2r,2r)\setminus T_n^*|\le\om_1r$. We choose $t_-,t_+\in T_n^*$ with $r<|t_\pm|<(1+2\om_1)r$, $t_-<0<t_+$.
```
NEW:
```latex
$|(-2r,2r)\setminus T_n^*|\le\frac13\om_1r$. We choose $t_-,t_+\in T_n^*$ with $(1+\frac12\om_1)r<|t_\pm|<(1+2\om_1)r$, $t_-<0<t_+$.
```

**23.** proof of Lemma 9.4 (ii) (optional; audit 2, optional item 1).
OLD:
```latex
We may assume that the strip above has been constructed for $3r$ instead of $r$.
```
NEW:
```latex
We may assume that the strip above has been constructed for $3r$ instead of $r$, with indices $n$ that belong to $3r$.
```

**24.** Section 9.5 (minor; audit 1, issue 6; audit 2, optional item 2).
OLD:
```latex
By the theorem of Ambrose and Kakutani \cite{AK} we can choose, measurably, on almost every orbit of $\phi$ a sequence of points of this kind that divides the orbit into bounded intervals.
```
NEW:
```latex
We can choose, measurably, on almost every orbit of $\phi$ a sequence of points that divides the orbit into bounded intervals, and after a shift of all these points by a suitable time almost all of them are points of this kind. For a finite measure the first statement is the theorem of Ambrose and Kakutani \cite{AK}. In general let $\rho>0$ be a function in $L^1(M)$ that is continuous along the orbits. On the set where $\int_0^\infty\rho(\phi_sx)\,ds=\int_{-\infty}^0\rho(\phi_sx)\,ds=\infty$ we use the theorem for the measure $\rho\mu$ and for the flow with the same orbits and the time element $\rho\,ds$, which preserves $\rho\mu$. On every other orbit one of these integrals is a finite, strictly monotone function of the point $x$; so it singles out one point of the orbit, and we take the points at integer distances from it.
```

**25.** Section 9.7, begin (minor; audit 2, issue 1).
OLD:
```latex
\emph{\textup{(S1)}.} We use Lemma~\ref{lem:crossconv}(b) for
```
NEW:
```latex
The conclusions of Lemma~\ref{lem:crossconv} do not refer to the sets $T$ and $\Sigma$. We now pass once and for all to a subsequence for which this lemma, with the two applications of part (b) below, holds, and for every typical $x_0$ we construct $T$ and $\Sigma$ again as in Section~\ref{ss:flat} with indices $n$ from this subsequence. (S2) and the first part of (S3) hold for the new sets by the same proof, and (S4) does not depend on them.

\emph{\textup{(S1)}.} We use Lemma~\ref{lem:crossconv}(b) for
```

**26.** Section 10, introduction (cosmetic; audit 1, issue 16).
OLD:
```latex
If $\nu$ has no atoms, only Section~\ref{ss:conditionN} is needed. Let
```
NEW:
```latex
If $\nu$ has no atoms, only Section~\ref{ss:conditionN} is needed. In this section $A_j$ denotes the ends, not the sets $\{W_j>c_j^*\}$ of Section~\ref{s:limits}; in Section~\ref{ss:lemma9} $A_j$ has the old meaning again. Let
```

**27.** proof of Proposition 10.2, loops in S_n (minor; audit 2, issue 2; audit 1, issue 7).
OLD:
```latex
because by (D1) and the theorem of Poincar\'e and Bendixson an orbit that stays in $B$ on the sheet $1$ tends to $x_j$.
```
NEW:
```latex
because by (D1) and the theorem of Poincar\'e and Bendixson almost every orbit that stays in $B$ on the sheet $1$ tends to $x_j$ or to another atom of $\nu_n$ in $B$, and the latter orbits have a flux $\le2\pi|\nu_n|(B\setminus\{x_j\})$. Here and below these atoms are counted as charges, and an orbit that tends to such an atom is said to meet it.
```

**28.** proof of Proposition 10.2, the claim (minor; audit 1, issue 7).
OLD:
```latex
does not meet $\gamma^n$, and all curves in $\mathcal L$ cross it exactly once.}
```
NEW:
```latex
does not meet $\gamma^n$, and all other curves in $\mathcal L$ cross it exactly once.}
```

**29.** proof of the claim (minor; audit 2, issue 3).
OLD:
```latex
let $k_s(t)$ lie on a curve $e'$ that comes from $c$ in $B$, $k_s(t)=e'(s')$. The pieces
```
NEW:
```latex
let $k_s(t)=e'(s')$ with $e'\in\mathcal L$, or let $k_s(t)$ be the first point of $k_s$ on $c$ and suppose that an orbit of $\phi^n$ enters $B$ there; in the second case let $e'$ be this point and $s'=0$. As $e'\in\mathcal L$ divides $B^\circ\setminus(e\cup\{x_j\})$ into two parts and $k_s$ crosses it in one direction only, the following closed curve is simple. The pieces
```

**30.** proof of the claim (minor; audit 2, issue 3).
OLD:
```latex
So $s'>0$. Hence $k_s$ does not come to a point of $c$ at which an orbit of $\phi^n$ enters $B$.
```
NEW:
```latex
So the second case is impossible, that is, $k_s$ does not come to a point of $c$ at which an orbit of $\phi^n$ enters $B$.
```

**31.** proof of the claim, end (minor; audit 1, issue 7).
OLD:
```latex
Every curve in $\mathcal L$ runs from $c$ to $x_j$; so it crosses the closed curve,
```
NEW:
```latex
Every other curve in $\mathcal L$ runs from $c$ to $x_j$; so it crosses the closed curve,
```

**32.** points of M on the curves in L (minor; audit 2, issue 4; audit 1, issue 7).
OLD:
```latex
are close to the orbit of $x$ in the times $|a|\le2K$. So for large $n$
```
NEW:
```latex
are close to the orbit of $x$ in the times $|a|\le2K$, and most of them do not meet $\gamma^n$ near $c$, because $|\nu|(c)=0$ and $\nu_n\to\nu$. So for large $n$
```

**33.** points of M on the curves in L (minor; audit 2, issue 4; audit 1, issue 7).
OLD:
```latex
has entered $B$ through $c$ between $C_1$ and $K+1$ units of time ago, is on the sheet $1$ and over $B$ since then, and satisfies
```
NEW:
```latex
has entered $B$ on the sheet $1$ through $c$ between $C_1$ and $K+1$ units of time ago, and satisfies
```

**34.** points of M on the curves in L (minor; audit 2, issue 4).
OLD:
```latex
Hence every orbit piece of $\phi^n$ that begins at its entrance into $B$ contains points of $G_n$ of a total length $\le2$. As the pieces of this kind that do not belong to $\mathcal L$ have a flux $\le C\mathfrak d$,
```
NEW:
```latex
Hence every orbit piece of $\phi^n$ of the length $K+1$ that begins at an entrance into $B$ on the sheet $1$ contains points of $G_n$ of a total length $\le2$. As the pieces of this kind that do not begin on curves in $\mathcal L$ have a flux $\le C\mathfrak d$,
```

**35.** loops in M (minor; audit 1, issue 7; audit 2, issue 5).
OLD:
```latex
applies to the pairs of $x$ and points $y\in A_j$. So all half-orbits in $A_j$ except for a flux $C\mathfrak d$ meet $\mathcal K_x$.
```
NEW:
```latex
applies to the pairs of $x$ and points $y\in A_j$. If $x=e(s)$, then by the estimate above $k_s$ crosses a curve $e'\in\mathcal L$ in a point $e'(s')$ with $|s'-s|<C_1$; so for large $S$ the crossing takes place after the beginning of the half-orbit in $A_j$, except for a flux $\mathfrak d$. So all half-orbits in $A_j$ except for a flux $C\mathfrak d$ meet $\mathcal K_x$.
```

**36.** Section 11.1, Step 1 (cosmetic; audit 1, issue 11).
OLD:
```latex
Let $\beta$ be the flux of $\phi'$ at the first entrances into $B_{j,i}$ after a point outside of $B_{j,i_0}$;
```
NEW:
```latex
Let $\beta$ be the flux of $\phi'$ at the first entrances into $B_{j,i}$ after a point outside of $B_{j,i_0}$, if this point was passed less than the time $l$ before;
```

**37.** Section 11.1, Step 4 (cosmetic; audit 2, issue 8).
OLD:
```latex
So the set of the pairs $(x,a)\in B\times(0,a_1)$ for which
```
NEW:
```latex
So the set of the pairs $(x,a)\in(B\cap M_i)\times(0,a_1)$ for which
```

**38.** Section 11.3 (cosmetic; audit 2, issue 7).
OLD:
```latex
and the limit is always the same, by Section~\ref{ss:uniqueitem}.
```
NEW:
```latex
and the limit is always the same, by Proposition~\ref{prop:sameflows}.
```

**39.** Section 12.1 (optional; audit 2, optional item 5).
OLD:
```latex
and by \eqref{eq:sumtrick} it is constant on most small loops of $A_j$.
```
NEW:
```latex
and by \eqref{eq:sumtrick} for $f=n_\phi(\eps')+n_\psi(\eps')$ it is constant on most small loops of $A_j$.
```

**40.** Example 12.1 (cosmetic; audit 1, issue 12).
OLD:
```latex
the new solution has the additional density $\mp\cC\nu\,dz/(\pi i)$ on $\partial G$.
```
NEW:
```latex
the new solution is $\nu+\frac1{\pi i}\,\cC\nu\,dz|_{\partial G}$, where $\partial G$ has the positive orientation.
```

**41.** Section 12.3, boundary values (cosmetic; audit 1, issue 17; audit 2, issue 15).
OLD:
```latex
Moreover $\cH(\Gamma\cap B(y,r))\ge r$ for $y\in\Gamma$ and small $r$, because $\Gamma$ is connected.
```
NEW:
```latex
Moreover, if $\Gamma$ has more than one point, then $\cH(\Gamma\cap B(y,r))\ge r$ for $y\in\Gamma$ and small $r$, because $\Gamma$ is connected; if $\Gamma$ is one point, then $\cH(\Gamma)=0$, and the following statements on almost every $x\in\Gamma$ are empty.
```

**42.** Section 12.3, no jump where g=0 (minor; audit 2, issue 16).
OLD:
```latex
and $\cH(\Gamma\cap c_{j,i})=0$. (If $\nu(\C)\ne0$,
```
NEW:
```latex
and $\cH(\Gamma\cap c_{j,i})=0$, and such that the flux of $\phi$ and of $\psi$ through every Borel set $G\subset c_{j,i}$ is at most $2\int_G|F||dz|$; by Banach's formula for the functions $|Z_1(\phi_sx)-x_j|$ and $|Z_1(\psi_tx)-x_j|$ this is true for almost all radii. (If $\nu(\C)\ne0$,
```

**43.** Remark 12.3 (minor; audit 1, issue 8; audit 2, issue 9).
OLD:
```latex
Let $(\cC\nu)^2$ be rational and let $\supp\nu$ be the union of three disjoint arcs
```
NEW:
```latex
Let $\nu$ be as in Proposition~\ref{prop:rational}, and let $\supp\nu$ be the union of three disjoint arcs
```

**44.** Remark 12.6 (minor; audit 2, issue 10; audit 1, issue 13).
OLD:
```latex
gives a second description of the same measures, by a flat surface with one end.
```
NEW:
```latex
gives a second description of the same measures, by a flat surface whose end points are $\infty$ and the atoms of $\nu$.
```

**45.** Section 12.6 (minor; audit 2 of Paper II, remark for Paper I).
OLD:
```latex
For typical solutions, in the sense of Baire categories, this is the case \cite[Theorem~1.3]{II}.
```
NEW:
```latex
For typical solutions without atoms, and for typical solutions off their atoms, in the sense of Baire categories, this is the case \cite[Theorem~1.3]{II}.
```

## Version 0.9 (30 December 2026, 15:07 PT): complete draft

50 pages, 31 references, three figures; `main.tex` md5 4ddee485b9c42e20d076bf1998c74278. The text of the two paper audits.
