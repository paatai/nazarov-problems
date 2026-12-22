Curated by Paata Ivanisvili

# Blind reconstruction (level 1), target nodal-half-plane, statements file A

First version: 22 December 2026, 02:13 PT (complete proofs, before any search of the literature). Final version: 02:15 PT; added after the first version: the comparison with the quoted sources (Section 7) and the literature (Section 9).

## 0. Verdict

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 (all components in every half-plane are bounded) | **VALID** | Sections 1–3, complete |
| Corollary 2 (unbounded components meet every horizontal line in an unbounded set) | **VALID** | Section 4, complete |
| Theorem 3(i), polynomial rate for zero arcs attached to the line | **VALID** | Section 5.1; uses the quoted bound for $M_R$ |
| Theorem 3(ii), rate $(\log R)^{-c}$ for the domain of $0$ | **VALID** | Sections 5.2–5.6; uses (i); the mixing bound is proved here, with constants depending only on $a,b$ |

No correction of the statements is needed. The hypothesis on vertical lines in (G) cannot be dropped (Section 6).

**Route.** *Theorem 1.* If an unbounded component of $\{F>0\}\cap H_t$ touched the boundary line with positive probability, then by horizontal ergodicity and the symmetry $F\mapsto-F$ there would be infinitely many such components of alternating signs along the line. Planarity then forces infinitely many unbounded components in the whole plane. Unbounded planar components inside a half-plane are excluded by a zero-one law and vertical stationarity.
*Theorem 3.* (i) is a counting argument with horizontal translations. For (ii) each interval $I$ of the line has a sign: the sign of the domain that is not enclosed by the zero arcs attached to $I$. By (i) this sign does not change when $I$ is shifted by a small power of its length. So it is asymptotically independent of the field near any fixed point, although the correlations of the field decay slowly. Along scales $s_{k+1}=s_k^\kappa$ the signs behave like independent fair signs. If the domain of $0$ is large, all these signs agree.

## 1. Preliminaries for Theorem 1

**Regularity.** By (G), $F$ is of class $C^2$. $F(x)$ and $\nabla F(x)$ are independent, $\operatorname{Var}F(x)=\rho(\mathbb R^2)>0$, and $\operatorname{Var}\partial_vF(x)=\int\langle\omega,v\rangle^2d\rho>0$ for every unit vector $v$, because $\rho$ is not carried by a line through $0$. By Bulinskaya's lemma, almost surely: there is no $x$ with $F(x)=0$, $\nabla F(x)=0$; for every rational $t$ the function $F(\cdot,t)$ has only simple zeros, finitely many on bounded intervals; for every $n\in\mathbb N$ the restriction of $F$ to $\{|x|=n\}$ has finitely many zeros, all simple. I call such $F$ regular. The same holds for one fixed real $t$. Then $Z=Z(F)$ is a closed one-dimensional $C^2$ submanifold of the plane, and for these $t$ the set $Z\cap H_t$ is a one-dimensional manifold with boundary $Z\cap\partial H_t$. Each component of $Z\cap H_t$ is closed in the plane and is a circle, a compact arc, a half-line or a line; it meets $\partial H_t$ only in its end points, so in at most two points.

**Symmetries.** $-F(\cdot)$ and $F(-\,\cdot)$ have the law of $F$. So it is enough to consider the half-planes $H_t$, and events for $\{F>0\}$ and $\{F<0\}$ have the same probabilities.

**Ergodicity.** The translations $F\mapsto F(\cdot+(s,0))$ act on the Gaussian space with spectral measure the image of $\rho$ under $\omega\mapsto\omega_1$. By (G) this measure has no atoms, and neither has its image on $\mathbb R/\frac{2\pi}s\mathbb Z$. By the theorem of Maruyama and Wiener's lemma each translation with $s\ne0$ is weakly mixing, hence ergodic.

## 2. Two facts of plane topology

A *ray* from $p$ in a set $X$ is the image of an injective, proper, polygonal map $[0,\infty)\to X$ that starts at $p$. In this section $H$ is a closed half-plane with boundary line $\ell$.

### Lemma 1
*Let $F$ be regular, $H=H_t$ with $t$ rational or fixed, and let $P$ be an unbounded component of $\{x\in H:F(x)>0\}$. Then $P$ contains a ray from each of its points $p$.*

*Proof.* Let $B_n=\{|x|\le n\}$, $n>|p|$. Let $W$ be a component of $P\setminus B_n$. Since $P$ is connected and meets $B_n$, the closure of $W$ meets $P\cap\partial B_n$; so $W$ contains the outer side of one of the arcs of $\partial B_n\cap H\cap\{F>0\}$. There are finitely many such arcs, and near one arc the outer side belongs to one component. So $P\setminus B_n$ has finitely many components, and one of them is unbounded because $P$ is. If $W$ is an unbounded component of $P\setminus B_n$, then $W\setminus B_{n+1}$ is a union of some of the finitely many components of $P\setminus B_{n+1}$, so one of these is unbounded and contained in $W$. This gives unbounded components $W_n\supset W_{n+1}\supset\cdots$. Choose $w_n\in W_n$ and join $p$ to the first $w_n$ in $P$ and $w_n$ to $w_{n+1}$ in $W_n$ by polygonal paths ($P$ is relatively open in $H$). The union is a proper path. Removing loops gives a ray. $\square$

### Lemma 2
*Let $a<b<c<d$ be points of $\ell$, and let $\alpha_a,\alpha_b,\alpha_c,\alpha_d$ be pairwise disjoint rays in $H$ from these points. Let $V\subset\mathbb R^2$ be open and connected, $\alpha_a\cup\alpha_c\subset V$. Then no connected subset of $\mathbb R^2\setminus V$ contains $\alpha_b\cup\alpha_d$.*

*Proof.* Choose $z\notin H$ and put $T_j=[z,j]\cup\alpha_j$ for $j=a,b,c,d$. These are rays from $z$ which meet only in $z$. Let $\Gamma_0=T_a\cup T_c$. This is a simple proper polygonal line, so its complement has exactly two components (Jordan's theorem on the sphere). At $z$ the segments leave in the angular order $a,b,c,d$ within an angle less than $\pi$. So $T_b\setminus\{z\}$ and $T_d\setminus\{z\}$ lie on different sides of $\Gamma_0$.

Join a point of $\alpha_a$ to a point of $\alpha_c$ by a simple polygonal path in $V$ which meets $\alpha_a$ and $\alpha_c$ only in its end points, and let $\Gamma\subset V$ be the simple proper line formed by this path and the remaining tails of $\alpha_a$, $\alpha_c$. Then $\Gamma=\Gamma_0$ outside some disc $B$. Take $x\in\alpha_b\setminus B$ and $y\in\alpha_d\setminus B$ and join them by a polygonal path outside $B$ in general position. For a simple proper line the two points are on the same side if and only if the number of crossings is even. The path crosses $\Gamma$ and $\Gamma_0$ equally often, and $\Gamma_0$ separates $x$ from $y$. So $\Gamma$ separates $x$ from $y$, and a connected set disjoint from $V\supset\Gamma$ cannot contain both. $\square$

## 3. Proof of Theorem 1

**Step 1: no unbounded component touches the boundary line.** Fix $t$. Let $E^\pm$ be the event that some unbounded component of $\{x\in H_t:\pm F(x)>0\}$ meets $\partial H_t$, and let $N^\pm$ be the set of $n\in\mathbb Z$ such that such a component meets $[n,n+1)\times\{t\}$. Suppose $P(E^+)>0$. By stationarity $P(0\in N^+)>0$, and by symmetry $P(0\in N^-)=P(0\in N^+)$. By the ergodic theorem both sets $N^\pm$ are almost surely unbounded from above. So almost surely there are points
$$p_1<q_1<p_2<q_2<\cdots\quad\text{on }\partial H_t,$$
$p_i$ in an unbounded component $P_i$ of $\{F>0\}\cap H_t$ and $q_i$ in an unbounded component $Q_i$ of $\{F<0\}\cap H_t$. Take rays $\alpha_i\subset P_i$ from $p_i$ and $\beta_i\subset Q_i$ from $q_i$ (Lemma 1). Rays with different signs are disjoint. Two rays $\alpha_i,\alpha_j$ with $i<j$ are disjoint as well, because $P_i\ne P_j$: otherwise join $p_i$ to $p_j$ by a simple polygonal path $\pi$ in $P_i$ and choose $z\notin H_t$. The closed curve $[z,p_i]\cup\pi\cup[p_j,z]$ is simple and $z$ is its lowest point. So the sector at $z$ between $[z,p_i]$ and $[z,p_j]$, which contains the beginning of $[z,q_i]$, is on the bounded side of the curve. The ray $\beta_i$ does not meet the curve, so it would be bounded. In the same way $Q_i\ne Q_j$ for $i<j$ (use $\alpha_{i+1}$).

Let $m$ be the number of unbounded components of $\mathbb R^2\setminus Z$, which is finite by assumption. Each $\alpha_i$ lies in one of them, so some component $V$ of $\{F>0\}$ contains $\alpha_i$ for infinitely many $i$. Let $i_1<i_2<\cdots<i_{m+2}$ be such indices. For $1\le r<r'\le m+1$ we have
$$p_{i_r}<q_{i_r}<p_{i_{r+1}}<q_{i_{r'}} .$$
By Lemma 2 with $V$ and these four points, $\beta_{i_r}$ and $\beta_{i_{r'}}$ lie in different components of $\{F<0\}$. So $\beta_{i_1},\dots,\beta_{i_{m+1}}$ lie in $m+1$ different unbounded components of $\mathbb R^2\setminus Z$. This is a contradiction. Hence $P(E^\pm)=0$ for every $t$.

**Step 2: no unbounded component of $\mathbb R^2\setminus Z$ lies in a half-plane.** Let $G_t$ be the event that some unbounded component of $\mathbb R^2\setminus Z$ is contained in $\{x_2>t\}$. It is invariant under horizontal translations, so $P(G_t)\in\{0,1\}$. By vertical stationarity $P(G_t)$ does not depend on $t$. If it were $1$, then almost surely $G_t$ would hold for all $t\in\mathbb N$. But there are only finitely many unbounded components, each contains a point, and for $t$ larger than the second coordinates of these points $G_t$ fails. So $P(G_t)=0$ for all $t$.

**Step 3: conclusion for $\{F\ne0\}$.** Fix $t$. Let $C$ be an unbounded component of $\{x\in H_t:F(x)\ne0\}$. If $C$ meets $\partial H_t$, then $E^+$ or $E^-$ holds. If not, then $C$ is open in the plane and closed in $\mathbb R^2\setminus Z$, so it is a component of $\mathbb R^2\setminus Z$ in $\{x_2>t\}$, and $G_t$ holds. So for fixed $t$ almost surely there is no such $C$. This holds almost surely for all rational $t$ at the same time. If $t$ is real, choose a rational $t'<t$: every component of $\{F\ne0\}\cap H_t$ is contained in a component of $\{F\ne0\}\cap H_{t'}$, hence bounded.

**Step 4: level sets.** Let $a\ne0$. A component of $\{F=a\}\cap H_t$ is a connected subset of $\{F\ne0\}\cap H_t$, hence bounded. Let $a=0$ and let $\Gamma$ be an unbounded component of $Z\cap H_t$. For a rational $t'<t$ it is contained in an unbounded component $\Gamma'$ of $Z\cap H_{t'}$, which is a half-line or a line, properly embedded. Let $\gamma:[1,\infty)\to\Gamma'$ be a proper parametrization of a part of $\Gamma'$ in the interior of $H_{t'}$. For a small positive continuous function $\varepsilon\le1$ the curve $\gamma(s)+\varepsilon(s)\nabla F(\gamma(s))/|\nabla F(\gamma(s))|$ lies in $\{F>0\}\cap H_{t'}$. It is connected and unbounded. This contradicts Step 3. $\square$

## 4. Proof of Corollary 2

Fix $t$; let $F$ be regular, also for this $t$, and let the conclusions of Theorem 1 hold. Let $C$ be an unbounded component of $\mathbb R^2\setminus Z$ or of $Z$, and suppose that $C\cap\{x_2=t\}\subset[-\ell,\ell]\times\{t\}$. Consider the components of $C\cap H_t$ and of $C\cap\{x_2\le t\}$. All of them are bounded by Theorem 1. Each of them meets the line $\{x_2=t\}$: otherwise it would be open and closed in $C$, hence equal to $C$, which is unbounded. If $C\subset Z$, then $C\cap\{x_2=t\}$ is finite, so there are finitely many such components. If $C$ is a domain, then $\{|x_1|\le\ell,\ F(x_1,t)\ne0\}$ is a finite union of intervals, and each interval meets only one component of $C\cap H_t$ and one of $C\cap\{x_2\le t\}$; so again there are finitely many. Then $C$ is a finite union of bounded sets, a contradiction. $\square$

## 5. Proof of Theorem 3

In this section $\rho$ is a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $H=\{x_2\ge0\}$, and $C,c$ depend only on $a,b$. Condition (G) holds: a rotation-invariant measure without mass at $0$ gives no mass to lines. I identify $\mathbb R$ with $\partial H$ and write $B(x,R)$ for discs. "Arc" means a component of $Z\cap H$ that meets $\partial H$; it is *attached* to a set $S\subset\mathbb R$ if one of its end points on $\partial H$ is in $S$.

### 5.1 Proof of (i)
Let $p_R$ be the probability in (i), $R\ge2$. For $0\le j<\lfloor R/2\rfloor$ let $E_j$ be the event that some component of $Z\cap H$ which meets $[j,j+1]\times\{0\}$ has diameter larger than $R$. The expected number of $j$ for which $E_j$ holds is $\lfloor R/2\rfloor p_R\ge\frac R4p_R$. For each such $j$ choose a component $\Gamma_j$ and a point $x_j\in\Gamma_j\cap([j,j+1]\times\{0\})$. A component meets $\partial H$ in at most two points, and almost surely no integer is a zero of $F(\cdot,0)$. So each component is chosen at most twice, and the number of different (hence disjoint) components $\Gamma_j$ is at least half the number of these $j$. Since $\operatorname{diam}\Gamma_j>R$, $\Gamma_j$ contains a point at distance larger than $\frac R2$ from $x_j$. So $\Gamma_j$ contains an arc of $Z$ from $x_j$ to $\partial B(x_j,\frac R2)$ inside the closed disc of radius $\frac R2$ about $x_j$, and $|x_j|\le\frac R2$. These arcs are disjoint. Hence
$$\tfrac R8\,p_R\le\mathbb EM_{R/2}\le(\mathbb EM_{R/2}^2)^{1/2}\le C(R/2)^{1-c}.\qquad\square$$

Let $c_0\in(0,1]$ be the exponent in (i). By a union bound, for every interval $J\subset\mathbb R$ and $R\ge1$
$$P\{\text{some component of }Z\cap H\text{ attached to }J\text{ has diameter}\ge R\}\le C(1+|J|)R^{-c_0}.\tag{5.1}$$
Letting $R\to\infty$: almost surely every component of $Z\cap H$ attached to $\partial H$ is bounded. So it is a compact arc $\gamma$ with exactly two end points $p_\gamma<q_\gamma$ on $\partial H$. Put $J_\gamma=[p_\gamma,q_\gamma]$ and let $K_\gamma$ be the compact region bounded by $\gamma\cup J_\gamma$. Different arcs are disjoint, so the intervals $J_\gamma$ of two arcs are disjoint or nested. The diameter of $K_\gamma$ is at most $\operatorname{diam}\gamma$, since $K_\gamma$ is contained in the convex hull of $\gamma$.

### 5.2 The sign of an interval
Let $I=[u,v]\subset\mathbb R$ be an interval with $F\ne0$ at $u,v$, and let $\mathcal A(I)$ be the finite set of arcs attached to $I$. A point $x\in I$ is called *$I$-free* if $x\notin J_\gamma$ for all $\gamma\in\mathcal A(I)$.

**Lemma 3.** *(a) There are $I$-free points; $F\ne0$ at such points; all of them belong to one component $D_I$ of $\{x\in H:F(x)\ne0\}$. Let $\varsigma(I)\in\{+,-\}$ be the sign of $F$ on $D_I$.*
*(b) If $x\in I$, $F(x)\ne0$ and the component $D(x)$ of $x$ is not $D_I$, then $\operatorname{diam}D(x)\le\operatorname{diam}\gamma$ for some $\gamma\in\mathcal A(I)$.*
*(c) Let $I\subset I'$. If $D_I\ne D_{I'}$, then there is an arc attached to $I'\setminus I$ of diameter at least $|I|$.*

*Proof.* (a) The maximal intervals among $J_\gamma$, $\gamma\in\mathcal A(I)$, are pairwise disjoint and compact, finitely many. If they covered $I$, one of them, $J_\gamma$, would contain $I$. One of its end points is in $I$, so it is $u$ or $v$. But $F(u),F(v)\ne0$. So free points exist. Every zero of $F(\cdot,0)$ in $I$ is an end point of an arc in $\mathcal A(I)$, so $F\ne0$ at free points. Let $x<x'$ be free. The maximal intervals that meet $[x,x']$ lie in $(x,x')$. Go from $x$ to $x'$ along the line; when a maximal interval $J_\gamma$ is reached, go around $\gamma$ close to it on its outer side. There $F\ne0$. Outside the maximal intervals there are no zeros of $F(\cdot,0)$ in $[x,x']$. So $x,x'$ are in one component.
(b) $x$ is not free, so $x\in J_\gamma$ for some $\gamma\in\mathcal A(I)$. $D(x)$ is connected and disjoint from $\gamma$, so $D(x)\subset K_\gamma$.
(c) Let $x$ be $I$-free. If $x$ were $I'$-free, then $D_I=D(x)=D_{I'}$. So $x\in J_\gamma$ with some $\gamma\in\mathcal A(I')\setminus\mathcal A(I)$. The end points of $\gamma$ are not in $I$, so $I\subset J_\gamma$, and $\operatorname{diam}\gamma\ge|I|$. $\square$

For $s\ge2$ let $I_s=[-s,s]$. Since $\varsigma(I)$ changes its sign under $F\mapsto-F$,
$$P(\varsigma(I_s)=+)=\tfrac12 .\tag{5.2}$$

**Lemma 4 (small shifts do not change the sign).** *For $0\le y\le s$: $\ P(\varsigma(I_s+y)\ne\varsigma(I_s))\le C(1+y)s^{-c_0}$.*

*Proof.* Let $I'=[-s,s+y]$. If the signs differ, then $D_{I_s}\ne D_{I'}$ or $D_{I_s+y}\ne D_{I'}$. By Lemma 3(c) there is an arc of diameter at least $2s$ attached to $(s,s+y]$ or to $[-s,-s+y)$. Use (5.1). $\square$

### 5.3 Local versions
Let $Q_r=[-2r,2r]\times[0,2r]$. For $2\le s<r$ let $\varsigma^r_s$ be the following function of $F|_{Q_r}$. Consider the components of $Z\cap Q_r$ which meet $I_s$. If all of them are arcs with two end points on the lower side of $Q_r$ that do not meet the other three sides, put $\varsigma^r_s=$ the sign of $F$ at the points of $I_s$ that are not in the intervals between these end points; otherwise $\varsigma_s^r=0$. If all arcs in $\mathcal A(I_s)$ have diameter at most $r$, they stay in $[-s-r,s+r]\times[0,r]$, and $\varsigma_s^r=\varsigma(I_s)$. So by (5.1)
$$P(\varsigma^r_s\ne\varsigma(I_s))\le Csr^{-c_0}.\tag{5.3}$$

**Local events.** Fix scales $2\le s_1<s_2<\dots$ and $r_j>s_j$ with $r_{j+1}\ge2r_j$. A *local event of size $r=r_k$* is an event $A=\bigcap_{j\in\mathcal J}\{\varsigma^{r_j}_{s_j}=+\}$ with $\mathcal J\subset\{1,\dots,k\}$. $A_y$ is the same event for the field $F(\cdot+(y,0))$.

### 5.4 Mixing
**Lemma 5.** *For a local event $A$ of size $r$ and $|y|\ge1$: $\ |P(A\cap A_y)-P(A)^2|\le C\,r\,|y|^{-1/3}$.*

(One can also use the strong mixing theorem quoted in the statements file. I give a proof because the constants must depend only on $a,b$, and because the points $\pm s_j$ on the boundary enter the events.)

*Proof.* Write $F(x)=\int e^{i\langle x,\omega\rangle}dW(\omega)$ with the complex Gaussian measure $W$, $W(-B)=\overline{W(B)}$, $\mathbb E|W(B)|^2=\rho(B)$, and $\rho=\int\sigma_\lambda\,d\nu(\lambda)$ with the uniform probability measure $\sigma_\lambda$ on $\{|\omega|=\lambda\}$. The Gaussian space of $F$ is $\{\int\varphi\,dW\}$, $\varphi\in L^2(\rho)$, $\varphi(-\omega)=\overline{\varphi(\omega)}$. Let $V^M$ be the subspace where $\alpha\mapsto\varphi(\lambda e^{i\alpha})$ is a trigonometric polynomial of degree at most $M$ for $\nu$-almost every $\lambda$, and $V^M_y=e^{iy\omega_1}V^M$. These are the angular modes $|m|\le M$ about $0$ and about $(y,0)$.

*(a) Low modes at a large distance.* Let $\varphi\in V^M$ and $\chi=e^{iy\omega_1}\chi_0\in V_y^M$. For fixed $\lambda$ the scalar product on the circle is given by the matrix with entries $\int e^{-iy\lambda\cos\alpha}e^{i(m-m')\alpha}\frac{d\alpha}{2\pi}$, of modulus $|J_{m-m'}(\lambda y)|$. If $4M\le\lambda|y|$, then $|m-m'|\le\frac12\lambda|y|$, and van der Corput's lemma gives $|J_{m-m'}(\lambda y)|\le C(\lambda|y|)^{-1/2}$. The Hilbert–Schmidt norm of the matrix is at most $CM(\lambda|y|)^{-1/2}$. Integrating over $\lambda\ge a$ we get $|\langle\varphi,\chi\rangle|\le CM|y|^{-1/2}\|\varphi\|\|\chi\|$; if $4M>a|y|$ this is trivial for large $C$. For Gaussian spaces the maximal correlation of the generated $\sigma$-algebras is the maximal correlation of the linear spaces (Kolmogorov–Rozanov). So $|\operatorname{Cov}(X,Y)|\le CM|y|^{-1/2}\|X\|_2\|Y\|_2$ if $X$ is measurable with respect to $V^M$ and $Y$ with respect to $V^M_y$.

*(b) High modes near $0$.* Let $g=\mathbb E[F|V^M]$ and $h=F-g$. For $x\in\mathbb C^2$ with $|x|\le5r$ expand $e^{i\lambda\langle x,\omega_\alpha\rangle}$ in a power series. Terms of order less than $|m|$ are orthogonal to $e^{im\alpha}$. So
$$\mathbb E|h(x)|^2\le\sum_{|m|>M}\Bigl(\sum_{j\ge|m|}\frac{(5br)^j}{j!}\Bigr)^2\le\sum_{|m|>M}\Bigl(\frac{(5br)^{|m|}e^{5br}}{|m|!}\Bigr)^2\le e^{-4M}\quad\text{if }M\ge C_0r,$$
with $C_0$ depending on $b$. Since $h$ is holomorphic, Cauchy's estimates give $\mathbb E\|h\|_{C^1(Q_r)}^2\le Ce^{-3M}$.

*(c) Stability.* For $\tau\in(0,1)$ let $\mathcal N_\tau$ be the event that $\max(|F|,|\nabla F|)\ge\tau$ on $Q_r$, that $\max(|F|,|\partial_eF|)\ge\tau$ on every side $e$ of the rectangles $Q_{r_j}$, $j\in\mathcal J$ ($\partial_e$ is the derivative along $e$), and that $|F|\ge\tau$ at the corners of these rectangles and at the points $(\pm s_j,0)$. Then $P(\mathcal N_\tau^c)\le Cr^2\tau^{1/2}$. Indeed, $F(x)$, $\partial_1F(x)$, $\partial_2F(x)$ are independent with variances between constants, $\mathbb E\|F\|^6_{C^2(B(x,1))}\le C$, and with $k_0=\tau^{-1/6}$ one gets, by nets of mesh $\tau$, the bound $Cr^2k_0^{-6}+Cr^2\tau^{-2}((1+k_0)\tau)^3+Cr\tau^{-1}((1+k_0)\tau)^2+Cr\tau$. (The total length of the sides and the number of points are at most $Cr$.)

If $\mathcal N_\tau$ holds and $\|p\|_{C^1(Q_r)}\le\frac\tau2$, then all $\varsigma^{r_j}_{s_j}$, $j\in\mathcal J$, are the same for $F$ and $F+p$. For $F_t=F+tp$, $0\le t\le1$, satisfies the conditions of $\mathcal N_{\tau/2}$. So for every $t$ the set $Z(F_t)\cap Q_{r_j}$ is a compact curve which is transversal to the sides and contains neither a corner nor a point $(\pm s_j,0)$; it meets the sides only in its end points. By the implicit function theorem, for $t'$ close to $t$ the set $Z(F_{t'})\cap Q_{r_j}$ consists of small deformations of the components of $Z(F_t)\cap Q_{r_j}$, with end points on the same sides, in the same order, and in the same position with respect to $\pm s_j$. The signs at the other points of the lower side do not change either. So $t\mapsto\varsigma^{r_j}_{s_j}(F_t)$ is locally constant.

*(d) Conclusion.* Let $M\ge C_0r$, let $h'$ be an independent copy of $h$, and $\tau=e^{-M}$. Then
$$\|1_A-\mathbb E[1_A|V^M]\|_2^2=\tfrac12P\bigl(1_A(F)\ne1_A(g+h')\bigr)\le P(\mathcal N_\tau^c)+P\bigl(\|h'-h\|_{C^1(Q_r)}>\tfrac\tau2\bigr)\le Cr^2e^{-M/2}+Ce^{-M}\le Ce^{-M/4}.$$
The same holds for $A_y$ and $V_y^M$. With (a), $|P(A\cap A_y)-P(A)^2|\le CM|y|^{-1/2}+Ce^{-M/8}$. Take $M=C_0(r+8\log(2+|y|))$ with $C_0\ge1$. $\square$

### 5.5 The sign of a long interval is asymptotically independent of local events
**Proposition 6.** *Let $A$ be a local event of size $r\ge2$ and $s\ge2$. Then*
$$\bigl|P(A\cap\{\varsigma(I_s)=+\})-\tfrac12P(A)\bigr|\le C\,r^{1/2}s^{-c_0/12}.$$

*Proof.* Let $1\le Y\le s$ and $0\le y\le Y$. By stationarity $P(A\cap\{\varsigma(I_s)=+\})=P(A_y\cap\{\varsigma(I_s+y)=+\})$, and by Lemma 4 this differs from $P(A_y\cap\{\varsigma(I_s)=+\})$ by at most $C(1+Y)s^{-c_0}$. Average over $y$ and put $\bar A=\frac1Y\int_0^Y1_{A_y}dy$:
$$\bigl|P(A\cap\{\varsigma(I_s)=+\})-\mathbb E[\bar A\,1_{\{\varsigma(I_s)=+\}}]\bigr|\le CYs^{-c_0}.$$
By Lemma 5, $\operatorname{Var}\bar A\le\frac1{Y^2}\int_0^Y\!\!\int_0^Y\min(1,Cr|y-y'|^{-1/3})\,dy\,dy'\le CrY^{-1/3}$. So $\mathbb E|\bar A-P(A)|\le Cr^{1/2}Y^{-1/6}$, and by (5.2) $\mathbb E[P(A)1_{\{\varsigma(I_s)=+\}}]=\frac12P(A)$. Take $Y=s^{c_0/2}$. $\square$

### 5.6 Proof of (ii)
Let $\kappa=24/c_0^2$, $s_1=2$, $s_{k+1}=s_k^\kappa$ and $r_k=s_k^{2/c_0}$. Then $s_k<r_k$ and $r_{k+1}\ge2r_k$. Put $\varsigma_k=\varsigma(I_{s_k})$ and $\varsigma_k^*=\varsigma_{s_k}^{r_k}$. By (5.3)
$$P(\varsigma_k^*\ne\varsigma_k)\le Cs_kr_k^{-c_0}=C/s_k .$$
For $k>k_0$ let $A^{(k)}=\bigcap_{k_0<j\le k}\{\varsigma_j^*=+\}$. This is a local event of size $r_k$. By Proposition 6 with $s=s_{k+1}$, and because $r_k^{1/2}s_{k+1}^{-c_0/12}=s_k^{1/c_0-2/c_0}\le1/s_k$,
$$P(A^{(k+1)})\le P(A^{(k)}\cap\{\varsigma_{k+1}=+\})+\frac C{s_{k+1}}\le\tfrac12P(A^{(k)})+\frac C{s_k}.$$
Hence $P(A^{(K)})\le2^{-(K-k_0-1)}+C/s_{k_0+1}$, and since $\sum_{j>k_0}s_j^{-1}\le C/s_{k_0+1}$,
$$P(\varsigma_k=+\text{ for all }k_0<k\le K)\le2^{-(K-k_0-1)}+C/s_{k_0+1}.\tag{5.4}$$

Let $R$ be large and let $K$ be the largest integer with $r_K\le R$. Then $\kappa^K\ge c\log R$, so $K\ge\frac{\log\log R}{\log\kappa}-C$. Let $D$ be the component of $\{x\in H:F(x)\ne0\}$ that contains $0$, and suppose $\operatorname{diam}D>R$. By (5.1), with probability at least $1-Cs_KR^{-c_0}\ge1-CR^{-c_0/2}$ all arcs attached to $I_{s_K}$ have diameter at most $R$. Then Lemma 3(b) gives $D=D_{I_{s_k}}$ for every $k\le K$. So $\varsigma_k$ is the sign of $F(0)$ for all $k\le K$. By (5.4), its analogue for the sign $-$, and $k_0=\lfloor K/2\rfloor$,
$$P(\operatorname{diam}D>R)\le CR^{-c_0/2}+2\cdot2^{-(K-k_0-1)}+C/s_{k_0+1}\le C\,2^{-K/2}\le C(\log R)^{-c},\qquad c=\frac{\log2}{2\log\kappa}.$$
For small $R\ge2$ the bound is trivial. $\square$

## 6. Search for counterexamples and tests

1. **Is the hypothesis on vertical lines needed?** Yes. Let $F=\Lambda X+G$ with a standard Gaussian variable $X$ independent of a field $G$ that satisfies the hypotheses, and a large constant $\Lambda$. Then $\rho=\Lambda^2\delta_0+\rho_G$, and only the condition $\rho(\{\omega_1=0\})=0$ fails. With probability close to one $|\Lambda X|$ is so large that the set where $F$ has the sign opposite to $X$ consists of small islands, and then the other set has an unbounded component in every half-plane. So the conclusion of Theorem 1 fails. In the proof this is the loss of ergodicity in Step 1.
2. **Is the finiteness assumption used?** Only at the end of Step 1 and in Step 2. If there were infinitely many unbounded planar components, the contradiction in Step 1 would disappear. I did not try to decide whether the theorem holds without this assumption.
3. **All $t$ at the same time.** Theorem 1 passes from rational to real $t$ by monotonicity. Corollary 2 is only claimed for fixed $t$; its proof uses that $F(\cdot,t)$ has simple zeros, which can fail for exceptional $t$.
4. **Where does slow decay of correlations enter?** For nested domains $Q_r\subset$ half-annulus $\{s<|x|<S\}$ the usual mixing bound (integral of $|\mathbb EF(x)F(y)|\sim|x-y|^{-1/2}$ over both sets) is useless, because the outer set is large. The proof of (ii) avoids this: Proposition 6 uses mixing only for two congruent boxes far from each other, and the invariance of $\varsigma(I_s)$ under small shifts.
5. **Rates.** The bounds in Theorem 3 are far from what one expects (percolation suggests $R^{-1}$ in (i) and $R^{-1/3}$ in (ii)), but they are not trivial, since the correlations are not summable.
6. **Simulation** (`code_blind_A/simulate_half_plane.py`, random plane wave, 1500 samples, box $128\times64$): for $R=4,8,16,32$ the probability in (ii) is about $0.93,0.81,0.68,0.54$, with local exponents $0.21,0.25,0.33$; the mean number per unit length of zeros on the line for which both adjacent domains have diameter larger than $R$ (an upper bound for the probability in (i), up to grid effects) is $0.18,0.12,0.08,0.04$, with local exponents $0.56,0.64,0.92$. No contradiction to the claims.

## 7. External results

* The bound $\mathbb EM_R^2\le CR^{2-2c}$ is taken from the statements file. The file does not say on what $C,c$ depend. I read it with constants that depend only on $a,b$; this is needed for the uniformity claimed in Theorem 3, and it should be said in the text. (If they depend on $\rho$, then Theorem 3 holds with constants depending on $\rho$.) It is the only input of Section 5 that is not proved here, and I did not check it (I was told not to open the folder in question). Only $\mathbb EM_R\le CR^{1-c}$ is used.
* Used as standard facts: Bulinskaya's lemma, Maruyama's theorem on ergodicity and weak mixing of stationary Gaussian processes, Jordan's curve theorem, van der Corput's lemma, the equality of maximal correlation and linear correlation for Gaussian spaces, Cauchy's estimates, the implicit function theorem.
* **F. Severo**, Int. Math. Res. Not. 2024, no. 11, 9002–9009 (published version opened). Theorem 1.1: a centred, stationary, ergodic, continuous Gaussian field with covariance of class $C^8$, $(f(0),\nabla f(0))$ non-degenerate and a spectral measure with uniformly positive density near $0$ has almost surely, for every $\ell$, at most one unbounded component of $\{f\ge\ell\}$. With $\int|\omega|^8d\rho<\infty$, $\rho\ge c\,d\omega$ near $0$ and (G) all this holds ((G) excludes atoms, hence the field is ergodic). Apply it to $F$ and $-F$ with $\ell=0$; for regular $F$ the closures of different components of $\{F>0\}$ are disjoint. So $\mathbb R^2\setminus Z(F)$ has at most two unbounded components, and the parenthesis in Theorem 1 is correct. The assumptions in the first arXiv version (2208.04340v1) were stronger. The paper says that uniqueness is open for the monochromatic wave, so Theorem 1 cannot be applied to it by this route.
* **D. Beliaev, S. Muirhead, A. Rivera**, Ann. Probab. 48 (2020), Corollary 1.2 and Remark 1.3 (opened). The theorem covers compact sets with a finite partition into open connected pieces of affine subspaces, so the points $(\pm s_j,0)$ may be added as pieces, and the local events of Section 5.3 are topological events in this sense. Its constants depend only on the covariance and its derivatives of order two and four at $0$, so they are uniform for given $a,b$. It bounds the left side in Lemma 5 by $C(\log r)^{2}r^4|y|^{-1/2}$, up to the number of pieces, for large $|y|$. This would also be enough. I do not use it.

## 8. Disclosure

Files of the repository opened for this task before the proofs were written: `/tmp/work/RULES_BLIND2.md` and the statements file (md5 196a6ca0a8d813895a28f868c90fabc2). Before that, in the same session, I did the blind reconstruction of the target `nodal-variance-cubic` from its statements file. I opened or listed nothing else in the folders and sheets named in the task, made no search of the repository for keywords and used no `git log`, `git show`, `git diff`. (By an accident described in the report on `nodal-variance-cubic` I saw the name of the folder `level-count-clt` and of one script there, no contents.)

## 9. Literature (searched after the first version was saved, 02:13–02:15 PT)

**Theorem 1 is partly known and must be credited.**
* S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), arXiv:2010.11770, Proposition 4.8 and Corollary 4.11: for a $C^3$ non-degenerate field with covariance tending to $0$, almost surely no unbounded component of $\{f\ge0\}\cap H$, $\{f\le0\}\cap H$ or $\{f=\ell\}\cap H$ meets $\partial H$. The proofs use invariance under the symmetries of the square (the text says so before the corollary is applied), and they do **not** assume that there are finitely many unbounded planar components. So for such fields the main part of Theorem 1 (Step 1) is known with fewer assumptions, in particular for the random plane wave. The boundedness of $\{f=0\}$ in the whole plane is their Conjecture 1.11.
* F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026), Theorem 1.2: an ergodic translation-invariant edge percolation on $\mathbb Z^2$ with finitely many infinite clusters cannot have infinite primal and dual clusters in the half-plane at the same time; no FKG inequality and no symmetry. This is the lattice analogue of Theorem 1, with the same assumption on the number of clusters and an argument of the same kind as Step 1.
* What I did not find: the statement for Gaussian fields without any symmetry, for all half-planes at the same time and including components that do not touch the line, and Corollary 2.

**Theorem 3.** The qualitative statement (both probabilities tend to $0$) follows from Corollary 4.11 of the first paper, since rotation-invariant spectral measures on an annulus give decaying correlations. I found no rate, neither for the arcs in (i) nor for the domain in (ii), and not the argument of Section 5.5. As far as these searches show, the rates are new.

No text from a copy of this repository appeared in the results.
