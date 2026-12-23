Curated by Paata Ivanisvili

# N093 (a) in the whole plane: circuits from a four-arm bound, and what is missing for the random plane wave

*Changes at 04:06 PT:* fixes F1–F8 of `audit_hostile_A.md` (credits, wording); no statement has changed its number or content.
*Changes at 07:37 PT:* fixes F9–F14 of the audit: credit for Theorems C and G, a degenerate case and the constant in Lemma 9.2, two details in the construction of the circuit in Section 9, one sentence on the simulation. No statement of a theorem has changed. *Changes after the version of 03:28 PT:* new are Corollary 7.4, Section 9 (Theorem G) and the numerical illustration in Section 11; the old Sections 9–13 are now 10–14; the proof of Lemma 3.1 has one clearer sentence. Theorems A–E and Proposition F and their proofs are otherwise unchanged.

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), part (a), $m=2$. Target `nodal-whole-plane`. Constructor A. Started 02:25 PT, 22 December 2026.

**Status: CONDITIONAL for the random plane wave (part (a) itself stays OPEN); all theorems below are proved.**
Part (a) asks whether almost surely all nodal domains are bounded.

1. *Criterion by four arms (Theorem B).* For every planar stationary Gaussian field there is a lower bound, at each scale $R$, for the probability of a circuit of $\{F>0\}$ around a disc of radius $R$ in terms of the four-arm probability at the same scale. So (a) holds if for one $K$ and infinitely many scales $R$ the probability that four nodal arcs cross $\{R\le|x|\le KR\}$ is below $c/K$. The conjectural value (critical percolation) is $K^{-5/4+o(1)}$. No positive association, no decay of correlations and no symmetry of the plane is used.
2. *Criterion by weak association (Theorem C).* For fields with the symmetries of the square, a qualitative positive association of connection events in rectangles implies (a). Neither mixing nor uniqueness of unbounded domains is needed.
3. *Unconditional, random plane wave (Theorem E).* A version of the slit-plane theorem that is uniform in the scale: either the probability that a nodal domain crosses $\{t\le|x|\le Kt\}$ inside the complement of a fixed sector tends to $0$ as $K\to\infty$ uniformly in $t\ge1$, or there are annuli of arbitrarily large ratio that are crossed by arbitrarily many nodal arcs with probability arbitrarily close to $1$.

4. *What independence would give (Theorem G).* For colourings of the triangular lattice with finite range of dependence, bounded conditional probabilities, the symmetries of the lattice and exchangeable colours the box-crossing property holds without positive association. This is known in substance (Section 12); we include a short self-contained proof. So for the random plane wave the missing ingredient is not positive association as such, but independence of unexplored regions.

**Not claimed:** (a) for the random plane wave; the hypotheses of Theorems B and C for the random plane wave.

---

## 1. Claims

**(G)** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$; its spectral measure $\rho$ ($\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$) satisfies $\int|\omega|^6d\rho<\infty$, has no atoms and is not carried by a line through $0$.

$Z=\{F=0\}$; $\mathcal B(z,r)$ closed disc; $A(z;r,R)=\{r\le|x-z|\le R\}$. A set $U$ *crosses* the annulus if a component of $U\cap A(z;r,R)$ meets both boundary circles. A *circuit* of $U$ around $\mathcal B(z,r)$ is a closed curve in $U$ that does not meet the interior of $\mathcal B(z,r)$ and has winding number $\pm1$ about $z$.
$$p(r,R)=\mathbb P\{\{F>0\}\cap A(0;r,R)\text{ contains a circuit around }\mathcal B(0,r)\},$$
$$a_4(r,R)=\mathbb P\{\text{at least two components of }\{F>0\}\cap A(0;r,R)\text{ meet both boundary circles}\}.$$
Up to a null set the last event says that at least four components of $Z\cap A(0;r,R)$ cross $A(0;r,R)$, or that four paths with signs $+,-,+,-$ in cyclic order do. So $a_4$ is the same for $F$ and $-F$.

> **Theorem A (reformulations).** Assume (G). Equivalent are: (i) almost surely all components of $\mathbb R^2\setminus Z$ are bounded; (ii) $\lim_{R\to\infty}p(r,R)=1$ for all $r$; (iii) there are $c>0$, $r_j\to\infty$ and $R_j>r_j$ with $p(r_j,R_j)\ge c$. If (i) fails, then $\sup_{R>r}p(r,R)\to0$ as $r\to\infty$.

> **Theorem B (circuits from four arms).** Assume (G). Let $K>3$ and $m=\lceil2\pi(K+1)\rceil$. For every $R>0$
> $$p\bigl(R,(2K+1)R\bigr)\ \ge\ \frac{1-m\,a_4\bigl(2R,(K-1)R\bigr)}{1+m}.$$
> Hence, if $\liminf_{R\to\infty}a_4(2R,(K-1)R)<\frac1m$ for some $K>3$, then almost surely all components of $\mathbb R^2\setminus Z$ and all level lines $\{F=u\}$, $u\in\mathbb R$, are bounded.

> **Theorem C (weak association).** Assume (G), that the law of $F$ is invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$ and $(x_1,x_2)\mapsto(x_2,x_1)$, and
> **(WA)** for all $k\in\mathbb N$, $q>0$ there are $\eta>0$, $s_0<\infty$ such that $\mathbb P(E_1\cap\dots\cap E_k)\ge\eta$ whenever $s\ge s_0$ and $E_1,\dots,E_k$ are connection events at scale $s$ with $\mathbb P(E_i)\ge q$.
> Then almost surely all components of $\mathbb R^2\setminus Z$ are bounded. ($k\le68$ is enough.) For instance, (WA) holds if $\rho$ is comparable to the spectral measure of a nonnegative covariance (`nodal-domain-bounded`, Lemma 4).

Here a *connection event at scale $s$* is an event $\{$a component of $\{F>0\}\cap Q$ meets $I$ and $J\}$, where $Q\subset[-4s,4s]^2$ is a rectangle with sides parallel to the axes, of lengths in $[\frac s2,4s]$, and $I,J$ are closed segments, each contained in a side of $Q$.

> **Theorem D (if (a) fails).** Assume (G) and that with positive probability some component of $\mathbb R^2\setminus Z$ is unbounded. Then for every $K>3$: as $R\to\infty$ the probability that $A(0;R,KR)$ is crossed by $\{F>0\}$ and by $\{F<0\}$ tends to $1$; and $\liminf_{R\to\infty}a_4(2R,(K-1)R)\ge\frac1m$. Moreover the unbounded components of $\{F>0\}$, those of $\{F<0\}$, and the unbounded nodal lines have positive density (of area, area and length).

> **Theorem E (slit annuli, uniformly in the scale; random plane wave).** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$. For $0<\varphi<\pi$ let $S_\varphi(t,n)=\{x\in A(0;t,n):|\arg x|\ge\varphi\}$. For all $\varphi\in(0,\pi)$, $k\in\mathbb N$, $\kappa\geq2$, $\varepsilon>0$ there is $K<\infty$ such that for every $t\ge1$ at least one of the following holds:
> (i) $\mathbb P\{\text{a component of }\{x\in S_\varphi(t,Kt):F(x)\ne0\}\text{ meets both circles }|x|=t,\ |x|=Kt\}\le\varepsilon$;
> (ii) there are $t\le t_1<t_2\le Kt$ with $t_2\ge\kappa t_1$ such that with probability $\ge1-\varepsilon$ at least $k$ disjoint arcs of $Z$ cross $A(0;t_1,t_2)$.
> In particular, if $\limsup_{R\to\infty}a_4(R,\kappa R)<1$ for some $\kappa$, then the probability in (i) tends to $0$ as $K\to\infty$, uniformly in $t\ge1$, for every $\varphi\in(0,\pi)$.
> Under the stronger hypothesis $\limsup_{R\to\infty}a_4(2R,(K-1)R)<\frac1m$ of Theorem B at all large scales, $\sup_{t\ge1}(1-p(t,K't))\to0$ as $K'\to\infty$: circuits exist at all scales with probability close to $1$ (Corollary 7.4).

> **Proposition F (spherical harmonics).** Let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^2$. (i) Almost surely, for even $n$ exactly one component $\Omega_n$ of $\{f_n\ne0\}$ satisfies $-\Omega_n=\Omega_n$; it contains a simple closed curve $\gamma=-\gamma$, and $\gamma$ separates $p$ from $-p$ for every $p\notin\gamma$. For odd $n$ exactly one component of $\{f_n=0\}$ is invariant under $x\mapsto-x$. (ii) For the random plane wave, (a) holds if and only if $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb E\operatorname{area}\{x:\operatorname{diam}N_n(x)\ge R/n\}=0$, where $N_n(x)$ is the component of $\{f_n\ne0\}$ that contains $x$. So (a) implies that $\operatorname{area}(\Omega_n)\to0$ in probability.

> **Theorem G (finite range, no positive association).** Let $\sigma$ be a random colouring of the triangular lattice $\mathbb T$ with two colours that is invariant under the isometries of $\mathbb T$ and under the exchange of the colours, $k$-dependent, and such that each vertex has each colour with conditional probability $\ge\delta>0$ given all other vertices. Then the box-crossing property holds, the cluster of $0$ has diameter $\ge R$ with probability $\le CR^{-c}$, and all clusters are finite almost surely. (Precise statement in Section 9.)

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorems A, B, D | [proved], Sections 3–5; self-contained |
| Theorem C | [proved], Section 6; geometry of Tassion's argument, as in `nodal-domain-bounded`, Section 7 |
| Theorem E, Corollary 7.4 | [proved], Section 7; uses the decorrelation lemma of `nodal-large-components` (Lemmas 3.1, 4.1, 4.2 there) and Ramsey's theorem |
| Proposition F | [proved], Section 8 |
| four-arm bound of Theorem B, or (WA), for the random plane wave | [open] |
| (a) for the random plane wave | [open] |
| Theorem G | [proved], Section 9; self-contained |
| statements on the test model in Section 10 | [known], quoted from the literature |

## 3. Preliminaries

Assume (G). $F\in C^2$ a.s., $F(0)$ and $\nabla F(0)$ are independent and non-degenerate. By Bulinskaya's lemma almost surely $\nabla F\ne0$ on $Z$; and for every fixed circle, segment or line, almost surely the restriction of $F$ to it has only simple zeros, and $F\ne0$ at given points. So for fixed $z,r,R$, almost surely $Z\cap A(z;r,R)$ consists of finitely many disjoint loops and arcs, the arcs end on the boundary circles and are transversal to them. Translations act ergodically ($\rho$ has no atoms), and $-F$ has the law of $F$. All events below are considered up to null sets.

**Lemma 3.1 (duality).** Almost surely exactly one of the following holds: $\{F<0\}$ crosses $A(z;r,R)$; or $\{F>0\}\cap A(z;r,R)$ contains a circuit around $\mathcal B(z,r)$.
*Proof.* Both cannot hold, because a circuit meets every path in the annulus from one boundary circle to the other. Suppose that $\{F<0\}$ does not cross. Let $W$ be the union of $\mathcal B(z,r)$ and of the closures of all components of $\{F<0\}\cap A(z;r,R)$ that meet the inner circle. $W$ is compact and connected. It does not meet the outer circle: the closure of a component $U$ contains a point $x$ of the outer circle only if $x\in U$ or $x$ is a transversal
intersection of $Z$ with the circle, and in the latter case $U$ contains points of the circle near $x$. Every point of $\partial W$ has a neighbourhood $N$ such that $F>0$ on $N\setminus W$. For points of $Z$ this holds because $\nabla F\ne0$ and one side of $Z$ belongs to $W$. At all other points of $\partial W$, which lie on the inner circle, $F>0$, because a point of the inner circle with $F<0$ is an interior point of $W$. Let $V$ be the unbounded component of $\mathbb R^2\setminus W$. As $W$ is compact and
connected, there is a Jordan curve in $V$, arbitrarily close to $W$, that surrounds $W$. It lies in $\{F>0\}\cap A(z;r,R)$. $\square$

Hence, using stationarity and $F\sim-F$,
$$\mathbb P\{A(z;r,R)\text{ is not crossed by }\{F>0\}\}=p(r,R)=\mathbb P\{A(z;r,R)\text{ is not crossed by }\{F<0\}\}.\tag{3.1}$$

*Alternation.* Let $q$ components of $\{F>0\}\cap A$ cross the annulus $A$, and let $q\ge2$, or $q=1$ and suppose that $\{F<0\}$ crosses $A$ too. Then exactly $q$ components of $\{F<0\}\cap A$ cross it and exactly $2q$ components of $Z\cap A$; the crossing components alternate in sign in cyclic order. (Between two neighbouring crossing components of the same sign there is, by the argument of Lemma 3.1 in the topological rectangle between them, a crossing component of the other sign; and neighbouring crossing components of different signs are separated by exactly one
crossing arc of $Z$.) In a topological rectangle, for instance $S_\varphi(t,n)$, the crossing components also alternate in sign, in the order from left to right.

## 4. Proof of Theorem A

(i)$\Rightarrow$(ii). The components of $\{F<0\}$ form a locally finite family, so only finitely many of them meet $\mathcal B(0,r)$. By (i) their union is bounded. So for large $R$ (depending on $F$) $\{F<0\}$ does not cross $A(0;r,R)$. By Lemma 3.1 there is a circuit of $\{F>0\}$ in $A(0;r,R)$. The events increase with $R$, so $p(r,R)\to1$. (ii)$\Rightarrow$(iii) is trivial.

(iii)$\Rightarrow$(i). Let $E_j$ be the event that $\{F>0\}$ contains a circuit around $\mathcal B(0,r_j)$. $\mathbb P(\limsup_jE_j)\ge\limsup_j\mathbb P(E_j)\ge c>0$. On $\limsup_jE_j$ every component of $\{F<0\}$ is bounded: it meets $\mathcal B(0,r_j)$ for all large $j$, and for infinitely many $j$ it is enclosed by a circuit of $\{F>0\}$. The event that all components of $\{F<0\}$ are bounded is translation-invariant, so it has probability $1$. By $F\sim-F$ the same holds for $\{F>0\}$.

*Last statement.* If (i) fails, then (iii) fails, i.e. $\limsup_{r\to\infty}\sup_{R>r}p(r,R)=0$. $\square$

*Remark.* The implication (iii)$\Rightarrow$(i) is the *box lemma* of A. Gandolfi, M. Keane, L. Russo, Ann. Probab. 16 (1988), no. 3, 1147–1157; Muirhead, Rivera and Vanneuville use it in the same way. No independence of different scales is used. So any lower bound for the probability of circuits along one sequence of scales settles part (a).

## 5. Proofs of Theorem B and Theorem D

**5.1 The chain.** Let $z_1,\dots,z_m$ be the vertices of a regular $m$-gon inscribed in the circle $|x|=(K+1)R$, $z_{m+1}=z_1$. As $m\ge2\pi(K+1)$, $|z_{i+1}-z_i|\le R$. For $1\le i\le m$ let
$$G_i=\{A(z_i;R,KR)\text{ is crossed by }\{F>0\}\},$$
$$H_i=\{\text{at most one component of }\{F>0\}\cap A(z_i;2R,(K-1)R)\text{ crosses }A(z_i;2R,(K-1)R)\}.$$

**Lemma 5.1.** On $\bigcap_i(G_i\cap H_i)$ the set $\{F>0\}\cap A(0;R,(2K+1)R)$ contains a circuit around $\mathcal B(0,R)$.
*Proof.* Let $\gamma_i\subset\{F>0\}$ be a path that crosses $A(z_i;R,KR)$. Since $|z_{i+1}-z_i|\le R$,
$$\mathcal B(z_{i+1},R)\subset\mathcal B(z_i,2R),\qquad\mathcal B(z_i,(K-1)R)\subset\mathcal B(z_{i+1},KR).$$
So both $\gamma_i$ and $\gamma_{i+1}$ contain sub-paths that cross $A_i':=A(z_i;2R,(K-1)R)$. By $H_i$ these sub-paths lie in the same component of $\{F>0\}\cap A'_i$. So there is a path $\beta_i\subset\{F>0\}\cap A'_i$ from a point $b_i\in\gamma_i$ to a point $a_{i+1}\in\gamma_{i+1}$. Let $\Gamma$ be the closed curve that consists, for $i=1,\dots,m$, of the part of $\gamma_i$ from $a_i$ to $b_i$ and of $\beta_i$ ($a_1:=a_{m+1}$). $\Gamma\subset\{F>0\}$. Its part $\Gamma_i$ from $a_i$ to $a_{i+1}$ lies in the disc
$D_i=\mathcal B(z_i,KR)$. As $|z_i|=(K+1)R$, $D_i\subset A(0;R,(2K+1)R)$, and the interior of $D_i$ does not meet $\mathcal B(0,R)$.

*Winding number.* Let $x_0$ be an interior point of $\mathcal B(0,R)$. $D_i$ is convex and does not contain $x_0$. So $\Gamma_i$ is homotopic in $D_i$, with fixed endpoints, to the segment $[a_i,a_{i+1}]$. The points $a_i(s)=(1-s)a_i+sz_i$, $0\le s\le1$, satisfy $a_i(s)\in D_i$, and $a_{i+1}(s)\in D_i$ because $a_{i+1}\in A_i'\subset D_i$ and $z_{i+1}\in D_i$. So the closed polygons with vertices $a_1(s),\dots,a_m(s)$ avoid $x_0$. At $s=1$ this is the regular polygon $z_1\dots z_m$, whose winding number
about $x_0$ is $1$ (its distance from $0$ is $(K+1)R\cos\frac\pi m>R$). Hence $\Gamma$ has winding number $1$ about $x_0$. $\square$

**5.2 Proof of Theorem B.** By (3.1) $\mathbb P(G_i^c)=p(R,KR)\le p(R,(2K+1)R)=:p$, and $\mathbb P(H_i^c)=a_4(2R,(K-1)R)$ by stationarity. By Lemma 5.1
$$1-p\le\sum_{i=1}^m\bigl(\mathbb P(G_i^c)+\mathbb P(H_i^c)\bigr)\le m\,p+m\,a_4(2R,(K-1)R),$$
which is the inequality. If $a_4(2R_j,(K-1)R_j)\le\frac{1-\delta}m$ for a sequence $R_j\to\infty$ and some $\delta>0$, then $p(R_j,(2K+1)R_j)\ge\frac\delta{1+m}$, and Theorem A shows that all components of $\mathbb R^2\setminus Z$ are bounded. A component of $\{F=u\}$, $u\ne0$, is contained in one of them; a component of $Z$ is contained in the boundary of one of them. $\square$

**Corollary 5.2 (all scales).** If $a_4(2R,(K-1)R)\le\frac{1-\delta}m$ for all $R\ge R_0$, then $p(R,(2K+1)R)\ge\frac\delta{1+m}$ for all $R\ge R_0$. So a four-arm bound at all scales gives circuits at all scales with probability bounded below, without positive association.

**5.3 Proof of Theorem D.** By Theorem A $\sup_{n>R}p(R,n)\to0$ as $R\to\infty$. So (3.1) gives the first statement, and Theorem B gives $1-m\,a_4(2R,(K-1)R)\le(1+m)\,p(R,(2K+1)R)\to0$. The numbers of unbounded components of $\{F>0\}$ and of $\{F<0\}$ are translation-invariant and have the same law; so almost surely both are at least $1$. If there are unbounded components of both signs, two of different signs are separated by a component of $Z$ (Lemma 3.1 of `nodal-slit-plane`), which is not a loop. So
almost surely there are unbounded nodal lines. The area of the unbounded components of $\{\pm F>0\}$ in a unit square and the length of the unbounded nodal lines in a unit square have positive means, which are finite, and the ergodic theorem gives the densities. $\square$

*Remarks.* 1. *Why the exponent $1$.* $m\asymp2\pi K$ discs are needed to surround $\mathcal B(0,R)$ at distance $\asymp KR$ by discs of radius $R$. In the case of failure of (a) every such chain contains a disc with four arms. 2. *Critical percolation* has four-arm exponent $\frac54$ (Smirnov–Werner 2001), so the hypothesis of Theorem B is what one expects for the random plane wave. For the uniform spanning tree the exponent is $\frac34$, and (a) fails (Section 10). 3. The proof applies to every
ergodic random colouring of the plane with locally finite regular interfaces whose law is invariant under translations and under the exchange of colours.

## 6. Proof of Theorem C

The geometry is that of Tassion (Ann. Probab. 44 (2016), 3385–3398), in the form of `nodal-domain-bounded`, Section 7. That infinitely many good scales are enough, without mixing, is said by Tassion himself (Remark 3 and the end of Section 2 there); the deterministic geometry is isolated in Proposition 2.16 of Muirhead, Rivera and Vanneuville (proof by Köhler-Schindler), and L. Köhler-Schindler and V. Tassion, Duke Math. J. 172 (2023), no. 4, 809–838, treat all scales without independence. Also the use of a weaker inequality in place of positive association is known: Bollobás and Riordan (2010, arXiv:1001.4674, Lemmas 3.1 and 3.2) prove $\mathbb P(A\cap B)\ge(\mathbb P(A)\mathbb P(B))^C$ for increasing events in products of partially ordered probability spaces and use it instead of Harris's inequality in a Russo–Seymour–Welsh argument. New is only the formulation (WA) for connection events of an arbitrary field with the symmetries of the square, and its consequence for the fields comparable to a nonnegative covariance. We give all steps. Let $\eta(k,q)$ be the constant of (WA). $B_s=[-s,s]^2$; $f_s(\varrho)$ is the probability that $\{F>0\}$ joins the left and the right side of $[0,\varrho s]\times[0,s]$ inside this rectangle. By duality in the square, the
symmetry $(x_1,x_2)\mapsto(x_2,x_1)$ and $F\sim-F$
$$f_s(1)=\tfrac12\qquad(s>0).\tag{6.1}$$
For $0\le\alpha\le\beta'\le\frac s2$ let $\mathcal H_s(\alpha,\beta')$ be the event that $\{F>0\}\cap B_{s/2}$ has a component that meets the left side of $B_{s/2}$ and $\{\frac s2\}\times[\alpha,\beta']$. Let $\mathcal X_s(\alpha)$ be the event that $\{F>0\}\cap B_{s/2}$ has a component that meets all four segments $\{\pm\frac s2\}\times[\alpha,\frac s2]$, $\{\pm\frac s2\}\times[-\frac s2,-\alpha]$.

**Lemma 6.1.** For $s>0$ there is $\alpha_s\in[0,\frac s4]$ such that (P1) $\mathbb P(\mathcal H_s(\alpha,\frac s2))\ge\frac1{16}$ for $0\le\alpha\le\alpha_s$; (P2) if $\alpha_s<\frac s4$, then $\mathbb P(\mathcal H_s(0,\alpha))\ge\frac18+\mathbb P(\mathcal H_s(\alpha,\frac s2))$ for $\alpha_s\le\alpha\le\frac s2$.
*Proof.* $\phi(\alpha)=\mathbb P(\mathcal H_s(0,\alpha))-\mathbb P(\mathcal H_s(\alpha,\frac s2))$ is non-decreasing. It is continuous, because $F\ne0$ almost surely at the point $(\frac s2,\alpha)$. By (6.1) and the reflection in the $x_1$-axis $\mathbb P(\mathcal H_s(0,\frac s2))\ge\frac14$. Let $\alpha_s=\min(\frac s4,\inf\{\alpha:\phi(\alpha)\ge\frac18\})$, $\inf\varnothing=\infty$. (P2) is clear. If $\alpha\le\alpha_s$, then $\phi(\alpha)\le\frac18$ and
$\frac14\le\mathbb P(\mathcal H_s(0,\alpha))+\mathbb P(\mathcal H_s(\alpha,\frac s2))=\phi(\alpha)+2\,\mathbb P(\mathcal H_s(\alpha,\frac s2))$, which gives (P1). $\square$

*Five events.* The four images of $\mathcal H_s(\alpha,\frac s2)$ under the reflections in the axes together with the crossing of $B_{s/2}$ from the bottom to the top imply $\mathcal X_s(\alpha)$: each of the four horizontal crossings meets the vertical one. For $\alpha\le\alpha_s$ these are five connection events of probability $\ge\frac1{16}$.

**Lemma 6.2.** Let $\mathcal A_s$ be the event that $\{F>0\}\cap(B_{2s}\setminus\operatorname{int}B_s)$ contains a circuit around $B_s$. If $s\ge s_0$ and $f_s(2)\ge q$ or $f_s(\frac43)\ge q$, then $\mathbb P(\mathcal A_s)\ge\eta(68,\min(q,\frac12))$.
*Proof.* $[0,4s]\times[0,s]$ is crossed horizontally if the rectangles $[js,(j+2)s]\times[0,s]$, $j=0,1,2$, are crossed horizontally and the squares $[js,(j+1)s]\times[0,s]$, $j=1,2$, vertically; or if $[\frac{js}3,\frac{(j+4)s}3]\times[0,s]$, $0\le j\le8$, are crossed horizontally and $[\frac{js}3,\frac{(j+3)s}3]\times[0,s]$, $1\le j\le8$, vertically. $\mathcal A_s$ is implied by crossings of four rectangles $4s\times s$ in the long direction. This gives at most $4\cdot17=68$
connection events of probability $\ge\min(q,\frac12)$. $\square$

**Lemma 6.3.** There are $c_2>0$, $s_1<\infty$ such that $\mathbb P(\mathcal A_s)\ge c_2$ for all $s\ge s_1$ with $\alpha_s\le2\alpha_{2s/3}$.
*Proof.* Let $s\ge\frac32s_0$.
*Case 1: $\alpha_s=\frac s4$.* By (WA) $\mathbb P(\mathcal X_s(\frac s4))\ge\eta_1:=\eta(5,\frac1{16})$. By translation, for $j\in\mathbb Z$ the connection event $E_j$ that $\{F>0\}$ joins $\{0\}\times[\frac{js}4,\frac{(j+1)s}4]$ to $\{0\}\times[\frac{(j+3)s}4,\frac{(j+4)s}4]$ inside $[0,s]\times[\frac{js}4,\frac{(j+4)s}4]$ has probability $\ge\eta_1$. The endpoints of two paths belonging to $E_j$ and $E_{j+1}$ are interlaced on the line $x_1=0$, and the paths lie in $\{x_1\ge0\}$; so they intersect. Hence
$E_0\cap\dots\cap E_6$ gives a path in $[0,s]\times\mathbb R$ from height $\le\frac s4$ to height $\ge\frac{9s}4$, and $f_s(2)\ge\eta(7,\eta_1)$. Use Lemma 6.2.
*Case 2: $\alpha_s<\frac s4$.* Let $a=\alpha_{2s/3}\le\frac s6$, $\mathcal R=(-\frac s6,-a)+B_{s/2}$, $\mathcal R'=(\frac s6,-a)+B_{s/2}$. Both contain $B_{s/3}$; the right side of $\mathcal R$ and that of $B_{s/3}$ lie on $x_1=\frac s3$, the left side of $\mathcal R'$ and that of $B_{s/3}$ on $x_1=-\frac s3$. Let $E$ be the event that $\{F>0\}$ joins the left side of $\mathcal R$ to $\{\frac s3\}\times[-a,a]$ inside $\mathcal R$, and $E'$ its mirror image: $\{F>0\}$ joins the right side of $\mathcal R'$ to
$\{-\frac s3\}\times[-a,a]$ inside $\mathcal R'$. As $\alpha_s\le2a\le\frac s2$, (P2) gives $\mathbb P(E)=\mathbb P(E')=\mathbb P(\mathcal H_s(0,2a))\ge\frac18$. Together with the five events for $\mathcal X_{2s/3}(a)$ we have seven connection events at scale $s$ of probability $\ge\frac1{16}$. On their intersection a component $\mathcal C$ of $\{F>0\}\cap B_{s/3}$ contains a path from $\{\frac s3\}\times[-\frac s3,-a]$ to $\{\frac s3\}\times[a,\frac s3]$. It separates $\{\frac s3\}\times[-a,a]$ from the left side of
$\mathcal R$ in $\mathcal R$, so it meets the path of $E$; in the same way $\mathcal C$ meets the path of $E'$. So the rectangle $\mathcal R\cup\mathcal R'$ of width $\frac{4s}3$ and height $s$ is crossed horizontally, and $f_s(\frac43)\ge\eta(7,\frac1{16})$. Use Lemma 6.2. $\square$

*End of the proof of Theorem C.* There are arbitrarily large $s$ with $\alpha_s\le2\alpha_{2s/3}$. Otherwise $\alpha_s>2\alpha_{2s/3}$ for all $s\ge u$; then $\alpha_{3u/2}>0$ and $\alpha_{(3/2)^ku}\ge2^{k-1}\alpha_{3u/2}$ for all $k\ge1$, which contradicts $\alpha_v\le\frac v4$. So $p(s,3s)\ge\mathbb P(\mathcal A_s)\ge c_2$ for arbitrarily large $s$, and Theorem A applies. $\square$

*Remarks.* 1. If $c_1\rho_0\le\rho\le c_2\rho_0$, where $\rho_0$ is the spectral measure of a covariance $\kappa_0\ge0$, then Lemma 4 of `nodal-domain-bounded` gives (WA) with $\eta=\eta(k,q,c_1/c_2)$ and arbitrary $s_0$. So for fields with the symmetries of the square Theorem C proves (a) under (G) and comparability only: neither Severo's uniqueness theorem nor a lower bound for the spectral density near $0$, which are used in Theorem 1 there, is needed.
2. (WA) is restricted to connection events for a good reason. For the random plane wave the corresponding property for all increasing events is false: $\int_{\mathcal B(0,r)}F\,dx=2\pi rJ_1(r)F(0)$, so for $J_1(r)=0$ the increasing events $\{\int_{\mathcal B(0,r)\cap\{x_1>0\}}F>0\}$ and $\{\int_{\mathcal B(0,r)\cap\{x_1<0\}}F>0\}$ have probability $\frac12$ and are disjoint.

## 7. Proof of Theorem E

Let $\rho$ be as in Theorem E. (G) holds. $S_\varphi(t,n)$ is a topological rectangle; "from left to right" means in the order of increasing argument in $[\varphi,2\pi-\varphi]$. $C$ depends only on $a,b$. For $\sigma\in\{+,-\}$, $k\ge1$ let $\mathcal P^\sigma_{k,\varphi}(v;t,n)$ be the event that there are pairwise disjoint paths $\gamma_1,\dots,\gamma_k$ in $v+S_\varphi(t,n)$, in this order from left to right, each joining the two circular sides, such that $\sigma F>0$ on $\gamma_1$, $-\sigma F>0$ on $\gamma_2$, $\sigma F>0$ on $\gamma_3$, and so on. Its probability does
not depend on $v$, and not on $\sigma$ because $F\sim-F$; we denote it by $g_{k,\varphi}(t,n)$.

**7.1 Three properties.**

(7.1) *If $t\le t'<n'\le n$ and $\varphi'\le\varphi$, then $\mathcal P^\sigma_{k,\varphi}(v;t,n)\subset\mathcal P^\sigma_{k,\varphi'}(v;t',n')$.* Follow $\gamma_i$ from the circle of radius $t$ to its first point on the circle of radius $n'$. These are disjoint crossings of $v+S_\varphi(t,n')$ in the same order (the order of the starting points). Of these keep the part after the last point on the circle of radius $t'$. These are disjoint crossings of $v+S_\varphi(t',n')$ in the same order (the order of the end points).

(7.2) *Let $0<\psi\le1$, $\psi<\varphi$, $\beta=\frac12\psi t$, $|v|\le\beta$, $t+\beta<n-\beta$. Then $\mathcal P^\sigma_{k,\varphi}(v;t,n)\subset\mathcal P^\sigma_{k,\varphi-\psi}(0;t+\beta,n-\beta)$.* For $|y|\ge t$ the angle between $y$ and $v+y$ is at most $\arcsin\frac{\beta}t\le\psi$. So $(v+S_\varphi(t,n))\cap A(0;t+\beta,n-\beta)\subset S_{\varphi-\psi}(t+\beta,n-\beta)$. The circles $|x|=t+\beta$ and $|x|=n-\beta$ meet every ray from $v$ exactly once; so they cut topological rectangles out of $v+S_\varphi(t,n)$, and we argue as in (7.1).

(7.3) *$\mathcal P^+_{k,\varphi}(v;t,n)\cap\mathcal P^-_{k,\varphi}(v;t,n)\subset\mathcal P^+_{k+1,\varphi}(v;t,n)\cup\mathcal P^-_{k+1,\varphi}(v;t,n)$.* Let $U_1,\dots,U_q$ be the components of $\{F\ne0\}\cap(v+S_\varphi(t,n))$ that meet both circular sides, from left to right. Their signs alternate (Section 3). Paths $\gamma_1,\dots,\gamma_k$ as above lie in components $U_{j_1},\dots,U_{j_k}$ with $j_1<\dots<j_k$. If the sign of $\gamma_1$ is not that of $U_1$, then $j_1\ge2$ and $k\le q-1$. So on the intersection $q\ge k+1$.

**7.2 Choice of scales.** Fix $\varphi_0\in(0,\pi)$ (the angle $\varphi$ of the theorem), $k\in\mathbb N$, $\kappa\ge2$, $\varepsilon\in(0,1)$, and put $k_0=k+1$. Let $\delta\in(0,\frac1{40})$ with $18\delta<\varepsilon$; $M=\lceil k_0/\delta\rceil+7$; $\varphi^{(l)}=\varphi_0(\frac12+\frac l{2M})$, $0\le l\le M$; $\psi=\frac{\varphi_0}{2M}\in(0,1)$. Let $\kappa_1\ge\kappa$ be a large number that depends on $\delta,\psi,a,b$ and is fixed in 7.3. For $t>0$ let $t_i=\kappa_1^it$.
Give to each pair $i<j$ in $\{0,\dots,N\}$ the colour
$$c(i,j)=\Bigl(\bigl\lfloor\tfrac1\delta\,g_{k',\varphi^{(l)}}(t_i,t_j)\bigr\rfloor\Bigr)_{1\le k'\le k_0,\ 0\le l\le M}.$$
The number of colours is at most $(1+\frac1\delta)^{k_0(M+1)}$. By Ramsey's theorem there is $N=N(\delta,k_0)$ such that some $8$-element set $\{i_1<\dots<i_8\}$ has all its pairs of one colour $(c_{k',l})$. By (7.1) $c_{k',l}$ is non-increasing in $l$, with values in $[0,\frac1\delta]$; so for each $k'$ there are at most $\frac1\delta$ indices $l<M$ with $c_{k',l}\ne c_{k',l+1}$. As $M>\frac{k_0}\delta$, there is $l<M$ with $c_{k',l}=c_{k',l+1}=:c_{k'}$ for all $k'\le k_0$. Put $\varphi^-=\varphi^{(l)}$, $\varphi^+=\varphi^{(l+1)}=\varphi^-+\psi$, $T_j=t_{i_j}$. Then
$$g_{k',\varphi^\pm}(T_i,T_j)\in\bigl[c_{k'}\delta,(c_{k'}+1)\delta\bigr)\qquad(1\le k'\le k_0,\ 1\le i<j\le8).\tag{7.4}$$

**7.3 A zero–one law.**

**Lemma 7.1.** If $\kappa_1\ge\kappa_1(\delta,\psi,a,b)$ and $t\ge t_0(\delta,\psi,a,b)$, then $g_{k',\varphi^+}(T_1,T_2)\in[0,9\delta]\cup[1-9\delta,1]$ for $1\le k'\le k_0$.
*Proof.* Let $X(v),Y(v),V$ be the indicators of $\mathcal P^+_{k',\varphi^+}(v;T_1,T_2)$, $\mathcal P^+_{k',\varphi^+}(v;T_4,T_7)$, $\mathcal P^+_{k',\varphi^-}(0;T_5,T_6)$.

*(a) $X$ is almost invariant.* By (7.1) $\mathcal P^+_{k',\varphi^+}(v;T_1,T_8)$ is contained in the events of $X(v)$ and of $Y(v)$. By (7.4) the three probabilities differ by at most $\delta$. So $\mathbb P\{X(v)\ne Y(v)\}\le2\delta$. Let $\beta=\frac12\psi T_4$ and $|v|\le\beta$. As $\kappa_1\ge2$, $T_4+\beta\le T_5$ and $T_6\le T_7-\beta$. So $Y(v)\le V$ by (7.2) and (7.1), and $\mathbb EV-\mathbb EY(v)\le\delta$ by (7.4). Hence $\mathbb P\{Y(v)\ne V\}\le\delta$, and
$$\mathbb P\{X(v)\ne X(0)\}\le6\delta\qquad(|v|\le\beta).\tag{7.5}$$

*(b) $X$ is local at the scale $\ell:=T_2$, and $\ell\le\kappa_1^{-2}T_4$.* Let $F^v$ be the truncated field of `nodal-large-components`, Section 3, with $N_\ell=\lceil C_N\ell\rceil$ angular modes about $v$, and $X^0(v)$ the indicator of the same event for the function $F^v$. By Lemma 7.2 below $\mathbb P\{X(v)\ne X^0(v)\}\le Ce^{-\ell}$. $X^0(v)$ is the observable $X^0(0)\in L^2(\mathcal G_{N_\ell})$ seen from $v$. Let $b_0=\beta/\sqrt{2\log(1/\delta)}$, $\chi(v)=(2\pi b_0^2)^{-1}e^{-|v|^2/2b_0^2}$. If $b_0>\frac1a$, Lemma 4.2 there, applied to
$X^0-\mathbb EX^0$ with $\alpha=\beta=b_0$, gives
$$\mathbb E\Bigl|\int\chi(v)X^0(v)dv-\mathbb EX^0\Bigr|^2\le C\,\frac\ell{b_0}.$$

*(c) Conclusion.* $\int_{|v|>\beta}\chi=\delta$. So by (7.5) $\mathbb E|X(0)-\int\chi X|\le7\delta$. With $P=\mathbb EX(0)$ we get
$$2P(1-P)=\mathbb E|X(0)-P|\le7\delta+C\Bigl(\frac\ell{b_0}\Bigr)^{1/2}+Ce^{-\ell},\qquad\frac\ell{b_0}\le\frac{2\sqrt{2\log(1/\delta)}}{\psi\kappa_1^2}.$$
If $\kappa_1$ and $t_0\le\ell$ are large enough, the right side is at most $9\delta$, and $b_0>\frac1a$. So $\min(P,1-P)\le9\delta$. $\square$

**Lemma 7.2.** Let $\ell\ge2t'\geq2$ and let $\mathcal P(G)$ be the event $\mathcal P^+_{k',\varphi}(0;t',\ell)$ for the function $G$. Then $\mathbb P\{\mathcal P(F)\ne\mathcal P(F^0)\}\le Ce^{-\ell}$ for $\ell\ge\ell_0(a,b)$.
*Proof.* Let $\delta_1=e^{-8\ell}$, and let $\Omega$ be the event that $\|F-F^0\|_{C^1(\mathcal B(0,4\ell))}\le\delta_1$, that $|F|+|\nabla F|\ge4\delta_1$ on $\mathcal B(0,2\ell)$, that $|F|+|\partial_\tau F|\ge4\delta_1$ on the four boundary curves of $S_\varphi(t',\ell)$ ($\partial_\tau$ the derivative with respect to arc length), and that $|F|\ge4\delta_1$ at the four corners. On $\Omega$, $0$ is a regular value of $F_s=F+s(F^0-F)$, $0\le s\le1$, on $\mathcal B(0,2\ell)$ and on the boundary curves, and $F_s\ne0$ at the corners. So the
sets $\{F_s>0\}\cap S_\varphi(t',\ell)$, $0\le s\le1$, are isotopic by isotopies that preserve the sides and corners, and $\mathcal P(F)=\mathcal P(F^0)$. By Lemma 3.1 (i), (iii) of `nodal-large-components` the first two conditions fail with probability at most $C\ell^2e^{-34\ell}\delta_1^{-2}+C\ell^2\delta_1^{1/2}$. For a boundary curve compare with the points of a $\delta_1$-net: $(F,\partial_\tau F)$ has a bounded density at each point and the second derivatives have
Gaussian tails; so the third condition fails with probability at most $C\ell\,\delta_1^{1/2}$. The last one fails with probability at most $C\delta_1$. $\square$

**7.4 End of the proof.** Let $K_0=\kappa_1^N$, $t\ge t_0$, and suppose that (i) fails for $t$ and $K_0$. Then $g_{1,\varphi_0}(t,K_0t)\ge\frac\varepsilon2$, and by (7.1) $g_{1,\varphi^+}(T_1,T_2)\ge\frac\varepsilon2>9\delta$. By Lemma 7.1 $g_{1,\varphi^+}(T_1,T_2)\ge1-9\delta$. If $g_{k',\varphi^+}(T_1,T_2)\ge1-9\delta$ for some $k'<k_0$, then $\mathbb P(\mathcal P^+_{k',\varphi^+}\cap\mathcal P^-_{k',\varphi^+})\ge1-18\delta$ for the scales $T_1,T_2$, and by (7.3) $2g_{k'+1,\varphi^+}(T_1,T_2)\ge1-18\delta$. So
$g_{k'+1,\varphi^+}(T_1,T_2)\ge\frac12-9\delta>9\delta$, and by Lemma 7.1 it is $\ge1-9\delta$. By induction $g_{k_0,\varphi^+}(T_1,T_2)\ge1-9\delta\ge1-\varepsilon$. Between two neighbouring paths of different signs an arc of $Z$ crosses the rectangle. So with probability $\ge1-\varepsilon$ at least $k_0-1=k$ disjoint arcs of $Z$ cross $A(0;T_1,T_2)$, and $T_2\ge\kappa T_1$. This is (ii) with $t_1=T_1$, $t_2=T_2\le K_0t$.

For $1\le t<t_0$ let $K=t_0K_0$. A crossing of $S_\varphi(t,Kt)$ contains a crossing of $S_\varphi(t_0,K_0t_0)$. So each of the alternatives for $(t_0,K_0)$ implies the same alternative for $(t,K)$. For $t\ge t_0$ both alternatives remain true if $K_0$ is replaced by $K\ge K_0$.

*Last statement.* Let $\limsup_Ra_4(R,\kappa R)<1$; as $a_4(R,\cdot)$ is non-increasing in the outer radius, we may assume $\kappa\ge2$. Choose $R_0$ and $\varepsilon_0>0$ with $a_4(R,\kappa R)\le1-2\varepsilon_0$ for $R\ge R_0$. If four disjoint arcs of $Z$ cross $A(0;t_1,t_2)$ with $t_2\ge\kappa t_1$, then four cross $A(0;t_1,\kappa t_1)$. So for $k=4$, $\varepsilon\le\varepsilon_0$ and $t\ge R_0$ alternative (ii) is impossible, and (i) holds with $K=K(\varepsilon)$. For $1\le t<R_0$ use a crossing of $S_\varphi(R_0,K(\varepsilon)R_0)$ as before. $\square$

**Corollary 7.3 (almost circuits at all scales).** Let $\rho$ be as in Theorem E and $\limsup_Ra_4(R,\kappa R)<1$ for some $\kappa$. For all $\varphi\in(0,\pi)$, $\varepsilon>0$ there is $K$ such that for every $t\ge1$, with probability $\ge1-\varepsilon$, each of the sets $\{F>0\}$ and $\{F<0\}$ contains a path in $S_\varphi(t,Kt)$ from the ray $\arg x=\varphi$ to the ray $\arg x=-\varphi$. (Duality in the rectangle $S_\varphi(t,Kt)$.)

**Corollary 7.4 (if the four-arm bound holds at all scales).** Let $\rho$ be as in Theorem E and suppose that $\limsup_{R\to\infty}a_4(2R,(K-1)R)<\frac1m$ for some $K>3$, $m=\lceil2\pi(K+1)\rceil$. Then for every $\varepsilon>0$ there is $K_\varepsilon<\infty$ such that $p(t,K_\varepsilon t)\ge1-\varepsilon$ for all $t\ge1$. For the random plane wave it follows (problem N091) that there are $c>0$, $C<\infty$ such that for every $t\ge1$
$$\liminf_{n\to\infty}\,n^{-2}\,\mathbb E\#\{\text{components of }\{f_n=0\}\text{ with diameter in }[\tfrac tn,\tfrac{Ct}n]\}\ge c\,t^{-2}.$$
*Proof.* By Corollary 5.2 there are $c_1>0$, $R_0$ with $p(R,(2K+1)R)\ge c_1$ for $R\ge R_0$. Let $\mathcal N(v;t,n)$ be the event that $A(v;t,n)$ is not crossed by $\{F>0\}$; its probability is $p(t,n)$. If $t\le t'<n'\le n$, then $\mathcal N(v;t',n')\subset\mathcal N(v;t,n)$; if $|v|\le\beta<t$, then $\mathcal N(v;t,n)\subset\mathcal N(0;t-\beta,n+\beta)$. We repeat 7.2 and 7.3 with the colours $\lfloor\frac1\delta p(t_i,t_j)\rfloor$, $9\delta<\min(c_1,\varepsilon)$ and $\kappa_1\ge2K+1$. For the homogeneous scales
$T_1<\dots<T_8$ the events $\mathcal N(v;T_1,T_2)$ and $\mathcal N(v;T_5,T_6)$ are contained in $\mathcal N(v;T_1,T_8)$, and $\mathcal N(v;T_5,T_6)\subset\mathcal N(0;T_4,T_7)$ for $|v|\le\beta:=\frac12T_4$; all these events have the same probability up to $\delta$. So (7.5) holds for the indicator $X(v)$ of $\mathcal N(v;T_1,T_2)$, and the proof of Lemma 7.1 (b), (c) gives $\min(P,1-P)\le9\delta$ for $P=p(T_1,T_2)$, if $\kappa_1$ and $t\ge t_0$ are large. As
$P\ge p(T_1,(2K+1)T_1)\ge c_1>9\delta$, $P\ge1-9\delta\geq1-\varepsilon$, and $p(t,\kappa_1^Nt)\ge P$. For $1\le t<t_0$ use a circuit around $\mathcal B(0,t_0)$.
For the last statement take $\varepsilon=\frac18$. By local convergence, for fixed $t$ and large $n$ the probability that $\{f_n>0\}$ crosses $\{\frac tn\le d(x,\cdot)\le\frac{K_\varepsilon t}n\}$ is at most $\frac14$. Proposition 4 of `nodal-large-components` gives at least $\frac{c_0}2(\frac n{K_\varepsilon t})^2$ components with diameter in $[\frac tn,\frac{2K_\varepsilon t}n]$ on average. $\square$

*Remarks.* 1. Lemma 7.1 is a zero–one law at finite scales. It replaces the ergodic theorem of `nodal-slit-plane`, which gives no uniformity in the scale. It is a property of the random plane wave in spite of the slow decay $|x|^{-1/2}$ of its covariance. 2. Muirhead, Rivera and Vanneuville (2023, Section 1.5) point out that an extension of their results to all scales would require control of nodal lines in the three-quarter plane. Theorem E with $\varphi\le\frac\pi4$ gives such control unless there are scales
at which many arms are almost certain. We cannot exclude this alternative. 3. The lower bound in Corollary 7.4 has the order $(n/t)^2$ that is conjectured in N091.

## 8. Proof of Proposition F

(i) (Known: Eremenko, Jakobson and Nadirashvili 2007, Section 1. We include a proof.) Almost surely $0$ is a regular value of $f_n$, $n\ge1$. *Facts on $\mathbb{RP}^2=\mathbb S^2/\pm$.* A two-sided simple closed curve $C$ bounds a closed disc $D_C$, and its other side is a Möbius band. The complement of a one-sided simple closed curve is a disc; so two one-sided curves always meet. For disjoint two-sided $C,C'$ the discs $D_C,D_{C'}$ are disjoint or nested.

*$n$ even.* $f_n$ is a function $g$ on $\mathbb{RP}^2$. Its zero set is a finite, non-empty union of disjoint smooth circles; they are two-sided because $g$ changes sign across them. Let $D_1,\dots,D_q$ be the maximal discs among the $D_C$. They are disjoint, and $\Omega'=\mathbb{RP}^2\setminus\bigcup D_j$ is connected. It is a component of $\{g\ne0\}$, and it contains a one-sided simple closed curve $\gamma'$. So its preimage $\Omega_n$ in $\mathbb S^2$ is connected and $-\Omega_n=\Omega_n$. Every other component of $\{g\ne0\}$ lies in a
disc $D_j$; its preimage consists of two components, exchanged by $x\mapsto-x$. The preimage $\gamma$ of $\gamma'$ is a simple closed curve with $-\gamma=\gamma$. Let $U_1,U_2$ be the components of $\mathbb S^2\setminus\gamma$. If $-U_1=U_1$, then $x\mapsto-x$ would have a fixed point in the closed disc $\bar U_1$ (Brouwer). So $-U_1=U_2$, and $\gamma$ separates $p$ from $-p$ for $p\notin\gamma$.

*$n$ odd.* $Z(f_n)$ is invariant under $x\mapsto-x$; let $Z'$ be its image in $\mathbb{RP}^2$, a finite union of disjoint smooth circles. If all of them were two-sided, there would be, as above, a one-sided simple closed curve in $\mathbb{RP}^2\setminus Z'$, i.e. a path from some $x$ to $-x$ in $\{f_n\ne0\}$. This is impossible, because $f_n(-x)=-f_n(x)$. So exactly one circle is one-sided. Its preimage is a nodal line $\Gamma=-\Gamma$; the preimage of a two-sided circle consists of two nodal lines exchanged by $x\mapsto-x$.

(ii) By rotation invariance the mean area is $4\pi\,\mathbb P\{\operatorname{diam}N_n(p)\ge R/n\}$ for a fixed $p$. Let $g_n(x)=f_n(\exp_p(x/n))$, and let $\mathcal D_R(G)$ be the event that the component of $\{|x|\le R:G(x)\ne0\}$ that contains $0$ meets $\{|x|=R\}$. For fixed $R$, $g_n$ converges in law in $C^2(\mathcal B(0,R+1))$ to the random plane wave $F$, and $\mathcal D_R$ is almost surely stable at $F$ under small $C^1$ perturbations. So $\mathbb P(\mathcal D_R(g_n))\to\mathbb P(\mathcal D_R(F))$. For large $n$
$$\{\operatorname{diam}N_n(p)\ge4R/n\}\subset\mathcal D_R(g_n)\subset\{\operatorname{diam}N_n(p)\ge R/2n\}.$$
$\mathbb P(\mathcal D_R(F))$ decreases to $\mathbb P\{G_0\text{ is unbounded}\}$ as $R\to\infty$. So the iterated limit is $4\pi\,\mathbb P\{G_0\text{ is unbounded}\}$, and it vanishes if and only if (a) holds. If (a) holds and $n$ is even, then $\Omega_n\subset\{x:\operatorname{diam}N_n(x)\ge R/n\}$ for every $R$ and large $n$, because $\Omega_n$ contains two antipodal points. So $\mathbb E\operatorname{area}(\Omega_n)\to0$. $\square$

*Remark.* So for even $n$ exactly one of the sets $\{f_n>0\}$, $\{f_n<0\}$, each with probability $\frac12$, contains a simple closed curve $\gamma=-\gamma$. This is a box-crossing statement at the largest scale only: nothing prevents $\Omega_n$ from coming close to every point. See Section 10.

## 9. Finite range: box crossing without positive association

This section shows what replaces positive association if distant regions are independent. It does not apply to the random plane wave. $\mathbb T$ is the triangular lattice with vertices $m+ne^{i\pi/3}$, $m,n\in\mathbb Z$, and $\operatorname{dist}$ its graph distance. Let $\sigma=(\sigma_v)_{v\in\mathbb T}$ be a random colouring with values in $\{+,-\}$ and:
(T1) the law of $\sigma$ is invariant under all isometries of the plane that preserve $\mathbb T$; (T2) $-\sigma\sim\sigma$; (T3) $\sigma|_A$ and $\sigma|_B$ are independent if $\operatorname{dist}(A,B)>k$; (T4) almost surely $\mathbb P(\sigma_v=\pm\mid\sigma_u,u\ne v)\ge\delta$, with a constant $\delta>0$.
Rows are the sets $\{\operatorname{Im}v=\frac{\sqrt3}2r\}$, $r\in\mathbb Z$. For $a\in\frac12\mathbb N$, $a\ge1$, $b\in\mathbb N$ let $Q(a,b)$ be the set of vertices with $0\le\operatorname{Re}v\le a$ in the rows $0,\dots,b$; its left and right sides are the vertices with $\operatorname{Re}v\le\frac12$ and $\operatorname{Re}v\ge a-\frac12$. $h(a,b)$ is the probability that a $+$ path in $Q(a,b)$ joins the left to the right side.

> **Theorem G.** Assume (T1)–(T4). Then $\inf_{b\ge2}h(\varrho b,b)>0$ for every $\varrho$, and $\mathbb P\{\text{the cluster of }0\text{ has diameter}\ge R\}\le CR^{-c}$ with $C,c>0$; the constants depend only on $k,\delta$ (and $\varrho$). In particular all clusters of both colours are finite almost surely.

*Example.* Let $F$ be an isotropic Gaussian field whose covariance is continuous with compact support, $\epsilon>0$, and $\eta_v$ independent signs with $\mathbb P(\eta_v=-1)=\delta\in(0,\frac12]$, independent of $F$. Then $\sigma_v=\eta_v\operatorname{sgn}F(\epsilon v)$ satisfies (T1)–(T4). The covariance of $F$ may be a finite-range approximation of $J_0(|x|)$; its sign is irrelevant.

**9.1 Tools.** *Duality:* let the boundary of a finite simply connected set $D\subset\mathbb T$ be covered by four consecutive arcs $a_1,a_2,a_3,a_4$ (neighbouring arcs may share end vertices). Then $D$ contains a $+$ path from $a_1$ to $a_3$ or a $-$ path from $a_2$ to $a_4$.
*Exploration:* let $V$ be a random finite set such that $\{V=v\}$ is determined by $\sigma|_v$, and $\sigma'$ a copy of $\sigma$ that is independent of $(V,\sigma|_V)$. By (T3) we may assume, after a change of the probability space that does not affect the law of $\sigma$, $V$ and $\sigma|_V$, that $\sigma=\sigma'$ at all vertices at distance $>k$ from $V$, and that given these colours and $\sigma|_V$ the rest of $\sigma$ is conditionally independent of $\sigma'$.
*Joining:* by (T4), if a set $\eta$ of at most $l$ vertices at distances $1,\dots,k$ from $V$ is a function of $V,\sigma|_V,\sigma'$, then the conditional probability that $\sigma=+$ on $\eta$ is at least $\delta^{l}$.
We also use that two vertices of $Q(a,b)$ are joined by a shortest path of $\mathbb T$ that stays in $Q(a,b)$.

**Lemma 9.1.** $h(\frac b2,b)\ge\frac12$ for $b\ge2$.
*Proof.* Let $\mathcal R=\{i+je^{i\pi/3}:0\le i,j\le b\}$. By duality there is a $+$ path in $\mathcal R$ from $\{i=0\}$ to $\{i=b\}$ or a $-$ path from $\{j=0\}$ to $\{j=b\}$. The reflection $i\leftrightarrow j$ and the exchange of colours show that both have the same probability, so it is $\ge\frac12$. On $\{i=0\}$ $\operatorname{Re}v\le\frac b2$, on $\{i=b\}$ $\operatorname{Re}v\ge b$. So the first path contains a crossing of $\{\frac b2\le\operatorname{Re}v\le b\}$ in the rows $0,\dots,b$. $\square$

**Lemma 9.2.** $h(2a+2k+2,b)\ge\frac14\delta^{3k+4}h(a,b)^2$.
*Proof.* Let $Q=Q(a,b)$, $a'=a+k+1$, $\tilde Q=Q(2a',b)$, $s$ the reflection in $\{\operatorname{Re}v=a'\}$, which preserves $\mathbb T$.

*Step 1: a path from the left side to the right side or to the right half of the top.* Suppose that $Q$ is crossed from left to right by $+$. Let $\gamma$ be the lowest crossing, $e$ its end on the right side of $Q$, and $V$ the set of vertices of $Q$ on or below $\gamma$. $\{V=v\}$ is determined by $\sigma|_v$. *Degenerate case.* Suppose that $e$ lies in the top row and $\operatorname{Re}e=a-\frac12$ (then the region above $\gamma$ consists near the axis of a single edge, and the duality below cannot be used). The $k+2$ vertices of the top row that follow $e$, up to $\operatorname{Re}v=a'+\frac12$, lie outside $Q$. Given $V$ and $\sigma|_V$, by (T4) they are all $+$ with probability at least $\delta^{k+2}$, and then the event $H$ defined below occurs. *General case.* Let $\gamma^+$ be the union of $\gamma$ and of the horizontal segment from $e$ to the axis of $s$, and $D$ the set of vertices of $\tilde Q$ on or above $\gamma^+\cup s\gamma^+$. $sD=D$, and $D$ is simply connected; if $\gamma$ touches the top row, $D$ has pinch points, and we use duality in the block of $D$ that contains the axis. Its boundary is covered by $a_1=\gamma^+$, $a_2=s\gamma^+$,
$a_3=$ the part of the right side of $\tilde Q$ above $s\gamma^+$ and of the top row with $\operatorname{Re}v\ge a'$, and $a_4=s\,a_3$. Given $V$, by duality for $\sigma'$, the symmetry $s$ and (T2), with probability $\ge\frac12$ there is a $\sigma'$-$+$ path $\pi$ in $D$ from $a_1$ to $a_3$. If some vertex of $\pi$ has distance $\le k$ from $V$, let $z$ be the last one; let $\eta$ be a shortest path from $z$ to $V$ in $\tilde Q$, without its last vertex. After $z$ the path $\pi$ is at distance $>k$ from $V$, so $\sigma=\sigma'=+$ there.
The first vertex of $V$ met from $z$ can be taken on $\gamma$: for $\operatorname{Re}z\le a$ the shortest path may be chosen in $Q$, and in $Q$ all neighbours of a vertex below $\gamma$ belong to $V$; for $a<\operatorname{Re}z<a'$, $z$ lies on or above the row of $e$, and $e$ is at least as close to $z$ as the lower vertices of the right side of $Q$; $\operatorname{Re}z\ge a'$ is impossible because then $\operatorname{dist}(z,V)>k$. If no vertex of $\pi$ has distance $\le k$ from $V$, then $\pi$ starts at the end of $\gamma^+$ on the axis, and $\eta$ is the
rest of the segment from $e$. In both cases $\eta$ has at most $k$ vertices. If $\sigma=+$ on $\eta$, then $\gamma$ is joined to $a_3$. So the event $H$ that a $+$ path in $\tilde Q$ joins the left side of $\tilde Q$ to its right side or to the top row at $\operatorname{Re}v\ge a'$ satisfies $\mathbb P(H)\ge\delta^{k+2}h(a,b)$ in both cases (note that $\delta\le\frac12$).

*Step 2.* Let $H_1$ be the event that $\tilde Q$ is crossed from left to right by $+$, and $H_2$ the event that a $+$ path in $\tilde Q$ joins the left side to the top row at $\operatorname{Re}v\ge a'$. If $\mathbb P(H_1)\ge\frac12\mathbb P(H)$, we are done. Otherwise $\mathbb P(H_2)\ge\frac12\mathbb P(H)$. On $H_2$ let $\theta$ be the path of this kind that is closest to the upper left corner, and $V_2$ the set of the vertices of $\theta$ and of those between $\theta$ and this corner; $\{V_2=v\}$ is determined by $\sigma|_v$. Let $\sigma'$ be independent of $(V_2,\sigma|_{V_2})$. With probability $\mathbb P(H_2)$ there is, by the
symmetry $s$, a $\sigma'$-$+$ path $\pi$ in $\tilde Q$ from a vertex $t$ of the top row with $\operatorname{Re}t\le a'$ to the right side. $t\in V_2$. Let $z$ be the last vertex of $\pi$ with $\operatorname{dist}(z,V_2)\le k$. After $z$ we have $\sigma=\sigma'=+$ on $\pi$. A shortest path from $z$ to $V_2$ in $\tilde Q$ meets $V_2$ first on $\theta$, because all neighbours in $\tilde Q$ of vertices of $V_2\setminus\theta$ belong to $V_2$. So, joining $z$ to $\theta$ by at most $k$ vertices, $\mathbb P(H_1)\ge\delta^k\mathbb P(H_2)^2\ge\delta^k\bigl(\frac12\delta^{k+2}h(a,b)\bigr)^2$. $\square$

**9.2 Proof of Theorem G.** $h(a,b)$ is non-increasing in $a$. By Lemma 9.1 and repeated use of Lemma 9.2, $h(2^jb/2,b)\ge c_j>0$ for all $b\ge2$, where $c_0=\frac12$, $c_{j+1}=\frac14\delta^{3k+4}c_j^2$. This is the first statement.

*Circuits.* Let $\Delta$ be an equilateral triangle with side $10b$, sides parallel to directions of $\mathbb T$, and $R_1,R_2,R_3$ translated and rotated copies of $Q(20b,b)$ whose long axes contain the sides of $\Delta$ up to $O(1)$ and whose centres are the midpoints of the sides. $R_i$ and $R_j$ cross near a corner $C_{ij}$ of $\Delta$, and each strip continues by more than $3b$ beyond the corners. Let $c_*=\inf_bh(20b,b)$, and let $b$ be large (depending on $k$).
(1) Let $\theta_1$ be the $+$ crossing of $R_1$ in the long direction that is farthest from the centre of $\Delta$, and $V$ the set of vertices of $R_1$ on $\theta_1$ or beyond it. With probability $\ge c_*$ the copy $\sigma'$ has a $+$ path $\pi$ in $R_2$ from its short side near $C_{12}$ to its other short side. $\pi$ crosses $R_1$ from the outer to the inner side, so it meets $V$. After its last vertex $z$ with $\operatorname{dist}(z,V)\le k$ it does not cross $R_1$ again, so $z$ is on the inner side of $\theta_1$, and it can be joined to
$\theta_1$ by at most $k$ vertices. The joining path may leave $R_1\cup R_2$ in the angle at $C_{12}$. So let $W=R_1\cup R_2\cup\{v:\operatorname{dist}(v,R_1\cup R_2)\le k,\ |v-C_{12}|\le3b\}$. It is simply connected and equal to $R_1\cup R_2$ near $C_{13}$ and $C_{23}$. With probability $\ge\delta^kc_*^2$ there is a $+$ path in $W$ from the short side $e_1$ of $R_1$ near $C_{13}$ to the short side $e_2$ of $R_2$ near $C_{23}$.
(2) Let $\Lambda$ be the outermost $+$ path in $W$ from $e_1$ to $e_2$ (the closest one to the outer of the two boundary arcs between $e_1$ and $e_2$), $V$ the set of vertices on $\Lambda$ or beyond it. With probability $\ge c_*$ the copy $\sigma'$ has a $+$ crossing $\pi$ of $R_3$ in the long direction. It meets $V$ near $C_{13}$ and near $C_{23}$. Let $\pi$ start near $C_{13}$, let $z_2$ be its first vertex in the half of $R_3$ next to $C_{23}$ with $\operatorname{dist}(z_2,V)\le k$, and $z_1$ the last vertex before $z_2$ with $\operatorname{dist}(z_1,V)\le k$. Then $z_1$ lies in the half next to $C_{13}$, and all vertices of $\pi$ between $z_1$ and $z_2$ have distance $>k$ from $V$. As before
$z_1,z_2$ are on the inner side of $\Lambda$, and both can be joined to $\Lambda$ by at most $k$ vertices. The result is a $+$ circuit in the $k$-neighbourhood of $R_1\cup R_2\cup R_3$ around the centre of $\Delta$. Its probability is at least $\delta^{3k}c_*^3$.

So there are $c_3>0$, $C_3$ and $b_0$ such that for $b\ge b_0$, with probability $\ge c_3$, a $+$ circuit surrounds $\{|x|\le b\}$ inside $\{|x|\le C_3b\}$; the same holds for $-$. The events for the scales $b_j=(2C_3)^jb_0$ are independent for $j\geq j_0$ by (T3), if the circuits are taken in $\{b_j\le|x|\le C_3b_j\}$. So the cluster of $0$ reaches distance $R$ with probability at most $2(1-c_3)^{c\log R-C}$. $\square$

*Remarks.* 1. Positive association is used in the classical proofs only to glue crossing paths. Here the first path is explored from one side, the second path is taken from an independent copy, and only its last part, which lies in the unexplored region, is used. 2. Klausen and Kravitz (2026) ask whether $k$-dependence and finite energy exclude the coexistence of infinite primal and dual clusters on $\mathbb Z^2$. Theorem G answers the analogous question on $\mathbb T$ if the law is also self-dual and invariant under the symmetries of
$\mathbb T$. 3. For smooth Gaussian fields with a covariance of compact support the same scheme applies; what is missing is a joining step with a constant that does not depend on the scale, because the conditional probabilities in (T4) are not bounded below. [open here] 4. For the random plane wave the exploration step fails: the field in any open set determines the field everywhere.

## 10. The test model: what cannot suffice

All facts in this section are quoted from the literature (from memory: Pemantle, Ann. Probab. 19 (1991); Benjamini, Lyons, Peres, Schramm, Ann. Probab. 29 (2001); Kenyon, J. Math. Phys. 41 (2000), no. 3, 1338–1363). Let $T$ be the uniform spanning tree of $\mathbb Z^2$, $T^*$ the dual tree. Thicken $T$ (colour $+$) and $T^*$ (colour $-$) so that they are separated by one smooth curve, and apply a uniform random translation. This colouring of $\mathbb R^2$ is stationary and ergodic (under $\mathbb Z^2$ it is mixing), invariant under the symmetries of the square and under the exchange of
colours; its interface is smooth and locally finite. Both colours have exactly one unbounded component. So (a) fails.

*Consequences.* 1. (a) for the random plane wave cannot follow from stationarity, ergodicity, symmetry, the exchange of signs, planarity, compactness, and the slit-plane theorem alone; all these properties hold for the test model. 2. In the test model the four-arm exponent is $\frac34<1$ (two disjoint branches; exponent $\frac{k^2-1}4$ for $k$ disjoint branches, Theorems 5.8 and 5.10 of Kenyon's paper, for $k=2$). This agrees with Theorem D and shows that the hypothesis of Theorem B is not a technical one. 3. *Finiteness or uniqueness.* The interface between $T$ and $T^*$ is a single
bi-infinite curve. If one puts $2j$ parallel strips of alternating colours along it, one gets $j+1$ unbounded components of each colour. So uniqueness cannot follow from the soft properties either. 4. *Projective plane.* A spanning tree $T$ of a graph that is embedded in $\mathbb{RP}^2$ with disc faces, and its dual complement $T^*$, satisfy the alternative of Proposition F: by Euler's formula $T^*$ is connected with exactly one cycle, and this cycle is one-sided. So the exact alternative for $f_n$, $n$ even, gives a circuit at
the largest scale, but no information on smaller scales.

## 11. Bearing on the question, and what stays open

*Random plane wave.* (a) is reduced to one of the following statements.
- [open] **Four arms.** For some $K>3$: $\liminf_{R\to\infty}a_4(2R,(K-1)R)<1/\lceil2\pi(K+1)\rceil$.
- [open] **Weak association** (WA) for connection events at level $0$.

By Theorem D the first statement is false if (a) fails; so what is missing is a proof that the four-arm probability at ratio $K$ is at most $c/K$ at infinitely many scales. We do not know any upper bound for $a_4(R,KR)$ for the random plane wave that is uniform in $R$, not even $\limsup_Ra_4(R,KR)<1$. By Theorem E the latter would give the slit-plane theorem at all scales.

*Numerical illustration (no part of a proof;* `code_A/four_arms.py`*, 669 samples).* For the random plane wave $a_4(4,R)\approx0.357,\ 0.208,\ 0.151$ for $R=32,48,64$ (two standard errors $0.012$–$0.016$), so $a_4(4,R)(R/4)^{5/4}\approx4.8,\ 4.6,\ 4.8$; and $\{F>0\}$ crosses $A(0;4,R)$ with probability $0.944,\ 0.906,\ 0.879$, which is $1.17\,(R/4)^{-5/48}$ in all three cases. Both powers are those of critical percolation. So the hypothesis of Theorem B is plausible, but only for very large $K$.

*Ideas of the task.* (1) Compactness and winding: Theorem E is the result of this idea; it does not give circuits. (2) Box crossing with gluing by topology: Theorem B; the gluing step uses uniqueness of the crossing component instead of positive association, and its price is the four-arm bound. (3) Finiteness and uniqueness: no proof; the test model shows that soft arguments are not enough. (4) Projective plane: Proposition F; nothing is transported to smaller scales. The equation $\Delta F=-F$ has been used only through the
band limitation in Theorem E.

*A special feature of the plane wave.* For fields with spectral mass near $0$ one can raise the level by $\eta/R$ on a disc of radius $R$ at bounded cost. For the plane wave there is no monotone perturbation at all in the Cameron–Martin space, because no $h\ge0$, $h\ne0$, on $\mathbb R^2$ satisfies $\Delta h=-h$.

## 12. Literature and verdict

Read: S. Muirhead, A. Rivera, H. Vanneuville (with an appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), no. 5, 1785–1829, arXiv:2010.11770 (introduction, Sections 1.5, 4.2): at levels $\ne0$ they replace positive association by sprinkling and the union bound; at level $0$ they state (a) as a conjecture and say that there is no finite-size criterion. Theorem B is such a criterion at each scale, in terms of four arms, but not at one single scale. V. Tassion,
Ann. Probab. 44 (2016), 3385–3398 (Sections 1–3). F. R. Klausen, N. Kravitz, arXiv:2602.12261 (2026); Á. Timár, arXiv:2603.13642 (2026): half-planes. V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644, version 3 (2026) (introduction). From memory: S. Smirnov, W. Werner, *Critical exponents for two-dimensional percolation*, Math. Res. Lett. 8 (2001), 729–744 (four-arm exponent $\frac54$).

Searched on arXiv (22 December 2026): "four-arm" with "Russo-Seymour-Welsh" (0), with FKG and percolation (1, a quantitative Burton–Keane estimate under FKG), "four-arm exponent" (2, models with positive association), RSW with "without FKG" (1, the paper above), "without positive association" with crossing probabilities (0). Nothing similar to Theorems B or E.

- Theorem B: **NEW AS FAR AS WE CAN TELL.** The proof is short. Gluing of crossing clusters by local uniqueness is standard in static renormalization, also without positive association (Á. Pisztora, Probab. Theory Related Fields 104 (1996), 427–466; P. Antal, Á. Pisztora, Ann. Probab. 24 (1996), 1036–1048). The point here is what it gives at the self-dual level.
- Theorem C: the geometry, and the remark that infinitely many scales suffice without mixing, are Tassion's; with the box lemma, boundedness without mixing and uniqueness was known for positively associated fields; for the use of a weaker inequality in place of positive association see Bollobás and Riordan (2010, Lemmas 3.1 and 3.2). New is only the formulation (WA) for connection events of an arbitrary field with the symmetries of the square, and its consequence: for fields comparable to a nonnegative covariance and with the symmetries of the square this improves Theorem 1 of `nodal-domain-bounded` (no condition on the spectral density near $0$).
- Theorem E: **NEW AS FAR AS WE CAN TELL.**
- Theorem G: **KNOWN IN SUBSTANCE.** (a) E. Shyta, *Phase transitions in $k$-dependent models*, doctoral thesis, Northeastern University, Boston, 2026, DOI 10.17760/D20868115 (we have seen only the abstract): for finite-range dependent models on $\mathbb Z^2$, without positive association or self-duality, exactly one of three regimes occurs: subcritical, supercritical, or critical with polynomial one-arm bounds. (b) B. Bollobás, O. Riordan, *Percolation on self-dual polygon configurations*, Bolyai Soc. Math. Stud. 21 (2010), 131–217, arXiv:1001.4674: criticality and a Russo–Seymour–Welsh lemma for self-dual planar models with local dependencies and a product structure, without positive correlation of increasing events. We include a short self-contained proof for the triangular lattice; the symmetric-domain argument and the exploration of extremal crossings are classical for independent percolation. Searches: "k-dependent" with percolation and planar (0), "finite range" with "box-crossing" (0), "dependent percolation" with "self-dual" (0), "box-crossing property" with dependent (2, with positive association).
- Theorem A: elementary; (iii)$\Rightarrow$(i) is the box lemma of Gandolfi, Keane and Russo (1988).
- Proposition F (i): **known**, A. Eremenko, D. Jakobson, N. Nadirashvili, Ann. Inst. Fourier 57 (2007), no. 7, 2345–2360, Section 1. (ii) is a reformulation.

## 13. Steps an auditor should attack hardest

1. Lemma 5.1: the sub-paths of $\gamma_i$ and $\gamma_{i+1}$ in $A_i'$; the winding number, in particular that every piece $\Gamma_i$ stays in the disc $D_i$.
2. (3.1): the probability that $\{F>0\}$ does not cross is $p(r,R)$; both signs.
3. Theorem A, (iii)$\Rightarrow$(i): no independence is used.
4. Lemma 7.1 (a): the three applications of (7.4); $Y(v)\le V$ needs $T_4+\beta\le T_5$ and $T_6\le T_7-\beta$.
5. Lemma 7.1 (b): Lemma 4.2 of `nodal-large-components` is applied to an indicator, with constants independent of the scale $\ell$; the order of the choices $\delta$, $M$, $\psi$, $\kappa_1$, $N$, $t_0$.
6. (7.1), (7.2): the order of the paths is preserved. (7.3): alternation in the rectangle.
7. Lemma 6.3, Case 2: all events used are connection events at scale $s$ in the sense of (WA).
8. Theorem G: the coupling with the independent copy $\sigma'$ (what is conditionally independent of what); Lemma 9.2, Step 1, the choice of $z$ and $\eta$ near the axis (this is why the axis is shifted by $k+1$); the inner and outer sides in the construction of the circuit.

## 14. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Conditional results for the whole plane.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ whose spectral measure $\rho$ satisfies $\int|\lambda|^6d\rho<\infty$, has no atoms and is not carried by a line through $0$; for instance the random plane wave. Let $a_4(r,R)$ be the probability that at least four nodal arcs cross the annulus $r\le|x|\le R$.
\begin{itemize}
\item[(9)] If for some $K>3$ there are arbitrarily large $R$ with $a_4(2R,(K-1)R)<1/\lceil2\pi(K+1)\rceil$, then the answer to (a) is positive. In critical percolation the corresponding probability is $K^{-5/4+o(1)}$. For the random plane wave the hypothesis is not known.
\item[(10)] Let $F$ be the random plane wave. For every sector $\Sigma$ with vertex $0$ one of the following holds: the probability that a component of $\{x\notin\Sigma:F(x)\ne0\}$ crosses the annulus $t\le|x|\le Kt$ tends to $0$ as $K\to\infty$, uniformly in $t\ge1$; or for all $k$, $\kappa$ and $\varepsilon>0$ there are $t\ge1$ and $\kappa'\ge\kappa$ such that with probability at least $1-\varepsilon$ at least $k$ nodal arcs cross the annulus $t\le|x|\le\kappa't$.
\end{itemize}
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{(9).} If (a) fails, then every disc of radius $R$ is joined to distance $KR$ by a component of $\{F>0\}$ with probability tending to $1$. Take about $2\pi K$ such discs that form a closed chain around the disc $|x|\le R$. If no disc of the chain has four arms, neighbouring arms belong to the same crossing component. So all arms are joined, and there is a closed curve of $\{F>0\}$ around $|x|\le R$. This contradicts the failure of (a), unless four arms occur with probability at least $c/K$.
\item \emph{(10).} The slit-plane theorem (7) uses the ergodic theorem. Its uniform version uses a zero--one law at finite scales: observables that live at scale $\ell$ have small variance after averaging over a region of size $\beta\gg\ell$, uniformly in $\ell$, and by Ramsey's theorem there are scales at which crossing events are almost invariant under such translations.
\end{itemize}
The uniform spanning tree of $\Z^2$ and its dual tree give a colouring of the plane with many soft properties of the sign of $F$ (stationarity, ergodicity, symmetries, exchange of the signs) for which the answer to (a) is negative; its four-arm exponent is $\frac34$. So a proof of (a) for the random plane wave needs an additional property of this field.
```
