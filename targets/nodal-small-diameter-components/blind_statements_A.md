Curated by Paata Ivanisvili

# Statements for the blind reconstruction, level 1 (N088, nodal components of small diameter)

*Definitions.* $f_n$ is the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(\cos\angle(x,y))$, $P_n$ the Legendre polynomial. $N_\rho(f_n)$ is the number of connected components of $\{f_n=0\}$ whose diameter (geodesic distance) is at most $\rho/n$. $j=2.4048\ldots$ is the first positive zero of the Bessel function $J_0$. $g$ is the random plane wave, the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$; it solves $\Delta g=-g$. For $T\in\mathbb R$ let $\nu_\rho(T)$ be the mean number, per unit area, of the connected components of diameter at most $\rho$ of the zero set of
$$g(y)+T\cos(y_1+\varphi),\qquad y=(y_1,y_2)\in\mathbb R^2,$$
where $\varphi$ is independent of $g$ and uniformly distributed on $[0,2\pi]$ (this random field is stationary).

*Known result, which may be used (verified elsewhere).* Let $\rho>2j$. The limit $b_\rho=\frac83\lim_{T\to0}T^{-4}(\nu_\rho(T)-\nu_\rho(0))$ exists and is finite; $|\operatorname{Var}N_\rho(f_n)-576\,b_\rho^2n^2\log n|\le C_\rho n^2$ for $n\ge2$; and if $b_\rho\ne0$, then $(N_\rho(f_n)-\mathbb EN_\rho(f_n))/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges in law to the standard normal law, with Wasserstein distance at most $C_\rho/\sqrt{\log n}$.

**Theorem 1 (to be proved or refuted).** There is an absolute constant $\eta_0>0$ such that for every $\rho$ with $2j<\rho\le2j+\eta_0$:

(a) $b_\rho<0$. Moreover, with $\eta=\rho-2j$ and an absolute constant $c>0$,
$$b_\rho\le-c\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\rho(0).$$

(b) Consequently $\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2)$ with $b_\rho^2>0$, and the central limit theorem above holds for $N_\rho(f_n)$ without any condition.
