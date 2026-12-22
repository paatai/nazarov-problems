Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N013, averaged wave operators, second pass)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$ with the distance $|x-y|\le\pi$; $B(x,r)=\{y:|x-y|<r\}$. For a finite Borel measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z=e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n,\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$
All limits of operators are in the weak operator topology.

**Theorem A.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the following are equivalent.
(a) $D_N(X)\to0$ for every bounded operator $X$ on $L^2(\mu)$.
(b) $D_N(X)\to0$ for every bounded $X$ with $\operatorname{rank}(XU-UX)\le5$.
(c) For every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\ \mu(B(x,2r))>(1+\varepsilon)\,\mu(B(x,r))\}\to0$ as $r\to0$.
(d) For all $\varepsilon\in(0,1)$, $c\ge1$ and all $N\ge N_0(\varepsilon,c)$ there are finitely many compact sets $I_1,\dots,I_m$ of diameters at most $\varepsilon/N$ and with mutual distances at least $c/N$ such that $\mu(\mathbb T\setminus\bigcup I_j)\le\varepsilon$.

**Corollary A′.** Let $U_1,U_2$ be unitary operators on separable Hilbert spaces $\mathcal H_1,\mathcal H_2$ with scalar spectral measures $\mu_1,\mu_2$ (of maximal type), and let $\mu_{12}$ be the restriction of $\mu_1+\mu_2$ to the set where both densities $d\mu_i/d(\mu_1+\mu_2)$ are positive. The averages of $U_2^nXU_1^{-n}-U_2^{-n}XU_1^n$ over $1\le n\le N$ tend to $0$ for every bounded $X:\mathcal H_1\to\mathcal H_2$ if and only if they do so for every $X$ with $\operatorname{rank}(XU_1-U_2X)\le5$, if and only if $\mu_{12}=0$ or $\mu_{12}$ satisfies (c).

**Corollary A″.** (i) Let $\xi_1,\xi_2,\dots$ be independent, $P(\xi_j=1)=\eta_j=1-P(\xi_j=0)$, $0<\eta_j\le\frac12$, $\eta_j\to0$, $\sum\eta_j=\infty$. The law of $2\pi\sum_j\xi_j2^{-j}$ is a singular measure without atoms that satisfies (c). (ii) If $\mu$ satisfies (c), then $\int\log\frac1{\mu(B(x,r))}d\mu(x)=o(\log\frac1r)$ as $r\to0$. So if a singular measure $\mu$ satisfies $\liminf_{r\to0}\frac{\log\mu(B(x,r))}{\log r}>0$ on a set of positive $\mu$-measure, there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le5$ for which $D_N(X)$ does not tend to $0$.

**Theorem B.** There are a singular probability measure $\mu$ on $\mathbb T$ without atoms and a number $q\in\{3,4,5\}$ such that for every integer $r\ge q$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ and
$$W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad(N\to\infty).$$

*May be used without proof:* for singular $\mu$ and $\operatorname{rank}(XU-UX)\le2$, $D_N(X)\to0$ (Bessonov 2012); Hilbert's inequality for separated points (Montgomery–Vaughan 1974); the Cotlar–Stein lemma; Wiener's theorem on the Fourier coefficients of measures without atoms; the differentiation theorem for measures on the line; the renewal theorem for non-arithmetic distributions.
