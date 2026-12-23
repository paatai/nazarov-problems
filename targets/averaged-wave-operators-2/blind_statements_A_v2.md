Curated by Paata Ivanisvili

# N013: statements of the final version for a blind reconstruction (self-contained)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$; $B(x,r)$ is the open arc with centre $x$ and radius $r$. For a finite Borel measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$ let
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n,\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$
Weak convergence of operators is convergence in the weak operator topology.

**Known (may be quoted).** (Bessonov) If $\mu$ is singular with respect to Lebesgue measure and $\operatorname{rank}(XU-UX)\le2$, then $D_N(X)\to0$ weakly. (Renewal theorem) If $\xi_1,\xi_2,\dots$ are independent, identically distributed, positive, with finite mean and a non-arithmetic distribution, $S_q=\xi_1+\dots+\xi_q$, and $\Phi$ is directly Riemann integrable on $\mathbb R$, then $\sum_{q\ge0}\mathbb E\Phi(y-S_q)\to\frac1{\mathbb E\xi_1}\int\Phi$ as $y\to\infty$.

**Statement A.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the following are equivalent.
(a) $D_N(X)\to0$ weakly for every bounded operator $X$ on $L^2(\mu)$.
(b) $D_N(X)\to0$ weakly for every bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le3$.
(c) For every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\mu(B(x,2r))>(1+\varepsilon)\mu(B(x,r))\}\to0$ as $r\to0$.
If $\mu$ is singular, has no atoms and does not satisfy (c), then for every integer $r\ge3$ there is a bounded $X$ with $\operatorname{rank}(XU-UX)=r$ for which $D_N(X)$ does not tend weakly to $0$.

**Statement A″.** (i) Let $\xi_1,\xi_2,\dots$ be independent, $P(\xi_j=1)=\eta_j=1-P(\xi_j=0)$, $0<\eta_j\le\frac12$, $\eta_j\to0$, $\sum\eta_j=\infty$. The law of $2\pi\sum_j\xi_j2^{-j}$ is a singular measure without atoms that satisfies (c). (ii) If a singular measure $\mu$ satisfies $\liminf_{r\to0}\frac{\log\mu(B(x,r))}{\log r}>0$ on a set of positive $\mu$-measure, then $\mu$ does not satisfy (c).

**Statement B.** There is a singular probability measure $\mu$ on $\mathbb T$ without atoms such that for every integer $r\ge3$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$, $W_N^-(X)\to I$ weakly and $W_N^+(X)\to0$ weakly as $N\to\infty$.
