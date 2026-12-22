Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target nodal-concentration-exponent, constructor_A.md

## Definitions

* $\mathbb S^2$ is the unit sphere with geodesic distance $\angle$. For $n\ge1$, $f_n$ is the random spherical harmonic of degree $n$: the centred Gaussian random function on $\mathbb S^2$ with covariance $\mathbb Ef_n(x)f_n(y)=P_n(\cos\angle(x,y))$, $P_n$ the Legendre polynomial.
* $N(f_n)$ is the number of connected components of $\{f_n=0\}$ (almost surely a finite union of disjoint smooth closed curves). By a theorem of Nazarov and Sodin (2009) the limit $a=\lim_{n\to\infty}n^{-2}\mathbb EN(f_n)$ exists and is positive.

## Statements

**Theorem 1.** There are absolute constants $c,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ a number $n_0(\varepsilon)$, such that for all $n\ge n_0(\varepsilon)$
$$\mathbb P\Big\{\Big|\frac{N(f_n)}{n^2}-a\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,n\Big).$$

**Theorem 2.** There are absolute constants $C,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ a number $n_0(\varepsilon)$, such that for all $n\ge n_0(\varepsilon)$
$$\mathbb P\Big\{\frac{N(f_n)}{n^2}<a-\varepsilon\Big\}\ge\exp(-C\varepsilon n).$$

**Corollary 3.** Let $p_*$ be the infimum of the set of all $p$ with the following property: there is $c_0>0$ such that for every $\varepsilon\in(0,1)$ there is $C(\varepsilon)<\infty$ with $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c_0\varepsilon^pn}$ for all $n\ge1$. Then $p_*=1$.

## Not part of the statements

It is not claimed that the logarithms can be removed, nor any bound that is uniform for all $n\ge1$ with a constant independent of $\varepsilon$ in front of the exponential.
