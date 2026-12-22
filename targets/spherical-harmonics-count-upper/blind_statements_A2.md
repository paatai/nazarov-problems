Curated by Paata Ivanisvili

# Blind statement A2 (supplement): nodal components of flat spherical harmonics (N089)

**Definitions.** $\mathcal H_n$, $n\ge1$: real spherical harmonics of degree $n$ on $S^2$. $Z(f)=\{f=0\}$, $N(f)$ is the number of its connected components, $\mathcal H^1$ is length, $P_n$ the Legendre polynomial, $j_1$ the first zero of $J_0$, $I_0$ the modified Bessel function. For $0\ne f\in\mathcal H_n$
$$\kappa(f)=\frac12\log\Big(\frac1{4\pi}\int_{S^2}f^2\Big)-\frac1{4\pi}\int_{S^2}\log|f|\in[0,\infty).$$
*You may use:* $N(f)\le\frac{\mathcal H^1(Z(f))}{2\pi\sin\theta_n}$, where $\theta_n$ is the first zero of $P_n(\cos\theta)$ and $n\sin\theta_n\to j_1$.

**Theorem 5.** For all $0\ne f\in\mathcal H_n$ and all $t>0$
$$\mathcal H^1(Z(f))\le\frac{2\pi}t\Big(\frac12\log P_n(\cosh2t)+\kappa(f)\Big).$$
Consequently, for every $K\ge0$,
$$\limsup_{n\to\infty}\frac1{n^2}\max\{N(f):0\ne f\in\mathcal H_n,\ \kappa(f)\le K\}\le\frac{\Theta(K)}{j_1},\qquad\Theta(K)=\inf_{\tau>0}\frac{\log I_0(2\tau)+2K}{2\tau}<1 ,$$
and $\Theta(\frac12)/j_1<0.357$.
