Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-whole-plane`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

**(G)** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$; its spectral measure $\rho$ ($\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$) satisfies $\int|\omega|^6d\rho<\infty$, has no atoms and is not carried by a line through $0$. $Z=\{F=0\}$.

**Notation.** $\mathcal B(z,r)$ closed disc, $A(z;r,R)=\{r\le|x-z|\le R\}$. A set $U$ crosses the annulus if a component of $U\cap A(z;r,R)$ meets both boundary circles. A circuit of $U$ around $\mathcal B(z,r)$ is a closed curve in $U$ that does not meet the interior of $\mathcal B(z,r)$ and has winding number $\pm1$ about $z$.
$p(r,R)$ is the probability that $\{F>0\}\cap A(0;r,R)$ contains a circuit around $\mathcal B(0,r)$. $a_4(r,R)$ is the probability that at least two components of $\{F>0\}\cap A(0;r,R)$ meet both boundary circles (equivalently, at least four components of $Z\cap A(0;r,R)$ do).

**Theorem A.** Assume (G). Equivalent are: (i) almost surely all components of $\mathbb R^2\setminus Z$ are bounded; (ii) $\lim_{R\to\infty}p(r,R)=1$ for all $r$; (iii) there are $c>0$, $r_j\to\infty$, $R_j>r_j$ with $p(r_j,R_j)\ge c$. If (i) fails, then $\sup_{R>r}p(r,R)\to0$ as $r\to\infty$.

**Theorem B.** Assume (G). Let $K>3$, $m=\lceil2\pi(K+1)\rceil$. For every $R>0$
$$p\bigl(R,(2K+1)R\bigr)\ge\frac{1-m\,a_4\bigl(2R,(K-1)R\bigr)}{1+m}.$$
Hence, if $\liminf_{R\to\infty}a_4(2R,(K-1)R)<\frac1m$ for some $K>3$, then almost surely all components of $\mathbb R^2\setminus Z$ and all level lines of $F$ are bounded.

**Theorem C.** A connection event at scale $s$ is an event $\{$a component of $\{F>0\}\cap Q$ meets $I$ and $J\}$, where $Q\subset[-4s,4s]^2$ is a rectangle with sides parallel to the axes, of lengths in $[\frac s2,4s]$, and $I,J$ are closed segments, each contained in a side of $Q$. Assume (G), that the law of $F$ is invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$ and $(x_1,x_2)\mapsto(x_2,x_1)$, and:
for all $k\in\mathbb N$, $q>0$ there are $\eta>0$, $s_0<\infty$ such that $\mathbb P(E_1\cap\dots\cap E_k)\ge\eta$ whenever $s\ge s_0$ and $E_1,\dots,E_k$ are connection events at scale $s$ with $\mathbb P(E_i)\ge q$.
Then almost surely all components of $\mathbb R^2\setminus Z$ are bounded.

**Theorem D.** Assume (G) and that with positive probability some component of $\mathbb R^2\setminus Z$ is unbounded. Then for every $K>3$, as $R\to\infty$, the probability that $A(0;R,KR)$ is crossed by $\{F>0\}$ and by $\{F<0\}$ tends to $1$, and $\liminf_{R\to\infty}a_4(2R,(K-1)R)\ge1/\lceil2\pi(K+1)\rceil$. The unbounded components of $\{F>0\}$, those of $\{F<0\}$ and the unbounded nodal lines have positive density (of area, area and length).

**Theorem E.** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$ (random plane wave: $a=b=1$). For $0<\varphi<\pi$ let $S_\varphi(t,n)=\{x\in A(0;t,n):|\arg x|\ge\varphi\}$, $\arg x\in(-\pi,\pi]$. For all $\varphi\in(0,\pi)$, $k\in\mathbb N$, $\kappa\ge2$, $\varepsilon>0$ there is $K<\infty$ such that for every $t\ge1$ at least one of the following holds:
(i) $\mathbb P\{\text{a component of }\{x\in S_\varphi(t,Kt):F(x)\ne0\}\text{ meets both circles }|x|=t,\ |x|=Kt\}\le\varepsilon$;
(ii) there are $t\le t_1<t_2\le Kt$ with $t_2\ge\kappa t_1$ such that with probability $\ge1-\varepsilon$ at least $k$ disjoint arcs of $Z$ cross $A(0;t_1,t_2)$.
In particular, if $\limsup_{R\to\infty}a_4(R,\kappa R)<1$ for some $\kappa$, then the probability in (i) tends to $0$ as $K\to\infty$, uniformly in $t\ge1$, for every $\varphi\in(0,\pi)$.

**Proposition F.** Let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^2$. (i) Almost surely, for even $n\ge2$ exactly one component $\Omega_n$ of $\{f_n\ne0\}$ satisfies $-\Omega_n=\Omega_n$; it contains a simple closed curve $\gamma=-\gamma$, and $\gamma$ separates $p$ from $-p$ for every $p\notin\gamma$. For odd $n$ exactly one component of $\{f_n=0\}$ is invariant under $x\mapsto-x$. (ii) For the random plane wave, almost surely all components of $\mathbb R^2\setminus Z$ are bounded if and only if
$\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb E\operatorname{area}\{x:\operatorname{diam}N_n(x)\ge R/n\}=0$, where $N_n(x)$ is the component of $\{f_n\ne0\}$ that contains $x$.

**Theorem G.** Let $\mathbb T$ be the triangular lattice with vertices $m+ne^{i\pi/3}$ and graph distance $\operatorname{dist}$, and $\sigma=(\sigma_v)_{v\in\mathbb T}$ a random colouring with values in $\{+,-\}$ such that: (T1) its law is invariant under all isometries of the plane that preserve $\mathbb T$; (T2) $-\sigma\sim\sigma$; (T3) $\sigma|_A,\sigma|_B$ are independent if $\operatorname{dist}(A,B)>k$; (T4) $\mathbb P(\sigma_v=\pm\mid\sigma_u,u\ne v)\ge\delta>0$ almost surely.
For $a\in\frac12\mathbb N$, $b\in\mathbb N$ let $h(a,b)$ be the probability that a $+$ path in $\{v:0\le\operatorname{Re}v\le a,\ 0\le\operatorname{Im}v\le\frac{\sqrt3}2b\}$ joins $\{\operatorname{Re}v\le\frac12\}$ to $\{\operatorname{Re}v\ge a-\frac12\}$. Then $\inf_{b\ge2}h(\varrho b,b)>0$ for every $\varrho$, and the cluster of $0$ has diameter $\ge R$ with probability at most $CR^{-c}$, where $C,c>0$ depend only on $k,\delta$. (No positive association is assumed.)

External results that may be used: standard facts on Gaussian fields and plane topology; for Theorem E, Section 3 and Lemmas 4.1, 4.2 of the target `nodal-large-components` (truncation to $O(\ell)$ angular modes; for an observable $X$ that depends on the truncated field at scale $\ell\ge1$, the average of $X$ over a region of width $\beta>1/a$ has variance at most $C(\ell/\beta)\operatorname{Var}X$), and Ramsey's theorem.
