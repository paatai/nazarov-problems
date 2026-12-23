Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/skeleton-sphere-general` (problem N069), level 1

Statements file: `blind_statements_A.md`, md5 `42db7c7ec6da0e1d3b58cf04301b6bfb`. Tuesday 22 December 2026, start 02:31 PT. Of this folder I opened only that file; I did not open the other files that the task forbids, did not use the git history and did not search the repository. The proofs below are my own; the literature was searched only after they were on file (Section 10). Disclosure: at 03:17 PT, after all proofs were written, a listing of this folder by mistake showed me the *names* of the other files in it; I did not open any of them. Programs: `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 1 (replacing points by trees) | **VALID**, complete proof (Section 2) | The rule by which the edges of $G_0$ are attached to the tree should be part of the statement; see 2.3 |
| Theorem 2 (one maximum) | **VALID**, complete proof (Section 3) | |
| Theorem 3 (two maxima) | **VALID**, complete proof (Section 4) | uses the flux identity $\theta_{in}=\frac12\,$area |
| Theorem 4 (double edge, $N\ge4$) | **VALID**, complete proof (Section 5) | explicit family, confirmed by my program for $N=4,\dots,7$ |
| Theorem 5(a) (odd $N\ge13$) | **VALID**, complete proof (6.1, 6.2) | $N\ge13$ is exactly the range of the symmetric construction |
| Theorem 5(b) | **VALID** with $N_0=13$, complete proof **without (P1)** (6.3) | stronger than the claim |
| Theorem 6 (no restriction on subgraphs) | **VALID**, complete proof from (P2) (Section 7) | (P2) itself is used as permitted and was not checked |
| Conclusion on necessary and sufficient conditions | **VALID** (Section 8) | see also Theorem 13 |

*Not part of the claims, with complete proofs, second check needed:* Section 12: points can be replaced by cacti with empty cycles, every cycle gives a new maximum. Section 13: for all large $N$, Theorems 5 and 6 hold for **Morse–Smale** configurations; so there are maps in $T_N$ with an isthmus, and every finite plane graph is a subgraph of some map in $T_N$.

---

## 1. Tools

### 1.1 Conventions
*Weighted potentials.* For distinct points $a_1,\dots,a_k\in S^2$ and integers $n_j\ge1$, $N=\sum n_j$, let $U(x)=\sum_jn_j\log|x-a_j|$. In a stereographic chart $U=\sum_{a_j\ne\infty}n_j\log|z-a_j|-\frac N2\log(1+|z|^2)+\mathrm{const}$. The $a_j$ are the sinks of $-\nabla U$. For the round metric $\Delta\log|x-a|=2\pi\delta_a-\frac12$, so $\Delta U=-\frac N2$ off the sinks. Hence nondegenerate critical points are maxima or saddles. Trajectories are the same for all conformal metrics. If the critical points are isolated, every trajectory of $-\nabla U$ converges for time $\to+\infty$ to a sink or to a critical point, and for time $\to-\infty$ to a critical point, because $U$ is strictly monotone and $S^2$ is compact. So $U$ is MS iff all critical points are nondegenerate and every descending separatrix ends at a sink.

*Log-polar coordinates.* For $z=e^{\rho+i\theta}$ the trajectories are those of $-(U_\rho,U_\theta)$; where $U_\rho\ne0$ they satisfy $\frac{d\theta}{d\rho}=\frac{U_\theta}{U_\rho}$.

### 1.2 Logarithmic sinks
**Lemma 1.** Let $U=n\log|z|+h(z)$, $n>0$, $h\in C^\infty(|z|\le r_0)$, $|z||\nabla h|\le\frac n2$. (a) Every trajectory of $-\nabla U$ that meets $0<|z|\le r_0$ converges to $0$, $|z|$ decreases along it, and $\arg z$ has a limit, the *direction of arrival*. (b) If $h$ depends smoothly on a parameter and the hypothesis holds uniformly, the direction of arrival depends smoothly on the parameter and on the starting point; for a fixed parameter it is a diffeomorphism of the circle $|z|=r_0$ onto the circle of directions.

*Proof.* $U_\rho=n+rh_r\ge\frac n2$, and $\frac{d\theta}{dr}=\frac{h_\theta/r}{n+rh_r}$. As $h_\theta=r(-\sin\theta\,h_x+\cos\theta\,h_y)$, the right-hand side is smooth in $(r,\theta)$ up to $r=0$. This is a regular ODE on $[0,r_0]$. $\square$

### 1.3 Flux identity
**Lemma 2.** Let $D\subset S^2$ be a domain bounded by a Jordan curve $J$ that consists of finitely many trajectories and their end points. For a sink $a_j\in J$ let $\omega_j$ be the angle at $a_j$, on the side of $D$, between the directions of arrival of the two arcs of $J$. Then
$$\sum_{a_j\in J}n_j\omega_j+2\pi\sum_{a_j\in D}n_j=\tfrac N2\,|D| .$$
In particular $|D|\ge4\pi/N$ if $D$ contains a sink, and $n_j\omega_j\le\frac N2|D|$ for $a_j\in J$.

*Proof.* Integrate $\Delta U=-\frac N2$ over $D$ without small discs $|x-a_j|<\epsilon$. The flux of $\nabla U$ through trajectories is $0$. Near $a_j$, $\nabla U$ is $n_j/\epsilon$ times the unit vector pointing away from $a_j$, up to a factor $1+O(\epsilon)$, so the outward flux through the small circles is $-n_j\omega_j$, respectively $-2\pi n_j$. Let $\epsilon\to0$. $\square$

### 1.4 Persistence
**Lemma 3.** Let $s$ be a nondegenerate saddle of $U$ and $\gamma$ a descending separatrix of $s$ that ends at a sink $a$. Let $U_\lambda\to U$ in $C^2$ near $\{s\}\cup\gamma$ outside a small disc about $a$, and in this disc, in a chart centred at a point $a_\lambda\to a$, $U_\lambda=n\log|z|+h_\lambda$ with $h_\lambda\to h$ in $C^\infty$. Then for small $\lambda$ there is exactly one critical point $s_\lambda$ near $s$, it is a nondegenerate saddle, and its descending separatrix close to $\gamma$ ends at $a_\lambda$; the direction of arrival converges to that of $\gamma$. The analogous statement holds for ascending separatrices that come from nondegenerate maxima.

*Proof.* Implicit function theorem; $C^1$ dependence of local unstable manifolds on the vector field; continuity of the flow on finite time intervals; Lemma 1(b), respectively the fact that a nondegenerate maximum attracts a neighbourhood under $+\nabla U$. (Several separatrices may be tangent to each other at a maximum; but they cross a small level curve of $U$ around it transversally, in a cyclic order that does not change. So the graphs formed by such separatrices keep their type under small changes.) $\square$

### 1.5 Polynomials
Let $q$ be a polynomial of degree $n\ge2$ with

**(H)** $n$ simple zeros, $n-1$ distinct critical points, critical values with pairwise different arguments modulo $2\pi$.

**Lemma 4.** (a) Along trajectories of $-\nabla\log|q|$, $\arg q$ is constant and $|q|$ decreases strictly. The critical points of $\log|q|$ are the $n-1$ critical points of $q$; they are nondegenerate saddles; their descending separatrices end at zeros, their ascending separatrices come from $\infty$. (b) The descending separatrices and the zeros form a plane tree $T(q)$ with $n$ vertices. (c) For every $\eta\in\mathbb R/2\pi\mathbb Z$ exactly one trajectory comes from infinity in the direction $\eta$ (that is, $\zeta\to\infty$, $\arg\zeta\to\eta$ in backward time). Let $E_q$ be the set of the directions of the $2(n-1)$ ascending separatrices. For $\eta\notin E_q$ this trajectory ends at a zero $b(\eta)$, and $b$ is locally constant off $E_q$. (d) For every $\epsilon>0$ there is $R_\epsilon$ such that: if $|\zeta_0|\ge R_\epsilon$, $|\arg\zeta_0-\eta|\le\epsilon$ and $\operatorname{dist}(\eta,E_q)\ge3\epsilon$, then the trajectory through $\zeta_0$ ends at $b(\eta)$.

*Proof.* (a) Along a trajectory $\frac d{d\tau}\log q=-|(\log q)'|^2$ is real and negative. At a critical point $c$, $(\log q)''=q''/q\ne0$. A descending separatrix stays bounded and converges to a zero or to a critical point; an ascending one, followed backwards, goes to $\infty$ or to a critical point. A trajectory between two critical points would give two critical values with the same argument, or $|q(c)|<|q(c)|$.
(b) There are $n$ vertices and $n-1$ edges, disjoint except for end points. Suppose there is a cycle (possibly a loop or a double edge); let $D$ be the bounded domain inside it. $D$ is invariant. Every trajectory in $D$ is bounded, so in backward time it converges to a critical point in $\overline D$. Only finitely many trajectories do this, since these critical points are saddles. Contradiction. So the graph is a forest with $n-1$ edges, a tree.
(c) Near $\infty$, $\xi=(q/c_0)^{1/n}=\zeta+O(1)$ ($c_0$ the leading coefficient) is a univalent coordinate, and the trajectories are the rays $\arg\xi=\mathrm{const}$. By (a) a trajectory that does not end at a zero ends at a critical point, so it is an ascending separatrix. Zeros attract neighbourhoods; so $b$ is locally constant. (d) If $R_\epsilon$ is large, the direction $\eta'$ of the trajectory through $\zeta_0$ satisfies $|\eta'-\arg\zeta_0|\le\epsilon$. So $|\eta'-\eta|\le2\epsilon$ and $b(\eta')=b(\eta)$. $\square$

**Lemma 5 (trees with prescribed arguments).** Let $T$ be a plane tree with $n\ge2$ vertices and edge set $E$, and let $\alpha:E\to\mathbb R/2\pi\mathbb Z$ be injective such that at every vertex the counterclockwise order of the edges is the cyclic order of their values $\alpha(e)$. Then there is a polynomial $q$ of degree $n$ with (H) and an isomorphism of plane trees $T\cong T(q)$, $v\mapsto b_v$, such that the critical value on the edge $e$ is $e^{i\alpha(e)}$. Moreover: if $v\in V(T)$, $\beta\ne\alpha(e)$ for all $e\ni v$, then exactly one trajectory with $\arg q=\beta$ ends at $b_v$, and it comes from infinity, in a direction $\eta(v,\beta)$. If $\beta_1<\beta_2<\beta_1+2\pi$ are two such values, then
$$\eta(v,\beta_2)-\eta(v,\beta_1)=\frac{\beta_2-\beta_1+2\pi L'}n\pmod{2\pi},\tag{1.1}$$
where $L'$ is the number of vertices of $T$ in the components of $T\setminus v$ that are attached to $v$ by edges $e$ with $\alpha(e)\in(\beta_1,\beta_2)$. The left-hand side is the counterclockwise angle from the first direction to the second.

*Such $\alpha$ exist for every plane tree*, and the values at one vertex can be prescribed (in the right cyclic order): go from this vertex outwards; at every new vertex one edge has its value already and the others are new.

*Proof.* For $v\in V(T)$ let $\mathbb C_v$ be a copy of the $w$-plane, slit along the disjoint rays $\ell_e=[1,\infty)e^{i\alpha(e)}$, $e\ni v$. For every edge $e=\{u,v\}$ glue $\mathbb C_u$ and $\mathbb C_v$ crosswise along $\ell_e$. We get a connected Riemann surface $X$ and a proper holomorphic map $\pi:X\to\mathbb C$ of degree $n$ with $n-1$ simple branch points $c_e$, $\pi(c_e)=e^{i\alpha(e)}$. By Riemann–Hurwitz $\chi(X)=n-(n-1)=1$. $X$ is connected, orientable, not compact and of finite type, so its genus is $0$ and it has one end. Over $|w|>2$, $\pi$ is an unbranched covering of degree $n$ which is connected, so it is $\zeta\mapsto\zeta^n$ in a suitable coordinate. We add one point at infinity: a compact simply connected Riemann surface, the sphere, and $\pi$ becomes a rational function with $\pi^{-1}(\infty)=\{\infty\}$, a polynomial $q$. Its zeros are the $n$ points $b_v=0\in\mathbb C_v$; they are simple. This gives (H). The segments $[0,e^{i\alpha(e)}]$ in $\mathbb C_u$ and $\mathbb C_v$ meet no slit except at $c_e$; so they are the descending separatrices of $c_e$, and the edge $e$ joins $b_u$ and $b_v$. At $b_v$ the edges leave in the directions $\alpha(e)$ of the local coordinate $w$. So the cyclic orders are those of $T$, and $T\cong T(q)$ as plane trees.

The ray $\arg w=\beta$ in $\mathbb C_v$ meets no slit; it is the trajectory in the statement. Near infinity $q=c_0\zeta^n(1+O(1/\zeta))$, so a counterclockwise turn by the angle $\vartheta$ of $\arg q$ (lifted) along a large curve $|q|=\mathrm{const}$ is a turn by $\vartheta/n$ in the direction $\eta$. Follow this curve from $(v,\beta_1)$ counterclockwise. When $\arg w$ reaches $\alpha(e)$, $e=\{u,v\}$, we pass to $\mathbb C_u$. By induction on the size of the branch of $T$ at $v$ that contains $u$, we return to $\mathbb C_v$ at the argument $\alpha(e)$ after a turn by $2\pi$ times the number of vertices of this branch. Summation gives (1.1). $\square$

For a leaf $v$ with the edge $e$, letting $\beta_1\downarrow\alpha(e)$, $\beta_2\uparrow\alpha(e)+2\pi$ we see: *the directions $\eta$ with $b(\eta)=b_v$ form an open arc of length exactly $2\pi/n$.*

---

## 2. Splitting a weighted point; Theorem 1

### 2.1 The local statement
Let $U_0=\sum n_j\log|x-a_j|$ be a weighted potential (MS or not), $J\subset\{j:n_j\ge2\}$, $q_j$ $(j\in J)$ polynomials of degree $n_j$ with (H), $\varphi_j$ angles, $z_j$ the stereographic chart centred at $a_j$. $U_t$ is the potential in which each $n_j\log|x-a_j|$, $j\in J$, is replaced by $\sum_b\log|x-x_j(te^{i\varphi_j}b)|$, $b$ running through the zeros of $q_j$ and $x_j$ being the inverse of $z_j$.

**Proposition 6.** Let $i\in J$. For small $t>0$:
(1) There is $r_0>0$ (independent of $t$) such that in $|z_i|<r_0$ the critical points of $U_t$ are $n_i-1$ nondegenerate saddles, close to $te^{i\varphi_i}c$, $c$ the critical points of $q_i$. Their descending separatrices end at the points $te^{i\varphi_i}b$ and form with them a tree isotopic in $|z_i|<r_0$ to $te^{i\varphi_i}T(q_i)$, with the same labels $b$.
(2) Let $\gamma$ be a descending separatrix of a nondegenerate saddle $s$ of $U_0$ that ends at $a_i$, with the direction of arrival $\theta$. If $\theta-\varphi_i\notin E_{q_i}$, then the corresponding separatrix of $U_t$ ends at the point $te^{i\varphi_i}\,b_i(\theta-\varphi_i)$, where $b_i(\cdot)$ is the function of Lemma 4(c) for $q_i$.
If $\gamma$ ends at $a_l$ with $l\notin J$, then the corresponding separatrix of $U_t$ ends at $a_l$.

*Proof.* The last statement is Lemma 3. Let $i\in J$, $n=n_i$, $q=q_i$, $\varphi=\varphi_i$, $z=z_i$, $\zeta=z/(te^{i\varphi})$. Near $a_i$
$$U_t=\log|\hat q(\zeta)|+n\log t+h_t(z),\qquad h_t\to h_0\ \text{in}\ C^\infty(|z|\le2r_0),\qquad U_0=n\log|z|+h_0(z),$$
$\hat q$ the monic multiple of $q$. For $|\zeta|\ge R_1$, $\log|\hat q(\zeta)|=n\log|\zeta|+\operatorname{Re}\sum_{l\ge1}c_l\zeta^{-l}$. So for $R_1t\le r=|z|\le r_0$
$$\partial_\rho U_t=n+O(r)+O(t/r),\qquad\partial_\theta U_t=O(r)+O(t/r).\tag{2.1}$$
Choose $r_0$ small and $R$ large. Then for $Rt\le|z|\le r_0$ we have $\partial_\rho U_t\ge\frac n2$, there are no critical points, trajectories go inwards, and by $\frac{d\theta}{dr}=\frac{U_\theta}{rU_\rho}$ the angle $\theta$ changes in this annulus by at most $C\int_{Rt}^{r_0}(1+tr^{-2})dr\le C(r_0+\frac1R)$. The same holds for $U_0$ in $0<|z|\le r_0$, with the bound $Cr_0$.
In $|\zeta|\le R$, as a function of $\zeta$, $U_t-\mathrm{const}\to\log|q|$ in $C^2$ off the zeros, and in fixed small discs about a zero $b$ it is $\log|\zeta-b|$ plus a function with bounds independent of $t$; there it has no critical points and Lemma 1 applies. So the critical points in $|\zeta|\le R$ are close to those of $q$, nondegenerate saddles, and (1) follows from Lemma 3 and Lemma 4(a),(b).
(2) Let $4\epsilon=\operatorname{dist}(\theta-\varphi,E_q)$. We take $r_0$ small and $R\ge R_\epsilon$ large, such that both changes of the angle above are at most $\frac\epsilon4$. By Lemma 3, for small $t$ the separatrix of $U_t$ enters $|z|\le r_0$ at an angle that differs from that of $\gamma$ by at most $\frac\epsilon4$. So it reaches $|z|=Rt$ at an angle $\theta'$ with $|\theta'-\theta|\le\epsilon$, that is, $|\zeta|=R$, $|\arg\zeta-(\theta-\varphi)|\le\epsilon$. By Lemma 4(d) all trajectories of $-\nabla\log|q|$ that start in this compact arc end at $b=b_i(\theta-\varphi)$. They reach a small disc about $b$ in bounded time and stay in $|\zeta|\le R$. For small $t$ the same is true for $U_t$. $\square$

### 2.2 Proof of Theorem 1
That $T(q_j)$ is a plane tree is Lemma 4(b). Let $J=\{j:n_j\ge2\}$ and let $U_0$ be MS. Exclude the finitely many values $\varphi_j\in\{\theta-\eta\}$, $\theta$ a direction of arrival at $a_j$ of a descending separatrix of $U_0$, $\eta\in E_{q_j}$. This is a finite union of hyperplanes $\varphi_j=\mathrm{const}$. Outside the discs $|z_j|<r_0$, $U_t\to U_0$ in $C^2$ (near $a_l$ with $n_l=1$ use Lemma 1), so the critical points there are close to those of $U_0$, nondegenerate, of the same type, and there are no others. In the discs there are $\sum_{j\in J}(n_j-1)$ further critical points, all saddles. So $U_t$ has $M_0$ maxima and only nondegenerate critical points. By Proposition 6 every descending separatrix of every saddle ends at a point of $A_t$. So $A_t$ is MS. (Check: $S_t=S_0+N-k=k+M_0-2+N-k=N+M_0-2$.)

### 2.3 The zero graph
The edges of $G_{A_t}$ outside the discs $|z_j|<r_0$ are close to those of $G_0$. In the disc about $a_j$, $j\in J$, we see $T(q_j)$, rotated by $\varphi_j$, and one leg for every end of an edge of $G_0$ at $a_j$. **Rule:** *the end that arrives in the direction $\theta$ is attached to the vertex $b_j(\theta-\varphi_j)$, in the corner of $T(q_j)$ at this vertex that contains the trajectory of $-\nabla\log|q_j|$ coming from infinity in the direction $\theta-\varphi_j$.* Contracting the trees gives back $G_0$. This proves Theorem 1. $\square$

(The words "replacing each vertex by the tree" do not say where the edges are attached. The rule is needed for Theorems 3 and 4; I propose to add it to the statement.)

---

## 3. Theorem 2
**One maximum implies tree.** If $M=1$ then $S=N-1$, and $G_A$ is connected with $N$ vertices and $N-1$ edges: a plane tree with $N$ vertices; $K_A$ is its dual.

**Every plane tree occurs.** Let $T$ be a plane tree with $N\ge2$ vertices. By Lemma 5 there is $q$ with (H) and $T(q)\cong T$. Apply Theorem 1 with $k=1$: $U_0=N\log|x-a_1|$ is, in the chart centred at $-a_1$, $-\frac N2\log(1+|w|^2)+\mathrm{const}$; its only critical point is the nondegenerate maximum $-a_1$. So $U_0$ is MS, $M_0=1$, $G_0$ is a point, and $A_t$ is MS with $M=1$ and $G_{A_t}\cong T$.

**The bounds.** Let $n=N-1$. There are $C_n$ rooted plane trees with $n$ edges (root = a corner), and a plane tree has at most $2n$ corners. A homeomorphism class of trees on $S^2$ (orientation may be reversed) contains at most two classes under orientation-preserving homeomorphisms. So there are at least $C_n/(4n)$ classes; dual maps of different classes are different. Upper bound: a map in $T_N$, $N\ge3$, has $S=N+M-2\le3N-6$ edges. The number of rooted planar maps with $e$ edges is $\frac{2\cdot3^e}{e+2}C_e\le12^e$ (Tutte), and $\sum_{e\le3N-6}12^e\le12^{3N}$. $\square$

---

## 4. Theorem 3

### 4.1 The base configuration
Let $k\ge3$, $\varrho>0$, $F_\varrho(z)=\log|z^k-\varrho^k|-\frac k2\log(1+|z|^2)$ and $U_0=nF_\varrho$: weight $n$ at the points $a_j=\varrho e^{2\pi ij/k}$.

**Critical points.** At $z=0$, $F=\mathrm{const}-\frac k2|z|^2+O(|z|^3)$, a nondegenerate maximum; the same holds at $\infty$ since $z\mapsto1/z$ changes $\varrho$ into $1/\varrho$. For $z\ne0,\infty$ the equation $\partial_zF=0$ reads $\frac{z^k}{z^k-\varrho^k}=\frac{|z|^2}{1+|z|^2}=:\tau\in(0,1)$, so $z^k=-\varrho^k|z|^2$, that is, $|z|=\varrho^{k/(k-2)}$, $\arg z\in\frac\pi k+\frac{2\pi}k\mathbb Z$: exactly $k$ points $s_j$. There $z^2F_{zz}=\frac12k(k-1)\tau(1-\tau)$ and $|z|^2F_{z\bar z}=-\frac k2\tau(1-\tau)$. As $k-1>1$, $|F_{zz}|>|F_{z\bar z}|$: the $s_j$ are nondegenerate saddles, and since $z^2F_{zz}>0$ the function increases in the radial directions and decreases in the angular ones.

**Separatrices.** The rays $\arg z=\frac\pi k(2j+1)$ are invariant (symmetry), so the ascending separatrices of $s_j$ are the two parts of its ray, coming from $0$ and $\infty$. The sector between two neighbouring rays is invariant and contains one sink and no critical point; so all trajectories in it, in particular the descending separatrices of the two adjacent saddles, end at this sink. Hence $U_0$ is MS for every $\varrho$, $M_0=2$, and $G_0$ is a $k$-cycle $Z$. Let $\operatorname{int}Z$ be the component of $S^2\setminus Z$ that contains $0$.

**The inner angle.** Let $\theta_{in}(\varrho)$ be the angle at $a_j$, on the side of $\operatorname{int}Z$, between the two edges of $Z$. It does not depend on $j$. By Lemma 2 with $N=nk$, $kn\,\theta_{in}=\frac{nk}2|\operatorname{int}Z|$, that is,
$$\theta_{in}(\varrho)=\tfrac12\,|\operatorname{int}Z_\varrho| .\tag{4.1}$$
**Claim.** $\theta_{in}$ takes every value in $(0,2\pi)$. It is continuous by Lemma 3. The reflection $z\mapsto1/\bar z$ gives $\theta_{in}(1/\varrho)=2\pi-\theta_{in}(\varrho)$. So it is enough that $\theta_{in}(\varrho)\to0$ as $\varrho\to0$. Let $\varrho<1$ and $\varrho<r<1$. On $|z|=r$, with $Q=(z/\varrho)^k$, $|Q|>1$,
$$\partial_\rho F=k\operatorname{Re}\frac1{1-1/Q}-\frac{kr^2}{1+r^2}>\frac k2-\frac{kr^2}{1+r^2}>0 .$$
So $-\nabla F$ points into the disc $|z|<r$. The saddles have $|s_j|=\varrho^{k/(k-2)}<\varrho$. So their descending separatrices stay in $|z|\le\varrho$. $Z$ winds once around $0$ (it crosses the sectors one after the other), so it separates $0$ from the connected set $\{|z|>\varrho\}$, and $\operatorname{int}Z\subset\{|z|\le\varrho\}$. Hence $\theta_{in}(\varrho)\le\frac12\cdot\frac{4\pi\varrho^2}{1+\varrho^2}\to0$. $\square$

### 4.2 The construction
Let $G,Z,k,L,R$ be as in Theorem 3, $n=L+R+1$; $G$ has $N=kn$ vertices. If $n=1$, $G=Z$ is realized by $U_0$. Let $n\ge2$. Let $v_1,\dots,v_k$ be the vertices of $Z$ in counterclockwise order and $T_j$ the component of $G$ minus the edges of $Z$ that contains $v_j$, a plane tree with $n$ vertices. At $v_j$ the counterclockwise order of the edges of $G$ is: edge to $v_{j+1}$, inner edges, edge to $v_{j-1}$, outer edges. By Lemma 5 choose $q_j$ with $T(q_j)\cong T_j$ such that the arguments of the inner edges at $v_j$ lie in $(0,\pi)$ and those of the outer edges at $v_j$ in $(\pi,2\pi)$. By (1.1) the directions $\eta^1_j=\eta(v_j,0)$ and $\eta_j^2=\eta(v_j,\pi)$ satisfy $\eta_j^2-\eta_j^1=\frac{(2L+1)\pi}n$. As $0<2L+1<2n$, by 4.1 there is $\varrho$ with $\theta_{in}(\varrho)=\frac{(2L+1)\pi}n$. In $U_0$ let $\theta_j^1$, $\theta_j^2$ be the directions of arrival at $a_j$ of the edges to $a_{j+1}$ and to $a_{j-1}$; the counterclockwise angle from $\theta_j^1$ to $\theta_j^2$ is on the side of $\operatorname{int}Z$, so it is $\theta_{in}(\varrho)$. Put $\varphi_j=\theta_j^1-\eta_j^1$. Then $\theta_j^i-\varphi_j=\eta_j^i$, $i=1,2$. The trajectories from infinity in these directions end at the zero $b_{v_j}$, so $\eta_j^i\notin E_{q_j}$, and $(\varphi_j)$ is admissible in Theorem 1. By the rule in 2.3 both edges of $Z$ at $a_j$ are attached to $b_{v_j}$, in the corners that contain the arguments $0$ and $\pi$. So the cyclic order at $b_{v_j}$ is that of $G$ at $v_j$, and $G_{A_t}\cong G$ for small $t$. Its dual is $K_{A_t}\in T_N$. $\square$

---

## 5. Theorem 4
Let $N\ge4$. We construct a weighted configuration of three points whose zero graph has a double edge that bounds an empty digon, and then split the points.

### 5.1 The base
Fix $0<\psi<\min\{\frac\pi6,\frac\pi N\}$, $r_*^2=\frac3{N-3}$, $\delta=\frac{4\cos\psi}{r_*}$. For small $t>0$ let
$$p_1=t^2\delta-it\ (\text{weight }2),\qquad p_2=t^2\delta+2it\ (\text{weight }1),\qquad\infty\ (\text{weight }N-3),$$
$$U_t(z)=2\log|z-p_1|+\log|z-p_2|-\tfrac N2\log(1+|z|^2).$$
**Expansion.** $2p_1+p_2=3t^2\delta$, $2p_1^2+p_2^2=-6t^2+3t^4\delta^2$. So for $|z|\ge Rt$, $R\ge4$, in the coordinates $(\rho,\theta)$,
$$U_t=U_c(\rho)+t^2f(\rho,\theta)+\mathcal E,\quad U_c=3\rho-\tfrac N2\log(1+e^{2\rho}),\quad f=-3\delta e^{-\rho}\cos\theta+3e^{-2\rho}\cos2\theta,\quad\mathcal E=O(t^4e^{-2\rho}+t^3e^{-3\rho}),\tag{5.1}$$
with the same bounds for the derivatives of $\mathcal E$. $U_c'=3-\frac{Ne^{2\rho}}{1+e^{2\rho}}$ vanishes only at $\rho_*=\log r_*$; it tends to $3$ and to $-(N-3)$ at $\mp\infty$; $U_c''<0$. On $\rho=\rho_*$:
$$f_\theta=\tfrac{12\sin\theta}{r_*^2}(\cos\psi-\cos\theta),\qquad f_{\theta\theta}=\tfrac{12}{r_*^2}(\cos\psi\cos\theta-\cos2\theta).$$
So $f(\rho_*,\cdot)$ has exactly the critical points $0,\pi$ ($f_{\theta\theta}<0$) and $\pm\psi$ ($f_{\theta\theta}=12\sin^2\psi/r_*^2>0$).

**Critical points of $U_t$.** (i) *In $|z|\le Rt$*: with $\zeta=z/t$, $U_t-3\log t\to\log|Q|$, $Q(\zeta)=(\zeta+i)^2(\zeta-2i)$, in $C^2$ off the zeros. As $\frac{Q'}Q=\frac{3(\zeta-i)}{(\zeta+i)(\zeta-2i)}$, there is exactly one critical point, a nondegenerate saddle $s_0$ near $it$. (ii) *For $|z|\ge Rt$, $|\rho-\rho_*|\ge\eta_0$*: $\partial_\rho U_t=U_c'+O(\frac1R)$; so for $R$ large and $t$ small there are none ($\infty$ is a logarithmic sink of weight $N-3$). (iii) *For $|\rho-\rho_*|\le\eta_0$*: $U_{\rho\rho}\approx U_c''(\rho_*)=:-\kappa<0$, $U_{\rho\theta}=O(t^2)$, $U_{\theta\theta}=t^2f_{\theta\theta}+O(t^3)$. For every $\theta$ the equation $U_\rho=0$ has one solution $\rho=\rho_t(\theta)=\rho_*+O(t^2)$, and $U_\theta(\rho_t(\theta),\theta)=t^2(f_\theta(\rho_*,\theta)+O(t))$. So there are exactly four critical points, near $\theta=0,\pi,\pm\psi$, with the Hessian determinant $-\kappa t^2f_{\theta\theta}+O(t^3)$: two nondegenerate maxima $m_0,m_\pi$ and two nondegenerate saddles $s_+,s_-$. Total: $M=2$, $S=3=k+M-2$.

**The descending separatrices of $s_\pm$.** Let $s=(\rho_s,\theta_s)$ be one of them, $\theta_s=\pm\psi+O(t)$, and $\mathcal N=\{|\rho-\rho_*|\le\eta_0\}$ with $\eta_0$ so small that $-2\kappa\le U_{\rho\rho}\le-\frac\kappa2$ there; $|U_{\rho\theta}|,|U_{\theta\theta}|\le C_1t^2$. Consider the wedge $\mathcal W=\{|\theta-\theta_s|\le K_0t^2|\rho-\rho_s|\}$, $K_0=12C_1/\kappa$, in $\mathcal N$. In $\mathcal W$, by the mean value theorem and $\nabla U_t(s)=0$, for small $t$: $|U_\rho|\ge\frac\kappa3|\rho-\rho_s|$, with the sign of $-(\rho-\rho_s)$, and $|U_\theta|\le2C_1t^2|\rho-\rho_s|$. So trajectories in $\mathcal W$ move away from $\rho=\rho_s$ with a slope $|\frac{d\theta}{d\rho}|\le\frac{6C_1}\kappa t^2<K_0t^2$ and cannot leave $\mathcal W$ through its lateral sides. The eigenvector $(v_\rho,v_\theta)$ for the negative eigenvalue $\lambda\le-\frac\kappa2$ of the Hessian satisfies $|v_\theta/v_\rho|=|U_{\rho\theta}|/|\lambda-U_{\theta\theta}|\le\frac{3C_1}\kappa t^2$; so the two descending separatrices of $s$ start in $\mathcal W$. Hence they leave $\mathcal N$ at $\rho=\rho_*\pm\eta_0$ with $\theta=\theta_s+O(t^2)$.
*Outwards* ($\rho\ge\rho_*+\eta_0$): $|U_\rho|\ge c$, $|U_\theta|\le Ct^2e^{-\rho}$. So the separatrix goes to $\infty$ and $\theta$ changes by $O(t^2)$.
*Inwards* ($\log(Rt)\le\rho\le\rho_*-\eta_0$): $|U_\rho|\ge c$, $|U_\theta|\le Ct^2e^{-2\rho}$. So $\theta$ changes by at most $Ct^2\int_{\log(Rt)}^\infty e^{-2\rho}d\rho\le C/R^2$. The separatrix reaches $|\zeta|=R$ with $\arg\zeta=\pm\psi+O(R^{-2}+t)$.
*In $|\zeta|\le R$*: the only critical point of $\log|Q|$ is $i$, with $Q(i)=4i$. The imaginary axis is invariant, $|Q(iy)|=(y+1)^2|y-2|$ has its maximum on $[-1,2]$ at $y=1$, so the descending separatrices of $i$ are the segments to $2i$ and to $-i$. The ascending ones leave the axis horizontally, stay in the open right and left half-planes and have $\arg Q=\frac\pi2$; at infinity $\arg Q=3\arg\zeta$, so their directions are $\frac\pi6$ and $\frac{5\pi}6$ (the direction $-\frac\pi2$ belongs to the negative imaginary axis). So trajectories of $-\nabla\log|Q|$ from infinity with directions in $(\frac\pi6,\frac{5\pi}6)$ end at $2i$, all others with directions outside $[\frac\pi6,\frac{5\pi}6]$ end at $-i$. As $\psi<\frac\pi6$, for $R$ large and then $t$ small both inner separatrices, that of $s_+$ and that of $s_-$, end at $p_1$. (Lemma 4(c),(d) and the last step of the proof of Proposition 6 hold for $Q$ too: only the behaviour at infinity, the critical points and the attraction by the zeros are used.) In the same way the descending separatrices of $s_0$ end at $p_1$ and $p_2$.

**Result.** For small $t$, $U_t$ is MS. $G_0$ has the edges $e_+$ and $e_-$ (through $s_\pm$), both joining $p_1$ and $\infty$, and the edge $p_1p_2$.

**The digon.** Let $J_0=e_+\cup e_-$ and let $D_0$ be the component of $S^2\setminus J_0$ that contains $m_0$. As $t\to0$, $D_0$ converges to the sector $|\theta|<\psi$, so $|D_0|\to4\psi<\frac{4\pi}N$. We fix $t$ so small that all this holds and $|D_0|<\frac{4\pi}N$. By Lemma 2, $D_0$ contains no sink, and with the angles $\omega_1$ at $p_1$ and $\omega_2$ at $\infty$ on the side of $D_0$: $2\omega_1<2\pi$, $(N-3)\omega_2<2\pi$.

### 5.2 Splitting
*At $p_1$:* $q_1(\zeta)=\zeta^2-1$, $E_{q_1}=\{\pm\frac\pi2\}$, $b(\eta)=1$ for $|\eta|<\frac\pi2$. As $\omega_1<\pi$, we can choose $\varphi_1$ such that the directions of arrival of $e_+$ and $e_-$ minus $\varphi_1$ are both in $(-\frac\pi2,\frac\pi2)$. *At $\infty$, if $N\ge5$:* let $q_2$ be a polynomial of degree $N-3$ with (H) from Lemma 5 and $v$ a leaf of $T(q_2)$. The directions that lead to $b_v$ form an open arc of length $\frac{2\pi}{N-3}>\omega_2$. Choose $\varphi_2$ such that both directions of arrival minus $\varphi_2$ are in this arc. Both choices are possible in open sets of angles. So we can also avoid the exceptional values in Theorem 1. For small splitting parameter we get an MS configuration $A$ of $N$ points with $M=2$, and $e_+,e_-$ now both join the same two points $a\ne a'$ of $A$. So $G_A$ has a double edge.

The Jordan curve $J=e_+\cup e_-$ is close to $J_0$. So its side $D$ near $D_0$ has $|D|<\frac{4\pi}N$ and contains no point of $A$ (Lemma 2). $G_A$ has exactly $M=2$ faces, one on each side of $J$; so $D$ is a face, bounded by the two edges $e_+,e_-$. (An edge of $G_A$ inside $D$ would divide $D$ into two faces.) The maximum in $D$ is the vertex of $K_A$ dual to this face; its degree is the length of the boundary walk, exactly two. $\square$

### 5.3 The consequences
For $N\le3$ all $G_A$ are simple: $N=1$: a point; $N=2$: for $b\ne-a$ choose the chart such that $a,b=\pm\varrho$, $0<\varrho<1$; the computation in 4.1 with $k=2$ shows that the only critical points are $\infty$, a maximum, and $0$, where the Hessian of $-\operatorname{Re}(z^2)/\varrho^2-|z|^2$ is that of a saddle; so $G_A$ is one edge ($b=-a$ is not MS); $N=3$: the duals of the figure-eight and of the theta graph are the path with three vertices and the triangle. These are all connected simple maps with at most three vertices; so $T_N$ is the set of duals of the connected simple maps with $N$ vertices for $N\le3$. For $N\ge4$ the configuration of 5.2 shows that both statements fail. $\square$

---

## 6. Theorem 5

### 6.1 Reduction to one variable
Let $S(v)=\sum_{i=0}^ms_iv^{N-2i}$ be a real polynomial, $m=\lfloor\frac{N-1}2\rfloor$, and $P(z)=\sum_{i=0}^ms_i(1-z^2)^i$. On the imaginary axis put $v=(1+y^2)^{-1/2}\in(0,1]$. Then $P(iy)=v^{-N}S(v)$. Let $U=\log|P(z)|-\frac N2\log(1+|z|^2)$: the potential with sinks at the zeros of $P$ and at $\infty$, where $\infty$ has the weight $N-2m$ ($=1$ for odd $N$, $=2$ for even $N$) if $s_m\ne0$. So
$$U(iy)=\log S\big((1+y^2)^{-1/2}\big).\tag{6.1}$$
Suppose **(α)** $S>0$ and $S'>0$ on $(0,1]$, $s_m>0$; **(β)** $S'(1)>2N\,S(1)$. Then:
* $P(iy)>0$; $P$ is real and even, so $U$ is invariant under $z\mapsto\bar z$ and $z\mapsto-z$, and the imaginary axis is invariant for the flow.
* Near $0$: $U=\mathrm{const}+c\operatorname{Re}z^2-\frac N2|z|^2+O(|z|^4)$ with $c$ real, and (6.1) with $v=1-\frac{y^2}2+\dots$ gives $c+\frac N2=\frac{S'(1)}{2S(1)}>N$. So $c>\frac N2$ and $0$ is a nondegenerate saddle whose descending directions are $\pm i$.
* $U(iy)$ decreases strictly in $|y|$. So the descending separatrices of $0$ are the two halves of the imaginary axis, and **both end at $\infty$**.

These conditions are open in $(s_i)$, and the $s_i$ are arbitrary coefficients of a polynomial in $1-z^2$; so by a small change we may assume that $P$ has $2m$ simple zeros.

### 6.2 Part (a): odd $N=2m+1\ge13$
$S$ is odd, $S'$ is even of degree $\le2m$, and (α) follows from $S'>0$ on $[0,1]$. Let $P_j$ be the Legendre polynomials and $A_m=\sum_{0\le j\le m,\ j\equiv m(2)}(2j+1)P_j$. $A_m^2$ is even of degree $2m$, $A_m(1)=\sum(2j+1)=\frac{(m+1)(m+2)}2=:\kappa_m$ and $\int_0^1A_m^2=\frac12\sum(2j+1)^2\frac2{2j+1}=\kappa_m$. For $S'=A_m^2+\epsilon'$, $\epsilon'>0$ small, $S'(1)/S(1)$ is as close to $\kappa_m$ as we like. (β) can be satisfied if $\kappa_m>2N$, that is, $m^2-5m-2>0$, that is, $m\ge6$, $N\ge13$.

So for odd $N\ge13$ we have a configuration of $N$ points, the $2m$ zeros of $P$ and $a=\infty$, with the saddle $s=0$, whose descending separatrices both end at $a$. The Jordan curve is $i\mathbb R\cup\{\infty\}$, and by $z\mapsto-z$ there are $m=\frac{N-1}2$ zeros on each side. By Lemma 3 all this persists for all configurations in a neighbourhood. $\square$

(*Remark.* $\kappa_m$ is the maximum of $S'(1)/S(1)$ over all odd $S$ of degree $\le N$ with $S'\ge0$ on $[0,1]$: $S'$ is a sum of terms $A^2$ and $(1-v^2)B^2$ with $A,B$ even or odd, and $A(1)^2\le\kappa\int_0^1A^2$ by Cauchy–Schwarz. So $N=13$ is the smallest odd $N$ that this symmetric construction can reach; for $N=11$, $\kappa_5=21<22$.)

### 6.3 Part (b), with $N_0=13$ and without (P1)
For odd $N\ge13$ this is part (a). Let $N=2m+2\ge14$ be even.

**Step 1: a loop at a point of weight two.** Now $S$ is even, $S(0)=0$, $S'(v)=vT(v^2)$ with $\deg T\le m$; (α) follows from $T>0$ on $[0,1]$. We have $S(1)=\frac12\int_0^1T$, $S'(1)=T(1)$. So (β) means $T(1)>2(m+1)\int_0^1T$. If $m=2k$, take $T=B^2+\epsilon'$, $B(x)=\sum_{j=0}^k(2j+1)P_j(2x-1)$; then $B(1)=\int_0^1B^2=(k+1)^2$ and we need $(k+1)^2>2(2k+1)$, which holds for $k\ge3$. If $m=2k+1$, take $T=xB^2+\epsilon'$, $B(x)=\sum_{j=0}^k2(j+1)P_j^{(0,1)}(2x-1)$ (Jacobi polynomials, $\int_0^1xP_j^{(0,1)}(2x-1)^2dx=\frac1{2(j+1)}$, $P_j^{(0,1)}(1)=1$); then $B(1)=\int_0^1xB^2=(k+1)(k+2)$ and we need $(k+1)(k+2)>2(2k+2)$, which holds for $k\ge3$. So (β) can be satisfied for all $m\ge6$. The points are the $2m$ simple zeros of $P$ and $\infty$ with weight two.

**Step 2: breaking the symmetry $z\mapsto-z$.** If we split $\infty$ now into $w=\frac1z=\pm t$, the separatrices arrive exactly in the exceptional directions. Therefore we first translate the finite points by a small real $\varepsilon$. In the coordinate $z'=z-\varepsilon=x+iy$ the potential is $U_\varepsilon=\log|P(z')|-\frac N2\log(1+|z'+\varepsilon|^2)$. It is invariant under $z'\mapsto\bar z'$. So the saddle $s_\varepsilon$ near $0$ is real, its descending directions are $\pm i$, and its descending separatrices are $\gamma_\varepsilon$ in the upper half-plane and $\bar\gamma_\varepsilon$. By Lemma 3, $\gamma_\varepsilon$ ends at $\infty$ for small $\varepsilon$; let $\theta^*(\varepsilon)=\lim\arg z'$ along it, a smooth function with $\theta^*(0)=\frac\pi2$ (Lemma 1(b)).

*Claim: $\cos\theta^*(\varepsilon)>0$ for small $\varepsilon>0$.* Let $V=\partial_\varepsilon U_\varepsilon|_{\varepsilon=0}=-\frac{Nx}{1+x^2+y^2}$. For bounded $y\ge0$, $\gamma_\varepsilon$ is a graph $x=\varepsilon X_1(y)+O(\varepsilon^2)$ with $X_1$ smooth on $[0,\infty)$. From $\frac{dx}{dy}=\frac{U_x}{U_y}$ and $U_{0,x}(0,y)=0$ we get
$$X_1'=\frac{U_{xx}}{U_y}X_1+\frac{V_x}{U_y}\quad\text{at }(0,y),\ \varepsilon=0,\qquad V_x(0,y)=-\frac N{1+y^2}<0,\quad U_y(0,y)<0\ (y>0).$$
For $y\to0$, $\frac{U_{xx}}{U_y}\sim-\frac{a_0}y$ with $a_0=\frac{2c-N}{2c+N}>0$. So the integrating factor $\mu(y)=\exp(-\int_1^y\frac{U_{xx}}{U_y})$ is comparable to $y^{a_0}$, $(\mu X_1)(0)=0$, and $X_1(y)=\mu(y)^{-1}\int_0^y\mu\frac{V_x}{U_y}>0$ for $y>0$. For large $y$ we use $(\rho,\theta)$: $\eta=\partial_\varepsilon\theta|_{\varepsilon=0}=-X_1(y)/y<0$ satisfies $\frac{d\eta}{d\rho}=\frac{U_{\theta\theta}}{U_\rho}\eta+\frac{V_\theta}{U_\rho}$ on $\theta=\frac\pi2$, where $V_\theta=\frac{Ne^\rho}{1+e^{2\rho}}>0$, $U_\rho<0$, $U_\rho\to-2$, and both coefficients are $O(e^{-\rho})$ since $U_0=2\log|w|+{}$smooth near $w=\frac1z=0$. So $\eta(\infty)$ exists and is negative, and $\cos\theta^*(\varepsilon)=-\varepsilon\eta(\infty)+O(\varepsilon^2)>0$.

**Step 3: splitting $\infty$.** Fix such an $\varepsilon>0$. In the chart $w=\frac1z$ the directions of arrival of $\gamma_\varepsilon$ and $\bar\gamma_\varepsilon$ are $-\theta^*$ and $\theta^*$, both in $(-\frac\pi2,\frac\pi2)$. Apply Proposition 6(2) at $\infty$ with $q(w)=w^2-1$, $\varphi=0$: for small $t$ both separatrices of the perturbed saddle end at the same point $w=t$. The configuration has $2m+2=N$ distinct points, and by Lemma 3 the property is open. $\square$

### 6.4 The other statements
If $A$ is MS and both descending separatrices of $s$ end at $a$, the edge of $G_A$ through $s$ is a loop, and the dual edge of a loop is an isthmus: it is the only edge of $K_A$ that crosses the loop. For $N\le3$ all $G_A$ are simple (5.3), so there is no such saddle. $\square$

---

## 7. Theorem 6 (from (P2))
Let $g$ and the graph $\mathcal G\cong\Gamma$ be as in (P2) with $f=g$: $\mathcal G$ consists of finitely many nondegenerate maxima and saddles of $\Phi=\log|g|-\frac12|z|^2$ and all ascending separatrices of these saddles. $\mathcal G$ is compact, and $\Phi$ is bounded below on it by its smallest value at a saddle; so $\mathcal G$ has a positive distance from $g^{-1}(0)$. Let $\mathcal G\subset\{|z|<\varrho_1\}$.

Let $p$ be a polynomial with simple zeros close to $g$ on $|z|\le\varrho_1+1$ (a Taylor polynomial, slightly changed), $d=\deg p$, and for $N\ge d+m$
$$f_N(z)=p(z)\prod_{j=1}^{N-d}\Big(1-\frac z{R_N}e^{-2\pi ij/(N-d)}\Big),\qquad\Phi_N(z)=\log|f_N(z)|-\frac N2\log\Big(1+\frac{|z|^2}N\Big),$$
with $R_N$ so large that the product tends to $1$ uniformly on $|z|\le\varrho_1+1$. Since $\frac N2\log(1+\frac{|z|^2}N)\to\frac12|z|^2$ in $C^2$ on compact sets, $\Phi_N$ is, for $N\ge N_0$ and $p$ close to $g$, as close as we like to $\Phi$ in $C^2$ near $\mathcal G$. By Lemma 3 (ascending version) $\Phi_N$ has corresponding nondegenerate maxima and saddles, all ascending separatrices of these saddles come from these maxima, and they form a graph $\mathcal G_N$ which is the image of $\mathcal G$ under a homeomorphism of the plane close to the identity. Let $A_N=\{z/\sqrt N:f_N(z)=0\}\subset\mathbb C\subset S^2$: $N$ distinct points, and $U_{A_N}(z/\sqrt N)=\Phi_N(z)+\mathrm{const}$. So the claim on the graph holds, with $S^2\setminus\{\infty\}$ as the image of the plane. A bounded face of $\mathcal G$ contains at least $m$ zeros of $g$, so by Hurwitz's theorem the corresponding face of $\mathcal G_N$ contains at least $m$ zeros of $p$, and these are distinct. The unbounded face contains the $N-d\ge m$ additional points. All this is stable under small changes of the points (Lemma 3). $N_0$ depends on $\Gamma$ and $m$ only. $\square$

(P1) is not needed for Theorem 5(b), see 6.3.

---

## 8. The conclusion on necessary and sufficient conditions
The map with vertices $u,v$, two edges $uv$ and a loop at $u$ has $2-3+F=2$, so $F=3=N$ faces; $M=2\le2N-4$; $\deg u=4$, $\deg v=2$; no isthmus. It is neither the figure-eight nor the theta graph, so it is not in $T_3$. So the listed conditions are not sufficient, as claimed. The remark on the areas is right: every map can be drawn with faces of equal area. The comment on "no isthmus" is a correct description of Theorem 5: a proof that $K_A$ never has an isthmus cannot use only that the saddles involved are nondegenerate. It does not say whether an MS configuration with a loop in $G_A$ exists. Theorem 13 below answers this for large $N$: such configurations exist, so "no isthmus" is **not** a necessary condition.

---

## 9. Numerical tests (own program, evidence only)
`skel.hpp` finds all critical points (Newton, checked by $S=k+M-2$) and follows all separatrices.
* **$N=4$, double edge** (`output_n4.txt`). $p_1=t^2\delta-it$, $p_2=t^2\delta+2it$, $\infty$, $\psi=0.35$, $t=0.03$, $p_1$ split into $p_1\pm0.3\,t\,e^{i\pi/4}$: four points, $M=2$, four saddles, degrees of $K_A$: $(6,2)$, degrees of $G_A$: $(4,2,1,1)$, one double edge. The weighted base has degrees $(4,2)$, $(3,2,1)$ as predicted.
* **$N=4$, survey**: 20000 independent uniform configurations (881 discarded because a check failed). Six types were found, all with simple $G_A$: the two trees ($13214+4134$), the 4-cycle ($1445$), the triangle with a pendant edge ($307$), $M=3$ ($12$), the tetrahedron ($7$). The double edge did not occur: it is rare, but it has positive probability by Theorem 4.
* **$N=4$, targeted survey** (`output_n4_targeted.txt`): 150000 configurations consisting of two small clusters at nearly antipodal places ($2+2$ or $3+1$ points). The same six maps occur and, in addition, two maps with a double edge that bounds an empty digon: both further points attached to the same vertex (8 times; degrees $(4,2,1,1)$ and $(6,2)$), and one attached to each vertex, on the same side (twice; degrees $(3,3,1,1)$ and $(6,2)$).
* **Theorem 4 for $N=4,\dots,7$** (`output_double_edge.txt`): in each case exactly one double edge and a maximum of degree two. With $\psi=0.589>\frac\pi6$ and $N=4$ one leg goes to $p_2$, so the condition $\psi<\frac\pi6$ is needed.
* **Theorem 1 with labels** (`output_replace.txt`): random $k\in\{2,3,4\}$, weights $1,\dots,4$, random $q_j,\varphi_j$. The labelled zero graph predicted by the rule in 2.3 was found in 259, 267, 268, 268 of 268 cases for $t=10^{-2},10^{-3},10^{-4},10^{-5}$.
* **Theorem 3** (`output_two_max.txt`): (4.1) holds to $10^{-5}$ for $k=3,4,7$; for $k=3,4,5$ and $(L,R)=(2,0),(1,1),(0,2)$ the program finds two maxima of degrees $k+2kL$ and $k+2kR$.
* **Theorem 5** (`output_loops.txt`). $N=13$: $S'(1)/S(1)-2N=0.96>0$; the eigenvalues at $0$ are $0.24,-6.74$; six points on each side. The imaginary axis is a sharp ridge of $U$; for very small $\epsilon'$ (6.2) a program leaves it by rounding errors. With $\epsilon'$ equal to half of the largest admissible value the ridge is less sharp, and the program follows both separatrices to $\infty$ for $N=13,15,17$, and for $N=14,16,18$ with simple points to $w=+10^{-3}$ (6.3). `symmetry_breaking.py` computes the first variation in 6.3: $\eta(\infty)=-e^{25.8}$, $-e^{24.4}$, $-e^{31.2}$ for $N=14,16,22$: negative and finite, as proved. The set in Theorem 5 is open and not empty, but thin near these examples.

---

## 10. Literature and the question on the sheet
Searched on 22 December 2026, 02:58–03:05 PT, after the proofs were on file (indexes, arXiv, web). No copy of this repository was opened.

* *Nazarov, Sodin, Volberg*, GAFA 17 (2007), 887–935, Section 12.4: Question 12.6 is quoted correctly. Question 12.5 there is the planar question behind Theorem 6.
* *Holden, Peres, Zhai*, Ann. Probab. 49 (2021), 287–321, Theorem 4: the expected number of maxima for $n$ uniform points is of order $n/\log n$. The authors relate this to Question 12.6; they do not discuss which graphs occur.
* **Known part of Theorem 2.** The realization of plane trees by polynomials is in print: *Shub, Tischler, Williams*, The Newtonian graph of a complex polynomial, SIAM J. Math. Anal. 19 (1988), 246–256 (the flow of $-q/q'$ has the trajectories of $-\nabla\log|q|$; the generic case is Theorem A there, with a topological proof by Stoilow's theorem; they mention an independent proof of the generic case). Lemma 5 adds the control of the arguments and the angles (1.1). These papers should be cited.
* *Jongen, Jonker, Twilt*, J. Combin. Theory Ser. B 51 (1991), 256–270: for rational functions (the sources are poles) the plane graphs that occur are characterized by inequalities $n(C)<r(C)<n(C)+l(C)$ for all cycles $C$, which come from the condition that all angles at every zero and in every face add up to $2\pi$. On the sphere with the uniform background there is no such condition for the faces: by Lemma 2 the sum of the angles in a face of $G_A$ is $\frac N2$ times its area, which is not prescribed.
* I found none of the Theorems 1, 3, 4, 5, 6 in print, and no description of the skeletons for the sphere.

**What is answered.** *Question 12.6* (all skeletons that occur with positive probability): partially. Since MS configurations form an open set, every map in $T_N$ occurs with positive probability. The one-vertex skeletons are described completely (duals of plane trees); there are many skeletons with more vertices (Theorems 1, 3, 4; Section 12), skeletons with an isthmus and skeletons that contain a given finite plane graph (Section 13, for large $N$); necessary conditions are listed. A full description for $N\ge4$ is not given. *Question 10.3 of the companion paper:* both parts are answered completely. For $N\ge3$, $G_A$ is simple for every MS configuration iff $N=3$, and $T_N$ is the set of duals of connected simple maps with $N$ vertices iff $N=3$.

---

## 11. Comments on the statements
1. *Theorem 1*: add the rule of 2.3 (where the edges of $G_0$ are attached).
2. *Theorem 5(b)*: holds with $N_0=13$; (P1) is not needed (6.3).
3. *Theorem 2*: cite the polynomial result of 1988 (Section 10).
4. *Theorem 4*: the proof gives more: for every $N\ge4$ there is an open set of MS configurations with $M=2$ and a double edge that bounds an empty digon.
5. *Theorem 3*: if all trees are outside the cycle ($k\ge3$), the assumption of equal numbers is not needed (Corollary 8 below).
6. *Theorems 5 and 6 and the conclusion*: for large $N$ the property MS can be added (Theorems 13 and 14 below). If this is confirmed, the last sentence of the conclusion can be replaced by "no isthmus is not a necessary condition for large $N$".

---

## 12. An extension (not part of the claims; needs a second check)

**Setting.** Let $q$ be a polynomial of degree $n\ge2$ with $n$ simple zeros and distinct critical points $c_h$ of multiplicities $\mu_h\ge1$, $\sum_h\mu_h=n-1$, whose critical values have pairwise different arguments. From $c_h$ start $k_h=\mu_h+1$ descending separatrices of $\log|q|$. As in Lemma 4, zeros, critical points and descending separatrices form a plane tree $\widehat T(q)$, and Lemma 4(c),(d) hold ($E_q$ is the finite set of the directions of all ascending separatrices). Let $\mathcal C(q)$ be the plane graph on the zeros in which every $c_h$ with the neighbours $v_1,\dots,v_k$ (counterclockwise, $k=k_h$) is replaced by the edge $v_1v_2$ if $k=2$ and by the cycle $v_1v_2\dots v_k$ with empty interior if $k\ge3$.

**Theorem 7.** Let $U_0$ be MS as in Theorem 1, and let $q_j$ ($n_j\ge2$) be polynomials of degree $n_j$ as above. There are polynomials $q_{j,t}$ of degree $n_j$ with $q_{j,t}\to q_j$ as $t\to0$ such that for all $(\varphi_j)$ outside a finite union of hyperplanes $\varphi_j=\mathrm{const}$ and all small $t>0$ the configuration $A_t$, built as in Theorem 1 from the zeros of $q_{j,t}$, is MS. It has $M_0+\sum_j\#\{h:\mu_h\ge2\}$ maxima, and $G_{A_t}$ is $G_0$ with each $a_j$, $n_j\ge2$, replaced by $\mathcal C(q_j)$, with the rule of 2.3.

**Corollary 8.** Let $\mathcal C$ be a *plane cactus with empty cycles*: a connected plane graph with $N\ge2$ vertices in which every bounded face is bounded by a cycle of length $\ge3$ and no two bounded faces have a common edge. Then $\mathcal C$ is the zero graph of an MS configuration of $N$ points; it has $1+f$ maxima, $f$ the number of cycles, $0\le f\le\frac{N-1}2$.

*Proof of Corollary 8.* In every bounded face put a new vertex $h$, join it to the vertices of the cycle and delete the edges of the cycle; subdivide all other edges by new vertices $h$. This gives a plane tree $\widehat T$. Choose pairwise different $\alpha(h)$ such that at every old vertex the counterclockwise order of its neighbours $h$ is the cyclic order of the $\alpha(h)$. As in Lemma 5 take copies $\mathbb C_v$, slit along $[1,\infty)e^{i\alpha(h)}$, $h$ adjacent to $v$, and at $h$ with the neighbours $v_1,\dots,v_k$ (counterclockwise) glue such that crossing the slit with increasing $\arg w$ leads from $\mathbb C_{v_i}$ to $\mathbb C_{v_{i+1}}$. Then $\chi(X)=N-\sum_h(k_h-1)=1$, because $\widehat T$ has $\sum k_h=N+\#h-1$ edges. As in Lemma 5 we get a polynomial $q$ of degree $N$ with $\widehat T(q)\cong\widehat T$, $\mathcal C(q)\cong\mathcal C$. Apply Theorem 7 with $k=1$, $U_0=N\log|x-a_1|$. $\square$

*Proof of Theorem 7.* **Step 1 (choice of $q_{j,t}$).** Near $a_j$, with $z=te^{i\varphi_j}\zeta$, the potential is $\log|q_{j,t}(\zeta)|+\operatorname{Re}H_{j,t}(z)-\frac N2\log(1+|z|^2)+\mathrm{const}$ with $H_{j,t}$ holomorphic in $|z|<2r_0$ (the other points). For $c=c_h$ with $\mu_h\ge2$ let
$$Q_h(\zeta)=q_{j,t}(\zeta)\,e^{H_{j,t}(te^{i\varphi_j}\zeta)}\,(1+t^2\bar c\zeta)^{-N}.$$
Since $(1+t^2|\zeta|^2)(1+t^2|c|^2)=|1+t^2\bar c\zeta|^2+t^2|\zeta-c|^2$,
$$U_t=\log|Q_h(\zeta)|+g_h(\zeta)+\mathrm{const},\qquad g_h=-\tfrac N2\log\Big(1+\frac{t^2|\zeta-c|^2}{|1+t^2\bar c\zeta|^2}\Big).\tag{12.1}$$
We want: *$Q_h$ has at $c_h$ a critical point of multiplicity $\mu_h$, for all $j$ and all $h$ with $\mu_h\ge2$.* Write $q_{j,t}=q_j+p_j$, $\deg p_j\le n_j-1$. The conditions are $Q_h^{(l)}(c_h)=0$, $1\le l\le\mu_h$. For $t=0$ the last two factors of $Q_h$ are constants; so the conditions hold for $p=0$, and their linearization in $p$ is, up to constant factors, $p_j\mapsto(p_j^{(l)}(c_h))_{h,\,1\le l\le\mu_h}$. Its kernel consists of the $p_j$ for which $p_j'$ is divisible by $\prod_{\mu_h\ge2}(\zeta-c_h)^{\mu_h}$. This kernel has the dimension $n_j-\sum_{\mu_h\ge2}\mu_h$. So the rank is the number of conditions, and by the implicit function theorem there is a smooth solution $p(t)$ with $p(0)=0$.

**Step 2 (critical points).** As in 2.1 and 2.2 the critical points of $U_t$ are nondegenerate critical points close to those of $U_0$, one nondegenerate saddle near every $c_h$ with $\mu_h=1$, and points near the $c_h$ with $\mu_h\ge2$. Let $\mu=\mu_h\ge2$, $k=\mu+1$, $u=\zeta-c_h$, $Q_h=Q_h(c_h)(1+C_tu^k+O(u^{k+1}))$, $C_t\to C\ne0$. We have $\partial_\zeta U_t=\frac{Q_h'}{2Q_h}+O(t^2|u|)$ and $|Q_h'/Q_h|\ge c|u|^\mu$ for $|u|\le u_0$. Put $\varpi=t^{2/(\mu-1)}$. So there are no critical points for $S_0\varpi\le|u|\le u_0$. With $u=\varpi s$ and $\varpi^k=t^2\varpi^2$, for every $S$
$$U_t=\mathrm{const}+t^2\varpi^2\,[W(s)+o(1)]\ \text{ in }C^2(|s|\le S),\qquad W(s)=\operatorname{Re}(Cs^k)-\tfrac N2|s|^2 .\tag{12.2}$$
$W$ has the nondegenerate maximum $0$ and the critical points with $kCs^\mu=N\bar s$, that is, $Cs^k=\frac Nk|s|^2>0$: $k$ points $\sigma_i$, one on each of the rays $Cs^k>0$. There $|W_{ss}|=\frac{\mu N}2>\frac N2=|W_{s\bar s}|$, so they are nondegenerate saddles, and $W$ increases in the radial directions. So near $c_h$, $U_t$ has exactly one maximum and $k$ saddles, all nondegenerate.

**Step 3 (separatrices).** For the saddles near those of $U_0$ and near the $c_h$ with $\mu_h=1$ the proof of Proposition 6 applies: for $(\varphi_j)$ outside finitely many hyperplanes all their descending separatrices end at sinks, as described by the rule. Consider a saddle near $c_h$, $\mu\ge2$.
*(i) In the scale $s$.* The rays $Cs^k>0$ ("hills") and $Cs^k<0$ ("valleys") are invariant for $-\nabla W$ by symmetry, and there are no critical points in the open sectors between them. The two descending separatrices of $\sigma_i$ enter the two sectors next to its hill and stay there, so they go to infinity. With $G=Cs^k$, $\dot s=-2W_{\bar s}$ we have $\dot G=-k^2|C|^2|s|^{2\mu}+kNG$. So $\operatorname{Im}G$ grows at most exponentially, while $\operatorname{Re}G\to-\infty$ in finite time, because $|s|^{2\mu}$ is a constant times $|G|^{2\mu/k}$ and $\frac{2\mu}k>1$. Hence $\arg G\to\pm\pi$: the separatrices approach the valleys. By (12.2), for $S$ large and then $t$ small the separatrices of $U_t$ cross $|u|=S\varpi$ with $|\arg(Cu^k)\mp\pi|\le\epsilon_S$, $\epsilon_S\to0$ for $S\to\infty$.
*(ii) For $S\varpi\le|u|\le u_0$.* Along $\dot\zeta=-2\partial_{\bar\zeta}U_t$ we have $\frac d{d\tau}\log Q_h=-\big|\frac{Q_h'}{Q_h}\big|^2-2\frac{Q_h'}{Q_h}\partial_{\bar\zeta}g_h$. So $|\frac d{d\tau}\arg Q_h|\le C't^2|u|^{\mu+1}$, and $\frac d{d\tau}\log|Q_h|\le-c'|u|^{2\mu}$ if $S$ is large, because $t^2|u|^{\mu+1}\le S^{1-\mu}|u|^{2\mu}$. As long as the trajectory is in the sector $|\arg(Cu^k)\mp\pi|\le\frac12$, $\log|Q_h(c_h)/Q_h|$ is comparable to $|u|^k$ and increases; integration of $|d\arg Q_h|\le C''t^2|u|^{1-\mu}\,|d\log|Q_h||$ gives
$$|\arg Q_h-\arg Q_h(c_h)|\le C'''\big(\epsilon_S(S\varpi)^k+t^2|u|^2\big)\le C'''(\epsilon_S+S^{1-\mu})|u|^k .$$
So for $S$ large and $u_0$ small the trajectory stays in this sector until $|u|=u_0$, and there $\arg Q_h-\arg Q_h(c_h)\to0$ as $t\to0$. As $Q_h\to\mathrm{const}\cdot q_j$, it is there as close as we like to the descending separatrix of $c_h$ for $\log|q_j|$ in this valley.
*(iii)* It follows this separatrix to the zero of $q_{j,t}$ close to its end $v_i$.
So all descending separatrices end at sinks, and $A_t$ is MS. The saddle on the hill between the valleys of $v_i$ and $v_{i+1}$ gives an edge $v_iv_{i+1}$ close to the star of $c_h$. The two edges that arrive at $v_i$ from $c_h$ come along the two sides of the edge $c_hv_i$ of $\widehat T(q_j)$, with nothing between them. So the star of $c_h$ is replaced by the cycle $v_1\dots v_k$, whose interior contains one maximum and no other critical point or sink. $\square$

*Numerical test* (`cactus.py`, `output_cactus.txt`): the correction of $q$ solves a linear system if $k=1$. The program finds the bow-tie ($N=5$, $M=3$, degrees of the maxima $6,3,3$), a 4-cycle and a triangle with a common vertex ($N=6$: $7,4,3$), two triangles with two more edges ($N=7$: $10,3,3$) and three triangles with a common vertex ($N=7$, $M=4$: $9,3,3,3$), as predicted.

---

## 13. Loops and arbitrary subgraphs for Morse–Smale configurations (not part of the claims; needs a second check)

Theorems 5 and 6 are formulated without the property MS. For large $N$ they are true with it.

**Theorem 13.** There is $N_1$ such that for every $N\ge N_1$ there is an **MS** configuration $A$ of $N$ points for which $G_A$ has a loop. So $K_A\in T_N$ has an isthmus: "no isthmus" is not a necessary condition.

**Theorem 14** (from (P2)). For every $\Gamma$ and $m$ as in Theorem 6 there is $N_1$ such that for every $N\ge N_1$ there is an **MS** configuration $A$ of $N$ points such that a subgraph of $K_A$ is the image of $\Gamma$ under a homeomorphism of the plane onto $S^2$ minus a point, each face of this subgraph containing at least $m$ points of $A$.

*Idea.* Add sinks of small rational weight at generic places. This makes all critical points nondegenerate and breaks all saddle connections. Multiply the weights by an integer and split the points by Theorem 1. The number of points grows, but the picture away from the sinks stays.

Weights are now positive real numbers, $W$ their sum; Lemmas 1–3 hold with $W$ in place of $N$. $V_b(x)=\log|x-b|$.

### 13.1 Generic small sinks
**Lemma 9.** Let $U$ be a weighted potential and $\epsilon>0$. For almost every $b\in S^2$ all critical points of $U+\epsilon V_b$ are nondegenerate.

*Proof.* In a chart let $\Phi(z,b)=\partial_z(U+\epsilon V_b)(z)$, defined for $z\ne b$, $z$ not a sink. Then $\partial_b\Phi=\frac\epsilon2(z-b)^{-2}\ne0$. So $0$ is a regular value of $\Phi$. By Sard's theorem, for almost every $b$ the point $b$ is a regular value of the projection of $\Phi^{-1}(0)$ to the $b$-coordinate, which means that $\Phi(\cdot,b)$ has an invertible differential at its zeros. For every pair $(z,b)$ one of three fixed charts contains both points; so finitely many charts suffice. $\square$

**Lemma 10 (first variation).** Let $\gamma$ be a descending separatrix of a nondegenerate saddle $s$ of $U$, in a chart in which $\bar\gamma$ is a compact subset of $\mathbb C$, $X=-\nabla U$ (flat metric), $\nu=i\nabla U/|\nabla U|$ on $\gamma$, $b\notin\bar\gamma$.
(a) If $\gamma$ ends at a nondegenerate saddle $s'$, let $d(\varepsilon)$ be the signed distance, on a short segment transversal to $\gamma$, between the descending separatrix of the perturbed saddle $s$ and the ascending separatrix of the perturbed saddle $s'$ for $U+\varepsilon V_b$. Then $d'(0)=c_\gamma\int_\gamma\kappa\,\partial_\nu V_b\,|dz|=:c_\gamma M_\gamma(b)$ with $c_\gamma\ne0$ and a positive continuous integrable function $\kappa$ on $\gamma$. $M_\gamma(b)\ne0$ for almost every $b$.
(b) If $\gamma$ ends at a sink $a\ne b$ of weight $w$, the direction of arrival $\theta^*$ satisfies $\frac{d\theta^*}{d\varepsilon}(0)=-\frac1w\int_\gamma\tilde\kappa\,\partial_\nu V_b\,|dz|$, where $\tilde\kappa(\gamma(\tau))=\exp\int_\tau^{\tau_a}\operatorname{div}X$, $\tau_a$ the time of arrival.

*Proof.* Let $\xi$ be the derivative of the perturbed trajectory with respect to $\varepsilon$. From $\dot\xi=DX\,\xi-\nabla V_b$ we get for $\Delta=X\wedge\xi$ the equation $\dot\Delta=(\operatorname{div}X)\Delta+\nabla U\wedge\nabla V_b$, and $\nabla U\wedge\nabla V_b=|\nabla U|\,\partial_\nu V_b$. Let $\lambda_+>0>-\lambda_-$ be the eigenvalues of the Hessian at $s$; $\operatorname{div}X(s)=\lambda_--\lambda_+>0$, and $|X|\sim e^{\lambda_-\tau}$ for $\tau\to-\infty$. So for the separatrix of $s$, $\Delta(\tau)=\int_{-\infty}^\tau\exp\big(\int_r^\tau\operatorname{div}X\big)|\nabla U|\partial_\nu V_b\,dr$, and the integral converges like $e^{\lambda_+\tau}$. (a) The same computation from $+\infty$ for the ascending separatrix of $s'$ gives, at $\tau=0$, the difference $\int_{-\infty}^\infty\kappa|\nabla U|\partial_\nu V_b\,d\tau$ with $\kappa=\exp(-\int_0^\tau\operatorname{div}X)$; it converges at $+\infty$ since $\operatorname{div}X(s')>0$. As $|\nabla U|d\tau=|dz|$, this is the formula. Now $\partial_\nu V_b=\operatorname{Re}\frac\nu{z-b}-\frac12\partial_\nu\log(1+|z|^2)$, so $M_\gamma(b)=\operatorname{Re}F(b)+m_0$, $F(b)=\int_\gamma\frac{\kappa\nu}{z-b}|dz|$, $m_0$ constant. $F$ is analytic in the connected set $\mathbb C\setminus\bar\gamma$ and $F(\infty)=0$. If $\operatorname{Re}F+m_0$ vanished identically, $F$ would vanish identically; a finite measure on an arc whose Cauchy transform vanishes off the arc is $0$, but $\kappa>0$. So $M_\gamma$ is a harmonic function that is not identically $0$; its zeros have measure $0$. (b) Near $a$, $|X|=\frac wr(1+O(r))$ and $\operatorname{div}X$ is bounded. The normal displacement in the direction $\nu$, which is counterclockwise around $a$, is $-\Delta/|X|$; divided by $r$ it tends to $-\Delta(\tau_a)/w$. $\square$

### 13.2 A Morse–Smale potential with small additional sinks
**Proposition 11.** Let $U_0$ be a weighted potential with rational weights, and let $\mathcal K$ be a finite set of nondegenerate maxima, nondegenerate saddles, descending separatrices of these saddles that end at sinks, and ascending separatrices of these saddles that come from these maxima. Then there are finitely many points $b_i$ and arbitrarily small rational $\epsilon_i>0$ such that $U_*=U_0+\sum_i\epsilon_iV_{b_i}$ is MS and has a corresponding set $\mathcal K_*$ close to $\mathcal K$, with the same end points at the sinks.

*Proof.* All $b_i$ are chosen off $\mathcal K$ and all $\epsilon_i$ so small that $\mathcal K$ persists (Lemma 3). By Lemma 9 we may assume, after one such step, that all critical points are nondegenerate; there are finitely many. Call a saddle *good* if both its descending separatrices end at sinks. This is stable under small perturbations. If all saddles are good, $U$ is MS. Otherwise let $s$ be a saddle that is not good, with the smallest value $U(s)$ among these. Each of its descending separatrices ends at a sink or at a saddle $s'$ with $U(s')<U(s)$; so $s'$ is good. Choose $b$ off the closures of all separatrices considered so far, with
(i) $M_\gamma(b)\ne0$ for the one or two connections $\gamma$ that start at $s$; (ii) $\nabla U(b)\ne0$, and the trajectory of $-\nabla U$ through $b$ ends at a sink.
Almost every $b$ has these properties. Consider $U'=U+\epsilon V_b$ for small rational $\epsilon>0$.
*New critical points.* Off a small disc about $b$ the critical points are close to the old ones. With $x=b+\epsilon w$ and $g=\nabla U(b)$, $U'/\epsilon=\mathrm{const}+g\cdot w+\log|w|+O(\epsilon)$ in $C^2$ on compact sets off $w=0$. So near $b$ there is exactly one critical point, a nondegenerate saddle near $w=-g/|g|^2$. Its descending separatrices are close to the line $\mathbb R g$: one ends at $b$, the other one leaves in the direction $-g$, then follows the trajectory of $-\nabla U$ through $b$ and ends at a sink by (ii). So the new saddle is good.
*Old saddles.* Good saddles remain good. The separatrix of $s$ that ended at $s'$ now passes $s'$ on one side, at a distance comparable to $\epsilon$, by (i). It leaves the neighbourhood of $s'$ close to one of the descending separatrices of $s'$ and follows it to its end, a sink, because $s'$ is good. So $s$ becomes good.
So the number of saddles that are not good decreases. After finitely many steps all saddles are good. $\square$

### 13.3 Back to simple points
Let $U_*$ be an MS potential with rational weights $w_j$ at $a_j$, $W=\sum w_j$, $D$ a common denominator. Let $N=KDW+r$, $0\le r<DW$, $n_1=KDw_1+r$, $n_j=KDw_j$ for $j\ge2$. The potential $\sum n_j\log|x-a_j|=KD\,(U_*+\frac r{KD}V_{a_1})$ is MS if $K$ is large, because MS is stable. By Theorem 1 we can split all points of weight $\ge2$ and get an MS configuration of $N$ simple points. Nothing changes away from small discs about the $a_j$.

**Proof of Theorem 14.** Apply Proposition 11 to the potential of one configuration from Theorem 6, $\mathcal K$ the graph there, and then 13.3. The graph persists, every sink in a face is replaced by at least one point in the same face, and the edges and vertices of the graph are edges and vertices of $K_A$. $\square$

**Proof of Theorem 13.** Start with the configuration of 6.2 for $N=13$ and $\mathcal K$ = the saddle $s$ and its two descending separatrices, which end at $a$. Proposition 11 gives an MS potential $U_*$ in which both descending separatrices $\gamma_1,\gamma_2$ of a saddle end at the same sink $a$ of weight $w$. Let $\omega\in(0,2\pi)$ be the angle between their directions of arrival. We want to split $a$ such that both go to the same new point.

*A parameter that changes $\omega$.* By Lemma 10(b) the derivative of $\omega$ under $U_*+\varepsilon V_b$ is, up to the sign, $\operatorname{Re}\widetilde F(b)+\mathrm{const}$, where $\widetilde F$ is the Cauchy transform of the measure $\frac1w\tilde\kappa\nu|dz|$ on $\gamma_2$ minus the one on $\gamma_1$. On the closed curve $J=\bar\gamma_1\cup\bar\gamma_2$, oriented along $\gamma_2$ from $s$ to $a$ and back along $\gamma_1$, this measure is $-\frac iw\tilde\kappa\,dz$. If $\widetilde F$ were constant on both components of $\mathbb C\setminus J$, the measure would be a constant times $dz$, so $\tilde\kappa$ would be constant. But $\operatorname{div}X=-\Delta U_*>0$, so $\tilde\kappa$ decreases strictly along each $\gamma_i$. So in one component $\widetilde F$ is not constant, and we can choose $b_+$ there with $\widetilde F'(b_+)\ne0$ and with the property (ii) above. For a small rational $\epsilon_+>0$, $U_*+\epsilon_+V_b$ is MS for all $b$ near $b_+$ (as in the proof of Proposition 11 the new saddle is good), and $\omega$, as a function of $b$, has a gradient $\ne0$ at $b_+$, because $\omega=\omega_*+\epsilon_+(\pm\operatorname{Re}\widetilde F(b)+\mathrm{const})+O(\epsilon_+^2)$ in $C^1$ with respect to $b$.

*Splitting.* We use 13.3 for this potential. For $N$ large, $n_a$ the integer weight of $a$ and $\omega_N(b)$ the angle for the weights $n_j$, the gradient of $\omega_N$ at $b_+$ is still $\ne0$. So we can choose $b$ close to $b_+$ with $\frac{n_a\omega_N(b)}{2\pi}\notin\mathbb Z$. Write $n_a\omega_N=\beta+2\pi L'$ with $0<\beta<2\pi$ and an integer $L'$, $0\le L'\le n_a-1$. By Lemma 5 there is a polynomial $q$ of degree $n_a$ with (H) such that $T(q)$ has a vertex $v$ with $L'$ vertices in branches attached to $v$ by edges with arguments in $(0,\beta)$ and $n_a-1-L'$ vertices in branches attached by edges with arguments in $(\beta,2\pi)$. By (1.1) the directions $\eta(v,0)$ and $\eta(v,\beta)$ differ by $\omega_N$. So for a suitable $\varphi_a$, and for all values near it, both separatrices are attached to the vertex $b_v$ by the rule in 2.3. We choose $\varphi_a$ off the exceptional values and split the other points arbitrarily. Theorem 1 gives an MS configuration of $N$ points in which both descending separatrices of a saddle end at the same point. $\square$

*Numerical evidence.* For $N=13,15,17$ the symmetric configurations of 6.2 and for $N=14,16,18$ those of 6.3 (translation $10^{-12}$, $w=\pm10^{-3}$) are MS according to my program: $M=2$, $S=N$, all separatrices end at sinks or maxima, and $G_A$ has exactly one loop (`output_loops.txt`). So $N_1=13$ may be possible; I do not claim it.
