Curated by Paata Ivanisvili

# Blind statements A: nodal components of spherical harmonics, upper bounds (N089)

**Definitions.** $\mathcal H_n$, $n\ge1$, is the space of real spherical harmonics of degree $n$ on the unit sphere $S^2$ (eigenvalue $n(n+1)$ of $-\Delta$). For $0\ne f\in\mathcal H_n$ let $Z(f)=\{f=0\}$, let $N(f)$ be the number of connected components of $Z(f)$ and $D(f)$ the number of connected components of $S^2\setminus Z(f)$ (nodal domains). $f$ is *non-singular* if $\nabla f\ne0$ on $Z(f)$. $\operatorname{ord}_xf$ is the order of vanishing of $f$ at $x$. $\mathcal H^1$ is length. $P_n$ is the Legendre polynomial, $\theta_n\in(0,\frac\pi2]$ the smallest zero of $\theta\mapsto P_n(\cos\theta)$, $j_1=2.4048\ldots$ the first zero of the Bessel function $J_0$. Put
$$\kappa_N=\limsup_{n\to\infty}n^{-2}\max_{0\ne f\in\mathcal H_n}N(f),\qquad\kappa_D=\limsup_{n\to\infty}n^{-2}\max_{0\ne f\in\mathcal H_n}D(f).$$
(Known before: $0.2510\le\kappa_N\le0.6916$, $\kappa_D\ge\frac12$.)

**Theorem 1.** For all $n\ge1$ and $0\ne f\in\mathcal H_n$ (singular or not)
$$N(f)\le\frac{\mathcal H^1(Z(f))}{2\pi\sin\theta_n}\le\frac n{\sin\theta_n}.$$
If $n$ is odd, then $N(f)$ is odd and $N(f)\le1+\frac{n-1}{\sin\theta_n}$. Consequently $\kappa_N\le\frac1{j_1}=0.4158\ldots$

**Corollary 2.** (a) $\kappa_N<\frac12\le\kappa_D$.
(b) Let $n\ge2$, $M_n=\frac12n(n+2)$ for even $n$ and $M_n=\frac12(n+1)^2$ for odd $n$. Every non-singular $f\in\mathcal H_n$ has $D(f)<M_n\le\max_{\mathcal H_n}D$. For every $0\ne f\in\mathcal H_n$ the set $\operatorname{Sing}(f)$ of singular zeros is finite and
$$\sum_{x\in\operatorname{Sing}(f)}(\operatorname{ord}_xf-1)=D(f)-N(f)-1\ge D(f)-1-\frac n{\sin\theta_n}.$$
(c) $\max_{0\ne f\in\mathcal H_n}N(f)=1,2,3,6$ for $n=1,2,3,4$.

**Theorem 3.** (a) For every $\eta>0$ there are $\varepsilon>0$ and $n_0$ such that for all $n\ge n_0$ and all $0\ne f\in\mathcal H_n$ at most $\eta n^2$ components $K$ of $Z(f)$ satisfy $\mathcal H^1(K)\le(1+\varepsilon)\,2\pi\sin\theta_n$.
(b) $\kappa_N<\frac1{j_1}$.

**Theorem 4.** (a) Let $d\ge2$, and let $\theta_{n,d}$ be the radius of the geodesic ball in $S^d$ whose first Dirichlet eigenvalue is $n(n+d-1)$. For every real spherical harmonic $f\ne0$ of degree $n\ge1$ on $S^d$ the number of components of $Z(f)$ is at most $n(\sin\theta_{n,d})^{-(d-1)}$. Hence the limsup of $n^{-d}\max N$ is at most $j_{\frac d2-1,1}^{-(d-1)}$, where $j_{\nu,1}$ is the first positive zero of $J_\nu$.
(b) Let $\mathbb T=\mathbb R^2/\Lambda$ be a flat torus, $|\mathbb T|$ its area and $s$ the length of its shortest closed geodesic. If $-\Delta f=\lambda^2f$, $\lambda>0$, $f$ real, $f\not\equiv0$, then
$$\mathcal H^1(Z(f))\le\tfrac12\lambda|\mathbb T|,\qquad N(f)\le\frac{\lambda^2|\mathbb T|}{4\pi j_1}+\frac{\lambda|\mathbb T|}s .$$
