Curated by Paata Ivanisvili

# N013, supplement D: statements for a blind reconstruction (self-contained)

**Notation.** Scalar products are linear in the first variable. $\mathbb T=\mathbb R/2\pi\mathbb Z$, $e_n(x)=e^{inx}$, $\mathcal P$ is the space of trigonometric polynomials. $\mu$ is a probability measure on $\mathbb T$ that is singular with respect to Lebesgue measure, $U$ is the multiplication by $e_1$ on $L^2(\mu)$ and $V=(I-2(\cdot,1)1)\,U$, a unitary operator. $\nu$ is the spectral measure of $V$ and the vector $1$: $\int e^{inw}d\nu(w)=(V^n1,1)$. $\Phi:L^2(\nu)\to L^2(\mu)$ is the unitary operator with $\Phi1=1$ that intertwines the multiplication by $e^{iw}$ on $L^2(\nu)$ with $V$. For $\alpha\in L^2(\nu)$ let $\alpha(V)=\Phi\,\alpha\,\Phi^*$ (this is defined on $\mathcal P$). For a bounded operator $X$ on $L^2(\mu)$ let $D_N(X)=\frac1N\sum_{n=1}^N(U^nXU^{-n}-U^{-n}XU^n)$.

**Statement D.** Let $X$ be bounded on $L^2(\mu)$ and $XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$ with $a_j,b_j\in L^2(\mu)$, $r<\infty$. Then there are $\alpha_1,\dots,\alpha_r\in L^2(\nu)$, which depend only on $a_1,\dots,a_r$, such that
$$Xp=(X1)\,p+\sum_{j=1}^rb_j\cdot\alpha_j(V)p\qquad\text{for all }p\in\mathcal P .$$
Conversely, if $X$ is bounded and $Xp=mp+\sum_{j=1}^rb_j\cdot\alpha_j(V)p$ for all $p\in\mathcal P$ with $m,b_j\in L^2(\mu)$, $\alpha_j\in L^2(\nu)$, then $\operatorname{rank}(XU-UX)\le r+1$.

**Statement D2.** Let $m,b_1,\dots,b_r\in L^\infty(\mu)$ and $\alpha_1,\dots,\alpha_r\in L^\infty(\nu)$. Then $X=m(U)+\sum_{j=1}^rb_j(U)\alpha_j(V)$ satisfies $D_N(X)\to0$ in the weak operator topology. (A theorem of Bessonov may be quoted: this is so for every bounded $X$ with $\operatorname{rank}(XU-UX)\le2$. A direct proof of that theorem is also wanted.)
