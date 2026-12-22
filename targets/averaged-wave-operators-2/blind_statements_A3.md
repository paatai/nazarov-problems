Curated by Paata Ivanisvili

# N013, second supplement: statement for a blind reconstruction (self-contained)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$; $B(x,r)$ is the open arc with centre $x$ and radius $r$. For a finite Borel measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$ let
$$D_N(X)=\frac1N\sum_{n=1}^N\bigl(U^nXU^{-n}-U^{-n}XU^n\bigr).$$

**Known (may be quoted).** (Bessonov) If $\mu$ is singular with respect to Lebesgue measure and $\operatorname{rank}(XU-UX)\le2$, then $D_N(X)\to0$ in the weak operator topology.

**Statement A₃.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the following are equivalent.
(a) $D_N(X)\to0$ in the weak operator topology for every bounded operator $X$ on $L^2(\mu)$.
(b₃) $D_N(X)\to0$ in the weak operator topology for every bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le3$.
(c) For every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\mu(B(x,2r))>(1+\varepsilon)\mu(B(x,r))\}\to0$ as $r\to0$.

**Statement A₃′.** If $\mu$ is singular, has no atoms and does not satisfy (c), then for every integer $r\ge3$ there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ for which $D_N(X)$ does not tend to $0$ in the weak operator topology.
