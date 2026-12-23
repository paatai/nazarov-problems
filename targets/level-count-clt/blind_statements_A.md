Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target level-count-clt, constructor_A.md

## Definitions

* $g$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $\mathbb Eg(x)g(y)=J_0(|x-y|)$, $J_0$ the Bessel function of the first kind.
* $\Omega\subset\mathbb R^2$ is a non-empty bounded convex open set, $R\Omega=\{Rx:x\in\Omega\}$, $|\Omega|$ its area.
* For $\ell\in\mathbb R$, $R>0$: $N_{LS}(R,\ell)$ is the number of connected components of $\{g=\ell\}$ contained in $R\Omega$, and $N_{ES}(R,\ell)$ is the number of connected components of $\{g\ge\ell\}$ contained in $R\Omega$.
* For $\star\in\{LS,ES\}$: $\nu_\star(\ell)=\lim_{R\to\infty}\mathbb EN_\star(R,\ell)/(R^2|\Omega|)$ (the limit exists and does not depend on $\Omega$).
* $\mathcal I(\Omega)=\dfrac1{2\pi}\displaystyle\iint_{\Omega\times\Omega}\frac{dx\,dy}{|x-y|}$; for the unit disc this is $\frac83$.

## Known theorem that may be used

S. Muirhead, A. Rivera, H. Vanneuville, Ann. Probab. 51 (2023) 1785–1829, Theorem 1.3 (first part), for the random plane wave: for every $a>0$, almost surely all connected components of $\{g\ge a\}$ are bounded.

## Statement

**Theorem 1.** Let $\star\in\{LS,ES\}$.

(a) $\nu_\star$ is continuously differentiable on $\mathbb R\setminus\{0\}$.

(b) Put $c_\star(\ell)=-\frac\ell2\nu_\star'(\ell)$ for $\ell\ne0$ and $c_\star(0)=0$. For every $\ell\in\mathbb R$,
$$\lim_{R\to\infty}R^{-3}\,\mathbb E\Big|N_\star(R,\ell)-\mathbb EN_\star(R,\ell)-c_\star(\ell)\int_{R\Omega}\big(g(x)^2-1\big)dx\Big|^2=0 .$$

(c) For $\ell\neq0$, $R^{-3}\operatorname{Var}N_\star(R,\ell)\to\mathcal I(\Omega)\,\ell^2\,\nu_\star'(\ell)^2$ as $R\to\infty$. For $\ell=0$, $R^{-3}\operatorname{Var}N_\star(R,0)\to0$.

(d) For $\ell_1,\dots,\ell_m\in\mathbb R$ the random vector $R^{-3/2}\big(N_\star(R,\ell_i)-\mathbb EN_\star(R,\ell_i)\big)_{i\le m}$ converges in law to $2\sqrt{\mathcal I(\Omega)}\,\big(c_\star(\ell_i)\big)_{i\le m}Z$, where $Z$ is one standard normal variable.

## Not part of the statement

Nothing is claimed about the order of the variance at levels with $\ell\,\nu_\star'(\ell)=0$ beyond $o(R^3)$, about the set of these levels, or about rates of convergence.
