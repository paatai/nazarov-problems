Curated by Paata Ivanisvili

# Constructor A: N089, an upper bound for the number of nodal components of spherical harmonics

Target `spherical-harmonics-count-upper`. First version 22 December 2026 (Pacific time). Tags: **[proved]**, **[cited]**, **[numerical]**.

## Status

Let $\mathcal H_n$ be the space of real spherical harmonics of degree $n$ on $S^2$, $N(f)$ the number of connected components of $Z(f)=\{f=0\}$ and $D(f)$ the number of nodal domains (components of $S^2\setminus Z(f)$),
$$\kappa_N=\limsup_{n\to\infty}\frac1{n^2}\max_{0\ne f\in\mathcal H_n}N(f),\qquad \kappa_D=\limsup_{n\to\infty}\frac1{n^2}\max_{0\ne f\in\mathcal H_n}D(f).$$
$j_1=j_{0,1}=2.40482\ldots$ is the first zero of $J_0$, and $\theta_n\in(0,\frac\pi2]$ is the smallest zero of $\theta\mapsto P_n(\cos\theta)$.

Known before: $\frac14+0.00108\le\kappa_N\le4/j_1^2-\delta=0.6916\ldots-\delta$ with a tiny $\delta$. The upper bound is the bound for nodal *domains* (Pleijel; $\delta$: Bourgain, Steinerberger, Donnelly). No better upper bound for components was known.

**Claims.**

| | statement | status |
|---|---|---|
| Theorem 1 | $N(f)\le\dfrac{n}{\sin\theta_n}$ for every $0\ne f\in\mathcal H_n$, $n\ge1$; for odd $n$ even $N(f)\le1+\dfrac{n-1}{\sin\theta_n}$. Hence $\kappa_N\le\dfrac1{j_1}=0.41583\ldots$ | [proved] |
| Corollary 2 | (a) $\kappa_N<\frac12\le\kappa_D$. (b) For $n\ge2$ a harmonic with the maximal number of nodal domains is never non-singular; it has at least $(\frac12-\frac1{j_1})n^2-O(n)$ singular points, counted with multiplicity $\operatorname{ord}-1$. (c) $\max N=1,2,3,6$ for $n=1,2,3,4$. | [proved] |
| Theorem 3 | (a) Almost minimal components are rare: for every $\eta>0$ there is $\varepsilon>0$ such that for large $n$ at most $\eta n^2$ components have length $\le(1+\varepsilon)2\pi\sin\theta_n$. (b) $\kappa_N<\dfrac1{j_1}$. | [proved] |
| Theorem 4 | The analogue of Theorem 1 on $S^d$, $d\ge2$ (better than the bound for domains for $2\le d\le12$), and on flat tori $\mathbb R^2/\Lambda$. | [proved] |

**Not claimed.** The value of $\kappa_N$; an explicit $\delta>0$ in $\kappa_N\le1/j_1-\delta$; existence of the limit; anything new on $\kappa_D$ beyond (a), (b).

**Idea in one sentence.** Pleijel's bound counts area; components should be counted by length: great circles show that $Z(f)$ has length at most $2\pi n$, and each component is at least as long as the boundary of the smallest possible nodal domain.

**Ledger.**

| step | content | status |
|---|---|---|
| (1.1) | length of $Z(f)$ at most $2\pi n$ | [cited] Gichev; two-line proof given |
| Lemma 1.1 | the complement of a component of $Z(f)$ is disconnected | [proved] |
| Lemma 1.2 | every component has length at least $2\pi\sin\theta_n$ | [proved] from Faber–Krahn and the isoperimetric inequality on $S^2$ [cited] |
| Lemma 1.3 | odd $n$: exactly one component is invariant under $x\mapsto-x$; its length is at least $2\pi$ | [proved] |
| Lemma 3.1 | weak-type inequality for $T'/T$, constant 8 | [proved] (Kolmogorov's argument) |
| Lemma 3.2 | bounded growth of $f$ on most great circles at most points, at scale $1/n$ | [proved] |
| Lemma 3.3 | positive solutions of $\Delta v+v=0$ in the disc of radius $j_1$ are multiples of $J_0$ | [proved] |
| Lemma 3.4 | almost minimal components are almost circles | [proved] |
| Lemma 3.5 | on a great circle, typical almost minimal components are far apart (two reflections give a period; $J_0$ decays) | [proved] |
| Section 3.4 | counting on great circles | [proved] |
| Section 4 | $S^d$ and flat tori | [proved] |

---

## 0. Conventions

All functions are real. $\mathcal H_n$ consists of the restrictions to $S^2$ of the homogeneous harmonic polynomials of degree $n$ in $\mathbb R^3$; $-\Delta_{S^2}f=n(n+1)f$. $|A|$ is the area of $A\subset S^2$ (total area $4\pi$), $\mathcal H^1$ the length. $B(p,r)$ is the open geodesic disc (cap) of radius $r$; $|B(p,r)|=2\pi(1-\cos r)$, and its boundary has length $2\pi\sin r$. $\lambda_1(U)$ is the first Dirichlet eigenvalue of an open set $U$.

*Great circles.* A great circle $C$ is taken with the rotation invariant probability measure; $\mathbb E_C$, $\mathbb P_C$ refer to it. A parametrization is $C(s)=(\cos s)\,q+(\sin s)\,e$, $q\perp e$ unit vectors. $f\circ C$ is a real trigonometric polynomial of degree at most $n$; if it is not identically zero, it has at most $2n$ zeros on $C$. It vanishes identically for at most $n$ great circles (each gives a linear factor of $f$). For a rectifiable $\Gamma\subset S^2$
$$\mathbb E_C\,\#(C\cap\Gamma)=\tfrac1\pi\mathcal H^1(\Gamma),\qquad \mathbb P_C(C\cap B(p,r)\ne\emptyset)=\sin r,\qquad \mathbb E_C\,\mathcal H^1(C\cap A)=\tfrac12|A|\tag{0.1}$$
(Crofton; $0\le r\le\frac\pi2$).

*Facts used.*
- **(FK)** Among open subsets of $S^2$ of given area the cap has the smallest $\lambda_1$ (Sperner 1973; Friedland–Hayman 1976).
- **(I)** A set $U\subset S^2$ of finite perimeter $P(U)$ satisfies $P(U)^2\ge|U|(4\pi-|U|)$ (Lévy, Schmidt). If $\mathcal H^1(\partial U)<\infty$, then $U$ has finite perimeter and $P(U)\le\mathcal H^1(\partial U)$ (Federer 4.5.11).
- **(S)** $f\ne0$ takes both signs in every neighbourhood of each of its zeros. (If $f\ge0$ near $x_0$ and $f(x_0)=0$, then $-\Delta f=n(n+1)f\ge0$, so $f\equiv0$ near $x_0$ by the strong maximum principle.)

The cap $B(\theta_n)$ of radius $\theta_n$ has $\lambda_1(B(\theta_n))=n(n+1)$, because $P_n(\cos\theta)$ is positive on $[0,\theta_n)$ and vanishes at $\theta_n$. Moreover $n\theta_n\to j_1$ (Szegő, *Orthogonal Polynomials*, (6.3.15), or the Mehler–Heine formula). By (FK) and domain monotonicity
$$\text{every open }U\text{ containing a nodal domain of some }f\in\mathcal H_n\setminus\{0\}\text{ has }|U|\ge|B(\theta_n)|.\tag{0.2}$$

---

## 1. Theorem 1

> **Theorem 1.** Let $n\ge1$ and $0\ne f\in\mathcal H_n$. Then
> $$N(f)\le\frac{\mathcal H^1(Z(f))}{2\pi\sin\theta_n}\le\frac n{\sin\theta_n}.$$
> If $n$ is odd, then $N(f)\le1+\dfrac{n-1}{\sin\theta_n}$. Consequently $\kappa_N\le1/j_1=0.41583\ldots$

By (0.1) and the bound $2n$ for the number of zeros,
$$\mathcal H^1(Z(f))=\pi\,\mathbb E_C\,\#(C\cap Z(f))\le2\pi n .\tag{1.1}$$
This is Gichev's theorem.

> **Lemma 1.1.** Let $K$ be a connected component of $Z=Z(f)$. Then $S^2\setminus K$ is not connected.

*Proof.* $Z$ is a compact real-analytic set, so it is locally connected and its components are finite in number and open in $Z$. Let $0<\delta<\operatorname{dist}(K,Z\setminus K)$ and $V=\{x:\operatorname{dist}(x,K)<\delta\}$. $V$ is open and connected (a union of discs centred at the connected set $K$), and $V\cap Z=K$. By (S), $f$ takes both signs in $V$, so $V\setminus K$ is the disjoint union of the nonempty open sets $V\cap\{f>0\}$ and $V\cap\{f<0\}$: it is not connected. Suppose $W=S^2\setminus K$ were connected. $S^2=V\cup W$, $V\cap W=V\setminus K$, and the Mayer–Vietoris sequence
$$H_1(S^2)\to\tilde H_0(V\cap W)\to\tilde H_0(V)\oplus\tilde H_0(W)$$
has $H_1(S^2)=0$ and right-hand term $0$. Hence $\tilde H_0(V\setminus K)=0$, a contradiction. $\square$

> **Lemma 1.2.** Every component $K$ of $Z(f)$ satisfies $\mathcal H^1(K)\ge2\pi\sin\theta_n$.

*Proof.* By Lemma 1.1, $S^2\setminus K$ has at least two components; let $U$ be one with $|U|\le2\pi$. $U$ is open and $\partial U\subset K\subset Z$. As $Z$ has empty interior, $U$ meets a nodal domain $G$. $G$ is connected and $G\cap\partial U=\emptyset$, so $G\subset U$. By (0.2), $|B(\theta_n)|\le|U|\le2\pi$. The function $a\mapsto a(4\pi-a)$ increases on $[0,2\pi]$, so by (I)
$$\mathcal H^1(K)^2\ge P(U)^2\ge|U|(4\pi-|U|)\ge|B(\theta_n)|(4\pi-|B(\theta_n)|)=4\pi^2\sin^2\theta_n.\qquad\square$$

*Proof of Theorem 1, first part.* The components are disjoint. Add Lemma 1.2 over all of them and use (1.1). Since $n\sin\theta_n\to j_1$, the bound for $\kappa_N$ follows.

> **Lemma 1.3.** Let $n$ be odd. Exactly one component $K_0$ of $Z(f)$ satisfies $-K_0=K_0$, and $\mathcal H^1(K_0)\ge2\pi$. In particular $N(f)$ is odd.

*Proof.* Let $\mathcal G$ be the bipartite graph whose vertices are the components $K$ of $Z$ and the nodal domains $W$, with an edge between $K$ and $W$ if $\overline W\cap K\ne\emptyset$. *$\mathcal G$ is a tree.* It is finite. It is connected: $\overline W$ is contained in the union of $W$ and the components $K$ adjacent to $W$; so a splitting of $\mathcal G$ into two parts without edges between them would split $S^2$ into two disjoint nonempty closed sets. Let $K$ be a component of $Z$ and $U$ a component of $S^2\setminus K$. $K$ is connected, so $U$ is simply connected. Let $\varphi:\{|z|<1\}\to U$ be conformal. As $|z|\to1$, $\operatorname{dist}(\varphi(z),\partial U)\to0$ uniformly, and $Z\setminus K$ has positive distance from $K$; so for some $\eta>0$ the connected set $A=\varphi(\{1-\eta<|z|<1\})$ is disjoint from $Z$. It contains all points of $U$ sufficiently close to $\partial U$. So exactly one nodal domain contained in $U$ is adjacent to $K$. Therefore the neighbours of the vertex $K$ lie in different components of $S^2\setminus K$, one in each, and they lie in different components of the graph $\mathcal G\setminus\{K\}$ (a path in $\mathcal G$ avoiding $K$ gives a connected subset of $S^2\setminus K$). A cycle in $\mathcal G$ would contain some $K$ and two of its neighbours joined outside $K$; so there is none.

The map $\iota(x)=-x$ acts on $\mathcal G$ and preserves the two types of vertices. An automorphism of a finite tree fixes a vertex or maps an edge to itself; since the types are preserved, it fixes a vertex in both cases. $f\circ\iota=-f$, so no nodal domain is fixed. Hence some component $K_0$ is fixed. If two components were fixed, the path joining them in $\mathcal G$ would be fixed pointwise, and it contains a nodal domain; so $K_0$ is unique, the other components come in pairs, and $N(f)$ is odd.

Every great circle meets $K_0$: otherwise the connected set $K_0$ would lie in an open hemisphere, which contradicts $-K_0=K_0$. By symmetry almost every $C$ meets $K_0$ in at least two points. By (0.1), $\mathcal H^1(K_0)\ge2\pi$. $\square$

*Proof of Theorem 1, second part.* $2\pi+(N(f)-1)\,2\pi\sin\theta_n\le\mathcal H^1(Z(f))\le2\pi n$. $\square$

*Remark.* For nodal domains the same computation gives only $D(f)\le2n/\sin\theta_n\sim0.83n^2$, which is weaker than Pleijel's bound: a nodal arc bounds two nodal domains, but it belongs to one component.

---

## 2. Corollary 2

> **Corollary 2.** (a) $\kappa_N\le\frac1{j_1}<\frac12\le\kappa_D$.
> (b) Let $n\ge2$ and $M_n=\frac12n(n+2)$ for even $n$, $M_n=\frac12(n+1)^2$ for odd $n$. If $f\in\mathcal H_n$ has at least $M_n$ nodal domains, in particular if $D(f)$ is maximal, then $f$ has singular zeros. More precisely, with the finite set $\operatorname{Sing}(f)=\{f=0,\nabla f=0\}$ and the vanishing order $\operatorname{ord}_xf$,
> $$\sum_{x\in\operatorname{Sing}(f)}(\operatorname{ord}_xf-1)=D(f)-N(f)-1\ \ge\ D(f)-1-\frac n{\sin\theta_n}.$$
> For $D(f)\ge M_n$ the right-hand side is at least $(\frac12-\frac1{j_1})n^2-O(n)$, and $\frac12-\frac1{j_1}=0.0841\ldots$
> (c) $\max_{\mathcal H_n}N=1,2,3,6$ for $n=1,2,3,4$.

> **Lemma 2.1.** $\max_{\mathcal H_n\setminus\{0\}}N$ is attained at some $f$ for which $0$ is a regular value.

*Proof.* Let $f$ attain the maximum (finite by Theorem 1), let $K_1,\dots,K_N$ be the components of $Z(f)$ and $V_i$ disjoint open connected neighbourhoods with $\overline{V_i}\cap Z(f)=K_i\subset V_i$ (as in Lemma 1.1). $f$ takes both signs in $V_i$, and $f\ne0$ on $\partial V_i$. If $g\in\mathcal H_n$ is small enough, $f+g$ has both properties too; so $Z(f+g)\cap V_i$ is nonempty, open and closed in $Z(f+g)$. Hence $N(f+g)\ge N(f)$. The map $(g,x)\mapsto(f+g)(x)$ on $\mathcal H_n\times S^2$ is a submersion, because the functions of $\mathcal H_n$ have no common zero. By Sard's theorem $0$ is a regular value of $f+g$ for almost every $g$. $\square$

*Proof of Corollary 2.* The harmonics $P_n^m(\cos\theta)\cos m\varphi$, $m\ge1$, have $2m(n-m+1)$ nodal domains; $m=\frac n2$, respectively $m=\frac{n+1}2$, gives $M_n$. This and Theorem 1 prove (a).

*The formula in (b).* Near a zero $x$ of order $m$ the set $Z$ consists of $m$ smooth arcs crossing at $x$ at equal angles (Cheng 1976), and singular zeros are isolated. So $Z$ is a finite graph with the singular points as vertices, of degree $2\operatorname{ord}_xf$, together with smooth closed curves, on each of which we put one vertex of degree 2. If $V,E$ are the numbers of vertices and edges, then $E-V=\sum(\operatorname{ord}_xf-1)$, and Euler's formula $V-E+D=1+N$ gives the equality. The inequality is Theorem 1. With $\frac n{\sin\theta_n}=\frac{n^2}{j_1}+O(n)$ (by (2.1) below) the last assertion follows.

*Non-singular $f$.* Then $D(f)=N(f)+1$, and it remains to see that $N(f)+1<M_n$ for $n\ge2$. We need a lower bound for $\theta_n$. The function $y=\sqrt{\sin\theta}\,P_n(\cos\theta)$ satisfies $y''+q_yy=0$ with $q_y=(n+\frac12)^2+\frac1{4\sin^2\theta}$, and $w=\sqrt\theta\,J_0(k\theta)$ satisfies $w''+q_ww=0$, $q_w=k^2+\frac1{4\theta^2}$. On $(0,\frac\pi2]$ the function $\sin^{-2}\theta-\theta^{-2}$ increases to $1-\frac4{\pi^2}<0.595$, so $q_y<q_w$ for $k^2=n^2+n+\frac25$. If $\theta_n<j_1/k$, then $y,w>0$ on $(0,\theta_n)$, $(yw'-y'w)'=(q_y-q_w)yw<0$ there, and $yw'-y'w\to0$ at $0$; hence $-y'(\theta_n)w(\theta_n)<0$, while $y'(\theta_n)<0<w(\theta_n)$, a contradiction. So
$$\theta_n\ge\frac{j_1}{\sqrt{n^2+n+2/5}}.\tag{2.1}$$
For $n\ge2$ the right-hand side is at most $\frac{j_1}{\sqrt{6.4}}<0.9507$, and $\sin x\ge0.856x$ for $0\le x\le0.9507$; also $\sqrt{n^2+n+2/5}\le n+0.53$. As $\theta_n\le\frac\pi2$, $\sin\theta_n\ge\frac{0.856\,j_1}{n+0.53}$ and $\frac1{\sin\theta_n}\le0.4858(n+0.53)$. For even $n$
$$M_n-1-\frac n{\sin\theta_n}\ge0.0142n^2+0.742n-1>0,$$
and for odd $n\ge3$
$$M_n-2-\frac{n-1}{\sin\theta_n}\ge0.0142n^2+1.228n-1.243>0.$$

(c) The bounds of Theorem 1 are $1$; $2.449$; $4.162$ (odd case); $7.868$. For odd $n$, $N$ is odd (Lemma 1.3). For even $n$ the maximum of $N$ is attained by a non-singular harmonic (Lemma 2.1), and then $N$ is even: a component $\gamma=-\gamma$ would be a Jordan curve whose two sides are exchanged by $x\mapsto-x$ (a side mapped to itself would contain a fixed point, by Brouwer's theorem for the closed disc), but $f(-x)=f(x)$ has opposite signs on the two sides of $\gamma$ near $\gamma$. So $N\le1,2,3,6$. The zonal harmonics $P_n(\cos\theta)$, $n=1,2,3$, have $n$ components. For $n=4$ take
$$f=P_4^2(\cos\theta)\cos2\varphi-\varepsilon\sin^4\theta\cos4\varphi+\eta P_4(\cos\theta),\qquad0<\eta\ll\varepsilon\ll1 .$$
The nodal set of the first term $Y$ consists of the four half-meridians $\cos2\varphi=0$ and two latitudes. $Y$ has 6 negative nodal domains $G_1,\dots,G_6$, two in each of the three strips. The corners of the $G_m$ are the 8 crossings off the poles and the two poles. Let $\sigma_m$ be a Jordan curve which passes through the corners of $G_m$ and runs between consecutive corners in the positive domain of $Y$ on the other side of the corresponding side of $G_m$, close to that side; at a pole it passes along the two directions $\cos2\varphi=1$. The $\sigma_m$ can be chosen so that the open regions $R_m\supset G_m$ which they enclose are disjoint. On $\sigma_m$ we have $Y\ge0$, with equality only at the corners. At the crossings off the poles $\cos4\varphi=-1$; so near them the sum of the two last terms of $f$ is positive if $\eta\ll\varepsilon$. Near a pole, at distance $r$, $Y\ge cr^2$ on $\sigma_m$, and $f\ge cr^2-\varepsilon r^4+\frac\eta2>0$. On the rest of $\sigma_m$, $Y$ is bounded below by a positive constant. So $f>0$ on all $\sigma_m$ if $\varepsilon\le\varepsilon_0$ and $\eta\le\eta_0(\varepsilon)$. In $R_m$ there is a point with $f<0$ (the minimum of $Y$ in $G_m$, if $\varepsilon_0$ is small). Hence each of the 6 disjoint regions $R_m$ contains a component of $Z(f)$, and $N(f)\ge6$. $\square$

(The number 6 was also checked numerically, `code_A/output.txt`.)

---

## 3. Theorem 3: almost minimal components are rare, and $1/j_1$ is not attained

> **Theorem 3.** (a) For every $\eta>0$ there are $\varepsilon>0$ and $n_0$ such that for all $n\ge n_0$ and $0\ne f\in\mathcal H_n$ at most $\eta n^2$ components $K$ of $Z(f)$ satisfy $\mathcal H^1(K)\le(1+\varepsilon)\,2\pi\sin\theta_n$.
> (b) $\kappa_N<\dfrac1{j_1}$.

*(a) implies (b).* Take $\eta=\frac1{2j_1}$ and the corresponding $\varepsilon,n_0$. Let $n\ge n_0$ and let $N_1\le\eta n^2$ be the number of components in (a). By Lemma 1.2 and (1.1)
$$N_1+(1+\varepsilon)(N(f)-N_1)\le\frac n{\sin\theta_n},\qquad\text{so}\qquad N(f)\le\frac1{1+\varepsilon}\Big(\frac n{\sin\theta_n}+\varepsilon N_1\Big).$$
Hence $\kappa_N\le\dfrac{1+\varepsilon/2}{1+\varepsilon}\cdot\dfrac1{j_1}<\dfrac1{j_1}$. $\square$

*Idea of (a).* If a component is almost as short as possible, it is almost a circle of radius $j_1/n$, inside it $f\approx cJ_0(n\,\cdot)$, and except at few places this persists outside, up to any fixed multiple of $1/n$. On a great circle through two such components at bounded distance (in units $1/n$) the function would be close to $J_0(\sqrt{d^2+t^2})$ and to a multiple of a translate of such a function. Two reflections give a translation, so the limit would be periodic; but $J_0$ decays. So such components are far apart along most great circles which meet them, and there are only few of them.

### 3.1 Four lemmas

> **Lemma 3.1** (Kolmogorov). Let $T\not\equiv0$ be a real trigonometric polynomial of degree at most $n$ and $\lambda>0$. Then $|\{s\in[0,2\pi):|T'(s)|>\lambda|T(s)|\}|\le8n/\lambda$.

*Proof.* Let $d\le n$ be the degree; $d\ge1$ without loss of generality. Then $T(\zeta)=A\prod_{l=1}^{2d}\sin\frac{\zeta-z_l}2$, where $z_l$ are the zeros in a period strip. Put $z_l^*=z_l$ if $\operatorname{Im}z_l\le0$, $z_l^*=\bar z_l$ otherwise, and
$$G(\zeta)=\tfrac12\sum_{l=1}^{2d}\cot\tfrac{\zeta-z_l^*}2 .$$
$\cot\frac{x+iy}2=\frac{\sin x-i\sinh y}{\cosh y-\cos x}$, so $G$ is holomorphic in $\{\operatorname{Im}\zeta>0\}$ with $\operatorname{Im}G<0$, it is $2\pi$-periodic, and $G(\zeta)\to-id$ as $\operatorname{Im}\zeta\to\infty$. For real $s$ with $T(s)\ne0$, $\operatorname{Re}G(s)=\operatorname{Re}\frac12\sum\cot\frac{s-z_l}2=\frac{T'(s)}{T(s)}$. For $w$ in the closed lower half-plane, $w\neq\pm\lambda$, let $\omega(w)=1-\frac1\pi\cdot$(the angle under which $[-\lambda,\lambda]$ is seen from $w$). This is a bounded harmonic function in the open lower half-plane, continuous up to the boundary except at $\pm\lambda$, with values in $[0,1]$, and $\omega(w)\ge\frac12$ if $|w|\ge\lambda$. The function $h=\omega\circ G$ is harmonic, bounded and periodic in the upper half-plane and continuous up to the real line except at finitely many points (at a real zero of $T$, $|G|\to\infty$ and $h\to1$; the value $G=\pm\lambda$ on the real line is possible only if all $z_l$ are real, and then only at zeros of the trigonometric polynomials $T'\mp\lambda T\not\equiv0$). Its mean over a horizontal period does not depend on the height; therefore
$$\frac1{2\pi}\int_0^{2\pi}h(s)\,ds=\omega(-id)=1-\frac2\pi\arctan\frac\lambda d=\frac2\pi\arctan\frac d\lambda\le\frac{2d}{\pi\lambda}.$$
Where $|T'/T|>\lambda$ we have $|G(s)|\ge|\operatorname{Re}G(s)|>\lambda$ and $h(s)\ge\frac12$. $\square$

> **Lemma 3.2** (growth). For all $R\ge1$ and $\varepsilon>0$ there is $\Lambda=\Lambda(R,\varepsilon)$ such that for every $n\ge4R$ and every real trigonometric polynomial $T\not\equiv0$ of degree at most $n$ the set
> $$E(T)=\Big\{s\in[0,2\pi):\max_{\zeta\in\mathbb C,|\zeta|\le R/n}|T(s+\zeta)|>e^\Lambda|T(s)|\Big\}$$
> has measure at most $2\pi\varepsilon$.

*Proof.* Let $\rho=R/n\le\frac14$, $T=A\prod_{l=1}^{2d}\sin\frac{\zeta-z_l}2$ as above, $\|w\|=\operatorname{dist}(w,2\pi\mathbb Z)$ for $w\in\mathbb C$. We use $|\sin\frac w2|\ge\|w\|/\pi$ for all $w$, and $|\sin\frac w2|\le|w|$ for $|w|\le1$. Let
$$\Sigma(s)=\sum_l\min\big(1,\rho^2\|s-z_l\|^{-2}\big),\qquad\int_0^{2\pi}\Sigma\,ds\le2d\cdot4\rho\le8R .$$
Let $K_1,K_2\ge1$ and $0<\kappa<1$. Outside a set of measure at most $\frac{8R}{K_1}+4\kappa R+\frac8{K_2}$ we have
$$\Sigma(s)\le K_1,\qquad\|s-z_l\|\ge\kappa\rho\ \text{ for all }l,\qquad|T'(s)|\le K_2n|T(s)|$$
(Chebyshev; $2d$ intervals of length $2\kappa\rho$; Lemma 3.1). Fix such $s$, and call $l$ near if $\|s-z_l\|<2\rho$. There are at most $4K_1$ near indices. For $|\zeta|\le\rho$
$$\log\Big|\frac{T(s+\zeta)}{T(s)}\Big|=\sum_{l\text{ near}}\log\Big|\frac{\sin\frac{s+\zeta-z_l}2}{\sin\frac{s-z_l}2}\Big|+\operatorname{Re}\big(g(\zeta)-g(0)\big),\qquad g(\zeta)=\sum_{l\text{ not near}}\log\sin\tfrac{s+\zeta-z_l}2,$$
$g$ being holomorphic for $|\zeta|<2\rho$. Each near term is at most $\log\frac{3\rho}{\kappa\rho/\pi}=\log\frac{3\pi}\kappa$. For $l$ not near and $|\zeta|\le\rho$, $\|s+\zeta-z_l\|\ge\frac12\|s-z_l\|$; so $|g''(\zeta)|\le\frac14\sum\frac{4\pi^2}{\|s-z_l\|^2}\le\pi^2K_1\rho^{-2}$. Finally
$$g'(0)=\frac{T'(s)}{T(s)}-\frac12\sum_{l\text{ near}}\cot\frac{s-z_l}2,\qquad|g'(0)|\le K_2n+4K_1\cdot\frac2{\kappa\rho},$$
since $\frac12|\cot\frac w2|\le\frac{\pi\cosh(1/4)}{2\|w\|}\le\frac2{\|w\|}$ for $|w|\le\frac12$. Altogether
$$\log\Big|\frac{T(s+\zeta)}{T(s)}\Big|\le4K_1\log\frac{3\pi}\kappa+\frac{\pi^2}2K_1+K_2R+\frac{8K_1}\kappa=:\Lambda .$$
Choose $K_1,K_2,\kappa$ depending on $R,\varepsilon$ so that the exceptional measure is at most $2\pi\varepsilon$. $\square$

> **Lemma 3.3.** Let $r_k\uparrow j_1$, let $L_k$ be second order elliptic operators on $B(0,r_k)\subset\mathbb R^2$ whose coefficients converge to those of $\Delta+1$ in $C^\infty$ on compact subsets of $B(0,j_1)$, and let $L_kv_k=0$, $v_k>0$, $v_k(0)=1$. Then $v_k\to J_0(|y|)$ locally uniformly in $B(0,j_1)$.

*Proof.* By Harnack's inequality and elliptic estimates every subsequence has a further subsequence which converges in $C^\infty_{loc}$ to some $v\ge0$ with $\Delta v+v=0$, $v(0)=1$. In polar coordinates $v=\sum_{m\in\mathbb Z}c_mJ_{|m|}(\rho)e^{im\varphi}$ with $c_0=1$. For $m\ne0$ and $\rho<j_1$
$$|c_m|\,J_{|m|}(\rho)=\Big|\frac1{2\pi}\int_0^{2\pi}v(\rho,\varphi)e^{-im\varphi}d\varphi\Big|\le\frac1{2\pi}\int_0^{2\pi}v(\rho,\varphi)\,d\varphi=J_0(\rho).$$
Let $\rho\uparrow j_1$. The right-hand side tends to $0$ and $J_{|m|}(j_1)>0$; so $c_m=0$. $\square$

> **Lemma 3.4.** Let $D_k\subset\mathbb R^2$ be bounded, simply connected open sets with $\limsup\mathcal H^1(\partial D_k)\le2\pi j_1$ and $\liminf|D_k|\ge\pi j_1^2$. Then there are points $a_k$ and numbers $r_k\uparrow j_1$ with $B(a_k,r_k)\subset D_k$ for all large $k$.

*Proof.* It suffices to show: for every $\beta>0$ and every subsequence there is a further subsequence along which $D_k$ contains a disc of radius $j_1-2\beta$. $\partial D_k$ is connected, because $D_k$ is bounded and simply connected; so $\operatorname{diam}D_k\le\mathcal H^1(\partial D_k)$ is bounded, and we may translate the $D_k$ into a fixed disc. The perimeters satisfy $P(D_k)\le\mathcal H^1(\partial D_k)$. By compactness in $BV$, $1_{D_k}\to1_E$ in $L^1$ along a subsequence, $|E|\ge\pi j_1^2$ and $P(E)\le2\pi j_1$. By the isoperimetric inequality and its case of equality $E$ is (up to a null set) a disc of radius $j_1$, say $B(0,j_1)$. Suppose that for infinitely many $k$ there is $x_k\in B(0,j_1-2\beta)\setminus D_k$. $|B(x_k,\frac\beta4)\setminus D_k|\to0$, so $B(x_k,\frac\beta4)$ meets $D_k$ and hence $\partial D_k$. $\partial D_k$ is connected and not contained in $B(0,j_1-\beta)$ for large $k$ (otherwise $D_k\subset B(0,j_1-\beta)$ would be too small). So $\mathcal H^1(\partial D_k\cap B(0,j_1-\beta))\ge\frac{3\beta}4$. In the open set $A=\{|x|>j_1-\beta\}$ lower semicontinuity of the perimeter gives $\liminf\mathcal H^1(\partial D_k\cap A)\ge\liminf P(D_k;A)\ge P(E;A)=2\pi j_1$. Together $\liminf\mathcal H^1(\partial D_k)\ge2\pi j_1+\frac{3\beta}4$ along these $k$, a contradiction. $\square$

### 3.2 The good components

Suppose that (a) is false for some $\eta$; it is then false for all smaller $\eta$, so let $\eta\in(0,1)$. There are $\varepsilon_k\to0$, $n=n_k\to\infty$ and $0\ne f=f_k\in\mathcal H_n$ such that more than $\eta n^2$ components $K$ of $Z(f)$ satisfy $\mathcal H^1(K)\le(1+\varepsilon_k)\ell_n$, where $\ell_n=2\pi\sin\theta_n=(1+o(1))\frac{2\pi j_1}n$. Let $K_i$, $i\in\mathcal I_k$, be these components; $\#\mathcal I_k>\eta n^2$. All $o(1)$ refer to $k\to\infty$ and are uniform in all other data.

Let $\Omega_i$ be a component of $S^2\setminus K_i$ with $|\Omega_i|\le2\pi$ (Lemma 1.1). As in Lemma 1.2, $\partial\Omega_i\subset K_i$ and $|\Omega_i|\ge|B(\theta_n)|=(1+o(1))\pi j_1^2n^{-2}$. By (I), $2\pi|\Omega_i|\le|\Omega_i|(4\pi-|\Omega_i|)\le(1+\varepsilon_k)^2\ell_n^2$; so $|\Omega_i|=O(n^{-2})$, and then $|\Omega_i|\le(1+o(1))\pi j_1^2n^{-2}$. If $f$ had a zero in $\Omega_i$, it would take both signs in $\Omega_i$ by (S), and $\Omega_i$ would contain two nodal domains (a nodal domain which meets $\Omega_i$ is contained in it), each of area at least $|B(\theta_n)|$: impossible for large $k$. So $\Omega_i$ is a nodal domain. Different $i$ give different nodal domains, because $\emptyset\ne\partial\Omega_i\subset K_i$; so the $\Omega_i$ are pairwise disjoint. $\Omega_i$ is simply connected, since $K_i$ is connected.

The maps $x\mapsto n\exp_p^{-1}(x)$ on $B(p,\frac{100}n)$ change lengths by factors $1+O(n^{-2})$, and for large $k$ both $K_i$ and $\Omega_i$ lie in a disc of radius $\frac{20}n$: $K_i$ is connected, so its diameter is at most $\mathcal H^1(K_i)\le\frac{20}n$, and the complement of the disc is contained in one component of $S^2\setminus K_i$, whose area is too large for $\Omega_i$. By Lemma 3.4, applied to a sequence of worst choices of $i$, there are $r_k\uparrow j_1$ and points $p_i\in\Omega_i$ with
$$B\big(p_i,\tfrac{r_k}n\big)\subset\Omega_i\qquad(i\in\mathcal I_k).\tag{3.1}$$
Put $c_i=f(p_i)\ne0$ and $v_i(y)=f(\exp_{p_i}(y/n))/c_i$, $y\in\mathbb R^2\cong T_{p_i}S^2$. In $B(0,r_k)$ the function $v_i$ is positive and satisfies $\Delta_{g_k}v_i+(1+\frac1n)v_i=0$, where $g_k$ (the metric of $S^2$ in normal coordinates, scaled by $n$) converges to the Euclidean metric in $C^\infty_{loc}$. By Lemma 3.3, for every $\rho<j_1$
$$\max_{i\in\mathcal I_k}\ \max_{|y|\le\rho}\big|v_i(y)-J_0(|y|)\big|\to0.\tag{3.2}$$

### 3.3 Typical arcs

Put $\delta=\frac\eta8$, $\varepsilon=\delta^{3/2}$, $R=\frac{40}\eta$, and let $\Lambda=\Lambda(R,\varepsilon)$ be the constant of Lemma 3.2. Let $C$ be a great circle with $f|_C\not\equiv0$, and $E(C)\subset C$ the exceptional set of $T=f\circ C$; $|E(C)|\le2\pi\varepsilon$ for $n\ge4R$. For $i\in\mathcal I_k$ let $d_i=d_i(C)=n\operatorname{dist}(p_i,C)$ and let $q_i$ be the point of $C$ closest to $p_i$.

If $d_i\le j_1-2\delta$, then $J_i=C\cap B(p_i,\frac{j_1-\delta}n)$ is an arc with midpoint $q_i$ and length
$$|J_i|=(1+o(1))\tfrac2n\sqrt{(j_1-\delta)^2-d_i^2}\ \ge\ (1+o(1))\tfrac2n\sqrt{\delta(2j_1-3\delta)}\ \ge\ \tfrac{\sqrt\delta}n,$$
and $J_i\subset\Omega_i$ for large $k$, by (3.1). We call the index $i$ **typical for $C$** if $d_i\le j_1-2\delta$ and $J_i\not\subset E(C)$. The arcs $J_i$ are pairwise disjoint; so at most $\frac{2\pi\varepsilon}{\sqrt\delta/n}=2\pi\delta n$ of them are contained in $E(C)$. By (0.1), for large $k$,
$$\mathbb E_C\#\{\text{typical }i\}\ \ge\ \#\mathcal I_k\,\sin\frac{j_1-2\delta}n-2\pi\delta n\ \ge\ 1.8\,\eta n-0.8\,\eta n=\eta n,\tag{3.3}$$
since $j_1-2\delta\ge2.15$ and $2\pi\delta<0.8\eta$.

> **Lemma 3.5** (typical indices are isolated). For all large $k$, for every great circle $C$ with $f|_C\not\equiv0$ and any two different indices $i,i'$ which are typical for $C$, the distance of $q_i$ and $q_{i'}$ along $C$ is larger than $\frac R{2n}$.

*Proof.* Otherwise there are infinitely many $k$ with counterexamples $C,i,i'$. Parametrize $C$ by $t=n\cdot$(arc length from $q_i$), oriented such that $q_{i'}$ has the parameter $\tau_k\in(0,\frac R2]$. $J_i$ and $J_{i'}$ are disjoint, so $\tau_k\ge\frac n2(|J_i|+|J_{i'}|)\ge\sqrt\delta$. Pass to a subsequence with $\tau_k\to t_0\in[\sqrt\delta,\frac R2]$, $d_i\to d$, $d_{i'}\to d'$; $d,d'\in[0,j_1-2\delta]$. We write $f(t)$ for $f$ on $C$ as a function of $t$; it is a trigonometric polynomial in $t/n$ and extends to complex $t$.

*Convergence.* In the coordinates $y$ of $T_{p_i}S^2$ the circle $C$ converges to a straight line at distance $d$ from $0$, uniformly on bounded $t$-intervals. So by (3.2)
$$\frac{f(t)}{c_i}\to J_0\big(\sqrt{d^2+t^2}\big)\quad\text{uniformly for }|t|\le a:=\tfrac12\sqrt{(j_1-\delta)^2-d^2}>0.$$
Since $i$ is typical, there is a point of $J_i\setminus E(C)$, with parameter $t_k$ say, $|t_k|\le3$; along a subsequence $t_k\to t^*$. By (3.2), $|f(t_k)|\le2|c_i|$ for large $k$; so $|f(t)|\le2e^\Lambda|c_i|$ for complex $t$ with $|t-t_k|\le R$. By Montel's theorem a subsequence of $f(t)/c_i$ converges locally uniformly in $|t-t^*|<R$ to a holomorphic function, which equals $J_0(\sqrt{d^2+t^2})$ on $[-a,a]$. $J_0$ is even, so
$$G(t)=J_0\big(\sqrt{d^2+t^2}\big)$$
is an entire function, and $f(t)/c_i\to G(t)$ locally uniformly for $|t|<R-3$. In the same way, along a further subsequence,
$$\frac{f(t)}{c_{i'}}\to G'(t)=J_0\big(\sqrt{d'^2+(t-t_0)^2}\big)\quad\text{locally uniformly for }|t-t_0|<R-3 .$$

*Contradiction.* $R\ge40$ and $0<t_0\le\frac R2$; so the two discs overlap. $G$ and $G'$ do not vanish identically; hence $c_{i'}/c_i$ converges to a number $c\ne0$, and $G=cG'$ on the overlap, so on $\mathbb C$. $G$ is even and $G'(t_0+t)=G'(t_0-t)$. Therefore
$$G(2t_0+t)=c\,G'(2t_0+t)=c\,G'(-t)=G(-t)=G(t)\qquad(t\in\mathbb C):$$
$G$ has the real period $2t_0\ne0$. But $G(t)=J_0(\sqrt{d^2+t^2})\to0$ as $t\to+\infty$. So $G\equiv0$, a contradiction. $\square$

### 3.4 End of the proof of (a)

By Lemma 3.5 the points $q_i$, $i$ typical for $C$, are more than $\frac R{2n}$ apart on the circle $C$ of length $2\pi$. So for large $k$ and almost every $C$ their number is at most $\max(1,\frac{4\pi n}R)=\frac\pi{10}\eta n<\eta n$. This contradicts (3.3). $\square$

*Remarks.* 1. Almost minimality of the $K_i$ is used only for (3.1) and (3.2).
2. The $\varepsilon$ of the theorem is necessarily very small for small $\eta$, at least as far as local arguments go: the function $\cos x+\cos(\frac x2+\frac{\sqrt3}2y)+\cos(\frac x2-\frac{\sqrt3}2y)$ solves $\Delta u+u=0$, it has one component of $\{u=0\}$ in each cell of area $8\pi^2/\sqrt3$ (this would be $0.2756n^2$ on the sphere), and the length of these components is only $1.0004$ times the minimal length $2\pi j_1$ [numerical]. So the proof of (b) gives only a tiny improvement of $1/j_1$, and none is claimed.

---

## 4. Theorem 4: spheres of higher dimension and flat tori

For $d\ge2$ let $\mathcal H_n(S^d)$ be the spherical harmonics of degree $n$ on $S^d$ (eigenvalue $n(n+d-1)$), $\sigma_{d-1}=\mathcal H^{d-1}(S^{d-1})$, and let $\theta_{n,d}$ be the radius of the cap of $S^d$ with first Dirichlet eigenvalue $n(n+d-1)$, i.e. the smallest zero of the Gegenbauer polynomial $C_n^{((d-1)/2)}(\cos\theta)$. $n\theta_{n,d}\to j_{\frac d2-1,1}$.

> **Theorem 4.** (a) For $0\ne f\in\mathcal H_n(S^d)$ the number of components of $Z(f)$ is at most $n\,(\sin\theta_{n,d})^{-(d-1)}$. Hence
> $$\limsup_{n\to\infty}\frac1{n^d}\max_{\mathcal H_n(S^d)}N\le\big(j_{\frac d2-1,1}\big)^{-(d-1)} .$$
> (b) Let $\mathbb T=\mathbb R^2/\Lambda$ be a flat torus with systole $s$, and let $-\Delta f=\lambda^2f$, $\lambda>0$, $f\not\equiv0$. Then
> $$\mathcal H^1(Z(f))\le\tfrac12\lambda|\mathbb T|,\qquad N(f)\le\frac{\lambda^2|\mathbb T|}{4\pi j_1}+\frac{\lambda|\mathbb T|}s .$$

*Comparison.* For nodal domains the Faber–Krahn argument gives $|S^d|/(\omega_dj^d)$ in (a), with $j=j_{\frac d2-1,1}$ and $\omega_d$ the volume of the unit ball. The quotient of the two constants is $\frac{j\,\Gamma(\frac{d+1}2)}{2\sqrt\pi\,\Gamma(\frac d2+1)}$: $0.601,0.667,0.718,\dots,0.989$ for $d=2,3,4,\dots,12$, and $1.015$ for $d=13$ [numerical, `code_A/output.txt`]. In (b) the bound for domains is $\lambda^2|\mathbb T|/(\pi j_1^2)$, larger by the factor $4/j_1=1.66$.

*Proof of (a).* A great circle on which $f\not\equiv0$ meets $Z(f)$ in at most $2n$ points; a hyperplane section $S^{d-1}$ is met by almost every great circle in 2 points. Crofton's formula gives $\mathcal H^{d-1}(Z(f))\le n\sigma_{d-1}$ (Gichev, Theorem 3). Lemma 1.1 holds on $S^d$ with the same proof, since $H_1(S^d)=0$. In Lemma 1.2 take a component $U$ of $S^d\setminus K$ with at most half of the total volume; by Faber–Krahn (Sperner) its volume is at least that of the cap of radius $\theta_{n,d}\le\frac\pi2$, and by the isoperimetric inequality on $S^d$ (Schmidt) $\mathcal H^{d-1}(K)\ge P(U)\ge\sigma_{d-1}(\sin\theta_{n,d})^{d-1}$. Divide. $\square$

*Proof of (b).* *Length.* $f(x)=\sum_{k\in\Lambda^*,|k|=\lambda}c_ke^{ik\cdot x}$ is a finite sum, of $M$ terms say. Let $e$ be a unit vector such that the numbers $k\cdot e$ are pairwise different (almost every $e$ has this property) and $S>0$. By the coarea formula on $Z(f)$, with $\nu$ the unit normal,
$$\frac1S\int_{\mathbb T}\#\{t\in[0,S):x+te\in Z(f)\}\,dx=\int_{Z(f)}|e\cdot\nu|\,d\mathcal H^1 .$$
For every $x$ the function $t\mapsto f(x+te)$ is a nonzero exponential sum with real frequencies $k\cdot e\in[-\lambda,\lambda]$, at most $M$ of them; it has at most $\frac{\lambda S}\pi+M-1$ zeros in $[0,S)$ (Pólya; Langer 1931). Let $S\to\infty$: $\int_{Z(f)}|e\cdot\nu|\,d\mathcal H^1\le\frac{\lambda|\mathbb T|}\pi$. Integrate over $e$; the average of $|e\cdot\nu|$ is $\frac2\pi$. So $\mathcal H^1(Z(f))\le\frac12\lambda|\mathbb T|$.

*Components.* Let $K$ be a component of $Z(f)$ with $\mathcal H^1(K)<\frac s2$. $K$ is connected, so it has diameter less than $\frac s2$, which is the injectivity radius of $\mathbb T$; so $K$ lies in a disc that lifts isometrically to $\mathbb R^2$, and the lift $\tilde K$ of $K$ is a compact component of the zero set of the lift $\tilde f$ (the full preimage of $K$ is the disjoint union of the translates of $\tilde K$). The proof of Lemma 1.1 on $\mathbb R^2$ ($H_1(\mathbb R^2)=0$) shows that $\mathbb R^2\setminus\tilde K$ is disconnected. Only one of its components is unbounded; let $U$ be a bounded one. $\partial U\subset\tilde K$, so $U$ contains a nodal domain of $\tilde f$, $\lambda_1(U)\le\lambda^2$, $|U|\ge\pi j_1^2\lambda^{-2}$ by Faber–Krahn, and $\mathcal H^1(K)\ge P(U)\ge2\pi j_1/\lambda$. The number of these $K$ is at most $\frac12\lambda|\mathbb T|\cdot\frac\lambda{2\pi j_1}$. The number of components with $\mathcal H^1(K)\ge\frac s2$ is at most $\frac12\lambda|\mathbb T|\cdot\frac2s$. $\square$

---

## 5. Bearing on the question

- N089 asks for the sharp asymptotic constant $\kappa_N$ in the upper bound for the number of nodal components. The known interval shrinks from $[0.25108,\,0.6916)$ to $[0.25108,\,0.41583)$. For the first time the upper bound for components is not the one for domains, and by Corollary 2(a) the two problems have different answers.
- The value of $\kappa_N$ stays open. Theorem 3 shows that $1/j_1$ is not the value.
- *What local arguments can give at best.* For every $R$ the function
$$u(x,y)=\sin\tfrac x{\sqrt2}\,\sin\tfrac y{\sqrt2}+\varepsilon\cosh x\,\cos(\sqrt2\,y)$$
solves $\Delta u+u=0$. At the crossings $(\sqrt2\,\pi k,\sqrt2\,\pi l)$ of the grid the second term is $\varepsilon\cosh x>0$; so for small $\varepsilon=\varepsilon(R)$ every negative square inside $B(0,R)$ contains its own component of $\{u=0\}$ (the argument is the one used for $n=4$ in Corollary 2), which makes $\frac{|B(0,R)|}{4\pi^2}-O(R)$ components. The corresponding number on the sphere is $n^2/\pi=0.318\,n^2$. So an argument that uses only the equation in discs of radius $O(1/n)$ cannot give a constant below $1/\pi$, and Theorem 1 is within the factor $\pi/j_1=1.31$ of this barrier. A short random search on flat tori (eigenspaces with 4 and 6 pairs of frequencies) found no pattern denser than the square grid [numerical, no proof]. To go from $1/\pi$ to $\frac14$ one has to use the sphere globally.

## 6. Literature and credit

- *Length:* $\mathcal H^1(Z(f))\le2\pi n$ is Theorem 3 of V. M. Gichev, *Some remarks on spherical harmonics*, St. Petersburg Math. J. 20 (2009), arXiv:0705.2547 (in all dimensions). The paper also notes that a disc of radius less than $\theta_n$ contains no component of $Z(f)$, but does not count components.
- *Areas:* Å. Pleijel, Comm. Pure Appl. Math. 9 (1956); J. Peetre 1957; P. Bérard, D. Meyer 1982 (manifolds). Improvements by tiny amounts: J. Bourgain, IMRN 2015; S. Steinerberger, Ann. Henri Poincaré 15 (2014); H. Donnelly, Ann. Global Anal. Geom. 46 (2014) (closed manifolds).
- *Components of $Z(f)$, statements found:* A. Eremenko, D. Jakobson, N. Nadirashvili, Ann. Inst. Fourier 57 (2007), Remark 1.2: "the best upper estimates known to the authors are $n^2+O(n)$" and, for large $n$, Pleijel's $0.69n^2$; "It seems difficult to determine the largest possible number of components". J. Leydold, Topology 35 (1996); V. N. Karpushkin 1985–2010; F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009): length $\le Cn$ is used to bound the number of *large* components, without constants. J. Bourgain, *On toral eigenfunctions and the random wave model*, Israel J. Math. 201 (2014), quotes $4/j_1^2$ as the general deterministic upper bound. P. Bérard, B. Helffer, Monatsh. Math. 180 (2016), §5: domains.
- *Faber–Krahn on spheres:* E. Sperner, Math. Z. 134 (1973). *Isoperimetric inequality:* E. Schmidt, Math. Z. 49 (1943). *Local structure of nodal sets:* S.-Y. Cheng, Comment. Math. Helv. 51 (1976). *Zeros of Legendre polynomials:* G. Szegő, *Orthogonal Polynomials*, §6.3.
- Searches of 22 December 2026 (arXiv: spherical harmonics and nodal; Pleijel; nodal components and upper bound; web: components, length, Faber–Krahn; tori): nothing newer on components, and no text with the constant $1/j_1$.

**Verdict.** Each ingredient of Theorem 1 is classical and the combination is short; I have not found it stated anywhere, and the sources which discuss the number of components quote the bound for domains. Corollary 2(a), (b) and Theorem 3 appear to be new as well.

## 7. Steps to attack hardest

1. Lemmas 1.1 and 1.2 for singular $f$: that $U$ (an arbitrary component of $S^2\setminus K$) has perimeter at most $\mathcal H^1(K)$, and that the lengths of different components add up to at most $2\pi n$.
2. Lemma 1.3: the graph of components and nodal domains is a tree also for singular $f$.
3. Lemma 3.1: the harmonic function $\omega\circ G$ and its boundary values; Lemma 3.2: the far zeros, where Lemma 3.1 is applied to all zeros and the near ones are subtracted.
4. (3.3): the expectation over great circles and the exceptional set $E(C)$.
5. Lemma 3.5: convergence in a complex disc of radius $R$ around a point of $J_i\setminus E(C)$, for two different normalizations of the same function; the periodicity argument; $t_0\ne0$.
6. Lemma 3.4 for simply connected sets whose boundary is only known to be a connected set of finite length.
7. Corollary 2(b): the numerical inequalities; (c): the count 6 for $n=4$.

## 8. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Partial results (December 2026).}
Let $\kappa_N=\limsup_n n^{-2}\max N(f)$ and $\kappa_D=\limsup_n n^{-2}\max D(f)$, where $N(f)$ and $D(f)$ are the
numbers of components of the nodal set and of nodal domains of a spherical harmonic $f$ of degree $n$. Counting length
instead of area gives, for every $f$,
\[
  N(f)\le\frac{n}{\sin\theta_n},\qquad\text{hence}\qquad \kappa_N\le\frac1{j_{0,1}}=0.4158\ldots,
\]
where $\theta_n$ is the first zero of $P_n(\cos\theta)$: every great circle meets the nodal set in at most $2n$ points, so
its length is at most $2\pi n$, and by the Faber--Krahn and the isoperimetric inequality every component has length at least
$2\pi\sin\theta_n$. The constant is not attained: for every $\eta>0$ there is
$\varepsilon>0$ such that, for large $n$, at most $\eta n^2$ components have length $\le(1+\varepsilon)2\pi\sin\theta_n$; hence
$\kappa_N<1/j_{0,1}$. In particular $\kappa_N<\frac12\le\kappa_D$, and for
$n\ge2$ the maximal number of nodal domains is attained only by harmonics with singular nodal sets. The known bounds are now
$0.2510\le\kappa_N<0.4159$; the value of $\kappa_N$ is open.
```

---

## Errata after the audit (22 December 2026, 06:36 PT)

Sources: `audit_hostile_A.md` (md5 b06befd3e14fd7c4bfbb2b0d32f454ce) and `blind_reconstruction_A.md` (md5 53f779a22f6c22c160d7054dd3b33c9b). All statements were confirmed and no argument changes. The text above is unchanged; the following corrections apply to it.

**E1 (Status, Section 5; credit).** J. Jung, *Bounding the number of nodal domains of eigenfunctions without singular points on the square*, Israel J. Math. 238 (2020), 1–11, arXiv:1712.09457, bounds the number of components of the nodal set by counting zeros on a mesh of lines: at most $(\frac2\pi+O(j^{-1/2}))\,j$ nodal domains for the $j$-th eigenfunction of the unit square if it has no singular points, and a similar bound on $\mathbb R^2/\mathbb Z^2$ if the frequencies avoid a sector. Read therefore:
- Status: "No better upper bound for the components on the sphere was known for large $n$ (for small $n$: Harnack's bound, E3; for the square and for some tori: Jung)".
- Section 5: "On the sphere, for large $n$, this is the first upper bound for components which is not the one for domains, as far as we can tell".

**E2 (Lemma 1.3, Corollary 2(b); credit).** The formula $\sum(\operatorname{ord}-1)=D-N-1$ is Lemma 8 of J. Leydold, *On the number of nodal domains of spherical harmonics*, Topology 35 (1996), 301–321. The existence and uniqueness of the invariant component for odd $n$ is stated there in Section 2; the parity of $N$ for non-singular $f$ is in the Introduction of Eremenko–Jakobson–Nadirashvili (2007). The bound $\mathcal H^1(K_0)\ge2\pi$ and its use are not in these papers.

**E3 (Status, Corollary 2(b), (c); Harnack's bound).** $Z(f)$ is a double cover of a real projective curve of degree $n$, so Harnack's theorem gives $N\le n^2-3n+4$ for even $n$ and $N\le n^2-3n+3$ for odd $n$ (used by Leydold 1996; for all $f$ by Bertini's theorem and the proof of Lemma 2.1). Theorem 1 is better for every $n\ge4$. In (c) the values for $n\le3$ follow already from Harnack's bound; that 6 components occur for $n=4$ is in Leydold's thesis (1993). The first statement of (b) follows from Harnack's bound for $2\le n\le6$, not for $n=7$.

**E4 (Lemma 1.2; credit).** For nodal domains of plane domains the lower bound $2\pi j_1/\sqrt\lambda$ for the perimeter, from (FK) and the isoperimetric inequality, is in J. Brüning, D. Gromes, Math. Z. 124 (1972), 79–82, and in P. Bérard, B. Helffer, Phil. Trans. R. Soc. A 372 (2014), 20120492, arXiv:1203.3566, (3.3). The comparison of such a bound with the total length, without constants, is used in D. Jakobson, D. Mangoubi, Amer. J. Math. 131 (2009), 1109–1135, Section 10.3 (argument communicated by M. Sodin).

**E5 (Lemma 2.1; credit).** This is Proposition 1 of `paper/spherical-harmonic-components` (folklore).

**E6 (Theorem 4(b)).** *References* for the zeros of exponential sums: G. Pólya, Münch. Sitzungsber. 1920, 285–290; R. E. Langer, Bull. Amer. Math. Soc. 37 (1931), 213–239. *Improvement* (blind reconstruction, Section 8): a component that is not contractible in $\mathbb T$ contains a closed curve of length at least $s$; every other component lifts to a compact component in $\mathbb R^2$ and has length at least $2\pi j_1/\lambda$. So the last term can be halved,
$$N(f)\le\frac{\lambda^2|\mathbb T|}{4\pi j_1}+\frac{\lambda|\mathbb T|}{2s}.$$
Since every component has length at least $\min\{2\pi j_1/\lambda,s\}$, the sum can even be replaced by the maximum of its two terms (remark of the recorder).

**E7 (wording).** Section 5, last sentence: read "To go below $1/\pi$ one has to use the sphere globally" ($\kappa_N>\frac14$ is known). Lemma 3.4: "bounded, connected and simply connected open sets". The random search on flat tori in Section 5 was not checked.

**E8 (the source).** Nazarov and Sodin (ICM 2010, Section 5.2) write about the number of *components*: "Simple examples show that it cannot be less than $(\frac12+o(1))n^2$". The examples are separable harmonics, whose nodal sets are connected. The sentence is true for the number of nodal domains; by Theorem 1 it is false for the number of components for all large $n$.

**E9 (supplement `constructor_A2.md`, Sections 1 and 4; that file is unchanged).** "Sequences with more components must have strongly varying amplitudes" is misleading for $K=\frac12$, because typical random harmonics have $\kappa(f)$ near $0.635$. Say only: a sequence with $N(f_k)/n_k^2$ above $\Theta(K)/j_1$ satisfies $\kappa(f_k)>K$ for large $k$.

**E10.** The text proposed in Section 8 is replaced by the text on the sheet N089.
