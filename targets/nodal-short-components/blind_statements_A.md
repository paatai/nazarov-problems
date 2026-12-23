Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target nodal-short-components, constructor_A.md

## Definitions

* $\mathbb S^2$ is the unit sphere with geodesic distance $\angle$ and area measure $\sigma$ (total mass $4\pi$). For $n\ge1$, $f_n$ is the random spherical harmonic of degree $n$: the centred Gaussian random function on $\mathbb S^2$ with covariance $\mathbb Ef_n(x)f_n(y)=P_n(\cos\angle(x,y))$, $P_n$ the Legendre polynomial.
* $|\gamma|$ is the length of a curve $\gamma$. Almost surely the components of $\{f_n=0\}$ are smooth closed curves.
* $j=2.4048\ldots$ is the first positive zero of the Bessel function $J_0$. For $\eta>0$ let $\chi_\eta:[0,\infty)\to[0,1]$ be the function that is $1$ on $[0,2\pi j+\frac\eta2]$, $0$ on $[2\pi j+\eta,\infty)$ and linear in between, and
$$N_\eta(f_n)=\sum_\gamma\chi_\eta\big(\sqrt{n(n+1)}\,|\gamma|\big),$$
the sum over all connected components $\gamma$ of $\{f_n=0\}$.
* $h_n=n(n+1)\int_{\mathbb S^2}(f_n^4-6f_n^2+3)\,d\sigma$.
* $g$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$. For $T\in\mathbb R$ let $\nu_\eta(T)$ be the mean, per unit area, of $\sum_\gamma\chi_\eta(|\gamma|)$ over the components $\gamma$ of $\{y\in\mathbb R^2:\ g(y)+T\cos(y_1+\varphi)=0\}$, where $\varphi$ is uniform on $[0,2\pi]$ and independent of $g$. (With the random phase this function is stationary, so the mean per unit area is well defined.)

## Statements

**Theorem 1.** There is an absolute $\eta_0>0$ such that for every $\eta\in(0,\eta_0]$:

(a) The limit $b_\eta=\frac83\lim_{T\to0}T^{-4}\big(\nu_\eta(T)-\nu_\eta(0)\big)$ exists, and $b_\eta<0$. Moreover there is an absolute constant $c>0$ with
$$b_\eta\le-c\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\eta(0)\qquad(0<\eta\le\eta_0).$$

(b) There is $C_\eta<\infty$ such that for all $n\ge2$: $N_\eta(f_n)=\mathbb EN_\eta(f_n)+b_\eta h_n+R_n$ with $\mathbb ER_n^2\le C_\eta n^2$. In particular
$$\operatorname{Var}N_\eta(f_n)=576\,b_\eta^2\,n^2\log n+O_\eta(n^2)\qquad(n\to\infty).$$

(c) $\big(N_\eta(f_n)-\mathbb EN_\eta(f_n)\big)/\sqrt{\operatorname{Var}N_\eta(f_n)}$ converges in law to the standard normal law as $n\to\infty$.

## Known results that may be used

The analogous statements (b), (c) with "length" replaced by "diameter" and with $b$ possibly equal to $0$ (then (c) under the assumption $b\ne0$) are proved in `targets/nodal-small-components-clt/constructor_A.md` (Theorem 1; verified, see `targets/nodal-small-components-clt/AUDIT.md`). They may be quoted, together with their proof.

## Not part of the statements

It is not claimed that $b_\eta\ne0$ for all $\eta>0$, nor anything about the number of all components or about components selected by diameter.
