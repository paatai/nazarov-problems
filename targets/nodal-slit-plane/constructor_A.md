Curated by Paata Ivanisvili

# N093. In the plane cut along a ray all nodal domains are bounded: planar Gaussian fields with a rotation symmetry, the random plane wave included

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), part (a), $m=2$. Target `nodal-slit-plane`. Constructor A. Started 01:10 PT, 22 December 2026; general version 01:40 PT.

**Status: PROVED (partial answer to part (a); it covers the random plane wave).** Let $F$ be a smooth stationary Gaussian field on $\mathbb R^2$ whose spectral measure has no atoms and whose law is invariant under *some* rotation by an angle that is not a multiple of $\pi$ (isotropic fields, fields with the symmetries of the square). Then almost surely no path to infinity on which $F$ does not change sign has a bounded argument.
Hence, almost surely and simultaneously for all rays $r$, all components of $\{x\notin r:F(x)\ne0\}$ are bounded. If the law is also invariant under a reflection, every path to infinity in a nodal domain winds around every point infinitely often in both directions. Nothing is assumed about the sign or the decay of the covariance.

**Known before.** Muirhead, Rivera and Vanneuville (Ann. Probab. 51 (2023), Section 4.2), for fields with the symmetries of the square and covariance tending to $0$, the random plane wave included: slabs contain no unbounded nodal line; no unbounded component of $\{F\ge0\}$ or $\{F\le0\}$ in a half-plane, and no unbounded nodal line in a quarter-plane, *meets the boundary*. All this is contained in Theorem 2.
**Not claimed:** that the nodal domains in the whole plane are bounded. The soft properties used here do not exclude an analogue of the uniform spanning tree, which is infinite and whose branches wind without bound (Section 8).

---

## 1. Claims

$F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$ (finite, nonzero, symmetric): $\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$.

**(R)** $\int|\omega|^6d\rho<\infty$; $\rho$ has no atoms; there is $\alpha\in\mathbb R\setminus\pi\mathbb Z$ such that the law of $F$ (equivalently, $\rho$) is invariant under the rotation by $\alpha$ about $0$.

Examples: every isotropic $F$ with $\rho(\{0\})=0$ and $\int|\omega|^6d\rho<\infty$, in particular the random plane wave ($\rho$ uniform on the unit circle); fields with the symmetries of the square or of the regular triangle.

$Z(F)=\{F=0\}$. A *path to infinity* is a continuous $\gamma:[0,\infty)\to\mathbb R^2$ with $|\gamma(t)|\to\infty$. For $x\in\mathbb R^2$ let $\vartheta_x(t)$ be a continuous branch of $\arg(\gamma(t)-x)$, defined for large $t$. A *ray* is a closed half-line $\{x+se:s\ge0\}$, $|e|=1$.

> **Theorem 1.** Assume (R). Almost surely, for every path to infinity $\gamma$ contained in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$ and for every $x\in\mathbb R^2$: $\limsup_{t\to\infty}\vartheta_x(t)$ and $\liminf_{t\to\infty}\vartheta_x(t)$ are infinite (each is $+\infty$ or $-\infty$). In particular $\vartheta_x$ is unbounded.
> If the law of $F$ is also invariant under the reflection in some line (for instance, if $F$ is isotropic or has the symmetries of the square), then almost surely for all such $\gamma$ and $x$
> $$\limsup_{t\to\infty}\vartheta_x(t)=+\infty,\qquad\liminf_{t\to\infty}\vartheta_x(t)=-\infty.$$

> **Theorem 2.** Assume (R). Almost surely, simultaneously for all rays $r$: all components of $\mathbb R^2\setminus(Z(F)\cup r)$ are bounded, and for all $a\in\mathbb R$ all components of $\{F=a\}\setminus r$ are bounded.
> In particular, simultaneously for all closed half-planes $D$ and all closed sectors $D$ of angle $<2\pi$ (quarter-planes, three-quarter planes), all components of $\{x\in D:F(x)\ne0\}$ are bounded.
> If the law of $F$ is also invariant under a reflection, then almost surely, simultaneously for all injective paths to infinity $\zeta$ whose argument about some point is bounded above or bounded below (rays, spirals), every path to infinity in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$ meets $\zeta$.

> **Corollary 3.** Let $f_n$ be the random spherical harmonic of degree $n$ (covariance $P_n(\cos d(x,y))$), $\sigma\subset\mathbb S^2$ a great-circle arc of length $l\in(0,\pi)$ with endpoint $p$, $q_n\notin\sigma$ the point at distance $\frac1n$ from $p$ on the great circle that contains $\sigma$, and $D_n$ the diameter of the component of $\{x\in\mathbb S^2\setminus\sigma:f_n(x)\ne0\}$ that contains $q_n$. Then $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb P\{D_n\ge R/n\}=0$.

Without the cut $\sigma$ the statement of Corollary 3 is equivalent to a positive answer to part (a) for the random plane wave, which is open.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 1 | [proved], Sections 3–6; self-contained |
| Theorem 2, Corollary 3 | [proved], Section 7 |
| boundedness in the whole plane for the random plane wave | open, not claimed |

## 3. Preliminaries

Assume (R).

**3.1 Regularity.** $F\in C^2$ a.s. $\rho$ is not carried by a line through $0$: by the rotation symmetry it would then be carried by the intersection of two different lines through $0$, i.e. by $\{0\}$, but it has no atoms. So $\mathbb E(\partial_eF)^2=\int\langle\omega,e\rangle^2d\rho>0$ for all $e$; as $F(0)$ is independent of $\nabla F(0)$, the vector $(F(0),\nabla F(0))$ is non-degenerate. By Bulinskaya's lemma and Rice's formula, almost surely $\nabla F\ne0$ on $Z(F)$, and $F$ has only simple zeros on each curve of a fixed countable
family of lines and circles; the mean number of zeros on a curve of the family is at most $C$ times its length. So $Z(F)$ is a locally finite disjoint union of *loops* (Jordan curves) and *proper lines* (closed sets homeomorphic to $\mathbb R$). Let $\mathcal L$ be the set of proper lines in $Z(F)$. Every $L\in\mathcal L$ cuts the plane into two domains, both unbounded.

**3.2 Ergodicity.** $\rho$ has no atoms. So the translations of $\mathbb R^2$ act ergodically (Maruyama): *a translation-invariant event has probability $0$ or $1$, and a translation-invariant random variable is almost surely constant.* The law of $F$ is invariant under $F\mapsto-F$.

**Lemma 3.1 (separation).** If $x,y\in\mathbb R^2\setminus Z(F)$ lie in different components of $\mathbb R^2\setminus Z(F)$, then some component $\Gamma$ of $Z(F)$ separates $x$ from $y$.
*Proof.* Let $V$ be the component of $\mathbb R^2\setminus Z(F)$ that contains $x$, and $B$ the component of $\mathbb R^2\setminus\bar V$ that contains $y$. The boundary $\partial B$ is non-empty and contained in $Z(F)\cap\bar V$. Let $\Gamma$ be a component of $Z(F)$ that meets $\partial B$ at $p$. Near $p$ one side of $\Gamma$ belongs to $V$ and the other to $B$. As $F\ne0$ near $\Gamma$ off $\Gamma$, the same is true along all of $\Gamma$, and $\Gamma\subset\bar V$, so
$\Gamma\cap B=\varnothing$. If another component $\Gamma'$ also met $\partial B$, we could go from $\Gamma$ to $\Gamma'$ inside $V$, cross $\Gamma'$, return to $\Gamma$ inside $B$ and cross $\Gamma$: a closed curve that crosses $\Gamma$ exactly once. This is impossible, because $\Gamma$ cuts the plane into two sides. So $\partial B\subset\Gamma$, and every path from $y\in B$ to $x\notin B$ meets $\Gamma$. $\square$

**Lemma 3.2.** Almost surely, if $\mathbb R^2\setminus Z(F)$ has an unbounded component, then $\mathcal L\ne\varnothing$.
*Proof.* If $\mathcal L=\varnothing$, then by Lemma 3.1 there is at most one unbounded component, because two of them would be separated by a loop. Let $T_\pm$ be the event that $\mathcal L=\varnothing$ and that there is an unbounded component on which $\pm F>0$. $T_+$ and $T_-$ are disjoint, translation-invariant and have the same probability. So both have probability $0$. $\square$

## 4. Unbounded nodal lines are linearly ordered

**Lemma 4.1.** Almost surely every component of $\mathbb R^2\setminus\bigcup\mathcal L$ has at most two boundary lines.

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

**4.2 The order of the lines.** Let $\mathcal T$ be the graph whose vertices are the components of $\mathbb R^2\setminus\bigcup\mathcal L$ and whose edges are the lines $L\in\mathcal L$ (each joins the two components that it bounds). $\mathcal T$ is connected, because a compact path meets finitely many $L$; it has no cycles, because every $L$ separates the plane; by Lemma 4.1 all degrees are $\le2$. So $\mathcal T$ is a finite or infinite path. Hence $\mathcal L=\{L_j:j\in J\}$, $J\subset\mathbb Z$ an interval, so that for $i<j<k$ in $J$ the line $L_j$ separates $L_i$ from $L_k$.

**4.3 The order of the ends.** An *end* $E$ of $L\in\mathcal L$ is one of its two paths to infinity (defined up to a bounded part). For $R>0$ let $S_R=\{|x|=R\}$, $A_R=\{|x|\ge R\}$. If $L$ meets $\{|x|<R\}$, the *tail* of $E$ at $R$ is the part of $L$ from its last point on $S_R$ to infinity along $E$. Tails of different ends are disjoint, and each meets $S_R$ only in its starting point.

*Claim.* The ends of all $L_j$ can be labelled $E_j^1,E_j^2$ so that for all $p\le q$ in $J$ and all $R$ such that $L_p,\dots,L_q$ meet $\{|x|<R\}$, the starting points of the tails at $R$ have on $S_R$ the counterclockwise cyclic order
$$E_p^1,\ E_{p+1}^1,\ \dots,\ E_q^1,\ E_q^2,\ \dots,\ E_{p+1}^2,\ E_p^2.\tag{4.1}$$
*Proof.* Let $i\ne j$. The two tails of $L_j$ cut $A_R$ into two regions $\Pi_1,\Pi_2$. $L_j\cup\{\infty\}$ is a Jordan curve on the sphere $\mathbb R^2\cup\{\infty\}$, and near $\infty$ it consists of the two tails. So near $\infty$ the two sides of $L_j$ coincide with $\Pi_1$ and $\Pi_2$. $L_i$ lies on one side of $L_j$. So near $\infty$ both tails of $L_i$ lie in the same region $\Pi_\nu$, and as they do not meet the tails of $L_j$, they lie in it completely. Thus both tails of $L_i$ start in the same of the two arcs into which the tails of $L_j$
cut $S_R$; and for $i<j<k$ the tails of $L_i$ and those of $L_k$ start in different arcs. Fix $j_0\in J$ and label the ends of $L_{j_0}$ so that the tails of $L_j$, $j>j_0$, start in the arc that goes counterclockwise from $E^1_{j_0}$ to $E^2_{j_0}$, and those of $L_j$, $j<j_0$, in the other arc. Then label successively the ends of $L_{j_0+1},L_{j_0+2},\dots$ and $L_{j_0-1},L_{j_0-2},\dots$ so that (4.1) holds. The order does not depend on $R$, because it is the order of the ends at $\infty$. $\square$

## 5. Arguments of disjoint curves follow each other

Let $R>0$, $\mathcal H=[R,\infty)\times\mathbb R$, and let $\pi:\mathcal H\to A_R$, $\pi(r,\vartheta)=re^{i\vartheta}$, be the universal covering. For a path $\gamma$ in $\mathcal H$ or a closed set $E\subset\mathcal H$ homeomorphic to $[0,\infty)$, along which $r\to\infty$, let $S^+$ and $S^-$ be the upper and the lower limit of $\vartheta$ along it.

**Lemma 5.1.** Let $E\subset\mathcal H$ be a closed set homeomorphic to $[0,\infty)$ that meets $\partial\mathcal H$ exactly in its endpoint $(R,\vartheta_0)$, with $r\to\infty$ along $E$. Let $\gamma:[0,\infty)\to\mathcal H\setminus E$ be a path with $r\to\infty$ and $\gamma(0)=(R,\vartheta_1)$.
If $\vartheta_1>\vartheta_0$, then $S^+(\gamma)\ge S^+(E)$ and $S^-(\gamma)\ge S^-(E)$. If $\vartheta_1<\vartheta_0$, then $S^+(\gamma)\le S^+(E)$ and $S^-(\gamma)\le S^-(E)$.
*Proof.* The second statement follows from the first by the reflection $\vartheta\mapsto-\vartheta$. Let $\vartheta_1>\vartheta_0$. $E$ cuts $\mathcal H$ into a left side, which contains $(R,\vartheta)$ for $\vartheta<\vartheta_0$, and a right side, which contains $\gamma$. For given $r$ and sufficiently negative $\vartheta$ the point $(r,\vartheta)$ is on the left side, because $E\cap\{r'\le r\}$ is compact.

*Lower limits.* Suppose $S^-(\gamma)<\Theta<S^-(E)$. There is $r_1$ with $\vartheta>\Theta$ on $E\cap\{r\ge r_1\}$, and a point $(r_2,\vartheta_2)$ of $\gamma$ with $r_2\ge r_1$, $\vartheta_2<\Theta$. The half-line $\{(r_2,\vartheta):\vartheta\le\vartheta_2\}$ does not meet $E$. So $(r_2,\vartheta_2)$ is on the left side, a contradiction.

*Upper limits.* Suppose $S^+(\gamma)<\Theta<S^+(E)$. There is $r_1\ge R$ with $\vartheta<\Theta$ on $\gamma\cap\{r\ge r_1\}$, and a point of $E$ with $r=r_2>r_1$ and $\vartheta>\Theta$. Let $p'=(r_2,\vartheta')$ be the first point of $E$, counted from its endpoint, in the closed set $\{r=r_2,\vartheta\ge\Theta\}$. Let $\zeta$ be the union of the arc of $E$ from $(R,\vartheta_0)$ to $p'$ and of the half-line $\{(r_2,\vartheta):\vartheta\ge\vartheta'\}$. $\zeta$ is a closed set homeomorphic to $[0,\infty)$,
it meets $\partial\mathcal H$ only in $(R,\vartheta_0)$, and it does not meet $\gamma$. So $\gamma$ stays on the right side of $\zeta$. Let $r_3$ be the maximum of $r$ on $\zeta$. The set $\{r>r_3\}$ is connected and does not meet $\zeta$. It contains points on the left side of $\zeta$, because $\vartheta$ is bounded below on $\zeta$. So $r\le r_3$ on the right side of $\zeta$, and $r$ is bounded along $\gamma$, a contradiction. $\square$

## 6. Proof of Theorem 1

**6.1 Base points.** Let $\gamma$ be a path to infinity. For $x,y\in\mathbb R^2$ the angle between $\gamma(t)-x$ and $\gamma(t)-y$ tends to $0$. So $\vartheta_x(t)-\vartheta_y(t)$ converges to a multiple of $2\pi$. Hence it does not depend on $x$ whether $S^+(\gamma)=\limsup\vartheta_x$ is $+\infty$, $-\infty$ or finite, and in the last case the class of $S^+(\gamma)$ in $\mathbb R/2\pi\mathbb Z$ does not depend on $x$. This class is invariant under translations of $\gamma$, and if $\gamma$ is rotated by $\alpha$, then $\alpha$ is added to it. The same holds for $S^-$.

**6.2 The ends of the nodal lines.** Suppose $\mathcal L\ne\varnothing$. Let $j_0\in J$. Fix a branch of the argument along $E^1_{j_0}$. For large $R$ this is a lift $\tilde E^1_{j_0}$ of the tail to $\mathcal H$. For the other ends we choose the lifts of the tails (that is, the branches of the argument) so that, in accordance with (4.1), for $p\le j_0\le q$ the starting points on $\partial\mathcal H$ are ordered as
$$\tilde E^1_p<\dots<\tilde E^1_q<\tilde E^2_q<\dots<\tilde E^2_p<\tilde E^1_p+2\pi .\tag{6.1}$$
Here $+2\pi$ means the shift of $\vartheta$ by $2\pi$. All these lifts and their shifts are pairwise disjoint. Put $x_j=S^+(\tilde E^1_j)$, $y_j=S^+(\tilde E^2_j)$ (these numbers do not depend on $R$). By Lemma 5.1 and (6.1)
$$x_j\le x_k\ (j\le k),\qquad y_j\ge y_k\ (j\le k),\qquad x_j\le y_k\le x_j+2\pi\ (\text{all }j,k\in J).\tag{6.2}$$
So either all $x_j,y_j$ are finite, or all are $+\infty$, or all are $-\infty$.

*The limiting directions.* Suppose that all are finite, and let
$$A_-=\inf_{j\in J}x_j,\quad A_+=\sup_{j\in J}x_j,\quad B_+=\inf_{j\in J}y_j,\quad B_-=\sup_{j\in J}y_j;\qquad A_-\le A_+\le B_+\le B_-\le A_-+2\pi\tag{6.3}$$
by (6.2). Let $c_+=\{A_+,B_+\}$ and $c_-=\{A_-,B_-\}$, regarded as sets of one or two points of the circle $\mathbb R/2\pi\mathbb Z$, and $\Xi=\{c_+,c_-\}$ (an unordered pair; $c_+=c_-$ is allowed). $\Xi$ does not depend on our choices: another choice of branches adds the same multiple of $2\pi$ to all numbers; if the numbering of $\mathcal L$ is reversed, then $(x_j,y_j)$ is replaced by $(y_j,x_j+2\pi)$, and $c_+$ and $c_-$ are exchanged. By 6.1 $\Xi$ is invariant under
translations of $F$, and if $F$ is rotated by $\beta$, then $\Xi$ is rotated by $\beta$.

**6.3 No finite limits.** *Almost surely, if $\mathcal L\ne\varnothing$, then $S^+(E)\in\{+\infty,-\infty\}$ for all ends $E$, with the same value for all ends; the same for $S^-$.*
Suppose that with positive probability $\mathcal L\ne\varnothing$ and $S^+$ is finite for the ends. This event is translation-invariant, so it has probability $1$. $\Xi$ is a translation-invariant random variable with values in a compact metric space. So it is almost surely equal to a constant $\{c_+,c_-\}$. Let $O$ be the rotation by $\alpha$. As the law of $F$ is invariant under $O$, this constant satisfies $\{Oc_+,Oc_-\}=\{c_+,c_-\}$. So $O^2$, the rotation by $2\alpha\notin2\pi\mathbb Z$, maps $c_+$ onto itself and $c_-$ onto itself.
A single point is not invariant under $O^2$. If $\{a,b\}$, $a\ne b$, is invariant under $O^2$, then $O^2$ exchanges $a$ and $b$, so $4\alpha\in2\pi\mathbb Z$, $2\alpha\equiv\pi$ and $b=a+\pi$ modulo $2\pi$. Hence $\alpha\equiv\pm\frac\pi2$, and $c_+$ and $c_-$ are pairs of antipodal points. Then $Oc_+\ne c_+$, so $Oc_+=c_-$ and $c_-\ne c_+$. On the other hand $B_+-A_+$ and $B_--A_-$ are numbers in $[0,2\pi]$ congruent to $\pi$; so both are equal to $\pi$. By (6.3) $A_-\le A_+$ and
$A_++\pi=B_+\le B_-=A_-+\pi$. So $A_+=A_-$, $B_+=B_-$ and $c_+=c_-$, a contradiction. For $S^-$ the inequalities (6.2) hold in the same way by Lemma 5.1, and the argument is the same. $\square$

**6.4 Arbitrary paths.** *Almost surely, for every path to infinity $\gamma$ in $Z(F)$ or in $\mathbb R^2\setminus Z(F)$ we have $\mathcal L\ne\varnothing$, and $S^\pm(\gamma)$ is equal to the common value ($+\infty$ or $-\infty$) of $S^\pm(E)$, $E$ an end.*
If $\gamma\subset Z(F)$, then $\gamma$ is contained in some $L\in\mathcal L$. Let $\lambda:\mathbb R\to L$ be a homeomorphism, $\gamma(t)=\lambda(s(t))$. Then $|s(t)|\to\infty$, so $s(t)\to+\infty$ or $s(t)\to-\infty$, and $s(\cdot)$ takes all values near this limit. So the upper and the lower limit of the argument along $\gamma$ are those along an end of $L$.

Let $\gamma\subset\mathbb R^2\setminus Z(F)$. Then $\mathbb R^2\setminus Z(F)$ has an unbounded component, and by Lemma 3.2 there is $L\in\mathcal L$. Let $E$ be an end of $L$. Choose $R$ so that $L$ and $\gamma$ meet $\{|x|<R\}$; replace $E$ by its tail at $R$, and $\gamma$ by its part after its last point on $S_R$. Let $\tilde\gamma$ be a lift of $\gamma$ to $\mathcal H$; it starts at some $(R,\vartheta_1)$ and does not meet the lifts of $E$. Choose lifts $\tilde E$ and $\tilde E'$ of $E$ that start to the left and to the right of $(R,\vartheta_1)$; $\tilde E'$ is a shift of $\tilde E$ by a multiple of $2\pi$.
By Lemma 5.1 $S^\pm(\tilde E)\le S^\pm(\tilde\gamma)\le S^\pm(\tilde E')$. With 6.3 this proves the claim, and with 6.1 the first part of Theorem 1.

**6.5 Reflections.** Let the law of $F$ be invariant under the reflection in a line. By 6.3 almost surely, if $\mathcal L\ne\varnothing$, one of the following holds: $S^+=+\infty$ and $S^-=-\infty$ for all ends; or $S^-=+\infty$ for all ends (event $C_+$: the arguments tend to $+\infty$ along all ends); or $S^+=-\infty$ for all ends (event $C_-$). $C_+$ and $C_-$ are translation-invariant and disjoint. The reflection exchanges them, so they have the same probability, and it is $0$ or $1$. So both have probability $0$. With 6.4 this proves the second part of Theorem 1. $\square$

## 7. Proofs of Theorem 2 and Corollary 3

*Rays.* Almost surely $Z(F)$ has finitely many points on $S_R$ for all $R\in\mathbb N$, and the event of Theorem 1 holds. Let $r=\{x+se:s\ge0\}$ and suppose that $V$ is an unbounded component of $\mathbb R^2\setminus(Z(F)\cup r)$. For $R\in\mathbb N$ with $V\cap\{|x|<R\}\ne\varnothing$ every component of $V\setminus\{|x|\le R\}$ has in its closure one of the finitely many components of $S_R\setminus(Z(F)\cup r)$; so there are finitely many, and one of them is unbounded. By a diagonal argument there is a decreasing sequence of unbounded
components of $V\setminus\{|x|\le R\}$, $R\to\infty$, and so a path to infinity $\gamma\subset V$. As $\gamma$ does not meet $r$, its argument about $x$ stays in an interval of length $2\pi$. This contradicts Theorem 1.

*Level lines.* For $a\ne0$ every component of $\{F=a\}\setminus r$ is contained in a component of $\mathbb R^2\setminus(Z(F)\cup r)$. An unbounded component of $Z(F)\setminus r$ is an unbounded connected subset of some $L\in\mathcal L$, so it contains a path to infinity, which again contradicts Theorem 1.

*Half-planes and sectors.* If $D$ is a closed half-plane or a closed sector of angle $<2\pi$, choose a ray $r$ in its complement.

*Curves $\zeta$.* Let the law of $F$ be invariant under a reflection, let $\zeta$ be an injective path to infinity with $S^+(\zeta)<\infty$ (the case $S^-(\zeta)>-\infty$ is the same), and suppose that $\gamma\subset\mathbb R^2\setminus Z(F)$ or $\gamma\subset Z(F)$ is a path to infinity that does not meet $\zeta$. Choose $R$ so that both meet $\{|x|<R\}$, take the parts after the last points on $S_R$, a lift $\tilde\gamma$ and a lift $\tilde\zeta$ that starts to the right of $\tilde\gamma(0)$. By Lemma 5.1 $S^+(\tilde\gamma)\le S^+(\tilde\zeta)<\infty$, against the second part of Theorem 1. $\square$

*Corollary 3.* Let $E(x)=\exp_p(x/n)$ and $g_n=f_n\circ E$, $\sigma=\{\exp_p(sv):0\le s\le l\}$ with $|v|=1$, $r=\{sv:s\ge0\}$; then $q_n=E(-v)$. For fixed $R>1$, $g_n$ converges in law in $C^2(\{|x|\le R+1\})$ to the random plane wave $F$. Let $\mathcal D_R(G)$ be the event that the component of $\{|x|\le R,x\notin r:G(x)\ne0\}$ that contains $-v$ meets $S_R$. Almost surely $Z(F)$ is transversal to $r$ and to $S_R$, $\nabla F\ne0$ on $Z(F)$, and $F\ne0$ at $0$, $Rv$, $-v$; so $\mathcal D_R$ is stable under small $C^1$ perturbations of $F$ and
$\mathbb P(\mathcal D_R(g_n))\to\mathbb P(\mathcal D_R(F))$. For large $n$, $D_n\ge4R/n$ implies $\mathcal D_R(g_n)$. So $\limsup_n\mathbb P\{D_n\ge4R/n\}\le\mathbb P(\mathcal D_R(F))$. The events $\mathcal D_R(F)$ decrease in $R$, and on their intersection the component of $\mathbb R^2\setminus(Z(F)\cup r)$ that contains $-v$ is unbounded. By Theorem 2 $\mathbb P(\mathcal D_R(F))\to0$. $\square$

*Remark.* The proofs use only: stationarity, ergodicity under translations, invariance of the law under one rotation by an angle $\alpha\notin\pi\mathbb Z$ and under $F\mapsto-F$ (for the last statements also under a reflection), and the regularity in 3.1. So they apply to other smooth random fields and to random planar colourings with locally finite smooth interfaces. For $\alpha\in\pi\mathbb Z$ there is no information: a field with nodal strips of a fixed direction is invariant under $x\mapsto-x$.

## 8. Bearing on the question, and what stays open

*Part (a) for the random plane wave.* The only way in which a nodal domain of the random plane wave can be unbounded is that every path to infinity in it winds around every point infinitely often in both directions. If the plane is cut along a single ray, all nodal domains are bounded.

*Relation to Muirhead–Rivera–Vanneuville 2023.* They prove the statements quoted at the beginning, write that they "believe that $\{f=0\}\cap Q$ does not contain any unbounded components at all" ($Q$ a quarter-plane), and point out in their list of open problems that an extension of their method to arbitrary scales (with the box-crossing technique of Köhler-Schindler and Tassion) would require control of nodal lines in the three-quarter plane, "where the geometry of nodal lines is more complicated". Theorem 2 proves the first statement and provides the qualitative control in the three-quarter plane.

*Why the method stops here.* It uses only soft properties of the field, and these do not exclude coexistence of unbounded nodal domains: the uniform spanning tree of $\mathbb Z^2$ and its dual are stationary, mixing, symmetric, both infinite; the winding number of a branch up to distance $R$ has variance of order $\log R$ (Kenyon 2000; from memory), so it is not confined on either side. See also Häggström–Mester 2009 for coexistence with finite energy.

*What would suffice.* A bound for the probability of an arm that does not tend to $1$: $\lim_{R\to\infty}\mathbb P\{\text{some component of }\{F>0\}\text{ joins }\{|x|\le r\}\text{ to }S_R\}\le1-\varepsilon$ for arbitrarily large $r$ and one $\varepsilon>0$. For fields whose spectral measure is comparable to that of a nonnegative covariance the whole plane is settled in `nodal-domain-bounded`.

## 9. Literature and verdict

Closest earlier result: S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), no. 5, 1785–1829, arXiv:2010.11770, Section 1.5 and Section 4.2 (read). Their proof for half-planes (Harris' argument with reflections and translations of nodal lines) is different. K. S. Alexander, Ann. Probab. 24 (1996), 1653–1674, was not accessible to us today; as quoted in the sheet it contains the alternative "bounded or treelike" and no statement on winding.

Half-planes for percolation on $\mathbb Z^2$ with finitely many infinite clusters, without FKG: F. R. Klausen, N. Kravitz, arXiv:2602.12261 (2026); extension to unimodular planar maps: Á. Timár, arXiv:2603.13642 (2026). They need the finiteness of the number of infinite clusters, or insertion and deletion tolerance; neither is known for the random plane wave (F. Severo, IMRN 2024, no. 11, 9002–9009, states that uniqueness for the monochromatic wave is open). O. Häggström, P. Mester, Electron. Commun. Probab. 14 (2009), arXiv:1011.2872. At most two ends:
R. M. Burton, M. Keane, Israel J. Math. 76 (1991), 299–316 (from memory); R. Lyons, Y. Peres, *Probability on Trees and Networks*, Exercise 7.24 (quoted by Klausen and Kravitz). Winding angles of arms in critical percolation: C.-L. Yao, arXiv:1310.1244 (abstract).

Searched on arXiv (22 December 2026): "slit plane" and percolation (1, first-passage percolation), winding and "infinite cluster(s)" (2 and 1, critical percolation), "spiral" and "infinite clusters" (0), winding and "nodal lines" (33, solid state physics), "half-plane" and nodal and Gaussian (0), "random plane wave" and unbounded (0), "without FKG" (4). Nothing similar.

- Theorems 1 and 2: **NEW AS FAR AS WE CAN TELL** (beyond slabs, and beyond components that meet the boundary of a half-plane or quarter-plane, which are due to Muirhead, Rivera and Vanneuville). The principle that an ergodic model with a rotation symmetry has no distinguished direction is standard; its application to limits of arguments of ends, the comparison lemma, and the treatment of infinitely many ends by the order seem to be new.

## 10. Steps an auditor should attack hardest

1. 6.2: that the lifts can be chosen as in (6.1) for all $j\in J$ at once and that $x_j,y_j$ do not depend on $R$; monotonicity by Lemma 5.1; that $\Xi$ is canonical (reversal of the numbering).
2. 6.3: the case $\alpha=\frac\pi2$; the constant $\Xi$ must be invariant under $O$, not the individual ends.
3. Lemma 4.1, Step 2 ($K_{3,3}$) and Step 3 ($T\cap C_i$ is infinite). (Lemma 4.1 is needed only if $\mathcal L$ may be infinite.)
4. Lemma 5.1, upper limits: the curve $\zeta$, and that $r$ is bounded on its right side.
5. 4.3: the correspondence between sides of $L_j$ and regions of $A_R$ near $\infty$.
6. Section 7: existence of a path to infinity in an unbounded component of $\mathbb R^2\setminus(Z(F)\cup r)$, simultaneously for all rays.
7. A test: the field $\cos(\langle x,e\rangle+\phi)$ with random $e$ and $\phi$ is stationary and isotropic and has parallel nodal lines. It is not ergodic under translations. Where exactly does the proof fail? (In 6.3.)

## 11. Proposed text for the sheet

(If this is accepted, items (5) and (6) of `nodal-half-plane` are only needed for fields without symmetry and for the rates.)

```latex
\begin{quote}
\textbf{Partial result: in the plane cut along a ray the answer to (a) is positive for the random plane wave.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ whose spectral measure $\rho$ has no atoms and satisfies $\int|\lambda|^6d\rho<\infty$. Assume that the law of $F$ is invariant under some rotation by an angle that is not a multiple of $\pi$. This holds for isotropic fields, in particular for the random plane wave, and for fields with the symmetries of the square. No assumption is made on the sign or on the decay of the covariance.
\begin{itemize}
\item[(7)] Almost surely, for all rays $r\subset\R^2$ simultaneously, all connected components of $\{x\notin r:F(x)\ne0\}$ and all level lines of $F$ in $\R^2\setminus r$ are bounded. In particular all nodal domains of $F$ in a half-plane, and in every sector of angle less than $2\pi$, are bounded.
\item[(8)] If the law of $F$ is also invariant under a reflection, then almost surely every path to infinity on which $F$ does not vanish winds around every point infinitely often in both directions: the upper and the lower limit of its argument are $+\infty$ and $-\infty$. The same holds for unbounded nodal lines.
\end{itemize}
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{Order.} By an amenability argument an unbounded nodal domain has at most two ends. So the unbounded nodal lines are ordered like an interval of $\Z$, and near infinity their ends are ordered like two monotone sequences.
\item \emph{Comparison.} If two disjoint curves go to infinity, one can choose the branches of the arguments so that the upper limits $S^+$ satisfy $S^+(E)\le S^+(E')\le S^+(E)+2\pi$; the same for the lower limits.
\item \emph{No direction.} If $S^+$ is finite for one end, then it is finite for all ends, and along the two monotone sequences the values $S^+$ converge. This gives a configuration $\Xi$ of at most two pairs of points on the circle of directions. $\Xi$ is invariant under translations of $F$ and rotates with $F$. Translations are ergodic, so $\Xi$ is deterministic; hence it is invariant under the given rotation. By the order of the ends this is impossible. So $S^+$ and $S^-$ are infinite for all ends, and by comparison for all paths in nodal domains.
\item \emph{Conclusion.} A path that avoids a ray has bounded argument. This proves (7). If all arguments tended to $+\infty$, or all to $-\infty$, one of two events that are exchanged by reflections would have probability $1$. This proves (8).
\end{itemize}

\noindent\emph{Novelty and credit.} Muirhead, Rivera and Vanneuville \cite{MRV23} excluded, for the random plane wave and other fields with the symmetries of the square, unbounded nodal lines in slabs and unbounded components that meet the boundary of a half-plane or of a quarter-plane. For percolation on $\Z^2$ with finitely many infinite clusters, Klausen and Kravitz \cite{KK26} excluded coexistence in half-planes without the FKG inequality. (7) is stronger, and the method is different. The whole plane remains open; the uniform spanning tree shows that these soft arguments cannot settle it.
```

Bibliography entry to add: `KK26`: F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026).

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 485c925492604885b29550541ce39068). Items 1–7 are the fixes F1–F7 of `audit_hostile_A.md`, Section 2. Items 8–11 come from `blind_reconstruction_A.md` and from the third reading. No statement changes. One line of the proof was missing (item 2). Section 11 is superseded by the sheet N093.

1. (F1, credit; Sections 4 and 9) Lemma 4.1 is known for smooth fields: K. S. Alexander, *Boundedness of level lines for two-dimensional random fields*, Ann. Probab. 24 (1996), 1653–1674, Lemma 2.6 with Remark 2.10. A stationary random open set in $\mathbb R^2$ whose traces on unit segments have finitely many components on average has no branch nodes, so its unbounded components have at most two unbounded boundary lines. The linear order in 4.2 is the picture of R. M. Burton and M. Keane, *Topological and metric properties of infinite clusters in stationary two-dimensional site percolation*, Israel J. Math. 76 (1991), 299–316 (adjacent infinite strips; only the abstract was accessible). Section 9 says that Alexander has no statement on winding. This is wrong: by his Lemma 2.5(i) a unique unbounded level line "winds through every region of $\mathbb R^2$". This means that the line comes close to most points; it is not a statement on the argument.
2. (F2, missing line in 6.2) The lifts are chosen once as branches of the argument, and $R\to\infty$ is needed if $J$ is infinite. So (6.1), for these branches, must hold for all large $R$ if it holds for one. Section 4.3 gives only the cyclic order. The missing line is the following sharper form of Lemma 5.1. *If $\gamma$ starts to the right of $E$, then for every $r>R$ the largest value of $\vartheta$ on $\gamma$ in the row $\{r\}$ exceeds the largest value on $E$ in this row, and the same holds for the smallest values.* Proof. Largest values: otherwise the arc of $E$ up to its rightmost point $p'$ in the row, together with the half-line to the right of $p'$, does not meet $\gamma$, and it encloses the start of $\gamma$ in a region where $r$ is bounded. Smallest values: otherwise the half-line to the left of the leftmost point of $\gamma$ in the row does not meet $E$, so $\gamma$ has a point on the left side of $E$. $\square$ In rows with large $r$ a curve and its tail at $R'>R$ have the same points; so the starting points at $R'$ have the same order as those at $R$. (Lemma 1(a) of the reconstruction gives the same.)
3. (F3, closed sets) The status lines speak of paths "on which $F$ does not change sign"; the theorems treat $F\ne0$ and $F=0$. For $\{F\ge0\}$ add: since $0$ is a regular value, $\{F\ge0\}$ can be pushed into $\{F>0\}$ by a continuous map that moves points by at most $1$, and this changes the argument of a path to infinity by $o(1)$. This is needed for the claim that Theorem 2 contains the results of Muirhead, Rivera and Vanneuville.
4. (F4, wording; status line and Section 11) For isotropic fields "no atoms" is equivalent to $\kappa(x)\to0$, because $\kappa(x)=\int J_0(|x||\omega|)\,d\rho(\omega)$. Read "nothing is assumed about the sign of the covariance or about its rate of decay".
5. (F5, literature) C. D. Howard, C. M. Newman, *Geodesics and spanning trees for Euclidean first-passage percolation*, Ann. Probab. 29 (2001), 577–623, Section 1.3: by rotation invariance the directions along a unique path to infinity accumulate at every point of the circle; this is the principle of 6.3 for one end. J. Chaika, A. Krishnan, *Stationary coalescing walks on the lattice*, Probab. Theory Related Fields 175 (2019), 655–675, Corollary 2.14: disjoint two-sided infinite trajectories have a common asymptotic velocity, which is deterministic in the ergodic case. T. Garcia-Sanchez, arXiv:2604.04672 (2026): numbers of one-ended and two-ended trees in stationary planar forests. Winding of spanning trees: R. Kenyon, J. Math. Phys. 41 (2000), 1338–1363.
6. (F6) The question is about finite volume. For stationary planar fields this is the same as boundedness: almost surely every unbounded component of $\{F\ne0\}$ has infinite area (Alexander, Proposition 2.7).
7. (F7) Section 7 needs no diagonal argument: every unbounded component of $V\setminus\{|x|\le R\}$ contains one of $V\setminus\{|x|\le R+1\}$. The header says "general version 01:40 PT"; the file is of 01:26 PT.
8. (6.3, shorter) The set $\Pi=\{A_-,B_+\}$ modulo $2\pi$, one point for each end of the order, does not depend on the choices: if the numbering is reversed, $A_-$ and $B_+$ are exchanged modulo $2\pi$. It has at most two points and is invariant under translations, hence deterministic, and $\Pi+\alpha=\Pi$. But every orbit of the rotation by $\alpha\notin\pi\mathbb Z$ has at least three points. So the case $\alpha\equiv\pm\frac\pi2$ needs no special treatment. This is the argument of the reconstruction (its Sections 4 and 5); a third proof of this step is in Section 5 of the audit.
9. (weaker hypothesis) The rotation symmetry can be replaced by the condition that almost surely at most one component of $\{F>0\}$ is unbounded (reconstruction, Theorem A, case (ii); read and confirmed in the third reading). Then there is exactly one proper line, the direction of its side with $F>0$ is deterministic, and $x\mapsto F(-x)$, which has the law of $F$, changes it by $\pi$. An extension to finitely many unbounded components is in `supplement_finitely_many.md`.
10. (Theorem 2, last statement) The path $\zeta$ need not be injective.
11. (Lemma 4.1, shorter) Section 3 of the reconstruction replaces Steps 1–4 by one count: disjoint tripods in a disc and the lines that meet the disc form a planar bipartite graph, so there are fewer than twice as many tripods as lines. This proof is on the sheet.
