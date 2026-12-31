Curated by Paata Ivanisvili

# REVISIONS: paper/cauchy-isolated-atoms

## Version 1.0 (31 December 2026, 00:06 PT): both paper audits and the late remarks of constructor A merged, FINAL

Base: version 0.9, `main.tex` md5 54105e503672922cfa33724787060087 (34 pages), the text that both auditors read. New `main.tex`: md5 646859778d6ca4c80c189ba2692c913c, 35 pages. 56 replacements; each old text occurs exactly once. No number of a theorem, lemma, remark, equation or section has changed (all 147 labels compared). New references: [dP], [SS].

"P1.8a" is issue 8a of `AUDIT_paper_1.md`, "P2.3" is issue 3 of `AUDIT_paper_2.md`, "L.A1" is remark A1 of constructor A (`LATE_REMARKS_A.md`). The merger is auditor 1. Numbers in brackets are the numbers of the replacements below.

### Where the two reports differ, and what was decided

1. *(D1) in Section 8.3, P1.9 against P2.4 [38].* Both see that jumps of the "rest" in (N) can lie in {|q_j| < 1/i}, j <= i. P2 replaces C_j by C_j + 2^-j after passing to a subsequence. This is not enough: the part j' of the jumps with j' > i consists of jumps at points with Z(x) in V_(k,j'), and these neighbourhoods shrink for every fixed j' only, not uniformly in j'; so parts with j' > i can lie in {|q_j| < 1/i}, too, and their sum is only bounded by the tail of the series of the C_j. *Proof of the text of P1:* choose J_i >= i with sum_(j > J_i) C_j <= 2^-i, and k_i so large that V_(k_i,j) is contained in {|q_j| < 1/i} for all j <= J_i and that the rest is <= 2^-i. The cylinders are disjoint. So for j <= i the jumps in {|q_j| < 1/i} belong to the part j, to the rest, or to parts with numbers > J_i, and their variation is <= C_j + 2^-i + 2^-i <= C_j + 2^(1-j), which is summable. All other jumps belong to the rest or to parts with numbers > i; their variation tends to 0. P1 is taken.
2. *Section 4.2.* P1 found no gap; P2.1 says that g(Y) has to be a set up to null sets. P2 is right: a null set of the surface can have a literal image of positive area, and then the step "if y is not in Y_x, then zeta(y) is not in zeta(Y_x)" fails. The convention is taken [30]. Its reason is worded differently: that g is injective outside of a null set O does not yet give the formula for the literal image of Y without O (a null set outside of O can still have an image of positive area); one has to leave out a suitable null set. The set exists: the images of the measures |g_phi|^2 on Y and on the complement of Y have densities <= 1 with the sum 1 on g(X^), and they are carried by disjoint sets, so both densities are indicator functions. The last sentence (for a piece of an orbit g(gamma) is the curve itself) was added by the merger, because the convention would make the image of an orbit piece empty.
3. *(F3).* P1: agrees with [II]; P2.8: false without Z o iota = Z, with an example. P2 is right (the example: a Weierstrass function wp(z-a) on a torus with iota(z) = -z satisfies (E1), (E2), but it is not a function on X) [26].
4. *Proof of Lemma 9.1.* P1: valid; P2.3: three corrections. P2 is right in all three: for the set of all levels the intersection of the phi_(-s)A is A itself; the flux of the orbits of psi on the bad levels can be infinite, because a level can have infinitely many classes, and (S3) asks only for the measure; delta depends on the length of the class [42, 40, 41].
5. *(D2) in Section 8.3.* P2: valid; P1.8: the number of the sides of the polygons must be allowed to vary. P1 is right: by [II, Lemma 3.3] almost all pairs (y,y') are joined by a polygon, but the number of the sides is not bounded in general. Example: polygons C_1, C_2, ... in a row, C_k and C_(k+1) glued along a vertical side for even k and along a horizontal side for odd k, with lengths that tend to 0, all other sides folded in a suitable way; then C_(2i) + C_(2i+1) is invariant under phi and C_(2i-1) + C_(2i) under psi, so a polygon from C_1 to C_n has at least n - 1 sides. One random polygon with a fixed number of sides does not join almost all pairs there [37, 39].
6. *Theorem 1.8(b).* P2: valid; P1.6: the statement needs the choice Y = {x_0}, because (G_N) depends on Y. P1 is right; the proof uses this choice [18].
7. *Abstract, supports.* P1.1b: "bounded, if the total mass is not 0"; P2.11a: "compact". The shorter condition of P2 is taken; it is sufficient, because isolated point masses and a compact support give isolated ends [5].
8. *Credit for Theorem 1.1.* Both reports accept Goluzin (1937). L.A1, L.A2: for plane domains of finite connectivity the theorem is the "Verschiebungssatz" of Groetzsch (1931). The merger derived the equivalence (w = 1/Z + c(Z), c(Z) = w(z_1)) and read the review JFM 57.0402.01, which states the disc and that every boundary point belongs to exactly one function. L is right [11, 25].

### Texts combined or worded by the merger

Abstract; Section 1.8 (the quotient has values in the sphere, L.B6); Remark 7.6 (P1.12a and L.A6; the finite Riemann surfaces after P1, optional 6: the book of Schiffer and Spencer was not opened, it is quoted by V. Singh, Ann. Acad. Sci. Fenn. A I 310 (1962), as a source of such inequalities); "What replaces (P)" (P1.10 and P2.9 together); proof of Lemma 6.2 (P2, optional 1, with the reason why the function is monotone); the bound for the measure of Y_x (only "tends to 0", with [I, Lemma 2.7(a)]). Figure 1: the slits of P2, optional 4, were computed again (`code/figure1_slits.py`): Im P = -0.186, Re P from 0.575 to 1.647; Re Q = 1.044, Im Q from -0.749 to 0.354.

### Not applied (all optional)

- P1, optional 2 (numbers for the numerical remark in Section 4.4): only one auditor has computed them (`code_audit1/twoatoms_test.py`: widths about 1.85 and 2.01 for the ends 0 and 1/2 of the disc).
- P1, optional 7: settled by L.A3. P1, optional 9: this concerns STATUS.md; done.
- P1, optional 10 (title: the question is by Jaye and Nazarov): the title is left to the coordinator.
- P1.13 (reference for the components): L.C1 gives a complete reason instead.
- P1.11 and P2.5b: replaced by the longer text L.A2, which contains both.

### All replacements

**1.** preamble (P1.14).
OLD:
```latex
\usepackage[hidelinks]{hyperref}
```
NEW:
```latex
\usepackage[hidelinks,hypertexnames=false]{hyperref}
```

**2.** preamble (P1.15a).
OLD:
```latex
\DeclareMathOperator{\Var}{Var}
```
NEW:
```latex
% deleted
```

**3.** preamble (P1.15b).
OLD:
```latex
\DeclareMathOperator{\Res}{Res}
```
NEW:
```latex
% deleted
```

**4.** abstract (P1.1a, P2.11, L.B1).
OLD:
```latex
and we give an answer if the point masses are isolated points of the support. For one point mass and total mass different from zero the possible forces on it fill a closed disc, whose centre and radius are given by two linear boundary value problems on a double cover of the surface; so there is such an embedding if and only if two complex numbers $p,p'$ satisfy $|p+p'|\le p-p'$.
```
NEW:
```latex
and we give an answer for connected surfaces if the point masses are isolated points of the support. For one point mass and total mass different from zero the possible forces on it fill a closed disc, as in theorems of Gr\"otzsch and Goluzin on plane domains; its centre and radius are given by two linear boundary value problems on a double cover of the surface, and there is such an embedding if and only if two complex numbers $p,p'$ satisfy $|p+p'|\le p-p'$.
```

**5.** abstract (P1.1b, P2.11a, L.B9).
OLD:
```latex
For any number of point masses, if the support has area zero, there is such an embedding if and only if finite systems of polynomial inequalities, one for every $N$, have a solution; their coefficients belong to the surface.
```
NEW:
```latex
For any number of point masses, if the support is compact and has area zero, there is such an embedding if and only if certain finite systems of polynomial equations and inequalities, one for every $N$, all have solutions; their coefficients belong to the surface.
```

**6.** abstract (P1.1c, P2.11b, L.B2).
OLD:
```latex
For all surfaces the existence is a Borel condition, which is not true if infinitely many point masses are not isolated.
```
NEW:
```latex
For compact supports of any area the existence of such an embedding is a Borel condition; if infinitely many point masses are not isolated, this is not true in general.
```

**7.** Section 1.1, first paragraph (P1.2, L.B8).
OLD:
```latex
Jaye and Nazarov \cite[Section~1.2]{JN} write about the non-negative solutions that their full characterization is still unknown, and for complex measures Melnikov, Poltoratski and Volberg \cite{MPV} ask for a full description.
```
NEW:
```latex
``The full characterization of them is still unknown'', write Jaye and Nazarov about the non-negative solutions \cite[Section~1.2]{JN}; atoms are not excluded there. For complex measures without atoms Melnikov, Poltoratski and Volberg write that ``[a] full description \dots\ remains an open problem'' \cite[Section~1]{MPV}.
```

**8.** Section 1.1 (L.B7).
OLD:
```latex
An atom of $\nu$ is an \emph{end} of the surface, a half-infinite cylinder whose circumference and direction give the mass.
```
NEW:
```latex
An atom of $\nu$ corresponds to an \emph{end} of the surface, a half-infinite cylinder whose circumference and direction give the mass.
```

**9.** Figure 1, slits of P (P2 optional 4).
OLD:
```latex
\draw[very thick] (0.35,0.55)--(1.25,0.55); \draw[very thick] (-0.35,-0.55)--(-1.25,-0.55);
```
NEW:
```latex
\draw[very thick] (0.58,-0.19)--(1.65,-0.19); \draw[very thick] (-0.58,0.19)--(-1.65,0.19);
```

**10.** Figure 1, slits of Q (P2 optional 4).
OLD:
```latex
\draw[very thick] (0.6,0.1)--(0.6,1.0); \draw[very thick] (-0.6,-0.1)--(-0.6,-1.0);
```
NEW:
```latex
\draw[very thick] (1.04,-0.75)--(1.04,0.35); \draw[very thick] (-1.04,0.75)--(-1.04,-0.35);
```

**11.** Section 1.2, after Figure 1 (L.A1).
OLD:
```latex
see Figure~\ref{fig:disc}, and the theorem is due to Goluzin \cite{Go1} for domains of finite connectivity; see Section~\ref{ss:literature}.
```
NEW:
```latex
see Figure~\ref{fig:disc}, and for domains of finite connectivity the theorem is due to Gr\"otzsch \cite{Gro}, with another proof by Goluzin \cite{Go1}; see Section~\ref{ss:literature}.
```

**12.** Section 1.2, after Theorem 1.2 (P1 optional 1).
OLD:
```latex
Only the surface, its two ends and the natural coordinate of $x_1$ occur in (ii).
```
NEW:
```latex
If (ii) holds, one solution is explicit: it is given by the embedding $Z_\lambda$ in Theorem~\ref{thm:disc}(c) with $\lambda=-(p+p')/(p-p')$, and by $P^{-2}$ if $p=p'$. Only the surface, its two ends and the natural coordinate of $x_1$ occur in (ii).
```

**13.** Section 1.3 (P2.10).
OLD:
```latex
of the isolated ends is an open Riemann surface.
```
NEW:
```latex
of the isolated ends is a Riemann surface; it need not be connected.
```

**14.** Section 1.3, after Theorem 1.4 (P1 optional 8).
OLD:
```latex
The inequalities $(G_N)$ are generalized Grunsky inequalities on the surface. If one
```
NEW:
```latex
The inequalities $(G_N)$ are generalized Grunsky inequalities on the surface. If $x_0$ is to be sent to $\infty$, the assumption that $x_0$ is isolated, with $\eps$ constant near it, says that the support of the measure is bounded. If one
```

**15.** Section 1.4 (L.B3).
OLD:
```latex
Every comb has a double $M_c$, a flat surface with a half-turn
```
NEW:
```latex
Every comb with (T) has a double $M_c$, a flat surface with a half-turn
```

**16.** Section 1.4 (P1.3, P2.6).
OLD:
```latex
because one of the flows has closed orbits, but the results above hold for it.
```
NEW:
```latex
because one of the flows has closed orbits, but Theorems~\ref{thm:disc} to~\ref{thm:all} hold for it.
```

**17.** Theorem 1.8(a) (L.B4).
OLD:
```latex
with exactly four ends $x_0,\dots,x_3$ and with $\Xo$ conformally equivalent to $\{|z|>h\}\cup\{\infty\}$, up to isolated points, that has a balanced embedding that sends $x_0$ to $\infty$ if and only if $c^*\in\cV_h$.
```
NEW:
```latex
with exactly four ends $x_0,\dots,x_3$, for which $\Xo$ is conformally equivalent to $\{|z|>h\}\cup\{\infty\}$, up to isolated points, with $x_0$ at $\infty$ and $x_j$ at $p_j$, and which has a balanced embedding that sends $x_0$ to $\infty$ if and only if $c^*\in\cV_h$.
```

**18.** Theorem 1.8(b) (P1.6).
OLD:
```latex
\item[(b)] For no $N$ the solvability of the one system $(G_N)$ with \eqref{eq:Binf} implies for all surfaces as in Theorem~\textup{\ref{thm:systems}} with exactly two ends that there is
```
NEW:
```latex
\item[(b)] Let $(G_N)$ be formed with $Y=\{x_0\}$ \textup{(}Section~\textup{\ref{ss:jets})}. For no $N$ the solvability of the one system $(G_N)$ with \eqref{eq:Binf} implies for all surfaces as in Theorem~\textup{\ref{thm:systems}} with exactly two ends and with a connected open part $\Xo$ that there is
```

**19.** Section 1.6 (P1.4, L.B5).
OLD:
```latex
there is a balanced embedding if and only if every component has a balanced embedding that leaves a disc free, and all but at most one have bounded balanced embeddings (Theorem~\ref{thm:components}). These conditions can be tested by finite systems for every single component (Proposition~\ref{prop:freedisc}).
```
NEW:
```latex
there is a balanced embedding if and only if every component has a balanced embedding whose image leaves a disc free, and all components but at most one have balanced embeddings whose images lie in a disc of the plane (Theorem~\ref{thm:components}). If the open part of a component is connected, these conditions can be tested by finite systems for this component alone (Proposition~\ref{prop:freedisc}).
```

**20.** Section 1.7 (P1.5a).
OLD:
```latex
If one of these systems has no solution, this is a finite proof that there is no balanced embedding.
```
NEW:
```latex
If one of these systems has no solution, this is a finite proof that there is no balanced embedding of the corresponding kind.
```

**21.** Section 1.7 (P1.5b, L.B10).
OLD:
```latex
we have a result only if all components are almost everywhere open and at most one of them has infinitely many ends.
```
NEW:
```latex
we have results only if all components are almost everywhere open, and a complete one only if at most one of them has infinitely many ends.
```

**22.** Section 1.8 (L.A3).
OLD:
```latex
whose solution is a disc with the parallel slit maps on the boundary. We solve
```
NEW:
```latex
whose solution is a disc with the parallel slit maps on the boundary, see \cite{dP} and \cite[Section~8]{Go1}. We solve
```

**23.** Section 1.8 (L.B6).
OLD:
```latex
For open surfaces this follows from the open mapping theorem. Here we show that no orbit can cross the set where $|P+Q|$ and $|P-Q|$ have equal differences;
```
NEW:
```latex
On an open surface this is easy: for a fixed point $y$ the quotient of the differences $(P-Q)(x)-(P-Q)(y)$ and $(P+Q)(x)-(P+Q)(y)$ is a continuous function of $x\ne y$ on a connected surface, with values in $\Sph$; it vanishes at $x_1$, and it has no values of modulus $1$, because the slit maps are injective. Here there is no topology on $X$, and we show that no orbit can cross the set where the two differences have the same modulus;
```

**24.** Section 1.8 (P1.12b).
OLD:
```latex
This identity implies that $f$ is injective, and it does not matter whether the open part is connected.
```
NEW:
```latex
This identity implies that $f$ is injective, and it does not matter whether the open part is connected. For plane domains of finite connectivity this way of proof is due to Bergman and Schiffer \cite[Section~9]{BeS}.
```

**25.** Section 1.9 (L.A2, P1.11, P2.5b).
OLD:
```latex
For plane domains of finite connectivity Theorem~\ref{thm:disc} is due to Goluzin \cite{Go1}: he shows by the parallel slit maps of the double cover that is branched at $z$ and $\infty$ that the values $f''(z)/f'(z)$ of the univalent functions $f$ with $f(\infty)=\infty$ fill a closed disc, for every fixed $z$. Related extremal problems were treated by Gr\"otzsch \cite{Gro}. The disc for the unit disc and two points is in \cite{Go2}; area theorems on branched covers were developed by Shimorin \cite{Sh} and by Abuzyarova and Hedenmalm \cite{AH}.
```
NEW:
```latex
For plane domains of finite connectivity Theorem~\ref{thm:disc} is classical. Let $X$ be such a domain that contains $\infty$, let $x_1=\infty$ with $q=1/z$, and let $x_0=z_1$ be another point of $X$. Then $Z\mapsto w=1/Z+c(Z)$ is a bijection of $\cE$ onto the set of the univalent functions $w=z+a_1/z+\dots$ on $X$, and $c(Z)=w(z_1)$. So the theorem says that the values $w(z_1)$ of these functions fill a closed disc. This is the ``Verschiebungssatz'' of Gr\"otzsch \cite{Gro} from 1931. According to the review JFM~57.0402.01 he also shows that every boundary point of the disc belongs to exactly one function, which maps $X$ onto the complement of slits on parabolas with the common focus $w(z_1)$ and a common axis; he obtains these maps from the parallel slit theorem by means of a rational function of degree two with the branch points $z_1$ and $\infty$, proves the theorem by the strip method, and indicates an extension to domains of infinite connectivity. Goluzin \cite[Sections~7--9]{Go1} proves the theorem by an area estimate for the parallel slit maps of the double cover, and he has the corresponding disc for the values $f''(z)/f'(z)$ of the univalent functions $f$ with $f(\infty)=\infty$, that is, for $x_1=z$ and $x_0=\infty$. For $\{|z|>1\}$ he computes it by elliptic integrals; so Proposition~\ref{prop:goluzin} is due to him, see also \cite{Go2}. That every point of the disc is attained he shows by a continuous deformation of the domain, which is not available on the surfaces in this paper. Area theorems on branched covers were developed by Shimorin \cite{Sh} and by Abuzyarova and Hedenmalm \cite{AH}.
```

**26.** (F3) (P2.8).
OLD:
```latex
\emph{Constants.} A map $Z:M\to\Sph$ that satisfies (E1) and (E2)
```
NEW:
```latex
\emph{Constants.} A map $Z:M\to\Sph$ with $Z\circ\iota=Z$ that satisfies (E1) and (E2)
```

**27.** (F4) (P2.7).
OLD:
```latex
converges uniformly on $\Lambda(\bx)$ \cite[Lemma~6.2 and Section~6.2]{II}.
```
NEW:
```latex
converges uniformly on $\Lambda(\bx)$ \cite[Lemma~6.2 and Section~6.2]{II}. There $Z_n$ is a special sequence, but the proof uses only (E1) and \eqref{eq:almost}.
```

**28.** (F8) (P1.7).
OLD:
```latex
All solutions off their atoms arise in this way, up to a factor $e^{i\theta}$ \cite[Theorem~1.2]{I}.
```
NEW:
```latex
All solutions off their atoms whose surface is connected arise in this way, up to a factor $e^{i\theta}$ \cite[Theorem~1.2]{I}.
```

**29.** Section 3.1 (P2 optional 2).
OLD:
```latex
Over the end $x_1$ $\hX$ is a disc with the coordinate $\tau=q^{1/2}$, $|\tau|<\rho^{1/2}$, and we add its centre to $\hX$.
```
NEW:
```latex
Over the end $x_1$ $\hX$ is a disc with the coordinate $\tau=q^{1/2}$, $|\tau|<\rho^{1/2}$, for which we fix one of the two choices, and we add its centre to $\hX$.
```

**30.** end of Section 3.1, after the proof of Lemma 3.2 (P2.1).
OLD:
```latex
and because $\zeta\to\infty$ at $x_1$.
\end{proof}
```
NEW:
```latex
and because $\zeta\to\infty$ at $x_1$.
\end{proof}

\emph{Images of sets.} For a measurable set $Y\subset\hX$ and a function $g=Z^{-1/2}$, $Z\in\cE$, we write $g(Y)$ for the set, unique up to a null set, with $\int_Yh(g)|g_\phi|^2=\int_{g(Y)}h\,dA$ for all Borel functions $h\ge0$; such a set exists, because $g$ is injective outside of a null set, and it is the image of $Y$ without a suitable null set. So null sets of $\hX$ do not contribute to $g(Y)$, $\area(g(Y))=\int_Y|g_\phi|^2$, and disjoint sets have images that are disjoint up to null sets. In \cite[Proposition~3.1(c)]{I} ``covers'' has the same meaning. Only for a piece $\gamma$ of an orbit, which is a null set, $g(\gamma)$ denotes the curve itself.
```

**31.** Section 4.2 (P1.15c).
OLD:
```latex
allows to treat all of them at the same time.
```
NEW:
```latex
allows us to treat all of them at the same time.
```

**32.** proof of Lemma 4.4 (P1 optional 4, P2 Section 3).
OLD:
```latex
The measure of $Y_x$ tends to $0$ as $\kappa\to0$; so this holds for almost every $(x,y)\in\mathcal Y$.
```
NEW:
```latex
The measure of $Y_x$ tends to $0$ as $\kappa\to0$, by \cite[Lemma~2.7(a)]{I}; so this holds for almost every $(x,y)\in\mathcal Y$.
```

**33.** Remark 4.7 (P2 optional 5).
OLD:
```latex
Let $\nu=\nu_Z$ with $Z\in\cE$, after a dilation.
```
NEW:
```latex
Let $\nu=\nu_Z$ with $Z\in\cE$, after a dilation and a multiplication of $\nu$ by a number $e^{i\theta}$, see (F8).
```

**34.** proof of Lemma 6.2 (P2 optional 1).
OLD:
```latex
along almost every orbit over $U_0$ the derivative of $W(Z(\phi_sx))$ is $\pm1$. If the sign changed at a time $s_0$, the orbit would run back on the same curve, which is impossible, see the proof of Lemma~\ref{lem:isolated}(c).
```
NEW:
```latex
along almost every orbit over $U_0$ the derivative of $W(Z(\phi_sx))$ is $1$ or $-1$ for almost every $s$. So the imaginary part of this function of $s$ is constant, and the real part is monotone: otherwise it would take the values of an interval twice, and this is impossible by (F2), as in the proof of Lemma~\ref{lem:isolated}(c). Hence the sign does not change.
```

**35.** end of the proof of Lemma 7.1 (P1 optional 5).
OLD:
```latex
The left side does not change if $(y,u)$ and $(y',v)$ are exchanged.
```
NEW:
```latex
The left side does not change if $(y,u)$ and $(y',v)$ are exchanged. For $y=y'$ the expansion was made for small $|v|/|u|$; but the sum in \eqref{eq:generating} is a power series that converges for some $u,v\ne0$, so it is holomorphic near $(0,0)$, and it is symmetric, too.
```

**36.** Remark 7.6 (P1.12a, L.A6, P1 optional 6).
OLD:
```latex
they are the inequalities of Grunsky \cite{Gr} for $\{|z|>1\}$ and of Bergman and Schiffer \cite{BeS} for domains of finite connectivity; see also Nehari \cite{Ne}. That such inequalities are sufficient for a function to be univalent is classical for these domains, and for general domains see Burbea \cite{Bu}.
```
NEW:
```latex
they are the inequalities of Grunsky \cite{Gr} for $\{|z|>1\}$ and for domains of finite connectivity, and in the form with kernel functions those of Bergman and Schiffer \cite{BeS}; see also Nehari \cite{Ne}. That such inequalities are sufficient for a function to be univalent is classical for these domains \cite{Gr}, and the way of proof in Section~\ref{ss:sufficient}, by the analytic continuation of the kernel $f'(x)f'(y)(f(x)-f(y))^{-2}$, is that of \cite[Section~9]{BeS}. Inequalities of this kind on finite Riemann surfaces are in Schiffer and Spencer \cite{SS}, and general domains are studied by Burbea \cite{Bu}.
```

**37.** Section 8.3, random polygons (P1.8a).
OLD:
```latex
At the beginning and at the end of the polygon we also allow the constant time $0$, if the law of $x_i$ has a density.
```
NEW:
```latex
At the beginning and at the end of the polygon we also allow the constant time $0$, if the law of $x_i$ has a density. The number of the sides and their directions may depend on $\om$; then $\Om$ is divided into at most countably many measurable parts on which they are constant, and the conditions are required on every part.
```

**38.** Section 8.3, after (D1) (P1.9 (against P2.4)).
OLD:
```latex
We take $A^{k_i}$ with $k_i\ge k(i,j)$ for all $j\le i$ and add the parts $j>i$ to the rest, whose variation still tends to $0$, since $\sum_{j>i}C_j\to0$.
```
NEW:
```latex
We choose $J_i\ge i$ with $\sum_{j>J_i}C_j\le2^{-i}$, and we take $A^{k_i}$ with $k_i\ge k(i,j)$ for all $j\le J_i$ and with a rest whose variation is $\le2^{-i}$. For $j\le i$ the jumps in $\{|q_j|<1/i\}$ belong to the part $j$, to the rest or to parts with numbers $>J_i$; so their variation is at most $C_j+2^{1-i}$, and we replace $C_j$ by $C_j+2^{1-j}$. All other jumps have a variation that tends to $0$, since $\sum_{j>i}C_j\to0$.
```

**39.** Section 8.3, (D3) (P1.8b).
OLD:
```latex
The $u_i$ are given by closed random polygons for which the densities of the laws and the times are bounded,
```
NEW:
```latex
The $u_i$ are given by closed random polygons for which the number of the sides, the densities of the laws and the times are bounded,
```

**40.** proof of Lemma 9.1 (P2.3b).
OLD:
```latex
the orbits of $\psi$ on these levels have a flux $\le Cdr$.
```
NEW:
```latex
the points of $M_c$ on these levels form a set of measure $\le Cdr$, and this is what (S3) requires for $B^\psi$. (On one level there can be many classes; so the flux of these orbits need not be small.)
```

**41.** proof of Lemma 9.1 (P2.3c).
OLD:
```latex
which have a flux $o(r)$. This gives (S1) to (S4).
```
NEW:
```latex
which have a flux $o(r)$. This gives (S1) to (S4), with $\delta=\frac12L(u_0)$ in (S2), since the orbits of $\psi$ are closed.
```

**42.** proof of Lemma 9.1 (P2.3a).
OLD:
```latex
so $\{(u,v,1):v\in A_j\}$ is a backward end
```
NEW:
```latex
so $\{(u,v,1):v\in A_j,\ u<0\}$ is a backward end
```

**43.** Section 9.1, what replaces (P) (P1.10, P2.9).
OLD:
```latex
we have used (P) only through (F1), (F6), and in the remark after Definition~\ref{def:isolated}, which is replaced by the explicit coordinates in Lemma~\ref{lem:double}. (F1) holds for $M_c$
```
NEW:
```latex
we have used (P) only through (F1), (F6), in the remark after Definition~\ref{def:isolated}, which is replaced by the explicit coordinates in Lemma~\ref{lem:double}, and in the proofs of Lemmas~\ref{lem:isolated}(c) and~\ref{lem:open}, where it is enough that short pieces of the orbits are injective in $X$; this is true for $M_c$. The proofs of (F2), (F7) and (F8) in \cite[Sections~3, 4]{I} do not use (P). In \cite{II} the surfaces are planar, but the proofs of the facts that we quote in (F3), (F4), (F5) and of the chain rule in (F2) use only (S) and connectedness. (F1) holds for $M_c$
```

**44.** Lemma 10.1 (P2.2).
OLD:
```latex
be polynomials with $g_j(0)=1$ and degree $\le d$.
```
NEW:
```latex
be polynomials with $g_j(0)=1$ and degree $\le d$, where $d\ge1$.
```

**45.** Proposition 10.3, title (P2.5a, L.A4).
OLD:
```latex
\begin{proposition}[Goluzin \cite{Go2}]\label{prop:goluzin}
```
NEW:
```latex
\begin{proposition}[Goluzin {\cite[Section~9]{Go1}, \cite{Go2}}]\label{prop:goluzin}
```

**46.** proof of Proposition 10.3, first sentence (L.A5).
OLD:
```latex
We show how this follows from Theorem~\ref{thm:disc}; proofs by areas on the double cover are in \cite{AH} and \cite{Sh}.
```
NEW:
```latex
In \cite[Section~9, (89)]{Go1} the disc is given for the functions $f(1/\zeta)$ and with the modulus $2\sqrt r/(1+r)$, that is, after Landen's transformation of the elliptic integrals. We show how it follows from Theorem~\ref{thm:disc}; proofs by areas on the double cover are also in \cite{AH} and \cite{Sh}.
```

**47.** Section 10.3, last sentence (P2 optional 3).
OLD:
```latex
they are limits, but not algebraic functions, of the coefficients of the systems $(G_N)$.
```
NEW:
```latex
they are limits, see Remark~\ref{rem:outer}, but not algebraic functions, of the coefficients of the systems $(G_N)$.
```

**48.** Section 11, second sentence (L.C0).
OLD:
```latex
for a sum $\nu_1+\nu_2$ of two solutions off their atoms with $\cC\nu_1\,\cC\nu_2=0$ almost everywhere.
```
NEW:
```latex
for a sum $\nu_1+\nu_2$ of two solutions $\nu_1,\nu_2\ne0$ off their atoms with $\cC\nu_1\,\cC\nu_2=0$ almost everywhere; by \cite[Theorem~2.11(d)]{I} such a sum is again a solution off its atoms.
```

**49.** Section 11, components (L.C1, P1.13).
OLD:
```latex
the \emph{components} $M_i$, $i\in I$, with $\mu(M_i)>0$; every $M_i$ is a connected planar flat surface.
```
NEW:
```latex
the \emph{components} $M_i$, $i\in I$, with $\mu(M_i)>0$; every $M_i$ is a connected planar flat surface. [Let $g$ be a function that generates the invariant sets up to null sets. For almost every $x$ we have $g(\phi_s\psi_tx)=g(x)$ for almost all $s,t$, and by (S2) in \cite[Definition~2.1]{I} the points $\phi_s\psi_tx$ form a set of positive measure. So $\{g=g(x)\}$ has positive measure for almost every $x$, and there are at most countably many such sets.]
```

**50.** Lemma 11.2 (L.C2).
OLD:
```latex
with finitely many ends $x_1,\dots,x_d$, all of them isolated and with end points in $\C$, and let the disc
```
NEW:
```latex
with finitely many ends $x_1,\dots,x_d$, $d\ge0$, all of them isolated and with end points in $\C$, and let the disc
```

**51.** proof of Lemma 11.2 (L.C3).
OLD:
```latex
For large $n$ the disc $\{|z-w^*|<r/2\}$ is free for $Z^{(n)}=R_n\circ Z$.
```
NEW:
```latex
For $d=0$ let $T_n$ be the identity. Let $d\ge1$. For large $n$ the disc $\{|z-w^*|<r/2\}$ is free for $Z^{(n)}=R_n\circ Z$.
```

**52.** Section 11, after the proof of Theorem 11.1 (P1 optional 3).
OLD:
```latex
and one has to expect that the components influence each other; we do not treat this case.
```
NEW:
```latex
and the components can hinder one another \cite[Theorem~4(g)]{N054}; we do not treat this case.
```

**53.** proof of Proposition 11.5 (L.C4).
OLD:
```latex
and the functions $g_A$ in \eqref{eq:limitjets} satisfy $\|g_A\|^2\le\|K_A\|^2-B_\delta(A)$.
```
NEW:
```latex
and the functions $g_A$ in \eqref{eq:limitjets} satisfy $\|g_A\|^2\le\|K_A\|^2-B_\delta(A)$, where $B_\delta(A)$ is computed with $f$ and $w_0$: with the second inequality in \eqref{eq:GNdelta} in the place of $(G_N)$ we have this bound for the functions $g_A^{(N)}$ in \eqref{eq:gA}, and it is preserved by the weak limit.
```

**54.** bibliography (L.A8).
OLD:
```latex
\bibitem[Fe]{Fe} H.~Federer,
```
NEW:
```latex
\bibitem[dP]{dP} R.~de Possel, \emph{Zum Parallelschlitztheorem unendlich-vielfach zusammenh\"angender Gebiete}, Nachr. Ges. Wiss. G\"ottingen, Math.-Phys. Kl. 1931, 199--202.
\bibitem[Fe]{Fe} H.~Federer,
```

**55.** bibliography, [Gro] (L.A7).
OLD:
```latex
\emph{II}, \textbf{84} (1932), 269--278.
```
NEW:
```latex
\emph{II}, \textbf{84} (1932), 269--278. (Not seen; quoted after the reviews JFM~57.0402.01 and JFM~58.0365.01.)
```

**56.** bibliography (P1 optional 6).
OLD:
```latex
St. Petersburg Math. J. \textbf{18} (2007), no.~1, 141--181.
```
NEW:
```latex
St. Petersburg Math. J. \textbf{18} (2007), no.~1, 141--181.
\bibitem[SS]{SS} M.~Schiffer and D.~C.~Spencer, \emph{Functionals of Finite Riemann Surfaces}, Princeton University Press, Princeton, 1954.
```
