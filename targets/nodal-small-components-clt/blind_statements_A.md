Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target nodal-small-components-clt, constructor_A.md

## Definitions

* $\mathbb S^2$ is the unit sphere in $\mathbb R^3$, $\angle(x,y)$ the geodesic distance, $\sigma$ the area measure with $\sigma(\mathbb S^2)=4\pi$. For $n\ge2$, $f_n$ is the random spherical harmonic of degree $n$: the centred Gaussian random function on $\mathbb S^2$ with covariance $\mathbb E f_n(x)f_n(y)=P_n(\cos\angle(x,y))$, $P_n$ the Legendre polynomial. Almost surely $\{f_n=0\}$ is a finite union of disjoint smooth closed curves.
* For $\rho>0$, $N_\rho(f_n)$ is the number of connected components $\gamma$ of $\{f_n=0\}$ whose geodesic diameter is at most $\rho/n$.
* $h_n=n(n+1)\displaystyle\int_{\mathbb S^2}\big(f_n^4-6f_n^2+3\big)\,d\sigma$.
* $g$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $\mathbb Eg(x)g(y)=J_0(|x-y|)$, $J_0$ the Bessel function. $j=2.404\ldots$ is the first positive zero of $J_0$.
* For $T\in\mathbb R$, $\nu_\rho(T)$ is the mean number per unit area of the connected components of Euclidean diameter at most $\rho$ of the zero set of the stationary random field $g(y)+T\cos(y_1+\varphi)$ on $\mathbb R^2$, where $\varphi$ is uniformly distributed on $[0,2\pi]$ and independent of $g$.
* The Wasserstein distance of two laws on $\mathbb R$ is $\sup|\mathbb E\phi(U)-\mathbb E\phi(V)|$ over all functions $\phi$ with Lipschitz constant $1$.

## Statement

**Theorem 1.** Let $\rho>2j$. All constants $C$ depend on $\rho$ only.

(a) The limit $b_\rho=\dfrac83\displaystyle\lim_{T\to0}\frac{\nu_\rho(T)-\nu_\rho(0)}{T^4}$ exists and is finite.

(b) For all $n\ge2$: $N_\rho(f_n)=\mathbb E N_\rho(f_n)+b_\rho h_n+R_n$ with $\mathbb E R_n^2\le Cn^2$.

(c) For all $n\ge2$: $\big|\operatorname{Var}N_\rho(f_n)-576\,b_\rho^2\,n^2\log n\big|\le Cn^2$.

(d) If $b_\rho\ne0$, then the law of $\big(N_\rho(f_n)-\mathbb EN_\rho(f_n)\big)/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges to the standard normal law as $n\to\infty$, with Wasserstein distance at most $C/\sqrt{\log n}$ for large $n$, and the correlation coefficient of $N_\rho(f_n)$ and $h_n$ converges to $1$ or $-1$, according to the sign of $b_\rho$.

## Not part of the statement

Nothing is claimed about the number of all nodal components, about the dependence of the constants on $\rho$, or about whether $b_\rho\neq0$.
