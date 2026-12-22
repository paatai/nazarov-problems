Curated by Paata Ivanisvili

# N093. Half-planes: no unbounded nodal domains, and rates for the random plane wave

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), part (a), $m=2$. Target `nodal-half-plane`. Constructor A. Started 00:40 PT, 22 December 2026.

**Status: PROVED (partial answer to part (a); it covers the random plane wave).** Let $F$ be a smooth stationary Gaussian field on $\mathbb R^2$ which is isotropic (or only invariant under the rotation by $\pi/2$ or $2\pi/3$) and whose spectral measure does not charge lines. Then in every fixed half-plane $H$ almost surely all components of $\{x\in H:F(x)\ne0\}$ are bounded.
Nothing is assumed about the sign or the decay of the covariance. So an unbounded nodal domain of the random plane wave, if there is one, crosses every given line infinitely often. For the random plane wave there are also rates: $R^{-c}$ for nodal lines that start on $\partial H$, and $(\log R)^{-c}$ for nodal domains.

**Known before.** Muirhead, Rivera and Vanneuville (Ann. Probab. 51 (2023), Section 4.2, Proposition and Corollary on the half-plane) proved: if $F$ is $C^3$, invariant under the symmetries of the square, with $\kappa(x)\to0$ (random plane wave included), then almost surely no unbounded component of $\{x\in H:F(x)\ge0\}$ or $\{x\in H:F(x)\le0\}$ *meets $\partial H$*.
**New here:** (1) also the components that do not meet $\partial H$ are bounded, which is what gives Corollary 3(i); no decay of $\kappa$ and no reflection symmetry is needed; (2) a version without any symmetry (Theorem 2); (3) rates (Theorem 4). See Section 11.
**Not claimed:** that the nodal domains of the random plane wave in the whole plane are bounded. The argument cannot give this (Section 10).
**Relation to `nodal-slit-plane`:** for fields that are invariant under *all* rotations a stronger qualitative statement (the plane cut along any ray, all rays simultaneously) is proved there by a different method. The present report is needed for fields with less symmetry (Theorem 1 for the rotation by $\pi/2$ or $2\pi/3$; Theorem 2) and for the rates (Theorem 4).

---

## 1. Claims

$F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$ (finite, nonzero, symmetric): $\mathbb EF(x)F(y)=\kappa(x-y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$. $Z(F)=\{F=0\}$.

**(G)** $\int|\omega|^6d\rho<\infty$, and $\rho(\ell)=0$ for every affine line $\ell\subset\mathbb R^2$. (If $\rho$ is rotation-invariant, the second condition means $\rho(\{0\})=0$.)

> **Theorem 1.** Assume (G) and that the law of $F$ is invariant under all rotations, or only under the rotation by $\pi/2$, or only under the rotation by $2\pi/3$. Then for every closed half-plane $H$, almost surely all components of $\{x\in H:F(x)\ne0\}$ are bounded, and for all $a\in\mathbb R$ simultaneously all components of $\{x\in H:F(x)=a\}$ are bounded.
> In particular this holds for the random plane wave ($\rho$ uniform on the unit circle).

> **Theorem 2.** Assume (G) and that almost surely only finitely many components of $\mathbb R^2\setminus Z(F)$ are unbounded. Then the conclusion of Theorem 1 holds, without any symmetry. The assumption is satisfied if $\int|\omega|^8d\rho<\infty$ and $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$, $c,\delta>0$ (Severo).

> **Corollary 3.** (i) Under the hypotheses of Theorem 1 or 2, for every line $\ell$, almost surely every unbounded component of $Z(F)$ and every unbounded component of $\mathbb R^2\setminus Z(F)$ meets $\ell$ in an unbounded set.
> (ii) Let $f_n$ be the random spherical harmonic of degree $n$ (covariance $P_n(\cos d(x,y))$), $S\subset\mathbb S^2$ a closed hemisphere, $p\in\partial S$, $D_n$ the diameter of the component of $\{x\in S:f_n(x)\ne0\}$ that contains $p$. Then $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb P\{D_n\ge R/n\}=0$.

> **Theorem 4 (rates; depends on `nodal-large-components`).** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, $H=\{x_2\ge0\}$. There are $c>0$, $C<\infty$ depending only on $a,b$ such that for $R\ge2$
> (i) $\mathbb P\{\text{some component of }Z(F)\cap H\text{ that meets }[0,1]\times\{0\}\text{ has diameter}>R\}\le CR^{-c}$;
> (ii) $\mathbb P\{\text{the component of }\{x\in H:F(x)\ne0\}\text{ that contains }0\text{ has diameter}>R\}\le C(\log R)^{-c}$.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 1 | [proved], Sections 3–8; self-contained (ergodic theorems, Rice formula, plane topology) |
| Theorem 2 | [proved], Sections 3, 6–8; the example uses Severo's uniqueness theorem (IMRN 2024) |
| Corollary 3 | [proved], Section 8 |
| Theorem 4 | [proved, given Theorem 2 of `nodal-large-components`], Section 9; (ii) also uses Beliaev–Muirhead–Rivera 2020, Corollary 1.2 |
| boundedness in the whole plane for the random plane wave | open, not claimed |

## 3. Preliminaries

**3.1 Regularity.** By (G) $F\in C^2$ a.s. Moreover $\mathbb EF\partial_eF=0$ and $\mathbb E(\partial_eF)^2=\int\langle\omega,e\rangle^2d\rho>0$ for every unit vector $e$, so $(F(0),\nabla F(0))$ is non-degenerate. We fix a countable family of lines (all lines $\{x_2=t\}$, $\{x_1=t\}$, $t\in\mathbb Q$, and the finitely many other lines used below). By Bulinskaya's lemma and Rice's formula, almost surely
$\nabla F\ne0$ on $Z(F)$, the restriction of $F$ to each line of the family has only simple zeros and does not vanish at given points, and $\mathbb E\#(Z(F)\cap\sigma)\le C|\sigma|$ for every segment $\sigma$. So $Z(F)$ is a locally finite disjoint union of *loops* (Jordan curves) and *proper lines* (closed sets homeomorphic to $\mathbb R$). Let $\mathcal L$ be the set of proper lines in $Z(F)$.
Every $L\in\mathcal L$ cuts the plane into two domains, both unbounded.

$H_t=\{x_2\ge t\}$, $\ell_t=\{x_2=t\}$. For $t\in\mathbb Q$, $Z(F)$ crosses $\ell_t$ transversally. So $Z(F)\cap H_t$ is a locally finite disjoint union of loops and proper lines in the interior of $H_t$, compact arcs with two endpoints on $\ell_t$, and *half-lines* (closed, homeomorphic to $[0,\infty)$, the endpoint on $\ell_t$); arcs and half-lines meet $\ell_t$ only in their endpoints. The same holds for $\{x_2\le t\}$.

**3.2 Ergodicity.** The shift by $se$ acts on the Gaussian space of $F$, isometric to a subspace of $L^2(\rho)$, as multiplication by $e^{is\langle\omega,e\rangle}$. By (G) the image of $\rho$ under $\omega\mapsto\langle\omega,e\rangle$ has no atoms. So for every direction $e$ the shifts in the direction $e$ are ergodic (Maruyama): *an event that is invariant under all shifts in one direction has probability $0$ or $1$.*

**3.3 Equivariant heights.** Let $\beta(F)\in[-\infty,\infty]$ be measurable with $\beta(F(\cdot+se_2))=\beta(F)-s$ for all $s$. Then $\beta\in\{-\infty,\infty\}$ a.s., because the restriction to $\mathbb R$ of the law of $\beta$ is a finite translation-invariant measure.

**Lemma 3.1 (separation).** Let $D$ be $\mathbb R^2$, or $H_t$ or $\{x_2\le t\}$ with $t\in\mathbb Q$, or a closed rectangle with sides on lines of the family. If $x,y\in D\setminus Z(F)$ lie in different components of $D\setminus Z(F)$, then some component $\Gamma$ of $Z(F)\cap D$ separates $x$ from $y$ in $D$, i.e. every path in $D$ from $x$ to $y$ meets $\Gamma$.
*Proof.* Every component of $Z(F)\cap D$ cuts $D$ into two sides. Let $V$ be the component of $D\setminus Z(F)$ that contains $x$, and $B$ the component of $D\setminus\bar V$ that contains $y$. The boundary $\partial_DB$ of $B$ in $D$ is non-empty and contained in $Z(F)\cap\bar V$. Let $\Gamma$ be a component of $Z(F)\cap D$ that meets $\partial_DB$ at $p$. Near $p$ one side of $\Gamma$ belongs to $V$ and the other to $B$.
As $F\ne0$ near $\Gamma$ off $\Gamma$, the same is true along all of $\Gamma$, and $\Gamma\subset\bar V$, so $\Gamma\cap B=\varnothing$. If another component $\Gamma'$ also met $\partial_DB$, we could go from $\Gamma$ to $\Gamma'$ inside $V$, cross $\Gamma'$, return to $\Gamma$ inside $B$ and cross $\Gamma$: a closed curve in $D$ that crosses $\Gamma$ exactly once. This is impossible. So $\partial_DB\subset\Gamma$, and every path from $y\in B$ to $x\notin B$ meets $\Gamma$. $\square$

## 4. Unbounded nodal lines are linearly ordered

**Lemma 4.1.** Assume (G). Almost surely every component of $\mathbb R^2\setminus\bigcup\mathcal L$ has at most two boundary lines.

(For percolation on $\mathbb Z^2$ the corresponding fact, at most two ends for every infinite cluster of a stationary process, is known; see Burton–Keane 1991 and Lyons–Peres, *Probability on Trees and Networks*, Exercise 7.24. We give a proof for nodal domains.)

*Proof. Step 1.* Suppose a component $W$ of $\mathbb R^2\setminus\bigcup\mathcal L$ has three different boundary lines $N_1,N_2,N_3\in\mathcal L$. The component $U_i$ of $\mathbb R^2\setminus Z(F)$ that touches $N_i$ from the side of $W$ is unbounded and contained in $W$. If $U_i\ne U_j$, some component $\Gamma$ of $Z(F)$ separates them (Lemma 3.1). $\Gamma$ is not a loop, because $U_i$, $U_j$ are unbounded and so both outside it.
So $\Gamma\in\mathcal L$, which is impossible as $W$ is connected and $W\cap\Gamma=\varnothing$. Hence $U_1=U_2=U_3=:U$.

*Step 2. There is a closed disc $K$ such that $U\setminus K$ has at least three unbounded components.* Take $K$ with centre $z$ so that $\partial K$ is transversal to $N_1,N_2,N_3$ and $\operatorname{int}K$ meets all three. $N_i\setminus K$ has exactly two unbounded components (*tails*), each of them an open arc that starts at a point of $\partial K$. The six starting points are different, the six tails are disjoint. For a tail $\nu$ let $Y(\nu)$ be the component of $U\setminus K$ that
contains a one-sided neighbourhood of $\nu$; it is unbounded. We claim that $Y(\nu)=Y$ for at most two tails; this proves Step 2. Suppose $Y(\nu_1)=Y(\nu_2)=Y(\nu_3)=Y$ for three tails. Choose $y\in Y$, points $q_i\in\nu_i$ and three paths from $y$ to $q_1,q_2,q_3$ in $Y\cup\{q_i\}$ that are disjoint except for $y$. Join $q_i$ along $\nu_i$ to its starting point and then by a radius to $z$; join $q_i$ along $\nu_i$ to $\infty$. This embeds
the graph $K_{3,3}$ with vertex classes $\{y,z,\infty\}$, $\{q_1,q_2,q_3\}$ into the sphere $\mathbb R^2\cup\{\infty\}$, which is impossible.

*Step 3. A stationary graph.* Let $\mathcal Q$ be the set of squares $v+[0,1]^2$, $v\in\mathbb Z^2$. Let $V$ be the set of pairs $(Q,C)$, $Q\in\mathcal Q$, $C$ a component of $Q\setminus Z(F)$ contained in an unbounded component of $\mathbb R^2\setminus Z(F)$. Such a $C$ meets $\partial Q$; so for given $Q$ there are at most $1+\#(Z(F)\cap\partial Q)$ vertices. Join $(Q,C)$ and $(Q',C')$ by an edge if $Q,Q'$ have a common side $s$ and $C\cap C'$ contains one of the
intervals of $s\setminus Z(F)$. This graph $G$ is locally finite. Its components $G_U$ correspond to the unbounded components $U$ of $\mathbb R^2\setminus Z(F)$. If $U$ is as in Step 2 and $A$ is the finite set of vertices $(Q,C)$ of $G_U$ with $Q\cap K\ne\varnothing$, then $G_U\setminus A$ has at least three infinite components: the union $K'$ of the squares that meet $K$ has only finitely many intervals of $\partial K'\setminus Z(F)$ on its boundary, so
each of the three unbounded components of $U\setminus K$ contains an unbounded component of $U\setminus K'$. By adding finitely many paths to $A$ and choosing a spanning tree we get a finite tree $\tau\subset G_U$ such that $G_U\setminus V(\tau)$ has at least three infinite components $C_1,C_2,C_3$.

Given $F$, let the edges of $G$ carry independent labels, uniform in $[0,1]$. Let $\mathfrak F$ be the set of edges that do not have the largest label on any cycle of $G$. $\mathfrak F$ is a forest, and $(F,\mathfrak F)$ is stationary under $\mathbb Z^2$. Call $x\in V$ a *branch vertex* if removing $x$ from its tree in $\mathfrak F$ leaves at least three infinite components.

*Suppose that with positive probability a tree $\tau$ as above exists. Then branch vertices exist with positive probability.* Given $F$, with positive probability all edges of $\tau$ have labels $<\frac12$ and all other edges with an endpoint in $V(\tau)$ have labels $>\frac12$. Then $\tau\subset\mathfrak F$: a cycle through an edge of $\tau$ leaves $\tau$ through an edge not in $\tau$ with an endpoint in $V(\tau)$, which has a larger label. Let $T$ be the tree of $\mathfrak F$ that contains $\tau$. $T\cap C_i$ is infinite.
Otherwise the set $E'$ of all edges between $C_i\setminus T$ and its complement is finite (the complement is reached only in $(T\cap C_i)\cup V(\tau)$) and non-empty. The edge of $E'$ with the smallest label is not the largest on any cycle, because a cycle that contains it contains another edge of $E'$. So it belongs to $\mathfrak F$ and joins $T$ to a vertex of $C_i\setminus T$, a contradiction. As $T$ is locally finite, $T\setminus V(\tau)$ has finitely many components, and an infinite one, $D_i$, inside each $C_i$, $i=1,2,3$.
$D_i$ is attached to $\tau$ at a vertex $a_i$. Let $x$ be the vertex of $\tau$ that lies on the three paths between $a_1,a_2,a_3$ in $\tau$. Then $D_1,D_2,D_3$ lie in different components of $T\setminus\{x\}$.

*Step 4. Branch vertices do not exist.* Let $\varphi$ be the mean number of branch vertices $(Q,C)$ with $Q=[0,1]^2$, and $V_n$ the set of vertices with $Q\subset[0,n]^2$. The mean number of branch vertices in $V_n$ is $\varphi n^2$. For each tree $T$ of $\mathfrak F$ let $T'$ be the union of the two-sided infinite simple paths in $T$. All degrees in $T'$ are $\ge2$, and branch vertices have degree $\ge3$ in $T'$. Let $\mathfrak F_n$ be the finite forest of all edges of the trees $T'$ with an endpoint in $V_n$. Its leaves
lie outside $V_n$, so their number is at most the number of edges of $G$ between $V_n$ and its complement, which is at most $4n+\#(Z(F)\cap\partial[0,n]^2)$. In a finite forest there are at most as many vertices of degree $\ge3$ as leaves. Taking means, $\varphi n^2\le Cn$ for all $n$, so $\varphi=0$.

By Steps 1–4 the probability that some component of $\mathbb R^2\setminus\bigcup\mathcal L$ has three boundary lines is $0$. $\square$

**4.2 The order.** Let $\mathcal T$ be the graph whose vertices are the components of $\mathbb R^2\setminus\bigcup\mathcal L$ and whose edges are the lines $L\in\mathcal L$ (each joins the two components that it bounds). $\mathcal T$ is connected, because a compact path meets finitely many $L$; it has no cycles, because every $L$ separates the plane; by Lemma 4.1 all degrees are $\le2$. So $\mathcal T$ is a finite or infinite path. Consequently:

(4.1) $\mathcal L=\{L_j:j\in J\}$, $J\subset\mathbb Z$ an interval, so that $L_i$, $i<j$, lie on one side of $L_j$ and $L_k$, $k>j$, on the other.

(4.2) For $x,y\notin\bigcup\mathcal L$ let $d(x,y)$ be the number of $L\in\mathcal L$ that separate $x$ from $y$; it is the distance in $\mathcal T$ of the components that contain $x$ and $y$. For any three points, one of $d(x,y),d(y,z),d(x,z)$ is the sum of the other two.

(4.3) If $\sigma$ is a segment on a line of the family, then $\#\{L\in\mathcal L:L\cap\sigma\ne\varnothing\}=\max_{x,y\in\sigma}d(x,y)$: along $\sigma$ one moves in the path $\mathcal T$ by steps to neighbours and uses exactly the edges between the two extreme vertices.

## 5. Unbounded nodal lines have density zero

**Lemma 5.1.** Assume the hypotheses of Theorem 1. For every unit vector $e$, almost surely $\frac1s\#\{L\in\mathcal L:L\cap[0,s]e\ne\varnothing\}\to0$ as $s\to\infty$.
*Proof.* $d$ satisfies the triangle inequality, $d(x,y)\le\#(Z(F)\cap[x,y])$, and $\mathbb Ed(0,e)<\infty$. By Kingman's theorem $d(0,ne)/n$ converges a.s. and in $L^1$. For every $y$, $|d(y,y+ne)-d(0,ne)|\le d(0,y)+d(ne,ne+y)$, and $d(ne,ne+y)/n\to0$ a.s. (a stationary sequence with finite mean, divided by $n$). So the limit is invariant under all translations, hence a constant $\delta(e)$. Clearly $d(0,re)/r\to\delta(e)$ also for real $r\to\infty$,
and by stationarity $d(x_r,x_r+re)/r\to\delta(e)$ in probability for arbitrary points $x_r$. Also $\delta(-e)=\delta(e)$.

*Invariance under the rotation by $2\pi/3$ (or under all rotations).* Let $e'$ be $e$ rotated by $\pi/3$. Then $e'-e$ is $e$ rotated by $2\pi/3$, and $-e'$ is $e$ rotated by $4\pi/3$. So $\delta(e)=\delta(e')=\delta(e'-e)$. Apply (4.2) to $0,ne,ne'$ and divide by $n$: $\delta(e)=2\delta(e)$, so $\delta(e)=0$.

*Invariance under the rotation by $\pi/2$.* Let $e^\perp$ be $e$ rotated by $\pi/2$, $\delta_1=\delta(e)=\delta(e^\perp)$ and $\delta_2=\delta(\frac{e+e^\perp}{\sqrt2})=\delta(\frac{e-e^\perp}{\sqrt2})$. (4.2) for $0,\,re,\,\frac r2(e+e^\perp)$ gives $\delta_1=\sqrt2\delta_2$ or $\delta_1=0$; (4.2) for $0,re,re^\perp$ gives $\sqrt2\delta_2=2\delta_1$ or $\delta_2=0$. In all cases $\delta_1=0$.

By (4.3) the number in the lemma is at most $2\max_{0\le u\le s}d(0,ue)\le2\max_{n\le s}\bigl(d(0,ne)+\#(Z(F)\cap[ne,(n+1)e])\bigr)=o(s)$ a.s. $\square$

**Remark 5.2 (what happens without symmetry; not used).** Assume only (G). Let $\delta(x)=\lim_nd(0,nx)/n$, $x\in\mathbb Q^2$ (a constant, as above). *There is $m\in\mathbb R^2$, unique up to sign, with $\delta(x)=|\langle m,x\rangle|$.* Indeed, finite sets of vertices of a path embed isometrically into $\mathbb Z$; passing to the limit and using compactness, there is $\eta:\mathbb Q^2\to\mathbb R$ with $\eta(0)=0$ and $|\eta(x)-\eta(y)|=\delta(x-y)$ for all $x,y$. If $\delta(z)=0$, then
$\eta(y+z)=\eta(y)$ for all $y$. If $\delta(z)>0$, then for every $y$ the points $\eta(y+kz)$, $k\in\mathbb Z$, have mutual distances $|k-l|\delta(z)$, so $\eta(y+kz)=\eta(y)\pm k\delta(z)$ with a sign that does not depend on $k$; it does not depend on $y$ either, because $|\eta(y+kz)-\eta(kz)|=\delta(y)$ is bounded in $k$. So $\eta(y+z)=\eta(y)+\eta(z)$. $\eta$ is additive and $|\eta(x)|\le C|x|$, so it is linear. As $|\delta(x)-\delta(y)|\le C|x-y|$, the formula holds for all $x\in\mathbb R^2$.
Consequently: if the law of $F$ is invariant under *some* rotation by an angle that is not a multiple of $\pi$, then $m=0$, and Theorem 1 holds. In general the proof below gives the conclusion of Theorem 1 for all half-planes whenever $m=0$; if $m\ne0$, there are unbounded nodal lines with positive density. We know no example of the latter under (G).

## 6. Nodal domains that meet the boundary line

In Sections 6 and 7 we assume (G) and
$$\text{either }\#\mathcal L<\infty\text{ a.s., or }\ \tfrac1s\#\{L\in\mathcal L:L\cap([0,s]\times\{0\})\ne\varnothing\}\to0\text{ a.s.}\tag{6.1}$$

**Lemma 6.1.** For $t\in\mathbb Q$ almost surely $Z(F)\cap H_t$ contains no half-line. The same for $\{x_2\le t\}$.
*Proof.* By stationarity let $t=0$. Let $P\subset\mathbb R$ be the set of $s$ such that $(s,0)$ is the endpoint of a half-line. $P$ is a stationary point process with finite intensity $\lambda$. Different half-lines are disjoint. Each of them is contained in a line $L\in\mathcal L$ and contains one of the two ends of $L$. So each $L$ contains at most two half-lines, and $\#(P\cap[0,s])\le2\#\{L\in\mathcal L:L\cap([0,s]\times\{0\})\ne\varnothing\}$. If $\#\mathcal L<\infty$, then $P$ is finite; a finite
stationary point process on $\mathbb R$ is empty. Otherwise $\#(P\cap[0,s])/s\to0$ by (6.1), while by the ergodic theorem the limit has mean $\lambda$. So $\lambda=0$. $\square$

**Lemma 6.2.** For $t\in\mathbb Q$ almost surely no unbounded component of $\{x\in H_t:F(x)\ne0\}$ meets $\ell_t$. The same for $\{x_2\le t\}$.
*Proof.* *At most one unbounded component meets $\ell_t$.* Suppose $U_1\ne U_2$ are two such components and $u_i\in U_i\cap\ell_t$. By Lemma 3.1 with $D=H_t$ some component $\Gamma$ of $Z(F)\cap H_t$ separates $u_1$ from $u_2$ in $H_t$. $\Gamma$ meets the segment $[u_1,u_2]\subset\ell_t$; so by Lemma 6.1 it is a compact arc with two endpoints on $\ell_t$. Then $H_t\setminus\Gamma$ has one bounded and one unbounded component. The sets $U_1,U_2$ are connected, unbounded and disjoint from $\Gamma$; so both are in the unbounded
component, a contradiction.
*None.* Let $T_\pm$ be the event that exactly one unbounded component of $\{x\in H_t:F(x)\ne0\}$ meets $\ell_t$ and that $\pm F>0$ on it. $T_+$ and $T_-$ are invariant under horizontal shifts, so they have probability $0$ or $1$ (3.2). They are disjoint, and $\mathbb P(T_+)=\mathbb P(T_-)$ because $-F$ has the law of $F$. So both have probability $0$. $\square$

## 7. No unbounded nodal line in a half-plane

**Lemma 7.1.** Almost surely no $L\in\mathcal L$ is contained in a half-plane $\{x_2\ge t\}$ or $\{x_2\le t\}$, $t\in\mathbb R$.
*Proof.* It suffices to consider upper half-planes, because $F(-\,\cdot)$ has the law of $F$. For $L\in\mathcal L$ let $b(L)=\inf_Lx_2$, $\mathcal M=\{L\in\mathcal L:b(L)>-\infty\}$. For $L\in\mathcal M$ let $A(L)$ be the side of $L$ that contains $\{x_2<b(L)\}$, and $\hat L$ the closed other side; $\hat L\subset\{x_2\ge b(L)\}$. Suppose $\mathbb P(\mathcal M\ne\varnothing)>0$. The numbers $\inf_{\mathcal M}b$ and $\sup_{\mathcal M}b$ are equivariant in the sense of 3.3 (put them equal to $\infty$ if $\mathcal M=\varnothing$). So almost surely
on $\{\mathcal M\ne\varnothing\}$
$$\inf_{L\in\mathcal M}b(L)=-\infty,\qquad\sup_{L\in\mathcal M}b(L)=+\infty.\tag{7.1}$$
If $\mathcal L$ is finite, this is a contradiction. In general we use the order (4.1). For $L_j\in\mathcal M$ either all $L_i$, $i<j$, are in $A(L_j)$ and all $L_k$, $k>j$, in $\hat L_j$, or conversely; let $J_1$ and $J_2$ be the disjoint sets of indices $j$ with $L_j\in\mathcal M$ of the first and second kind (if $J$ has one element, (7.1) is a contradiction). If $j\in J_1$ and $k>j$, then $L_k\subset\hat L_j$. So $L_k\in\mathcal M$, $b(L_k)\ge b(L_j)$, and $A(L_k)\supset A(L_j)$, so $k\in J_1$. Thus $J_1$ is an up-set of $J$ on
which $b(L_j)$ is non-decreasing in $j$; in the same way $J_2$ is a down-set on which it is non-increasing. If $J_1$ is empty or has a least element, and $J_2$ is empty or has a greatest element, then $\inf_{\mathcal M}b>-\infty$, against (7.1). By symmetry let $J_1$ be non-empty without least element. Then $J$ is unbounded below, $J_1=J$ and $J_2=\varnothing$. So $\mathcal M=\mathcal L$, $b(L_j)$ is non-decreasing in $j\in J$, and by (7.1) $J=\mathbb Z$ and $b(L_j)\to\pm\infty$ as $j\to\pm\infty$. Hence
*the set $\mathfrak B=\{b(L):L\in\mathcal M\}\subset\mathbb R$ is almost surely locally finite.*

By vertical stationarity $\mathbb P(u\in\mathfrak B)$ does not depend on $u\in\mathbb R$, and $\int_0^1\mathbb P(u\in\mathfrak B)du$ is the mean Lebesgue measure of $\mathfrak B\cap[0,1]$, which is $0$. So $\mathbb P(0\in\mathfrak B)=0$. As $\mathfrak B$ is locally finite, $\mathbb P(\mathfrak B\cap[0,\varepsilon]\ne\varnothing)\to0$ as $\varepsilon\to0$. But the event $\{\mathfrak B\cap[0,\varepsilon]\ne\varnothing\}$ is invariant under horizontal shifts, so its probability is $0$ or $1$ (3.2). So it is $0$ for some $\varepsilon>0$, and by
vertical stationarity $\mathfrak B=\varnothing$ almost surely, a contradiction. $\square$

## 8. Proofs of Theorems 1 and 2 and of Corollary 3

*Theorems 1 and 2.* After a rotation of the coordinates $H=H_{t}$ (the hypotheses are not affected). Under the hypotheses of Theorem 1, (6.1) holds by Lemma 5.1. Under those of Theorem 2 it holds because every component of $\mathbb R^2\setminus\bigcup\mathcal L$ contains an unbounded component of $\mathbb R^2\setminus Z(F)$ if $\mathcal L\neq\varnothing$, so $\#\mathcal L$ is finite. Under the last condition in Theorem 2, by Severo's theorem $\{F\ge0\}$ and $\{F\le0\}$ have at most one unbounded component each.

Let first $t\in\mathbb Q$, and suppose that $U$ is an unbounded component of $\{x\in H_t:F(x)\ne0\}$. By Lemma 6.2, a.s. $U\cap\ell_t=\varnothing$. So $U$ is a component of $\mathbb R^2\setminus Z(F)$ contained in the interior of $H_t$. Let $B$ be the component of $\mathbb R^2\setminus\bar U$ that contains $\{x_2<t\}$. As in the proof of Lemma 3.1, $\partial B$ is contained in one component $\Gamma$ of $Z(F)$, $\Gamma\subset\bar U$, and $\Gamma$ separates $B$ from $U$. If $\Gamma$ were a loop, $B$ or $U$ would be
bounded. So $\Gamma\in\mathcal L$ and $\Gamma\subset\bar U\subset H_t$, which contradicts Lemma 7.1. So a.s. all components of $\{x\in H_t:F(x)\ne0\}$ are bounded, for all $t\in\mathbb Q$. For real $t$ choose a rational $t'<t$: every component of $\{x\in H_t:F(x)\ne0\}$ is contained in one of $\{x\in H_{t'}:F(x)\ne0\}$.

*Level lines.* For $a\ne0$ every component of $\{x\in H:F(x)=a\}$ is contained in a component of $\{x\in H:F(x)\ne0\}$. For $a=0$ and $t\in\mathbb Q$ the components of $Z(F)\cap H_t$ are loops, compact arcs, half-lines (excluded by Lemma 6.1) and proper lines (excluded by Lemma 7.1); for real $t$ argue as before. $\square$

*Corollary 3 (i).* Let $\ell=\ell_t$ be the common boundary of the closed half-planes $H,H'$, and let $U$ be an unbounded component of $\mathbb R^2\setminus Z(F)$. If $U\cap\ell$ were bounded, it would be a finite union of intervals (or empty). Every component of $U\cap H$ and of $U\cap H'$ that meets $\ell$ contains one of these intervals, and one that does not meet $\ell$ is equal to $U$. So $U\cap H$ and $U\cap H'$ would have finitely many components, all bounded by Theorem 1 or 2, and $U$ would be bounded. The argument for $L\in\mathcal L$ is the same.

*(ii).* Let $E(x)=\exp_p(x/n)$ and $g_n=f_n\circ E$. In normal coordinates the great circle $\partial S$ is a line through $0$; choose the coordinates so that $E^{-1}(S)$ is $H=\{x_2\ge0\}$ near $0$. For fixed $R$, $g_n$ converges in law in $C^2(\{|x|\le R+1\})$ to the random plane wave $F$. For a function $G$ let $\mathcal D_R(G)$ be the event that the component of $\{x\in H,|x|\le R:G(x)\ne0\}$ that contains $0$ meets $\{|x|=R\}$. Almost surely $\nabla F\ne0$ on $Z(F)$, $Z(F)$ is transversal to $\partial H$ and to $\{|x|=R\}$, and
$F\neq0$ at $0$ and $(\pm R,0)$; so $\mathcal D_R$ is stable under small perturbations of $F$ in $C^1$, and $\mathbb P(\mathcal D_R(g_n))\to\mathbb P(\mathcal D_R(F))$. For large $n$, $D_n\ge4R/n$ implies $\mathcal D_R(g_n)$. Hence $\limsup_n\mathbb P\{D_n\ge4R/n\}\le\mathbb P(\mathcal D_R(F))$. The events $\mathcal D_R(F)$ decrease as $R$ grows, and on their intersection the component of $\{x\in H:F(x)\neq0\}$ that contains $0$ is unbounded. By Theorem 1 $\mathbb P(\mathcal D_R(F))\to0$. $\square$

*Remark.* The proofs of Theorems 1 and 2 use only the following properties of $F$: stationarity; ergodicity of the shifts in every direction; $-F\sim F$; the regularity in 3.1 with finite mean numbers of zeros on segments; and the rotation symmetry or $\#\mathcal L<\infty$. Without $-F\sim F$ the same argument shows that $\{x\in H:F(x)>0\}$ and $\{x\in H:F(x)<0\}$ do not both have unbounded components.

## 9. Proof of Theorem 4

Let $\rho$ be as in Theorem 4. (G) holds. Let $\mathcal B(x,R)$ be the closed disc, and $M_R$ the maximal number of pairwise non-overlapping arcs of $Z(F)$ of span $R$ (distance of the endpoints), each with an endpoint $x\in\mathcal B(0,R)$ and contained in $\mathcal B(x,R)$. By Theorem 2 of `nodal-large-components` (level $u=0$) there are $c\in(0,1]$ and $C$, depending only on $a,b$, with $\mathbb EM_R^2\le CR^{2-2c}$ for $R\ge1$. In this section $C$ changes from line to line and depends only on $a,b$.

**9.1 Nodal lines.** For $x\in Z(F)\cap\partial H$ let $\Gamma_x$ be the component of $Z(F)\cap H$ that contains $x$. Let $\lambda_R$ be the mean number of $x\in Z(F)\cap([0,1]\times\{0\})$ with $\Gamma_x\not\subset\mathcal B(x,R)$. Then
$$\lambda_R\le CR^{-c}\qquad(R\ge1).\tag{9.1}$$
Indeed, let $x\in[-R,R]\times\{0\}$ be such a point. The part of $\Gamma_x$ from $x$ to its first point at distance $R$ from $x$ is an arc of span $R$ contained in $\mathcal B(x,R)$. Arcs in different components are disjoint, and a component of $Z(F)\cap H$ contains at most two points of $\partial H$. So there are at most $2M_R$ such points, and $R\lambda_R\le2\mathbb EM_R\le CR^{1-c}$.
If a component of $Z(F)\cap H$ meets $[0,1]\times\{0\}$ at $x$ and has diameter $>2R$, it is not contained in $\mathcal B(x,R)$. So the probability of this is at most $\lambda_R$, which proves (i).

**9.2 Nodal domains; two signs do not coexist.** For $s\in\mathbb R$, $R\ge1$ let $Q_R(s)=[s-R,s+R]\times[0,R]$ and let $\partial^*Q_R(s)$ be the union of its left, right and upper side. Let $\mathcal A^s_\pm(R)$ be the event that a component of $\{x\in Q_R(s):\pm F(x)>0\}$ meets both $[s-1,s+1]\times\{0\}$ and $\partial^*Q_R(s)$. By symmetry and stationarity $a(R):=\mathbb P(\mathcal A_+^s(R))=\mathbb P(\mathcal A_-^s(R))$ does not depend on $s$; it is non-increasing in $R$.
If the component of $\{x\in H:F(x)\ne0\}$ that contains $0$ has diameter $>3R$, it is not contained in $Q_R(0)$, and $\mathcal A^0_+(R)\cup\mathcal A_-^0(R)$ occurs. So
$$\mathbb P\{\text{the component of }0\text{ in }\{x\in H:F(x)\ne0\}\text{ has diameter}>3R\}\le2a(R).\tag{9.2}$$

*Claim.* Let $m\ge1$, $s,s'\in[0,m]$, $R\ge4m+8$. On $\mathcal A_+^s(R)\cap\mathcal A_-^{s'}(R)$ there is $x\in Z(F)\cap([-1,m+1]\times\{0\})$ with $\Gamma_x\not\subset\mathcal B(x,\frac R5)$.
*Proof.* (We may take $m,R$ rational.) Let $Q=Q_{R/2}(\frac m2)$. Then $Q\subset Q_R(s)\cap Q_R(s')$, $Q$ is disjoint from $\partial^*Q_R(s)$ and $\partial^*Q_R(s')$, and $[-1,m+1]\times\{0\}$ is contained in its lower side. So $Q$ contains a path in $\{F>0\}$ from a point $p_+\in[s-1,s+1]\times\{0\}$ to $\partial^*Q$ and a path in $\{F<0\}$ from a point $p_-\in[s'-1,s'+1]\times\{0\}$ to $\partial^*Q$. By Lemma 3.1 with $D=Q$ a component $\Gamma$ of $Z(F)\cap Q$ separates $p_+$ from $p_-$ in $Q$.
It meets the segment $[p_+,p_-]$ at a point $x$. If $\Gamma\cap\partial^*Q=\varnothing$, then the two paths and the connected set $\partial^*Q$ would join $p_+$ to $p_-$ off $\Gamma$. So $\Gamma\subset\Gamma_x$ contains a point of $\partial^*Q$. Its distance from $x$ is at least $\frac R2-\frac m2-1\ge\frac R4$. $\square$

Hence, by (9.1), for every finite set $\Sigma\subset[0,m]$ and $R\ge4m+8$
$$\mathbb P\bigl(\mathcal A_+^s(R)\cap\mathcal A_-^{s'}(R)\text{ for some }s,s'\in\Sigma\bigr)\le C\,m\,R^{-c}.\tag{9.3}$$

**9.3 Mixing.** For $x\ne y$ the vector $(F(x),\nabla F(x),F(y),\nabla F(y))$ is non-degenerate: otherwise $(\alpha+i\langle\beta,\omega\rangle)e^{i\langle x,\omega\rangle}+(\alpha'+i\langle\beta',\omega\rangle)e^{i\langle y,\omega\rangle}=0$ on a circle $|\omega|=r>0$ with real $(\alpha,\beta,\alpha',\beta')\ne0$. Both terms are entire functions of the angle; on a suitable vertical line in the complex angle plane $e^{i\langle y-x,\omega\rangle}$ grows doubly exponentially, the other factors at most exponentially; so all coefficients vanish. Moreover
$|\partial^\alpha\kappa(x)|\le C|x|^{-1/2}$ for $|\alpha|\le2$, because $\kappa(x)=\int J_0(|\omega||x|)d\rho(\omega)$. $\mathcal A^s_+(R)$ is a topological event in the rectangle $Q_R(s)$, whose lower side is divided by the points $(s\pm1,0)$. So by Corollary 1.2 of Beliaev–Muirhead–Rivera, for $R\ge1$ and $|s-s'|\ge v\geq v_0$, $v\ge4R$,
$$|\mathbb P(\mathcal A_+^s(R)\cap\mathcal A_+^{s'}(R))-a(R)^2|\le CR^4v^{-1/2}.\tag{9.4}$$

**9.4 Halving.** Let $A=12/c$, $R_{j+1}=R_j^A$ with a large $R_0$, $a_j=a(R_j)$. We show
$$a_{j+1}\le\tfrac12a_j+CR_j^{-1/2}.\tag{9.5}$$
Let $k=\lceil R_j\rceil$, $v=R_j^{10}$, $s_i=iv$ for $1\le i\le k$, $m=kv\le2R_j^{11}$; then $R_{j+1}\ge R_j^{12}\geq4m+8$. Let $N$ be the number of $i\le k$ for which $\mathcal A_+^{s_i}(R_j)$ occurs. $\mathbb EN=ka_j$, and by (9.4) $\operatorname{Var}N\le ka_j+Ck^2R_j^{4-5}$. So $\mathbb E|N-ka_j|\le k^{1/2}+CkR_j^{-1/2}\le CkR_j^{-1/2}$.
Let $S_\pm$ be the event that $\mathcal A_\pm^{s_i}(R_{j+1})$ occurs for some $i\le k$. $\mathbb P(S_+)=\mathbb P(S_-)$, and by (9.3) $\mathbb P(S_+\cap S_-)\le CR_j^{11}R_{j+1}^{-c}=CR_j^{-1}$. So $\mathbb P(S_+)\le\frac12+CR_j^{-1}$. As $\mathcal A_+^{s_i}(R_{j+1})\subset\mathcal A_+^{s_i}(R_j)\cap S_+$,
$$ka_{j+1}\le\mathbb E[N\mathbf 1_{S_+}]\le ka_j\mathbb P(S_+)+\mathbb E|N-ka_j|\le\tfrac12ka_j+CkR_j^{-1/2},$$
which is (9.5). As $R_j=R_0^{A^j}$, (9.5) gives $a_j\le C2^{-j}$. If $R_j\le R\le R_{j+1}$, then $\log R\le A^{j+1}\log R_0$, so $a(R)\le a_j\le C(\log R)^{-\log2/\log A}$. With (9.2) this proves (ii), with the exponent $\min(c,\log2/\log(12/c))$. $\square$

## 10. Bearing on the question, and what stays open

*What is new for N093 (a).* For the random plane wave it is not known whether there are unbounded nodal domains, nor that there are only finitely many of them (the uniqueness theorem of Severo needs spectral mass near $0$; he remarks that uniqueness for the monochromatic wave is open). The earlier result (Muirhead–Rivera–Vanneuville) excludes unbounded components that meet the boundary of a half-plane. Theorem 1 excludes all unbounded components in a half-plane, and Theorem 4 gives rates. For fields with spectral mass near $0$ (Theorem 2) no symmetry is needed.

*Consequences for the plane.* If the random plane wave has unbounded nodal domains, then: they are linearly ordered, each has at most two unbounded boundary lines (Lemma 4.1); the unbounded nodal lines have density zero (Lemma 5.1); each of them crosses every given line infinitely often, and none is contained in a half-plane.

*Why the method stops here.* The uniform spanning tree of $\mathbb Z^2$ and its dual tree are stationary and mixing, have the same law up to a translation, are invariant under the rotation by $\pi/2$, and are both infinite in the plane; in half-planes both have only finite components (Klausen–Kravitz). Häggström and Mester constructed coexistence in the plane with uniform finite energy. So in the plane stationarity, symmetry, planarity and qualitative mixing are not sufficient. Klausen and Kravitz ask whether finite-range dependence with finite energy is sufficient.

*The missing step for the plane wave.* It suffices to find $\varepsilon>0$ and arbitrarily large $r$ with $\lim_{R\to\infty}\mathbb P\{\text{some component of }\{F>0\}\text{ meets }\mathcal B(0,r)\text{ and leaves }\mathcal B(0,R)\}\le1-\varepsilon$: if there were an unbounded component, this limit would tend to $1$ as $r\to\infty$. For fields whose spectral measure is comparable to that of a nonnegative covariance this is done in `nodal-domain-bounded`.

*Rates.* In critical percolation the probabilities in Theorem 4 (i), (ii) decay like $R^{-1}$ and $R^{-1/3}$. A lower bound for (ii) with the segment $[0,1]\times\{0\}$ instead of $0$ is $\frac1{4R}$: with probability $\frac12$ the square $[0,R]^2$ is crossed vertically by $\{F>0\}$ (duality, rotation by $\pi/2$, $-F\sim F$), and the crossing starts at one of at most $R+1$ unit segments. A power bound in (ii) would need that the number of disjoint nodal arcs that join $[0,R]\times\{0\}$ to distance $CR$ in $H$ has small mean for some constant $C$; we only have $R^{1-c}$.

## 11. Literature and verdict

**Closest earlier result.** S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), no. 5, 1785–1829, arXiv:2010.11770, Section 4.2 (read): slabs, quarter-planes and half-planes for fields with the symmetries of the square and $\kappa\to0$, the random plane wave included. For half-planes and quarter-planes only components that meet the boundary are treated; they write that they believe that there are no unbounded components at all in a quarter-plane. Their proof is different
(Harris' argument; reflections and translations of nodal lines). No rates.

Read: F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (12 February 2026, version 2; introduction, Section 2, questions): for a translation-invariant ergodic edge percolation on $\mathbb Z^2$ with almost surely finitely many infinite clusters, the restrictions of the primal and of the dual process to a half-plane do not both have infinite clusters. Á. Timár, *Parabolic-hyperbolic dichotomy through half-plane coexistence*, arXiv:2603.13642
(March 2026; statements): extension to unimodular planar maps, under the condition (A) finitely many infinite clusters or (B) insertion and deletion tolerance. F. Severo, IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262. O. Häggström, P. Mester, *Some two-dimensional finite energy percolation processes*, Electron. Commun. Probab. 14 (2009), arXiv:1011.2872 (abstract). D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), 2845–2893, DOI 10.1214/20-AOP1438 (Section 1.3).
Quoted from memory: R. M. Burton, M. Keane, *Topological properties of infinite clusters in stationary two-dimensional site percolation*, Israel J. Math. 76 (1991), 299–316; R. Lyons, Y. Peres, *Probability on Trees and Networks*.

Searched on arXiv (22 December 2026): "without FKG" (4), "half-plane" with nodal and Gaussian (0), "half-plane" with percolation and "Gaussian field" (0), "random plane wave" with unbounded (0) and with percolation (2), "monochromatic random wave" with percolation (3), coexistence with "half-plane" and percolation (2: the two papers above). No result on unbounded nodal domains of the plane wave.

- Theorem 1: **PARTLY KNOWN.** For fields with the symmetries of the square and $\kappa\to0$ the statement on components that meet $\partial H$ (Lemma 6.2) is due to Muirhead, Rivera and Vanneuville. New as far as we can tell: the components in the interior of $H$ (Lemma 7.1), hence Corollary 3(i); the weaker hypotheses. The arguments of Lemma 6.2 (uniqueness of the component at the boundary) and of equivariant extremal heights are close to Klausen–Kravitz; their finiteness hypothesis, unknown for the plane wave, is replaced here by symmetry (order of the unbounded lines, density zero by the triangle argument, local finiteness of the heights).
- Theorem 2: adaptation of the theorem of Klausen and Kravitz to smooth fields, combined with Severo's theorem. New as a statement, not as an idea.
- Corollary 3(ii): new as a statement; it follows already from the theorem of Muirhead, Rivera and Vanneuville, because the component of $p$ meets the boundary.
- Theorem 4: **NEW AS FAR AS WE CAN TELL**; it depends on the companion target.

## 12. Steps an auditor should attack hardest

1. Lemma 4.1, Step 2 (the embedding of $K_{3,3}$; two tails of the same line may belong to different components) and Step 3 (why $T\cap C_i$ is infinite).
2. (4.2) and Lemma 5.1: $\delta(e)$ is constant because *translations* are ergodic; rotation invariance is used only to compare directions. (The field $\cos(\langle x,e\rangle+\phi)$ with random $e$ and $\phi$ is stationary and isotropic, has parallel nodal lines, and is excluded because translations are not ergodic. It is not Gaussian; the field $\xi\cos\langle x,e\rangle+\eta\sin\langle x,e\rangle$ with fixed $e$ violates (G).)
3. Lemma 6.1: at most two half-lines on every $L\in\mathcal L$; half-lines of $Z(F)\cap H_t$ are pairwise disjoint also if they lie on the same $L$.
4. Lemma 7.1: the order argument that makes $\mathfrak B$ locally finite. Without local finiteness the $0$–$1$ law gives no contradiction (a dense countable random set).
5. Section 8: a component of $\{x\in H_t:F(x)\ne0\}$ that does not meet $\ell_t$ has an unbounded boundary line inside $H_t$.
6. Section 9: (9.1) uses the companion theorem for arcs that start on $\partial H$; (9.4) for the plane wave ($\kappa$ decays only like $|x|^{-1/2}$).

## 13. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial result: half-planes (complement to a theorem of Muirhead, Rivera and Vanneuville).}

Let $F$ be a centred stationary Gaussian field on $\R^2$ with spectral measure $\rho$, $\int|\lambda|^6d\rho<\infty$, $\rho(\ell)=0$ for every line $\ell$. Assume that $F$ is isotropic (or only that its law is invariant under the rotation by $\pi/2$). The random plane wave is an example. No assumption is made on the sign or on the decay of the covariance.
\begin{itemize}
\item[(5)] For every half-plane $H$, almost surely all connected components of $\{x\in H:F(x)\ne0\}$ and all level lines of $F$ in $H$ are bounded. Hence an unbounded nodal domain of $F$ in the plane, if there is one, meets every given line in an unbounded set.
\item[(6)] Let $\rho$ be supported in an annulus $0<a\le|\lambda|\le b$. The component of $\{x\in H:F(x)\ne0\}$ that contains a given point of $\partial H$ has diameter larger than $R$ with probability at most $C(\log R)^{-c}$. A given unit segment of $\partial H$ is joined to distance $R$ by a nodal line in $H$ with probability at most $CR^{-c}$.
\end{itemize}
The same statement (5) holds without symmetry if $\rho$ has eight moments and a density bounded below near $0$.
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{Order.} By an amenability argument an unbounded nodal domain has at most two ends. So the unbounded nodal lines are linearly ordered. If $d(x,y)$ is the number of unbounded nodal lines that separate $x$ from $y$, then for any three points one of the three distances is the sum of the other two.
\item \emph{Density zero.} By the ergodic theorem $d(0,ne)/n$ tends to a constant $\delta$, which by isotropy does not depend on the direction $e$. For the vertices of a large equilateral triangle the first step gives $\delta=2\delta$. So $\delta=0$.
\item \emph{The boundary.} A nodal line that starts on $\partial H$ and goes to infinity in $H$ carries one of the two ends of an unbounded nodal line. By the second step such starting points have density zero on $\partial H$, so by stationarity there are none. Hence at most one unbounded component of $\{x\in H:F(x)\ne0\}$ meets $\partial H$. Its sign is invariant under shifts along $\partial H$. As $F$ and $-F$ have the same law and the shifts are ergodic, there is no such component.
\item \emph{The interior.} For unbounded nodal lines contained in $\{x_2>t\}$ for some $t$, the numbers $\inf x_2$ form, by the order, a locally finite set. It is invariant under horizontal shifts, hence deterministic, and stationary under vertical shifts, hence empty.
\item \emph{Rates.} The bound for the number of long nodal lines in the note on N091 gives the second statement of (6). So at large scales the two signs do not coexist near a boundary segment. Comparing many distant places one finds that the probability in (6) is halved when $R$ is replaced by $R^A$.
\end{itemize}

\noindent\emph{Novelty and credit.} For fields with the symmetries of the square and covariance tending to $0$, Muirhead, Rivera and Vanneuville \cite{MRV23} proved that no unbounded component of $\{F\ge0\}$ or $\{F\le0\}$ in $H$ meets $\partial H$. New are the components in the interior of $H$ (and so the second sentence of (5)), the version without symmetry, and the rates (6). Klausen and Kravitz \cite{KK26} proved, without the FKG inequality, that infinite primal and dual clusters of a percolation process on $\Z^2$ do not coexist in a half-plane if the number of infinite clusters is finite. For the random plane wave this hypothesis is not known; here it is replaced by symmetry. In the whole plane the corresponding statement for general stationary processes is false (uniform spanning tree), and the question for the plane wave remains open.
```

Bibliography entry to add: `KK26`: F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026).
