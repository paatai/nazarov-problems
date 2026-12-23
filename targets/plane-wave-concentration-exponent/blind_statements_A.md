Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Target plane-wave-concentration-exponent, constructor_A.md

## Definitions

* $F$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $\mathbb EF(x)F(y)=J_0(|x-y|)$, $J_0$ the Bessel function.
* $D(R)=\{x\in\mathbb R^2:|x|<R\}$. $N(R)$ is the number of connected components of the zero set $\{F=0\}$ that are contained in $D(R)$.
* By a theorem of Nazarov and Sodin (2016) there is a constant $\kappa>0$ such that $N(R)/(\pi R^2)\to\kappa$ almost surely and in mean as $R\to\infty$.

## Statements

**Theorem 1.** There are absolute constants $c,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ a number $R_0(\varepsilon)$, such that for all $R\ge R_0(\varepsilon)$
$$\mathbb P\Big\{\Big|\frac{N(R)}{\pi R^2}-\kappa\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon}{\log^{5/2}(1/\varepsilon)}\,R\Big).$$

**Theorem 2.** There are absolute constants $C,\varepsilon_0>0$, and for every $\varepsilon\in(0,\varepsilon_0]$ a number $R_0(\varepsilon)$, such that for all $R\ge R_0(\varepsilon)$
$$\mathbb P\Big\{\frac{N(R)}{\pi R^2}<\kappa-\varepsilon\Big\}\ge\exp(-C\varepsilon R).$$

**Corollary 3.** Let $p_*$ be the infimum of the set of all $p$ with the following property: there is $c_0>0$ such that for every $\varepsilon\in(0,1)$ there is $C(\varepsilon)<\infty$ with $\mathbb P\{|N(R)/(\pi R^2)-\kappa|>\varepsilon\}\le C(\varepsilon)e^{-c_0\varepsilon^pR}$ for all $R\ge1$. Then $p_*=1$.

## Not part of the statements

It is not claimed that the logarithm can be removed, nor any bound that is uniform in $R\ge1$ with a constant independent of $\varepsilon$ in front of the exponential.
