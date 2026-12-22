Curated by Paata Ivanisvili

# N093. Half-planes: planar fields without symmetry, and rates for the random plane wave

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), part (a), $m=2$. Target `nodal-half-plane`. Constructor A. Started 00:40 PT, 22 December 2026; reduced version 01:55 PT.

**Status: PROVED (two complements to known results on half-planes).**
(1) Without any symmetry: if only finitely many nodal domains of a planar stationary Gaussian field are unbounded (for instance, if the spectral density is bounded below near $0$), then in every fixed half-plane $H$ almost surely all nodal domains are bounded.
(2) Rates for isotropic fields with spectrum in an annulus, in particular for the random plane wave: a unit segment of $\partial H$ is joined to distance $R$ by a nodal line in $H$ with probability at most $CR^{-c}$, and the nodal domain in $H$ of a point of $\partial H$ has diameter larger than $R$ with probability at most $C(\log R)^{-c}$.

**Known before.** Muirhead, Rivera and Vanneuville (Ann. Probab. 51 (2023), Section 4.2): if $F$ is $C^3$ and invariant under the symmetries of the square and $\kappa(x)\to0$ (random plane wave included), then almost surely no unbounded component of $\{x\in H:F(x)\ge0\}$ or $\{x\in H:F(x)\le0\}$ meets $\partial H$. No rates.
**Fields with a rotation symmetry** are treated in the target `nodal-slit-plane` (all nodal domains are bounded even in the plane cut along a ray). An earlier version of the present report contained a separate proof for half-planes with symmetry; it is superseded.
**Not claimed:** anything about the whole plane.

---

## 1. Claims

$F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$ (finite, nonzero, symmetric): $\mathbb EF(x)F(y)=\kappa(x-y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$. $Z(F)=\{F=0\}$. We choose the coordinates so that the half-planes are $H_t=\{x_2\ge t\}$ and $\{x_2\le t\}$, $t\in\mathbb R$.

**(G)** $\int|\omega|^6d\rho<\infty$; $\rho$ is not carried by a line through $0$; $\rho(\{\omega:\omega_1=c\})=0$ for every $c\in\mathbb R$.

> **Theorem 1.** Assume (G) and that almost surely only finitely many components of $\mathbb R^2\setminus Z(F)$ are unbounded. Then almost surely, for all $t\in\mathbb R$ and $a\in\mathbb R$, all components of $\{x\in H_t:F(x)\ne0\}$ and of $\{x\in H_t:F(x)=a\}$ are bounded, and the same holds for the half-planes $\{x_2\le t\}$.
> The assumption is satisfied if $\int|\omega|^8d\rho<\infty$ and $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$, $c,\delta>0$ (Severo).

> **Corollary 2.** Under the assumptions of Theorem 1, for every $t$ almost surely every unbounded component of $Z(F)$ and every unbounded component of $\mathbb R^2\setminus Z(F)$ meets the line $\{x_2=t\}$ in an unbounded set.

> **Theorem 3 (rates; depends on `nodal-large-components`).** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, $H=\{x_2\ge0\}$. There are $c>0$, $C<\infty$ depending only on $a,b$ such that for $R\ge2$
> (i) $\mathbb P\{\text{some component of }Z(F)\cap H\text{ that meets }[0,1]\times\{0\}\text{ has diameter}>R\}\le CR^{-c}$;
> (ii) $\mathbb P\{\text{the component of }\{x\in H:F(x)\ne0\}\text{ that contains }0\text{ has diameter}>R\}\le C(\log R)^{-c}$.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 1, Corollary 2 | [proved], Sections 3, 4; the example uses Severo's uniqueness theorem (IMRN 2024, Theorem 1.1) |
| Theorem 3 | [proved, given Theorem 2 of `nodal-large-components`], Section 5; (ii) also uses Beliaev–Muirhead–Rivera 2020, Corollary 1.2. Theorem 1 is not used |

## 3. Preliminaries

**3.1 Regularity.** $F\in C^2$ a.s. $F(0)$ is independent of $\nabla F(0)$ and $\mathbb E(\partial_eF)^2=\int\langle\omega,e\rangle^2d\rho>0$ for every unit vector $e$, so $(F(0),\nabla F(0))$ is non-degenerate. By Bulinskaya's lemma and Rice's formula, almost surely $\nabla F\ne0$ on $Z(F)$, $F$ has only simple zeros on each line $\{x_2=t\}$, $\{x_1=t\}$, $t\in\mathbb Q$, and the mean number of zeros on a segment of such a line is at most $C$ times its length.
So $Z(F)$ is a locally finite disjoint union of *loops* (Jordan curves) and *proper lines* (closed sets homeomorphic to $\mathbb R$). Let $\mathcal L$ be the set of proper lines in $Z(F)$. Every $L\in\mathcal L$ cuts the plane into two domains, both unbounded.

Let $\ell_t=\{x_2=t\}$. For $t\in\mathbb Q$, $Z(F)$ crosses $\ell_t$ transversally. So $Z(F)\cap H_t$ is a locally finite disjoint union of loops and proper lines in the interior of $H_t$, compact arcs with two endpoints on $\ell_t$, and *half-lines* (closed, homeomorphic to $[0,\infty)$, the endpoint on $\ell_t$); arcs and half-lines meet $\ell_t$ only in their endpoints. The same holds for $\{x_2\le t\}$.

**3.2 Ergodicity.** The shift by $(s,0)$ acts on the Gaussian space of $F$, isometric to a subspace of $L^2(\rho)$, as multiplication by $e^{is\omega_1}$. By (G) the image of $\rho$ under $\omega\mapsto\omega_1$ has no atoms. So the horizontal shifts are ergodic (Maruyama): *an event that is invariant under all horizontal shifts has probability $0$ or $1$.*

**3.3 Equivariant heights.** Let $\beta(F)\in[-\infty,\infty]$ be measurable with $\beta(F(\cdot+(0,s)))=\beta(F)-s$ for all $s$. Then $\beta\in\{-\infty,\infty\}$ a.s., because the restriction to $\mathbb R$ of the law of $\beta$ is a finite translation-invariant measure.

**Lemma 3.1 (separation).** Let $D$ be $\mathbb R^2$, or $H_t$ or $\{x_2\le t\}$ with $t\in\mathbb Q$, or a closed rectangle with sides on the lines $\{x_1=t\}$, $\{x_2=t\}$, $t\in\mathbb Q$. If $x,y\in D\setminus Z(F)$ lie in different components of $D\setminus Z(F)$, then some component $\Gamma$ of $Z(F)\cap D$ separates $x$ from $y$ in $D$, i.e. every path in $D$ from $x$ to $y$ meets $\Gamma$.
*Proof.* Every component of $Z(F)\cap D$ cuts $D$ into two sides. Let $V$ be the component of $D\setminus Z(F)$ that contains $x$, and $B$ the component of $D\setminus\bar V$ that contains $y$. The boundary $\partial_DB$ of $B$ in $D$ is non-empty and contained in $Z(F)\cap\bar V$. Let $\Gamma$ be a component of $Z(F)\cap D$ that meets $\partial_DB$ at $p$. Near $p$ one side of $\Gamma$ belongs to $V$ and the other to $B$.
As $F\ne0$ near $\Gamma$ off $\Gamma$, the same is true along all of $\Gamma$, and $\Gamma\subset\bar V$, so $\Gamma\cap B=\varnothing$. If another component $\Gamma'$ also met $\partial_DB$, we could go from $\Gamma$ to $\Gamma'$ inside $V$, cross $\Gamma'$, return to $\Gamma$ inside $B$ and cross $\Gamma$: a closed curve in $D$ that crosses $\Gamma$ exactly once. This is impossible. So $\partial_DB\subset\Gamma$, and every path from $y\in B$ to $x\notin B$ meets $\Gamma$. $\square$

## 4. Proof of Theorem 1 and of Corollary 2

Assume (G) and that almost surely only finitely many components of $\mathbb R^2\setminus Z(F)$ are unbounded. If $\mathcal L\ne\varnothing$, every component of $\mathbb R^2\setminus\bigcup\mathcal L$ contains a component of $\mathbb R^2\setminus Z(F)$ that touches a line $L\in\mathcal L$ and is therefore unbounded. So $\mathcal L$ is finite almost surely. We consider the half-planes $H_t$; for $\{x_2\le t\}$ the proofs are the same.

**Lemma 4.1.** For $t\in\mathbb Q$ almost surely $Z(F)\cap H_t$ contains no half-line.
*Proof.* Let $P\subset\mathbb R$ be the set of $s$ such that $(s,t)$ is the endpoint of a half-line. Different half-lines are disjoint. Each of them is contained in a line $L\in\mathcal L$ and contains one of the two ends of $L$. So each $L$ contains at most two half-lines, and $\#P\le2\#\mathcal L<\infty$. $P$ is a stationary point process on $\mathbb R$ with finitely many points, so it is empty. $\square$

**Lemma 4.2.** For $t\in\mathbb Q$ almost surely no unbounded component of $\{x\in H_t:F(x)\ne0\}$ meets $\ell_t$.
*Proof.* *At most one unbounded component meets $\ell_t$.* Suppose $U_1\ne U_2$ are two such components and $u_i\in U_i\cap\ell_t$. By Lemma 3.1 with $D=H_t$ some component $\Gamma$ of $Z(F)\cap H_t$ separates $u_1$ from $u_2$ in $H_t$. $\Gamma$ meets the segment $[u_1,u_2]\subset\ell_t$; so by Lemma 4.1 it is a compact arc with two endpoints on $\ell_t$. Then $H_t\setminus\Gamma$ has one bounded and one unbounded component. The sets $U_1,U_2$ are connected, unbounded and disjoint from $\Gamma$; so both are in the unbounded
component, a contradiction.
*None.* Let $T_\pm$ be the event that exactly one unbounded component of $\{x\in H_t:F(x)\ne0\}$ meets $\ell_t$ and that $\pm F>0$ on it. $T_+$ and $T_-$ are invariant under horizontal shifts, so they have probability $0$ or $1$ (3.2). They are disjoint, and $\mathbb P(T_+)=\mathbb P(T_-)$ because $-F$ has the law of $F$. So both have probability $0$. $\square$

**Lemma 4.3.** Almost surely no $L\in\mathcal L$ is contained in a half-plane $H_t$, $t\in\mathbb R$.
*Proof.* Let $\beta$ be the minimum of the numbers $\inf_Lx_2$ over the lines $L\in\mathcal L$ with $\inf_Lx_2>-\infty$, and $\beta=\infty$ if there is no such line. As $\mathcal L$ is finite, $\beta>-\infty$. $\beta$ is equivariant in the sense of 3.3. So $\beta=\infty$ almost surely. $\square$

*Proof of Theorem 1.* Let first $t\in\mathbb Q$, and suppose that $U$ is an unbounded component of $\{x\in H_t:F(x)\ne0\}$. By Lemma 4.2, a.s. $U\cap\ell_t=\varnothing$. So $U$ is a component of $\mathbb R^2\setminus Z(F)$ contained in the interior of $H_t$. Let $B$ be the component of $\mathbb R^2\setminus\bar U$ that contains $\{x_2<t\}$. As in the proof of Lemma 3.1, $\partial B$ is contained in one component $\Gamma$ of $Z(F)$, $\Gamma\subset\bar U$, and $\Gamma$ separates $B$ from $U$. If $\Gamma$ were a loop, $B$ or $U$ would be bounded. So $\Gamma\in\mathcal L$
and $\Gamma\subset\bar U\subset H_t$, which contradicts Lemma 4.3. So a.s. all components of $\{x\in H_t:F(x)\ne0\}$ are bounded, for all $t\in\mathbb Q$. For real $t$ choose a rational $t'<t$: every component of $\{x\in H_t:F(x)\ne0\}$ is contained in one of $\{x\in H_{t'}:F(x)\ne0\}$.
For $a\ne0$ every component of $\{x\in H_t:F(x)=a\}$ is contained in a component of $\{x\in H_t:F(x)\ne0\}$. For $a=0$ and $t\in\mathbb Q$ the components of $Z(F)\cap H_t$ are loops, compact arcs, half-lines (excluded by Lemma 4.1) and proper lines (excluded by Lemma 4.3); for real $t$ argue as before.
*The example.* By Severo's theorem $\{F\ge0\}$ and $\{F\le0\}$ have at most one unbounded component each. $\square$

*Proof of Corollary 2.* Let $U$ be an unbounded component of $\mathbb R^2\setminus Z(F)$. If $U\cap\ell_t$ were bounded, it would be a finite union of intervals (or empty). Every component of $U\cap\{x_2\ge t\}$ and of $U\cap\{x_2\le t\}$ that meets $\ell_t$ contains one of these intervals, and one that does not meet $\ell_t$ is equal to $U$. So these sets would have finitely many components, all bounded by Theorem 1, and $U$ would be bounded. The argument for $L\in\mathcal L$ is the same. $\square$

## 5. Proof of Theorem 3

Let $\rho$ be as in Theorem 3. $\rho$ does not charge lines, and 3.1 and Lemma 3.1 hold. Let $\mathcal B(x,R)$ be the closed disc, and $M_R$ the maximal number of pairwise non-overlapping arcs of $Z(F)$ of span $R$ (distance of the endpoints), each with an endpoint $x\in\mathcal B(0,R)$ and contained in $\mathcal B(x,R)$. By Theorem 2 of `nodal-large-components` (level $u=0$) there are $c\in(0,1]$ and $C$, depending only on $a,b$, with $\mathbb EM_R^2\le CR^{2-2c}$ for $R\ge1$. In this section $C$ changes from line to line and depends only on $a,b$.

**5.1 Nodal lines.** For $x\in Z(F)\cap\partial H$ let $\Gamma_x$ be the component of $Z(F)\cap H$ that contains $x$. Let $\lambda_R$ be the mean number of $x\in Z(F)\cap([0,1]\times\{0\})$ with $\Gamma_x\not\subset\mathcal B(x,R)$. Then
$$\lambda_R\le CR^{-c}\qquad(R\ge1).\tag{5.1}$$
Indeed, let $x\in[-R,R]\times\{0\}$ be such a point. The part of $\Gamma_x$ from $x$ to its first point at distance $R$ from $x$ is an arc of span $R$ contained in $\mathcal B(x,R)$. Arcs in different components are disjoint, and a component of $Z(F)\cap H$ contains at most two points of $\partial H$. So there are at most $2M_R$ such points, and $R\lambda_R\le2\mathbb EM_R\le CR^{1-c}$.
If a component of $Z(F)\cap H$ meets $[0,1]\times\{0\}$ at $x$ and has diameter $>2R$, it is not contained in $\mathcal B(x,R)$. So the probability of this is at most $\lambda_R$, which proves (i).

**5.2 Nodal domains; two signs do not coexist.** For $s\in\mathbb R$, $R\ge1$ let $Q_R(s)=[s-R,s+R]\times[0,R]$ and let $\partial^*Q_R(s)$ be the union of its left, right and upper side. Let $\mathcal A^s_\pm(R)$ be the event that a component of $\{x\in Q_R(s):\pm F(x)>0\}$ meets both $[s-1,s+1]\times\{0\}$ and $\partial^*Q_R(s)$. By symmetry and stationarity $a(R):=\mathbb P(\mathcal A_+^s(R))=\mathbb P(\mathcal A_-^s(R))$ does not depend on $s$; it is non-increasing in $R$.
If the component of $\{x\in H:F(x)\ne0\}$ that contains $0$ has diameter $>3R$, it is not contained in $Q_R(0)$, and $\mathcal A^0_+(R)\cup\mathcal A_-^0(R)$ occurs. So
$$\mathbb P\{\text{the component of }0\text{ in }\{x\in H:F(x)\ne0\}\text{ has diameter}>3R\}\le2a(R).\tag{5.2}$$

*Claim.* Let $m\ge1$, $s,s'\in[0,m]$, $R\ge4m+8$. On $\mathcal A_+^s(R)\cap\mathcal A_-^{s'}(R)$ there is $x\in Z(F)\cap([-1,m+1]\times\{0\})$ with $\Gamma_x\not\subset\mathcal B(x,\frac R5)$.
*Proof.* (We may take $m,R$ rational.) Let $Q=Q_{R/2}(\frac m2)$. Then $Q\subset Q_R(s)\cap Q_R(s')$, $Q$ is disjoint from $\partial^*Q_R(s)$ and $\partial^*Q_R(s')$, and $[-1,m+1]\times\{0\}$ is contained in its lower side. So $Q$ contains a path in $\{F>0\}$ from a point $p_+\in[s-1,s+1]\times\{0\}$ to $\partial^*Q$ and a path in $\{F<0\}$ from a point $p_-\in[s'-1,s'+1]\times\{0\}$ to $\partial^*Q$. By Lemma 3.1 with $D=Q$ a component $\Gamma$ of $Z(F)\cap Q$ separates $p_+$ from $p_-$ in $Q$.
It meets the segment $[p_+,p_-]$ at a point $x$. If $\Gamma\cap\partial^*Q=\varnothing$, then the two paths and the connected set $\partial^*Q$ would join $p_+$ to $p_-$ off $\Gamma$. So $\Gamma\subset\Gamma_x$ contains a point of $\partial^*Q$. Its distance from $x$ is at least $\frac R2-\frac m2-1\ge\frac R4$. $\square$

Hence, by (5.1), for every finite set $\Sigma\subset[0,m]$ and $R\ge4m+8$
$$\mathbb P\bigl(\mathcal A_+^s(R)\cap\mathcal A_-^{s'}(R)\text{ for some }s,s'\in\Sigma\bigr)\le C\,m\,R^{-c}.\tag{5.3}$$

**5.3 Mixing.** For $x\ne y$ the vector $(F(x),\nabla F(x),F(y),\nabla F(y))$ is non-degenerate: otherwise $(\alpha+i\langle\beta,\omega\rangle)e^{i\langle x,\omega\rangle}+(\alpha'+i\langle\beta',\omega\rangle)e^{i\langle y,\omega\rangle}=0$ on a circle $|\omega|=r>0$ with real $(\alpha,\beta,\alpha',\beta')\ne0$. Both terms are entire functions of the angle; on a suitable vertical line in the complex angle plane $e^{i\langle y-x,\omega\rangle}$ grows doubly exponentially, the other factors at most exponentially; so all coefficients vanish. Moreover
$|\partial^\alpha\kappa(x)|\le C|x|^{-1/2}$ for $|\alpha|\le2$, because $\kappa(x)=\int J_0(|\omega||x|)d\rho(\omega)$. $\mathcal A^s_+(R)$ is a topological event in the rectangle $Q_R(s)$, whose lower side is divided by the points $(s\pm1,0)$. So by Corollary 1.2 of Beliaev–Muirhead–Rivera, for $R\ge1$ and $|s-s'|\ge v\geq v_0$, $v\ge4R$,
$$|\mathbb P(\mathcal A_+^s(R)\cap\mathcal A_+^{s'}(R))-a(R)^2|\le CR^4v^{-1/2}.\tag{5.4}$$

**5.4 Halving.** Let $A=12/c$, $R_{j+1}=R_j^A$ with a large $R_0$, $a_j=a(R_j)$. We show
$$a_{j+1}\le\tfrac12a_j+CR_j^{-1/2}.\tag{5.5}$$
Let $k=\lceil R_j\rceil$, $v=R_j^{10}$, $s_i=iv$ for $1\le i\le k$, $m=kv\le2R_j^{11}$; then $R_{j+1}\ge R_j^{12}\geq4m+8$. Let $N$ be the number of $i\le k$ for which $\mathcal A_+^{s_i}(R_j)$ occurs. $\mathbb EN=ka_j$, and by (5.4) $\operatorname{Var}N\le ka_j+Ck^2R_j^{4-5}$. So $\mathbb E|N-ka_j|\le k^{1/2}+CkR_j^{-1/2}\le CkR_j^{-1/2}$.
Let $S_\pm$ be the event that $\mathcal A_\pm^{s_i}(R_{j+1})$ occurs for some $i\le k$. $\mathbb P(S_+)=\mathbb P(S_-)$, and by (5.3) $\mathbb P(S_+\cap S_-)\le CR_j^{11}R_{j+1}^{-c}=CR_j^{-1}$. So $\mathbb P(S_+)\le\frac12+CR_j^{-1}$. As $\mathcal A_+^{s_i}(R_{j+1})\subset\mathcal A_+^{s_i}(R_j)\cap S_+$,
$$ka_{j+1}\le\mathbb E[N\mathbf 1_{S_+}]\le ka_j\mathbb P(S_+)+\mathbb E|N-ka_j|\le\tfrac12ka_j+CkR_j^{-1/2},$$
which is (5.5). As $R_j=R_0^{A^j}$, (5.5) gives $a_j\le C2^{-j}$. If $R_j\le R\le R_{j+1}$, then $\log R\le A^{j+1}\log R_0$, so $a(R)\le a_j\le C(\log R)^{-\log2/\log A}$. With (5.2) this proves (ii), with the exponent $\min(c,\log2/\log(12/c))$. $\square$

## 6. Bearing on the question, and what stays open

*Theorem 1* excludes unbounded nodal domains in half-planes for fields with spectral mass near $0$ and no symmetry; we know of no earlier result for such fields. In the whole plane part (a) is known for such fields only under additional conditions (`nodal-domain-bounded`). Without symmetry, and without the finiteness assumption, the statement is open: one would have to exclude infinitely many nodal strips of a fixed direction.

*Theorem 3* gives, as far as we know, the first rates at level $0$ for the random plane wave. In critical percolation the probabilities in (i), (ii) decay like $R^{-1}$ and $R^{-1/3}$. A lower bound for (ii) with the segment $[0,1]\times\{0\}$ instead of $0$ is $\frac1{4R}$: with probability $\frac12$ the square $[0,R]^2$ is crossed vertically by $\{F>0\}$ (duality, rotation by $\pi/2$, $-F\sim F$), and the crossing starts at one of at most $R+1$ unit segments. A power bound in (ii) would need that the number of disjoint nodal arcs that join
$[0,R]\times\{0\}$ to distance $CR$ in $H$ has small mean for some constant $C$; we only have $R^{1-c}$.

## 7. Literature and verdict

Read: S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), no. 5, 1785–1829, arXiv:2010.11770, Section 4.2: half-planes, for fields with the symmetries of the square and $\kappa\to0$, components that meet the boundary; no rates. F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026): for a translation-invariant ergodic edge percolation on $\mathbb Z^2$ with
almost surely finitely many infinite clusters, the restrictions of the primal and of the dual process to a half-plane do not both have infinite clusters. Á. Timár, arXiv:2603.13642 (2026; statements): extension to unimodular planar maps. F. Severo, IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262. D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), 2845–2893, DOI 10.1214/20-AOP1438 (Section 1.3).

Searched on arXiv (22 December 2026): "without FKG" (4), "half-plane" with nodal and Gaussian (0), "half-plane" with percolation and "Gaussian field" (0), "random plane wave" with percolation (2), "monochromatic random wave" with percolation (3), coexistence with "half-plane" and percolation (2).

- Theorem 1: adaptation of the theorem of Klausen and Kravitz to smooth fields (Lemmas 4.2 and 4.3 are close to their arguments), combined with Severo's theorem. New as a statement, not as an idea.
- Theorem 3: **NEW AS FAR AS WE CAN TELL**; it depends on the companion target `nodal-large-components`.

## 8. Steps an auditor should attack hardest

1. (5.1): the companion theorem is applied to arcs that start on $\partial H$; a component of $Z(F)\cap H$ has at most two endpoints.
2. The claim in 5.2 (geometry of the three rectangles) and Lemma 3.1 for rectangles.
3. (5.4) for the plane wave ($\kappa$ decays only like $|x|^{-1/2}$) and for the events $\mathcal A_\pm^s(R)$ with marked points on the lower side.
4. 5.4: $\mathbb P(S_+)\le\frac12+CR_j^{-1}$, and that only pairwise mixing is used.
5. Lemma 4.1: at most two half-lines on every $L\in\mathcal L$; half-lines of $Z(F)\cap H_t$ are pairwise disjoint also if they lie on the same $L$.
6. Section 4: a component of $\{x\in H_t:F(x)\ne0\}$ that does not meet $\ell_t$ has an unbounded boundary line inside $H_t$.

## 9. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial results on half-planes.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ with spectral measure $\rho$, and $H$ a half-plane.
\begin{itemize}
\item[(5)] Let $\int|\lambda|^8d\rho<\infty$, let $\rho$ vanish on all lines that are orthogonal to $\partial H$, and let $\rho$ have a density bounded below by a positive constant near $0$. Then almost surely all connected components of $\{x\in H:F(x)\ne0\}$ and all level lines of $F$ in $H$ are bounded. No symmetry is assumed.
\item[(6)] Let $F$ be isotropic with $\rho$ supported in an annulus $0<a\le|\lambda|\le b$, for instance the random plane wave. A given unit segment of $\partial H$ is joined to distance $R$ by a nodal line in $H$ with probability at most $CR^{-c}$. The component of $\{x\in H:F(x)\ne0\}$ that contains a given point of $\partial H$ has diameter larger than $R$ with probability at most $C(\log R)^{-c}$.
\end{itemize}
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{(5).} By a theorem of Severo \cite{Sev24} there is at most one unbounded nodal line. A nodal line that starts on $\partial H$ and goes to infinity in $H$ carries one of its two ends; so there are at most two such starting points, and by stationarity there is none. Hence at most one unbounded component of $\{x\in H:F(x)\ne0\}$ meets $\partial H$. Its sign is invariant under shifts along $\partial H$. As $F$ and $-F$ have the same law and the shifts are ergodic, there is no such component. An unbounded nodal line inside $H$ would have a random distance
from $\partial H$ whose law is invariant under translations, which is impossible.
\item \emph{(6).} The bound for the number of long nodal lines in the note on N091 gives the first statement. So at large scales the two signs do not coexist near a boundary segment. Comparing many distant places one finds that the probability in the second statement is halved when $R$ is replaced by $R^A$.
\end{itemize}

\noindent\emph{Novelty and credit.} For fields with the symmetries of the square and covariance tending to $0$, Muirhead, Rivera and Vanneuville \cite{MRV23} proved that no unbounded component of $\{F\ge0\}$ or $\{F\le0\}$ in $H$ meets $\partial H$. (5) is an adaptation of an argument of Klausen and Kravitz \cite{KK26} for percolation on $\Z^2$. The rates (6) are new as far as we can tell.
```

Bibliography entries to add: `KK26`: F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026); `Sev24`: F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was d61fce5eb3e6cece34faaae83a71a647). Items 1 and 2 are the fixes F1 and F2 of `audit_hostile_A.md`; items 3–5 come from `blind_reconstruction_A.md` and from the third reading. They concern precision and credit; no statement and no proof changes. Section 9 is superseded by the sheet N093.

1. (F1; Sections 7 and 9) The result of Muirhead, Rivera and Vanneuville is Proposition 4.8 (nodal lines) and Corollary 4.11 (components of $\{f\ge0\}$, $\{f\le0\}$, $\{f=\ell\}$ in a half-plane that meet its boundary). It does not assume that finitely many components are unbounded.
2. (F2; Sections 4 and 5.3) By Remark 1.3 of Beliaev–Muirhead–Rivera their constants depend only on $\kappa(0)$ and on the derivatives of $\kappa$ of order two and four at $0$, so here only on $a$, $b$. *The example:* Severo assumes a density that is bounded below near $0$; his proof only needs that functions with a smooth Fourier transform supported near $0$ belong to the Cameron–Martin space, and this holds if $\rho\ge c\,d\omega$ near $0$. The sheet assumes a density.
3. (5.1) The constants in $\mathbb EM_R^2\le CR^{2-2c}$ depend only on $a$, $b$; this is stated on the sheet N091. Only $\mathbb EM_R\le CR^{1-c}$ is used.
4. (hypothesis (G)) The condition on vertical lines cannot be dropped completely: with an atom of $\rho$ at $0$, that is, for $F=\Lambda X+G$ with an independent Gaussian variable $X$ and large $\Lambda$, Theorem 1 is false (reconstruction, Section 6).
5. (relation to `nodal-slit-plane`) If almost surely at most one component of $\{F>0\}$ is unbounded, as in the example by Severo's theorem, then Theorem 1 and Corollary 2 are contained in the theorem of `nodal-slit-plane`, case (ii), for all half-planes at once and even for the plane cut along a ray; it needs only that $\rho$ has no atoms. For finitely many unbounded components see `targets/nodal-slit-plane/supplement_finitely_many.md`. The proofs in the present folder are independent of this. Theorem 3 (rates) is not contained there.
